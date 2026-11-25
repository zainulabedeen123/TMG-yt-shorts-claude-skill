"""Pop Type engine: voiceover-driven kinetic typography + Apple-style interface pieces, one world per sentence.

Every design is laid out on a 1080 x 1080 stage ("the square") that is centred in the frame, so one build script
renders all three formats:
  square 1080x1080 (the reference)   short 1080x1920 (Reels/Shorts/TikTok)   long 1920x1080 (YouTube)
The world (background colour/gradient) always fills the whole frame.

A build script (tools/build.py) does:
    import pop as P, beats as B
    P.setup(out_dir, fmt="short", words="assets/words.json", dur=56)
    s = P.Scene("hook", 0, 2.9, world="white", enter=None, exit="whip")
    P.line(s, [("Did", 0.0), ("you", 0.3), ...], y=540)        # word-by-word kinetic line
    B.orbit(s, ...)                                             # recipes in beats.py
    P.build()                                                   # writes index.html + compositions/*.html

Every time passed to the engine is in absolute seconds of the final video. Scenes convert internally.
Read template/EDITING_GUIDELINES.md before building.
"""
import os, json, math, random, html as _html
from PIL import ImageFont

# ============================================================== setup and layout
OUT = "."; C = "compositions"; FMT = "short"; W, H = 1080, 1920; DUR = 30.0
OX, OY, K = 0, 420, 1.0
WORDS = []; SCENES = []; SFX = []; MAIN_JS = []
COLS = {}          # final colour of every kinetic word (id -> colour), used by flash() to restore it
FONT = None
INK = "#111114"; PINK = "#e8177a"; BLUE = "#2f7ff5"; SKY = "#5fa6f8"; PURPLE = "#7b2ff2"; GREEN = "#7fdc2a"
CORAL = "#ec5a6a"; CYAN = "#1aa8ff"; INDIGO = "#1c1ce0"; AMBER = "#ffc21a"; RED = "#ff3b4e"
_uid = [0]


def uid(p="e"):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


def setup(out, fmt="short", words=None, dur=None, font="assets/fonts/Inter.ttf", k=None):
    """Start a build. fmt = short | square | long. k = stage scale (default 1.0)."""
    global OUT, C, FMT, W, H, DUR, WORDS, FONT, OX, OY, K
    OUT = out; C = os.path.join(out, "compositions"); os.makedirs(C, exist_ok=True)
    FMT = fmt
    W, H = {"short": (1080, 1920), "square": (1080, 1080), "long": (1920, 1080)}[fmt]
    K = k or 1.0
    OX, OY = int((W - 1080 * K) / 2), int((H - 1080 * K) / 2)
    SCENES.clear(); SFX.clear(); MAIN_JS.clear(); _uid[0] = 0; _pop_i[0] = 0
    FONT = os.path.join(out, font)
    if words:
        d = json.load(open(os.path.join(out, words), encoding="utf-8"))
        ws = d["words"] if isinstance(d, dict) else d
        WORDS[:] = [{"w": w.get("w", w.get("text", w.get("word"))), "s": float(w.get("s", w.get("start"))), "e": float(w.get("e", w.get("end")))} for w in ws]
        if dur is None: dur = (d.get("duration") if isinstance(d, dict) else None) or WORDS[-1]["e"] + 1.0
    DUR = round(float(dur), 3)
    return dict(W=W, H=H, OX=OX, OY=OY, K=K)


# ============================================================== text measuring (same font file as the render)
_fc = {}


def font(size, weight=600, opsz=32):
    k = (size, weight, opsz)
    if k not in _fc:
        f = ImageFont.truetype(FONT, size)
        try: f.set_variation_by_axes([min(32, max(14, opsz)), weight])
        except Exception: pass
        _fc[k] = f
    return _fc[k]


LS = -0.022     # letter-spacing (em) used by every display word; measuring uses the same value


def tw(s, size, weight=600, ls=LS):
    return font(size, weight).getlength(s) + ls * size * len(s)


def esc(s):
    return _html.escape(str(s), quote=True)


def _key(s): return "".join(ch for ch in s.lower() if ch.isalnum())


def word_index(text, after=0):
    key = _key(text)
    for i in range(after, len(WORDS)):
        if _key(WORDS[i]["w"]).startswith(key): return i
    raise KeyError(text)


def wt(text, after=0, lead=0.0):
    """Start time of a spoken word (first match at/after word index `after`), minus `lead` seconds."""
    return round(WORDS[word_index(text, after)]["s"] - lead, 3)


def say(text, after=0, lead=0.08, **opts):
    """Words of `text` with their spoken start times, as a list for line(): [(word, t, opts), ...].
    Matching starts at word index `after`. Keep the script's wording; timings come from words.json.
    opts per word: pass e.g. say("can be hacked", 5, hl={"hacked": dict(col=PINK)})."""
    hl = {_key(k): v for k, v in opts.pop("hl", {}).items()}
    out = []; i = after
    for wd in text.split():
        j = word_index(wd, i)
        o = dict(opts); o.update(hl.get(_key(wd), {}))
        out.append((wd, round(WORDS[j]["s"] - lead, 3), o))
        i = j + 1
    return out


def seq(i0, text, lead=0.08, hl=None, **opts):
    """Like say(), but maps the script's words one-to-one onto spoken words i0, i0+1, ... (use it where the
    transcript misspells a name: script "ClawHub" over transcript "clawweb"). hl = {word: opts}."""
    hl = {_key(k): v for k, v in (hl or {}).items()}; out = []
    for k, wd in enumerate(text.split()):
        o = dict(opts); o.update(hl.get(_key(wd), {}))
        out.append((wd, round(WORDS[i0 + k]["s"] - lead, 3), o))
    return out


