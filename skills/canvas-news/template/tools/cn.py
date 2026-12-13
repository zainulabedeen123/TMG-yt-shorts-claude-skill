"""Canvas News engine: a talking-head AI-news Short on a design-tool canvas.

The presenter sits in a framed card at the bottom with blue editor selection handles; the head breaks out of the top
of the card (a cutout laid over it). Above, the news is shown in "selection panels" (screen recordings, browser pages,
recreated app UI) that a cursor drags out to size. Captions build word by word under the panel, each word settling
from grey blur to ink. Product-demo sentences cut to a dark world (the presenter's room, blurred and darkened) with a
tall panel; the sign-off cuts to a full-frame close-up; the video ends on a navy CTA card with confetti.

A build script (tools/build.py) does:
    import cn as N, beats as B
    N.setup(".", words="assets/words.json", dur=55.4)
    N.face(cx=960, eye_y=335, card_scale=1.13, close_scale=2.3)
    s = N.Scene("hook", 0.0, 4.2, world="canvas")
    p = N.panel(s, t=0.1, rect=N.LAND)               # a selection panel; fill it with a beat from beats.py
    B.appcard(p, ...)
    N.captions(accent=[...], script=[...])           # every spoken word, grouped automatically
    B.endcard(N.Scene("end", 49.35, 55.4, world="navy"), ...)
    N.build()

Every time is absolute seconds of the final video. Coordinates are 1080 x 1920 frame pixels. 9:16 only.
Read template/EDITING_GUIDELINES.md before building.
"""
import os, json, math, re, html as _html
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = "."; C = "compositions"; W, H = 1080, 1920; DUR = 30.0; FPS = 30
WORDS = []; SCENES = []; SFX = []; ROOT_JS = []; CAPS = []
FACE = dict(src="assets/face/face.mp4", cutout="assets/face/cutout.webm", dark="assets/face/dark.mp4", vlen=None,
            cx=960, eye_y=335, card_scale=1.13, close_scale=2.3, close_eye=0.38, sw=1920, sh=1080)
INK = "#161616"; GREY = "#9b9b9b"; SEL = "#1a85ec"; PAPER = "#e6e6e0"
ACC_GRAD = "linear-gradient(180deg, #2c7fe8 0%, #5aa9f7 100%)"; SCRIPT_COL = "#3f6fdc"
ORANGE = "#f26b1d"; VIOLET = "#8b5cf6"; SLATE = "#7b8aa3"; GREEN = "#22c55e"; MAGENTA = "#d946ef"; YELLOW = "#f2cd5c"
CARD_TOP = 1342; CARD_X0, CARD_X1 = 108, 972
# standard panel rectangles (x, y, w, h)
LAND = (108, 255, 864, 470)      # canvas, landscape (title stack above it on the hook)
SQUARE = (108, 255, 864, 720)    # canvas, tall
DARKP = (92, 255, 896, 1020)     # dark world, portrait
CAP_Y = {"canvas": 1035, "dark": 1410, "close": 1170}
_uid = [0]


def uid(p="e"):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


def esc(s):
    return _html.escape(str(s), quote=True)


def setup(out, words="assets/words.json", dur=None, fps=30):
    global OUT, C, DUR, FPS
    OUT = out; C = os.path.join(out, "compositions"); os.makedirs(C, exist_ok=True); FPS = fps
    SCENES.clear(); SFX.clear(); ROOT_JS.clear(); CAPS.clear(); _uid[0] = 0
    d = json.load(open(os.path.join(out, words), encoding="utf-8"))
    ws = d["words"] if isinstance(d, dict) else d
    WORDS[:] = [{"w": w.get("w", w.get("text", w.get("word"))).strip(), "s": float(w.get("s", w.get("start"))), "e": float(w.get("e", w.get("end")))} for w in ws]
    if dur is None: dur = WORDS[-1]["e"] + 1.0
    DUR = round(float(dur), 3)
    canvas_png()


