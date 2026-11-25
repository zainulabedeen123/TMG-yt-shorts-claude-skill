"""Synthesise the Pop Type sound kit: airy, soft, high interface sounds (no samples, no licences).

  python tools/sfx_make.py assets/sfx

The reference stacks one small sound on almost every word and a soft whoosh on every scene change.
pop1-3   word pop-in (three pitches, rotate them)     swish    letter-cascade air (short, bright)
whoosh   scene whip (soft air, 0.45 s)                whoosh_big  heavier whip / zoom-through
ping     glassy sparkle ping (~7 kHz bell)             tick     tiny high tick (counters, flicker)
type     soft keyboard run (trimmed to the typing)    click    mouse click
thump    deep punchy slam for single big words         bubble   message bubble swoop
glitch   digital block dissolve                        riser    noise swell into a burst
boom     soft sub drop + air (burst / impact)          shimmer  glow sparkle (end card)
iris     closing swoop (circle iris)                   count    rapid ticks for counters
"""
import sys, os, wave
import numpy as np

out = sys.argv[1] if len(sys.argv) > 1 else "assets/sfx"
os.makedirs(out, exist_ok=True)
SR = 48000
rng = np.random.default_rng(5)


def t_(d): return np.arange(int(d * SR)) / SR


def env(d, a, r, curve=4.0):
    t = t_(d); return np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) * curve / max(r, 1e-4))


def onepole(x, cut):
    """Time-varying one-pole low-pass (cut may be an array)."""
    cut = np.broadcast_to(np.asarray(cut, float), x.shape)
    a = np.exp(-2 * np.pi * cut / SR); y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc = (1 - a[i]) * x[i] + a[i] * acc; y[i] = acc
    return y


def lp(x, cut): return onepole(x, cut)
def hp(x, cut): return x - onepole(x, cut)
def bp(x, lo, hi): return lp(hp(x, lo), hi)


def sine(f, d, ph=0.0):
    t = t_(d); f = np.broadcast_to(f, t.shape)
    return np.sin(2 * np.pi * np.cumsum(f) / SR + ph)


def noise(d): return rng.standard_normal(int(d * SR))


def fit(x, n):
    return np.pad(x, (0, max(0, n - len(x))))[:n]


def save(name, x, peak=0.7):
    x = np.asarray(x, float); x = x / (np.abs(x).max() + 1e-9) * peak
    fade = min(len(x), int(0.004 * SR)); x[-fade:] *= np.linspace(1, 0, fade)
    st = np.stack([x, x], 1)
    with wave.open(os.path.join(out, name + ".wav"), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())


def pop(f0):
    """Airy word pop: a quick bright noise puff with a tiny pitched blip under it."""
    d = 0.16; t = t_(d)
    air = bp(noise(d), 3500, 11000) * env(d, 0.002, 0.03, 5)
    blip = sine(f0 * (1 + 0.6 * np.exp(-t / 0.01)), d) * env(d, 0.001, 0.035, 5) * 0.35
    return air + blip


def swish():
    d = 0.22; t = t_(d); n = noise(d)
    e = np.exp(-((t - 0.07) / 0.045) ** 2)
    return hp(lp(n, 2500 + 9000 * e), 1500) * e


def whoosh(d=0.45, peak_at=0.2, width=0.1, top=6500):
    t = t_(d); n = noise(d)
    e = np.exp(-((t - peak_at) / width) ** 2)
    return hp(lp(n, 500 + top * e), 220) * e


def ping():
    d = 0.6; t = t_(d); x = np.zeros_like(t)
    for k, (f, g) in enumerate(((7040, 0.6), (5274, 0.45), (9397, 0.25))):
        st = k * 0.012; e = np.where(t >= st, np.exp(-(t - st) * 8), 0) * np.minimum(1, np.maximum(0, t - st) / 0.002)
        x += np.sin(2 * np.pi * f * t) * e * g
    return x + hp(noise(d), 8000) * env(d, 0.001, 0.05, 5) * 0.12


def tick():
    d = 0.04; return sine(np.full(int(d * SR), 9800), d) * env(d, 0.0003, 0.008) * 0.6 + hp(noise(d), 9000) * env(d, 0.0002, 0.004) * 0.5


def typing():
    d = 3.5; x = np.zeros(int(d * SR)); t = 0.02
    while t < d - 0.06:
        g = rng.uniform(0.5, 1.0); f = rng.uniform(2500, 4200)
        k = bp(noise(0.018), 1200, f) * env(0.018, 0.0004, 0.005) * g
        i = int(t * SR); x[i:i + len(k)] += k
        t += rng.uniform(0.05, 0.095)
    return x


