"""Clean Split engine: a clean white talking-head launch / news Short (9:16).

The presenter alternates between four worlds, one sentence each, with hard cuts on the first word:
  face   - the presenter full frame; a white caption pill at 46 % of the height
  split  - a white top half (optional header + a rounded shadow card holding the product), the presenter in the
           bottom half, the caption pill sitting on the seam
  panel  - a full white page: accent icon + product name, a big title, a rounded shadow card; caption under the card
  broll  - a full-bleed clip with big white bold centred words (the pill captions are off)

Captions are one phrase at a time in black on a white rounded pill (thin grey border), keywords tinted; they hard-cut
in, and a phrase holding a tinted word pops (scale 0.9 -> 1, 0.12 s). Cards enter with scale 0.9 -> 1 + fade,
0.25 s power3.out, with a soft pop; screenshots push in 100 -> 104 %.

A build script (tools/build.py) does:
    import cs as N, beats as B
    N.setup(".", words="assets/words.json", dur=55.6)
    N.brand(name="AI Builder Tour", accent="#D97757")
    N.face(cx=956, eye_y=330)
    N.Scene("hook", 0.0, 1.04, world="face")
    s = N.Scene("demo", 1.04, 4.26, world="split")
    c = N.card(s, t=1.04)                      # the card's default place depends on the world
    B.media(c, "assets/img/shot.png")
    N.captions(tint=[5, (9, 11)], fix={...})
    N.build(music="assets/music/bed.wav")

Every time is absolute seconds of the final video. Coordinates are 1080 x 1920 frame pixels. 9:16 only.
Read template/EDITING_GUIDELINES.md before building.
"""
import os, json, re, wave, html as _html
from PIL import ImageFont

OUT = "."; C = "compositions"; W, H = 1080, 1920; DUR = 30.0
WORDS = []; SCENES = []; SFX = []; CAPS = []
FACE = dict(src="assets/face/face.mp4", vlen=None, cx=960, eye_y=335, full_scale=1.85, full_eye=0.31,
            split_scale=1.1, split_eye=1200, sw=1920, sh=1080)
BRAND = dict(name="Product", icon=None, accent="#D97757")
INK = "#111111"; TINT = "#7B5CFF"; CREAM = "#F7F5EF"; LINE = "#E6E4DF"
SEAM = 960                                  # split: top half 0-960 graphics, 960-1920 presenter
CARD = {"split": (60, 150, 960, 700),       # x, y, w, h
        "panel": (60, 560, 960, 760)}
CAP_Y = {"face": 880, "split": 925, "panel": 1420}
_uid = [0]


def uid(p="e"):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


def esc(s):
    return _html.escape(str(s), quote=True)


def setup(out, words="assets/words.json", dur=None):
    global OUT, C, DUR
    OUT = out; C = os.path.join(out, "compositions"); os.makedirs(C, exist_ok=True)
    SCENES.clear(); SFX.clear(); CAPS.clear(); _uid[0] = 0
    d = json.load(open(os.path.join(out, words), encoding="utf-8"))
    ws = d["words"] if isinstance(d, dict) else d
    WORDS[:] = [{"w": w.get("w", w.get("text", w.get("word"))).strip(), "s": float(w.get("s", w.get("start"))), "e": float(w.get("e", w.get("end")))} for w in ws]
    DUR = round(float(dur if dur is not None else WORDS[-1]["e"] + 1.0), 3)


def brand(**kw):
    """name = the product / show name in the header row; icon = path to a small square logo (svg/png) or None for the
    built-in accent spark; accent = the header icon colour (also used for checklist dots and buttons)."""
    BRAND.update(kw)


def face(**kw):
    """cx / eye_y = the point between the eyes in the source video (pixels). full_scale = source -> frame scale in the
    full-frame world (the picture must cover 1920 px of height), full_eye = where the eyes sit (fraction of the height).
    split_scale / split_eye = the same for the bottom half of the split (eyes at split_eye px)."""
    FACE.update(kw)
    import subprocess
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json",
                        os.path.join(OUT, FACE["src"])], capture_output=True, text=True)
    info = json.loads(r.stdout)
    FACE["sw"], FACE["sh"] = info["streams"][0]["width"], info["streams"][0]["height"]
    if FACE["vlen"] is None: FACE["vlen"] = round(float(info["format"]["duration"]), 3)