# ============================================================== shared CSS + JS
CSS = r'''
    @font-face { font-family: "InterV"; src: url("assets/fonts/Inter.ttf") format("truetype"); font-weight: 100 900; }
    #root { position: absolute; inset: 0; overflow: hidden; font-family: "InterV", sans-serif; font-variation-settings: "opsz" 32; -webkit-font-smoothing: antialiased; color: #111114; }
    #wrap { position: absolute; inset: 0; }
    .bg { position: absolute; inset: -60px; }
    .w-white { background: #fcfcfc; }
    .w-black { background: #000; }
    .w-sky { background: radial-gradient(38% 34% at 78% 12%, #b9dcff 0%, rgba(185,220,255,0) 100%), radial-gradient(40% 40% at 8% 92%, #bcdcfd 0%, rgba(188,220,253,0) 100%), radial-gradient(70% 60% at 50% 55%, #6fb0fa 0%, #5fa6f8 60%, #5aa2f6 100%); }
    .w-mist { background: radial-gradient(55% 45% at 50% 48%, #ffffff 0%, #f3f8fe 45%, #dde9fb 100%); }
    .w-skylite { background: linear-gradient(180deg, #fbfcfe 0%, #f1f7fd 38%, #cfe6fa 75%, #b3dcf9 100%); }
    .w-amber { background: radial-gradient(85% 75% at 100% 0%, #9a6500 0%, #5d3d00 30%, #1d1300 62%, #070400 100%); }
    .w-navy { background: radial-gradient(70% 60% at 0% 100%, #003a75 0%, #00213f 35%, #000915 70%, #000 100%); }
    .w-lilac { background: radial-gradient(70% 60% at 50% 50%, #ffffff 0%, #f4f3ff 60%, #e7e5ff 100%); }
    #cam { position: absolute; transform-origin: 50% 50%; }
    .abs { position: absolute; }
    .wd { position: absolute; left: 0; top: 0; white-space: nowrap; }
    .wi { display: inline-block; transform-origin: 50% 60%; letter-spacing: -0.022em; line-height: 1; }
    .wi .ch { display: inline-block; transform-origin: 50% 70%; }
    .emo { position: absolute; transform-origin: 50% 50%; filter: drop-shadow(0 10px 14px rgba(0,0,0,0.16)); }
    .emo img { width: 100%; height: 100%; display: block; }
    .spk { position: absolute; transform-origin: 50% 50%; }
    .spk svg { display: block; width: 100%; height: 100%; }
    .ico { position: relative; flex: none; filter: drop-shadow(0 8px 12px rgba(0, 0, 0, 0.16)); }
    .ico svg { display: block; }
    .ico.img { border-radius: 23%; overflow: hidden; background: #fff; display: flex; align-items: center; justify-content: center; }
    .ico.img img { width: 66%; height: 66%; object-fit: contain; }
    .cur { position: absolute; left: 0; top: 0; z-index: 90; opacity: 0; transform-origin: 30% 10%; filter: drop-shadow(0 3px 5px rgba(0, 0, 0, 0.3)); }
    .caret { display: inline-block; width: 3px; height: 1.05em; background: currentColor; vertical-align: -0.15em; margin-left: 2px; }
    canvas.blk { position: absolute; left: 0; top: 0; z-index: 95; pointer-events: none; }
'''

LIB = r'''
      const $ = (s) => (typeof s === "string" ? document.querySelector(s.match(/^[#.\[]/) || s.includes(" ") ? s : "#" + s) : s);
      const $$ = (s) => [...document.querySelectorAll(s)];
      const T = (t) => Math.max(0, +(t - S0).toFixed(4));
      // blur-in: the house entrance. Everything arrives out of blur, a touch big, then settles.
      function bin(s, t, o = {}) { tl.fromTo(s, { opacity: 0, filter: "blur(" + (o.b ?? 14) + "px)", scale: o.s ?? 1.08, x: o.x ?? 0, y: o.y ?? 0, rotation: o.r ?? 0 },
        { opacity: 1, filter: "blur(0px)", scale: 1, x: 0, y: 0, rotation: 0, duration: o.d ?? 0.45, ease: o.e ?? "expo.out", stagger: o.st ?? 0, immediateRender: true }, T(t)); }
      function bout(s, t, o = {}) { tl.to(s, { opacity: 0, filter: "blur(" + (o.b ?? 14) + "px)", scale: o.s ?? 1, x: o.x ?? 0, y: o.y ?? 0, duration: o.d ?? 0.28, ease: o.e ?? "power2.in", stagger: o.st ?? 0 }, T(t)); }
      function pop(s, t, o = {}) { tl.fromTo(s, { opacity: 0, scale: o.s ?? 0.3, filter: "blur(" + (o.b ?? 10) + "px)", rotation: o.r ?? 0 }, { opacity: 1, scale: 1, filter: "blur(0px)", rotation: 0, duration: o.d ?? 0.45, ease: o.e ?? "back.out(2)", immediateRender: true }, T(t)); }
      function mv(s, t, v, d, e) { tl.to(s, { ...v, duration: d ?? 0.5, ease: e ?? "power3.inOut" }, T(t)); }
      function show(s, t) { tl.set(s, { opacity: 1 }, T(t)); }
      function hide(s, t) { tl.set(s, { opacity: 0 }, T(t)); }
      function rng(seed) { let x = seed || 7; return () => ((x = (x * 16807) % 2147483647) / 2147483647); }
      // finite float: gentle bob for emoji / icons
      function bob(s, t0, t1, amp, per) { const n = Math.max(1, Math.floor((t1 - t0) / per)); tl.to(s, { y: "-=" + amp, duration: per / 2, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1 }, T(t0)); }
      function spinf(s, t0, t1, deg) { tl.to(s, { rotation: "+=" + deg, duration: Math.max(0.1, t1 - t0), ease: "none" }, T(t0)); }
      // typing into an element (text set via innerHTML), optional trailing html (caret / sparkle)
      function typ(id, t, text, cps, tail) { const el = $(id), o = { n: 0 }, k = tail || "";
        tl.fromTo(o, { n: 0 }, { n: text.length, duration: Math.max(0.05, text.length / (cps || 24)), ease: "none", immediateRender: true,
          onUpdate: () => { el.innerHTML = text.slice(0, Math.round(o.n)).replace(/&/g, "&amp;").replace(/</g, "&lt;") + k; } }, T(t)); }
      function count(id, t, d, from, to, o = {}) { const el = $(id), v = { v: from };
        tl.fromTo(v, { v: from }, { v: to, duration: d, ease: o.e || "power2.out", immediateRender: true, onUpdate: () => { el.textContent = (o.pre || "") + (o.sep ? Math.round(v.v).toLocaleString("en-US") : String(Math.round(v.v))) + (o.suf || ""); } }, T(t)); }
      // block dissolve: random cells of `col` cover the frame (glitch exit) or uncover it (glitch enter)
      function blocks(cv, t, d, cols, dir, seed) { const c = $(cv), g = c.getContext("2d"), cs = 36;
        const nx = Math.ceil(c.width / cs), ny = Math.ceil(c.height / cs), N = nx * ny, r = rng(seed || 9), ord = [], cl = [], dx = [];
        for (let i = 0; i < N; i++) { const row = Math.floor(i / nx); ord.push(r() * 0.7 + (1 - row / ny) * 0.3); cl.push(cols[Math.floor(r() * cols.length)]); dx.push(r() < 0.25 ? cs * (1 + Math.floor(r() * 3)) : cs); }
        const st = { p: 0 };
        const draw = () => { g.clearRect(0, 0, c.width, c.height); const p = st.p;
          for (let i = 0; i < N; i++) { const on = dir > 0 ? ord[i] < p : ord[i] > p; if (on && p > 0 && p < 1.001) { g.fillStyle = cl[i]; g.fillRect((i % nx) * cs, Math.floor(i / nx) * cs, dx[i], cs); } } };
        tl.fromTo(st, { p: 0 }, { p: 1.0, duration: d, ease: "power1.in", onUpdate: draw, immediateRender: false }, T(t));
        tl.call(() => { if (dir < 0) g.clearRect(0, 0, c.width, c.height); }, null, T(t + d) + 0.001); }
      // cursor
      const CS = "#" + P + "-cur";
      function cur(t, x, y, o = {}) { tl.fromTo(CS, { x: x + (o.fx ?? 70), y: y + (o.fy ?? 110), opacity: 0 }, { x, y, opacity: 1, duration: o.d ?? 0.5, ease: "power3.out", immediateRender: false }, T(t)); }
      function go(t, x, y, d, e) { tl.to(CS, { x, y, duration: d ?? 0.45, ease: e ?? "power2.inOut" }, T(t)); }
      function clk(t) { tl.to(CS, { scale: 0.82, duration: 0.07, yoyo: true, repeat: 1, ease: "power1.inOut" }, T(t)); }
'''

