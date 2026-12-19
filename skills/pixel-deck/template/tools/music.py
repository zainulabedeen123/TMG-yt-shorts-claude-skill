"""Synthesise the soft lo-fi bed that sits far under the voice for the whole video (an original placeholder; swap in
a licensed track at the same level if the user has one).

  python tools/music.py assets/music/music.wav <length s> [--bpm 103] [--key D] [--seed 5]

103 BPM, a dusty kick on 1 and the "and" of 2, a soft rim/snare on 2 and 4, a swung shaker, a round sub bass, and a
warm electric-piano chord on every bar (a ii-V-I-vi loop in the key, 7ths and 9ths) with a slow tremolo,
plus a faint vinyl hiss. Fades in over 0.4 s and out over 1.2 s. Placed at data-volume ~0.3, it lands about
25-30 dB under the voice, like the reference.
"""
import wave, argparse
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("length", type=float)
ap.add_argument("--bpm", type=float, default=103); ap.add_argument("--key", default="D"); ap.add_argument("--seed", type=int, default=5)
a = ap.parse_args()
SR = 48000; N = int(a.length * SR); L = np.zeros((N, 2)); rng = np.random.default_rng(a.seed)
beat = 60 / a.bpm; swing = 0.08 * beat
NOTES = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
root = 55.0 * 2 ** ((NOTES[a.key] - 9) / 12)        # the key's root in the A1 octave


def t_(d): return np.arange(int(d * SR)) / SR


def put(x, t, g=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N or i < 0: return
    x = x[: N - i]
    L[i:i + len(x), 0] += x * g * (1 - pan); L[i:i + len(x), 1] += x * g * (1 + pan)


def lp(x, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / (1 + (f / hi) ** 4); return np.fft.irfft(X, len(x))


def bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))


def kick():
    t = t_(0.5); f = 45 + 70 * np.exp(-t * 28)
    return lp(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6.5), 900)


def snare():
    t = t_(0.28); n = bp(rng.standard_normal(len(t)), 700, 5000) * np.exp(-t * 22)
    return lp(n + 0.4 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30), 4200)


def shaker():
    t = t_(0.09); return bp(rng.standard_normal(len(t)), 5000, 11000) * np.sin(np.pi * np.minimum(1, t / 0.09)) ** 2


def epiano(freqs, d):
    t = t_(d); x = np.zeros(len(t))
    for k, f in enumerate(freqs):
        det = 1 + (k - 2) * 0.0009
        x += (np.sin(2 * np.pi * f * det * t) + 0.22 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 6)
              + 0.08 * np.sin(2 * np.pi * 7 * f * t) * np.exp(-t * 30))
    env = (1 - np.exp(-t * 120)) * np.exp(-t * 0.9)
    trem = 1 + 0.12 * np.sin(2 * np.pi * 4.2 * t)
    return lp(x * env * trem, 2600)


def bass(f, d):
    t = t_(d); return lp(np.sin(2 * np.pi * f * t) * np.minimum(1, t * 60) * np.exp(-t * 1.4) * np.minimum(1, (d - t) * 30), 300)


# ii7 - V9 - Imaj7 - vi7 (semitones from the key root)
prog = [(2, [0, 3, 7, 10, 14]), (7, [0, 4, 10, 14]), (0, [0, 4, 7, 11, 14]), (9, [0, 3, 7, 10])]
bars = int(a.length / (4 * beat)) + 1
for b in range(bars):
    t0 = b * 4 * beat
    r, ch = prog[b % 4]
    fr = [root * 4 * 2 ** ((r + n) / 12) for n in ch]       # chord around the 3rd octave up
    put(epiano(fr, 4 * beat + 0.6), t0 + 0.02, 0.15, -0.15)
    if b % 2: put(epiano([fr[-1] * 2], 1.2), t0 + 2.5 * beat + swing, 0.06, 0.3)   # a high answer note
    put(bass(root * 2 ** (r / 12) * (1 if r < 7 else 0.5) * 2, 2 * beat), t0, 0.5)
    put(bass(root * 2 ** (r / 12) * (1 if r < 7 else 0.5) * 2, 1.6 * beat), t0 + 2.5 * beat + swing, 0.38)
    for k in range(4):
        tb = t0 + k * beat
        if k == 0: put(kick(), tb, 0.85)
        if k == 1: put(kick(), tb + 0.5 * beat + swing, 0.6)
        if k == 2 and b % 2 == 1: put(kick(), tb + 0.5 * beat + swing, 0.45)
        if k in (1, 3): put(snare(), tb, 0.32, 0.1)
        for h in range(2): put(shaker(), tb + h * (0.5 * beat + swing), 0.10 if h else 0.07, 0.35)
hiss = bp(rng.standard_normal(N), 2000, 9000) * 0.006
crack = np.zeros(N); idx = rng.integers(0, N, int(a.length * 6)); crack[idx] = rng.uniform(-0.25, 0.25, len(idx))
L[:, 0] += hiss + lp(crack, 5000); L[:, 1] += hiss[::-1] + lp(crack, 5000)
fi = int(0.4 * SR); L[:fi] *= np.linspace(0, 1, fi)[:, None]
fo = int(1.2 * SR); L[-fo:] *= np.linspace(1, 0, fo)[:, None]
L /= np.max(np.abs(L)) + 1e-9; L *= 0.89
with wave.open(a.out, "w") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((L * 32767).astype(np.int16).tobytes())
print("wrote", a.out, f"{a.length:.2f} s, {a.bpm:.0f} BPM, key {a.key}")
