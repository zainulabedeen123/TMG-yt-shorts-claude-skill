"""Soft, bright electronic bed for the Meadow UI style (placeholder until a licensed track).

Measured on the reference: ~126 BPM, sits low under the voice, near mono, no big drops.
This makes: soft rounded kick, airy off-beat shaker, warm plucked chords (major 7ths), a sub that follows the roots,
a gentle pad, and short filter dips at each transition so whips breathe.

  python tools/music.py assets/music/bed.wav <dur> [--cuts 3.5,8.0,...] [--bpm 126] [--seed 2]
"""
import argparse, wave
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("dur", type=float)
ap.add_argument("--cuts", default=""); ap.add_argument("--bpm", type=float, default=126); ap.add_argument("--seed", type=int, default=2)
a = ap.parse_args()
SR = 44100; n = int(SR * (a.dur + 0.3)); t = np.arange(n) / SR
beat = 60 / a.bpm; six = beat / 4
rng = np.random.default_rng(a.seed)
cuts = [float(x) for x in a.cuts.split(",") if x]
L = np.zeros(n); R = np.zeros(n)


def add(sig, at, g=1.0, pan=0.0):
    i = int(at * SR); j = min(n, i + len(sig))
    if i < 0 or j <= i: return
    L[i:j] += sig[:j - i] * g * (1 - pan * 0.5); R[i:j] += sig[:j - i] * g * (1 + pan * 0.5)


def lp(x, c):
    a_ = np.exp(-2 * np.pi * c / SR); y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc = (1 - a_) * x[i] + a_ * acc; y[i] = acc
    return y


k_t = np.arange(int(0.28 * SR)) / SR
KICK = np.tanh(np.sin(2 * np.pi * np.cumsum(48 + 70 * np.exp(-k_t / 0.03)) / SR) * np.exp(-k_t / 0.13) * 1.3)
s_t = np.arange(int(0.07 * SR)) / SR
SHAK = np.diff(np.concatenate([[0], rng.standard_normal(len(s_t))])) * np.exp(-s_t / 0.02) * 0.3

# chord progression (Fmaj7 - Am7 - Dm9 - Cmaj7), two bars each
prog = [[174.61, 220.0, 261.63, 329.63], [220.0, 261.63, 329.63, 392.0], [146.83, 174.61, 220.0, 329.63], [130.81, 164.81, 196.0, 246.94]]
roots = [87.31, 110.0, 73.42, 65.41]


def pluck(f, d):
    tt = np.arange(int(d * SR)) / SR
    x = sum(np.sin(2 * np.pi * f * h * tt) / h ** 1.6 for h in (1, 2, 3, 4)) * np.exp(-tt / 0.22) * np.minimum(1, tt / 0.004)
    return x


bars = int(a.dur / (beat * 4)) + 1
for b in range(bars):
    ch = prog[(b // 2) % 4]; r = roots[(b // 2) % 4]
    for q in range(4):
        x = (b * 4 + q) * beat
        if x >= a.dur: break
        near_cut = any(c - beat * 0.75 <= x < c + 0.05 for c in cuts)
        if not near_cut and b >= 1: add(KICK, x, 0.55)
        add(SHAK, x + beat / 2, 0.5, 0.3)
        add(SHAK, x + beat * 0.75, 0.22, -0.3)
        # plucked chord stabs on a syncopated pattern
        if q in (0, 2) or (q == 3 and b % 2):
            for k, f in enumerate(ch):
                add(pluck(f, 0.6), x + (0.5 * beat if q == 3 else 0) + k * 0.012, 0.09, (k - 1.5) * 0.25)
        # sub follows the root on beats
        st = np.arange(int(beat * 0.9 * SR)) / SR
        if not near_cut: add(np.sin(2 * np.pi * r * st) * np.exp(-st / 0.25) * np.minimum(1, st / 0.01), x, 0.28)

pad = sum(np.sin(2 * np.pi * f * 2 * t + 0.4 * np.sin(2 * np.pi * 0.15 * t + f)) for f in (174.61, 220.0, 261.63))
pad = lp(pad, 1200) * 0.05
L += pad; R += pad
# breathe out at each cut: short duck + air
for c in cuts:
    i0, i1 = int((c - 0.25) * SR), int((c + 0.2) * SR)
    if 0 <= i0 < n:
        m = np.ones(n); seg = np.linspace(0, np.pi, max(1, min(n, i1) - i0)); m[i0:min(n, i1)] = 1 - 0.55 * np.sin(seg)
        L *= m; R *= m
mix = np.stack([L, R], 1)
fi = int(0.5 * SR); mix[:fi] *= np.linspace(0, 1, fi)[:, None]
fo = int(1.2 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = np.tanh(mix / (np.abs(mix).max() + 1e-9) * 1.2) * 0.85
with wave.open(a.out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print("ok", a.out)
