"""Synthesise the Doc Story sound kit (no samples, no licences). In the reference every cut and every on-screen action
gets its own cue under a quiet drone: impacts on reveals, whooshes on whips, ticks on stop-motion swaps, a glitch zap
on the flash frames, a big hit on the turning point.

  python tools/sfx_make.py assets/sfx

boom       deep cinematic impact (title cards, big numbers, the "2014" tag)
hit_big    the turning-point hit: boom + metallic slam + long tail ("It still failed")
thud       short low thud (handshakes, paper landing, people arriving)
whoosh     airy whoosh 0.6 s, peak at 0.35 s (whips, disc wipes, pushes)
whip       fast whip 0.3 s (horizontal whip pans)
swish      tiny swish 0.25 s (stickers, small moves)
tick       sharp high tick (stop-motion phone swaps, sticker pops)
pop        soft pop (word pops, tags)
glitch     digital zap 0.25 s (flash frames)
paper      paper slide + rustle 0.7 s (documents, page curls)
marker     felt-marker squeak-drag 2 s (highlighter), trimmed by the engine
burn       crackle + flame whoosh 1.2 s (burn-hole transition)
riser      noise riser 1.5 s, ends on its last sample (lead into a big hit)
type       soft keyboard run 6 s (URL typing), trimmed by the engine
"""
import sys, os, wave
import numpy as np

out = sys.argv[1] if len(sys.argv) > 1 else "assets/sfx"
os.makedirs(out, exist_ok=True)
SR = 48000
rng = np.random.default_rng(23)


def t_(d): return np.arange(int(d * SR)) / SR


def env(d, a, r):
    t = t_(d); return np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / max(r, 1e-4))


def bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))


def save(name, x, peak=0.8):
    x = x / (np.max(np.abs(x)) + 1e-9) * peak
    st = np.stack([x, x], 1) if x.ndim == 1 else x
    with wave.open(os.path.join(out, name + ".wav"), "w") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())


def sweep(f0, f1, d, k=6):
    t = t_(d); f = f1 + (f0 - f1) * np.exp(-t * k); return np.sin(2 * np.pi * np.cumsum(f) / SR)


def noise(d): return rng.standard_normal(int(d * SR))


def boom(d=2.2):
    t = t_(d)
    sub = sweep(95, 34, d, 9) * np.exp(-t * 2.0)
    body = bp(noise(d), 60, 900) * np.exp(-t * 7)
    crack = bp(noise(d), 1500, 9000) * np.exp(-t * 60)
    return sub * 1.0 + body * 0.5 + crack * 0.35


save("boom", boom(), 0.9)
d = 3.2; t = t_(d)
metal = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * r) for f, r in ((311, 3.0), (467, 4.0), (733, 5.5), (1187, 7.0)))
tail = bp(noise(d), 80, 2500) * np.exp(-t * 1.4)
save("hit_big", boom(d) * 1.1 + 0.18 * metal + 0.3 * tail, 0.95)
d = 0.6; save("thud", sweep(140, 50, d, 18) * np.exp(-t_(d) * 9) + 0.25 * bp(noise(d), 200, 2000) * np.exp(-t_(d) * 30), 0.8)


def whoosh(d, peak_at, lo, hi):
    t = t_(d); e = np.exp(-((t - peak_at) / (d * 0.28)) ** 2)
    n = noise(d); x = np.zeros_like(n)
    seg = int(0.02 * SR)
    for i in range(0, len(n), seg):           # moving band-pass: rises then falls
        c = lo + (hi - lo) * np.exp(-((i / SR - peak_at) / (d * 0.35)) ** 2)
        x[i:i + seg] = bp(n[i:i + seg * 3], c * 0.5, c * 1.6)[:seg][: len(x) - i]
    return x * e


save("whoosh", whoosh(0.6, 0.35, 500, 4500), 0.75)
save("whip", whoosh(0.3, 0.14, 900, 7000), 0.75)
save("swish", whoosh(0.25, 0.1, 1500, 8000), 0.5)
d = 0.05; save("tick", bp(noise(d), 6000, 12000) * env(d, 0.0004, 0.004) + 0.4 * np.sin(2 * np.pi * 3100 * t_(d)) * env(d, 0.0004, 0.006), 0.6)
d = 0.18; save("pop", sweep(420, 160, d, 40) * env(d, 0.001, 0.04) + 0.2 * bp(noise(d), 2000, 7000) * env(d, 0.0005, 0.01), 0.6)
d = 0.25; t = t_(d)
g = np.sign(np.sin(2 * np.pi * 180 * t)) * 0.5 + np.sign(np.sin(2 * np.pi * 2300 * t * (1 + 0.3 * np.sin(2 * np.pi * 30 * t)))) * 0.4
g = np.round(g * 4) / 4 * (np.floor(t * 40) % 2 * 0.5 + 0.5)
save("glitch", g * env(d, 0.001, 0.12) + 0.4 * bp(noise(d), 3000, 12000) * env(d, 0.001, 0.05), 0.55)
d = 0.7; t = t_(d); sl = bp(noise(d), 1200, 9000) * np.sin(np.pi * np.clip(t / 0.45, 0, 1)) ** 2
ru = np.zeros_like(t)
for _ in range(40):
    k = bp(noise(0.03), 2500, 11000) * env(0.03, 0.001, 0.006) * rng.uniform(0.2, 0.6)
    i = int(rng.uniform(0.0, 0.6) * SR); ru[i:i + len(k)] += k[: len(ru) - i]
save("paper", sl * 0.6 + ru, 0.55)
d = 2.0; t = t_(d); sq = np.sin(2 * np.pi * (1900 + 300 * np.sin(2 * np.pi * 3 * t)) * t) * 0.15
save("marker", (bp(noise(d), 1800, 7000) * 0.6 + sq) * (0.7 + 0.3 * np.sin(2 * np.pi * 5 * t) ** 2) * env(d, 0.03, 3), 0.4)
d = 1.2; t = t_(d); cr = np.zeros_like(t)
for _ in range(160):
    k = bp(noise(0.012), 2000, 12000) * env(0.012, 0.0003, 0.002) * rng.uniform(0.2, 1.0)
    i = int(rng.uniform(0, 1.1) * SR); cr[i:i + len(k)] += k[: len(cr) - i]
save("burn", cr * 0.8 + whoosh(d, 0.55, 300, 2500) * 1.2, 0.7)
d = 1.5; t = t_(d); save("riser", bp(noise(d), 800, 10000) * (t / d) ** 2.5 + 0.3 * sweep(60, 300, d, -1.2) * (t / d) ** 2, 0.6)


def click_(d=0.045, f=3200, body=700):
    return bp(noise(d), f * 0.6, f * 1.6) * env(d, 0.0008, 0.006) + 0.5 * np.sin(2 * np.pi * body * t_(d)) * env(d, 0.0005, 0.008)


L = 6.0; x = np.zeros(int(L * SR)); tt = 0.0
while tt < L - 0.1:
    k = click_(0.045, rng.uniform(2200, 4200), rng.uniform(500, 900)) * rng.uniform(0.4, 1.0)
    i = int(tt * SR); x[i:i + len(k)] += k[: len(x) - i]; tt += rng.uniform(0.06, 0.12)
save("type", x, 0.45)
print("wrote", sorted(os.listdir(out)))
