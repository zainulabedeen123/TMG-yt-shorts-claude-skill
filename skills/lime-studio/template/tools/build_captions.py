"""Lime Studio captions: phrase definitions + word-timed transcript -> captions.js

  python build_captions.py voice.json phrases.txt out.js

phrases.txt: one phrase per line. [Key Word] marks the heavy keyword (it may cover several
transcript words: one display word per transcript word). ~word consumes a transcript word
without showing it. +word shows a word that was not said (timed with the next word). Lines starting with # are comments. A line "@segment NAME" is ignored
(it only helps reading). Every transcript word must be consumed exactly once, in order.
"""
import json, re, sys

voice, phrases_path, out = sys.argv[1:4]
words = [w for s in json.load(open(voice))["segments"] for w in s["words"]]
# merge "RSA" + "-2048"-style tokens that whisper splits
toks = []
for w in words:
    t = w["word"].strip()
    if toks and t.startswith("-") and re.match(r"-\d", t):
        toks[-1]["text"] += t
        continue
    toks.append({"text": t, "start": w["start"], "end": w["end"]})

phrases, i = [], 0
for line in open(phrases_path, encoding="utf-8"):
    line = line.strip()
    if not line or line.startswith("#") or line.startswith("@"):
        continue
    m = re.match(r"^(.*?)\[(.+?)\](.*)$", line)
    if not m:
        sys.exit(f"no [keyword] in: {line}")
    lead, key, trail = (m.group(1).split(), m.group(2).split(), m.group(3).split())
    ph = {"lead": [], "key": None, "trail": []}
    for part, dst in ((lead, "lead"), (key, "key"), (trail, "trail")):
        items = []
        for wd in part:
            if wd.startswith("+"):
                tk = toks[min(i, len(toks) - 1)]
                items.append([wd[1:], round(tk["start"], 3), round(tk["start"], 3), ""])
                continue
            if i >= len(toks):
                sys.exit(f"ran out of transcript words at '{wd}' in: {line}")
            tk = toks[i]; i += 1
            if wd.startswith("~"):
                continue
            items.append([wd, round(tk["start"], 3), round(tk["end"], 3), tk["text"]])
        if dst == "key":
            ph["key"] = [" ".join(x[0] for x in items), items[0][1], items[-1][2]]
            ph["key_src"] = " ".join(x[3] for x in items)
        else:
            ph[dst] = [[x[0], x[1]] for x in items]
            ph[dst + "_src"] = " ".join(x[3] for x in items)
    first = ph["lead"][0][1] if ph["lead"] else ph["key"][1]
    ph["t0"] = round(first, 3)
    phrases.append(ph)
if i != len(toks):
    sys.exit(f"{len(toks) - i} transcript words left over, starting at: {[t['text'] for t in toks[i:i+8]]}")
for a, b in zip(phrases, phrases[1:]):
    a["t1"] = round(b["t0"] - 0.04, 3)
phrases[-1]["t1"] = 9999
for p in phrases:
    print(f"{p['t0']:6.2f}  {' '.join(w for w,_ in p['lead'])} [{p['key'][0]} @{p['key'][1]:.2f}] {' '.join(w for w,_ in p['trail'])}"
          f"   <= {p.get('lead_src','')} | {p['key_src']} | {p.get('trail_src','')}")
open(out, "w").write("window.CAPS = " + json.dumps(phrases) + ";\n")
print(len(phrases), "phrases ->", out)
