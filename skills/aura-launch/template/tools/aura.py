"""Aura Launch engine: voiceover-driven SaaS launch videos on a white world with the "aura" gradient
(orange core -> pink -> violet -> periwinkle -> white), reeded-glass strips, letter-by-letter type and
morphing transitions.

Formats (the design is native 16:9; every recipe lays itself out from the frame size):
  long  1920x1080 (YouTube, X, LinkedIn, the reference)      short 1080x1920 (Reels/Shorts/TikTok)
  square 1080x1080 (feed posts)

A build script (tools/build.py) does:
    import aura as A, beats as B
    A.setup(".", fmt="long", words="assets/words.json", dur=42)
    s = A.Scene("open", 0, 2.4)
    B.hero_cloud(s, ...)                      # recipes in beats.py
    A.build()                                 # writes index.html + compositions/*.html

Every time passed to the engine is in absolute seconds of the final video. Read template/EDITING_GUIDELINES.md first.
"""
import os, json, html as _html
from PIL import ImageFont

# ============================================================== setup and layout
OUT = "."; C = "compositions"; FMT = "long"; W, H = 1920, 1080; DUR = 30.0
WORDS = []; SCENES = []; SFX = []; MAIN_JS = []
FONT = None; BRAND = {}
INK = "#1f1c20"; GREY = "#aeabaf"; GREY2 = "#cccccc"; WHITE = "#ffffff"
ORANGE = "#f58a3a"; CORAL = "#f2763e"; RED = "#ee4273"; MAGENTA = "#e93f9b"; VIOLET = "#a963d1"; BLUE = "#7f82ea"; PALE = "#b4c2f4"
GREEN = "#8fe88b"; TOGGLE_OFF = "#b4b4b4"; PILL_GREY = "#d4d3d6"; LINK = "#6f8ff0"
AURA = [PALE, BLUE, VIOLET, MAGENTA, RED, CORAL, ORANGE]   # low density -> high density
_uid = [0]


def uid(p="e"):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


def setup(out, fmt="long", words=None, dur=None, font="assets/fonts/Urbanist.ttf", brand=None):
    """Start a build. fmt = long | short | square. brand = dict(name, domain, logo, ...) - see brand.json."""
    global OUT, C, FMT, W, H, DUR, FONT
    OUT = out; C = os.path.join(out, "compositions"); os.makedirs(C, exist_ok=True)
    FMT = fmt
    W, H = {"long": (1920, 1080), "short": (1080, 1920), "square": (1080, 1080)}[fmt]
    SCENES.clear(); SFX.clear(); MAIN_JS.clear(); _uid[0] = 0
    FONT = os.path.join(out, font)
    BRAND.clear()
    bp = os.path.join(out, "brand.json")
    if os.path.exists(bp): BRAND.update(json.load(open(bp, encoding="utf-8")))
    if brand: BRAND.update(brand)
    if words:
        d = json.load(open(os.path.join(out, words), encoding="utf-8"))
        ws = d["words"] if isinstance(d, dict) else d
        WORDS[:] = [{"w": w.get("w", w.get("text", w.get("word"))).strip(), "s": float(w.get("s", w.get("start"))), "e": float(w.get("e", w.get("end")))} for w in ws]
        if dur is None: dur = (d.get("duration") if isinstance(d, dict) else None) or WORDS[-1]["e"] + 2.2
    DUR = round(float(dur), 3)
    return dict(W=W, H=H)


def tall(): return H > W * 1.2
def sq(): return abs(H - W) < 10
def u(): return min(W, H) / 1080.0          # 1.0 in every format (the short side is always 1080)


# ============================================================== text measuring (same font file as the render)
_fc = {}
LS = -0.05       # letter-spacing (em) of every display line; measuring uses the same value


def font(size, weight=600):
    k = (int(size), weight)
    if k not in _fc:
        f = ImageFont.truetype(FONT, int(size))
        try: f.set_variation_by_axes([weight])
        except Exception: pass
        _fc[k] = f
    return _fc[k]


def tw(s, size, weight=600, ls=LS):
    """Width of a line as the browser draws it: letters are separate .ch spans, so no kerning between them."""
    f = font(size, weight)
    return sum(f.getlength(c) for c in s) + ls * size * len(s)