def face(**kw):
    """Where the presenter sits. cx/eye_y = the point between the eyes in the source video (pixels);
    card_scale = source -> frame scale in the framed card; close_scale = the same for the full-frame close-up."""
    FACE.update(kw)
    import subprocess
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json",
                        os.path.join(OUT, FACE["src"])], capture_output=True, text=True)
    info = json.loads(r.stdout)
    if "sw" not in kw: FACE["sw"], FACE["sh"] = info["streams"][0]["width"], info["streams"][0]["height"]
    if FACE["vlen"] is None: FACE["vlen"] = round(float(info["format"]["duration"]), 3)


# ============================================================== text measuring
_fc = {}


def font(size, weight=800, script=False):
    k = (size, weight, script)
    if k not in _fc:
        if script:
            _fc[k] = ImageFont.truetype(os.path.join(OUT, "assets/fonts/CaveatBrush.ttf"), size)
        else:
            f = ImageFont.truetype(os.path.join(OUT, "assets/fonts/InterTight.ttf"), size)
            f.set_variation_by_axes([weight]); _fc[k] = f
    return _fc[k]


def tw(s, size, weight=800, ls=-0.02, script=False):
    return font(size, weight, script).getlength(s) + (0 if script else ls * size * len(s))


# ============================================================== the canvas world (drafting grid), drawn once
def canvas_png(path="assets/img/canvas.png"):
    p = os.path.join(OUT, path)
    if os.path.exists(p): return
    os.makedirs(os.path.dirname(p), exist_ok=True)
    S = 2; im = Image.new("RGB", (W * S, H * S), PAPER); d = ImageDraw.Draw(im)
    minor, major = 60, 240
    for x in range(0, W + 1, minor):
        d.line([(x * S, 0), (x * S, H * S)], fill=(221, 221, 215) if x % major else (206, 206, 200), width=S)
    for y in range(0, H + 1, minor):
        d.line([(0, y * S), (W * S, y * S)], fill=(221, 221, 215) if y % major else (206, 206, 200), width=S)
    try: f = ImageFont.truetype(os.path.join(OUT, "assets/fonts/InterTight.ttf"), 15 * S)
    except Exception: f = None
    for i, y in enumerate(range(major, H, major)):
        lab = str(10 + 5 * i)
        d.text((8 * S, (y - 22) * S), lab, fill=(160, 160, 154), font=f)
        d.text(((W - 34) * S, (y - 22) * S), lab, fill=(160, 160, 154), font=f)
    # compass arcs with ticks
    for (cx, cy, r, a0, a1, lab) in [(1180, -380, 980, 95, 175, "R10"), (-260, 120, 760, -40, 30, "#10"), (900, 1500, 1300, 200, 262, "R24")]:
        d.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], a0, a1, fill=(184, 184, 178), width=S)
        for k in range(0, 41):
            a = math.radians(a0 + (a1 - a0) * k / 40); L = 14 if k % 5 == 0 else 7
            x0, y0 = cx + r * math.cos(a), cy + r * math.sin(a); x1, y1 = cx + (r - L) * math.cos(a), cy + (r - L) * math.sin(a)
            d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=(184, 184, 178), width=S)
        am = math.radians((a0 + a1) / 2); d.text(((cx + (r - 40) * math.cos(am)) * S, (cy + (r - 40) * math.sin(am)) * S), lab, fill=(168, 168, 162), font=f)
    im = im.resize((W, H), Image.LANCZOS); im.save(p, optimize=True)


