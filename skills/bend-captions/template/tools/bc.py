"""Bend Captions engine: TMG style 15, kinetic word captions for talking-head videos (Shorts 9:16 or long-form 16:9).

The look (copied from the reference reel, see STYLE_NOTES_reference.md):
  * one phrase on screen at a time, built word by word on the voice; each word slides in sideways out of a
    horizontal motion-blur smear (0.22 s, expo.out) - small words just blur in;
  * a phrase = small white lead-in words + ONE big hero word (often glossy "glass blue" #6AB0DE with a 3D edge);
  * the phrase is laid out around the head: stacked beside it, the hero over the top of the head (behind the
    hair), bent on a slanted baseline, scattered with rotations, or curved in an arch around the head;
  * text sits BEHIND the person (a cut-out of the presenter is laid over it) unless it would hide under the body,
    then it moves in front;
  * the phrase clears with a 0.14 s blur-fade when the next one starts; everything clears ~0.12 s before a hard cut;
  * hard cuts between shots, each shot slowly pushing in; a sub hit on every cut, a soft click on every word,
    a quiet pad bed under the voice;
  * optional cards in front: a glass "me:" note, a stack of dark comment bubbles, a white "Claude" prompt card.

A build script (tools/build.py) does:
    import bc as B
    B.setup(".")                                   # reads assets/project.json + assets/words.json written by prep.py
    B.auto(keys=["claude", "skill"])               # plan every phrase automatically (keys = words that go blue)
    B.group(12, 15, layout="arch")                 # ...or override any phrase by word index (see EDITING_GUIDELINES)
    B.card("prompt", 9.2, 12.7, text="put the text behind me, frame by frame")
    B.build()

All times are absolute seconds of the video. All coordinates are output-frame pixels.
"""
import os, json, re, math, wave, html as _html
from PIL import ImageFont, Image

OUT = "."; C = "compositions"
W, H, U, DUR, FPS = 1080, 1920, 2.37, 30.0, 30
PROJ = {}
WORDS = []; SHOTS = []; GROUPS = []; CARDS = []; SFX = []
MASKS = {}
BLUE = "#6AB0DE"
GRAD = "linear-gradient(180deg, #B9DEF6 0%, #8CC6EC 30%, #6AB0DE 55%, #4C95CF 80%, #3F86C4 100%)"
EDGE = "#2C6AA0"
STOP = set("""a an the and or but so to of in on at by for with from as is are was were be been it its it's this that
these those you your you're i i'm me my we our us he she they them his her their do does did don't can could will would
should just not no all over up out if then than there here what who how when where which into about also very really
now one get got make made need""".split())
_uid = [0]


def uid(p="e"):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


def esc(s):
    return _html.escape(str(s), quote=True)


# ============================================================== setup
def setup(out=".", project="assets/project.json", words="assets/words.json", dur=None):
    """Read what prep.py wrote: the output size, the shots (with the head found in each) and the word timings."""
    global OUT, C, W, H, U, DUR, FPS
    OUT = out; C = os.path.join(out, "compositions"); os.makedirs(C, exist_ok=True)
    WORDS.clear(); SHOTS.clear(); GROUPS.clear(); CARDS.clear(); SFX.clear(); MASKS.clear(); _uid[0] = 0
    PROJ.clear(); PROJ.update(json.load(open(os.path.join(out, project), encoding="utf-8")))
    W, H = PROJ["w"], PROJ["h"]; FPS = PROJ.get("fps", 30)
    U = min(W, H * 4 / 3) / 456.0 * (1.18 if H > W else 1.0)   # 1 U = 1 px of the reference 456 px preview; vertical gets +18%
    d = json.load(open(os.path.join(out, words), encoding="utf-8"))
    ws = d["words"] if isinstance(d, dict) else d
    WORDS[:] = [{"w": w.get("w", w.get("text", w.get("word", ""))).strip(), "s": float(w.get("s", w.get("start"))),
                 "e": float(w.get("e", w.get("end")))} for w in ws]
    DUR = round(float(dur if dur is not None else PROJ.get("duration", WORDS[-1]["e"] + 0.6)), 3)
    for s in PROJ.get("shots", [{"t0": 0, "t1": DUR}]):
        SHOTS.append(dict(s))
    if not SHOTS: SHOTS.append(dict(t0=0, t1=DUR))
    SHOTS[-1]["t1"] = DUR
    for s in SHOTS:
        s.setdefault("head", PROJ.get("head") or dict(cx=W / 2, top=H * 0.18, w=W * 0.24))
        s.setdefault("push", [1.0, 1.05])


def head(shot_index, cx=None, top=None, w=None):
    """Correct the head found by prep for one shot (output-frame px: centre x, top of the hair, head width)."""
    h = SHOTS[shot_index]["head"]
    if cx is not None: h["cx"] = cx
    if top is not None: h["top"] = top
    if w is not None: h["w"] = w


def push(shot_index, start=1.0, end=1.05):
    """The slow push-in of one shot (scale at its first and last frame). Default 1.00 -> 1.05."""
    SHOTS[shot_index]["push"] = [start, end]


def shot_at(t):
    for i, s in enumerate(SHOTS):
        if s["t0"] - 1e-3 <= t < s["t1"]: return i
    return len(SHOTS) - 1