HAND_SVG = ('<svg viewBox="0 0 32 36" width="34" height="38"><path d="M11 2.5c1.6 0 2.8 1.2 2.8 2.8v9.3l1-.2c1.4-.2 2.6.8 2.8 2l.1.4 1-.2c1.4-.2 2.6.7 2.9 2l.1.5.9-.1c1.5-.1 2.7 1 2.8 2.5v5.6c0 4.8-3.6 8.4-8.4 8.4h-2.4'
            'c-2.8 0-5.3-1.4-6.9-3.7L2.8 22.6c-.9-1.3-.6-3 .6-3.9 1.2-.9 2.9-.7 3.9.4l1 1.1V5.3c0-1.6 1.2-2.8 2.7-2.8z" fill="#fff" stroke="#111" stroke-width="1.8" stroke-linejoin="round"/>'
            '<path d="M13.8 15.5v6M18.6 17v5.4M23.5 19.4v4" stroke="#111" stroke-width="1.5" stroke-linecap="round"/></svg>')
ARROW_SVG = ('<svg viewBox="0 0 28 40" width="34" height="48"><path d="M2 2v31l8-7.5 5.2 11.6 5.3-2.4-5.1-11.4H26z" '
             'fill="#111" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"/></svg>')
STAR4 = '<svg viewBox="0 0 100 100"><path d="M50 0C53 33 67 47 100 50C67 53 53 67 50 100C47 67 33 53 0 50C33 47 47 33 50 0Z" fill="{c}"/></svg>'


# ============================================================== scenes
_pop_i = [0]


