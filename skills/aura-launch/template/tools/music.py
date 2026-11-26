"""Synthesised music bed for Aura Launch (a stand-in shaped like the reference's track, not a copy of it).

Measured on the reference: G minor, 86 BPM. An airy pad + glassy pluck intro, then a half-time beat drops on the
product name ("Meet <product>"): long 808 sub notes, a soft kick, a clap on beat 3, ticking hats. The beat stops for
a moment under some lines, takes a longer pad-only breakdown later, comes back with a pitch-glide riser, and ends on
a sub tail + shimmer under the URL.

  python tools/music.py assets/music/bed.wav <dur> --drop 10.6 [--stops 15.9,23.4] [--break 25.0-28.3]
                         [--end 38.0] [--bpm 86] [--seed 4]

--drop   time of the beat drop (put it on the product name)
--stops  times where the beat drops out for one beat (under a line you want to land)
--break  start-end of a pad-only breakdown (the riser leads back in at its end)
--end    the beat stops here; only the sub tail and the shimmer remain (default dur - 3)
"""
import argparse, wave
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("dur", type=float)
ap.add_argument("--drop", type=float, required=True); ap.add_argument("--stops", default=""); ap.add_argument("--break", dest="brk", default="")
ap.add_argument("--end", type=float, default=None); ap.add_argument("--bpm", type=float, default=86.0); ap.add_argument("--seed", type=int, default=4)
a = ap.parse_args()
SR = 44100; n = int(SR * (a.dur + 0.5)); t = np.arange(n) / SR
rng = np.random.default_rng(a.seed)
B = 60.0 / a.bpm; BAR = 4 * B
end = a.end if a.end is not None else a.dur - 3.0
stops = [float(x) for x in a.stops.split(",") if x]
brk = [float(x) for x in a.brk.split("-")] if a.brk else None
L = np.zeros(n); R = np.zeros(n)

try:
    from scipy.signal import lfilter
except Exception:
    lfilter = None


def lp(x, c):
    a_ = np.exp(-2 * np.pi * c / SR)
    if lfilter is not None: return lfilter([1 - a_], [1, -a_], x)
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc = (1 - a_) * x[i] + a_ * acc; y[i] = acc
    return y


def hp(x, c): return x - lp(x, c)


def add(sig, at, g=1.0, pan=0.0):
    i = int(round(at * SR)); j = min(n, i + len(sig))
    if i < 0: sig = sig[-i:]; i = 0
    if j <= i: return
    L[i:j] += sig[:j - i] * g * (1 - pan * 0.6); R[i:j] += sig[:j - i] * g * (1 + pan * 0.6)


def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)


# G minor: Gm9 - Ebmaj7 - Bbmaj7 - F6sus, two bars each, bar grid anchored on the drop
PROG = [([55, 58, 62, 65, 69], 43), ([51, 55, 58, 62], 39), ([58, 62, 65, 69], 46), ([53, 57, 60, 62], 41)]
grid0 = a.drop - BAR * np.ceil(a.drop / BAR)          # first bar line at or before 0, so a bar starts exactly on the drop
CH = 2 * BAR


def chord_at(tt):
    return PROG[int(np.floor((tt - grid0) / CH)) % 4]


# ---- pad (whole track) + glassy plucks (intro and breakdown)
pad = np.zeros(n); k = 0
while grid0 + k * CH < a.dur + 1:
    s0 = grid0 + k * CH - 0.5; d = CH + 1.0; notes, _ = PROG[k % 4]
    i0 = max(0, int(s0 * SR)); i1 = min(n, int((s0 + d) * SR))
    if i1 > i0:
        tt = (np.arange(i1 - i0) + (i0 - int(s0 * SR))) / SR
        xf = np.minimum(1, tt / 0.8) * np.minimum(1, np.maximum(0, d - tt) / 0.8)
        p = np.zeros(i1 - i0)
        for m in notes:
            for det in (-0.1, 0.0, 0.11):
                f = mtof(m) * 2 ** (det / 12)
                p += np.sin(2 * np.pi * f * tt + rng.uniform(0, 6)) + 0.25 * np.sin(2 * np.pi * 2 * f * tt + rng.uniform(0, 6))
        pad[i0:i1] += p * xf / len(notes)
    k += 1
pad = lp(lp(pad, 1400), 2200) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.09 * t))
padg = np.where(t < a.drop, 0.16, 0.1)
if brk: padg = np.where((t >= brk[0]) & (t < brk[1]), 0.15, padg)
L += pad * padg; R += pad * padg


def pluck(f, d=0.9):
    tt = np.arange(int(d * SR)) / SR
    x = np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt / 0.12) + 0.2 * np.sin(2 * np.pi * 3 * f * tt) * np.exp(-tt / 0.05)
    return x * np.exp(-tt / 0.32) * np.minimum(1, tt / 0.002)


