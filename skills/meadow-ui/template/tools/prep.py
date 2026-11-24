"""Prepare a Meadow UI project from a voiceover (the style is driven by the voice; footage is optional).

  python tools/prep.py "<voiceover.wav|m4a|mp3|mp4>" [--fmt short|long] [--clip "<talking-head.mp4>"] [--avatar "<photo.jpg>"]
                       [--wallpaper "<photo.jpg>"] [--seed 7]

Run from the project folder. It:
  1. converts the voice to assets/voice/voice.wav (48 kHz, 16-bit; keeps the user's processing: no denoise, no gate),
  2. writes word timings to assets/words.json and prints them with their index (the build script captions by index),
  3. --clip: encodes a presenter clip to assets/presenter.mp4 for the editor beat (same timeline as the voice),
  4. --avatar: makes the round avatar assets/img/avatar.jpg (centre square crop, 600 px),
  5. makes the wallpaper for the chosen format (or copies --wallpaper), and the sound kit if it is missing.
"""
import sys, os, subprocess, json, argparse
ap = argparse.ArgumentParser()
ap.add_argument("voice")
ap.add_argument("--fmt", default="short", choices=["short", "long"])
ap.add_argument("--clip"); ap.add_argument("--avatar"); ap.add_argument("--wallpaper"); ap.add_argument("--seed", type=int, default=7)
a = ap.parse_args()
here = os.path.dirname(os.path.abspath(__file__))
for d in ("assets/voice", "assets/img/logos", "assets/music", "assets/sfx", "compositions"): os.makedirs(d, exist_ok=True)

print("1/5 voice")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.voice, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", "assets/voice/voice.wav"], check=True)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "assets/voice/voice.wav"], capture_output=True, text=True).stdout)
print(f"   voice {dur:.2f} s  ->  set DUR to about {dur + 2.2:.1f} in build.py (2 s end card after the last word)")

print("2/5 word timings")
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
print("   " + " ".join(f'{i}:{w["w"]}' for i, w in enumerate(words)))

if a.clip:
    print("3/5 presenter clip")
    vf = "scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.clip, "-vf", vf, "-c:v", "libx264", "-crf", "18", "-g", "10", "-pix_fmt", "yuv420p", "-an", "assets/presenter.mp4"], check=True)
else:
    print("3/5 no presenter clip (the editor beat can use any phone content instead)")

if a.avatar:
    print("4/5 avatar")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.avatar, "-vf", "crop='min(iw,ih)':'min(iw,ih)',scale=600:600", "-q:v", "2", "assets/img/avatar.jpg"], check=True)
else:
    print("4/5 no avatar given (hook and end card need assets/img/avatar.jpg)")

print("5/5 wallpaper + sound kit")
if a.wallpaper:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.wallpaper, "-q:v", "2", "assets/wallpaper.jpg"], check=True)
else:
    subprocess.run([sys.executable, os.path.join(here, "wallpaper.py"), "assets/wallpaper.jpg", "--fmt", a.fmt, "--seed", str(a.seed)], check=True)
if not os.path.exists("assets/sfx/click.wav"):
    subprocess.run([sys.executable, os.path.join(here, "sfx_make.py"), "assets/sfx"], check=True)
print("done. Next: plan the beats from the word list above, write tools/build.py, run it.")