class Scene:
    """One sub-composition (one world). Times passed to every method are absolute video seconds.

    world: white | black | sky | mist | skylite | amber | navy | lilac
    enter: "whip" (slides in from the left under heavy horizontal motion blur), "zoom" (in from big + blur),
           "fade" (blur in), None (hard cut).
    exit:  "whip" (out to the right, motion blur), "zoom" (shrinks to a point + blur), "push" (zooms through + blur),
           "fade", "glitch" (blocks of the next world eat the frame), "iris" (closes to a circle in the centre),
           "spin" (camera spins out), None (hard cut).
    drift: slow camera push over the scene (scale at the end), 1.0 to switch off.
    """
    def __init__(self, name, t0, t1, world="white", z=10, enter="whip", exit="whip", drift=1.045, next_world=None, cam_x=0):
        self.name, self.t0, self.t1, self.z = name, round(t0, 3), round(t1, 3), z
        self.world, self.enter, self.exit, self.drift = world, enter, exit, drift
        self.next_world = next_world; self.cam_x = cam_x
        self.html, self.js, self.css, self.fixed = [], [], [], []
        self.has_cur = False; self.cursor_kind = "hand"
        SCENES.append(self)

    def add(self, *parts):
        self.html.extend(parts); return self

    def fix(self, *parts):
        self.fixed.extend(parts); return self

    def j(self, code):
        self.js.append(code); return self

    def style(self, css):
        self.css.append(css); return self

    def sfx(self, name, t, vol=0.5, d=None):
        sfx(name, t, vol, d); return self

    # ---- camera (the #cam stage): pans, pushes, whips that stay inside the scene
    def cam(self, t, d=0.6, e="power3.inOut", **v):
        args = ", ".join(f"{k}: {json.dumps(x)}" for k, x in v.items())
        self.j(f'mv("#cam", {t}, {{ {args} }}, {d}, "{e}");'); return self

    # ---- cursor
    def cursor(self, t, x, y, kind="hand"):
        self.has_cur = True; self.cursor_kind = kind
        self.j(f"cur({t}, {x}, {y});"); return self

    def go(self, t, x, y, d=0.45, e="power2.inOut"):
        self.j(f"go({t}, {x}, {y}, {d}, '{e}');"); return self

    def click(self, t, vol=0.5):
        self.j(f"clk({t});"); sfx("click", t, vol); return self

    def write(self):
        p = self.name; dur = round(self.t1 - self.t0, 3)
        ee = []
        # camera drift
        if self.drift and self.drift != 1.0:
            ee.append(f'tl.fromTo("#cam", {{ scale: 1 }}, {{ scale: {self.drift}, duration: {dur}, ease: "none", immediateRender: true }}, 0);')
        if self.enter == "whip":
            ee.append(f'tl.fromTo("#{p}-mb feGaussianBlur", {{ attr: {{ stdDeviation: "60 0" }} }}, {{ attr: {{ stdDeviation: "0 0" }}, duration: 0.4, ease: "power3.out", immediateRender: true }}, 0);')
            ee.append(f'tl.fromTo("#wrap", {{ x: {-int(W * 0.9)} }}, {{ x: 0, duration: 0.4, ease: "power3.out", immediateRender: true }}, 0);')
        elif self.enter == "zoom":
            ee.append('tl.fromTo("#wrap", { scale: 1.5, opacity: 0, filter: "blur(22px)" }, { scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: true }, 0);')
        elif self.enter == "fade":
            ee.append('tl.fromTo("#wrap", { opacity: 0, filter: "blur(18px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.4, ease: "expo.out", immediateRender: true }, 0);')
        x = self.exit
        if x == "whip":
            ee.append(f'tl.to("#{p}-mb feGaussianBlur", {{ attr: {{ stdDeviation: "80 0" }}, duration: 0.32, ease: "power3.in" }}, {dur - 0.32});')
            ee.append(f'tl.to("#wrap", {{ x: {int(W * 1.1)}, duration: 0.32, ease: "power3.in" }}, {dur - 0.32});')
            sfx("whoosh", self.t1 - 0.34, 0.55)
        elif x == "zoom":
            ee.append(f'tl.to("#cam", {{ scale: 0.06, filter: "blur(10px)", duration: 0.4, ease: "power3.in" }}, {dur - 0.4});')
            ee.append(f'tl.to("#cam", {{ opacity: 0, duration: 0.12 }}, {dur - 0.12});')
            sfx("whoosh", self.t1 - 0.4, 0.45)
        elif x == "push":
            ee.append(f'tl.to("#cam", {{ scale: 2.6, opacity: 0, filter: "blur(24px)", duration: 0.38, ease: "power3.in" }}, {dur - 0.38});')
            sfx("whoosh_big", self.t1 - 0.45, 0.5)
        elif x == "fade":
            ee.append(f'tl.to("#wrap", {{ opacity: 0, filter: "blur(16px)", duration: 0.3, ease: "power2.in" }}, {dur - 0.3});')
        elif x == "spin":
            ee.append(f'tl.to("#cam", {{ rotation: 160, scale: 0.15, filter: "blur(14px)", opacity: 0, duration: 0.45, ease: "power3.in" }}, {dur - 0.45});')
            sfx("whoosh", self.t1 - 0.45, 0.5)
        elif x == "iris":
            self.fixed.insert(0, "")
            self._under = f'<div id="irisbg" class="bg w-{self.next_world or "white"}" style="opacity:0"></div>'
            ee.append(f'tl.set("#irisbg", {{ opacity: 1 }}, {dur - 0.42});')
            ee.append(f'tl.fromTo("#wrap", {{ clipPath: "circle(120% at 50% 50%)" }}, {{ clipPath: "circle({int(150 * K)}px at 50% 50%)", duration: 0.32, ease: "power3.in", immediateRender: false }}, {dur - 0.42});')
            ee.append(f'tl.to("#wrap", {{ scale: 0.8, filter: "blur(8px)", opacity: 0, duration: 0.12, ease: "power1.in" }}, {dur - 0.12});')
            sfx("iris", self.t1 - 0.45, 0.5)
        elif x == "glitch":
            nw = self.next_world or "navy"
            cols = {"navy": ["#000915", "#00213f", "#0b1526", "#03070d"], "black": ["#000", "#0a0a0a", "#151515"], "white": ["#fcfcfc", "#f0f0f0", "#e6e6e6"],
                    "amber": ["#1d1300", "#5d3d00", "#070400"], "sky": ["#5fa6f8", "#9ec9fd", "#6fb0fa"]}.get(nw, ["#000"])
            self.fixed.append(f'<canvas id="{p}-blk" class="blk" width="{W}" height="{H}"></canvas>')
            ee.append(f'tl.to("#wrap", {{ x: "+=14", duration: 0.04, yoyo: true, repeat: 5, ease: "steps(1)" }}, {dur - 0.3});')
            ee.append(f'blocks("#{p}-blk", {self.t1 - 0.3}, 0.3, {json.dumps(cols)}, 1, 13);')
            sfx("glitch", self.t1 - 0.32, 0.45)
        bgcls = f"w-{self.world}"
        cur = ""
        if self.has_cur:
            cur = f'<div id="{p}-cur" class="cur">{HAND_SVG if self.cursor_kind == "hand" else ARROW_SVG}</div>'
        body = "\n".join(self.html)
        doc = f'''<template>
  <style>{CSS}{"".join(self.css)}
  </style>
  <div id="root" data-composition-id="{p}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
    <svg width="0" height="0" style="position:absolute"><defs>
      <filter id="{p}-mb" x="-20%" y="-5%" width="140%" height="110%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="0 0" /></filter>
      <filter id="{p}-goo" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur in="SourceGraphic" stdDeviation="14" /><feColorMatrix values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 26 -11" /></filter>
    </defs></svg>
    {getattr(self, "_under", "")}
    <div id="wrap" style="filter:url(#{p}-mb)">
      <div id="bg" class="bg {bgcls}"></div>
      <div id="cam" style="left:{OX}px;top:{OY}px;width:{int(1080 * K)}px;height:{int(1080 * K)}px">
        <div id="sq" class="abs" style="left:0;top:0;width:1080px;height:1080px;transform-origin:0 0;transform:scale({K})">
{body}
{cur}
        </div>
      </div>
    </div>
    {"".join(self.fixed)}
  </div>
  <script>
    (function () {{
      const P = "{p}", S0 = {self.t0};
      const tl = gsap.timeline({{ paused: true }});
{LIB}
{chr(10).join(ee[:1] if self.drift and self.drift != 1.0 else [])}
{chr(10).join(self.js)}
{chr(10).join(ee[1:] if self.drift and self.drift != 1.0 else ee)}
      tl.set({{}}, {{}}, {dur});
      window.__timelines["{p}"] = tl;
    }})();
  </script>
</template>
'''
        open(os.path.join(C, p + ".html"), "w", encoding="utf-8").write(doc)


