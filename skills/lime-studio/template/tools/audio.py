"""Synth music (high-energy, G minor, 126 BPM) + SFX for the Lime Studio bank short, then mix + master.
Writes music.wav, sfx.wav, voice_mix.wav (stems, post-gain) and mix.wav (mastered, -14 LUFS)."""
import json, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfilt
SR = 48000; DUR = 55.2; N = int(SR * DUR)
rng = np.random.default_rng(7)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'lp', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'hp', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'bp', fs=SR, output='sos'), x)
def put(buf, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf): return
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(buf) - i); buf[i:i + n] += g * x[:n]
def env(n, a=0.002, d=0.2):
    t = np.arange(n) / SR; e = np.exp(-t / d); k = int(a * SR)
    if k: e[:k] *= np.linspace(0, 1, k)
    return e
def db(x): return 10 ** (x / 20)

# ---------------- music ----------------
BPM = 126; B = 60 / BPM; S16 = B / 4
# sections (t0, t1, energy): 0 intro filtered, 1 full, 2 break(no kick), 3 half, 4 out
T_u1, T_u5, T_th2, T_u6, T_u8, T_th3, T_u9 = 5.995, 26.70, 29.305, 34.269, 43.239, 44.979, 49.367
# grid starts so the downbeat lands on the first drop
G0 = T_u1 - 3 * 4 * B  # 3 bars of intro before the drop
def section(t):
    if t < T_u1: return 'intro'
    if t < T_u5: return 'full'
    if t < T_th2: return 'break'
    if t < T_u6: return 'half'
    if t < T_u8: return 'full'
    if t < T_u9: return 'build'
    return 'full'
chords = [[55, 58, 62], [51, 55, 58], [58, 62, 65], [53, 57, 60]]  # Gm Eb Bb F (midi)
mf = lambda m: 440 * 2 ** ((m - 69) / 12)
kick = np.zeros(N); hats = np.zeros(N); clap = np.zeros(N); bass = np.zeros(N); arp = np.zeros(N); pad = np.zeros(N)
def mk_kick():
    n = int(.42 * SR); t = np.arange(n) / SR
    f = 46 + 110 * np.exp(-t / .045); ph = 2 * np.pi * np.cumsum(f) / SR
    k = np.sin(ph) * env(n, .001, .16) + .5 * np.tanh(3 * np.sin(ph)) * env(n, .001, .05)
    k[:200] += rng.standard_normal(200) * .3 * np.linspace(1, 0, 200)
    return np.tanh(1.4 * k)
KICK = mk_kick()
def mk_hat(d=.04): n = int(.12 * SR); return hp(rng.standard_normal(n), 7000, 4) * env(n, .0005, d)
def mk_clap():
    n = int(.3 * SR); x = bp(rng.standard_normal(n), 900, 4000) * env(n, .001, .09)
    for o in (0.008, 0.017): x[int(o * SR):] += .6 * x[:n - int(o * SR)]
    return x * .6