# ============================================================== scenes
class Scene:
    """One sentence = one world. world: canvas | dark | close | navy."""

    def __init__(self, name, t0, t1, world="canvas"):
        self.name, self.t0, self.t1, self.world = name, round(t0, 3), round(t1, 3), world
        self.html = []; self.js = []; self.z = 10
        SCENES.append(self)

    def T(self, t):
        return round(t - self.t0, 3)

    def add(self, h): self.html.append(h)

    def tl(self, js): self.js.append(js)

    def write(self):
        dur = round(self.t1 - self.t0, 3)
        bg = '<div id="navybg" class="navy"></div>' if self.world == "navy" else ""
        doc = f'''<template>
  <style>
    @font-face {{ font-family: "IT"; src: url("assets/fonts/InterTight.ttf") format("truetype"); font-weight: 100 900; }}
    @font-face {{ font-family: "CB"; src: url("assets/fonts/CaveatBrush.ttf") format("truetype"); }}
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "IT", sans-serif; -webkit-font-smoothing: antialiased; color: {INK}; }}
{CSS}
  </style>
  <div id="root" data-composition-id="{self.name}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
    {bg}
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
    .navy {{ position: absolute; inset: 0; background: radial-gradient(60% 45% at 50% 45%, #1a2a6e 0%, #0e1742 45%, #070b1e 100%); }}
    .pnl {{ position: absolute; transform-origin: 0 0; opacity: 0; }}
    .pin {{ position: absolute; inset: 0; overflow: hidden; background: #0f1014; }}
    .pin.white {{ background: #fff; }}
    .zc {{ position: absolute; inset: 0; transform-origin: 0 0; }}
    .pfr {{ position: absolute; inset: 0; border: 4.5px solid {SEL}; pointer-events: none; }}
    .hd {{ position: absolute; background: #fff; border: 4px solid {SEL}; box-sizing: border-box; }}
    .hd.c {{ width: 24px; height: 24px; border-radius: 50%; margin: -12px 0 0 -12px; }}
    .hd.h {{ width: 46px; height: 22px; border-radius: 11px; margin: -11px 0 0 -23px; }}
    .hd.v {{ width: 22px; height: 46px; border-radius: 11px; margin: -23px 0 0 -11px; }}
    .cur {{ position: absolute; left: 0; top: 0; width: 44px; height: 44px; opacity: 0; z-index: 80; filter: drop-shadow(0 2px 3px rgba(0,0,0,.35)); }}
    .ttl {{ position: absolute; left: 0; width: {W}px; text-align: center; font-weight: 700; font-size: 80px; letter-spacing: -0.02em; line-height: 1; white-space: nowrap; }}
    .tw {{ display: inline-block; opacity: 0; }}
    .hl {{ position: absolute; background: #bcd4ec; transform-origin: 0 50%; }}
    .crt {{ position: absolute; width: 3px; background: {SEL}; }}
    .crt i {{ position: absolute; left: -7px; width: 17px; height: 17px; border-radius: 50%; background: {SEL}; }}
    .ui {{ font-family: "IT", sans-serif; color: #fff; }}
    .mono {{ font-family: "SF Mono", "JetBrains Mono", Consolas, monospace; }}
    .ellip {{ white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
    .icotile {{ position: absolute; width: 76px; height: 76px; }}
    .icotile img {{ width: 100%; height: 100%; object-fit: contain; display: block; }}
    .cf {{ position: absolute; left: 0; top: 0; opacity: 0; }}'''

LIBJS = '''      const typeText = (sel, text, t0, cps) => {
        const el = document.querySelector(sel); if (!el) return;
        const n = text.length, d = n / cps;
        const o = { k: 0 };
        tl.fromTo(o, { k: 0 }, { k: n, duration: d, ease: "none", immediateRender: false, onUpdate: () => { el.textContent = text.slice(0, Math.round(o.k)); } }, T(t0));
      };
      const countTo = (sel, a, b, t0, d, pre, suf) => {
        const el = document.querySelector(sel); if (!el) return; const o = { v: a };
        tl.to(o, { v: b, duration: d, ease: "power2.out", onUpdate: () => { el.textContent = pre + Math.round(o.v).toLocaleString("en-GB") + suf; } }, T(t0));
      };'''

