"""Synthesise the Doc 3D sound kit (no samples, no licences). The reference gives every camera move and object a
soft cue under the underscore: an airy roll on the cloud wipe, whooshes on the person and the frame swing, pops on the
floating labels, a deep impact on the zoom-through and when the frames land, a shimmer on the flare, brush dabs.

  python tools/sfx_make.py assets/sfx

cloud      wind roll 1.2 s (the opening cloud wipe)
whoosh     airy whoosh 0.6 s, peak 0.35 s (person in/out, tilt reveals, cuts)
swing      low swoosh 0.7 s with a wooden creak at the end (a frame swinging in)
swish      tiny swish 0.25 s (small moves, cards)
pop        soft round pop (labels, words, letters)
key        single soft key click (typed digits / letters)
type       soft keyboard run 6 s (URL typing; trimmed by the engine)
impact     deep cinematic impact 2.4 s (zoom-through, frames landing, the collapse)
whiteout   bright rising air into a soft hit 0.9 s (the white square flash)
stamp      rubber stamp thump 0.5 s
shimmer    glassy shimmer 1.6 s (flare dissolve, the glowing square)
brush      tiny bristle dab 0.15 s (hand painting)
paper      paper slide 0.6 s (photos, cards)
lens       glass clink + hum 0.8 s (the magnifier)
"""
import sys, os, wave
import numpy as np

out = sys.argv[1] if len(sys.argv) > 1 else "assets/sfx"
os.makedirs(out, exist_ok=True)
SR = 48000; rng = np.random.default_rng(41)
def t_(d): return np.arange(int(d * SR)) / SR
def env(d, a, r):
    t = t_(d); return np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / max(r, 1e-4))
def bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))
def noise(d): return rng.standard_normal(int(d * SR))
def sweep(f0, f1, d, k=6):
    t = t_(d); f = f1 + (f0 - f1) * np.exp(-t * k); return np.sin(2 * np.pi * np.cumsum(f) / SR)
def save(name, x, peak=0.8):
    x = x / (np.max(np.abs(x)) + 1e-9) * peak
    st = np.stack([x, x], 1) if x.ndim == 1 else x
    with wave.open(os.path.join(out, name + ".wav"), "w") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
def whoosh(d, peak_at, lo, hi):
    t = t_(d); e = np.exp(-((t - peak_at) / (d * 0.28)) ** 2); n = noise(d); x = np.zeros_like(n); seg = int(0.02 * SR)
    for i in range(0, len(n), seg):
        c = lo + (hi - lo) * np.exp(-((i / SR - peak_at) / (d * 0.35)) ** 2)
        x[i:i + seg] = bp(n[i:i + seg * 3], c * 0.5, c * 1.6)[:seg][: len(x) - i]
    return x * e

d = 1.2; t = t_(d); save("cloud", whoosh(d, 0.45, 200, 1800) * (1 + 0.3 * np.sin(2 * np.pi * 3 * t)) + 0.3 * bp(noise(d), 60, 300) * np.exp(-((t - 0.4) / 0.4) ** 2), 0.7)
save("whoosh", whoosh(0.6, 0.35, 400, 4000), 0.72)
d = 0.7; t = t_(d); creak = np.sin(2 * np.pi * (180 + 60 * np.sin(2 * np.pi * 9 * t)) * t) * np.exp(-((t - 0.6) / 0.05) ** 2)
save("swing", whoosh(d, 0.3, 250, 2200) + 0.25 * creak, 0.72)
save("swish", whoosh(0.25, 0.1, 1500, 8000), 0.5)
d = 0.16; save("pop", sweep(520, 190, d, 45) * env(d, 0.001, 0.035) + 0.15 * bp(noise(d), 2500, 8000) * env(d, 0.0005, 0.008), 0.6)
def click_(d=0.045, f=3200, body=700):
    return bp(noise(d), f * 0.6, f * 1.6) * env(d, 0.0008, 0.006) + 0.5 * np.sin(2 * np.pi * body * t_(d)) * env(d, 0.0005, 0.008)
save("key", click_(0.06, 3000, 650), 0.5)
Lt = 6.0; x = np.zeros(int(Lt * SR)); tt = 0.0
while tt < Lt - 0.1:
    k = click_(0.045, rng.uniform(2200, 4200), rng.uniform(500, 900)) * rng.uniform(0.4, 1.0)
    i = int(tt * SR); x[i:i + len(k)] += k[: len(x) - i]; tt += rng.uniform(0.06, 0.12)
save("type", x, 0.45)
d = 2.4; t = t_(d)
save("impact", sweep(90, 32, d, 8) * np.exp(-t * 1.8) + 0.45 * bp(noise(d), 50, 700) * np.exp(-t * 6) + 0.25 * bp(noise(d), 1200, 8000) * np.exp(-t * 45)
     + 0.2 * bp(noise(d), 100, 1500) * np.exp(-t * 1.1), 0.92)
d = 0.9; t = t_(d); rise = bp(noise(d), 2000, 12000) * (t / 0.6) ** 2 * (t < 0.6)
save("whiteout", rise + 0.8 * sweep(70, 40, d, 6) * np.exp(-np.maximum(0, t - 0.6) * 6) * (t >= 0.6), 0.75)
d = 0.5; t = t_(d); save("stamp", sweep(160, 60, d, 25) * np.exp(-t * 14) + 0.5 * bp(noise(d), 300, 3000) * np.exp(-t * 40), 0.8)
d = 1.6; t = t_(d); sh = sum(np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t * r) for f, r in ((2093, 2.2), (2637, 2.6), (3136, 3.0), (4186, 3.5), (5274, 4.0)))
save("shimmer", sh * np.minimum(1, t / 0.25) + 0.3 * bp(noise(d), 5000, 14000) * np.exp(-((t - 0.3) / 0.25) ** 2), 0.45)
d = 0.15; save("brush", bp(noise(d), 2500, 9000) * np.sin(np.pi * np.clip(t_(d) / d, 0, 1)) ** 2, 0.35)
d = 0.6; t = t_(d); save("paper", bp(noise(d), 1200, 9000) * np.sin(np.pi * np.clip(t / 0.45, 0, 1)) ** 2, 0.5)
d = 0.8; t = t_(d); save("lens", sum(np.sin(2 * np.pi * f * t) * np.exp(-t * r) for f, r in ((3520, 9), (5100, 12), (7040, 16))) + 0.25 * np.sin(2 * np.pi * 110 * t) * np.exp(-t * 3), 0.5)
print("wrote", sorted(os.listdir(out)))