def fit(s, size, maxw, weight=600):
    """Largest font size <= size at which `s` fits in maxw px."""
    w = tw(s, size, weight)
    return int(size if w <= maxw else size * maxw / w)


def esc(s): return _html.escape(str(s), quote=True)
def _key(s): return "".join(ch for ch in s.lower() if ch.isalnum())


def word_index(text, after=0):
    key = _key(text)
    for i in range(after, len(WORDS)):
        if _key(WORDS[i]["w"]).startswith(key): return i
    raise KeyError(text)


def wt(text, after=0, lead=0.06):
    """Spoken start of a word (first match at/after word index `after`), minus `lead`."""
    return round(WORDS[word_index(text, after)]["s"] - lead, 3)


def wi(i, lead=0.06):
    """Spoken start of word number i, minus `lead`."""
    return round(WORDS[i]["s"] - lead, 3)


# ============================================================== shared CSS + JS
CSS = r'''
    @font-face { font-family: "UrbanistV"; src: url("assets/fonts/Urbanist.ttf") format("truetype"); font-weight: 100 900; }
    #root { position: absolute; inset: 0; overflow: hidden; font-family: "UrbanistV", sans-serif; -webkit-font-smoothing: antialiased; color: #1f1c20; letter-spacing: -0.05em; }
    #wrap { position: absolute; inset: 0; }
    .bg { position: absolute; inset: -80px; background: #fdfdfd; }
    #cam { position: absolute; left: 0; top: 0; transform-origin: 50% 50%; }
    .abs { position: absolute; }
    .ctr { position: absolute; transform: translate(-50%, -50%); }
    .t { position: absolute; white-space: nowrap; line-height: 1; letter-spacing: -0.05em; }   /* em must be set where the font-size is */
    .ch { display: inline-block; white-space: pre; }
    .flow .ch { color: transparent; background: radial-gradient(70% 70% at var(--fx,40%) 60%, #fff 0%, rgba(255,255,255,0.6) 100%); -webkit-background-clip: text; background-clip: text; }
    .aura-fill { position: absolute; inset: 0; }
    .strip { position: absolute; top: 0; overflow: hidden; }
    .copy { position: absolute; top: 0; }
    .card { position: absolute; overflow: hidden; background: #f2f2f4; box-shadow: 0 18px 40px rgba(40, 20, 60, 0.10); }
    .card > img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .tag { position: absolute; white-space: nowrap; background: #d4d3d6; color: #fff; border-radius: 999px; font-weight: 600; font-variation-settings: 'wght' 600; letter-spacing: -0.03em; line-height: 1; }
    .emo img, .ico img { width: 100%; height: 100%; display: block; object-fit: contain; }
    .dot { position: absolute; border-radius: 50%; background: radial-gradient(circle at 30% 30%, #f58a3a 0%, #ee4273 35%, #a963d1 70%, #7f82ea 100%); filter: blur(1.5px); }
    canvas.fx { position: absolute; left: 0; top: 0; pointer-events: none; }
'''