CURSOR_SVG = ('<svg viewBox="0 0 24 24" width="44" height="44"><path d="M5 2.5 L5 19.5 L9.3 15.6 L12.2 22 L15.1 20.7 L12.3 14.4 L18.2 14.2 Z" '
              'fill="#0b0b0b" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>')


# ============================================================== panels (selection boxes)
class Panel:
    def __init__(self, s, pid, rect, t):
        self.s, self.id, self.rect, self.t = s, pid, rect, t
        self.inner = []; self.over = []

    def add(self, h): self.inner.append(h)

    def tl(self, js): self.s.tl(js)

    @property
    def w(self): return self.rect[2]

    @property
    def h(self): return self.rect[3]

    def cursor_to(self, t, x, y, dur=0.45, click=False):
        """Move the scene cursor to panel-local (x, y) at t; click=True presses and adds a click sound."""
        X, Y = self.rect[0] + x, self.rect[1] + y
        cid = f"cur-{self.s.name}"
        self.s.tl(f'tl.to("#{cid}", {{ x: {X - 8}, y: {Y - 4}, duration: {dur}, ease: "power2.inOut" }}, T({t}));')
        if click:
            self.s.tl(f'tl.to("#{cid}", {{ scale: 0.82, duration: 0.07, yoyo: true, repeat: 1, transformOrigin: "20% 10%" }}, T({t + dur}));')
            sfx("click", t + dur, 0.5)


def panel(s, t, rect=None, white=False, grow=True, cursor=True, icons=None, from_scale=0.45):
    """A selection panel that the cursor drags out from its top-left corner (power3.out, 0.6 s).
    rect = (x, y, w, h) frame pixels; defaults to LAND on canvas, DARKP on dark. Returns a Panel: fill it with a beat."""
    rect = rect or (DARKP if s.world == "dark" else SQUARE)
    p = Panel(s, uid("p"), rect, t)
    s._panels = getattr(s, "_panels", []) + [p]
    p.white = white; p.grow = grow; p.cursor = cursor; p.icons = icons; p.from_scale = from_scale
    return p


def _panel_html(p):
    x, y, w, h = p.rect; s = p.s
    hs = [("c", 0, 0), ("c", w, 0), ("c", 0, h), ("c", w, h), ("h", w / 2, 0), ("h", w / 2, h), ("v", 0, h / 2), ("v", w, h / 2)]
    hd = "".join(f'<div class="hd {k}" style="left:{hx}px;top:{hy}px"></div>' for k, hx, hy in hs)
    ic = ""
    if p.icons:
        l, r = p.icons
        if l: ic += f'<div id="{p.id}-il" class="icotile" style="left:-18px;top:-70px"><img src="{l}" alt=""></div>'
        if r: ic += f'<div id="{p.id}-ir" class="icotile" style="left:{w - 58}px;top:-70px"><img src="{r}" alt=""></div>'
    s.add(f'<div id="{p.id}" class="pnl" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div id="{p.id}-in" class="pin{" white" if p.white else ""}"><div id="{p.id}-zc" class="zc">{"".join(p.inner)}</div></div>'
          f'<div class="pfr"></div>{hd}{ic}{"".join(p.over)}</div>')
    if p.grow:
        s.tl(f'tl.fromTo("#{p.id}", {{ opacity: 1, scale: {p.from_scale} }}, {{ opacity: 1, scale: 1, duration: 0.6, ease: "power3.out", immediateRender: false }}, T({p.t}));')
        sfx("click", p.t + 0.02, 0.35)
    s.tl(f'tl.set("#{p.id}", {{ opacity: 1 }}, T({p.t}));')
    if p.icons:
        for k in ("il", "ir"):
            s.tl(f'tl.fromTo("#{p.id}-{k}", {{ y: 16, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "back.out(2)", immediateRender: false }}, T({p.t + 0.35}));')
    if p.cursor:
        cid = f"cur-{s.name}"
        if not getattr(s, "_cur", False):
            s.add(f'<div id="{cid}" class="cur">{CURSOR_SVG}</div>'); s._cur = True
        fs = p.from_scale if p.grow else 1
        s.tl(f'tl.set("#{cid}", {{ opacity: 1, x: {x + w * fs - 8}, y: {y + h * fs - 4} }}, T({p.t}));')
        if p.grow:
            s.tl(f'tl.to("#{cid}", {{ x: {x + w - 8}, y: {y + h - 4}, duration: 0.6, ease: "power3.out" }}, T({p.t}));')


