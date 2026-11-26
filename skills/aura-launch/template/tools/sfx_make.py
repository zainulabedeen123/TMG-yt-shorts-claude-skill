"""Synthesise the Aura Launch sound kit (numpy only: no samples, no licences). Stand-ins for the reference's SFX,
matched by character and length, not copied.

  python tools/sfx_make.py assets/sfx

swell        soft airy swell into the opening cloud (0.9 s)
swoosh       short soft air swoosh: list switches, slide-outs, shrink-to-card (0.35 s)
whoosh       airy morph whoosh with a gentle pitch rise (0.6 s)
whoosh_up    rising whoosh into a giant word (0.8 s)
whoosh_soft  long quiet air bed for a camera pan (1.4 s)
riser_soft   filtered noise riser into a full-aura scene (0.8 s)
pop_soft     muted glassy pop for cards / icons arriving (0.18 s)
chime        two-note glass chime for the logo reveal (1.6 s)
tick         tiny soft keyboard tick (typing, wheel, counters) (0.05 s)
click        iOS toggle click (0.08 s)
jet          pitched jet-past: a doppler sweep of filtered noise + tone (1.5 s)
shimmer      high coin/glass shimmer for a counter landing or end (1.8 s)
"""
import sys, os, wave
import numpy as np

out = sys.argv[1] if len(sys.argv) > 1 else "assets/sfx"
os.makedirs(out, exist_ok=True)
SR = 48000
rng = np.random.default_rng(11)

try:
    from scipy.signal import lfilter
except Exception:
    lfilter = None


def t_(d): return np.arange(int(d * SR)) / SR


def lp(x, cut):
    """One-pole low-pass; `cut` may be a number or an array (time-varying)."""
    x = np.asarray(x, float)
    if np.isscalar(cut) and lfilter is not None:
        a = np.exp(-2 * np.pi * cut / SR); return lfilter([1 - a], [1, -a], x)
    cut = np.broadcast_to(np.asarray(cut, float), x.shape)
    a = np.exp(-2 * np.pi * cut / SR); y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc = (1 - a[i]) * x[i] + a[i] * acc; y[i] = acc
    return y


def hp(x, cut): return x - lp(x, cut)
def bp(x, lo, hi): return lp(hp(x, lo), hi)
def noise(d): return rng.standard_normal(int(d * SR))


def sine(f, d, ph=0.0):
    t = t_(d); f = np.broadcast_to(f, t.shape)
    return np.sin(2 * np.pi * np.cumsum(f) / SR + ph)


def shape(d, a, peak_at=None, curve=3.0):
    """Rise over a, then decay (or a bell centred on peak_at)."""
    t = t_(d)
    if peak_at is not None:
        return np.exp(-((t - peak_at) / (d * 0.28)) ** 2)
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) * curve / max(d - a, 1e-4))


def save(name, x, peak=0.7, stereo_w=0.0):
    x = np.asarray(x, float); x = x / (np.abs(x).max() + 1e-9) * peak
    fade = min(len(x), int(0.006 * SR)); x[-fade:] *= np.linspace(1, 0, fade)
    l, r = x.copy(), x.copy()
    if stereo_w:
        dl = int(0.0006 * SR); r = np.concatenate([np.zeros(dl), x[:-dl]]) * (1 - stereo_w * 0.2)
    st = np.stack([l, r], 1)
    with wave.open(os.path.join(out, name + ".wav"), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())


def air(d, lo, hi, env):
    n = noise(d); f = lo + (hi - lo) * np.linspace(0, 1, len(n)) ** 1.4
    return lp(hp(n, 300), f) * env


d = 0.9; save("swell", air(d, 600, 5000, shape(d, 0.75, curve=8)) + 0.15 * sine(np.linspace(392, 784, int(d * SR)), d) * shape(d, 0.7, curve=6), 0.55, 0.5)
d = 0.35; save("swoosh", air(d, 900, 6000, shape(d, 0, peak_at=0.16)), 0.6, 0.5)
d = 0.6; save("whoosh", air(d, 400, 7000, shape(d, 0, peak_at=0.34)) + 0.1 * sine(np.linspace(300, 900, int(d * SR)), d) * shape(d, 0, peak_at=0.34), 0.62, 0.5)
d = 0.8; save("whoosh_up", air(d, 300, 9000, shape(d, 0, peak_at=0.6)) + 0.12 * sine(np.geomspace(180, 1200, int(d * SR)), d) * shape(d, 0, peak_at=0.62), 0.62, 0.5)
d = 1.4; save("whoosh_soft", air(d, 500, 3500, shape(d, 0, peak_at=0.7)), 0.5, 0.6)
d = 0.8; save("riser_soft", air(d, 200, 8000, (t_(d) / d) ** 2.2 * np.minimum(1, (d - t_(d)) / 0.03)), 0.55, 0.5)

d = 0.18; tt = t_(d)
save("pop_soft", (np.sin(2 * np.pi * (900 + 500 * np.exp(-tt / 0.01)) * tt) * np.exp(-tt / 0.035) + 0.25 * bp(noise(d), 2000, 6000) * np.exp(-tt / 0.008)), 0.5)


def bell(f, d, dec=0.5):
    tt = t_(d)
    x = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt / 0.18) + 0.12 * np.sin(2 * np.pi * f * 5.4 * tt) * np.exp(-tt / 0.07))
    return x * np.exp(-tt / dec) * np.minimum(1, tt / 0.002)


d = 1.6; c = np.zeros(int(d * SR)); b1 = bell(1174.66, d, 0.45); b2 = bell(1567.98, d - 0.09, 0.5)   # D6 then G6
c += b1; c[int(0.09 * SR):] += 0.8 * b2; save("chime", c, 0.5, 0.6)

d = 0.05; tt = t_(d)
save("tick", bp(noise(d), 1800, 7000) * np.exp(-tt / 0.006) + 0.3 * np.sin(2 * np.pi * 2600 * tt) * np.exp(-tt / 0.004), 0.45)

d = 0.08; tt = t_(d)
save("click", bp(noise(d), 1500, 9000) * np.exp(-tt / 0.004) + 0.6 * np.sin(2 * np.pi * 1450 * tt) * np.exp(-tt / 0.01)
     + 0.4 * np.concatenate([np.zeros(int(0.028 * SR)), (np.sin(2 * np.pi * 1900 * tt) * np.exp(-tt / 0.006))[:int(d * SR) - int(0.028 * SR)]]), 0.6)

d = 1.5; tt = t_(d); pk = 0.62
dop = 1.0 + 0.35 * np.tanh((pk - tt) / 0.18)                       # pitch falls as it passes
jet = lp(hp(noise(d), 500), 2500 + 5000 * shape(d, 0, peak_at=pk)) * shape(d, 0, peak_at=pk)
jet += 0.25 * sine(420 * dop, d) * shape(d, 0, peak_at=pk) + 0.12 * sine(840 * dop, d) * shape(d, 0, peak_at=pk)
save("jet", jet, 0.62, 0.8)

d = 1.8; sh = np.zeros(int(d * SR))
for k, f in enumerate([2349.3, 3135.9, 3951.1, 4698.6, 6271.9, 3520.0, 5274.0]):
    i = int(k * 0.07 * SR); b = bell(f, d - k * 0.07, 0.35)
    sh[i:i + len(b)] += b * (0.9 - k * 0.08)
sh += 0.15 * hp(noise(d), 6000) * np.exp(-t_(d) / 0.5)
save("shimmer", sh, 0.42, 0.7)
print("sfx ->", out, sorted(f for f in os.listdir(out) if f.endswith(".wav")))
