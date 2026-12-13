"""Synthesise the end-card groove (the reference's body has NO music; the music only starts on the CTA card).

  python tools/music.py assets/music/end.wav <length s> [--bpm 120] [--key A]

120 BPM, kick + clap on 2 and 4 + light hats, a sub bass on the root, and an Am7-colour synth stab (root, b3, 5, b7)
in a two-bar pattern. Starts on a downbeat with a short riser into the first kick, ends with a 0.6 s fade.
A placeholder for a licensed track: swap in a real one at the same spot if the user has one.
"""
import sys, wave, argparse
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("length", type=float)
ap.add_argument("--bpm", type=float, default=120); ap.add_argument("--key", default="A")
a = ap.parse_args()
SR = 48000; N = int(a.length * SR); L = np.zeros((N, 2)); rng = np.random.default_rng(3)
beat = 60 / a.bpm
NOTES = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
root = 55.0 * 2 ** ((NOTES[a.key] - 9) / 12)        # A1 = 55 Hz


def t_(d): return np.arange(int(d * SR)) / SR


def put(x, t, g=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N: return
    x = x[: N - i]
    L[i:i + len(x), 0] += x * g * (1 - pan); L[i:i + len(x), 1] += x * g * (1 + pan)


def bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))


def kick():
    d = 0.45; t = t_(d); f = 48 + 120 * np.exp(-t * 32)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7.5) + 0.25 * bp(rng.standard_normal(len(t)), 1500, 6000) * np.exp(-t * 180)


def clap():
    d = 0.3; n = bp(rng.standard_normal(int(d * SR)), 900, 7000); t = t_(d)
    e = sum(np.exp(-np.maximum(0, t - o) * 60) * (t >= o) for o in (0, 0.012, 0.024)) + 0.6 * np.exp(-t * 14)
    return n * e


def hat(open_=False):
    d = 0.25 if open_ else 0.05; return bp(rng.standard_normal(int(d * SR)), 7000, 15000) * np.exp(-t_(d) * (14 if open_ else 90))


def stab(freqs, d=0.42):
    t = t_(d); x = sum(np.sign(np.sin(2 * np.pi * f * t)) * 0.3 + np.sin(2 * np.pi * f * t) for f in freqs)
    x = bp(x, 150, 3500) * (1 - np.exp(-t * 300)) * np.exp(-t * 6)
    return x


def bass(f, d):
    t = t_(d); return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)) * np.minimum(1, t * 80) * np.exp(-t * 2.2)


# riser into the first downbeat (0.0 s = first kick; the riser is pre-roll baked in the first 0.5 s)
pre = 0.5
r = bp(rng.standard_normal(int(pre * SR)), 1500, 9000) * np.linspace(0, 1, int(pre * SR)) ** 2
put(r, 0.0, 0.25)
bars = int((a.length - pre) / (4 * beat)) + 1
chords = [[0, 3, 7, 10], [-2, 2, 5, 9]]        # i7 then bVII colour, 2-bar loop
for b in range(bars):
    t0 = pre + b * 4 * beat
    for k in range(4):
        tb = t0 + k * beat
        put(kick(), tb, 0.95 if k in (0, 2) else 0.0)
        if k == 2 or (k == 3 and b % 2 == 1): put(kick(), tb + beat * 0.5, 0.6)
        if k in (1, 3): put(clap(), tb, 0.55)
        for h in range(2): put(hat(open_=(h == 1 and k == 3)), tb + h * beat * 0.5, 0.18 if h == 0 else 0.12, 0.3)
    ch = chords[b % 2]
    fr = [root * 8 * 2 ** (n / 12) for n in ch]      # around A4
    for off in (0.0, 1.5, 2.5):
        put(stab(fr), t0 + off * beat, 0.16, -0.2 if off else 0.2)
    put(bass(root * 2 ** (ch[0] / 12), 3.8 * beat), t0, 0.55)
fade = int(0.6 * SR); L[-fade:] *= np.linspace(1, 0, fade)[:, None]
L /= np.max(np.abs(L)) + 1e-9; L *= 0.89
with wave.open(a.out, "w") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((L * 32767).astype(np.int16).tobytes())
print("wrote", a.out, f"{a.length:.2f} s, {a.bpm:.0f} BPM; first kick at {pre:.2f} s -> place the music {pre:.2f} s before the card starts")
