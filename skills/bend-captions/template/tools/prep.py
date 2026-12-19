"""Prepare a Bend Captions project from a talking-head video (one clean take, or an edit that already has its cuts).

  python tools/prep.py "<talking head.mp4>" [--fmt short|long] [--cuts 3.6,7.6] [--no-cutout] [--focus-x 0.5] [--words checked_words.json]

Run from the project folder. It:
  1. fits the picture to the output frame (cover): short = 1080x1920 (9:16), long = 1920x1080 (16:9); default = the
     source's own orientation. --focus-x moves the crop (0 = left, 1 = right). -> assets/face/face.mp4 (30 fps)
  2. takes the voice exactly as recorded -> assets/voice/voice.wav (48 kHz)
  3. word timings -> assets/words.json, and prints every word WITH ITS INDEX (group() uses indices)
  4. finds the shots: hard cuts by scene detection (plus any --cuts you give) -> each shot is pushed in on its own
  5. cuts the presenter out -> assets/face/cutout.webm (slow: about 2 frames a second on CPU; --no-cutout skips it,
     then every word is drawn in front)
  6. per shot: where the person is (assets/face/mask_N.png) and where the head is (cx / top / width), plus a check
     image assets/face/shot_N.jpg with the head box drawn
  7. the sound kit (assets/sfx) and the pad bed (assets/music/bed.wav) if missing
Everything goes to assets/project.json, which tools/bc.py reads.
"""
import sys, os, subprocess, json, argparse
ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("--fmt", choices=["short", "long"]); ap.add_argument("--cuts", default="")
ap.add_argument("--no-cutout", action="store_true"); ap.add_argument("--focus-x", type=float, default=0.5)
ap.add_argument("--size", default="", help="custom output size WxH (e.g. 1080x1350 for 4:5)")
ap.add_argument("--scene", type=float, default=0.32, help="scene-cut threshold (lower finds more cuts)")
ap.add_argument("--words", default="", help="use this words.json (checked word timings) instead of transcribing")
a = ap.parse_args()
here = os.path.dirname(os.path.abspath(__file__))
for d in ("assets/face", "assets/voice", "assets/music", "assets/sfx", "compositions"): os.makedirs(d, exist_ok=True)


def run(cmd, **kw): return subprocess.run(cmd, check=True, **kw)


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", p],
                       capture_output=True, text=True)
    i = json.loads(r.stdout); return i["streams"][0]["width"], i["streams"][0]["height"], float(i["format"]["duration"])


sw, sh, dur = probe(a.video)
fmt = a.fmt or ("short" if sh >= sw else "long")
W, H = (1080, 1920) if fmt == "short" else (1920, 1080)
if a.size: W, H = map(int, a.size.lower().split("x")); fmt = "short" if H > W else "long"
k = max(W / sw, H / sh); vw, vh = round(sw * k / 2) * 2, round(sh * k / 2) * 2
cx = int(max(0, min(vw - W, (vw - W) * a.focus_x)))
print(f"1/7 picture  {sw}x{sh} -> {W}x{H} ({fmt}), {dur:.2f} s")
run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-vf", f"scale={vw}:{vh}:flags=lanczos,crop={W}:{H}:{cx}:{(vh - H) // 2},fps=30",
     "-an", "-c:v", "libx264", "-crf", "15", "-g", "15", "-pix_fmt", "yuv420p", "assets/face/face.mp4"])

print("2/7 voice")
run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", "assets/voice/voice.wav"])

print("3/7 word timings")
if a.words:
    d = json.load(open(a.words, encoding="utf-8")); words = d["words"] if isinstance(d, dict) else d
    print("   from", a.words)
else:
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
      subprocess.run("npx --yes hyperframes transcribe assets/voice/voice.wav -d .tx --json", shell=True, check=True, capture_output=True)
      d = json.load(open(".tx/transcript.json", encoding="utf-8")); d = d if isinstance(d, list) else d.get("words", d)
      words = [{"w": x.get("text", x.get("word", "")).strip(), "s": round(x["start"], 2), "e": round(x["end"], 2)} for x in d]
json.dump({"duration": round(dur, 3), "words": words}, open("assets/words.json", "w", encoding="utf-8"), indent=1)
print("   " + " ".join(f'{i}:{x["w"]}@{x["s"]}' for i, x in enumerate(words)))

print("4/7 shots")
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", "assets/face/face.mp4", "-vf", f"select='gt(scene,{a.scene})',showinfo", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
import re
given = [round(float(c), 3) for c in a.cuts.split(",") if c.strip()]
found = [round(float(m.group(1)), 3) for m in re.finditer(r"pts_time:([\d.]+)", r)]
cuts = list(given)
for c in found:                      # a detected cut within 0.3 s of another is the same cut (given cuts win)
    if all(abs(c - k) > 0.3 for k in cuts): cuts.append(c)