# ============================================================== kinetic words
def _pop_sfx(t, vol=0.28):
    _pop_i[0] += 1
    sfx(f"pop{(_pop_i[0] % 3) + 1}", t, vol)


def line(s, words, y=540, fs=62, weight=600, col=INK, style="pop", settle=None, out=None, out_style="blur",
         cx=540, flash=None, gap=0.27, follow=False, x0=110, view=(110, 970), seed=None, sound=True, vol=0.28, id=None, maxw=900):
    """Build a line word by word on the voice. The line re-centres as it grows (follow=False), or runs left to right
    with the camera following the newest word (follow=True, for lines wider than the frame).

    words: [(text, t), ...] or [(text, t, opts), ...]  (use say() to get spoken times)
       opts: col (final colour), flash (colour while entering, settles to col), style, fs, weight, emo (emoji name
             that pops next to the word), jit (False = no baseline jitter)
    style: "pop"     blur + overshoot + baseline jitter, settles straight (the default, "Hey I'm a motion designer")
           "rise"    soft blur in from the right ("my name is krish")
           "letters" letter-by-letter cascade with rotation ("I'll keep making")
           "slam"    big punch-in, no jitter
           "type"    letters appear one by one (no motion)
    settle: time all words straighten and drop their flash colour (default: 0.3 s after the last word).
    out: time the line leaves. out_style: "blur" (L->R blur-out), "cut", "up", "scatter".
    Returns the ids of the word wrappers.
    """
    lid = id or uid("ln")
    if not follow and maxw:
        wfull = width_of([w[0] for w in words], fs, weight, gap)
        if wfull > maxw: fs = int(fs * maxw / wfull)
    rnd = random.Random(seed if seed is not None else hash(lid) % 1000)
    toks = []
    for w in words:
        text, t = w[0], w[1]; o = w[2] if len(w) > 2 else {}
        f = o.get("fs", fs); wg = o.get("weight", weight)
        toks.append(dict(text=text, t=t, o=o, fs=f, wg=wg, w=tw(text, f, wg)))
    n = len(toks)
    sp = [gap * t_["fs"] for t_ in toks]
    # layouts: x of every word when k words are on screen
    lay = []
    for k in range(1, n + 1):
        tot = sum(toks[i]["w"] for i in range(k)) + sum(sp[i] for i in range(k - 1))
        x = (cx - tot / 2) if not follow else x0
        xs = []
        for i in range(k):
            xs.append(x); x += toks[i]["w"] + sp[i]
        lay.append(xs)
    st_ = settle if settle is not None else toks[-1]["t"] + 0.32
    ids = []; wh = []
    for i, tk in enumerate(toks):
        o = tk["o"]; wid = f"{lid}-{i}"; ids.append(wid)
        stl = o.get("style", style)
        c_final = o.get("col", col); c_flash = o.get("flash", flash) or c_final
        X = lay[i][i]
        COLS[wid] = c_final
        top = y - tk["fs"] * 0.5
        if stl == "letters" or stl == "type":
            inner = "".join(f'<span class="ch">{esc(ch) if ch != " " else "&nbsp;"}</span>' for ch in tk["text"])
        else:
            inner = esc(tk["text"])
        wh.append(f'<div id="{wid}" class="wd" style="top:{top:.1f}px;transform:translateX({X:.1f}px)"><span id="{wid}i" class="wi" '
              f'style="font-size:{tk["fs"]}px;font-weight:{tk["wg"]};color:{c_flash};opacity:0">{inner}</span></div>')
        t = tk["t"]
        jit = o.get("jit", stl == "pop")
        jy = rnd.uniform(-0.32, 0.26) * tk["fs"] if jit else 0
        js = rnd.uniform(0.86, 1.14) if jit else 1
        jr = rnd.uniform(-5, 5) if jit else 0
        s.j(f'tl.set("#{wid}", {{ x: {X:.1f} }}, T({t}));')
        if stl == "pop":
            s.j(f'tl.fromTo("#{wid}i", {{ opacity: 0, scale: 1.7, x: 34, y: {jy - 30:.1f}, rotation: {jr * 2.5:.1f}, filter: "blur(14px)" }}, '
                f'{{ opacity: 1, scale: {js:.3f}, x: 0, y: {jy:.1f}, rotation: {jr:.1f}, filter: "blur(0px)", duration: 0.42, ease: "back.out(1.7)", immediateRender: true }}, T({t}));')
        elif stl == "rise":
            s.j(f'tl.fromTo("#{wid}i", {{ opacity: 0, x: 46, y: {jy + 14:.1f}, filter: "blur(12px)" }}, '
                f'{{ opacity: 1, x: 0, y: {jy:.1f}, filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: true }}, T({t}));')
        elif stl == "slam":
            s.j(f'tl.fromTo("#{wid}i", {{ opacity: 0, scale: 1.45, filter: "blur(10px)" }}, '
                f'{{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.24, ease: "power4.out", immediateRender: true }}, T({t}));')
        elif stl == "letters":
            nch = len(tk["text"])
            s.j(f'tl.set("#{wid}i", {{ opacity: 1 }}, T({t}));')
            s.j(f'tl.fromTo("#{wid}i .ch", {{ opacity: 0, scale: 2.3, rotation: -28, x: 26, y: -18, filter: "blur(7px)" }}, '
                f'{{ opacity: 1, scale: 1, rotation: 0, x: 0, y: 0, filter: "blur(0px)", duration: 0.34, ease: "back.out(2)", stagger: {min(0.045, 0.28 / max(1, nch)):.3f}, immediateRender: true }}, T({t}));')
        elif stl == "type":
            s.j(f'tl.set("#{wid}i", {{ opacity: 1 }}, T({t}));')
            s.j(f'tl.fromTo("#{wid}i .ch", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01, stagger: 0.035, immediateRender: true }}, T({t}));')
        # re-centre / follow
        if not follow:
            for k in range(i + 1, n):
                s.j(f'tl.to("#{wid}", {{ x: {lay[k][i]:.1f}, duration: 0.4, ease: "power3.out" }}, T({toks[k]["t"]}));')
        # settle
        if jit or c_flash != c_final:
            s.j(f'tl.to("#{wid}i", {{ y: 0, scale: 1, rotation: 0, color: "{c_final}", duration: 0.32, ease: "power3.inOut" }}, T({max(st_, t + 0.3)}));')
        if o.get("emo"):
            ex, ey = o.get("emo_at", (X + tk["w"] / 2 + rnd.uniform(-40, 40), y - tk["fs"] * 1.4))
            emoji(s, o["emo"], ex, ey, o.get("emo_size", 84), t + 0.05, out)
        if sound: _pop_sfx(t, vol if stl != "letters" else vol * 0.9)
        if stl == "letters" and sound: sfx("swish", t + 0.02, 0.22)
        if stl == "slam" and sound: sfx("thump", t, 0.55)
    if follow:
        # camera follows the newest word's right edge
        for k in range(n):
            right = lay[k][k] + toks[k]["w"]
            if right > view[1]:
                s.j(f'tl.to("#{lid}-trk", {{ x: {view[1] - right:.1f}, duration: 0.45, ease: "power3.out" }}, T({toks[k]["t"]}));')
        wh = [f'<div id="{lid}-trk" class="abs" style="left:0;top:0;width:1080px;height:1080px">' + "".join(wh) + "</div>"]
    s.add(*wh)
    if out is not None:
        sel = ", ".join(f"#{w}i" for w in ids)
        if out_style == "blur":
            s.j(f'tl.to([{", ".join(json.dumps("#" + w + "i") for w in ids)}], {{ opacity: 0, x: -24, filter: "blur(12px)", duration: 0.26, ease: "power2.in", stagger: 0.035 }}, T({out}));')
        elif out_style == "up":
            s.j(f'tl.to("{sel}", {{ opacity: 0, y: -40, filter: "blur(10px)", duration: 0.3, ease: "power2.in", stagger: 0.02 }}, T({out}));')
        elif out_style == "scatter":
            for w in ids:
                s.j(f'tl.to("#{w}i", {{ opacity: 0, y: {rnd.uniform(-70, 70):.0f}, x: {rnd.uniform(-60, 60):.0f}, rotation: {rnd.uniform(-20, 20):.0f}, filter: "blur(12px)", duration: 0.3, ease: "power2.in" }}, T({out}));')
        elif out_style == "cut":
            s.j(f'tl.set("{sel}", {{ opacity: 0 }}, T({out}));')
    return ids


