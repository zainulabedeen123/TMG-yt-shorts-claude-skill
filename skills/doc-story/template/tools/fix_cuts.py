"""One-off asset prep for the worked example (kept for reference)."""
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as nd
I = "assets/img/"

def largest(path, out=None, thr=40):
    im = Image.open(path).convert("RGBA"); a = np.array(im)
    m = a[..., 3] > thr; lab, n = nd.label(m)
    if n > 1:
        sizes = nd.sum(m, lab, range(1, n + 1)); keep = lab == (np.argmax(sizes) + 1)
        keep = nd.binary_dilation(keep, iterations=3); a[..., 3] = np.where(keep, a[..., 3], 0)
    a[..., 3] = np.where(a[..., 3] > thr, a[..., 3], 0)
    im = Image.fromarray(a); im.crop(im.getchannel("A").getbbox()).save(out or path)

largest(I + "cut_elop3.png")
# elop holding the phone: drop the bystander on the left
im = Image.open(I + "cut_elop_lumia_b.png"); w, h = im.size; im.crop((int(w * .17), 0, w, h)).save(I + "cut_elop_lumia_b.png"); largest(I + "cut_elop_lumia_b.png")
largest(I + "cut_lumia.png", thr=140)
for n in ("ballmer3", "jobs2", "hand", "e71", "n5800", "n3310"): largest(I + f"cut_{n}.png")

# tower: the example plate's tower outline, traced by hand (a colour key leaks into the clouds)
ph = Image.open(I + "tower.jpg").convert("RGB"); k = ph.width / 386
poly = [(88, 338), (190, 241), (303, 338), (337, 592), (205, 690), (52, 592)]
mk = Image.new("L", ph.size, 0); ImageDraw.Draw(mk).polygon([(x * k, y * k) for x, y in poly], fill=255)
mk.filter(ImageFilter.GaussianBlur(1.5)).save(I + "mask_tower.png")
rgba = ph.convert("RGBA"); rgba.putalpha(mk); rgba.save(I + "cut_tower_full.png")

# earth: circular cut-out
e = Image.open(I + "earth.jpg").convert("RGB"); g = np.array(e.convert("L")) > 18
ys, xs = np.nonzero(g); cx, cy = xs.mean(), ys.mean(); r = max(xs.max() - xs.min(), ys.max() - ys.min()) / 2 * 0.915   # the photo's dark limb reads as a black ring otherwise
mk = Image.new("L", e.size, 0); ImageDraw.Draw(mk).ellipse((cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4), fill=255)
e = e.convert("RGBA"); e.putalpha(mk.filter(ImageFilter.GaussianBlur(2))); e = e.crop(mk.getbbox()); e.thumbnail((1600, 1600)); e.save(I + "earth_cut.png")
print("ok", e.size)