def zoom(p, t, scale, ox, oy, dur=0.5, back=None):
    """Zoom the panel's content (not the frame) to `scale` around panel-local (ox, oy); back = time to zoom out."""
    p.tl(f'tl.to("#{p.id}-zc", {{ scale: {scale}, transformOrigin: "{ox}px {oy}px", duration: {dur}, ease: "power3.inOut" }}, T({t}));')
    if back: p.tl(f'tl.to("#{p.id}-zc", {{ scale: 1, duration: {dur}, ease: "power3.inOut" }}, T({back}));')


# ============================================================== hook title stack (canvas)
def title(s, words, highlight, y=255, t_hl=None):
    """Line 1 (black, word by word on the voice: [(word, t), ...]) + line 2 in a text-selection highlight with carets.
    The panel under it should start at y >= 345 + 70 (use rect=(108, 415, 864, 470))."""
    tid = uid("tt")
    spans = " ".join(f'<span id="{tid}-{i}" class="tw">{esc(w)}</span>' for i, (w, _) in enumerate(words))
    s.add(f'<div class="ttl" style="top:{y}px">{spans}</div>')
    for i, (w, t) in enumerate(words):
        s.tl(f'tl.fromTo("#{tid}-{i}", {{ opacity: 0.35, filter: "blur(6px)", color: "{GREY}" }}, {{ opacity: 1, filter: "blur(0px)", color: "{INK}", duration: 0.25, ease: "power2.out", immediateRender: false }}, T({t}));')
    t_hl = t_hl if t_hl is not None else words[-1][1] + 0.25
    hw = tw(highlight, 80, 700) + 36; hx = (W - hw) / 2; hy = y + 92
    s.add(f'<div id="{tid}-hl" class="hl" style="left:{hx:.0f}px;top:{hy}px;width:{hw:.0f}px;height:96px;transform:scaleX(0)"></div>'
          f'<div id="{tid}-l2" class="ttl" style="top:{hy + 10}px;opacity:0">{esc(highlight)}</div>'
          f'<div id="{tid}-c1" class="crt" style="left:{hx - 4:.0f}px;top:{hy - 8}px;height:120px;opacity:0"><i style="top:112px"></i></div>'
          f'<div id="{tid}-c2" class="crt" style="left:{hx + hw + 2:.0f}px;top:{hy - 20}px;height:120px;opacity:0"><i style="top:-8px"></i></div>')
    s.tl(f'tl.to("#{tid}-hl", {{ scaleX: 1, duration: 0.35, ease: "power2.out" }}, T({t_hl}));')
    s.tl(f'tl.fromTo("#{tid}-l2", {{ opacity: 0, filter: "blur(6px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.3, immediateRender: false }}, T({t_hl}));')
    s.tl(f'tl.to(["#{tid}-c1", "#{tid}-c2"], {{ opacity: 1, duration: 0.15 }}, T({t_hl + 0.3}));')
    sfx("tick", t_hl, 0.3)


# ============================================================== captions
def _clean(w):
    w = w.replace("�", "£")
    return re.sub(r"[.,;:]+$", "", w) if not re.search(r"\d[.,]\d+$", w) else w