def width_of(words, fs=62, weight=600, gap=0.27):
    """Width of a finished line, to check it fits the 1080 stage (keep it under ~900)."""
    ws = [tw(w[0] if isinstance(w, (tuple, list)) else w, fs, weight) for w in words]
    return sum(ws) + gap * fs * (len(ws) - 1)


# ============================================================== decorations
def emoji(s, name, x, y, size=84, t=0.0, out=None, bob_amp=10, rot=0):
    """A 3D emoji (assets/emoji/<name>.png) popping in at (x, y) = its centre, bobbing gently."""
    e = uid("emo")
    s.add(f'<div id="{e}" class="emo" style="left:{x - size / 2:.0f}px;top:{y - size / 2:.0f}px;width:{size}px;height:{size}px;opacity:0">'
          f'<img src="assets/emoji/{name}.png" alt=""></div>')
    s.j(f'tl.fromTo("#{e}", {{ opacity: 0, scale: 0.2, rotation: {rot - 35}, filter: "blur(10px)" }}, {{ opacity: 1, scale: 1, rotation: {rot}, filter: "blur(0px)", duration: 0.5, ease: "back.out(2.2)", immediateRender: true }}, T({t}));')
    end = out if out is not None else s.t1
    if bob_amp: s.j(f'bob("#{e}", {t + 0.5}, {end}, {bob_amp}, 1.6);')
    if out is not None: s.j(f'bout("#{e}", {out}, {{ s: 0.6 }});')
    sfx("pop2", t, 0.18)
    return e


def sparkle(s, x, y, size=40, t=0.0, col="#ffffff", out=None, spin=40):
    """A four-point star that pops in spinning, then turns slowly."""
    e = uid("spk")
    s.add(f'<div id="{e}" class="spk" style="left:{x - size / 2:.0f}px;top:{y - size / 2:.0f}px;width:{size}px;height:{size}px;opacity:0">{STAR4.format(c=col)}</div>')
    s.j(f'tl.fromTo("#{e}", {{ opacity: 0, scale: 0, rotation: -90 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2.5)", immediateRender: true }}, T({t}));')
    s.j(f'spinf("#{e}", {t + 0.5}, {out if out is not None else s.t1}, {spin});')
    if out is not None: s.j(f'bout("#{e}", {out}, {{ s: 0.3 }});')
    return e


# ============================================================== icons (original app-icon drawings)
def _sq(grad, inner, r=22):
    gid = uid("g")
    stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in grad)
    return (f'<svg viewBox="0 0 100 100" width="100%" height="100%"><defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient></defs>'
            f'<rect x="0" y="0" width="100" height="100" rx="{r}" fill="url(#{gid})"/>{inner}</svg>')


def _ticks(n, col, r0, r1, wd):
    return "".join(f'<line x1="50" y1="{50 - r0}" x2="50" y2="{50 - r1}" stroke="{col}" stroke-width="{wd}" stroke-linecap="round" transform="rotate({i * 360 / n} 50 50)"/>' for i in range(n))


