"""Placeholder music bed (shared with the Red Italic style): 120 BPM, sustained 808 sub, hats, claps, a soft synth tone,
with split-second bass drop-outs right before each transition (they are what makes the cuts punch).

  python tools/music.py assets/music/bed.wav <duration> --drops 3.48-3.62,7.58-7.78 [--soft 30.9-32.7:0.45] [--tones 0-3.6,7.75-11.1]

--drops  windows where the whole bed is muted (0.07-0.2 s, ending on the transition)
--soft   windows played quieter for sincere lines, as start-end:gain
--tones  windows where the melodic tone plays (default: whole film)
Replace bed.wav with a real licensed track whenever the user has one; keep the same drop-outs with volume automation.
"""
import numpy as np, wave, argparse
ap = argparse.ArgumentParser()
ap.add_argument("out"); ap.add_argument("dur", type=float)
ap.add_argument("--drops", default=""); ap.add_argument("--soft", default=""); ap.add_argument("--tones", default="")
a = ap.parse_args()
sr = 44100; dur = a.dur + 0.1; n = int(sr * dur)
bpm = 120; beat = 60 / bpm; bar = 4 * beat
rng = np.random.default_rng(7)
out = np.zeros((n, 2))
def env(length, at=0.003, d=0.2):
    k = np.arange(int(length * sr)) / sr
    return np.minimum(k / at, 1) * np.exp(-k / d)
def add(sig, start, gain=1.0, pan=0.0):
    i = int(start * sr)
    if i >= n: return
    j = min(n, i + len(sig)); s = sig[:j - i] * gain
    out[i:j, 0] += s * (1 - max(pan, 0)); out[i:j, 1] += s * (1 + min(pan, 0))
notes = [43.65, 43.65, 51.91, 38.89]                      # F1 F1 Ab1 Eb1
for b in range(int(dur / bar) + 1):
    f0 = notes[b % 4]
    for hit in (0, 1.5, 2.5):
        L = beat * (1.5 if hit == 0 else 1.0); k = np.arange(int(L * sr)) / sr
        ph = 2 * np.pi * np.cumsum(f0 * (1 + 1.5 * np.exp(-k / 0.02))) / sr
        add(np.tanh(2.2 * np.sin(ph)) * np.minimum(k / 0.004, 1) * np.exp(-k / 1.2), b * bar + hit * beat, 0.55)
    for c in (1, 3):
        nz = np.convolve(rng.standard_normal(int(0.25 * sr)), [1, -0.9], "same") * env(0.25, 0.001, 0.05)
        add(nz, b * bar + c * beat, 0.18)
    for h in range(8):
        nz = np.diff(np.concatenate([[0], rng.standard_normal(int(0.06 * sr))])) * env(0.06, 0.0005, 0.012)
        add(nz, b * bar + h * beat / 2, 0.10 if h % 2 else 0.14, 0.3)
    for h in range(4):
        nz = np.diff(np.concatenate([[0], rng.standard_normal(int(0.04 * sr))])) * env(0.04, 0.0005, 0.008)
        add(nz, b * bar + 3 * beat + h * beat / 4, 0.07, -0.3)
def spans(txt): return [tuple(float(v) for v in p.split(":")[0].split("-")) + ((float(p.split(":")[1]),) if ":" in p else ()) for p in txt.split(",") if p]
for st, en in (spans(a.tones) or [(0, a.dur)]):
    L = en - st; k = np.arange(int(L * sr)) / sr
    s = (np.sin(2 * np.pi * 784 * k) + 0.5 * np.sin(2 * np.pi * 1175 * k) + 0.3 * np.sin(2 * np.pi * 392 * k)) * np.minimum(k / 0.3, 1) * np.minimum((L - k) / 0.4, 1)
    add(s * (0.85 + 0.15 * np.sin(2 * np.pi * 5 * k)), st, 0.035)
g = np.ones(n); f = int(0.008 * sr)
for st, en in [(0.0, 0.10)] + spans(a.drops):
    i, j = int(st * sr), min(n, int(en * sr)); g[i:j] = 0.06
    g[max(0, i - f):i] = np.minimum(g[max(0, i - f):i], np.linspace(1, 0.06, i - max(0, i - f)))
    g[j:j + f] = np.minimum(g[j:j + f], np.linspace(0.06, 1, len(g[j:j + f])))
g2 = np.ones(n)
for st, en, gain in spans(a.soft): g2[int(st * sr):int(en * sr)] = gain
k = int(0.15 * sr); g2 = np.convolve(g2, np.ones(k) / k, "same")
fo = int(0.5 * sr); g2[-fo:] *= np.linspace(1, 0, fo)
out *= (g * g2)[:, None]
out /= np.abs(out).max() * 1.12
with wave.open(a.out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out * 32767).astype(np.int16).tobytes())
print("ok", a.out)