_fc = {}


def font(size, weight=600):
    k = (size, weight)
    if k not in _fc:
        f = ImageFont.truetype(os.path.join(OUT, "assets/fonts/InterTight.ttf"), size)
        f.set_variation_by_axes([weight]); _fc[k] = f
    return _fc[k]


def tw(s, size, weight=600, ls=-0.01):
    return font(size, weight).getlength(s) + ls * size * len(s)


SPARK = ('<svg viewBox="0 0 40 40" width="100%" height="100%"><g fill="{c}">'
         + "".join(f'<rect x="18" y="2" width="4" height="16" rx="2" transform="rotate({a} 20 20)"/>' for a in range(0, 360, 30))
         + '</g></svg>')


def icon_html(size, colour=None):
    if BRAND.get("icon"):
        return f'<img src="{BRAND["icon"]}" alt="" style="width:{size}px;height:{size}px;object-fit:contain;display:block">'
    return f'<div style="width:{size}px;height:{size}px">{SPARK.format(c=colour or BRAND["accent"])}</div>'


# ============================================================== scenes
class Scene:
    """One sentence = one world. world: face | split | panel | broll."""

    def __init__(self, name, t0, t1, world="face", cap_y=None):
        assert world in ("face", "split", "panel", "broll"), world
        self.name, self.t0, self.t1, self.world = name, round(t0, 3), round(t1, 3), world
        self.cap_y = cap_y
        self.html = []; self.js = []
        SCENES.append(self)

    def T(self, t):
        return round(t - self.t0, 3)

    def add(self, h): self.html.append(h)

    def tl(self, js): self.js.append(js)

    def write(self):
        dur = round(self.t1 - self.t0, 3)
        bg = {"panel": "#ffffff", "split": "transparent", "face": "transparent", "broll": "#000"}[self.world]
        top = f'<div class="abs" style="left:0;top:0;width:{W}px;height:{SEAM}px;background:#fff"></div>' if self.world == "split" else ""
        doc = f'''<template>
  <style>
    @font-face {{ font-family: "IT"; src: url("assets/fonts/InterTight.ttf") format("truetype"); font-weight: 100 900; }}
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "IT", sans-serif; -webkit-font-smoothing: antialiased; color: {INK}; background: {bg}; }}
{CSS}
  </style>
  <div id="root" data-composition-id="{self.name}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
    {top}
{chr(10).join("    " + h for h in self.html)}
  </div>
  <script>
    (function () {{
      const S0 = {self.t0};
      const T = (t) => Math.max(0, +(t - S0).toFixed(3));
      const tl = gsap.timeline({{ paused: true }});
{LIBJS}
{chr(10).join("      " + j for j in self.js)}
      tl.set({{}}, {{}}, {dur});
      window.__timelines["{self.name}"] = tl;
    }})();
  </script>
</template>
'''
        open(os.path.join(C, self.name + ".html"), "w", encoding="utf-8").write(doc)


CSS = f'''    .abs {{ position: absolute; }}
    .card {{ position: absolute; border-radius: 22px; background: #fff; border: 1.5px solid {LINE}; box-shadow: 0 8px 24px rgba(0,0,0,.08); overflow: hidden; opacity: 0; }}
    .card.dark {{ background: #161616; border-color: #262626; }}
    .card.cream {{ background: {CREAM}; }}
    .card.bare {{ background: transparent; border: none; box-shadow: none; }}
    .cin {{ position: absolute; inset: 0; }}
    .hdr {{ position: absolute; display: flex; align-items: center; gap: 14px; font-weight: 600; letter-spacing: -0.01em; white-space: nowrap; }}
    .ttl {{ position: absolute; font-weight: 600; letter-spacing: -0.02em; line-height: 1.05; white-space: nowrap; }}
    .fill {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; }}
    .row {{ position: absolute; display: flex; align-items: center; }}
    .pop {{ opacity: 0; }}
    .cur {{ position: absolute; left: 0; top: 0; width: 44px; height: 44px; opacity: 0; z-index: 80; filter: drop-shadow(0 2px 3px rgba(0,0,0,.35)); }}'''

