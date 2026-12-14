"""Synthesise the Doc 3D underscore (a placeholder for a licensed track, no samples).

  python tools/music.py assets/music/music.wav <length s> --b <section B start s> --out-at <fade-out start s> [--key G] [--keyb D] [--bpm 120]

The reference sits about 14 dB under the voice and has two sections, then silence on the CTA:
  A (0 -> b):     a low drone on the root (G2) with a slow filter swell and a faint high glint (the minor ninth, A#4)
                  every few seconds: dark, still, curious.
  B (b -> out):   a low pulse on the second root (D2) with a semitone rub (D/D#) and soft plucks on a 120 BPM grid,
                  pairs of eighths each second, a little louder: the story moves.
  out -> +1.5 s:  fades out. Nothing after (the CTA carries only room tone and sound effects).
"""
import wave, argparse
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("length", type=float)
ap.add_argument("--b", type=float, required=True); ap.add_argument("--out-at", type=float, required=True, dest="out_at")
ap.add_argument("--key", default="G"); ap.add_argument("--keyb", default="D"); ap.add_argument("--bpm", type=float, default=120)
a = ap.parse_args()
SR = 48000; N = int(a.length * SR); L = np.zeros((N, 2)); rng = np.random.default_rng(11)
NOTES = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
def hz(note, octave): return 440 * 2 ** ((NOTES[note] - 9) / 12 + (octave - 4))
def t_(d): return np.arange(int(d * SR)) / SR
def lp(x, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / (1 + (f / hi) ** 4); return np.fft.irfft(X, len(x))
def put(x, t, g=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N: return
    x = x[: N - i]; L[i:i + len(x), 0] += x * g * (1 - pan); L[i:i + len(x), 1] += x * g * (1 + pan)

end = min(a.length, a.out_at + 1.5)
# ---- A: drone + glints
dA = a.b + 0.6; t = t_(dA); f0 = hz(a.key, 2); drone = np.zeros(len(t))
for mult, g in ((1, 1.0), (2, 0.45), (3, 0.18), (1.5, 0.25)):
    for det in (-0.15, 0.0, 0.17):
        drone += g * np.sin(2 * np.pi * (f0 * mult + det) * t + rng.uniform(0, 6.28))
swell = 0.6 + 0.4 * np.sin(2 * np.pi * t / 9.0 - 1.4) ** 2
drone = lp(drone, 380) * swell * np.minimum(1, t / 1.2) * np.clip((dA - t) / 0.6, 0, 1)
put(drone / (np.max(np.abs(drone)) + 1e-9), 0, 0.5)
g_hz = f0 * 2 ** (15 / 12) * 2          # minor-ninth glint two octaves up
tg = 1.0
while tg < a.b - 0.5:
    d = 2.4; tt = t_(d); bell = sum(np.sin(2 * np.pi * g_hz * k * tt) * np.exp(-tt * (1.6 + k)) / k for k in (1, 2, 3))
    put(bell * np.minimum(1, tt * 200), tg, 0.07, rng.uniform(-0.5, 0.5)); tg += rng.uniform(3.2, 4.4)
# ---- B: pulse + rub + plucks
dB = end - a.b; t = t_(dB); f1 = hz(a.keyb, 2)
beat = 60 / a.bpm
pulse_env = 0.55 + 0.45 * np.exp(-((t % beat) / 0.18))
pulse = (np.sin(2 * np.pi * f1 * t) + 0.5 * np.sin(2 * np.pi * f1 * 2 * t) + 0.25 * np.sin(2 * np.pi * f1 * 2 ** (1 / 12) * 2 * t))
fade = np.clip((a.out_at + 1.5 - (t + a.b)) / 1.5, 0, 1) ** 1.5
pulse = lp(pulse, 300) * pulse_env * np.minimum(1, t / 0.8) * fade
put(pulse / (np.max(np.abs(pulse)) + 1e-9), a.b, 0.55)
scale = [0, 3, 7, 10, 12, 15]
tp = a.b; k = 0
while tp < a.out_at + 1.0:
    for off in (0.44, 0.68):       # the reference's eighth-note pair in every second
        tt = t_(0.9); f = f1 * 4 * 2 ** (scale[(k * 2 + int(off * 10)) % len(scale)] / 12)
        pl = sum(np.sin(2 * np.pi * f * h * tt) * np.exp(-tt * (5 + 3 * h)) / h for h in (1, 2, 3))
        g = 0.16 * float(np.clip((a.out_at + 1.0 - (tp + off)) / 1.5, 0, 1))
        put(pl * np.minimum(1, tt * 300), tp + off, g, 0.35 if off < 0.5 else -0.35)
    tp += 2 * beat; k += 1
L /= np.max(np.abs(L)) + 1e-9; L *= 0.89
with wave.open(a.out, "w") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((L * 32767).astype(np.int16).tobytes())
print("wrote", a.out, f"{a.length:.2f} s: drone in {a.key} to {a.b:.2f}, {a.keyb} pulse to {a.out_at:.2f}, out by {end:.2f}")