CLAP = mk_clap()
kick_times = []
nsteps = int((DUR - G0) / S16) + 1
for s in range(-int(G0 / S16) - 1, nsteps):
    t = G0 + s * S16
    if t < 0 or t >= DUR: continue
    sec = section(t); step = s % 16; bar = (s // 16) % 4; beat = step // 4
    ch = chords[bar]
    if sec in ('full', 'half', 'build', 'intro') and step % 4 == 0:
        if sec == 'full' or (sec == 'half' and step in (0, 8)) or (sec == 'build') or (sec == 'intro' and t > T_u1 - 4 * B):
            put(kick, KICK, t); kick_times.append(t)
    if sec in ('full', 'half', 'build'):
        if step % 4 == 2: put(hats, mk_hat(.05), t, .55)
        elif sec == 'full' and step % 2 == 1: put(hats, mk_hat(.02), t, .25)
    if sec == 'full' and step in (4, 12): put(clap, CLAP, t)
    # bass: offbeat 8ths, root
    if sec != 'intro' and sec != 'break' and step % 2 == 0:
        n = int(S16 * 1.8 * SR); tt = np.arange(n) / SR; f = mf(ch[0] - 24)
        saw = 2 * ((tt * f) % 1) - 1; sub = np.sin(2 * np.pi * f * tt)
        put(bass, lp(.5 * saw + .8 * sub, 420 if sec == 'full' else 300) * env(n, .004, .14), t)
    # arp 16ths
    if sec in ('full', 'build', 'intro', 'break'):
        m = ch[[0, 1, 2, 1, 2, 0, 1, 2][step % 8]] + (12 if step % 8 > 4 else 0) + 12
        n = int(S16 * 1.6 * SR); tt = np.arange(n) / SR; f = mf(m)
        x = np.sign(np.sin(2 * np.pi * f * tt)) * .5 + .5 * (2 * ((tt * f * 1.003) % 1) - 1)
        put(arp, x * env(n, .002, .07), t, .9 if sec != 'intro' else .6)
    # pad on bar starts
    if step == 0:
        n = int(16 * S16 * SR) + 2000; tt = np.arange(n) / SR; x = np.zeros(n)
        for m in ch:
            for det in (-.08, .08): f = mf(m) * 2 ** (det / 12); x += 2 * ((tt * f + rng.random()) % 1) - 1
        e = np.minimum(1, tt / .25) * np.minimum(1, (n / SR - tt) / .3)
        put(pad, lp(x, 1400) * e / 6, t)
# arp filter automation: dark intro, open on drops, sweep in build
t_ax = np.arange(N) / SR
cut = np.where(t_ax < T_u1, 500 + 2500 * np.clip((t_ax - 2) / 4, 0, 1) ** 2, 4200)
cut = np.where((t_ax >= T_u5) & (t_ax < T_th2), 900, cut)
cut = np.where((t_ax >= T_u8) & (t_ax < T_u9), 700 + 4000 * np.clip((t_ax - T_u8) / (T_u9 - T_u8), 0, 1) ** 2, cut)
# time-varying one-pole lowpass on arp
a = np.exp(-2 * np.pi * cut / SR); y = np.zeros(N); acc = 0.0
arp_f = np.empty(N)
from scipy.signal import lfilter
# block-wise approximation (512-sample blocks)
zi = np.zeros(1)
for i in range(0, N, 512):
    aa = a[i]; seg = arp[i:i + 512]
    out, zi = lfilter([1 - aa], [1, -aa], seg, zi=zi); arp_f[i:i + 512] = out
arp_f = lfilter([1 - a.mean()], [1, -a.mean()], arp_f) * 0 + arp_f
# sidechain from kicks
sc = np.ones(N)
for t in kick_times:
    i = int(t * SR); n = int(.22 * SR); c = 1 - .75 * np.exp(-np.arange(n) / SR / .07)
    sc[i:i + n] = np.minimum(sc[i:i + n], c[:max(0, min(n, N - i))])
# risers into the drops
riser = np.zeros(N)
for t0, t1 in ((T_u1 - 2.4, T_u1), (T_u9 - 2.8, T_u9), (T_u6 - 1.2, T_u6)):
    n = int((t1 - t0) * SR); tt = np.arange(n) / SR; p = tt / tt[-1]
    nz = rng.standard_normal(n); x = np.zeros(n)
    for j in range(0, n, 1024):
        f = 400 + 7000 * p[j] ** 2; x[j:j + 1024] = bp(nz[j:j + 1024], f * .7, min(f * 1.4, 20000))
    tone = np.sin(2 * np.pi * np.cumsum(200 + 1200 * p ** 2) / SR) * .3
    put(riser, (x * .8 + tone) * p ** 2, t0)
music = (1.0 * kick + .35 * hats + .5 * clap + .75 * bass * sc + .32 * arp_f * sc + .5 * pad * sc + .35 * riser)
# hard stop at the end with a short tail
fade = np.ones(N); i0 = int((DUR - .45) * SR); fade[i0:] = np.linspace(1, 0, N - i0) ** 2
music = np.tanh(music * .9) * fade
music = hp(music, 30)

# ---------------- sfx ----------------
sfx = np.zeros(N)
def thump(g=1.0):
    n = int(.35 * SR); t = np.arange(n) / SR; f = 38 + 70 * np.exp(-t / .03)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .12)
    x[:300] += lp(rng.standard_normal(300), 3000) * .4
    return x * g
def whoosh(d=.45, up=True, g=1.0):
    n = int(d * SR); p = np.linspace(0, 1, n); nz = rng.standard_normal(n); x = np.zeros(n)
    for j in range(0, n, 512):
        f = (300 + 5000 * p[j] ** 1.5) if up else (5000 - 4400 * p[j] ** .6)
        x[j:j + 512] = bp(nz[j:j + 512], f * .6, min(f * 1.6, 20000))
    e = np.sin(np.pi * p) ** 1.5
    return x * e * g
def blip(f=1800, d=.06, g=1.0):
    n = int(d * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * env(n, .001, d / 3) * g
def tick(g=1.0):
    n = int(.012 * SR); return hp(rng.standard_normal(n), 3000) * env(n, .0003, .003) * g
def impact(g=1.0):
    n = int(1.2 * SR); t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * np.cumsum(32 + 80 * np.exp(-t / .05)) / SR) * env(n, .001, .45)
    crack = lp(rng.standard_normal(n), 6000) * env(n, .0005, .06)
    tail = lp(rng.standard_normal(n), 1800) * env(n, .01, .5) * .25
    return (boom + .6 * crack + tail) * g