LIBJS = '''      const typeText = (sel, text, t0, cps) => {
        const el = document.querySelector(sel); if (!el) return;
        const n = text.length, d = n / cps; const o = { k: 0 };
        tl.fromTo(o, { k: 0 }, { k: n, duration: d, ease: "none", immediateRender: false, onUpdate: () => { el.textContent = text.slice(0, Math.round(o.k)); } }, T(t0));
      };
      const countTo = (sel, a, b, t0, d, pre, suf) => {
        const el = document.querySelector(sel); if (!el) return; const o = { v: a };
        tl.to(o, { v: b, duration: d, ease: "power2.out", onUpdate: () => { el.textContent = pre + Math.round(o.v).toLocaleString("en-GB") + suf; } }, T(t0));
      };'''

CURSOR_SVG = ('<svg viewBox="0 0 24 24" width="44" height="44"><path d="M5 2.5 L5 19.5 L9.3 15.6 L12.2 22 L15.1 20.7 L12.3 14.4 L18.2 14.2 Z" '
              'fill="#0b0b0b" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>')


def pop_in(s, sel, t, sound=True, vol=0.35, from_scale=0.9, dur=0.25):
    """The house entrance: scale 0.9 -> 1 + fade, 0.25 s power3.out, with a soft pop."""
    s.tl(f'tl.fromTo("{sel}", {{ opacity: 0, scale: {from_scale} }}, {{ opacity: 1, scale: 1, duration: {dur}, ease: "power3.out", immediateRender: false }}, T({t}));')
    if sound: sfx("pop", t, vol)


# ============================================================== header row + title (split / panel)
def header(s, title=None, name=None, t=None, sub=None):
    """The accent icon + product name row, and an optional big title under it. Static (it is there on the cut),
    unless t is given (then the title pops in at t). In a split the header sits at the top of the white half."""
    name = name or BRAND["name"]
    if s.world == "panel": hy, ty, hs, ts = 360, 418, 40, 78
    else: hy, ty, hs, ts = 46, 98, 34, 58
    s.add(f'<div class="hdr" style="left:64px;top:{hy}px;font-size:{hs}px;height:{hs + 8}px">{icon_html(hs + 4)}<span>{esc(name)}</span></div>')
    if title:
        tid = uid("ttl")
        s.add(f'<div id="{tid}" class="ttl" style="left:62px;top:{ty}px;font-size:{ts}px">{esc(title)}</div>')
        if t is not None: pop_in(s, f"#{tid}", t, vol=0.25, from_scale=0.96)
        if sub:
            s.add(f'<div class="ttl" style="left:64px;top:{ty + ts + 18}px;font-size:{int(ts * 0.42)}px;font-weight:500;color:#6b6b6b">{esc(sub)}</div>')


# ============================================================== cards
class Card:
    def __init__(self, s, cid, rect, t):
        self.s, self.id, self.rect, self.t = s, cid, rect, t
        self.inner = []

    def add(self, h): self.inner.append(h)

    def tl(self, js): self.s.tl(js)

    @property
    def w(self): return self.rect[2]

    @property
    def h(self): return self.rect[3]


def card(s, t, rect=None, kind="", enter=True, sound=True):
    """A rounded white card with a soft shadow. rect = (x, y, w, h) frame pixels; defaults: split (60, 150, 960, 700),
    panel (60, 560, 960, 760). kind = "" | "dark" | "cream" | "bare". Fill it with a beat from beats.py."""
    rect = rect or CARD.get(s.world, CARD["panel"])
    c = Card(s, uid("c"), rect, t)
    c.kind = kind; c.enter = enter; c.sound = sound
    s._cards = getattr(s, "_cards", []) + [c]
    return c


def _card_html(c):
    x, y, w, h = c.rect
    c.s.add(f'<div id="{c.id}" class="card {c.kind}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div id="{c.id}-in" class="cin">{"".join(c.inner)}</div></div>')
    if c.enter: pop_in(c.s, f"#{c.id}", c.t, c.sound)
    else: c.s.tl(f'tl.set("#{c.id}", {{ opacity: 1 }}, T({c.t}));')


