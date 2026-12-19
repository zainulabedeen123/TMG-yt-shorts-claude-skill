"""Synthesise the Clean Split sound kit (no samples, no licences): soft pops on card / icon / caption entrances,
UI ticks and clicks, all well under the voice.

  python tools/sfx_make.py assets/sfx

pop          soft bubble pop (cards, icons, phone rows)
click        soft mouse click (panel grow-ins, button presses)
tick         tiny UI tick (rows, chips, tabs)
type         soft keyboard run, trimmed to the typing length by the engine
count        rapid fine ticks for a counter
whoosh_soft  short airy swish (end-card rise)
confetti     party-popper pop + paper rustle
"""
import sys, os, wave
import numpy as np

out = sys.argv[1] if len(sys.argv) > 1 else "assets/sfx"
os.makedirs(out, exist_ok=True)
SR = 48000
rng = np.random.default_rng(11)


def t_(d): return np.arange(int(d * SR)) / SR


def env(d, a, r):
    t = t_(d); return np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / max(r, 1e-4))


def bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))


def save(name, x, peak=0.7):
    x = x / (np.max(np.abs(x)) + 1e-9) * peak
    st = np.stack([x, x], 1)
    with wave.open(os.path.join(out, name + ".wav"), "w") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())


def click_(d=0.06, f=3200, body=900):
    n = rng.standard_normal(int(d * SR))
    return bp(n, f * 0.6, f * 1.6) * env(d, 0.0008, 0.006) + 0.5 * np.sin(2 * np.pi * body * t_(d)) * env(d, 0.0005, 0.008)


save("click", np.concatenate([click_(), np.zeros(int(0.05 * SR)), 0.6 * click_(0.05, 2600, 700)]), 0.6)
save("tick", bp(rng.standard_normal(int(0.04 * SR)), 4000, 9000) * env(0.04, 0.0005, 0.004) + 0.3 * np.sin(2 * np.pi * 2400 * t_(0.04)) * env(0.04, 0.0005, 0.006), 0.5)
# typing: 6 s of irregular soft key clicks
L = 6.0; x = np.zeros(int(L * SR)); tt = 0.0
while tt < L - 0.1:
    k = click_(0.045, rng.uniform(2200, 4200), rng.uniform(500, 900)) * rng.uniform(0.4, 1.0)
    i = int(tt * SR); x[i:i + len(k)] += k[: len(x) - i]; tt += rng.uniform(0.055, 0.12)
save("type", x, 0.45)
L = 2.0; x = np.zeros(int(L * SR)); tt = 0.0; gap = 0.03
while tt < L - 0.05:
    k = bp(rng.standard_normal(int(0.02 * SR)), 5000, 10000) * env(0.02, 0.0003, 0.003)
    i = int(tt * SR); x[i:i + len(k)] += k; tt += gap; gap *= 1.035
save("count", x, 0.4)
d = 0.5; n = rng.standard_normal(int(d * SR)); sw = np.sin(np.pi * np.clip(t_(d) / d, 0, 1)) ** 2
save("whoosh_soft", bp(n, 600, 6000) * sw, 0.5)
d = 1.4; pop = bp(rng.standard_normal(int(d * SR)), 200, 5000) * env(d, 0.001, 0.03) + 0.8 * np.sin(2 * np.pi * 90 * t_(d)) * env(d, 0.001, 0.05)
rust = np.zeros(int(d * SR))
for _ in range(120):
    k = bp(rng.standard_normal(int(0.03 * SR)), 3000, 12000) * env(0.03, 0.001, 0.006) * rng.uniform(0.1, 0.5)
    i = int(rng.uniform(0.05, 1.3) * SR); rust[i:i + len(k)] += k[: len(rust) - i]
save("confetti", pop + rust * np.exp(-t_(d) * 1.6), 0.7)
d = 0.12; tt = t_(d); f = 520 * np.exp(-tt * 18) + 380
save("pop", np.sin(2 * np.pi * np.cumsum(f) / SR) * env(d, 0.002, 0.035) + 0.15 * bp(rng.standard_normal(len(tt)), 2000, 6000) * env(d, 0.0005, 0.004), 0.55)
print("wrote", sorted(os.listdir(out)))