def captions(accent=(), script=(), fix=None, breaks=(), joins=(), hide=(), max_words=3, max_w=880, size=88, t_end=None):
    """Caption every spoken word. accent / script = word indices (or ranges (a, b) inclusive) to colour accent blue or
    set in the blue brush script. fix = {index: "Script spelling"} (use "" to drop a word). breaks = indices that must
    START a new group; joins = indices that must stay with the previous word. hide = [(t0, t1)] spans with no captions
    (end card). Groups never cross a sentence end or a world change."""
    fix = fix or {}
    def expand(xs):
        out = set()
        for x in xs:
            if isinstance(x, (tuple, list)): out.update(range(x[0], x[1] + 1))
            else: out.add(x)
        return out
    acc, scr, brk, jn = expand(accent), expand(script), expand(breaks), expand(joins)
    t_end = t_end or FACE.get("vlen") or DUR
    words = []
    for i, w in enumerate(WORDS):
        txt = fix.get(i, _clean(w["w"]))
        if txt == "": continue
        if any(a <= w["s"] < b for a, b in hide): continue
        words.append(dict(i=i, raw=w["w"], w=txt, s=max(0.0, round(w["s"] - 0.03, 3)), acc=i in acc, scr=i in scr))
    groups = []; cur = []
    def world_at(t):
        for sc in SCENES:
            if sc.t0 <= t < sc.t1: return sc.world
        return "canvas"
    for k, w in enumerate(words):
        start_new = False
        if cur:
            prev = cur[-1]
            if w["i"] in brk: start_new = True
            elif w["i"] in jn: start_new = False
            elif re.search(r"[.,!?;:]$", prev.get("raw", prev["w"])): start_new = True
            elif world_at(w["s"]) != world_at(cur[0]["s"]): start_new = True
            elif len(cur) >= max_words: start_new = True
            elif w["s"] - prev["s"] > 0.9: start_new = True
            else:
                txt = " ".join(x["w"] for x in cur + [w])
                if tw(txt, size) > max_w: start_new = True
        if start_new: groups.append(cur); cur = []
        cur.append(w)
    if cur: groups.append(cur)
    for gi, g in enumerate(groups):
        t0 = g[0]["s"]; t1 = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else min(t_end, g[-1]["s"] + 1.2)
        for sc in SCENES:
            if sc.t0 <= t0 < sc.t1: t1 = min(t1, sc.t1)
        CAPS.append(dict(t0=t0, t1=round(t1, 3), words=g, world=world_at(t0)))
    return groups


