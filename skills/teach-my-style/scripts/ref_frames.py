"""Study the style references: cuts and pacing of videos, key frames, contact sheets, main colours.

  python scripts/ref_frames.py <references folder> <out folder> [--scene 0.3] [--max-frames 40]

For every video:   <out>/<name>/cut_XXX_<t>.jpg (a frame just after each cut), sheet_N.jpg (contact sheet,
                   one frame every 0.5-2 s with the time burned in), and cut times + average shot length.
For every image:   main colours.
Writes <out>/REFERENCES.md (read it, then open the sheets and frames yourself) and <out>/references.json.
"""
import sys as _sys
_sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import argparse, json, pathlib, re, subprocess

from PIL import Image, ImageDraw

VID = {".mp4", ".mov", ".m4v", ".webm", ".mkv", ".avi", ".gif"}
IMG = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}

ap = argparse.ArgumentParser()
ap.add_argument("refs")
ap.add_argument("out")
ap.add_argument("--scene", type=float, default=0.3, help="scene-change threshold (lower finds more cuts)")
ap.add_argument("--max-frames", type=int, default=40)
a = ap.parse_args()
src, out = pathlib.Path(a.refs), pathlib.Path(a.out)
out.mkdir(parents=True, exist_ok=True)


def palette(path, n=6):
    im = Image.open(path).convert("RGB")
    im.thumbnail((200, 200))
    q = im.quantize(colors=n, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()[: n * 3]
    counts = sorted(q.getcolors(), reverse=True)
    total = sum(c for c, _ in counts)
    res = []
    for c, idx in counts:
        r, g, b = pal[idx * 3: idx * 3 + 3]
        res.append({"hex": f"#{r:02X}{g:02X}{b:02X}", "share": round(c / total, 2)})
    return res


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate:format=duration", "-of", "json", str(path)], capture_output=True, text=True)
    j = json.loads(r.stdout or "{}")
    st = (j.get("streams") or [{}])[0]
    num, den = (st.get("r_frame_rate", "0/1").split("/") + ["1"])[:2]
    return {"width": st.get("width"), "height": st.get("height"),
            "fps": round(float(num) / float(den or 1), 2) if float(den or 1) else 0,
            "duration": float(j.get("format", {}).get("duration", 0) or 0)}


report, data = ["# Reference study", ""], []
files = sorted(p for p in src.rglob("*") if p.is_file() and p.suffix.lower() in VID | IMG)
if not files:
    print("no images or videos found in", src)
for p in files:
    stem = re.sub(r"[^\w-]+", "_", p.stem)[:60]
    if p.suffix.lower() in IMG:
        pal = palette(p)
        data.append({"file": str(p), "kind": "image", "palette": pal})
        report += [f"## {p.name} (image)", "Colours: " + ", ".join(f"{c['hex']} {int(c['share'] * 100)}%" for c in pal), ""]
        continue
    d = out / stem
    d.mkdir(exist_ok=True)
    info = probe(p)
    dur = info["duration"]
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(p), "-vf", f"select='gt(scene,{a.scene})',showinfo", "-an", "-f", "null", "-"],
                       capture_output=True, text=True)
    cuts = [round(float(t), 2) for t in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    for k, t in enumerate(cuts[: a.max_frames]):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t + 0.15:.2f}", "-i", str(p), "-frames:v", "1",
                        "-vf", "scale=540:-2", str(d / f"cut_{k + 1:03d}_{t:07.2f}s.jpg")])
    step = 0.5 if dur <= 30 else 1.0 if dur <= 90 else 2.0
    per_sheet = 36
    n_frames = max(1, int(dur / step))
    sheets = []
    for s in range(0, n_frames, per_sheet):
        t0 = s * step
        span = min(per_sheet * step, dur - t0)
        sheet = d / f"sheet_{s // per_sheet + 1}.jpg"
        tmp = d / "_tmp"
        tmp.mkdir(exist_ok=True)
        for old in tmp.glob("*.jpg"):
            old.unlink()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.2f}", "-t", f"{span:.2f}", "-i", str(p),
                        "-vf", f"fps=1/{step},scale=240:-2", str(tmp / "f_%03d.jpg")])
        thumbs = sorted(tmp.glob("f_*.jpg"))
        if thumbs:
            tw, th = Image.open(thumbs[0]).size
            cols, pad = 6, 4
            rows = (len(thumbs) + cols - 1) // cols
            canvas = Image.new("RGB", (cols * (tw + pad) + pad, rows * (th + pad) + pad), "black")
            draw = ImageDraw.Draw(canvas)
            for k, f in enumerate(thumbs):
                x, y = pad + (k % cols) * (tw + pad), pad + (k // cols) * (th + pad)
                canvas.paste(Image.open(f), (x, y))
                t = t0 + k * step
                label = f"{int(t // 60)}:{t % 60:05.2f}"
                draw.rectangle([x, y, x + 62, y + 14], fill="black")
                draw.text((x + 3, y + 1), label, fill="white")
            canvas.save(sheet, quality=88)
            sheets.append(sheet.name)
        for f in tmp.glob("*.jpg"):
            f.unlink()
        tmp.rmdir()
    shots = [b - a_ for a_, b in zip([0.0] + cuts, cuts + [dur])]
    asl = round(sum(shots) / len(shots), 2) if shots else dur
    frames = sorted(d.glob("cut_*.jpg"))
    pal = palette(frames[len(frames) // 2]) if frames else (palette(d / sheets[0]) if sheets else [])
    data.append({"file": str(p), "kind": "video", **info, "cuts": cuts, "avg_shot_length": asl, "sheets": sheets, "palette": pal})
    report += [f"## {p.name} (video)",
               f"{info['width']}x{info['height']}, {info['fps']} fps, {dur:.1f}s",
               f"Cuts: {len(cuts)} (threshold {a.scene}); average shot length {asl}s; cuts/min {round(len(cuts) / max(dur, 1) * 60, 1)}",
               "Cut times: " + ", ".join(f"{t:.2f}" for t in cuts[:80]) + (" …" if len(cuts) > 80 else ""),
               f"Frames: `{d.name}/cut_*.jpg`; contact sheets: " + ", ".join(f"`{d.name}/{s}`" for s in sheets),
               "Colours (mid frame): " + ", ".join(f"{c['hex']} {int(c['share'] * 100)}%" for c in pal), ""]

report += ["## What to look at yourself",
           "- Fonts (family, weight, case), caption position and box, keyword colours",
           "- Layouts: full-frame speaker, split screen, speaker in a card, full-screen graphics",
           "- How text and cards enter and leave (compare consecutive sheet frames), transition types and lengths",
           "- Backgrounds, textures, shadows, corner radius; how screenshots and recordings are framed",
           "- Pacing: how long the speaker stays on screen vs graphics"]
(out / "REFERENCES.md").write_text("\n".join(report) + "\n", encoding="utf-8")
json.dump(data, open(out / "references.json", "w", encoding="utf-8"), indent=1)
print(f"{len(files)} reference files studied -> {out / 'REFERENCES.md'}")
