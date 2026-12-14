"""Finish a Doc 3D render: the halftone dot screen, fine grain and soft vignette of the reference, warm contrasty
grade, then loudness to -14 LUFS (true peak -1 dBTP).
    python tools/finish.py renders/raw.mp4 renders/final.mp4 [--dots 0.10] [--grain 9] [--lufs -14] [--crf 20] [--maxrate 40M]
--crf/--maxrate keep the grain from ballooning the file (crf 17 uncapped is ~115 Mbps; 40M is a high-quality upload master).
--dots is the halftone strength (0 = off). The dot screen is ~9 px at 1080 wide (6 px at 720 in the reference)."""
import argparse, subprocess, json, re, sys, os

ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("out")
ap.add_argument("--dots", type=float, default=0.10); ap.add_argument("--grain", type=int, default=9); ap.add_argument("--lufs", type=float, default=-14)
ap.add_argument("--crf", type=int, default=20); ap.add_argument("--maxrate", default="40M")
a = ap.parse_args()

# halftone: a fixed dot screen (cos·cos pattern, 9 px pitch, 45°-ish) multiplied over the luma, stronger in mid tones
P = 9.0
dot = f"0.5+0.5*cos(2*PI*(X+Y)/({P}*1.414))*cos(2*PI*(X-Y)/({P}*1.414))"
vf = (f"eq=contrast=1.06:saturation=1.04:gamma=0.98,colorbalance=rm=0.02:bm=-0.02,"
      f"geq=lum='clip(lum(X,Y)*(1-{a.dots}+{a.dots}*2*({dot})),0,255)':cb='cb(X,Y)':cr='cr(X,Y)',"
      f"noise=alls={a.grain}:allf=t,vignette=angle=PI/5")

# pass 1: measure loudness
m = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.src, "-af", f"loudnorm=I={a.lufs}:TP=-1:LRA=11:print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True)
j = json.loads(re.findall(r"\{[^{}]*\}", m.stderr)[-1])
af = (f"loudnorm=I={a.lufs}:TP=-1:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
      f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000")
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
r = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", a.src, "-vf", vf, "-af", af,
                    "-c:v", "libx264", "-preset", "slow", "-crf", str(a.crf), "-maxrate", a.maxrate, "-bufsize", "80M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", a.out])
if r.returncode: sys.exit("ffmpeg failed")
m = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.out, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
I = re.findall(r"I:\s+(-?[\d.]+) LUFS", m.stderr); TP = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", m.stderr)
print(f"wrote {a.out}  loudness {I[-1] if I else '?'} LUFS  true peak {TP[-1] if TP else '?'} dBFS")
