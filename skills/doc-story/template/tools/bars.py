"""Make the torn-paper chart bars: assets/img/bar_<name>.png (solid colour, ragged torn top edge, paper grain).
    python tools/bars.py [--color blue=2a5fd8 --color red=d8232a ...]"""
import sys, random, argparse
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument("--color", action="append", default=[]); a = ap.parse_args()
cols = dict(c.split("=") for c in (a.color or [])) or {"blue": "2a5fd8", "red": "d8232a"}
for name, hx in cols.items():
    W, H = 400, 1600; rnd = random.Random(hash(name) & 0xffff)
    c = tuple(int(hx[i:i + 2], 16) for i in (0, 2, 4))
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(0, H)]; x = 0
    while x < W: pts.append((x, 18 + rnd.uniform(-12, 12))); x += rnd.uniform(8, 22)
    pts += [(W, 18), (W, H)]; d.polygon(pts, fill=c + (255,))
    # white torn fibre edge just under the top
    edge = Image.new("L", (W, H), 0); ImageDraw.Draw(edge).line(pts[1:-1], fill=255, width=5)
    arr = np.array(im).astype(float); g = np.random.default_rng(3).normal(0, 7, (H, W))
    for k in range(3): arr[..., k] = np.clip(arr[..., k] + g, 0, 255)
    e = np.array(edge.filter(ImageFilter.GaussianBlur(1.2))) / 255.0
    for k in range(3): arr[..., k] = arr[..., k] * (1 - e * .8) + 245 * e * .8
    Image.fromarray(arr.astype("uint8")).save(f"assets/img/bar_{name}.png"); print("bar", name)
