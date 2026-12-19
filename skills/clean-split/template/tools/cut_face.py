"""Cut the talking head: build the face video (60 fps) and the raw voice from the presenter's recording, following cut.json.

  python tools/cut_face.py cut.json            -> assets/face/th_reel.mp4, assets/face/voice_raw.wav, assets/face/edl.json

cut.json:
{
  "raw": "D:/Videos/ep12/take.mp4",        recording (any fps; audio = first audio stream)
  "fps": 60,
  "room_tone": 786.2,                       a second of the recording with clean room tone (no speech, no breath)
  "items": [
    {"say": [27.117, 31.45]},               a piece of the recording, source seconds [start, end]
    {"gap": 0.35},                          a pause after the previous piece: the recording's own pause if it is quiet,
                                            otherwise a held frame + room tone (decided automatically, printed)
    {"gap": 0.35, "hold": "next"},          pause whose PICTURE holds the next piece's first frame:
                                            use it when the next piece is a different take, so there is ONE visible cut
    {"freeze": 0.35},                       always a held frame + room tone
    {"say": [308.9, 310.62]}                pieces can come from anywhere: splice a better take of a word or phrase
  ]
}

Rules learned the hard way:
- Cut points go in silence (check the 10 ms envelope), never inside a word. Pieces get 5 ms fades.
- Keep total length unchanged when you swap a take: take the time from a pause next to it.
- Never leave a sliver shorter than ~0.1 s of a different pose between two cuts: that reads as a flash.
  Use "hold": "next" (or a freeze) instead.
- Splice inside a sentence only where the face is hidden (B-roll) or under a layout morph.
"""
import sys, os, json, subprocess
import numpy as np

cfg = json.load(open(sys.argv[1], encoding="utf-8"))
OUT = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "assets", "face") if len(sys.argv) < 3 else sys.argv[2]
os.makedirs(OUT, exist_ok=True)
RAW = cfg["raw"]; FPS = cfg.get("fps", 60); TONE = cfg.get("room_tone"); SR = 48000; QUIET = cfg.get("quiet_db", -48)

raw = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", RAW, "-map", "0:a:0", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                   capture_output=True, check=True).stdout, np.float32)


def rms(a, b):
    g = raw[int(a * SR):int(b * SR)]
    return 20 * np.log10(np.sqrt(np.mean(g ** 2)) + 1e-9) if len(g) else -120


# ---------------------------------------------------------------- items -> edit decision list (reel_t0, reel_t1, src, kind)
edl = []; r = 0.0; last_end = None; items = cfg["items"]
for k, it in enumerate(items):
    if "say" in it:
        a, b = it["say"]
        edl.append([r, r + b - a, a, "say"]); r += b - a; last_end = b
    else:
        g = it.get("gap", it.get("freeze"))
        if "freeze" in it or last_end is None:
            kind = "freeze"
        else:
            lv = rms(last_end, last_end + g); kind = "gap" if lv < QUIET else "freeze"
            print(f"gap at reel {r:6.2f}: recording after {last_end:.2f} is {lv:.1f} dBFS -> {'raw pause' if kind == 'gap' else 'held frame + room tone'}")
        if it.get("hold") == "next":
            nxt = next((x for x in items[k + 1:] if "say" in x), None)
            if nxt is None: sys.exit("hold: next needs a say item after it")
            kind = "hold:" + kind
        if "freeze" in kind and TONE is None: sys.exit("set room_tone in cut.json (needed for a held frame)")
        edl.append([r, r + g, last_end if last_end is not None else 0.0, kind]); r += g
print("length", round(r, 3), "s")
json.dump(edl, open(os.path.join(OUT, "edl.json"), "w"), indent=0)

# ---------------------------------------------------------------- voice: pieces with 5 ms fades, room tone under freezes
y = np.zeros(int(round(r * SR)) + 10, np.float32)
for r0, r1, s0, kind in edl:
    i0, n = int(round(r0 * SR)), int(round((r1 - r0) * SR))
    if n < 96: continue
    j0 = int(round((TONE if kind.endswith("freeze") else s0) * SR)); F = min(240, n // 2)
    seg = raw[j0:j0 + n].copy(); seg[:F] *= np.linspace(0, 1, F); seg[-F:] *= np.linspace(1, 0, F)
    y[i0:i0 + len(seg)] += seg
y = y[:int(round(r * SR))]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_f32le",
                os.path.join(OUT, "voice_raw.wav")], input=y.tobytes(), check=True)

# ---------------------------------------------------------------- picture: one segment per item, frame-exact, then concat
parts = []
for i, (r0, r1, s0, kind) in enumerate(edl):
    f0, f1 = round(r0 * FPS), round(r1 * FPS); n = f1 - f0
    if n <= 0: continue
    p = os.path.join(OUT, f"seg{i:03d}.mp4"); parts.append(p)
    if kind != "say":
        at = (edl[i + 1][2] + 1 / FPS) if kind.startswith("hold") else s0     # next piece's first frame, or the last frame
        png = os.path.join(OUT, "hold.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, at - 1 / FPS):.4f}", "-i", RAW, "-frames:v", "1", png], check=True)
        if kind in ("gap",):                                                        # the recording's own pause: keep it moving
            pre = max(0, s0 - 2)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{pre:.3f}", "-i", RAW, "-ss", f"{s0 - pre:.4f}", "-vf", f"fps={FPS}",
                            "-frames:v", str(n), "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p", p], check=True)
        else:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", png, "-frames:v", str(n),
                            "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p", p], check=True)
        continue
    pre = max(0, s0 - 2)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{pre:.3f}", "-i", RAW, "-ss", f"{s0 - pre:.4f}", "-vf", f"fps={FPS}", "-frames:v", str(n),
                    "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p", p], check=True)
lst = os.path.join(OUT, "list.txt")
open(lst, "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c", "copy", "th_reel.mp4"], check=True, cwd=OUT)
for p in parts: os.remove(p)
for f in ("list.txt", "hold.png"):
    if os.path.exists(os.path.join(OUT, f)): os.remove(os.path.join(OUT, f))
frames = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0",
                         os.path.join(OUT, "th_reel.mp4")], capture_output=True, text=True).stdout.strip()
print(f"th_reel.mp4: {frames} frames = {int(frames) / FPS:.3f} s  (use this as VLEN in build.py)")
print("next: python tools/voice.py assets/face/voice_raw.wav")