ICONS = {
    "calendar": lambda: _sq([(0, "#ffffff"), (1, "#f1f1f3")], '<text x="50" y="30" font-size="15" font-weight="700" fill="#f2453d" text-anchor="middle" font-family="InterV">SAT</text><text x="50" y="76" font-size="46" font-weight="400" fill="#111" text-anchor="middle" font-family="InterV">20</text>'),
    "rings": lambda: _sq([(0, "#2a2a2e"), (1, "#0d0d10")], '<circle cx="50" cy="50" r="30" fill="none" stroke="#fa114f" stroke-width="9"/><circle cx="50" cy="50" r="19" fill="none" stroke="#a6ff00" stroke-width="9"/><circle cx="50" cy="50" r="8.5" fill="none" stroke="#00e5ff" stroke-width="8"/>'),
    "stocks": lambda: _sq([(0, "#1c1c1e"), (1, "#000")], '<path d="M14 66l14-10 12 6 14-22 12 10 20-18" fill="none" stroke="#34c759" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><path d="M14 74h72" stroke="#333" stroke-width="2"/>'),
    "notes": lambda: _sq([(0, "#fff8d6"), (1, "#fff0a8")], '<rect x="0" y="0" width="100" height="27" fill="#ffd43b"/><path d="M20 45h60M20 58h60M20 71h42" stroke="#cdbf86" stroke-width="3"/>'),
    "target": lambda: _sq([(0, "#ffffff"), (1, "#eef3fb")], '<circle cx="50" cy="52" r="30" fill="none" stroke="#1c7cf2" stroke-width="9"/><circle cx="50" cy="52" r="14" fill="none" stroke="#1c7cf2" stroke-width="8"/><circle cx="50" cy="52" r="4" fill="#1c7cf2"/><path d="M52 50L80 22" stroke="#1c7cf2" stroke-width="5" stroke-linecap="round"/><path d="M72 20h10v10" fill="none" stroke="#1c7cf2" stroke-width="5" stroke-linecap="round"/>'),
    "alarm": lambda: _sq([(0, "#ffffff"), (1, "#f4f4f6")], '<circle cx="50" cy="54" r="27" fill="#fff" stroke="#e8443a" stroke-width="7"/><path d="M50 38v17l11 7" stroke="#222" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M22 30l12-10M78 30L66 20" stroke="#e8443a" stroke-width="7" stroke-linecap="round"/>'),
    "podcast": lambda: _sq([(0, "#d57cff"), (1, "#8a2be2")], '<circle cx="50" cy="44" r="9" fill="#fff"/><path d="M46 56h8l-2 22h-4z" fill="#fff"/><path d="M33 58a21 21 0 1 1 34 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="M24 66a32 32 0 1 1 52 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'),
    "calc": lambda: _sq([(0, "#ffae3a"), (1, "#f2861b")], '<rect x="16" y="16" width="31" height="31" rx="6" fill="#fff" opacity="0.95"/><rect x="53" y="16" width="31" height="31" rx="6" fill="#fff" opacity="0.6"/><rect x="16" y="53" width="31" height="31" rx="6" fill="#fff" opacity="0.6"/><rect x="53" y="53" width="31" height="31" rx="6" fill="#fff" opacity="0.95"/><path d="M31.5 24v15M24 31.5h15M60 68.5h17M60 62h17M60 75h17" stroke="#f2861b" stroke-width="4" stroke-linecap="round"/>'),
    "list": lambda: _sq([(0, "#ffffff"), (1, "#eeeef0")], '<circle cx="28" cy="32" r="6" fill="#555"/><circle cx="28" cy="50" r="6" fill="#555"/><circle cx="28" cy="68" r="6" fill="#555"/><path d="M42 32h34M42 50h34M42 68h34" stroke="#555" stroke-width="5" stroke-linecap="round"/>'),
    "fire": lambda: _sq([(0, "#ff7a1a"), (1, "#f2520c")], '<path d="M50 22c4 12 18 18 18 34a18 18 0 0 1-36 0c0-8 4-12 8-16 0 6 3 9 6 9-2-10 2-20 4-27z" fill="#fff"/>'),
    "chat": lambda: _sq([(0, "#6ff07a"), (1, "#19c23c")], '<path d="M50 24c-17 0-30 10.5-30 23.5 0 7.5 4.3 14.1 11 18.4L28 77l13-6.3c2.8.7 5.8 1.1 9 1.1 17 0 30-10.5 30-23.5S67 24 50 24z" fill="#fff"/>'),
    "mail": lambda: _sq([(0, "#5ab8ff"), (1, "#1a76f0")], '<rect x="18" y="30" width="64" height="42" rx="6" fill="#fff"/><path d="M20 33l30 22 30-22" fill="none" stroke="#1a76f0" stroke-width="4"/>'),
    "lock": lambda: _sq([(0, "#4b4f57"), (1, "#1f2126")], '<rect x="28" y="46" width="44" height="32" rx="7" fill="#f5c542"/><path d="M36 46V36c0-8 6-14 14-14s14 6 14 14v10" fill="none" stroke="#f5c542" stroke-width="7"/>'),
    "key": lambda: _sq([(0, "#fff3d6"), (1, "#ffdf91")], '<circle cx="36" cy="50" r="13" fill="none" stroke="#b8860b" stroke-width="7"/><path d="M48 50h30M68 50v10M76 50v7" stroke="#b8860b" stroke-width="7" stroke-linecap="round"/>'),
    "browser": lambda: _sq([(0, "#ffffff"), (1, "#eef1f5")], '<circle cx="50" cy="50" r="31" fill="#2f8cf5"/><circle cx="50" cy="50" r="27" fill="#5fb0ff"/><path d="M62 38L54 54 38 62 46 46z" fill="#fff"/><path d="M62 38L46 46 54 54z" fill="#e8443a"/>'),
    "terminal": lambda: _sq([(0, "#3b3b3f"), (1, "#151517")], '<path d="M26 38l14 12-14 12" fill="none" stroke="#e8e8ea" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M46 64h26" stroke="#e8e8ea" stroke-width="6" stroke-linecap="round"/>'),
    "card": lambda: _sq([(0, "#7a6cff"), (1, "#4b3fd6")], '<rect x="20" y="30" width="60" height="40" rx="6" fill="#fff"/><rect x="20" y="38" width="60" height="8" fill="#4b3fd6"/><rect x="26" y="56" width="20" height="5" rx="2" fill="#c9c4ff"/>'),
    "shield": lambda: _sq([(0, "#5fd07a"), (1, "#20a24a")], '<path d="M50 18l26 10v18c0 17-11 30-26 36-15-6-26-19-26-36V28z" fill="#fff"/><path d="M39 50l8 8 15-16" fill="none" stroke="#20a24a" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'),
    "warn": lambda: _sq([(0, "#ff7a6b"), (1, "#e5372a")], '<path d="M50 20l32 58H18z" fill="#fff"/><path d="M50 42v18" stroke="#e5372a" stroke-width="7" stroke-linecap="round"/><circle cx="50" cy="68" r="4" fill="#e5372a"/>'),
    "agent": lambda: _sq([(0, "#1b1b1f"), (1, "#050507")], '<rect x="26" y="34" width="48" height="36" rx="12" fill="#fff"/><circle cx="40" cy="52" r="5" fill="#111"/><circle cx="60" cy="52" r="5" fill="#111"/><path d="M50 22v12" stroke="#fff" stroke-width="5" stroke-linecap="round"/><circle cx="50" cy="20" r="5" fill="#59a8ff"/>'),
    "gear": lambda: _sq([(0, "#e9eaee"), (1, "#b9bcc4")], _ticks(12, "#6b6f76", 26, 34, 9) + '<circle cx="50" cy="50" r="22" fill="none" stroke="#6b6f76" stroke-width="8"/><circle cx="50" cy="50" r="7" fill="#6b6f76"/>'),
    # social / platform glyphs (simple originals, not the brands' artwork)
    "instagram": lambda: _sq([(0, "#8a5cf6"), (0.45, "#e8336e"), (1, "#f9a03f")], '<rect x="24" y="24" width="52" height="52" rx="16" fill="none" stroke="#fff" stroke-width="6"/><circle cx="50" cy="50" r="12" fill="none" stroke="#fff" stroke-width="6"/><circle cx="66" cy="34" r="3.6" fill="#fff"/>'),
    "x": lambda: _sq([(0, "#1a1a1a"), (1, "#000")], '<path d="M27 25h13l33 50H60z" fill="#fff"/><path d="M71 25L31 75" stroke="#fff" stroke-width="5.5"/>'),
    "youtube": lambda: _sq([(0, "#ffffff"), (1, "#f3f3f3")], '<rect x="16" y="30" width="68" height="44" rx="13" fill="#ff1f1f"/><path d="M44 41v22l19-11z" fill="#fff"/>'),
    "tiktok": lambda: _sq([(0, "#111"), (1, "#000")], '<path d="M55 22v38a10 10 0 1 1-10-10" fill="none" stroke="#25f4ee" stroke-width="7" transform="translate(-2 -1)"/><path d="M55 22v38a10 10 0 1 1-10-10" fill="none" stroke="#fe2c55" stroke-width="7" transform="translate(2 1)"/><path d="M55 22v38a10 10 0 1 1-10-10M55 22c2 9 8 14 17 15" fill="none" stroke="#fff" stroke-width="7"/>'),
}


