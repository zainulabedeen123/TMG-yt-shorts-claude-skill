"""Synthesise the Meadow UI sound kit: short, soft, near-mono interface sounds (no samples, no licences).

  python tools/sfx_make.py assets/sfx

click    soft mouse click              shimmer  glassy sparkle for halftone ripples
whip     airy whoosh for scene whips   swoosh   longer rising air for the curtain lift
pop      bubble pop for elements       tick     tiny tick for small pills/chips
typing   soft keyboard run (trimmed)   puff     dissolve (noise burst + sparkle)
chime    success (Connected / Post)    drop     file landing (soft thud + tick)
notify   notification two-note ding    heart    like pop
toggle   switch flip                   count    rapid ticks for counters
"""
import sys, os, wave
import numpy as np

out = sys.argv[1] if len(sys.argv) > 1 else "assets/sfx"
os.makedirs(out, exist_ok=True)
SR = 48000
rng = np.random.default_rng(3)


def t_(d): return np.arange(int(d * SR)) / SR


def env(d, a, r, curve=4.0):
    t = t_(d); e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) * curve / max(r, 1e-4))
    return e


def lp(x, cut):
    a = np.exp(-2 * np.pi * cut / SR); y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc = (1 - a) * x[i] + a * acc; y[i] = acc
    return y


def hp(x, cut): return x - lp(x, cut)


def bp(x, lo, hi): return lp(hp(x, lo), hi)


def sine(f, d, ph=0.0):
    t = t_(d); f = np.broadcast_to(f, t.shape)
    return np.sin(2 * np.pi * np.cumsum(f) / SR + ph)


def save(name, x, peak=0.7):
    x = np.asarray(x, float); x = x / (np.abs(x).max() + 1e-9) * peak
    fade = min(len(x), int(0.004 * SR)); x[-fade:] *= np.linspace(1, 0, fade)
    st = np.stack([x, x], 1)
    with wave.open(os.path.join(out, name + ".wav"), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())


def noise(d): return rng.standard_normal(int(d * SR))


# click: two tiny filtered transients (press + release)
def click():
    d = 0.09; x = np.zeros(int(d * SR))
    for at, g, f in ((0.0, 1.0, 3200), (0.035, 0.55, 4200)):
        n = bp(noise(0.012), 1500, f) * env(0.012, 0.0005, 0.004)
        b = sine(np.full(int(0.012 * SR), 1900), 0.012) * env(0.012, 0.0003, 0.003) * 0.6
        i = int(at * SR); x[i:i + len(n)] += (n + b) * g
    return x


def shimmer():
    d = 0.55; t = t_(d); x = np.zeros_like(t)
    for k, f in enumerate((2637, 3136, 3951, 4699, 5274)):
        st = k * 0.035; e = np.where(t >= st, np.exp(-(t - st) * 9), 0) * np.minimum(1, np.maximum(0, t - st) / 0.004)
        x += np.sin(2 * np.pi * f * t) * e * (0.6 - k * 0.07)
    x += hp(noise(d), 6000) * env(d, 0.01, 0.2, 5) * 0.15
    return x


def whip():
    d = 0.5; t = t_(d); n = noise(d)
    e = np.exp(-((t - 0.2) / 0.11) ** 2)
    cut = 600 + 5200 * np.exp(-((t - 0.2) / 0.12) ** 2)
    y = np.zeros_like(n); acc = 0.0
    for i in range(len(n)):
        a = np.exp(-2 * np.pi * cut[i] / SR); acc = (1 - a) * n[i] + a * acc; y[i] = acc
    return hp(y, 180) * e


def swoosh():
    d = 0.75; t = t_(d); n = noise(d)
    e = np.minimum(1, t / 0.45) ** 2 * np.exp(-np.maximum(0, t - 0.5) * 12)
    cut = 300 + 4500 * (t / d) ** 1.5
    y = np.zeros_like(n); acc = 0.0
    for i in range(len(n)):
        a = np.exp(-2 * np.pi * cut[i] / SR); acc = (1 - a) * n[i] + a * acc; y[i] = acc
    return hp(y, 150) * e