def pluck_run(t0, t1, gain):
    tb = t0
    while tb < t1:
        notes, _ = chord_at(tb)
        add(pluck(mtof(rng.choice(notes) + 12 * rng.choice([1, 1, 2]))), tb, gain, rng.uniform(-0.6, 0.6))
        tb += B / 2 * rng.choice([1, 1, 2, 2, 3])


pluck_run(0.3, a.drop - 0.2, 0.05)
if brk: pluck_run(brk[0], brk[1], 0.045)

# ---- drums + 808 from the drop to the end, with stops and the breakdown
def on(tt):
    if tt < a.drop - 1e-3 or tt >= end: return False
    if brk and brk[0] <= tt < brk[1]: return False
    return not any(s - 0.05 <= tt < s + B for s in stops)


def kick():
    d = 0.45; tt = np.arange(int(d * SR)) / SR
    f = 45 + 90 * np.exp(-tt / 0.03)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.18) + 0.3 * hp(rng.standard_normal(len(tt)), 2000) * np.exp(-tt / 0.004)


def clap():
    d = 0.35; tt = np.arange(int(d * SR)) / SR; nz = rng.standard_normal(len(tt))
    e = sum(np.exp(-np.maximum(0, tt - o) / 0.006) * (tt >= o) for o in (0, 0.011, 0.022)) + 0.6 * np.exp(-np.maximum(0, tt - 0.03) / 0.09) * (tt >= 0.03)
    return lp(hp(nz, 900), 6000) * e


def hat(open_=False):
    d = 0.25 if open_ else 0.06; tt = np.arange(int(d * SR)) / SR
    return hp(rng.standard_normal(len(tt)), 7000) * np.exp(-tt / (0.07 if open_ else 0.012))


def sub808(f, d):
    tt = np.arange(int(d * SR)) / SR
    x = np.sin(2 * np.pi * f * tt) + 0.18 * np.sin(2 * np.pi * 2 * f * tt)
    x = np.tanh(1.6 * x) * np.minimum(1, tt / 0.004) * np.minimum(1, np.maximum(0, d - tt) / 0.06)
    return x * (0.75 + 0.25 * np.exp(-tt / 0.3))


nb = int((a.dur - a.drop) / B) + 2
for i in range(nb):
    tb = a.drop + i * B; pos = i % 8                # 2-bar pattern in quarter notes
    if not on(tb): continue
    if pos in (0, 5): add(kick(), tb, 0.55)
    if pos in (2, 6): add(clap(), tb, 0.22, 0.1)
    if pos % 4 == 0:                                # 808 on each bar line, on the chord root, ~1.5 beats long
        _, root = chord_at(tb + 0.01)
        dd = B * (1.6 if pos == 0 else 1.2)
        if all(on(tb + x) for x in (0, dd * 0.9)): add(sub808(mtof(root), dd), tb, 0.42)
    for h in range(2):
        th = tb + h * B / 2
        if on(th): add(hat(open_=(pos == 7 and h == 1)), th, 0.06 if h else 0.08, 0.3)
    if pos == 7 and on(tb + B * 0.75): add(hat(), tb + B * 0.75, 0.05, 0.3)

# ---- drop impact, riser back in after the breakdown, end tail + shimmer
def riser(d):
    tt = np.arange(int(d * SR)) / SR
    f = 200 * 2 ** (tt / d * 3)
    return (0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) + lp(rng.standard_normal(len(tt)), 4000)) * (tt / d) ** 2


add(riser(1.4), a.drop - 1.4, 0.07)
add(sub808(mtof(43), 1.6), a.drop, 0.35)
if brk: add(riser(1.2), brk[1] - 1.2, 0.08)
_, root = chord_at(end + 0.01)
add(sub808(mtof(root), 2.6), end, 0.32)
sh = np.zeros(int(2.4 * SR)); tt = np.arange(len(sh)) / SR
for k_, m in enumerate([79, 82, 86, 89, 91]):
    i = int(k_ * 0.09 * SR); seg = tt[: len(sh) - i]
    sh[i:] += np.sin(2 * np.pi * mtof(m + 12) * seg) * np.exp(-seg / 0.6) * 0.5
add(sh, end + 0.1, 0.06, 0.2)

mix = np.stack([L, R], 1)
fi = int(0.5 * SR); mix[:fi] *= np.linspace(0, 1, fi)[:, None]
fo0 = int(min(a.dur - 0.8, end + 2.2) * SR)
if fo0 < n:
    g = np.ones(n); m_ = n - fo0; g[fo0:] = np.linspace(1, 0, m_) ** 2; mix *= g[:, None]
mix = np.tanh(mix / (np.abs(mix).max() + 1e-9) * 1.2) * 0.85
with wave.open(a.out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print("ok", a.out, f"drop {a.drop}s, bpm {a.bpm}, end {end}s")
