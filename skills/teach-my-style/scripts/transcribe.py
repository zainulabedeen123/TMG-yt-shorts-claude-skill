"""Word-level transcript with unsure words flagged.

  python scripts/transcribe.py <video_or_audio> <out.words.json> [--model small] [--lang en] [--flag-below 0.6]

Writes:
  <out.words.json>   {"source", "duration", "words": [{"i", "text", "start", "end", "prob", "flag"}]}
  <out>.transcript.txt  one segment per line with its start time, unsure words in [brackets]
Audio is decoded with ffmpeg (no PyAV), so it works with any file ffmpeg can read.
"""
import sys as _sys
_sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import argparse, json, pathlib, subprocess, sys

import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("out")
ap.add_argument("--model", default="small", help="tiny / base / small / medium / large-v3 (bigger is slower and better)")
ap.add_argument("--lang", default=None, help="language code, e.g. en; default: detect")
ap.add_argument("--flag-below", type=float, default=0.6, help="flag words whose probability is below this")
a = ap.parse_args()

from faster_whisper import WhisperModel  # noqa: E402

raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.src, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                     capture_output=True, check=True).stdout
audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
model = WhisperModel(a.model, device="cpu", compute_type="int8")
segs, info = model.transcribe(audio, word_timestamps=True, language=a.lang, vad_filter=False)

words, lines = [], []
for s in segs:
    parts = []
    for w in s.words or []:
        t = w.word.strip()
        if not t:
            continue
        flag = bool(w.probability < a.flag_below)
        words.append({"i": len(words), "text": t, "start": round(w.start, 3), "end": round(w.end, 3),
                      "prob": round(w.probability, 3), "flag": flag})
        parts.append(f"[{t}]" if flag else t)
    lines.append(f"{s.start:8.2f}  " + " ".join(parts))

out = pathlib.Path(a.out)
out.parent.mkdir(parents=True, exist_ok=True)
json.dump({"source": str(pathlib.Path(a.src).resolve()), "duration": round(len(audio) / 16000, 3),
           "language": info.language, "words": words}, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
txt = out.with_name(out.name.replace(".words.json", "").replace(".json", "") + ".transcript.txt")
txt.write_text("\n".join(lines) + "\n", encoding="utf-8")
flagged = [w for w in words if w["flag"]]
print(f"{len(words)} words, {len(flagged)} flagged (prob < {a.flag_below}) -> {out}")
print(f"readable transcript -> {txt}")
for w in flagged[:40]:
    print(f"  flag {w['start']:7.2f}  {w['text']}  ({w['prob']})")
if len(flagged) > 40:
    print(f"  ... {len(flagged) - 40} more")
