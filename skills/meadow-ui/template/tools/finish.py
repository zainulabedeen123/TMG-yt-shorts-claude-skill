"""Normalise the finished video to a loudness target (default -14 LUFS, true peak -1 dBTP) with one linear gain,
so the voice / music / SFX balance stays exactly as rendered. Video is copied, not re-encoded.

  python tools/finish.py <in.mp4> <out.mp4> [--lufs -14]
"""
import argparse, json, re, subprocess
ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("dst"); ap.add_argument("--lufs", type=float, default=-14.0)
a = ap.parse_args()
r = subprocess.run(["ffmpeg", "-nostats", "-i", a.src, "-af", f"loudnorm=I={a.lufs}:TP=-1:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(r[r.rfind("{"):r.rfind("}") + 1])
af = (f"loudnorm=I={a.lufs}:TP=-1:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.src, "-af", af, "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", a.dst], check=True)
s = subprocess.run(["ffmpeg", "-nostats", "-i", a.dst, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
s = s[s.rfind("Summary:"):]
print("in", m["input_i"], "LUFS -> out", re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1), "LUFS, true peak", re.search(r"Peak:\s+(-?[\d.inf]+) dBFS", s).group(1), "dBTP ->", a.dst)