def cursor(s, path, click_at=None):
    """A cursor that follows path = [(t, x, y), ...] in frame pixels; click_at = a time to press (adds a click)."""
    cid = uid("cur")
    s.add(f'<div id="{cid}" class="cur">{CURSOR_SVG}</div>')
    t0, x0, y0 = path[0]
    s.tl(f'tl.set("#{cid}", {{ opacity: 1, x: {x0}, y: {y0} }}, T({t0}));')
    for (ta, xa, ya), (tb, xb, yb) in zip(path, path[1:]):
        s.tl(f'tl.to("#{cid}", {{ x: {xb}, y: {yb}, duration: {round(tb - ta, 3)}, ease: "power2.inOut" }}, T({ta}));')
    if click_at is not None:
        s.tl(f'tl.to("#{cid}", {{ scale: 0.82, duration: 0.07, yoyo: true, repeat: 1, transformOrigin: "20% 10%" }}, T({click_at}));')
        sfx("click", click_at, 0.45)


# ============================================================== captions
def _clean(w):
    w = w.replace("�", "£")
    return re.sub(r"[.,;:]+$", "", w) if not re.search(r"\d[.,]\d+$", w) else w


def captions(tint=(), fix=None, breaks=(), joins=(), hide=(), max_words=4, max_w=860, size=50, pop_tinted=True):
    """Caption every spoken word, one phrase at a time on a white pill. tint = word indices (or ranges (a, b)
    inclusive) set in the keyword tint. fix = {index: "Script spelling"} ("" drops a word). breaks = indices that START a
    phrase; joins = indices that stay with the previous word. hide = [(t0, t1)] spans with no pill captions (b-roll
    words and the end card are hidden automatically). A phrase never crosses a sentence end or a world change."""
    fix = fix or {}
    def expand(xs):
        out = set()
        for x in xs:
            if isinstance(x, (tuple, list)): out.update(range(x[0], x[1] + 1))
            else: out.add(x)
        return out
    tn, brk, jn = expand(tint), expand(breaks), expand(joins)
    def scene_at(t):
        for sc in SCENES:
            if sc.t0 <= t < sc.t1: return sc
        return None
    words = []
    for i, w in enumerate(WORDS):
        txt = fix.get(i, _clean(w["w"]))
        if txt == "": continue
        sc = scene_at(w["s"])
        if sc is None or sc.world == "broll" or getattr(sc, "nocaps", False): continue
        if any(a <= w["s"] < b for a, b in hide): continue
        words.append(dict(i=i, raw=w["w"], w=txt, s=max(0.0, round(w["s"] - 0.03, 3)), tint=i in tn, sc=sc))
    groups = []; cur = []
    for w in words:
        new = False
        if cur:
            prev = cur[-1]
            if w["i"] in brk: new = True
            elif w["i"] in jn: new = False
            elif re.search(r"[.,!?;:]$", prev["raw"]): new = True
            elif w["sc"] is not cur[0]["sc"]: new = True
            elif len(cur) >= max_words: new = True
            elif w["s"] - prev["s"] > 0.9: new = True
            elif tw(" ".join(x["w"] for x in cur + [w]), size) > max_w: new = True
        if new: groups.append(cur); cur = []
        cur.append(w)
    if cur: groups.append(cur)
    for gi, g in enumerate(groups):
        sc = g[0]["sc"]; t0 = g[0]["s"]
        t1 = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else g[-1]["s"] + 1.2
        t1 = min(t1, sc.t1, g[-1]["s"] + 1.6) if not (gi + 1 < len(groups) and groups[gi + 1][0]["sc"] is sc) else t1
        y = sc.cap_y or CAP_Y.get(sc.world, 1450)
        CAPS.append(dict(t0=t0, t1=round(t1, 3), words=g, y=y, pop=pop_tinted and any(w["tint"] for w in g), size=size))
    return groups


