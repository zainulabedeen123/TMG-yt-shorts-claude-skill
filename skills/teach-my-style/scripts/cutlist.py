"""Rough cut from a word-level transcript.

  python scripts/cutlist.py propose <words.json> --out cutlist.json [--max-pause 0.6] [--keep-pause 0.25]
  python scripts/cutlist.py apply <footage> <cutlist.json> --words <words.json> --out rough_cut.mp4 --words-out rough.words.json
  python scripts/cutlist.py table <cutlist.json>          (prints the cut list as a Markdown table)

propose finds:
  - dead air before the first word and after the last word
  - pauses longer than --max-pause (shortened to --keep-pause, not removed)
  - filler words (um, uh, erm, ...)
  - retakes: a phrase that is started and then started again within a few seconds
    (the earlier, abandoned attempt is cut; the last full take is kept)
Every cut has "keep": false. Set "keep": true on any cut the user rejects, or edit start/end.

apply renders the footage without the cuts (re-encoded, short audio fades at each join)
and writes the words with their new times, so captions and animations stay in sync.
"""
import sys as _sys
_sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import argparse, json, re, subprocess, sys

FILLERS = {"um", "umm", "uh", "uhh", "uhm", "erm", "er", "ah", "hmm", "mm", "mhm"}


def norm(t):
    return re.sub(r"[^a-z0-9']", "", t.lower())


def ctx(words, i0, i1, n=5):
    before = " ".join(w["text"] for w in words[max(0, i0 - n):i0])
    after = " ".join(w["text"] for w in words[i1 + 1:i1 + 1 + n])
    return before, after


