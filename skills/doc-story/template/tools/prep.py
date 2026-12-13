"""Prepare a Doc Story project from a voiceover: clean 48 kHz voice, word timings, the sound kit.
    python tools/prep.py "<voiceover.wav|mp3|m4a>"
writes assets/voice/voice.wav (mono 48 kHz, -17 LUFS, no denoise), assets/words.json ([{w, s, e}] seconds) and
assets/sfx/*.wav. Prints the words with times: plan the shots from them."""
import sys, os, json, subprocess, shutil
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")
src = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
os.makedirs("assets/voice", exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src, "-af", "loudnorm=I=-17:TP=-1.5:LRA=9", "-ac", "1", "-ar", "48000",
                "assets/voice/voice.wav"], check=True)
W = []
try:
    from faster_whisper import WhisperModel
    try: m = WhisperModel("medium.en", device="cuda", compute_type="float16")
    except Exception: m = WhisperModel("small.en", device="cpu", compute_type="int8")
    segs, _ = m.transcribe("assets/voice/voice.wav", word_timestamps=True, beam_size=5)
    W = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
except ImportError:
    r = subprocess.run("npx --yes hyperframes transcribe assets/voice/voice.wav --json", shell=True, capture_output=True, text=True)
    d = json.loads(r.stdout); W = [{"w": x.get("text", x.get("word", "")).strip(), "s": x["start"], "e": x["end"]} for x in d.get("words", d)]
json.dump(W, open("assets/words.json", "w"), indent=0)
if not os.path.isdir("assets/sfx") or not os.listdir("assets/sfx"):
    subprocess.run([sys.executable, os.path.join(here, "sfx_make.py"), "assets/sfx"], check=True)
print(f"{len(W)} words, voice {W[-1]['e'] if W else 0:.2f} s")
print(" ".join(f"{w['w']}@{w['s']}" for w in W))
