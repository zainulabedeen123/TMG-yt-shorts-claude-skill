"""Synthesise the Clean Split music bed: a bright, light, stock-style tech groove that runs under the whole video.

  python tools/music.py assets/music/bed.wav <length s> [--bpm 124] [--key A]

124 BPM, A minor colour: a soft four-on-the-floor kick, off-beat hats, a clap on 2 and 4 from bar 3, a plucked
eighth-note arpeggio (i - VI - III - VII), a warm pad and a sub bass. It enters with a one-bar filtered intro and ends
with a 1 s fade. The engine sets its level 18 dB under the voice. A placeholder for a licensed track: swap in a real
one (same file name) if the user has one.
"""
import wave, argparse
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("length", type=float)
ap.add_argument("--bpm", type=float, default=124); ap.add_argument("--key", default="A")
a = ap.parse_args()
SR = 48000; N = int(a.length * SR); L = np.zeros((N, 2)); rng = np.random.default_rng(5)
beat = 60 / a.bpm
NOTES = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
root = 55.0 * 2 ** ((NOTES[a.key] - 9) / 12)


def t_(d): return np.arange(int(d * SR)) / SR


def put(x, t, g=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N: return
    x = x[: N - i]
    L[i:i + len(x), 0] += x * g * (1 - pan); L[i:i + len(x), 1] += x * g * (1 + pan)


def bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))


def kick():
    t = t_(0.35); f = 50 + 90 * np.exp(-t * 35)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


def clap():
    d = 0.25; t = t_(d); n = bp(rng.standard_normal(len(t)), 1200, 7000)
    return n * (sum(np.exp(-np.maximum(0, t - o) * 70) * (t >= o) for o in (0, 0.011, 0.022)) + 0.4 * np.exp(-t * 18))


def hat():
    d = 0.06; return bp(rng.standard_normal(int(d * SR)), 8000, 15000) * np.exp(-t_(d) * 70)


def pluck(f, d=0.3):
    t = t_(d); x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t)
    return x * (1 - np.exp(-t * 400)) * np.exp(-t * 11)


def pad(freqs, d):
    t = t_(d); x = sum(np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 0.3 * t)) + 0.5 * np.sin(2 * np.pi * f * 1.003 * t) for f in freqs)
    env = np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.4)
    return x * env


def bass(f, d):
    t = t_(d); return np.sin(2 * np.pi * f * t) * np.minimum(1, t * 60) * np.exp(-t * 1.5)


# i - VI - III - VII  (Am F C G), one chord per bar
prog = [[0, 3, 7], [-4, 0, 3], [3, 7, 10], [-2, 2, 5]]
bars = int(a.length / (4 * beat)) + 1
for b in range(bars):
    t0 = b * 4 * beat; ch = prog[b % 4]; intro = b == 0
    put(pad([root * 4 * 2 ** (n / 12) for n in ch], 4 * beat), t0, 0.05)
    put(bass(root * 2 ** (ch[0] / 12), 4 * beat), t0, 0.0 if intro else 0.5)
    arp = [ch[0], ch[1], ch[2], ch[1] + 12, ch[2], ch[1], ch[0] + 12, ch[2]]
    for k in range(8):
        f = root * 8 * 2 ** (arp[k] / 12)
        put(pluck(f), t0 + k * beat / 2, 0.11 if intro else 0.16, 0.25 if k % 2 else -0.25)
    if intro: continue
    for k in range(4):
        tb = t0 + k * beat
        put(kick(), tb, 0.8)
        put(hat(), tb + beat / 2, 0.16, 0.3)
        if k in (1, 3) and b >= 2: put(clap(), tb, 0.32)
fade = int(1.0 * SR); L[-fade:] *= np.linspace(1, 0, fade)[:, None]
L /= np.max(np.abs(L)) + 1e-9; L *= 0.89
with wave.open(a.out, "w") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((L * 32767).astype(np.int16).tobytes())
print("wrote", a.out, f"{a.length:.2f} s, {a.bpm:.0f} BPM")
