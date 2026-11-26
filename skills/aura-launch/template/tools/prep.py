"""Prepare an Aura Launch project from a voiceover (the style is 100% voice-driven motion graphics; no footage needed).

  python tools/prep.py "<voiceover.wav|m4a|mp3|mp4>"

Run from the project folder. It:
  1. converts the voice to assets/voice/voice.wav (48 kHz, 16-bit) and levels it to -18 LUFS with one plain gain
     (no denoise, no gate, no EQ: the user's processing is kept),
  2. writes word timings to assets/words.json and prints them WITH THEIR INDEX (say()/seq() in build.py use the index),
  3. makes the sound kit in assets/sfx if it is missing.
"""
import sys, os, subprocess, json, argparse
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")   # torch + ctranslate2 both ship OpenMP on Windows; without this whisper aborts
ap = argparse.ArgumentParser()
ap.add_argument("voice")
a = ap.parse_args()
here = os.path.dirname(os.path.abspath(__file__))
for d in ("assets/voice", "assets/img/creatives", "assets/img/screens", "assets/img/photos", "assets/music", "assets/sfx", "compositions"): os.makedirs(d, exist_ok=True)

print("1/3 voice")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.voice, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", "assets/voice/_raw.wav"], check=True)
_r = subprocess.run(["ffmpeg", "-nostats", "-i", "assets/voice/_raw.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
import re as _re
_i = float(_re.findall(r"I:\s+(-?[\d.]+) LUFS", _r)[-1])
_g = max(-12.0, min(18.0, -18.0 - _i))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "assets/voice/_raw.wav", "-af", f"volume={_g:.2f}dB,alimiter=limit=0.95:level=false", "-c:a", "pcm_s16le", "assets/voice/voice.wav"], check=True)
os.remove("assets/voice/_raw.wav")
print(f"   voice was {_i:.1f} LUFS, gain {_g:+.1f} dB -> about -18 LUFS")
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "assets/voice/voice.wav"], capture_output=True, text=True).stdout)
print(f"   voice {dur:.2f} s  ->  set DUR to about {dur + 2.4:.1f} in build.py (a ~2.4 s URL end card after the last word)")

print("2/3 word timings")
words = None
try:
    import numpy as np
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "assets/voice/voice.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(np.frombuffer(raw, np.float32), word_timestamps=True, language="en")
    words = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for s in segs for w in s.words]
except Exception as e:
    print("   faster-whisper unavailable (", e, ") - using npx hyperframes transcribe")
    os.makedirs(".tx", exist_ok=True)
    subprocess.run("npx hyperframes transcribe assets/voice/voice.wav -d .tx --json", shell=True, check=True, capture_output=True)
    d = json.load(open(".tx/transcript.json", encoding="utf-8")); d = d if isinstance(d, list) else d.get("words", d)
    words = [{"w": w.get("text", w.get("word", "")).strip(), "s": round(w["start"], 2), "e": round(w["end"], 2)} for w in d]
json.dump({"duration": round(dur, 3), "words": words}, open("assets/words.json", "w", encoding="utf-8"), indent=1)
print("   " + " ".join(f'{i}:{w["w"]}@{w["s"]}' for i, w in enumerate(words)))

print("3/3 sound kit")
if not os.path.exists("assets/sfx/tick.wav"):
    subprocess.run([sys.executable, os.path.join(here, "sfx_make.py"), "assets/sfx"], check=True)
print("done. Next: plan one recipe per phrase from the word list above (EDITING_GUIDELINES section 5), write tools/build.py, run it.")