def _caps_comp():
    if not CAPS: return None
    html, js = [], []
    for gi, g in enumerate(CAPS):
        wd = g["world"]; y = CAP_Y.get(wd, 1035)
        light = wd in ("dark", "close", "navy")
        ink = "#ffffff" if light else INK; grey = "#8a8a8a" if light else GREY
        shadow = ' style="filter: drop-shadow(0 4px 14px rgba(0,0,0,.55))"' if wd == "close" else ""
        spans = []
        for k, w in enumerate(g["words"]):
            wid = f"c{gi}-{k}"
            if w["scr"]:
                spans.append(f'<span id="{wid}" class="cw scr">{esc(w["w"])}</span>')
            elif w["acc"]:
                spans.append(f'<span id="{wid}" class="cw acc">{esc(w["w"])}</span>')
            else:
                spans.append(f'<span id="{wid}" class="cw" style="color:{grey}">{esc(w["w"])}</span>')
        sz = 80 if wd == "close" else 88
        html.append(f'<div id="cg{gi}" class="cg" style="top:{y - sz * 0.55:.0f}px;font-size:{sz}px;opacity:0"><div class="cgi"{shadow}>{" ".join(spans)}</div></div>')
        js.append(f'tl.set("#cg{gi}", {{ opacity: 1 }}, {g["t0"]}); tl.set("#cg{gi}", {{ opacity: 0 }}, {g["t1"]});')
        for k, w in enumerate(g["words"]):
            wid = f"c{gi}-{k}"
            if w["scr"] or w["acc"]:
                js.append(f'tl.fromTo("#{wid}", {{ opacity: 0.3, filter: "blur(7px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.28, ease: "power2.out", immediateRender: false }}, {w["s"]});')
            else:
                js.append(f'tl.fromTo("#{wid}", {{ opacity: 0.35, filter: "blur(6px)", color: "{grey}" }}, {{ opacity: 1, filter: "blur(0px)", color: "{ink}", duration: 0.25, ease: "power2.out", immediateRender: false }}, {w["s"]});')
            js.append(f'tl.set("#{wid}", {{ opacity: 0 }}, 0);')
    doc = f'''<template>
  <style>
    @font-face {{ font-family: "IT"; src: url("assets/fonts/InterTight.ttf") format("truetype"); font-weight: 100 900; }}
    @font-face {{ font-family: "CB"; src: url("assets/fonts/CaveatBrush.ttf") format("truetype"); }}
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "IT", sans-serif; -webkit-font-smoothing: antialiased; }}
    .cg {{ position: absolute; left: 0; width: {W}px; display: flex; justify-content: center; }}
    .cgi {{ max-width: 900px; text-align: center; font-weight: 800; letter-spacing: -0.02em; line-height: 1.04; }}
    .cw {{ display: inline-block; }}
    .cw.acc {{ background: {ACC_GRAD}; -webkit-background-clip: text; background-clip: text; color: transparent; }}
    .cw.scr {{ font-family: "CB", cursive; font-weight: 400; color: {SCRIPT_COL}; font-style: italic; letter-spacing: 0; font-size: 1.12em; line-height: 0.9; }}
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


# ============================================================== root: worlds, face layers, hosts, audio
def build(music="assets/music/end.wav", music_t=None, music_vol=0.9, voice="assets/voice/voice.wav", sfx_gain=1.0):
    for s in SCENES:
        for p in getattr(s, "_panels", []): _panel_html(p)
        s.write()
    has_caps = _caps_comp()
    F = FACE; vlen = F["vlen"] or DUR
    # face geometry
    k = F["card_scale"]; vw, vh = F["sw"] * k, F["sh"] * k
    fx = 540 - F["cx"] * k; fy = 1478 - F["eye_y"] * k
    il, ir = CARD_X0 - fx, vw - (CARD_X1 - fx); it = CARD_TOP - fy
    kc = F["close_scale"]; cw_, ch_ = F["sw"] * kc, F["sh"] * kc
    cx = 540 - F["cx"] * kc; cy = H * F["close_eye"] - F["eye_y"] * kc
    vid = lambda i, src, st, tr: f'<video id="{i}" class="clip" src="{src}" data-start="0" data-duration="{vlen}" data-track-index="{tr}" muted playsinline style="{st}"></video>'
    hd = "".join(f'<div class="hd {kk}" style="left:{x}px;top:{y}px"></div>' for kk, x, y in
                 [("c", CARD_X0, CARD_TOP), ("c", CARD_X1, CARD_TOP), ("h", 540, CARD_TOP), ("v", CARD_X0, 1640), ("v", CARD_X1, 1640)])
    cut = os.path.exists(os.path.join(OUT, F["cutout"]))
    layers = f'''      <div id="wcanvas" class="layer" style="background:url(assets/img/canvas.png) 0 0 / {W}px {H}px no-repeat;opacity:0"></div>
      <div id="wdark" class="layer" style="opacity:0">{vid("vdark", F["dark"], f"position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover", 3)}</div>
      <div id="wclose" class="layer" style="opacity:0">{vid("vclose", F["src"], f"position:absolute;left:{cx:.1f}px;top:{cy:.1f}px;width:{cw_:.1f}px;height:{ch_:.1f}px", 4)}</div>
      <div id="fcard" class="layer" style="opacity:0">
        {vid("vcard", F["src"], f"position:absolute;left:{fx:.1f}px;top:{fy:.1f}px;width:{vw:.1f}px;height:{vh:.1f}px;clip-path:inset({it:.1f}px {ir:.1f}px 0px {il:.1f}px)", 5)}
        <div class="cardfr" style="left:{CARD_X0}px;top:{CARD_TOP}px;width:{CARD_X1 - CARD_X0}px;height:{H - CARD_TOP + 40}px"></div>{hd}
        {vid("vcut", F["cutout"], f"position:absolute;left:{fx:.1f}px;top:{fy:.1f}px;width:{vw:.1f}px;height:{vh:.1f}px;clip-path:inset(0px {ir + 4:.1f}px 0px {il + 4:.1f}px)", 6) if cut else ""}
      </div>'''
    js = []
    for s in SCENES:
        on = {"canvas": ["#wcanvas", "#fcard"], "dark": ["#wdark"], "close": ["#wclose"], "navy": []}[s.world]
        allw = ["#wcanvas", "#fcard", "#wdark", "#wclose"]
        js.append(f'tl.set({json.dumps(allw)}, {{ opacity: 0 }}, {s.t0});' + (f' tl.set({json.dumps(on)}, {{ opacity: 1 }}, {s.t0});' if on else ""))
    hosts = "\n".join(f'      <div id="h-{s.name}" class="host" data-composition-id="{s.name}" data-composition-src="compositions/{s.name}.html" data-start="{s.t0}" data-duration="{round(s.t1 - s.t0, 3)}" '
                      f'data-track-index="{10 + i}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{10 + i}"></div>' for i, s in enumerate(SCENES))
    if has_caps:
        hosts += f'\n      <div id="h-caps" class="host" data-composition-id="caps" data-composition-src="compositions/caps.html" data-start="0" data-duration="{DUR}" data-track-index="40" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:60"></div>'
    import wave as _wave
    lens = {}
    for (_, n, _, _) in SFX:
        if n not in lens:
            with _wave.open(os.path.join(OUT, "assets", "sfx", n + ".wav")) as wf: lens[n] = wf.getnframes() / wf.getframerate()
    SFX.sort()
    audio = "\n".join(f'      <audio id="sfx{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{round(min(d or lens[n], lens[n], DUR - t - 0.01), 3)}" data-track-index="{60 + i % 12}" data-volume="{round(v * sfx_gain, 3)}"></audio>'
                      for i, (t, n, v, d) in enumerate(SFX))
    vtrack = ""
    if voice:
        with _wave.open(os.path.join(OUT, voice)) as wf: vl = round(min(DUR, wf.getnframes() / wf.getframerate()), 3)
        vtrack = f'      <audio id="voice" class="clip" src="{voice}" data-start="0" data-duration="{vl}" data-track-index="50" data-volume="1" data-timeline-role="voice"></audio>'
    mtrack = ""
    if music and music_t is not None and os.path.exists(os.path.join(OUT, music)):
        mtrack = f'      <audio id="music" class="clip" src="{music}" data-start="{music_t}" data-duration="{round(DUR - music_t, 3)}" data-track-index="51" data-volume="{music_vol}" data-timeline-role="music"></audio>'
    index = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #0b0b0d; }}
      .host {{ position: absolute; inset: 0; }}
      .layer {{ position: absolute; inset: 0; overflow: hidden; }}
      .cardfr {{ position: absolute; border: 4.5px solid {SEL}; }}
      .hd {{ position: absolute; background: #fff; border: 4px solid {SEL}; box-sizing: border-box; }}
      .hd.c {{ width: 24px; height: 24px; border-radius: 50%; margin: -12px 0 0 -12px; }}
      .hd.h {{ width: 46px; height: 22px; border-radius: 11px; margin: -11px 0 0 -23px; }}
      .hd.v {{ width: 22px; height: 46px; border-radius: 11px; margin: -23px 0 0 -11px; }}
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
    print(f"scenes: {len(SCENES)}  caption groups: {len(CAPS)}  sfx: {len(SFX)}  cuts: {','.join(str(c) for c in cuts)}")
    return len(SCENES), len(SFX)
