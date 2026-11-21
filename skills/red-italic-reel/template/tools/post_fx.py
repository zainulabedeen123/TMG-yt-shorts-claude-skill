"""Whole-frame transition FX, applied to the 60 fps HyperFrames render (these cannot be done in the composition).

  python tools/post_fx.py <render.mp4> <final.mp4> [--no-open] [--zoom 3.6,17.85] [--glitch 11.2667,27.0]

--open is on by default: the first 5 frames become a blurred teal negative (the style's opening flash).
--zoom    cut times of each zoom-through (camera rushes forward, cut, resolves): blur ramps up into the cut and back down.
--glitch  cut times of each glitch cut (used when leaving a sky world): defocus, 1 RGB-split pink frame,
          2 negative frames, 2 grey ghost frames, then the clean new scene. Times snap to the 60 fps grid.
Re-run this after every re-render: the HyperFrames output never contains these effects.
"""
import subprocess, argparse
ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("dst")
ap.add_argument("--no-open", action="store_true"); ap.add_argument("--zoom", default=""); ap.add_argument("--glitch", default="")
a = ap.parse_args()
def w(s, e): return f"enable='between(t,{s:.4f},{e:.4f})'"
nums = lambda t: [float(v) for v in t.split(",") if v]
f = []
if not a.no_open:
    f += [f"gblur=sigma=26:{w(0, 0.082)}", f"negate={w(0, 0.082)}",
          f"colorchannelmixer=rr=0.35:gg=1.0:bb=1.1:{w(0, 0.082)}", f"eq=contrast=1.35:brightness=-0.06:{w(0, 0.082)}"]
for c in nums(a.zoom):
    for s, e, sig in [(-0.12, -0.08, 5), (-0.08, -0.04, 12), (-0.04, 0, 22), (0, 0.05, 20), (0.05, 0.10, 13), (0.10, 0.16, 7), (0.16, 0.21, 3)]:
        f.append(f"gblur=sigma={sig}:{w(c + s, c + e - 0.001)}")
for T in nums(a.glitch):
    T = round(T * 60) / 60
    for s, e, sig in [(-0.166, -0.126, 6), (-0.126, -0.086, 14), (-0.086, -0.066, 10), (-0.066, -0.033, 16), (-0.033, 0, 9)]:
        f.append(f"gblur=sigma={sig}:{w(T + s, T + e - 0.001)}")
    f += [f"rgbashift=rh=-26:bh=26:gv=6:{w(T - 0.086, T - 0.067)}",
          f"eq=brightness=0.22:saturation=1.5:{w(T - 0.086, T - 0.067)}",
          f"colorbalance=rs=0.35:bs=0.25:gs=-0.1:{w(T - 0.086, T - 0.067)}",
          f"negate={w(T - 0.066, T - 0.034)}",
          f"colorchannelmixer=rr=0.35:gg=1.0:bb=1.1:{w(T - 0.066, T - 0.034)}",
          f"eq=contrast=0.35:brightness=0.08:saturation=0.3:{w(T - 0.033, T - 0.001)}"]
cmd = ["ffmpeg", "-v", "error", "-y", "-i", a.src] + (["-vf", ",".join(f)] if f else []) + ["-c:v", "libx264", "-crf", "15", "-preset", "slow",
       "-pix_fmt", "yuv420p", "-r", "60", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", a.dst]
subprocess.run(cmd, check=True); print("ok", a.dst)