def _caps_comp():
    if not CAPS: return None
    html, js = [], []
    for gi, g in enumerate(CAPS):
        spans = " ".join(f'<span style="color:{TINT}">{esc(w["w"])}</span>' if w["tint"] else esc(w["w"]) for w in g["words"])
        sz = g["size"]
        html.append(f'<div id="cg{gi}" class="cg" style="top:{g["y"] - sz * 0.75:.0f}px;opacity:0"><div id="cp{gi}" class="pill" style="font-size:{sz}px">{spans}</div></div>')
        js.append(f'tl.set("#cg{gi}", {{ opacity: 1 }}, {g["t0"]}); tl.set("#cg{gi}", {{ opacity: 0 }}, {g["t1"]});')
        if g["pop"]:
            js.append(f'tl.fromTo("#cp{gi}", {{ scale: 0.9 }}, {{ scale: 1, duration: 0.12, ease: "back.out(2)", immediateRender: false }}, {g["t0"]});')
    doc = f'''<template>
  <style>
    @font-face {{ font-family: "IT"; src: url("assets/fonts/InterTight.ttf") format("truetype"); font-weight: 100 900; }}
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "IT", sans-serif; -webkit-font-smoothing: antialiased; }}
    .cg {{ position: absolute; left: 0; width: {W}px; display: flex; justify-content: center; }}
    .pill {{ max-width: 920px; text-align: center; font-weight: 500; letter-spacing: -0.01em; line-height: 1.12; color: {INK};
             background: #fff; border: 2px solid #D9D9D9; border-radius: 8px; padding: 8px 20px 10px; white-space: nowrap; }}
  </style>
  <div id="root" data-composition-id="caps" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
{chr(10).join("    " + h for h in html)}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join("      " + j for j in js)}
      tl.set({{}}, {{}}, {DUR});
      window.__timelines["caps"] = tl;
    }})();
  </script>
</template>
'''
    open(os.path.join(C, "caps.html"), "w", encoding="utf-8").write(doc)
    return True


# ============================================================== sound
def sfx(name, t, vol=0.5, dur=None):
    SFX.append((round(max(0, t), 3), name, vol, dur))


def _rms_db(path, t0=0.0, t1=None):
    import numpy as np
    with wave.open(path) as wf:
        sr, ch, n, sw = wf.getframerate(), wf.getnchannels(), wf.getnframes(), wf.getsampwidth()
        raw = wf.readframes(n)
    dt = {2: np.int16, 4: np.int32}.get(sw)
    if dt is None:   # 24-bit
        b = np.frombuffer(raw, np.uint8).reshape(-1, 3)
        x = (b[:, 0].astype(np.int32) | (b[:, 1].astype(np.int32) << 8) | (b[:, 2].astype(np.int32) << 16))
        x = np.where(x >= 1 << 23, x - (1 << 24), x) / float(1 << 23)
    else:
        x = np.frombuffer(raw, dt) / float(np.iinfo(dt).max)
    x = x.reshape(-1, ch).mean(1)[int(t0 * sr): int(t1 * sr) if t1 else None]
    blk = 4800; k = len(x) // blk
    e = (x[:k * blk].reshape(k, blk) ** 2).mean(1)
    e = e[e > (e.max() * 1e-3)] if len(e) else e     # active blocks only (ignore silence)
    return 10 * np.log10(e.mean() + 1e-12)


