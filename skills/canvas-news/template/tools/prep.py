"""Prepare a Canvas News project from the presenter's talking-head video (already cut, or a single clean take).

  python tools/prep.py "<talking head.mp4>" [--no-cutout] [--voice-chain]

Run from the project folder. It:
  1. re-encodes the picture to assets/face/face.mp4 (30 fps, dense keyframes, no audio),
  2. takes the voice to assets/voice/voice.wav (48 kHz). With --voice-chain it runs tools/voice.py (natural studio chain,
     no denoise, no gate) first; otherwise the voice is used exactly as recorded,
  3. writes word timings to assets/words.json and prints every word WITH ITS INDEX (captions() uses indices),
  4. makes the dark world plate assets/face/dark.mp4 (the room, blurred and darkened),
  5. saves assets/face/probe.jpg (a frame to read the eye point from: cx / eye_y in build.py),
  6. makes the sound kit if missing,
  7. cuts the presenter out to assets/face/cutout.webm (about 2 frames per second on CPU: run prep in the background).
"""
import sys, os, subprocess, json, argparse
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")
ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("--no-cutout", action="store_true"); ap.add_argument("--voice-chain", action="store_true")
a = ap.parse_args()
here = os.path.dirname(os.path.abspath(__file__))
for d in ("assets/face", "assets/voice", "assets/img", "assets/broll", "assets/music", "assets/sfx", "compositions"): os.makedirs(d, exist_ok=True)


def run(cmd): subprocess.run(cmd, check=True)


print("1/7 picture")
run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-r", "30", "-an", "-c:v", "libx264", "-crf", "16", "-g", "15", "-pix_fmt", "yuv420p", "assets/face/face.mp4"])
info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", "assets/face/face.mp4"], capture_output=True, text=True).stdout
info = json.loads(info); w, h = info["streams"][0]["width"], info["streams"][0]["height"]; dur = float(info["format"]["duration"])
print(f"   {w}x{h}, {dur:.2f} s  ->  the end card starts at {dur:.2f}; DUR = about {dur + 6.2:.1f}")

print("2/7 voice")
run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s24le", "assets/voice/voice_raw.wav"])
if a.voice_chain:
    run([sys.executable, os.path.join(here, "voice.py"), "assets/voice/voice_raw.wav", "-o", "assets/voice/voice.wav"])
else:
    run(["ffmpeg", "-v", "error", "-y", "-i", "assets/voice/voice_raw.wav", "-c:a", "pcm_s16le", "assets/voice/voice.wav"])

print("3/7 word timings")
try:
    import numpy as np
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "assets/voice/voice.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    try: m = WhisperModel("medium.en", device="cuda", compute_type="float16")
    except Exception: m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(np.frombuffer(raw, np.float32), word_timestamps=True, language="en")
    words = [{"w": x.word.strip(), "s": round(x.start, 2), "e": round(x.end, 2)} for s in segs for x in s.words]
except Exception as e:
    print("   faster-whisper unavailable (", e, ") - using npx hyperframes transcribe")
    os.makedirs(".tx", exist_ok=True)
    subprocess.run("npx hyperframes transcribe assets/voice/voice.wav -d .tx --json", shell=True, check=True, capture_output=True)
    d = json.load(open(".tx/transcript.json", encoding="utf-8")); d = d if isinstance(d, list) else d.get("words", d)
    words = [{"w": x.get("text", x.get("word", "")).strip(), "s": round(x["start"], 2), "e": round(x["end"], 2)} for x in d]
json.dump({"duration": round(dur, 3), "words": words}, open("assets/words.json", "w", encoding="utf-8"), indent=1)
print("   " + " ".join(f'{i}:{x["w"]}@{x["s"]}' for i, x in enumerate(words)))

print("4/7 dark plate")
crop = "crop=ih*9/16:ih:(iw-ow)/2:0," if w / h > 0.6 else ""
run(["ffmpeg", "-v", "error", "-y", "-i", "assets/face/face.mp4", "-vf",
     f"{crop}scale=270:480,gblur=sigma=14,eq=brightness=-0.16:saturation=0.8,scale=1080:1920,colorchannelmixer=rr=0.45:gg=0.45:bb=0.5",
     "-c:v", "libx264", "-crf", "22", "-g", "15", "-pix_fmt", "yuv420p", "assets/face/dark.mp4"])

print("5/7 probe frame")
run(["ffmpeg", "-v", "error", "-y", "-ss", str(min(3, dur / 2)), "-i", "assets/face/face.mp4", "-frames:v", "1", "-q:v", "3", "assets/face/probe.jpg"])
print("   read the point between the eyes (x, y in source pixels) from assets/face/probe.jpg -> N.face(cx=, eye_y=)")

print("6/7 sound kit")
if not os.path.exists("assets/sfx/click.wav"):
    run([sys.executable, os.path.join(here, "sfx_make.py"), "assets/sfx"])

if not a.no_cutout:
    print("7/7 cutout (slow: about 2 frames per second on CPU)")
    subprocess.run("npx hyperframes remove-background assets/face/face.mp4 -o assets/face/cutout.webm --quality best", shell=True, check=True)
print("done. Next: plan one world per sentence from the word list, write tools/build.py, run it.")
