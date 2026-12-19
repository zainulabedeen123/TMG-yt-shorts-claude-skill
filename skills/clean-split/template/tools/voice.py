"""Natural studio voice chain for the edited voice (no denoise, no gate).
  python tools/voice.py assets/face/voice_raw.wav [--eq mud=-3.5,presence=3.5,...]   -> assets/voice/voice_proc.wav (48 kHz, 24-bit); then python tools/prep.py assets/voice/voice_proc.wav

Chain: pre-gain (speech to about -19 dBFS) > low cut 70 Hz > warmth 130 Hz > mud cut 300 Hz > wide presence lift 2.6 kHz >
sparkle 5 kHz > air shelf 10 kHz > slow gentle compression 2.5:1, 15 ms attack > light de-esser > limiter (no clipping).
Measure first (tools/measure_voice.py), tell the user what is wrong, then set the amounts from the measurement:
  mud 200-500 above about -4 dB rel  -> deeper mud cut;   presence 2-5k below about -17 dB -> more presence;
  sibilance 5-9k above presence      -> stronger de-esser; air 10-16k below about -29 dB  -> more air.
Never add denoise (afftdn, RNNoise...) or a gate unless the user asks: they make the voice robotic.
The final -14 LUFS happens at the very end (tools/finish.py) on the whole mix.
"""
import sys, os, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1]
out = "assets/voice/voice_proc.wav"
eq = dict(warmth=1.2, mud=-3.5, presence=3.5, sparkle=0.8, air=2.5, deess=0.4)
if "--eq" in sys.argv:
    for kv in sys.argv[sys.argv.index("--eq") + 1].split(","):
        k, v = kv.split("="); eq[k.strip()] = float(v)
if "-o" in sys.argv: out = sys.argv[sys.argv.index("-o") + 1]


def measure(p):
    return json.loads(subprocess.run([sys.executable, os.path.join(HERE, "measure_voice.py"), p], capture_output=True, text=True, check=True).stdout)


m0 = measure(src)
print("BEFORE", json.dumps(m0, indent=1))
pre = round(-18.8 - m0["speech_rms_dBFS"], 1)
chain = (f"volume={pre}dB,highpass=f=70:poles=2,equalizer=f=130:t=q:w=0.9:g={eq['warmth']},equalizer=f=300:t=q:w=1.1:g={eq['mud']},"
         f"equalizer=f=2600:t=q:w=0.7:g={eq['presence']},equalizer=f=5000:t=q:w=1.4:g={eq['sparkle']},highshelf=f=10000:g={eq['air']},"
         f"acompressor=threshold=0.16:ratio=2.5:attack=15:release=160:knee=4:makeup=1,deesser=i={eq['deess']}:m=0.5:f=0.5:s=o,"
         f"volume=4dB,alimiter=limit=0.89:attack=5:release=60:level=disabled")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", chain, "-ar", "48000", "-c:a", "pcm_s24le", out], check=True)
m1 = measure(out)
print("AFTER", json.dumps(m1, indent=1))
print("chain:", chain)
print("wrote", out, "-> next: python tools/prep.py", out, "| aim: about -17 LUFS here, speech well above the noise floor; music sits 15-16 dB under (music_vol about 0.08)")
