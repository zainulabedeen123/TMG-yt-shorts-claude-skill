"""Grade the prepped footage into the Electric Blue black spotlight stage, and pull out the voice track.

  python tools/stage.py [--cx 540] [--pool-y 1330] [--body-y 1000] [--dark 0.035]

Run from the project folder after tools/prep.py. Writes:
  assets/stage.mp4        the room desaturated and pushed to near-black, except a soft pool of light on the
                          presenter, their seat and the floor (the cutout puts the presenter back in full colour)
  assets/voice/voice.wav  the footage audio, so the voice plays on its own track (replace it with a processed
                          voice at the same length if you have one)
  ../stage_mask.png       the light mask, for checking

Presenter position: --cx is the horizontal centre of the body, --body-y the middle of the torso, --pool-y the floor
under the seat (all in 1080x1920 source pixels). The defaults fit a seated, centred, full-body presenter whose head
is near y 580 and feet near y 1370. Check one frame (the script saves ../stage_check.jpg) before using it.
"""
import argparse, os, subprocess
import numpy as np
from PIL import Image, ImageFilter
ap = argparse.ArgumentParser()
ap.add_argument("--cx", type=float, default=540); ap.add_argument("--pool-y", type=float, default=1330)
ap.add_argument("--body-y", type=float, default=1000); ap.add_argument("--dark", type=float, default=0.035)
ap.add_argument("--src", default="assets/footage.mp4")
a = ap.parse_args()
W, H = 1080, 1920
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
m = np.full((H, W), a.dark, np.float32)
m = np.maximum(m, np.exp(-(((x - a.cx) / 520) ** 2 + ((y - a.pool_y) / 230) ** 2) * 1.6))            # floor pool
m = np.maximum(m, 0.6 * np.exp(-(((x - a.cx) / 330) ** 2 + ((y - a.body_y) / 560) ** 2) * 1.4))      # presenter + seat
cw = 110 + (y / 1350) * 420
m = np.clip(m + np.clip(1 - np.abs(x - a.cx) / cw, 0, 1) ** 1.5 * np.clip(1 - y / 1500, 0, 1) * 0.35, 0, 1)  # light cone
mask = os.path.abspath("../stage_mask.png")
Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(18)).save(mask)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.src], capture_output=True, text=True).stdout)
grade = "[0:v]hue=s=0,eq=brightness=-0.02:contrast=1.18:gamma=0.9,format=rgb24[g];[1:v]format=rgb24[m];[g][m]blend=all_mode=multiply:shortest=1,colorbalance=bs=0.06:bm=0.04:rs=-0.03,format=yuv420p"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(min(2.0, dur / 2)), "-i", a.src, "-i", mask, "-frames:v", "1", "-filter_complex", grade.replace(",format=yuv420p", ""), "../stage_check.jpg"], check=True)
print("check frame: ../stage_check.jpg")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.src, "-loop", "1", "-i", mask, "-filter_complex", grade, "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-g", "12", "-an", "assets/stage.mp4"], check=True)
os.makedirs("assets/voice", exist_ok=True)
if not os.path.exists("assets/voice/voice.wav"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.src, "-vn", "-ac", "1", "-ar", "48000", "assets/voice/voice.wav"], check=True)
print(f"stage ready: assets/stage.mp4 ({dur:.2f} s), voice: assets/voice/voice.wav")
