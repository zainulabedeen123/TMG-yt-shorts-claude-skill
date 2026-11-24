"""Procedural sky + meadow + river wallpaper (original artwork, no source photo).

  python tools/wallpaper.py assets/wallpaper.jpg --fmt short   (1080x2700, tall: the camera pans it vertically)
  python tools/wallpaper.py assets/wallpaper.jpg --fmt long    (2400x1700, wide)
  --seed N      a different sky and river
  --horizon F   horizon height as a fraction of the image (default 0.52)

A photo looks even better: put any sky/meadow JPG at assets/wallpaper.jpg (tall for short, wide for long)
and skip this tool. The engine only needs the horizon to sit near the middle.
"""
import argparse
import numpy as np
from PIL import Image, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument("out")
ap.add_argument("--fmt", default="short", choices=["short", "long"])
ap.add_argument("--seed", type=int, default=7)
ap.add_argument("--horizon", type=float, default=0.52)
a = ap.parse_args()
W, H = (1080, 2700) if a.fmt == "short" else (2400, 1700)
S = W / 1080 if a.fmt == "short" else H / 1500
rng = np.random.default_rng(a.seed)
f32 = np.float32


def vnoise(w, h, cw, ch, rng):
    """Smooth value noise with cell size cw x ch (bicubic upscale of a random grid)."""
    gw, gh = int(w / cw) + 4, int(h / ch) + 4
    g = (rng.random((gh, gw)) * 255).astype(np.uint8)
    im = Image.fromarray(g).resize((int(gw * cw), int(gh * ch)), Image.BICUBIC)
    return np.asarray(im, f32)[int(ch):int(ch) + h, int(cw):int(cw) + w] / 255.0


def fbm(w, h, cell, octaves, rng, gain=0.5, aspect=1.0):
    out = np.zeros((h, w), f32); amp = 1.0; tot = 0.0; c = cell
    for _ in range(octaves):
        out += amp * vnoise(w, h, max(1.5, c), max(1.5, c * aspect), rng); tot += amp; amp *= gain; c /= 2
    return out / tot


def smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1); return t * t * (3 - 2 * t)


def lerp(c0, c1, t):
    c0, c1 = np.array(c0, f32), np.array(c1, f32)
    return c0 + (c1 - c0) * np.asarray(t, f32)[..., None]


yy, xx = np.mgrid[0:H, 0:W].astype(f32)
hy = int(H * a.horizon)

# ------------------------------------------------------------------ sky gradient
t = np.clip(yy / hy, 0, 1)
sky = lerp((30, 104, 210), (88, 156, 232), smooth(0, 0.6, t))
sky = np.where((t > 0.6)[..., None], lerp((88, 156, 232), (196, 224, 247), smooth(0.6, 1.0, t)), sky)

# ------------------------------------------------------------------ cumulus clouds from soft puffs
dens = np.zeros((H, W), f32)
lit = np.zeros((H, W), f32)


def puff_cloud(cx, cy, cw, chh):
    """One cumulus: many overlapping puffs in a dome over a flat base at cy."""
    n = int(60 + cw / (6 * S))
    x0, x1 = int(max(0, cx - cw * 0.75)), int(min(W, cx + cw * 0.75))
    y0, y1 = int(max(0, cy - chh * 1.6)), int(min(H, cy + chh * 0.45))
    if x1 <= x0 or y1 <= y0: return
    sx, sy = xx[y0:y1, x0:x1], yy[y0:y1, x0:x1]
    d = np.zeros_like(sx); l = np.zeros_like(sx)
    for _ in range(n):
        u = rng.uniform(-1, 1)
        px = cx + u * cw * 0.5
        dome = np.sqrt(max(0.0, 1 - u * u))
        py = cy - rng.uniform(0.05, 1.0) * dome * chh
        r = (0.25 + 0.75 * dome) * chh * rng.uniform(0.18, 0.55)
        q = ((sx - px) ** 2 + (sy - py) ** 2) / (r * r)
        blob = np.exp(-q * 2.2)
        d = np.maximum(d, blob)
        # light from the upper left: puff top/left brighter
        l = np.maximum(l, blob * np.clip(0.75 - ((sy - py) / r) * 0.45 - ((sx - px) / r) * 0.12, 0, 1.2))
    base = smooth(cy + chh * 0.25, cy - chh * 0.05, sy)          # flat-ish bottom
    d *= base
    dens[y0:y1, x0:x1] = np.maximum(dens[y0:y1, x0:x1], d)
    lit[y0:y1, x0:x1] = np.maximum(lit[y0:y1, x0:x1], l * base)


# rows of clouds: big near the horizon band and the top, smaller between
specs = []
for row_y, size, count in ((0.10, 1.25, 2), (0.36, 0.9, 2), (0.62, 0.75, 2), (0.84, 0.5, 3), (0.96, 0.3, 5)):
    for k in range(count):
        cx = (k + rng.uniform(0.1, 0.9)) / count * W * 1.1 - W * 0.05
        cw = rng.uniform(0.7, 1.2) * size * 520 * S
        specs.append((cx, row_y * hy + rng.uniform(-40, 40) * S, cw, cw * rng.uniform(0.38, 0.55)))
