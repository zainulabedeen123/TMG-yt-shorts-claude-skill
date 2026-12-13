"""Synthesise the Doc Story music: a dark drone bed under the story, then a 120 BPM beat on the CTA.

  python tools/music.py assets/music/music.wav <total length s> --cta <cta start s> [--key E] [--bpm 120]

Bed (0 -> cta): a low pad on the root and major third (the reference sits on E2 + G#2, ~82/103 Hz) with a slow
filter swell, a sub rumble and a faint air layer; no beat. It fades in over 1.5 s and ducks out over 0.4 s at the CTA.
CTA (cta -> end): kick on every beat, offbeat hats, a clap on 2 and 4 and a sub bass on the root, 0.6 s fade at the end.
A placeholder for a licensed track: swap in a real one at the same spot if the user has one.
"""
import wave, argparse
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("length", type=float)
ap.add_argument("--cta", type=float, required=True); ap.add_argument("--key", default="E"); ap.add_argument("--bpm", type=float, default=120)
a = ap.parse_args()
SR = 48000; N = int(a.length * SR); L = np.zeros((N, 2)); rng = np.random.default_rng(5)
NOTES = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
root = 41.2 * 2 ** ((NOTES[a.key] - 4) / 12)          # E1 = 41.2 Hz


def t_(d): return np.arange(int(d * SR)) / SR


def lp(x, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / (1 + (f / hi) ** 4); return np.fft.irfft(X, len(x))


def bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))


def put(x, t, g=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N: return
    x = x[: N - i]; L[i:i + len(x), 0] += x * g * (1 - pan); L[i:i + len(x), 1] += x * g * (1 + pan)


# ---------------- bed
cta = min(a.cta, a.length); nb = int(cta * SR); t = np.arange(nb) / SR
pad = np.zeros(nb)
for semis, g in ((12, 1.0), (16, 0.7), (19, 0.45), (24, 0.35), (28, 0.2)):   # E2, G#2, B2, E3, G#3
    f = root * 2 ** (semis / 12)
    for det in (-0.12, 0.0, 0.13):
        ph = rng.uniform(0, 2 * np.pi)
        saw = sum(np.sin(2 * np.pi * k * (f + det) * t + ph * k) / k for k in range(1, 7))
        pad += g * saw / 3
swell = 0.55 + 0.45 * np.sin(2 * np.pi * t / 11.0 - 1.2) ** 2
pad = lp(pad, 420) * swell
sub = np.sin(2 * np.pi * root * 2 * t) * 0.35 * (0.8 + 0.2 * np.sin(2 * np.pi * t / 7))
air = bp(rng.standard_normal(nb), 2500, 9000) * 0.02 * swell
bed = pad + sub + air
fin = np.minimum(1, t / 1.5); fout = np.clip((cta - t) / 0.4, 0, 1)
bed *= fin * fout; bed /= np.max(np.abs(bed)) + 1e-9
L[:nb, 0] += bed * 0.42; L[:nb, 1] += bed * 0.42 * np.roll(np.ones(nb), 1)


# ---------------- CTA beat
def kick():
    d = 0.42; tt = t_(d); f = 46 + 130 * np.exp(-tt * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 7.5) + 0.2 * bp(rng.standard_normal(len(tt)), 1500, 6000) * np.exp(-tt * 180)


def hat(d=0.05): return bp(rng.standard_normal(int(d * SR)), 7000, 15000) * np.exp(-t_(d) * 90)


def clap():
    d = 0.28; n = bp(rng.standard_normal(int(d * SR)), 900, 7000); tt = t_(d)
    return n * (sum(np.exp(-np.maximum(0, tt - o) * 60) * (tt >= o) for o in (0, 0.012, 0.024)) + 0.5 * np.exp(-tt * 14))


beat = 60 / a.bpm; tb = cta; k = 0
while tb < a.length - 0.05:
    put(kick(), tb, 0.9)
    put(hat(), tb + beat / 2, 0.22, 0.3)
    if k % 2 == 1: put(clap(), tb, 0.45)
    if k % 4 == 0:
        d = 4 * beat * 0.95; tt = t_(d)
        put((np.sin(2 * np.pi * root * 2 * tt) + 0.3 * np.sin(4 * np.pi * root * 2 * tt)) * np.minimum(1, tt * 60) * np.exp(-tt * 1.2), tb, 0.5)
    tb += beat; k += 1
fade = int(0.6 * SR); L[-fade:] *= np.linspace(1, 0, fade)[:, None]
L /= np.max(np.abs(L)) + 1e-9; L *= 0.89
with wave.open(a.out, "w") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((L * 32767).astype(np.int16).tobytes())
print("wrote", a.out, f"{a.length:.2f} s: drone bed in {a.key} to {cta:.2f} s, then {a.bpm:.0f} BPM beat")
