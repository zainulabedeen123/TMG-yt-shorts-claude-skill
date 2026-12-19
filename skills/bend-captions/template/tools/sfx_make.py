"""Synthesise the Bend Captions sound kit (no samples, nothing licensed).

  python tools/sfx_make.py assets/sfx

  click.wav  - the soft tick under every word (a thin broadband click, the reference's "Clicks(per_word)")
  sub.wav    - the low hit on every hard cut (a 90 -> 40 Hz sine drop, the reference's "Sub(cuts)")
  pop.wav    - a soft pop when a card appears
  whoosh.wav - an optional airy swish (not used by default: the reference has none)
"""
import sys, os, wave
import numpy as np
SR = 48000
out = sys.argv[1] if len(sys.argv) > 1 else "assets/sfx"
os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(14)


def save(name, x, peak=0.9):
    x = x / (np.abs(x).max() + 1e-9) * peak
    st = np.stack([x, x], 1)
    with wave.open(os.path.join(out, name + ".wav"), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


def t(sec): return np.arange(int(SR * sec)) / SR


def hp(x, a=0.85):
    y = np.zeros_like(x); p = 0.0; q = 0.0
    for i, v in enumerate(x): y[i] = a * (p + v - q); p = y[i]; q = v
    return y


# click: 2 ms of bright noise + a tiny 3.2 kHz ping, 25 ms decay
tt = t(0.035)
n = rng.standard_normal(len(tt)) * np.exp(-tt / 0.0025)
ping = np.sin(2 * np.pi * 3200 * tt) * np.exp(-tt / 0.006) * 0.5
save("click", hp(n * 0.8 + ping), 0.7)

# sub: exponential pitch drop with a soft click on top
tt = t(0.75)
f = 40 + 50 * np.exp(-tt / 0.09)
ph = 2 * np.pi * np.cumsum(f) / SR
sub = np.sin(ph) * (1 - np.exp(-tt / 0.004)) * np.exp(-tt / 0.28)
sub = np.tanh(sub * 1.6)
sub[: int(SR * 0.01)] += rng.standard_normal(int(SR * 0.01)) * np.exp(-t(0.01) / 0.002) * 0.25
save("sub", sub, 0.95)

# pop: short sine blip 700 -> 260 Hz with a bit of air
tt = t(0.12)
f = 260 + 440 * np.exp(-tt / 0.018)
pop = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.03)
pop += hp(rng.standard_normal(len(tt)) * np.exp(-tt / 0.008)) * 0.25
save("pop", pop, 0.8)

# whoosh: band-passed noise swell 0.35 s (optional)
tt = t(0.4)
nz = rng.standard_normal(len(tt))
env = np.sin(np.pi * np.clip(tt / 0.4, 0, 1)) ** 2
kern = np.hanning(64); kern /= kern.sum()
wh = hp(np.convolve(nz, kern, "same"), 0.95) * env
save("whoosh", wh, 0.6)
print("sound kit ->", out)