LIB = r'''
      const $ = (s) => (typeof s === "string" ? document.querySelector(s.match(/^[#.\[]/) || s.includes(" ") ? s : "#" + s) : s);
      const T = (t) => Math.max(0, +(t - S0).toFixed(4));
      // blur-in: the house entrance. Soft, out of blur, a touch big, expo.out. No overshoot anywhere in this style.
      function bin(s, t, o = {}) { tl.fromTo(s, { opacity: 0, filter: "blur(" + (o.b ?? 16) + "px)", scale: o.s ?? 1.04, x: o.x ?? 0, y: o.y ?? 0 },
        { opacity: 1, filter: "blur(0px)", scale: 1, x: 0, y: 0, duration: o.d ?? 0.6, ease: o.e ?? "expo.out", stagger: o.st ?? 0, immediateRender: true }, T(t)); }
      function bout(s, t, o = {}) { tl.to(s, { opacity: 0, filter: "blur(" + (o.b ?? 16) + "px)", scale: o.s ?? 1, x: o.x ?? 0, y: o.y ?? 0, duration: o.d ?? 0.35, ease: o.e ?? "power2.in", stagger: o.st ?? 0 }, T(t)); }
      function mv(s, t, v, d, e) { tl.to(s, { ...v, duration: d ?? 0.6, ease: e ?? "power3.inOut" }, T(t)); }
      function rng(seed) { let x = seed || 7; return () => ((x = (x * 16807) % 2147483647) / 2147483647); }
      function drift(s, t0, t1, v) { tl.to(s, { ...v, duration: Math.max(0.1, t1 - t0), ease: "none" }, T(t0)); }
      function bob(s, t0, t1, amp, per) { const n = Math.max(1, Math.floor((t1 - t0) / per)); tl.to(s, { y: "-=" + amp, duration: per / 2, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1 }, T(t0)); }
      // letters: every .ch of a line arrives out of a tinted blur, one after another
      function letters(sel, t, o = {}) { tl.fromTo(sel + " .ch", { opacity: 0, filter: "blur(" + (o.b ?? 10) + "px)", y: o.y ?? 6, color: o.tint ?? "#e93f9b" },
        { opacity: 1, filter: "blur(0px)", y: 0, color: o.col ?? "#1f1c20", duration: o.d ?? 0.32, ease: "power2.out", stagger: o.st ?? 0.05, immediateRender: true }, T(t)); }
      // typing: untyped letters wait in light grey (end URL) or are hidden (pill)
      function typ(sel, t, o = {}) { tl.fromTo(sel + " .ch", { opacity: o.ghost ? 1 : 0, color: o.ghost ?? "rgba(0,0,0,0)" },
        { opacity: 1, color: o.col ?? "#1f1c20", duration: 0.05, ease: "none", stagger: o.st ?? 0.07, immediateRender: true }, T(t)); }
      function count(sel, t, d, from, to, o = {}) { const el = $(sel), v = { v: from };
        const f = (n) => { const s = String(Math.round(n)); return o.sep === false ? s : s.replace(/\B(?=(\d{3})+(?!\d))/g, " "); };
        tl.fromTo(v, { v: from }, { v: to, duration: d, ease: o.e || "power2.out", immediateRender: true, onUpdate: () => { el.textContent = (o.pre || "") + f(v.v) + (o.suf || ""); } }, T(t)); }
      // halftone dots that rise from the bottom (the "pixel" opening of a full-aura scene)
      function dots(cv, t, d, o = {}) { const c = $(cv), g = c.getContext("2d"), p = o.pitch || 18, r = rng(o.seed || 5);
        const cols = o.cols || ["#e93f9b", "#a963d1", "#c15cce", "#f2763e", "#7f82ea"];
        const nx = Math.ceil(c.width / p), ny = Math.ceil(c.height / p), D = [];
        for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const yy = j / ny; if (r() < 0.55 * yy) D.push([i, j, r() * 0.55 + (1 - yy) * 0.45, cols[Math.floor(r() * cols.length)]]); }
        const st = { p: 0 };
        const draw = () => { g.clearRect(0, 0, c.width, c.height); const P = st.p;
          for (const [i, j, th, col] of D) { const k = (P - th) / 0.25; if (k > 0 && P < 1.6) { const a = Math.min(1, k) * Math.max(0, Math.min(1, (1.6 - P) / 0.4));
            g.globalAlpha = a; g.fillStyle = col; g.beginPath(); g.arc(i * p + p / 2, j * p + p / 2 - (1 - Math.min(1, k)) * 30, p * 0.32, 0, 6.283); g.fill(); } }
          g.globalAlpha = 1; };
        tl.fromTo(st, { p: 0 }, { p: 1.6, duration: d, ease: "none", onUpdate: draw, immediateRender: false }, T(t)); }
'''


# The aura gradient map: an element's alpha (after a blur) becomes the aura colours. Used on text and bars.
def _table(i):
    cs = [AURA[0]] + AURA
    return " ".join(f"{int(c[1 + 2 * i:3 + 2 * i], 16) / 255:.3f}" for c in cs)


