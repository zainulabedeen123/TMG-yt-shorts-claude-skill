"""Measure a voice: loudness, true peak, LRA, noise floor, speech level and tonal balance (bands relative to 80 Hz-8 kHz).
  python tools/measure_voice.py <file>      prints JSON. Read it BEFORE processing and say what is wrong."""
import sys, subprocess, json, numpy as np
p = sys.argv[1]; SR = 48000
y = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
r = subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
import re
I = re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]; LRA = re.findall(r"LRA:\s+([\d.]+) LU", r)[-1]; TP = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1]
hop = int(0.05*SR); n = len(y)//hop; blk = y[:n*hop].reshape(n,hop); rr = 20*np.log10(np.sqrt((blk**2).mean(1))+1e-9)
speech = rr > np.percentile(rr, 60) - 12
floor = np.percentile(rr, 5)
# spectrum of speech blocks (Welch, 4096)
N = 4096; win = np.hanning(N); acc = np.zeros(N//2+1); cnt = 0
for i in np.where(speech)[0]:
    s = y[i*hop:i*hop+N]
    if len(s) < N: continue
    acc += np.abs(np.fft.rfft(s*win))**2; cnt += 1
f = np.fft.rfftfreq(N, 1/SR); psd = acc/cnt
def band(a,b): m=(f>=a)&(f<b); return 10*np.log10(psd[m].sum()+1e-20)
ref = band(80, 8000)
bands = {"rumble <70": (20,70), "body 100-200": (100,200), "mud 200-500": (200,500), "low-mid 500-1k": (500,1000), "presence 2-5k": (2000,5000), "sibilance 5-9k": (5000,9000), "air 10-16k": (10000,16000)}
out = {k: round(band(*v)-ref,1) for k,v in bands.items()}
print(json.dumps({"integrated_LUFS": float(I), "true_peak_dBFS": float(TP), "LRA": float(LRA), "noise_floor_dBFS": round(float(floor),1),
                  "speech_rms_dBFS": round(float(np.median(rr[speech])),1), "bands_rel_dB": out}, indent=1))