def click():
    d = 0.08; x = np.zeros(int(d * SR))
    for at, g, f in ((0.0, 1.0, 3600), (0.03, 0.5, 4600)):
        n = bp(noise(0.01), 1600, f) * env(0.01, 0.0004, 0.003)
        i = int(at * SR); x[i:i + len(n)] += n * g
    return x


def thump():
    d = 0.45; t = t_(d)
    body = sine(48 + 110 * np.exp(-t / 0.035), d) * env(d, 0.001, 0.22, 5)
    knock = bp(noise(d), 120, 1800) * env(d, 0.0005, 0.025, 5) * 0.6
    air = hp(noise(d), 5000) * env(d, 0.001, 0.02, 5) * 0.2
    return body + knock + air


def bubble():
    d = 0.3; t = t_(d)
    f = 520 + 900 * (1 - np.exp(-t / 0.05))
    return sine(f, d) * env(d, 0.004, 0.09, 5) * 0.7 + whoosh(d, 0.06, 0.05, 5000) * 0.35


def glitch():
    d = 0.36; x = np.zeros(int(d * SR)); t = 0.0
    while t < d - 0.03:
        L = rng.uniform(0.012, 0.035); f = rng.choice([380, 760, 1520, 3040, 6080])
        sq = np.sign(sine(np.full(int(L * SR), f), L)) * 0.35 + bp(noise(L), 2000, 9000) * 0.6
        q = np.round(sq * 6) / 6
        i = int(t * SR); x[i:i + len(q)] += q[:len(x) - i] * rng.uniform(0.4, 1.0)
        t += L + rng.uniform(0.0, 0.015)
    return x * env(d, 0.002, 0.3, 2)


def riser():
    d = 1.1; t = t_(d); n = noise(d)
    e = (t / d) ** 2.2 * np.exp(-np.maximum(0, t - d + 0.05) * 60)
    return hp(lp(n, 400 + 9000 * (t / d) ** 2), 300) * e + sine(220 + 660 * (t / d) ** 2, d) * e * 0.12


def boom():
    d = 1.4; t = t_(d)
    sub = sine(38 + 70 * np.exp(-t / 0.06), d) * env(d, 0.002, 0.8, 4)
    air = lp(noise(d), 3000) * env(d, 0.002, 0.25, 5) * 0.35
    return sub + air


def shimmer():
    d = 1.2; t = t_(d); x = np.zeros_like(t)
    for k, f in enumerate((2093, 2637, 3136, 3951, 4699, 5274, 6272)):
        st = k * 0.05; e = np.where(t >= st, np.exp(-(t - st) * 4), 0) * np.minimum(1, np.maximum(0, t - st) / 0.006)
        x += np.sin(2 * np.pi * f * t) * e * (0.55 - k * 0.05)
    return x + hp(noise(d), 7000) * env(d, 0.05, 0.6, 4) * 0.1


def iris():
    d = 0.5; t = t_(d)
    return whoosh(d, 0.3, 0.12, 4500) + sine(900 - 600 * (t / d), d) * env(d, 0.25, 0.2, 4) * 0.15


def count():
    d = 1.4; x = np.zeros(int(d * SR)); t = 0.0; k = 0
    while t < d - 0.03:
        c = tick() * (0.55 + 0.45 * (k % 2)); i = int(t * SR); x[i:i + len(c)] += c[:len(x) - i]
        t += 0.05 + 0.06 * (t / d) ** 2; k += 1
    return x


for name, fn, pk in (("pop1", lambda: pop(1250), 0.5), ("pop2", lambda: pop(1480), 0.5), ("pop3", lambda: pop(1050), 0.5),
                     ("swish", swish, 0.5), ("whoosh", whoosh, 0.7), ("whoosh_big", lambda: whoosh(0.7, 0.3, 0.16, 8000), 0.8),
                     ("ping", ping, 0.45), ("tick", tick, 0.4), ("type", typing, 0.45), ("click", click, 0.6),
                     ("thump", thump, 0.85), ("bubble", bubble, 0.5), ("glitch", glitch, 0.5), ("riser", riser, 0.6),
                     ("boom", boom, 0.85), ("shimmer", shimmer, 0.4), ("iris", iris, 0.6), ("count", count, 0.4)):
    save(name, fn(), pk)
print("ok", out)
