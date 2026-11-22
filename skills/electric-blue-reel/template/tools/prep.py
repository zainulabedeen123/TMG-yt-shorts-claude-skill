"""Prepare a new Electric Blue reel project from raw talking-head footage (then run tools/stage.py).

  python tools/prep.py "<raw footage.mp4>" [--no-cutout] [--avatar x,y,size]

Run from the project folder (a copy of the template). It:
  1. re-encodes the footage to assets/footage.mp4 (dense keyframes so every frame seeks cleanly),
  2. writes word timings to assets/words.json and prints them (needs faster-whisper),
  3. crops a face avatar to assets/img/avatar.jpg (used by channel/comment cards),
  4. cuts the presenter out to assets/cutout.webm (about 1 frame per second on CPU: run in the background for long clips).
"""
import sys, os, subprocess, json, argparse
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")
ap = argparse.ArgumentParser()
ap.add_argument("footage")
ap.add_argument("--no-cutout", action="store_true")
ap.add_argument("--avatar", default="455,480,180", help="x,y,size of the face crop in the 1080x1920 source")
a = ap.parse_args()
for d in ("assets/img", "assets/vid", "assets/music", "assets/sfx", "compositions"): os.makedirs(d, exist_ok=True)

print("1/4 encoding footage")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.footage, "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-g", "12", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "assets/footage.mp4"], check=True)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "assets/footage.mp4"], capture_output=True, text=True).stdout)
print(f"   duration {dur:.3f} s  ->  use DUR = {int(dur * 100) / 100} in build.py")

print("2/4 word timings")
try:
    import numpy as np
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "assets/footage.mp4", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(np.frombuffer(raw, np.float32), word_timestamps=True, language="en")
    words = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for s in segs for w in s.words]
    json.dump({"duration": dur, "words": words}, open("assets/words.json", "w"), indent=1)
    print("   " + " | ".join(f'{w["s"]:.2f} {w["w"]}' for w in words))
except Exception as e:
    print("   could not transcribe:", e, "(use `npx hyperframes transcribe assets/footage.mp4 --json` instead)")

print("3/4 avatar")
x, y, s = a.avatar.split(",")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(min(2, dur / 2)), "-i", "assets/footage.mp4", "-frames:v", "1", "-vf", f"crop={s}:{s}:{x}:{y},scale=300:300", "-q:v", "2", "assets/img/avatar.jpg"], check=True)

if not a.no_cutout:
    print("4/4 cutout (slow)")
    subprocess.run("npx hyperframes remove-background assets/footage.mp4 -o assets/cutout.webm", shell=True, check=True)
print("done")