def pop():
    d = 0.14; t = t_(d)
    f = 420 + 900 * np.exp(-t / 0.012)
    return sine(f, d) * env(d, 0.001, 0.05, 5) + bp(noise(d), 2000, 6000) * env(d, 0.0005, 0.006) * 0.25


def tick():
    d = 0.05; return sine(np.full(int(d * SR), 2600), d) * env(d, 0.0005, 0.012) * 0.8 + bp(noise(d), 3000, 8000) * env(d, 0.0003, 0.004) * 0.4


def typing():
    d = 3.2; x = np.zeros(int(d * SR)); t = 0.02
    while t < d - 0.06:
        g = rng.uniform(0.55, 1.0); f = rng.uniform(2200, 3400)
        k = bp(noise(0.02), 900, f) * env(0.02, 0.0004, 0.006) * g
        i = int(t * SR); x[i:i + len(k)] += k
        t += rng.uniform(0.055, 0.105)
    return x


def puff():
    d = 0.6; t = t_(d)
    n = bp(noise(d), 800, 7000) * env(d, 0.005, 0.18, 6)
    sh = np.pad(shimmer(), (0, max(0, len(t) - int(0.55 * SR))))[:len(t)]
    return n * 0.7 + sh * 0.4


def chime():
    d = 0.8; t = t_(d); x = np.zeros_like(t)
    for st, f in ((0.0, 1318.5), (0.07, 1975.5)):
        e = np.where(t >= st, np.exp(-(t - st) * 5.5), 0) * np.minimum(1, np.maximum(0, t - st) / 0.003)
        x += (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 2 * t)) * e
    return x


def drop():
    d = 0.25; t = t_(d)
    th = sine(120 + 80 * np.exp(-t / 0.02), d) * env(d, 0.001, 0.07, 5)
    return th * 0.9 + np.pad(tick(), (int(0.01 * SR), len(t)))[:len(t)] * 0.5


def notify():
    d = 0.7; t = t_(d); x = np.zeros_like(t)
    for st, f in ((0.0, 1567.98), (0.12, 2093.0)):
        e = np.where(t >= st, np.exp(-(t - st) * 7), 0) * np.minimum(1, np.maximum(0, t - st) / 0.002)
        x += np.sin(2 * np.pi * f * t) * e
    return x


def heart():
    d = 0.3; t = t_(d)
    return sine(600 + 700 * np.minimum(1, t / 0.06), d) * env(d, 0.002, 0.08, 5) * 0.8


def toggle():
    d = 0.1; x = np.zeros(int(d * SR))
    for at, f in ((0.0, 2000), (0.03, 2800)):
        k = sine(np.full(int(0.02 * SR), f), 0.02) * env(0.02, 0.0003, 0.005); i = int(at * SR); x[i:i + len(k)] += k
    return x


def count():
    d = 1.2; x = np.zeros(int(d * SR)); t = 0.0; k = 0
    while t < d - 0.03:
        c = tick() * (0.5 + 0.5 * (k % 2)); i = int(t * SR); x[i:i + len(c)] += c[:len(x) - i]
        t += 0.045 + 0.05 * (t / d) ** 2; k += 1
    return x


for name, fn, pk in (("click", click, 0.6), ("shimmer", shimmer, 0.45), ("whip", whip, 0.7), ("swoosh", swoosh, 0.65), ("pop", pop, 0.55),
                     ("tick", tick, 0.4), ("typing", typing, 0.45), ("puff", puff, 0.55), ("chime", chime, 0.45), ("drop", drop, 0.6),
                     ("notify", notify, 0.45), ("heart", heart, 0.5), ("toggle", toggle, 0.5), ("count", count, 0.4)):
    save(name, fn(), pk)
print("ok", out)