def glitch(g=1.0):
    n = int(.22 * SR); x = np.zeros(n)
    for j in range(0, n, int(.018 * SR)):
        f = rng.choice([180, 420, 900, 2400, 60]); seg = int(.018 * SR); t = np.arange(seg) / SR
        x[j:j + seg] = (np.sign(np.sin(2 * np.pi * f * t)) * .6 + rng.standard_normal(seg) * .4)[:len(x[j:j + seg])]
    return lp(x, 7000) * g
def stamp(g=1.0):
    n = int(.3 * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * np.cumsum(70 + 160 * np.exp(-t / .02)) / SR) * env(n, .001, .09)
    x += bp(rng.standard_normal(n), 300, 3000) * env(n, .0005, .03) * .8
    return x * g
def click(g=1.0):
    n = int(.04 * SR); return (bp(rng.standard_normal(n), 2000, 8000) * env(n, .0002, .006) + blip(2600, .04)[:n] * .4) * g
def chime(g=1.0):
    x = np.zeros(int(.6 * SR))
    for k, f in enumerate((1318.5, 1975.5)):
        n = len(x) - int(k * .07 * SR); t = np.arange(n) / SR
        x[int(k * .07 * SR):] += np.sin(2 * np.pi * f * t) * env(n, .002, .18)
    return x * g

caps = json.loads(open('engine/captions.js').read().split('=', 1)[1].strip().rstrip(';'))
for c in caps: put(sfx, thump(.55), c['key'][1] - .01)
# transitions
for t in (T_u1, T_th2, T_th3): put(sfx, whoosh(.5, True, .5), t - .42)
for t in (T_u6, T_u9): put(sfx, impact(.75), t)
put(sfx, glitch(.6), T_u5 - .06); put(sfx, impact(.45), T_u5)
put(sfx, whoosh(.4, False, .35), 9.42); put(sfx, whoosh(.4, False, .35), 12.92); put(sfx, whoosh(.4, False, .3), 38.78)
# fly-ins / swaps
for t in (1.9, 6.25, 9.6, 15.55, 17.2, 17.98, 20.5, 22.6, 23.85, 26.78, 29.85, 31.9, 34.45, 38.9, 40.0, 43.3, 45.55, 46.62, 48.35, 49.5):
    put(sfx, whoosh(.32, True, .22), t - .18)
# pops / pills / chips
for t in (2.6, 6.05, 8.3, 13.95, 26.85, 27.36, 36.0, 36.62, 38.12, 42.45, 43.4, 47.1, 48.7, 49.45, 52.9):
    put(sfx, blip(1700 + 300 * (int(t * 10) % 3), .07, .22), t)
for t in (11.42, 30.8, 33.7): put(sfx, stamp(.7), t)
put(sfx, stamp(.5), 13.56)                 # lock lands
for i in range(14): put(sfx, blip(2200 + 90 * i, .04, .1), 20.62 + i * .06)  # url wall
# counters
for k in range(int(1.1 / .045)): put(sfx, tick(.35), 2.1 + k * .045)
for k in range(int(1.0 / .03)): put(sfx, tick(.25), 22.62 + k * .03)       # digits typing
for t in (23.9, 24.15, 24.4, 24.72, 25.22, 27.66, 27.86, 28.04, 28.22, 28.4, 28.64): put(sfx, tick(.6), t)
put(sfx, stamp(.6), 28.66)                 # lock cracks
put(sfx, glitch(.35), 28.66)
put(sfx, chime(.3), 44.75)                 # to-do checked
put(sfx, whoosh(.3, False, .3), 48.5)      # SMS strike
put(sfx, click(.6), 54.42); put(sfx, chime(.28), 54.5)

# ---------------- mix ----------------
voice, vsr = sf.read('voice.wav'); assert vsr == SR
voice = voice if voice.ndim == 1 else voice.mean(1)
voice = np.pad(voice, (0, max(0, N - len(voice))))[:N]
meter = pyln.Meter(SR)
vl = meter.integrated_loudness(voice)
ml = meter.integrated_loudness(music)
music *= db((vl - 10) - ml)               # high-energy: ~13 LU under the voice
# duck music a little more under speech
from scipy.ndimage import uniform_filter1d
venv = uniform_filter1d(np.abs(voice), int(.05 * SR)); venv = venv / (venv.max() + 1e-9)
duck = 1 - .3 * np.clip(venv * 6, 0, 1); duck = uniform_filter1d(duck, int(.12 * SR))
music *= duck
sfx = hp(sfx, 25) * db(-4)
mix = voice + music + sfx
g = db(-13.4 - meter.integrated_loudness(mix))
for name, x in (('voice_mix.wav', voice * g), ('music.wav', music * g), ('sfx.wav', sfx * g)):
    sf.write(name, x.astype(np.float32), SR)
sf.write('mix_pre.wav', (mix * g).astype(np.float32), SR)
print('voice', round(vl, 1), 'LUFS; gain', round(20 * np.log10(g), 2), 'dB; peak pre-limit', round(20 * np.log10(np.abs(mix * g).max()), 2))