def aura_filter(fid, blur, gain=1.6, alpha="0 0.55 0.9 1 1 1", lo=0.3, crisp=True):
    """Blur the shape's alpha, map depth -> aura colour (edge blue, centre orange). crisp=True keeps the shape's own
    sharp silhouette (giant words); crisp=False lets the colour bleed out as a soft glow (bars, clouds)."""
    k = 1.0 / (1.0 - lo)
    a_row = "0 0 0 0 1" if crisp else f"0 0 0 {gain} 0"
    out = (f'<filter id="{fid}" x="-30%" y="-30%" width="160%" height="160%" color-interpolation-filters="sRGB">'
           f'<feGaussianBlur in="SourceAlpha" stdDeviation="{blur}" result="b"/>'
           f'<feColorMatrix in="b" type="matrix" values="0 0 0 {k:.3f} {-lo * k:.3f}  0 0 0 {k:.3f} {-lo * k:.3f}  0 0 0 {k:.3f} {-lo * k:.3f}  {a_row}" result="g"/>'
           f'<feComponentTransfer in="g" result="c"><feFuncR type="table" tableValues="{_table(0)}"/><feFuncG type="table" tableValues="{_table(1)}"/>'
           f'<feFuncB type="table" tableValues="{_table(2)}"/>' + ("" if crisp else f'<feFuncA type="table" tableValues="{alpha}"/>') + '</feComponentTransfer>')
    if crisp: out += '<feComposite in="c" in2="SourceAlpha" operator="in"/>'
    return out + '</filter>'


# The aura as plain CSS (clouds, pills, full backgrounds, glow frames): stacked radial gradients + blur.
def aura_bg(kind="cloud"):
    if kind == "cloud":
        return ("radial-gradient(38% 34% at var(--ax,50%) var(--ay,52%), #f58a3a 0%, rgba(242,118,62,0) 100%),"
                "radial-gradient(50% 50% at 50% 50%, #ee4273 0%, #e93f9b 38%, #a963d1 62%, #7f82ea 78%, rgba(180,194,244,0.55) 90%, rgba(255,255,255,0) 100%)")
    if kind == "top":      # full frame: orange at the top melting through pink and blue to white at the bottom
        return ("radial-gradient(60% 40% at var(--ax,50%) 0%, #f58a3a 0%, rgba(245,138,58,0) 100%),"
                "linear-gradient(180deg, #f2763e 0%, #ee4273 26%, #e93f9b 40%, #a963d1 55%, #7f82ea 68%, #b4c2f4 80%, #fdfdfd 94%)")
    if kind == "full":     # full frame, everywhere (behind the typing pill)
        return ("radial-gradient(45% 55% at var(--ax,30%) var(--ay,60%), #f14e55 0%, rgba(241,78,85,0) 100%),"
                "radial-gradient(40% 50% at 80% 20%, #e95dd1 0%, rgba(233,93,209,0) 100%),"
                "radial-gradient(35% 45% at 100% 0%, #7f82ea 0%, rgba(127,130,234,0) 100%),"
                "radial-gradient(35% 45% at 0% 100%, #a963d1 0%, rgba(169,99,209,0) 100%),"
                "linear-gradient(135deg, #dc49b0 0%, #ee4273 50%, #c15cce 100%)")
    if kind == "frame":    # glow frame around a UI card
        return ("radial-gradient(60% 30% at 50% 100%, #ee4273 0%, rgba(238,66,115,0) 100%),"
                "linear-gradient(180deg, #e93f9b 0%, #c15cce 30%, #a963d1 60%, #ee4273 100%)")
    raise ValueError(kind)


