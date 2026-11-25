"""Soft cinematic ambient bed for the Pop Type style (placeholder until a licensed track).

Measured on the reference: no beat at all. A low sustained sub/pad under the voice (~-24 dB), slow chord changes,
sparse bright bell notes (C, D, G, B, F# up to 1.5 kHz), louder swells into the big moments, and it falls away
for the final line. This makes exactly that:
  sub drone on the chord roots, warm detuned pad (Cmaj9 - Abmaj7 - Fmaj9 - G6sus, 4 s each),
  sparse glassy bells from the chord, a soft swell into each --swell time, and a short dip at each --cuts time.

  python tools/music.py assets/music/bed.wav <dur> [--cuts 2.9,5.0,...] [--swell 30.6,52.4] [--end 51.0] [--seed 3]
  --end: the bed fades out from here (the reference lets the last line play over silence + SFX). Default: dur - 1.5.
"""
import argparse, wave
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("dur", type=float)
ap.add_argument("--cuts", default=""); ap.add_argument("--swell", default=""); ap.add_argument("--end", type=float, default=None)
ap.add_argument("--seed", type=int, default=3); ap.add_argument("--chord", type=float, default=4.0)
a = ap.parse_args()
SR = 44100; n = int(SR * (a.dur + 0.5)); t = np.arange(n) / SR
rng = np.random.default_rng(a.seed)
cuts = [float(x) for x in a.cuts.split(",") if x]
swells = [float(x) for x in a.swell.split(",") if x]
end = a.end if a.end is not None else a.dur - 1.5
L = np.zeros(n); R = np.zeros(n)


def lp(x, c):
    a_ = np.exp(-2 * np.pi * c / SR); y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc = (1 - a_) * x[i] + a_ * acc; y[i] = acc
    return y


def add(sig, at, g=1.0, pan=0.0):
    i = int(at * SR); j = min(n, i + len(sig))
    if i < 0 or j <= i: return
    L[i:j] += sig[:j - i] * g * (1 - pan * 0.6); R[i:j] += sig[:j - i] * g * (1 + pan * 0.6)


# Cmaj9 - Abmaj7 - Fmaj9 - G6sus4  (roots C2 Ab1 F1 G1)
PROG = [([261.63, 329.63, 392.0, 493.88, 587.33], 65.41),
        ([207.65, 261.63, 311.13, 392.0], 51.91),
        ([174.61, 220.0, 261.63, 329.63, 392.0], 43.65),
        ([196.0, 261.63, 293.66, 329.63], 49.0)]
CH = a.chord
nch = int(a.dur / CH) + 2
pad = np.zeros(n); sub = np.zeros(n)
for k in range(nch):
    notes, root = PROG[k % 4]
    s0 = k * CH - 0.6; d = CH + 1.2
    i0 = max(0, int(s0 * SR)); i1 = min(n, int((s0 + d) * SR))
    if i1 <= i0: continue
    tt = (np.arange(i1 - i0) + (i0 - int(s0 * SR))) / SR
    xf = np.minimum(1, tt / 0.9) * np.minimum(1, np.maximum(0, d - tt) / 0.9)     # crossfade between chords
    p = np.zeros(i1 - i0)
    for f in notes:
        for det in (-0.12, 0.0, 0.13):
            ff = f * 2 ** (det / 12)
            p += np.sin(2 * np.pi * ff * tt + rng.uniform(0, 6)) + 0.3 * np.sin(2 * np.pi * ff * 2 * tt)
    pad[i0:i1] += p * xf / len(notes)
    s = np.sin(2 * np.pi * root * tt) + 0.35 * np.sin(2 * np.pi * root * 2 * tt)
    sub[i0:i1] += s * xf
pad = lp(lp(pad, 1600), 2400)
# slow breathing on the pad
pad *= 0.8 + 0.2 * np.sin(2 * np.pi * 0.11 * t)
L += pad * 0.10; R += pad * 0.10
L += sub * 0.22; R += sub * 0.22


def bell(f, d=1.6):
    tt = np.arange(int(d * SR)) / SR
    x = (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * f * 2.01 * tt) * np.exp(-tt / 0.25) + 0.15 * np.sin(2 * np.pi * f * 3.98 * tt) * np.exp(-tt / 0.1))
    return x * np.exp(-tt / 0.55) * np.minimum(1, tt / 0.003)


# sparse bells from the current chord, an octave or two up
tb = 0.8
while tb < end - 0.5:
    notes, _ = PROG[int(tb / CH) % 4]
    f = rng.choice(notes) * rng.choice([2, 2, 4])
    add(bell(f), tb, rng.uniform(0.035, 0.06), rng.uniform(-0.7, 0.7))
    tb += rng.choice([0.5, 0.75, 1.0, 1.0, 1.5])

# swells: filtered noise + pad lift into each swell time
for sw in swells:
    d = 1.6; tt = np.arange(int(d * SR)) / SR
    e = (tt / d) ** 2.5
    nz = lp(rng.standard_normal(len(tt)), 3000) * e * 0.08
    add(nz, sw - d, 1.0)
    i0, i1 = int((sw - d) * SR), int((sw + 0.3) * SR)
    if 0 <= i0 < n:
        m = np.ones(n); seg = np.linspace(0, 1, max(1, min(n, i1) - i0)); m[i0:min(n, i1)] = 1 + 0.6 * seg ** 2
        L *= m; R *= m

# short dips at cuts so the whoosh breathes
for c in cuts:
    i0, i1 = int((c - 0.18) * SR), int((c + 0.22) * SR)
    if 0 <= i0 < n:
        m = np.ones(n); seg = np.linspace(0, np.pi, max(1, min(n, i1) - i0)); m[i0:min(n, i1)] = 1 - 0.4 * np.sin(seg)
        L *= m; R *= m

mix = np.stack([L, R], 1)
fi = int(0.35 * SR); mix[:fi] *= np.linspace(0, 1, fi)[:, None]
ie = int(end * SR); fo = int(1.2 * SR)
if ie < n:
    g = np.ones(n); g[ie:ie + fo] = np.linspace(1, 0, min(fo, n - ie)); g[ie + fo:] = 0
    mix *= g[:, None]
mix = np.tanh(mix / (np.abs(mix).max() + 1e-9) * 1.1) * 0.85
with wave.open(a.out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print("ok", a.out)