cuts = sorted(c for c in cuts if 0.4 < c < dur - 0.4)
bounds = [0.0] + cuts + [round(dur, 3)]
shots = [dict(t0=bounds[i], t1=bounds[i + 1]) for i in range(len(bounds) - 1)]
print("   cuts at:", ", ".join(f"{c:.2f}" for c in cuts) or "none (one shot)")

cut_path = None
if not a.no_cutout:
    print("5/7 cut-out (slow: about 2 frames a second on CPU)")
    if not os.path.exists("assets/face/cutout.webm"):
        subprocess.run("npx --yes hyperframes remove-background assets/face/face.mp4 -o assets/face/cutout.webm --quality best", shell=True, check=True)
    cut_path = "assets/face/cutout.webm"
else:
    print("5/7 cut-out skipped (--no-cutout)")

print("6/7 where the person and the head are, per shot")
import numpy as np
from PIL import Image, ImageDraw
gw, gh = W // 8, H // 8
for i, s in enumerate(shots):
    t0, t1 = s["t0"], s["t1"]
    s["head"] = dict(cx=W / 2, top=round(H * (0.16 if fmt == "short" else 0.12)), w=round(W * (0.26 if fmt == "short" else 0.15)))
    if cut_path:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-ss", f"{t0 + 0.05:.3f}", "-t", f"{max(0.2, t1 - t0 - 0.1):.3f}", "-i", cut_path,
                              "-vf", f"fps=3,format=yuva420p,alphaextract,scale={gw}:{gh}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
        n = len(raw) // (gw * gh)
        if n:
            fr = np.frombuffer(raw[:n * gw * gh], np.uint8).reshape(n, gh, gw) > 128
            freq = fr.mean(0)
            Image.fromarray(((freq > 0.12) * 255).astype(np.uint8)).save(f"assets/face/mask_{i}.png")
            s["mask"] = f"assets/face/mask_{i}.png"
            core = freq > 0.55
            rows = core.sum(1)
            ys = np.where(rows >= 3)[0]
            if len(ys):
                top = ys[0]; w0 = []
                for y in range(top, min(gh, top + gh // 2)):
                    xs = np.where(core[y])[0]
                    if len(xs): w0.append((y, xs[0], xs[-1]))
                ref = [x for x in w0[: max(3, len(w0) // 8)]]
                # the head runs down until the row gets much wider (the shoulders)
                hw = [x2 - x1 + 1 for (_, x1, x2) in w0]
                base = np.median(hw[2: max(4, len(hw) // 6)]) if len(hw) > 4 else max(hw)
                head_rows = [r for r, wv in zip(w0, hw) if wv <= base * 1.35]
                y_end = head_rows[-1][0] if head_rows else top + 5
                band = [r for r in w0 if top + (y_end - top) * 0.35 <= r[0] <= top + (y_end - top) * 0.75] or w0[:5]
                hx = np.median([(x1 + x2) / 2 for (_, x1, x2) in band]); hwid = np.median([x2 - x1 + 1 for (_, x1, x2) in band])
                s["head"] = dict(cx=round(float(hx) * 8 + 4), top=round(float(top) * 8), w=round(float(hwid) * 8 * 1.05))
    # check image
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{(t0 + t1) / 2:.3f}", "-i", "assets/face/face.mp4", "-frames:v", "1", "-q:v", "3", f"assets/face/shot_{i}.jpg"])
    im = Image.open(f"assets/face/shot_{i}.jpg").convert("RGB"); d = ImageDraw.Draw(im); h = s["head"]
    d.rectangle([h["cx"] - h["w"] / 2, h["top"], h["cx"] + h["w"] / 2, h["top"] + h["w"] * 1.3], outline=(0, 160, 255), width=5)
    if s.get("mask"):
        mk = Image.open(s["mask"]).resize((W, H)); ov = Image.new("RGB", (W, H), (255, 60, 60))
        im = Image.composite(Image.blend(im, ov, 0.25), im, mk)
    im.save(f"assets/face/shot_{i}.jpg", quality=85)
    print(f'   shot {i}: {t0:6.2f}-{t1:6.2f}  head cx={s["head"]["cx"]} top={s["head"]["top"]} w={s["head"]["w"]}  -> assets/face/shot_{i}.jpg')

json.dump(dict(w=W, h=H, fps=30, fmt=fmt, duration=round(dur, 3), face="assets/face/face.mp4", cutout=cut_path, shots=shots),
          open("assets/project.json", "w", encoding="utf-8"), indent=1)

print("7/7 sound kit and pad bed")
if not os.path.exists("assets/sfx/click.wav"): run([sys.executable, os.path.join(here, "sfx_make.py"), "assets/sfx"])
if not os.path.exists("assets/music/bed.wav"): run([sys.executable, os.path.join(here, "music.py"), "assets/music/bed.wav", f"{dur + 0.5:.2f}"])
print("done. Check every assets/face/shot_N.jpg (blue box = the head, red = where the person is), fix a wrong head with "
      "B.head(N, cx=, top=, w=) in tools/build.py, then plan the phrases and build.")