# ============================================================== scenes
class Scene:
    """One sub-composition. Times passed to every method are absolute video seconds.

    enter: None (hard cut) | "fade" (blur in) | "rise" (up out of blur)
    exit:  None (hard cut) | "fade" (blur out) | "zoom" (pushes through and blurs) | "left" (slides left + frosts)
           | "shrink" (shrinks into a rounded card and drops away) | "collapse" (spirals into the centre)
    drift: slow camera push over the scene (end scale), 1.0 to switch off. The reference pushes 3-5 % per scene.
    """
    def __init__(self, name, t0, t1, z=10, enter=None, exit=None, drift=1.04, bg="#fdfdfd"):
        self.name, self.t0, self.t1, self.z = name, round(t0, 3), round(t1, 3), z
        self.enter, self.exit, self.drift, self.bgc = enter, exit, drift, bg
        self.html, self.js, self.css, self.fixed, self.defs = [], [], [], [], []
        SCENES.append(self)

    @property
    def dur(self): return round(self.t1 - self.t0, 3)

    def add(self, *parts): self.html.extend(parts); return self
    def fix(self, *parts): self.fixed.extend(parts); return self
    def j(self, code): self.js.append(code); return self
    def style(self, css): self.css.append(css); return self
    def sfx(self, name, t, vol=0.5, d=None): sfx(name, t, vol, d); return self

    def aura_filter(self, blur, gain=1.6, alpha="0 0.55 0.9 1 1 1", lo=0.3, crisp=True):
        fid = uid(self.name + "-af"); self.defs.append(aura_filter(fid, blur, gain, alpha, lo, crisp)); return fid

    def cam(self, t, d=0.6, e="power3.inOut", **v):
        args = ", ".join(f"{k}: {json.dumps(x)}" for k, x in v.items())
        self.j(f'mv("#cam", {t}, {{ {args} }}, {d}, "{e}");'); return self

    def write(self):
        p = self.name; dur = self.dur; ee = []
        if self.drift and self.drift != 1.0:
            ee.append(f'tl.fromTo("#cam", {{ scale: 1 }}, {{ scale: {self.drift}, duration: {dur}, ease: "none", immediateRender: true }}, 0);')
        if self.enter == "fade":
            ee.append('tl.fromTo("#wrap", { opacity: 0, filter: "blur(18px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: true }, 0);')
        elif self.enter == "rise":
            ee.append(f'tl.fromTo("#wrap", {{ y: {int(H * 0.12)}, opacity: 0, filter: "blur(16px)" }}, {{ y: 0, opacity: 1, filter: "blur(0px)", duration: 0.6, ease: "expo.out", immediateRender: true }}, 0);')
        x = self.exit
        if x == "fade":
            ee.append(f'tl.to("#wrap", {{ opacity: 0, filter: "blur(18px)", duration: 0.32, ease: "power2.in" }}, {dur - 0.32});')
        elif x == "zoom":
            ee.append(f'tl.to("#wrap", {{ scale: 1.6, opacity: 0, filter: "blur(26px)", duration: 0.4, ease: "power3.in" }}, {dur - 0.4});')
            sfx("whoosh", self.t1 - 0.42, 0.42)
        elif x == "left":
            ee.append(f'tl.to("#wrap", {{ x: {-int(W * 0.35)}, opacity: 0, filter: "blur(22px)", duration: 0.42, ease: "power3.in" }}, {dur - 0.42});')
            sfx("swoosh", self.t1 - 0.42, 0.4)
        elif x == "shrink":
            ee.append(f'tl.to("#wrap", {{ scale: 0.42, borderRadius: 90, duration: 0.5, ease: "power3.inOut" }}, {dur - 0.62});')
            ee.append(f'tl.to("#wrap", {{ y: {int(H * 0.7)}, opacity: 0, filter: "blur(10px)", duration: 0.24, ease: "power2.in" }}, {dur - 0.24});')
            sfx("swoosh", self.t1 - 0.5, 0.4)
        elif x == "collapse":
            ee.append(f'tl.to("#cam", {{ scale: 0.05, rotation: 140, opacity: 0, filter: "blur(10px)", duration: 0.45, ease: "power3.in" }}, {dur - 0.45});')
            sfx("swoosh", self.t1 - 0.45, 0.4)
        body = _wght("\n".join(self.html))
        doc = f'''<template>
  <style>{CSS}{"".join(self.css)}
  </style>
  <div id="root" data-composition-id="{p}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
    <svg width="0" height="0" style="position:absolute"><defs>{"".join(self.defs)}</defs></svg>
    <div id="wrap" style="overflow:hidden">
      <div id="bg" class="bg" style="background:{self.bgc}"></div>
      <div id="cam" style="width:{W}px;height:{H}px">
{body}
      </div>
    </div>
    {"".join(self.fixed)}
  </div>
  <script>
    (function () {{
      const P = "{p}", S0 = {self.t0}, W = {W}, H = {H};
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


def _wght(h):
    """Headless Chrome draws the variable font at its default weight unless the axis is set, so every inline
    font-weight also gets a matching font-variation-settings."""
    import re
    return re.sub(r"font-weight:\s*(\d+)(;?)", lambda m: f"font-weight:{m.group(1)};font-variation-settings:'wght' {m.group(1)}{m.group(2)}", h)


# ============================================================== building blocks
def chars(text):
    """Text split into .ch spans (for letters()/typ())."""
    return "".join(f'<span class="ch">{esc(c)}</span>' for c in text)


def text(s, txt, x, y, fs, weight=600, col=INK, anchor="c", split=True, id=None, extra=""):
    """A line of text. (x, y) = centre (anchor c), left-middle (l) or right-middle (r). Returns its id."""
    e = id or uid(s.name + "-t")
    tr = {"c": "translate(-50%,-50%)", "l": "translate(0,-50%)", "r": "translate(-100%,-50%)"}[anchor]
    inner = chars(txt) if split else esc(txt)
    s.add(f'<div id="{e}" class="t" style="left:{x:.0f}px;top:{y:.0f}px;transform:{tr};font-size:{fs}px;font-weight:{weight};color:{col};{extra}">{inner}</div>')
    return e


def reeded(s, inner, x, y, w, h, n=5, squeeze=0.8, cls=None, extra=""):
    """Reeded (fluted) glass over `inner`: n vertical strips across the box (x, y, w, h), each showing a squeezed,
    offset slice of the same content. Animate the content through its CLASS (every strip holds a copy);
    animate the whole glass through the returned id. inner is HTML laid out in the box's own coordinates."""
    gid = uid(s.name + "-rd"); sw = w / n
    parts = []
    for i in range(n):
        off = (i - (n - 1) / 2) * sw * 0.035
        parts.append(f'<div class="strip" style="left:{i * sw:.1f}px;width:{sw + 0.6:.1f}px;height:{h}px">'
                     f'<div class="copy" style="left:{-i * sw:.1f}px;width:{w}px;height:{h}px;transform-origin:{(i + 0.5) * sw:.1f}px 50%;'
                     f'transform:translateX({off:.1f}px) scaleX({squeeze})">{inner}</div></div>')
    s.add(f'<div id="{gid}" class="abs" style="left:{x:.0f}px;top:{y:.0f}px;width:{w}px;height:{h}px;{extra}">{"".join(parts)}</div>')
    return gid


def emoji(name, size):
    return f'<div class="emo" style="width:{size}px;height:{size}px"><img src="assets/emoji/{name}.png" alt=""></div>'


def img_or(path, fallback_html):
    """Use a real image from the project if it exists, otherwise the placeholder HTML."""
    if path and os.path.exists(os.path.join(OUT, path)):
        return f'<img src="{esc(path)}" alt="">'
    return fallback_html


def asset_list(folder, exts=(".png", ".jpg", ".jpeg", ".webp", ".svg")):
    d = os.path.join(OUT, folder)
    if not os.path.isdir(d): return []
    return [f"{folder}/{f}" for f in sorted(os.listdir(d)) if f.lower().endswith(exts)]


# ============================================================== brand placeholders (swap via brand.json)
def brand(k, default=""):
    return BRAND.get(k, default)


def logo_html(size=90):
    """The product logo: brand.json "logo" (an image path) if set, otherwise a generic mark + wordmark."""
    name = brand("name", "Product")
    lg = brand("logo", "")
    if lg and os.path.exists(os.path.join(OUT, lg)):
        return f'<img src="{esc(lg)}" alt="" style="height:{size}px;display:block">'
    m = int(size * 0.82)
    mark = (f'<span style="display:inline-block;width:{m}px;height:{m}px;border-radius:{int(m * 0.3)}px;margin-right:{int(size * 0.16)}px;'
            f'background:#1f1c20;position:relative;vertical-align:-{int(size * 0.08)}px;overflow:hidden">'
            f'<span style="position:absolute;left:22%;top:22%;width:56%;height:56%;border-radius:50%;'
            f'background:radial-gradient(circle at 35% 35%, #f58a3a 0%, #ee4273 40%, #a963d1 75%, #7f82ea 100%)"></span></span>')
    return f'<span style="font-size:{size}px;font-weight:650;letter-spacing:-0.05em;color:#1f1c20;white-space:nowrap">{mark}{esc(name)}</span>'


# ============================================================== placeholder creatives (until real ones are dropped in)
PALETTES = [("#ffd84d", "#ff8a1f", "#7a2a00"), ("#ff5a5f", "#c81d4e", "#fff"), ("#7be38f", "#2fa85a", "#0d3b1d"), ("#8fd3ff", "#3a8df2", "#082a55"),
            ("#ffb3d1", "#ff5fa2", "#5a0a2e"), ("#c8b6ff", "#7b5cff", "#1d0f55"), ("#ffe8c2", "#ffb04d", "#4a2a00"), ("#1f1c20", "#3a3540", "#fff"),
            ("#fff1f1", "#ffc9c9", "#b3002d"), ("#e3fff4", "#9ff2d0", "#00573a")]
CREATIVE_EMO = ["rocket", "light_bulb", "speech_balloon", "envelope", "chart_increasing", "sparkles", "trophy", "megaphone", "gem_stone", "high_voltage",
                "party_popper", "star-struck", "thumbs_up", "red_heart", "bullseye", "money_bag", "handshake", "robot", "magic_wand", "hundred_points"]
CREATIVE_TXT = ["Ship faster", "Zero inbox", "5-star help", "Always on", "Say hi", "New!", "Try it free", "Less waiting", "Happy users", "24/7",
                "Built for teams", "Meet the bot", "Fewer tickets", "Answers in 1s", "Join 10k teams", "Loved by users", "Tap to chat", "It just works", "Go live", "Wow"]


def creative(i, w, h):
    """HTML for creative #i: assets/img/creatives/<n> if the user dropped images there, otherwise a placeholder ad card
    (pastel block, 3D emoji, short headline)."""
    real = asset_list("assets/img/creatives")
    if real: return f'<img src="{esc(real[i % len(real)])}" alt="">'
    a, b, ink = PALETTES[i % len(PALETTES)]
    e = CREATIVE_EMO[i % len(CREATIVE_EMO)]; t = CREATIVE_TXT[i % len(CREATIVE_TXT)]
    fs = max(14, int(min(w, h) * 0.14)); es = int(min(w, h) * 0.5)
    lay = i % 3
    if lay == 0:
        body = (f'<div style="position:absolute;left:8%;top:8%;font-size:{fs}px;font-weight:800;line-height:0.95;color:{ink};letter-spacing:-0.04em;width:84%">{esc(t)}</div>'
                f'<img src="assets/emoji/{e}.png" style="position:absolute;right:6%;bottom:6%;width:{es}px;height:{es}px" alt="">')
    elif lay == 1:
        body = (f'<img src="assets/emoji/{e}.png" style="position:absolute;left:50%;top:44%;transform:translate(-50%,-50%) rotate(-8deg);width:{int(es * 1.15)}px;height:{int(es * 1.15)}px" alt="">'
                f'<div style="position:absolute;left:0;right:0;bottom:8%;text-align:center;font-size:{int(fs * 0.8)}px;font-weight:700;color:{ink}">{esc(t)}</div>')
    else:
        body = (f'<div style="position:absolute;inset:7%;border-radius:8%;background:rgba(255,255,255,0.35)"></div>'
                f'<img src="assets/emoji/{e}.png" style="position:absolute;left:12%;top:12%;width:{int(es * 0.8)}px;height:{int(es * 0.8)}px" alt="">'
                f'<div style="position:absolute;left:12%;bottom:12%;font-size:{fs}px;font-weight:800;line-height:0.95;color:{ink};letter-spacing:-0.04em;width:76%">{esc(t)}</div>')
    return f'<div style="position:absolute;inset:0;background:linear-gradient(150deg,{a} 0%,{b} 100%)">{body}</div>'


# ============================================================== sound + index
def sfx(name, t, vol=0.5, d=None):
    if t < 0 or t >= DUR: return
    SFX.append((round(t, 3), name, vol, d))


def main_js(code): MAIN_JS.append(code)


def build(music="assets/music/bed.wav", music_vol=0.32, voice="assets/voice/voice.wav", sfx_gain=1.0):
    for s in SCENES: s.write()
    import wave as _wave
    lens = {}
    for (_, n, _, _) in SFX:
        if n not in lens:
            with _wave.open(os.path.join(OUT, "assets", "sfx", n + ".wav")) as wf: lens[n] = wf.getnframes() / wf.getframerate()
    SFX.sort()
    audio = "\n".join(f'      <audio id="sfx{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{round(min(d or lens[n], lens[n], DUR - t - 0.01), 3)}" data-track-index="{60 + i % 14}" data-volume="{round(v * sfx_gain, 3)}"></audio>'
                      for i, (t, n, v, d) in enumerate(SFX))
    hosts = "\n".join(f'      <div id="h-{s.name}" class="host" data-composition-id="{s.name}" data-composition-src="compositions/{s.name}.html" data-start="{s.t0}" data-duration="{s.dur}" '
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #fdfdfd; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #fdfdfd; }}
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