def propose(a):
    d = json.load(open(a.words, encoding="utf-8"))
    W = d["words"]
    dur = d.get("duration") or (W[-1]["end"] + 1 if W else 0)
    cuts = []
    if not W:
        sys.exit("no words in transcript")
    pad = a.pad
    if W[0]["start"] - pad > 0.15:
        cuts.append({"start": 0.0, "end": round(W[0]["start"] - pad, 3), "reason": "dead air before the first word", "text": ""})
    if dur - (W[-1]["end"] + pad) > 0.15:
        cuts.append({"start": round(W[-1]["end"] + pad, 3), "end": round(dur, 3), "reason": "dead air after the last word", "text": ""})

    # long pauses -> shorten to keep_pause
    for i in range(len(W) - 1):
        gap = W[i + 1]["start"] - W[i]["end"]
        if gap > a.max_pause:
            s = W[i]["end"] + a.keep_pause / 2
            e = W[i + 1]["start"] - a.keep_pause / 2
            b, f = ctx(W, i + 1, i)
            cuts.append({"start": round(s, 3), "end": round(e, 3), "reason": f"pause {gap:.2f}s shortened to {a.keep_pause:.2f}s",
                         "text": "", "before": W[i]["text"], "after": W[i + 1]["text"]})

    # filler words
    for i, w in enumerate(W):
        if norm(w["text"]) in FILLERS:
            s = w["start"]
            e = W[i + 1]["start"] if i + 1 < len(W) and W[i + 1]["start"] - w["end"] < 0.4 else w["end"]
            b, f = ctx(W, i, i)
            cuts.append({"start": round(s, 3), "end": round(e, 3), "reason": "filler word", "text": w["text"], "before": b, "after": f})

    # retakes: the same 3+ words started again within `retake_window` words
    toks = [norm(w["text"]) for w in W]
    i = 0
    while i < len(W):
        best = None
        for j in range(i + 1, min(len(W), i + a.retake_window)):
            n = 0
            while j + n < len(W) and i + n < j and toks[i + n] and toks[i + n] == toks[j + n]:
                n += 1
            if n >= a.retake_min and W[j]["start"] - W[i]["start"] < a.retake_seconds:
                best = (j, n)  # keep the LAST restart
        if best:
            j, n = best
            b, f = ctx(W, i, j - 1)
            cuts.append({"start": round(W[i]["start"], 3), "end": round(W[j]["start"], 3),
                         "reason": f"retake: '{' '.join(w['text'] for w in W[j:j + n])}' was started again",
                         "text": " ".join(w["text"] for w in W[i:j]), "before": b, "after": " ".join(w["text"] for w in W[j:j + 6])})
            i = j
        else:
            i += 1

    # merge overlaps
    cuts.sort(key=lambda c: c["start"])
    merged = []
    for c in cuts:
        if c["end"] - c["start"] < 0.04:
            continue
        if merged and c["start"] <= merged[-1]["end"] + 0.02:
            m = merged[-1]
            m["end"] = max(m["end"], c["end"])
            m["reason"] += " + " + c["reason"]
            if c.get("text") and c["text"] not in m.get("text", ""):
                m["text"] = (m.get("text", "") + " " + c["text"]).strip()
            m["after"] = c.get("after", m.get("after", ""))
        else:
            merged.append(dict(c))
    for k, c in enumerate(merged):
        c["id"] = k + 1
        c["keep"] = False
    removed = sum(c["end"] - c["start"] for c in merged)
    out = {"source_duration": dur, "cuts": merged,
           "note": "Set keep:true on cuts the user rejects. Times are in seconds on the original footage."}
    json.dump(out, open(a.out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"{len(merged)} proposed cuts, {removed:.1f}s of {dur:.1f}s -> {a.out}")
    print_table(merged)


def print_table(cuts):
    print("\n| # | Time | Removed | Why | Context |\n|---|---|---|---|---|")
    for c in cuts:
        mark = " (kept)" if c.get("keep") else ""
        t = f"{c['start']:.2f}-{c['end']:.2f} ({c['end'] - c['start']:.2f}s)"
        ctxs = f"...{c.get('before', '')} / {c.get('after', '')}..."
        print(f"| {c['id']} | {t} | {c.get('text', '') or '(silence)'} | {c['reason']}{mark} | {ctxs} |")


def table(a):
    print_table(json.load(open(a.cutlist, encoding="utf-8"))["cuts"])


def probe_duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(r.stdout.strip())


def has_audio(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", path], capture_output=True, text=True)
    return bool(r.stdout.strip())


def apply(a):
    cl = json.load(open(a.cutlist, encoding="utf-8"))
    dur = probe_duration(a.footage)
    cuts = sorted([c for c in cl["cuts"] if not c.get("keep")], key=lambda c: c["start"])
    keep, t = [], 0.0
    for c in cuts:
        s, e = max(0.0, c["start"]), min(dur, c["end"])
        if s > t + 0.02:
            keep.append((t, s))
        t = max(t, e)
    if dur > t + 0.02:
        keep.append((t, dur))
    if not keep:
        sys.exit("nothing left after the cuts")

    audio = has_audio(a.footage)
    f = 0.012  # audio fade at each join, seconds
    parts, labels = [], []
    for k, (s, e) in enumerate(keep):
        parts.append(f"[0:v]trim=start={s:.4f}:end={e:.4f},setpts=PTS-STARTPTS[v{k}]")
        lab = f"[v{k}]"
        if audio:
            fo = max(0.0, (e - s) - f)
            parts.append(f"[0:a]atrim=start={s:.4f}:end={e:.4f},asetpts=PTS-STARTPTS,afade=t=in:d={f},afade=t=out:st={fo:.4f}:d={f}[a{k}]")
            lab += f"[a{k}]"
        labels.append(lab)
    parts.append("".join(labels) + f"concat=n={len(keep)}:v=1:a={1 if audio else 0}[v]" + ("[a]" if audio else ""))
    script = a.out + ".filter.txt"
    open(script, "w", encoding="utf-8").write(";\n".join(parts))
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", a.footage, "-filter_complex_script", script, "-map", "[v]"]
    if audio:
        cmd += ["-map", "[a]", "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-c:v", "libx264", "-crf", str(a.crf), "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.out]
    subprocess.run(cmd, check=True)

    # remap words
    if a.words:
        d = json.load(open(a.words, encoding="utf-8"))
        out_words = []
        for w in d["words"]:
            mid = (w["start"] + w["end"]) / 2
            off, inside = 0.0, None
            for (s, e) in keep:
                if s <= mid < e:
                    inside = (s, e)
                    break
            if inside is None:
                continue
            for (s, e) in keep:
                if e <= inside[0]:
                    off += e - s
            ns = off + max(w["start"], inside[0]) - inside[0]
            ne = off + min(w["end"], inside[1]) - inside[0]
            nw = dict(w, start=round(ns, 3), end=round(ne, 3), orig_start=w["start"], orig_end=w["end"])
            nw["i"] = len(out_words)
            out_words.append(nw)
        total = sum(e - s for s, e in keep)
        json.dump({"source": a.out, "duration": round(total, 3), "cut_from": d.get("source"), "words": out_words},
                  open(a.words_out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(f"{len(out_words)} of {len(d['words'])} words kept -> {a.words_out}")
    print(f"rough cut: {len(keep)} pieces, {sum(e - s for s, e in keep):.2f}s of {dur:.2f}s -> {a.out}")


ap = argparse.ArgumentParser()
sub = ap.add_subparsers(dest="cmd", required=True)
p = sub.add_parser("propose")
p.add_argument("words")
p.add_argument("--out", required=True)
p.add_argument("--max-pause", type=float, default=0.6)
p.add_argument("--keep-pause", type=float, default=0.25)
p.add_argument("--pad", type=float, default=0.12, help="silence kept before the first and after the last word")
p.add_argument("--retake-min", type=int, default=3, help="words that must repeat to count as a retake")
p.add_argument("--retake-window", type=int, default=25, help="how many words ahead to look for a restart")
p.add_argument("--retake-seconds", type=float, default=12.0)
p.set_defaults(fn=propose)
q = sub.add_parser("apply")
q.add_argument("footage")
q.add_argument("cutlist")
q.add_argument("--words")
q.add_argument("--out", required=True)
q.add_argument("--words-out")
q.add_argument("--crf", type=int, default=18)
q.set_defaults(fn=apply)
r = sub.add_parser("table")
r.add_argument("cutlist")
r.set_defaults(fn=table)
a = ap.parse_args()
if a.cmd == "apply" and a.words and not a.words_out:
    ap.error("--words-out is required with --words")
a.fn(a)