def _mask(si):
    """The person's footprint in one shot (max alpha over the shot), as a W/8 x H/8 grayscale image, or None."""
    if si in MASKS: return MASKS[si]
    import numpy as np
    p = SHOTS[si].get("mask")
    m = None
    if p and os.path.exists(os.path.join(OUT, p)):
        a = (np.asarray(Image.open(os.path.join(OUT, p)).convert("L").resize((W // 8, H // 8))) > 110).astype(np.float64)
        m = np.zeros((a.shape[0] + 1, a.shape[1] + 1)); m[1:, 1:] = a.cumsum(0).cumsum(1)    # integral image
    MASKS[si] = m
    return m


def _overlap(si, box):
    """Fraction of a box (x0, y0, x1, y1) that covers the person in shot si."""
    m = _mask(si)
    if m is None: return 0.0
    hh, ww = m.shape[0] - 1, m.shape[1] - 1
    x0, y0, x1, y1 = [int(round(v / 8)) for v in box]
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(ww, max(x0 + 1, x1)), min(hh, max(y0 + 1, y1))
    if x1 <= x0 or y1 <= y0: return 0.0
    s = m[y1, x1] - m[y0, x1] - m[y1, x0] + m[y0, x0]
    return s / ((x1 - x0) * (y1 - y0))


# ============================================================== type
_fc = {}


def font(size, weight=800):
    k = (int(size), weight)
    if k not in _fc:
        f = ImageFont.truetype(os.path.join(OUT, "assets/fonts/InterTight.ttf"), int(size))
        try: f.set_variation_by_axes([weight])
        except Exception: pass
        _fc[k] = f
    return _fc[k]


TRACK = -0.05     # letter-spacing in em (the reference's BendText track=-0.06, measured -0.04 to -0.06)


def tw(s, size, weight=800):
    return font(size, weight).getlength(s) + TRACK * size * max(0, len(s) - 1)


SIZES = {"small": 21, "mid": 30, "hero": 60, "mega": 84}     # in U (reference px); 9:16 -> x2.37, 16:9 -> x3.15
WEIGHTS = {"small": 800, "mid": 800, "hero": 900, "mega": 900}


def px(role, k=1.0):
    return SIZES[role] * U * k


def display(word, first_in_sentence, hero):
    """The reference keeps a capital only on the first word of a sentence; everything else is lowercase
    (proper nouns too: "claude"). A word written ALL CAPS in a fix (e.g. "TEXT") stays caps."""
    if len(word) > 1 and word.isupper() and re.search("[A-Z]{2}", word): return word
    if first_in_sentence and not hero: return word[:1].upper() + word[1:].lower()
    return word.lower()


# ============================================================== phrase planning
def _sentence_starts():
    st = set(); prev = None
    for i, w in enumerate(WORDS):
        if i == 0 or (prev and re.search(r"[.!?]$", prev["w"])): st.add(i)
        prev = w
    return st


def chunk(max_words=4, max_chars=24, gap=0.28):
    """Split the words into phrases: clauses end at punctuation, pauses longer than `gap` and shot cuts; a long clause
    is split into even pieces of at most max_words (5 is allowed when it saves a one-word leftover)."""
    clauses = []; cur = []
    for i, w in enumerate(WORDS):
        if cur:
            p = WORDS[cur[-1]]
            if re.search(r"[.,!?;:]$", p["w"]) or w["s"] - p["e"] > gap or shot_at(p["s"]) != shot_at(w["s"]):
                clauses.append(cur); cur = []
        cur.append(i)
    if cur: clauses.append(cur)
    out = []
    for c in clauses:
        n = len(c)
        if n <= max_words or (n == max_words + 1 and sum(len(WORDS[j]["w"]) for j in c) <= max_chars):
            out.append(c); continue
        parts = math.ceil(n / max_words); base, extra = divmod(n, parts); k = 0
        for p_ in range(parts):
            m = base + (1 if p_ < extra else 0); out.append(c[k:k + m]); k += m
    # glue a lone 1-letter/2-letter phrase onto its neighbour in the same shot
    merged = []
    for g in out:
        if merged and len(g) == 1 and len(WORDS[g[0]]["w"]) <= 3 and shot_at(WORDS[g[0]]["s"]) == shot_at(WORDS[merged[-1][-1]]["s"]) \
                and len(merged[-1]) < max_words + 1 and not re.search(r"[.!?]$", WORDS[merged[-1][-1]]["w"]):
            merged[-1] = merged[-1] + g
        else:
            merged.append(g)
    return merged


def _clean(w):
    return re.sub(r"[^\w']", "", w).lower()


def pick_hero(idx, keys=()):
    keys = [k.lower() for k in keys]
    for i in idx:
        if _clean(WORDS[i]["w"]) in keys: return i
    cand = [i for i in idx if _clean(WORDS[i]["w"]) not in STOP and len(_clean(WORDS[i]["w"])) >= 3]
    if not cand: cand = list(idx)
    return max(cand, key=lambda i: (len(_clean(WORDS[i]["w"])), i))


def group(i0, i1, layout=None, hero=None, blue=None, side=None, at=None, size=1.0, rot=None, layer=None, fix=None,
          caps=False, hero2=None, hero2_blue=None):
    """Plan one phrase by hand: words i0..i1 (inclusive indices from words.json).
      layout: stack | top | bend | arch | scatter | lines   (None = choose automatically)
      hero:   index of the big word (None = automatic); blue: True/False (None = automatic)
      side:   "left" | "right" (stack / bend / lines);  at: (x, y) centre to force a position
      size:   scale for the whole phrase; rot: angle for bend; layer: "behind" | "front" (None = automatic)
      fix:    replacement text for the hero (e.g. "TEXT");  caps: hero in capitals at mega size
    Phrases planned by hand replace whatever auto() planned for the same words."""
    idx = list(range(i0, i1 + 1))
    GROUPS[:] = [g for g in GROUPS if not set(g["idx"]) & set(idx)]
    GROUPS.append(dict(idx=idx, layout=layout, hero=hero, blue=blue, side=side, at=at, size=size, rot=rot,
                       layer=layer, fix=fix, caps=caps, hero2=hero2, hero2_blue=hero2_blue, manual=True))
    GROUPS.sort(key=lambda g: g["idx"][0])


def auto(keys=(), blue_every=(1, 1, 0), max_words=4, layouts=None):
    """Plan every phrase not planned by hand. keys = words that must be heroes and blue (case-insensitive).
    blue_every = repeating pattern of which heroes are blue when no key word is in the phrase (1 = blue, 0 = white);
    the reference has about two blue heroes for every white one."""
    taken = set(i for g in GROUPS for i in g["idx"])
    cyc = layouts or ["stack", "top", "stack", "bend", "stack", "arch", "lines", "stack", "top", "bend"]
    n = 0
    for idx in chunk(max_words=max_words):
        if set(idx) & taken: continue
        h = pick_hero(idx, keys)
        isk = _clean(WORDS[h]["w"]) in [k.lower() for k in keys]
        lay = "scatter" if (not GROUPS and n == 0) else cyc[n % len(cyc)]
        GROUPS.append(dict(idx=idx, layout=lay, hero=h, blue=True if isk else bool(blue_every[n % len(blue_every)]),
                           side=None, at=None, size=1.0, rot=None, layer=None, fix=None, caps=False, manual=False))
        n += 1
    GROUPS.sort(key=lambda g: g["idx"][0])


# ============================================================== layout
class Item:
    """One word (or one letter of an arched word) on screen."""

    def __init__(self, text, x, y, size, role, blue, rot=0.0, t=0.0, tilt=None, wi=0, letters=False):
        self.text, self.x, self.y, self.size, self.role, self.blue = text, x, y, size, role, blue
        self.rot, self.t, self.tilt, self.wi, self.letters = rot, t, tilt, wi, letters
        self.layer = "behind"

    def box(self):
        w = tw(self.text, self.size, WEIGHTS[self.role]); h = self.size * 0.78
        a = math.radians(self.rot); cw = abs(w * math.cos(a)) + abs(h * math.sin(a)); ch = abs(w * math.sin(a)) + abs(h * math.cos(a))
        return (self.x - cw / 2, self.y - ch / 2, self.x + cw / 2, self.y + ch / 2)


def _bbox(items):
    bs = [it.box() for it in items]
    return (min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs))


def _shift(items, dx, dy):
    for it in items: it.x += dx; it.y += dy


def _scale(items, k, ox, oy):
    for it in items:
        it.size *= k; it.x = ox + (it.x - ox) * k; it.y = oy + (it.y - oy) * k


def _words(g):
    st = _sentence_starts(); res = []
    for i in g["idx"]:
        hero = i == g["hero"]
        txt = g["fix"] if (hero and g.get("fix")) else WORDS[i]["w"]
        txt = display(txt, i in st, hero)
        if hero and g.get("caps"): txt = txt.upper()
        res.append((i, txt, hero))
    return res


def _lines_of(ws, n=2):
    lines = []; cur = []
    for w in ws:
        cur.append(w)
        if len(cur) >= n: lines.append(cur); cur = []
    if cur: lines.append(cur)
    return lines


def _row(words, size, role, x_left, y, blue=False, k=1.0):
    """Lay a row of words left-aligned at x_left on baseline-centre y. Returns items and the row width."""
    items = []; x = x_left; sp = size * 0.26
    for (i, txt, hero) in words:
        w = tw(txt, size, WEIGHTS[role])
        items.append(Item(txt, x + w / 2, y, size, role, blue, wi=i, t=WORDS[i]["s"]))
        x += w + sp
    return items, (x - sp - x_left)


def _hero_role(g, txt):
    if g.get("caps") or (len(txt) > 1 and txt.isupper()): return "mega"
    return "hero"


def lay_stack(g, hd, k):
    """lead line (small) / HERO / tail line (small): lead left-aligned to the hero, tail right-aligned (reference:
    'or a motion / designer / to make it.', 'now you can / use', 'Comment / TEXT / and')."""
    ws = _words(g); h2 = g.get("hero2")
    sm = px("small", k)
    # lines: each big word (the hero, and hero2 if any) alone; small words share a line (max 3)
    lines = []; cur = []
    for w in ws:
        big = w[2] or w[0] == h2
        if big:
            if cur: lines.append(("small", cur)); cur = []
            lines.append(("hero" if w[2] else "hero2", [w]))
        else:
            cur.append(w)
            if len(cur) >= 3: lines.append(("small", cur)); cur = []
    if cur: lines.append(("small", cur))
    hli = [n for n, l in enumerate(lines) if l[0] == "hero"][0]
    hero = lines[hli][1][0]; role = _hero_role(g, hero[1]); hs = px(role, k)
    hw = tw(hero[1], hs, WEIGHTS[role])
    items = []; y = 0.0; rows = []
    for n, (kind, ws_) in enumerate(lines):
        if kind == "small": s, r, blue = sm, "small", False
        elif kind == "hero": s, r, blue = hs, role, g["blue"]
        else: s, r, blue = hs * 0.82, "hero", (g["blue"] if g.get("hero2_blue") is None else g["hero2_blue"])
        rows.append((n, kind, ws_, s, r, blue))
    # stack the rows top to bottom with tight leading, then align: above the hero = left edge, below = right edge
    tops = []; y = 0.0
    for (n, kind, ws_, s, r, blue) in rows:
        tops.append(y + s * 0.39); y += s * (0.80 if kind != "small" else 0.95)
    hy = tops[hli]
    for (n, kind, ws_, s, r, blue), cy in zip(rows, tops):
        if kind == "hero":
            items.append(Item(hero[1], 0, 0, hs, role, g["blue"], wi=hero[0], t=WORDS[hero[0]]["s"])); continue
        width = sum(tw(t[1], s, WEIGHTS[r]) for t in ws_) + s * 0.26 * (len(ws_) - 1)
        x0 = -hw / 2 + hs * 0.04 if n < hli else hw / 2 - width - hs * 0.02
        it, _ = _row(ws_, s, r, x0, cy - hy, blue=blue)
        items += it
    return items


def lay_lines(g, hd, k):
    """Mid-size white words, two per line, left-aligned ('You just / need to / give it'); the hero line is bigger."""
    ws = _words(g); items = []; y = 0; ms = px("mid", k)
    for line in _lines_of(ws, 2):
        hero = any(w[2] for w in line)
        s = px("hero", k) * 0.72 if hero else ms
        it, _ = _row(line, s, "hero" if hero else "mid", 0, y, blue=g["blue"] if hero else False)
        for x in it:
            if not any(w[0] == x.wi and w[2] for w in line): x.blue = False
        items += it; y += s * 0.98
    return items


def lay_top(g, hd, k):
    """The hero sits over the top of the head (behind the hair); the other words are a small stack beside the head
    (reference: 'now you can / use' + 'claude', 'the right / skill.', 'reels,')."""
    ws = _words(g); hi = [j for j, w in enumerate(ws) if w[2]][0]
    role = _hero_role(g, ws[hi][1]); hs = px(role, k)
    items = [Item(ws[hi][1], hd["cx"], max(hd["top"] - hs * 0.16, _safe()[1] * 0.6 + hs * 0.42), hs, role, g["blue"], wi=ws[hi][0], t=WORDS[ws[hi][0]]["s"])]
    items[0].fixed = True
    rest = ws[:hi] + ws[hi + 1:]
    if rest:
        sm = px("small", k); it, _ = _row(rest, sm, "small", 0, 0)
        for x in it: x.side_block = True
        items += it
    return items


def lay_bend(g, hd, k):
    """The whole phrase on one slanted baseline, the hero bigger in the line (reference: 'we already built it.')."""
    ws = _words(g); items = []; x = 0
    for (i, txt, hero) in ws:
        role = _hero_role(g, txt) if hero else "small"
        s = px(role, k) * (0.78 if hero else 1.0)
        w = tw(txt, s, WEIGHTS[role])
        it = Item(txt, x + w / 2, -s * 0.30 if hero else 0, s, role, g["blue"] if hero else False, wi=i, t=WORDS[i]["s"])
        items.append(it); x += w + px("small", k) * 0.26
    cx = x / 2
    for it in items: it.x -= cx
    rot = g["rot"] if g.get("rot") is not None else -24.0
    a = math.radians(rot)
    for it in items:
        it.x, it.y = it.x * math.cos(a) - it.y * math.sin(a), it.x * math.sin(a) + it.y * math.cos(a); it.rot = rot
    return items


def lay_scatter(g, hd, k):
    """The opener: words thrown around the head at different angles, the hero tilted in 3D
    (reference: 'This' vertical, 'text' tilted blue, 'effect' rotated up, 'is' small up top)."""
    ws = _words(g); hw = hd["w"]; cy = hd["top"] + hw * 0.65
    slots = [(-0.95, 0.10, -90, "small"), (-0.30, 1.05, -14, None), (0.85, 1.15, -30, "small"), (-1.05, -0.75, 0, "small"),
             (1.0, -0.4, 12, "small"), (0.2, 1.8, 0, "small")]
    items = []; j = 0
    for (i, txt, hero) in ws:
        if hero:
            sx, sy, r, _ = slots[1]
            role = _hero_role(g, txt)
            it = Item(txt, hd["cx"] + sx * hw, cy + sy * hw, px(role, k) * 0.9, role, g["blue"], rot=r, wi=i, t=WORDS[i]["s"],
                      tilt="perspective(700px) rotateY(22deg) rotateX(10deg)")
        else:
            while j == 1: j += 1
            sx, sy, r, role = slots[min(j, len(slots) - 1)]; j += 1
            it = Item(txt, hd["cx"] + sx * hw, cy + sy * hw, px("mid", k) * 0.92, "mid", False, rot=r, wi=i, t=WORDS[i]["s"])
        it.fixed = True
        items.append(it)
    return items


def lay_arch(g, hd, k):
    """The phrase curved around the head, reading clockwise over the top; the hero is bigger and blue at the crown
    (reference: 'to put the text behind you')."""
    ws = _words(g); hw = hd["w"]
    ccx, ccy = hd["cx"], hd["top"] + hw * 0.92
    sm = px("small", k) * 1.05; hs = px("hero", k) * 0.72
    R = hw * 1.08 + sm * 0.55
    segs = []
    for (i, txt, hero) in ws:
        s = hs if hero else sm; role = "hero" if hero else "small"
        segs.append((i, txt, hero, s, role, tw(txt, s, WEIGHTS[role])))
    gapw = sm * 0.30
    total = sum(sg[5] for sg in segs) + gapw * (len(segs) - 1)
    ang_total = total / R
    max_ang = math.radians(250)
    if ang_total > max_ang:        # too long for the circle: grow the radius
        R = total / max_ang; ang_total = max_ang
    # centre the hero at the crown when there is one, else centre the phrase
    hpos = None; acc = 0
    for sg in segs:
        if sg[2]: hpos = acc + sg[5] / 2
        acc += sg[5] + gapw
    # hero at the crown only when it sits inside the phrase; a hero at either end would hang the arch down one side
    if hpos is not None and 0.25 * total <= hpos <= 0.75 * total: a0 = -hpos / R
    else: a0 = -ang_total / 2
    a0 = max(a0, -max_ang / 2 - 0.1); items = []; acc = 0
    for (i, txt, hero, s, role, wpx) in segs:
        f = font(s, WEIGHTS[role]); xl = acc
        for ch in txt:
            cw = f.getlength(ch) + TRACK * s
            ang = a0 + (xl + cw / 2) / R
            r_ = R + (s - sm) * 0.35
            x = ccx + r_ * math.sin(ang); y = ccy - r_ * math.cos(ang)
            it = Item(ch, x, y, s, role, g["blue"] if hero else False, rot=math.degrees(ang), wi=i, t=WORDS[i]["s"], letters=True)
            it.fixed = True
            items.append(it); xl += cw
        acc += wpx + gapw
    return items


LAYOUTS = {"stack": lay_stack, "lines": lay_lines, "top": lay_top, "bend": lay_bend, "scatter": lay_scatter, "arch": lay_arch}

SAFE = {"short": dict(top=0.10, bottom=0.20, side=0.05), "long": dict(top=0.06, bottom=0.10, side=0.04)}


def _safe():
    s = SAFE["short" if H > W else "long"]
    return (W * s["side"], H * s["top"], W * (1 - s["side"]), H * (1 - s["bottom"]))


def _place_block(items, si, hd, pref_side, at=None):
    """Move a free-floating block (stack / lines / bend / the side words of 'top') to the spot around the head that
    covers the person least, preferring pref_side and head-to-chest height. Shrinks the block up to 30 % if needed."""
    sx0, sy0, sx1, sy1 = _safe()
    if at:
        b = _bbox(items); _shift(items, at[0] - (b[0] + b[2]) / 2, at[1] - (b[1] + b[3]) / 2); return
    b = _bbox(items); bcx, bcy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    best = None
    fx0, fx1 = hd["cx"] - hd["w"] * 0.55, hd["cx"] + hd["w"] * 0.55          # the face itself: never cover it
    fy0, fy1 = hd["top"] + hd["w"] * 0.30, hd["top"] + hd["w"] * 1.30
    cy0 = hd["top"] + hd["w"] * 0.75
    step = max(8, int(U * 7))
    for k in (1.0, 0.88, 0.76):
        bw, bh = (b[2] - b[0]) * k, (b[3] - b[1]) * k
        if bw > sx1 - sx0 or bh > sy1 - sy0: continue
        for yy in range(int(sy0 + bh / 2), int(sy1 - bh / 2) + 1, step):
            for xx in range(int(sx0 + bw / 2), int(sx1 - bw / 2) + 1, step):
                box = (xx - bw / 2, yy - bh / 2, xx + bw / 2, yy + bh / 2)
                side = -1 if xx < hd["cx"] else 1
                cost = (_overlap(si, box) * 6.0 + abs(yy - cy0) / H * 1.6
                        + (0.6 if pref_side and side != pref_side else 0)
                        + abs(abs(xx - hd["cx"]) - (hd["w"] * 0.55 + bw / 2)) / W * 1.2 + (1 - k) * 1.5)
                if box[0] < fx1 and box[2] > fx0 and box[1] < fy1 and box[3] > fy0: cost += 5
                if best is None or cost < best[0]: best = (cost, xx, yy, k)
        if best and best[0] < 0.9: break
    if best is None: return
    cost, xx, yy, k = best
    if k != 1.0: _scale(items, k, bcx, bcy)
    b = _bbox(items); _shift(items, xx - (b[0] + b[2]) / 2, yy - (b[1] + b[3]) / 2)


def _layout(g, gi, prev_side):
    si = shot_at(WORDS[g["idx"][0]]["s"]); hd = SHOTS[si]["head"]
    if g["hero"] is None: g["hero"] = pick_hero(g["idx"])
    if g["blue"] is None: g["blue"] = True
    lay = g["layout"] or "stack"
    nchar = sum(len(WORDS[i]["w"]) for i in g["idx"])
    # fall back when a layout cannot fit this shot
    if lay == "top" and hd["top"] < _safe()[1] * 0.6 + px("hero") * 0.25: lay = "stack"
    if lay == "arch" and (len(g["idx"]) < 3 or nchar > 30 or hd["top"] - hd["w"] * 0.2 < _safe()[1]): lay = "stack"
    if lay == "scatter" and hd["top"] < _safe()[1] * 0.5: lay = "stack"
    g["layout_used"] = lay
    items = LAYOUTS[lay](g, hd, g.get("size", 1.0))
    free = [it for it in items if not getattr(it, "fixed", False)]
    side = {"left": -1, "right": 1}.get(g.get("side"), -prev_side if prev_side else None)
    if free:
        _place_block(free, si, hd, side, g.get("at"))
    elif g.get("at"):
        b = _bbox(items); _shift(items, g["at"][0] - (b[0] + b[2]) / 2, g["at"][1] - (b[1] + b[3]) / 2)
    # behind or in front of the person: behind unless the word would mostly hide under the body
    for it in items:
        ov = _overlap(si, it.box())
        it.layer = g["layer"] or ("behind" if (ov < 0.35 or (lay in ("top", "arch") and getattr(it, "fixed", False))) else "front")
    b = _bbox(free or items); used = -1 if (b[0] + b[2]) / 2 < hd["cx"] else 1
    return items, used, si


def _timing():
    """Start / end of every phrase: on its first word; out when the next phrase starts, or 0.12 s before a cut,
    or after a 1.4 s hold in a pause."""
    cuts = [s["t0"] for s in SHOTS[1:]]
    for gi, g in enumerate(GROUPS):
        t0 = WORDS[g["idx"][0]]["s"] - 0.04
        last = WORDS[g["idx"][-1]]
        nxt = WORDS[GROUPS[gi + 1]["idx"][0]]["s"] - 0.06 if gi + 1 < len(GROUPS) else DUR
        t1 = min(nxt, last["e"] + 1.4)
        for c in cuts:
            if t0 < c <= t1 + 0.12: t1 = min(t1, c - 0.12)
        g["t0"], g["t1"] = round(max(0, t0), 3), round(max(t0 + 0.3, t1), 3)


# ============================================================== cards
def card(kind, t0, t1, text="", title=None, x=None, y=None, items=None, scale=1.0):
    """A card in front of everything.
      kind="me":       a frosted-glass note  'me:' + one line of text           (reference 0.96-2.4 s)
      kind="comments": a stack of dark comment bubbles, items=[(name, text), ...]  (reference 2.46-3.6 s)
      kind="prompt":   a white 'Claude' prompt card with an orange input + send   (reference 9.2-12.8 s)
    x, y = the card's top-left in frame px (None = a default corner for the kind)."""
    CARDS.append(dict(kind=kind, t0=t0, t1=t1, text=text, title=title, x=x, y=y, items=items or [], scale=scale, id=uid("cd")))


def _card_html(c):
    k = c["scale"] * U
    if c["kind"] == "me":
        x = c["x"] if c["x"] is not None else W - 118 * k - W * 0.04
        y = c["y"] if c["y"] is not None else H * 0.52
        return (f'<div id="{c["id"]}" class="card me" style="left:{x:.0f}px;top:{y:.0f}px;width:{108 * k:.0f}px;padding:{6 * k:.0f}px;border-radius:{9 * k:.0f}px;opacity:0">'
                f'<div class="me-t" style="font-size:{10 * k:.1f}px;margin-bottom:{4 * k:.0f}px">{esc(c["title"] or "me:")}</div>'
                f'<div class="me-b" style="border-radius:{6 * k:.0f}px;padding:{4 * k:.0f}px {5 * k:.0f}px;gap:{4 * k:.0f}px">'
                f'<div class="av" style="width:{9 * k:.0f}px;height:{9 * k:.0f}px"></div>'
                f'<div style="font-size:{6.6 * k:.1f}px;line-height:1.25"><b>me</b> <span class="vd" style="width:{4.5 * k:.1f}px;height:{4.5 * k:.1f}px"></span> {esc(c["text"])}'
                f'<div class="rp" style="font-size:{5 * k:.1f}px">2h &nbsp;Reply</div></div></div></div>')
    if c["kind"] == "comments":
        x = c["x"] if c["x"] is not None else W * 0.01
        y = c["y"] if c["y"] is not None else H * 0.01
        cols = ["#E36A3A", "#4DB38A", "#5B8DEF", "#B36AD9", "#E0A030"]
        rows = []
        for n, (name, text) in enumerate(c["items"]):
            off = (28 * k if n % 2 else 0)
            rows.append(f'<div id="{c["id"]}r{n}" class="cm" style="margin-left:{off:.0f}px;border-radius:{7 * k:.0f}px;padding:{4 * k:.0f}px {7 * k:.0f}px {4 * k:.0f}px {4 * k:.0f}px;gap:{5 * k:.0f}px;margin-bottom:{3 * k:.0f}px">'
                        f'<div class="ava" style="width:{11 * k:.0f}px;height:{11 * k:.0f}px;background:{cols[n % len(cols)]};font-size:{6 * k:.1f}px">{esc(name[:1].upper())}</div>'
                        f'<div style="font-size:{7.2 * k:.1f}px;line-height:1.22"><b>{esc(name)}</b> <span class="vd" style="width:{4.5 * k:.1f}px;height:{4.5 * k:.1f}px"></span> {esc(text)}'
                        f'<div class="rp" style="font-size:{5 * k:.1f}px">1h &nbsp;Reply</div></div></div>')
        return f'<div id="{c["id"]}" class="card cms" style="left:{x:.0f}px;top:{y:.0f}px;width:{118 * k:.0f}px;opacity:0">{"".join(rows)}</div>'
    if c["kind"] == "prompt":
        x = c["x"] if c["x"] is not None else W - 128 * k - W * 0.025
        y = c["y"] if c["y"] is not None else H * 0.025
        return (f'<div id="{c["id"]}" class="card pr" style="left:{x:.0f}px;top:{y:.0f}px;width:{124 * k:.0f}px;padding:{6 * k:.0f}px {7 * k:.0f}px;border-radius:{9 * k:.0f}px;opacity:0">'
                f'<div class="pr-h" style="font-size:{8.4 * k:.1f}px;gap:{4 * k:.0f}px;margin-bottom:{5 * k:.0f}px"><span class="ast" style="font-size:{9 * k:.1f}px">&#10035;</span>{esc(c["title"] or "Claude")}</div>'
                f'<div class="pr-r" style="gap:{5 * k:.0f}px"><div class="pr-i" style="font-size:{6.4 * k:.1f}px;border-radius:{4 * k:.0f}px;padding:{3 * k:.0f}px {4 * k:.0f}px;border-width:{max(1, 0.9 * k):.1f}px">{esc(c["text"])}</div>'
                f'<div class="pr-s" style="width:{10 * k:.0f}px;height:{10 * k:.0f}px;font-size:{7 * k:.1f}px">&#8593;</div></div></div>')
    raise ValueError(c["kind"])


def _card_js(c):
    i = c["id"]; t0, t1 = c["t0"], c["t1"]
    if c["kind"] == "comments":
        js = [f'tl.set("#{i}", {{ opacity: 1 }}, {t0});']
        for n in range(len(c["items"])):
            js.append(f'tl.fromTo("#{i}r{n}", {{ opacity: 0, y: {-8 * U:.1f}, scale: 0.9, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.22, ease: "back.out(1.6)", immediateRender: false }}, {t0 + n * 0.09:.3f});')
        js.append(f'tl.to("#{i}", {{ opacity: 0, filter: "blur(8px)", duration: 0.14, ease: "power2.in" }}, {t1 - 0.14:.3f});')
        return js
    return [f'tl.fromTo("#{i}", {{ opacity: 0, scale: 0.86, filter: "blur(10px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.26, ease: "back.out(1.5)", immediateRender: false }}, {t0});',
            f'tl.to("#{i}", {{ opacity: 0, scale: 1.04, filter: "blur(10px)", duration: 0.16, ease: "power2.in" }}, {t1 - 0.16:.3f});']


# ============================================================== sound
def sfx(name, t, vol=0.5):
    SFX.append((round(max(0, t), 3), name, vol))


def _rms_db(path):
    import numpy as np
    with wave.open(path) as wf:
        sr, ch, n, sw = wf.getframerate(), wf.getnchannels(), wf.getnframes(), wf.getsampwidth()
        raw = wf.readframes(n)
    if sw == 3:
        b = np.frombuffer(raw, np.uint8).reshape(-1, 3)
        x = (b[:, 0].astype(np.int32) | (b[:, 1].astype(np.int32) << 8) | (b[:, 2].astype(np.int32) << 16))
        x = np.where(x >= 1 << 23, x - (1 << 24), x) / float(1 << 23)
    else:
        dt = {2: np.int16, 4: np.int32}[sw]; x = np.frombuffer(raw, dt) / float(np.iinfo(dt).max)
    x = x.reshape(-1, ch).mean(1); blk = 4800; k = len(x) // blk
    e = (x[:k * blk].reshape(k, blk) ** 2).mean(1)
    e = e[e > (e.max() * 1e-3)] if len(e) else e
    return 10 * np.log10(e.mean() + 1e-12)


# ============================================================== render
CSS = """
    .g { position: absolute; inset: 0; }
    .it { position: absolute; left: 0; top: 0; white-space: nowrap; will-change: transform; }
    .mv { position: relative; }
    .w { font-weight: 800; letter-spacing: %(tr)sem; line-height: 1; display: block; }
    .wh { color: #FFFFFF; text-shadow: 0 %(s1)spx %(s2)spx rgba(0,0,0,0.38), 0 0 %(s3)spx rgba(0,0,0,0.18); }
    .whx { text-shadow: 0 %(e1)spx 0 #D4D9DF, 0 %(e2)spx 0 #B9C0C8, 0 %(s1)spx %(s2)spx rgba(0,0,0,0.42); }
    .ext { position: absolute; left: 0; top: 0; color: %(edge)s; }
    .fc { position: relative; background: %(grad)s; -webkit-background-clip: text; background-clip: text; color: transparent; }
    .card { position: absolute; transform-origin: 50%% 0%%; font-family: "IT", sans-serif; }
    .me { background: rgba(236,238,242,0.62); border: 1px solid rgba(255,255,255,0.75); box-shadow: 0 10px 30px rgba(0,0,0,0.25); backdrop-filter: blur(10px); }
    .me-t { text-align: center; font-weight: 800; color: #1b1d22; }
    .me-b { display: flex; align-items: flex-start; background: rgba(255,255,255,0.78); color: #2a2d33; }
    .av { flex: none; border-radius: 50%%; background: radial-gradient(circle at 40%% 35%%, #FF9A6B, #E0582A); }
    .vd { display: inline-block; border-radius: 50%%; background: #3B8BEB; vertical-align: middle; }
    .rp { color: #8b8f97; margin-top: 2px; }
    .cms .cm { display: flex; align-items: flex-start; width: max-content; max-width: 100%%; background: rgba(28,29,33,0.86); color: #fff; box-shadow: 0 6px 18px rgba(0,0,0,0.3); }
    .ava { flex: none; border-radius: 50%%; color: #fff; display: flex; align-items: center; justify-content: center; font-weight: 800; }
    .pr { background: #fff; box-shadow: 0 10px 34px rgba(0,0,0,0.30); border: 1px solid #ECECEC; color: #1b1d22; }
    .pr-h { display: flex; align-items: center; font-weight: 800; }
    .ast { color: #D97757; }
    .pr-r { display: flex; align-items: center; }
    .pr-i { flex: 1; border: solid #E8936B; color: #C4582E; background: #FFF8F4; line-height: 1.25; font-weight: 600; }
    .pr-s { flex: none; border-radius: 50%%; background: #E8794A; color: #fff; display: flex; align-items: center; justify-content: center; font-weight: 800; }
"""


def _word_html(it, gid, n):
    eid = f"{gid}w{n}"; fid = f"{gid}f{n}"
    role = it.role; s = it.size
    tilt = (" " + it.tilt) if it.tilt else ""
    outer = (f'<div class="it" style="transform: translate({it.x:.1f}px, {it.y:.1f}px) translate(-50%, -50%) rotate({it.rot:.2f}deg){tilt}">')
    if it.blue:
        depth = max(2, int(s * (0.075 if role == "mega" else 0.05)))
        ext = ", ".join(f"{d * 0.55:.1f}px {d:.1f}px 0 {EDGE}" for d in range(1, depth + 1))
        drop = f", {depth * 0.6:.1f}px {depth + s * 0.04:.1f}px {s * 0.10:.1f}px rgba(0,0,0,0.35)"
        inner = (f'<span class="w ext" style="font-size:{s:.1f}px;font-weight:{WEIGHTS[role]};text-shadow:{ext}{drop}">{esc(it.text)}</span>'
                 f'<span class="w fc" style="font-size:{s:.1f}px;font-weight:{WEIGHTS[role]}">{esc(it.text)}</span>')
    else:
        big = role in ("hero", "mega", "mid") and s > 26 * U
        cls = "w wh" + (" whx" if big else "")
        inner = f'<span class="{cls}" style="font-size:{s:.1f}px;font-weight:{WEIGHTS[role]}">{esc(it.text)}</span>'
    return eid, fid, f'{outer}<div id="{eid}" class="mv" style="opacity:0;filter:url(#{fid})">{inner}</div></div>'


def _caps_comp(layer, plans):
    html, js, defs = [], [], []
    for gi, (g, items, si) in enumerate(plans):
        mine = [it for it in items if it.layer == layer]
        if not mine: continue
        gid = f"{layer[0]}g{gi}"
        words_html = []
        # entry direction per word: alternate, the hero comes from the side it sits on
        for n, it in enumerate(mine):
            eid, fid, h = _word_html(it, gid, n)
            words_html.append(h)
            hero = it.role in ("hero", "mega")
            d = 1 if (it.x > SHOTS[si]["head"]["cx"]) else -1
            if it.letters:
                bx = 0; off = 0; dur = 0.20
                defs.append(f'<filter id="{fid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="0 0"/></filter>')
                t = it.t + 0.012 * (n % 8)
                js.append(f'tl.fromTo("#{eid}", {{ opacity: 0, scale: 1.25 }}, {{ opacity: 1, scale: 1, duration: {dur}, ease: "expo.out", immediateRender: false }}, {t - 0.02:.3f});')
                js.append(f'tl.fromTo("#{fid} feGaussianBlur", {{ attr: {{ stdDeviation: "{6 * U:.1f} {6 * U:.1f}" }} }}, {{ attr: {{ stdDeviation: "0 0" }}, duration: {dur}, ease: "expo.out", immediateRender: false }}, {t - 0.02:.3f});')
                continue
            wpx = tw(it.text, it.size, WEIGHTS[it.role])
            off = (0.55 * wpx + 14 * U) * d if hero else (0.25 * wpx + 6 * U) * d
            blur = (22 if hero else 10) * U
            dur = 0.24 if hero else 0.18
            defs.append(f'<filter id="{fid}" x="-80%" y="-50%" width="260%" height="200%"><feGaussianBlur stdDeviation="0 0"/></filter>')
            t = it.t - 0.03
            js.append(f'tl.fromTo("#{eid}", {{ opacity: 0, x: {off:.1f} }}, {{ opacity: 1, x: 0, duration: {dur}, ease: "expo.out", immediateRender: false }}, {t:.3f});')
            js.append(f'tl.fromTo("#{fid} feGaussianBlur", {{ attr: {{ stdDeviation: "{blur:.1f} 0" }} }}, {{ attr: {{ stdDeviation: "0 0" }}, duration: {dur + 0.04:.2f}, ease: "expo.out", immediateRender: false }}, {t:.3f});')
        html.append(f'<div id="{gid}" class="g" style="opacity:0">{"".join(words_html)}</div>')
        js.append(f'tl.set("#{gid}", {{ opacity: 1, filter: "blur(0px)", scale: 1 }}, {g["t0"]});')
        js.append(f'tl.fromTo("#{gid}", {{ opacity: 1, filter: "blur(0px)", scale: 1 }}, {{ opacity: 0, filter: "blur({9 * U:.1f}px)", scale: 1.03, duration: 0.14, ease: "power2.in", immediateRender: false }}, {g["t1"] - 0.14:.3f});')
    if not html: return None
    name = "capsB" if layer == "behind" else "capsF"
    css = CSS % dict(tr=TRACK, s1=f"{2 * U:.1f}", s2=f"{6 * U:.1f}", s3=f"{14 * U:.1f}", e1=f"{1.0 * U:.1f}", e2=f"{1.8 * U:.1f}",
                     edge=EDGE, grad=GRAD)
    doc = f'''<template>
  <style>
    @font-face {{ font-family: "IT"; src: url("assets/fonts/InterTight.ttf") format("truetype"); font-weight: 100 900; }}
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "IT", sans-serif; -webkit-font-smoothing: antialiased; }}
{css}
  </style>
  <div id="root" data-composition-id="{name}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
    <svg width="0" height="0" style="position:absolute"><defs>{"".join(defs)}</defs></svg>
{chr(10).join("    " + h for h in html)}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join("      " + j for j in js)}
      tl.set({{}}, {{}}, {DUR});
      window.__timelines["{name}"] = tl;
    }})();
  </script>
</template>
'''
    open(os.path.join(C, name + ".html"), "w", encoding="utf-8").write(doc)
    return name


def _cards_comp():
    if not CARDS: return None
    html = [_card_html(c) for c in CARDS]
    js = [j for c in CARDS for j in _card_js(c)]
    css = CSS % dict(tr=TRACK, s1="2", s2="6", s3="14", e1="1", e2="2", edge=EDGE, grad=GRAD)
    doc = f'''<template>
  <style>
    @font-face {{ font-family: "IT"; src: url("assets/fonts/InterTight.ttf") format("truetype"); font-weight: 100 900; }}
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "IT", sans-serif; -webkit-font-smoothing: antialiased; }}
{css}
  </style>
  <div id="root" data-composition-id="cards" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
{chr(10).join("    " + h for h in html)}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join("      " + j for j in js)}
      tl.set({{}}, {{}}, {DUR});
      window.__timelines["cards"] = tl;
    }})();
  </script>
</template>
'''
    open(os.path.join(C, "cards.html"), "w", encoding="utf-8").write(doc)
    return "cards"


def plan_table():
    """Print the phrase plan (what auto() / group() decided) - show it to the user for a first video."""
    for gi, g in enumerate(GROUPS):
        ws = " ".join(("[" + WORDS[i]["w"] + "]") if i == g["hero"] else WORDS[i]["w"] for i in g["idx"])
        print(f'{gi:3d} {WORDS[g["idx"][0]]["s"]:6.2f}s  {g.get("layout_used", g["layout"] or "auto"):7s} {"blue " if g["blue"] else "white"}  idx {g["idx"][0]}-{g["idx"][-1]}  {ws}')


def build(music="assets/music/bed.wav", music_db=-20.0, voice="assets/voice/voice.wav", clicks=True, click_vol=0.22,
          sub_vol=0.75, card_vol=0.35):
    """Lay out every phrase, write the compositions and index.html. music_db = the bed's level against the voice."""
    for g in GROUPS:
        if g["hero"] is None: g["hero"] = pick_hero(g["idx"])
    _timing()
    plans = []; prev = None
    for gi, g in enumerate(GROUPS):
        items, used, si = _layout(g, gi, prev); prev = used
        plans.append((g, items, si))
    nb = _caps_comp("behind", plans); nf = _caps_comp("front", plans); nc = _cards_comp()
    # sound: a click per word, a sub hit per cut, a pop per card
    if clicks:
        for g, items, si in plans:
            for i in g["idx"]: sfx("click", WORDS[i]["s"] - 0.02, click_vol * (1.6 if i == g["hero"] else 1.0))
    for s in SHOTS[1:]: sfx("sub", s["t0"] - 0.01, sub_vol)
    for c in CARDS: sfx("pop", c["t0"], card_vol)
    # root
    vlen = round(PROJ.get("duration", DUR), 3)
    face = PROJ.get("face", "assets/face/face.mp4"); cut = PROJ.get("cutout")
    has_cut = bool(cut) and os.path.exists(os.path.join(OUT, cut))
    js = []
    for s in SHOTS:
        hd = s["head"]; ox = hd["cx"] / W * 100; oy = (hd["top"] + hd["w"] * 0.6) / H * 100
        p0, p1 = s["push"]
        js.append(f'tl.set(["#vw", "#cw"], {{ transformOrigin: "{ox:.1f}% {oy:.1f}%" }}, {s["t0"]});')
        js.append(f'tl.fromTo(["#vw", "#cw"], {{ scale: {p0} }}, {{ scale: {p1}, duration: {round(s["t1"] - s["t0"], 3)}, ease: "power1.out", immediateRender: {"true" if s["t0"] == 0 else "false"} }}, {s["t0"]});')
    hosts = []; z = 10
    def host(n, kind, z):
        return (f'      <div id="h-{n}" class="host" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="0" '
                f'data-duration="{DUR}" data-track-index="{z}" data-track-kind="{kind}" data-width="{W}" data-height="{H}" style="z-index:{z}"></div>')
    if nb: hosts.append(host(nb, "captions", 10))
    cutlayer = (f'      <div id="cw" class="layer" style="z-index:20"><video id="vcut" class="clip" src="{cut}" data-start="0" data-duration="{vlen}" '
                f'data-track-index="3" muted playsinline style="position:absolute;left:0;top:0;width:{W}px;height:{H}px"></video></div>') if has_cut else \
        '      <div id="cw" class="layer" style="z-index:20"></div>'
    if nf: hosts.append(host(nf, "captions", 30))
    if nc: hosts.append(host(nc, "graphics", 40))
    lens = {}
    for (_, n, _) in SFX:
        if n not in lens:
            with wave.open(os.path.join(OUT, "assets", "sfx", n + ".wav")) as wf: lens[n] = wf.getnframes() / wf.getframerate()
    SFX.sort()
    audio = "\n".join(f'      <audio id="sfx{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{round(min(lens[n], DUR - t - 0.01), 3)}" '
                      f'data-track-index="{60 + i % 16}" data-volume="{round(v, 3)}"></audio>' for i, (t, n, v) in enumerate(SFX) if t < DUR - 0.05)
    vtrack = ""; vdb = None
    if voice and os.path.exists(os.path.join(OUT, voice)):
        with wave.open(os.path.join(OUT, voice)) as wf: vl = round(min(DUR, wf.getnframes() / wf.getframerate()), 3)
        vtrack = f'      <audio id="voice" class="clip" src="{voice}" data-start="0" data-duration="{vl}" data-track-index="50" data-volume="1"></audio>'
        vdb = _rms_db(os.path.join(OUT, voice))
    mtrack = ""
    if music and os.path.exists(os.path.join(OUT, music)):
        mvol = 0.1
        if vdb is not None:
            mvol = round(min(1.0, 10 ** ((vdb + music_db - _rms_db(os.path.join(OUT, music))) / 20)), 3)
        with wave.open(os.path.join(OUT, music)) as wf: ml = wf.getnframes() / wf.getframerate()
        mtrack = f'      <audio id="music" class="clip" src="{music}" data-start="0" data-duration="{round(min(DUR, ml), 3)}" data-track-index="51" data-volume="{mvol}"></audio>'
        print(f"music volume {mvol} ({music_db} dB under the voice)")
    index = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      .host {{ position: absolute; inset: 0; }}
      .layer {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
      <div id="vw" class="layer" style="z-index:1"><video id="vface" class="clip" src="{face}" data-start="0" data-duration="{vlen}" data-track-index="1" muted playsinline style="position:absolute;left:0;top:0;width:{W}px;height:{H}px"></video></div>
{hosts[0] if nb else ""}
{cutlayer}
{chr(10).join(hosts[1:] if nb else hosts)}
{vtrack}
{mtrack}
{audio}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + j for j in js)}
      tl.set({{}}, {{}}, {DUR});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(index)
    plan_table()
    nfront = sum(1 for _, items, _ in plans for it in items if it.layer == "front")
    print(f"{W}x{H}  {DUR}s  phrases: {len(GROUPS)}  shots: {len(SHOTS)}  cards: {len(CARDS)}  sfx: {len(SFX)}  "
          f"words in front of the person: {nfront}  cut-out: {'yes' if has_cut else 'NO (all text in front)'}")
