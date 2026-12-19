"""Synthesise the Pixel Deck sound kit (no samples, no licences). The reference puts soft UI sounds on every visible
action, well under the voice: clicks on the cursor, pops on cards and checks, short whooshes on slides and 3D flips,
a typing patter, a marker squeak, a tiny boing when the mascot hops.

  python tools/sfx_make.py assets/sfx

click     soft mouse click (cursor clicks, buttons)
send      bright two-note blip (a prompt is sent)
pop       soft round pop (cards landing, pills, tags)
tick      short bright tick with a little ring (check marks, rows)
whoosh    airy whoosh 0.45 s (slides out/in, title swaps)
flip      quick whoosh with a paper flap (a card flipping away in 3D)
type      soft keyboard run, trimmed to the typing length by the engine
marker    felt-marker squeak 0.5 s (the highlighter)
boing     tiny springy blip (the mascot hops)
draw      soft rising zip (a connector line draws)
cta       bigger pop with a sparkle (the CTA keyword)
"""
import sys, os, wave
import numpy as np

out = sys.argv[1] if len(sys.argv) > 1 else "assets/sfx"
os.makedirs(out, exist_ok=True)
SR = 48000
rng = np.random.default_rng(13)


def t_(d): return np.arange(int(d * SR)) / SR


def env(n, a, r):
    e = np.ones(n); na = max(1, int(a * SR)); nr = max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.exp(-np.linspace(0, 6, nr)); return e


def lp(x, k):
    return np.convolve(x, np.ones(k) / k, "same")


def hp(x, k):
    return x - lp(x, k)


def save(name, x, gain=0.7):
    x = x / (np.max(np.abs(x)) + 1e-9) * gain
    s = np.stack([x, x], 1)
    with wave.open(os.path.join(out, name + ".wav"), "w") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes())


def click():
    t = t_(0.09); n = len(t)
    body = np.sin(2 * np.pi * 1900 * t) * np.exp(-t * 160) + 0.6 * np.sin(2 * np.pi * 950 * t) * np.exp(-t * 90)
    nz = hp(rng.standard_normal(n), 6) * np.exp(-t * 400) * 0.5
    return body + nz


def send():
    t = t_(0.22); a = np.sin(2 * np.pi * 880 * t) * np.exp(-t * 30) * (t < 0.08)
    b = np.sin(2 * np.pi * 1320 * (t - 0.07)) * np.exp(-np.clip(t - 0.07, 0, None) * 22) * (t >= 0.07)
    return a + b * 0.9


def pop():
    t = t_(0.14); f = 520 + 900 * np.exp(-t * 60)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 38) * env(len(t), 0.002, 0.05)


def tick():
    t = t_(0.22)
    return (np.sin(2 * np.pi * 2350 * t) + 0.5 * np.sin(2 * np.pi * 3520 * t)) * np.exp(-t * 26) * env(len(t), 0.001, 0.1)


def whoosh(d=0.45):
    n = int(d * SR); x = rng.standard_normal(n)
    e = np.sin(np.linspace(0, np.pi, n)) ** 2
    y = lp(x, 6) * 0.6 + hp(lp(x, 2), 30) * 0.4
    return y * e


def flip():
    w = whoosh(0.32); t = t_(0.32)
    flap = hp(rng.standard_normal(len(t)), 4) * np.exp(-((t - 0.2) * 60) ** 2) * 0.8
    return w + flap


def typing(d=2.0):
    n = int(d * SR); y = np.zeros(n); t = 0.0
    while t < d - 0.05:
        i = int(t * SR); k = t_(0.035)
        y[i:i + len(k)] += (hp(rng.standard_normal(len(k)), 5) * 0.5 + np.sin(2 * np.pi * rng.uniform(1600, 2400) * k)) * np.exp(-k * 140) * rng.uniform(0.5, 1)
        t += rng.uniform(0.055, 0.095)
    return y


def marker():
    t = t_(0.5); n = len(t)
    f = 2600 + 500 * np.sin(2 * np.pi * 6 * t)
    sq = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25 + hp(rng.standard_normal(n), 3) * 0.6
    return sq * np.sin(np.linspace(0, np.pi, n)) ** 0.6


def boing():
    t = t_(0.2); f = 380 + 520 * (1 - np.exp(-t * 25)) + 40 * np.sin(2 * np.pi * 28 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 18) * env(len(t), 0.003, 0.08)


def draw():
    t = t_(0.35); n = len(t)
    f = 600 + 1800 * t / 0.35
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.3 + hp(rng.standard_normal(n), 4) * 0.5) * np.sin(np.linspace(0, np.pi, n))


def cta():
    p = np.concatenate([pop(), np.zeros(int(0.3 * SR))]); t = t_(len(p) / SR)
    sp = sum(np.sin(2 * np.pi * f * t) * np.exp(-np.clip(t - d, 0, None) * 12) * (t >= d) for f, d in ((2637, 0.04), (3136, 0.09), (3951, 0.14)))
    return p * 1.2 + sp * 0.25


for name, fn, g in (("click", click, 0.6), ("send", send, 0.5), ("pop", pop, 0.6), ("tick", tick, 0.45), ("whoosh", whoosh, 0.5),
                    ("flip", flip, 0.5), ("type", typing, 0.4), ("marker", marker, 0.35), ("boing", boing, 0.45), ("draw", draw, 0.35), ("cta", cta, 0.7)):
    save(name, fn(), g)
print("sound kit ->", out)