for c in specs: puff_cloud(*c)
# break the edges with noise so puffs look billowy, not like discs
edge = fbm(W, H, 60 * S, 5, rng, 0.6)
dens = smooth(0.22, 0.7, dens * (0.6 + 0.8 * edge))
shade = np.clip(lit * 1.15 + (edge - 0.5) * 0.25, 0, 1)
cloud = lerp((150, 168, 196), (255, 255, 255), smooth(0.0, 0.9, shade))
cloud = cloud * (1 - 0.1 * smooth(0.6, 1, t)[..., None]) + np.array((230, 236, 244), f32) * 0.1 * smooth(0.6, 1, t)[..., None]
sky = sky * (1 - dens[..., None]) + cloud * dens[..., None]
sky = np.asarray(Image.fromarray(np.clip(sky, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6 * S)), f32)

# ------------------------------------------------------------------ meadow
g = np.clip((yy - hy) / (H - hy), 0, 1)                      # 0 at horizon, 1 at the bottom
hills = (np.sin(xx / W * np.pi * 1.4 + 0.7) * 26 + np.sin(xx / W * np.pi * 3.3 + 2) * 10) * S
col = lerp((176, 210, 104), (132, 196, 54), smooth(0, 0.25, g))
col = np.where((g > 0.25)[..., None], lerp((132, 196, 54), (70, 150, 28), smooth(0.25, 1.0, g)), col)
# light patches (wind/sun) and blades: vertically stretched noise, coarser toward the camera
patch = fbm(W, H, 260 * S, 4, rng)
blades_far = fbm(W, H, 3 * S, 2, rng, aspect=5)
blades_near = fbm(W, H, 7 * S, 2, rng, aspect=7)
blades = blades_far * (1 - g) + blades_near * g
tex = (patch - 0.5) * 0.45 + (blades - 0.5) * (0.15 + 0.55 * g)
col = col * (1 + tex[..., None])
col += np.array((40, 30, -10), f32) * np.clip(patch - 0.55, 0, 1)[..., None] * 1.5   # sunny yellow patches
haze = 1 - smooth(0, 0.1, g)
col = col * (1 - 0.4 * haze[..., None]) + np.array((200, 226, 232), f32) * 0.4 * haze[..., None]

# river: winds toward the camera, widens with perspective, reflects the sky
cx = W * 0.5 + (np.sin(g * 4.6 + a.seed * 0.7) * 0.22 + np.sin(g * 1.7 + 1.1) * 0.14) * W * (0.2 + 0.8 * g)
half = (4 + 330 * g ** 1.7) * S
dist = np.abs(xx - cx) / np.maximum(half, 1)
wob = (fbm(W, H, 30 * S, 3, rng) - 0.5) * 0.25
water = 1 - smooth(0.9, 1.0, dist + wob)
bank = smooth(0.75, 1.0, dist + wob) * (1 - smooth(1.0, 1.4, dist + wob))
ry = np.clip(2 * hy - yy.astype(int) - (hy * 0.15 * g).astype(int), 0, hy - 1)
refl = sky[ry, xx.astype(int)]
refl = np.asarray(Image.fromarray(np.clip(refl, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9 * S)), f32)
refl = refl * 0.55 + lerp((70, 130, 200), (150, 196, 236), 1 - g) * 0.45
ripple = (fbm(W, H, 14 * S, 2, rng, aspect=0.25) - 0.5) * (0.04 + 0.12 * g)
refl = refl * (1 + ripple[..., None])
ground = col * (1 - water[..., None]) + refl * water[..., None]
ground = ground * (1 - 0.35 * bank[..., None])

# soft wildflowers in the foreground
for _ in range(int(900 * S)):
    y = int(hy + (H - hy) * rng.uniform(0.45, 1.0) ** 0.6); x = int(rng.uniform(0, W))
    if water[min(y, H - 1), x] > 0.05: continue
    r = (1.2 + 3.5 * (y - hy) / (H - hy)) * S
    c = (196, 150, 226) if rng.random() < 0.65 else (250, 248, 240)
    y0, y1, x0, x1 = int(max(0, y - 2 * r)), int(min(H, y + 2 * r + 1)), int(max(0, x - 2 * r)), int(min(W, x + 2 * r + 1))
    m = np.exp(-(((xx[y0:y1, x0:x1] - x) ** 2 + (yy[y0:y1, x0:x1] - y) ** 2) / (r * r)) * 1.5)
    ground[y0:y1, x0:x1] = ground[y0:y1, x0:x1] * (1 - m[..., None]) + np.array(c, f32) * m[..., None]

line = hy + hills
mask = smooth(-1.2, 1.2, yy - line)
img = sky * (1 - mask[..., None]) + ground * mask[..., None]
out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(1.5, 50, 2))
out.save(a.out, quality=93)
print("ok", a.out, out.size)