def icon(name, size=84, extra=""):
    """App icon: a built-in name (ICONS), an emoji ("emo:robot"), or a path to an image/svg (real logos in assets/img/logos)."""
    if name in ICONS:
        return f'<div class="ico" style="width:{size}px;height:{size}px;{extra}">{ICONS[name]()}</div>'
    if name.startswith("emo:"):
        return f'<div class="ico" style="width:{size}px;height:{size}px;{extra}"><img src="assets/emoji/{name[4:]}.png" style="width:100%;height:100%" alt=""></div>'
    return f'<div class="ico img" style="width:{size}px;height:{size}px;{extra}"><img src="{esc(name)}" alt=""></div>'


# ============================================================== sound + index
def sfx(name, t, vol=0.5, d=None):
    if t < 0 or t >= DUR: return
    SFX.append((round(t, 3), name, vol, d))


def main_js(code):
    MAIN_JS.append(code)


def build(music="assets/music/bed.wav", music_vol=0.2, voice="assets/voice/voice.wav", sfx_gain=1.0):
    for s in SCENES: s.write()
    import wave as _wave
    lens = {}
    for (_, n, _, _) in SFX:
        if n not in lens:
            with _wave.open(os.path.join(OUT, "assets", "sfx", n + ".wav")) as wf: lens[n] = wf.getnframes() / wf.getframerate()
    SFX.sort()
    audio = "\n".join(f'      <audio id="sfx{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{round(min(d or lens[n], lens[n], DUR - t - 0.01), 3)}" data-track-index="{60 + i % 14}" data-volume="{round(v * sfx_gain, 3)}"></audio>'
                      for i, (t, n, v, d) in enumerate(SFX))
    hosts = "\n".join(f'      <div id="h-{s.name}" class="host" data-composition-id="{s.name}" data-composition-src="compositions/{s.name}.html" data-start="{s.t0}" data-duration="{round(s.t1 - s.t0, 3)}" '
                      f'data-track-index="{2 + i}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{s.z + i}"></div>' for i, s in enumerate(SCENES))
    vlen = DUR
    if voice:
        with _wave.open(os.path.join(OUT, voice)) as wf: vlen = round(min(DUR, wf.getnframes() / wf.getframerate()), 3)
    vtrack = f'      <audio id="voice" class="clip" src="{voice}" data-start="0" data-duration="{vlen}" data-track-index="50" data-volume="1" data-timeline-role="voice"></audio>' if voice else ""
    mtrack = f'      <audio id="music" class="clip" src="{music}" data-start="0" data-duration="{DUR}" data-track-index="51" data-volume="{music_vol}" data-timeline-role="music"></audio>' if music else ""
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
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
{hosts}
{vtrack}
{mtrack}
{audio}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join(MAIN_JS)}
      tl.set({{}}, {{}}, {DUR});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(index)
    return len(SCENES), len(SFX)