# ============================================================== root: face layers, hosts, audio
def build(music="assets/music/bed.wav", music_db=-18.0, music_t=0.0, voice="assets/voice/voice.wav", sfx_gain=1.0):
    """music_db = the bed's level against the voice (active-speech RMS); -18 dB is the house mix."""
    for s in SCENES:
        for c in getattr(s, "_cards", []): _card_html(c)
        s.write()
    has_caps = _caps_comp()
    F = FACE; vlen = F["vlen"] or DUR
    # full-frame geometry (cover 1080 x 1920, eyes at full_eye)
    k = max(F["full_scale"], H / F["sh"], W / F["sw"]); vw, vh = F["sw"] * k, F["sh"] * k
    fx = min(0, max(W - vw, 540 - F["cx"] * k)); fy = min(0, max(H - vh, H * F["full_eye"] - F["eye_y"] * k))
    # split geometry (cover 1080 x 960 below the seam)
    ks = max(F["split_scale"], (H - SEAM) / F["sh"], W / F["sw"]); sw_, sh_ = F["sw"] * ks, F["sh"] * ks
    sx = min(0, max(W - sw_, 540 - F["cx"] * ks)); sy = min(0, max((H - SEAM) - sh_, F["split_eye"] - SEAM - F["eye_y"] * ks))
    vid = lambda i, st, tr: f'<video id="{i}" class="clip" src="{F["src"]}" data-start="0" data-duration="{vlen}" data-track-index="{tr}" muted playsinline style="{st}"></video>'
    layers = f'''      <div id="wfull" class="layer" style="opacity:0">{vid("vfull", f"position:absolute;left:{fx:.1f}px;top:{fy:.1f}px;width:{vw:.1f}px;height:{vh:.1f}px", 3)}</div>
      <div id="wsplit" class="layer" style="top:{SEAM}px;height:{H - SEAM}px;opacity:0">{vid("vsplit", f"position:absolute;left:{sx:.1f}px;top:{sy:.1f}px;width:{sw_:.1f}px;height:{sh_:.1f}px", 4)}</div>'''
    js = []
    for s in SCENES:
        on = {"face": ["#wfull"], "split": ["#wsplit"], "panel": [], "broll": []}[s.world]
        js.append(f'tl.set(["#wfull", "#wsplit"], {{ opacity: 0 }}, {s.t0});' + (f' tl.set({json.dumps(on)}, {{ opacity: 1 }}, {s.t0});' if on else ""))
    hosts = "\n".join(f'      <div id="h-{s.name}" class="host" data-composition-id="{s.name}" data-composition-src="compositions/{s.name}.html" data-start="{s.t0}" data-duration="{round(s.t1 - s.t0, 3)}" '
                      f'data-track-index="{10 + i}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{10 + i}"></div>' for i, s in enumerate(SCENES))
    if has_caps:
        hosts += f'\n      <div id="h-caps" class="host" data-composition-id="caps" data-composition-src="compositions/caps.html" data-start="0" data-duration="{DUR}" data-track-index="40" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:60"></div>'
    lens = {}
    for (_, n, _, _) in SFX:
        if n not in lens:
            with wave.open(os.path.join(OUT, "assets", "sfx", n + ".wav")) as wf: lens[n] = wf.getnframes() / wf.getframerate()
    SFX.sort()
    audio = "\n".join(f'      <audio id="sfx{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{round(min(d or lens[n], lens[n], DUR - t - 0.01), 3)}" data-track-index="{60 + i % 12}" data-volume="{round(v * sfx_gain, 3)}"></audio>'
                      for i, (t, n, v, d) in enumerate(SFX) if t < DUR - 0.05)
    vtrack = ""; vdb = None
    if voice:
        vp = os.path.join(OUT, voice)
        with wave.open(vp) as wf: vl = round(min(DUR, wf.getnframes() / wf.getframerate()), 3)
        vtrack = f'      <audio id="voice" class="clip" src="{voice}" data-start="0" data-duration="{vl}" data-track-index="50" data-volume="1" data-timeline-role="voice"></audio>'
        vdb = _rms_db(vp)
    mtrack = ""
    if music and os.path.exists(os.path.join(OUT, music)):
        mvol = 0.15
        if vdb is not None:
            mdb = _rms_db(os.path.join(OUT, music))
            mvol = round(min(1.0, 10 ** ((vdb + music_db - mdb) / 20)), 3)
        mtrack = f'      <audio id="music" class="clip" src="{music}" data-start="{music_t}" data-duration="{round(DUR - music_t, 3)}" data-track-index="51" data-volume="{mvol}" data-timeline-role="music"></audio>'
        print(f"music volume {mvol} ({music_db} dB under the voice)")
    index = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #fff; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #fff; }}
      .host {{ position: absolute; inset: 0; }}
      .layer {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
{layers}
{hosts}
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
    cuts = sorted({s.t0 for s in SCENES if s.t0 > 0})
    print(f"scenes: {len(SCENES)}  caption phrases: {len(CAPS)}  sfx: {len(SFX)}  cuts: {','.join(str(c) for c in cuts)}")
    return len(SCENES), len(SFX)
