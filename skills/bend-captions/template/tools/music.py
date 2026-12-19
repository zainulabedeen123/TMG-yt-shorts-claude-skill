"""Synthesise the Bend Captions bed: a soft, slowly breathing A-minor pad with a low A drone, made to sit under a voice.
(The reference's bed measures as a sustained pad over a 55 Hz drone with notes around G3 / E4 / D5.)

  python tools/music.py assets/music/bed.wav <seconds> [--seed 7]

The chords move every 4 bars of 80 BPM (12 s): Am9 -> Fmaj7(#11) -> Cmaj7 -> Em7, crossfaded, with a 1.5 s fade-in and
a 2 s fade-out. build() sets its level 20 dB under the voice. Replace the file with a licensed track if you prefer.
"""
import sys, wave, argparse
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("seconds", type=float); ap.add_argument("--seed", type=int, default=7)
a = ap.parse_args()
SR = 48000; N = int(SR * a.seconds); tt = np.arange(N) / SR
rng = np.random.default_rng(a.seed)


def hz(m): return 440.0 * 2 ** ((m - 69) / 12)


CHORDS = [[45, 57, 64, 67, 71, 74],      # Am9: A2 A3 E4 G4 B4 D5
          [41, 57, 64, 65, 69, 71],      # Fmaj7#11
          [48, 55, 64, 67, 71, 72],      # Cmaj7
          [40, 55, 62, 64, 67, 71]]      # Em7
SEG = 12.0
L = np.zeros(N); R = np.zeros(N)
for ci in range(int(a.seconds // SEG) + 2):
    t0 = ci * SEG - 2.0
    w = np.clip((tt - t0) / 2.0, 0, 1) * np.clip((t0 + SEG + 2.0 - tt) / 2.0, 0, 1)
    w = np.sin(w * np.pi / 2) ** 2
    if not w.any(): continue
    for j, m in enumerate(CHORDS[ci % len(CHORDS)]):
        f = hz(m); amp = 0.22 if j == 0 else 0.12 / (1 + 0.15 * j)
        for det, pan in ((-0.07, 0.3), (0.07, 0.7)):
            ph = rng.uniform(0, 2 * np.pi)
            v = np.sin(2 * np.pi * f * (1 + det / 100) * tt + ph) + 0.25 * np.sin(4 * np.pi * f * (1 + det / 100) * tt + ph)
            lfo = 0.75 + 0.25 * np.sin(2 * np.pi * (0.07 + 0.013 * j) * tt + j)
            L += v * amp * w * lfo * (1 - pan); R += v * amp * w * lfo * pan
# low A drone (55 Hz) that breathes on the half bar
drone = np.sin(2 * np.pi * 55 * tt) * (0.55 + 0.15 * np.sin(2 * np.pi * tt / 3.0))
L += drone * 0.35; R += drone * 0.35
# soft air
air = rng.standard_normal(N); k = np.hanning(400); k /= k.sum(); air = np.convolve(air, k, "same") * 0.05
L += air; R += np.roll(air, 300)
fade = np.clip(tt / 1.5, 0, 1) * np.clip((a.seconds - tt) / 2.0, 0, 1)
st = np.stack([L * fade, R * fade], 1); st /= np.abs(st).max() + 1e-9; st *= 0.8
with wave.open(a.out, "wb") as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((st * 32767).astype(np.int16).tobytes())
print("bed ->", a.out, f"{a.seconds:.1f} s")
