"""Pixel Deck engine: a talking-head explainer Short (9:16) with UI motion-graphic cards above the presenter.

Two layouts alternate with hard cuts:
  split  near-black world (faint grid, a slow dim burst), the presenter in a rounded card at the bottom, a section
         title and drawn UI cards in the top half, a caption pill in the middle, a pixel mascot hopping on the cards
  full   a full-frame close-up of the presenter, caption lower down (and the CTA: script word + yellow keyword box)
Cards enter in 3D (rise with a rotateX, enter tilted and flatten, slide in from the right, pop) and leave by sliding
out left or flipping away. A black cursor clicks through them. Every element lands on its word.

A build script (tools/build.py) does:
    import deck as U, kit as K
    U.setup(".", dur=48.5)
    U.face(cx=548, eye_y=445, card_scale=1.45, close_scale=2.6)
    s = U.Scene("hook", 0.0, 2.5)                       # layout="split" (default) or "full"
    s.title("GitHub", t=0.05, logo="assets/img/github_mark.png", invert=True)
    c = K.pr_card(s, t=0.1, owner="you", repo="my-tool")
    s.mascot([(0.3, 760, 330, "glasses")])
    s.exit("left", 2.5)                                 # leave by sliding left while the next scene slides in
    U.captions()
    U.build()

Every time is absolute seconds of the final video. Coordinates are 1080 x 1920 frame pixels. 9:16 only.
Read template/EDITING_GUIDELINES.md before building.
"""
import os, json, re, math, html as _html
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = "."; C = "compositions"; W, H = 1080, 1920; DUR = 30.0
WORDS = []; SCENES = []; SFX = []; CAPS = []
FACE = dict(src="assets/face/face.mp4", cutout="assets/face/cutout.webm", vlen=None, cx=540, eye_y=440, card_scale=1.7, close_scale=2.6, close_eye=0.34, sw=1080, sh=1920)
CARD_X0, CARD_X1 = 108, 972                          # width of the UI cards in the top half
FC_X0, FC_X1, FC_TOP, FC_EYE, FC_R = 200, 880, 1310, 1390, 46   # the presenter card: inset square, the head breaks out above FC_TOP
CAP_Y = {"split": 1012, "full": 1330}
TITLE_Y = 196; PILL_Y = 268                          # title centre line, app pill top
BG = "#141414"; YELLOW = "#f7d64a"; NAVY = "#16233f"; MUTED = "#6b7280"; GREEN = "#1f9d55"; RED = "#e5484d"
ACCENT = "#ff6a2b"                                   # the burst / send-button colour; set per video with setup(accent=)
_uid = [0]


def uid(p="e"):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


def esc(s): return _html.escape(str(s), quote=True)


def J(d): return json.dumps(d)


def setup(out, words="assets/words.json", dur=None, accent=None):
    global OUT, C, DUR, ACCENT
    OUT = out; C = os.path.join(out, "compositions"); os.makedirs(C, exist_ok=True)
    SCENES.clear(); SFX.clear(); CAPS.clear(); _uid[0] = 0
    if accent: ACCENT = accent
    d = json.load(open(os.path.join(out, words), encoding="utf-8"))
    ws = d["words"] if isinstance(d, dict) else d
    WORDS[:] = [{"w": w.get("w", w.get("text", w.get("word"))).strip(), "s": float(w.get("s", w.get("start"))), "e": float(w.get("e", w.get("end")))} for w in ws]
    DUR = round(float(dur if dur is not None else WORDS[-1]["e"] + 0.6), 3)
    _world_png()


def face(**kw):
    """Where the presenter sits. cx/eye_y = the point between the eyes in the source video (pixels);
    card_scale = source -> frame scale inside the bottom card; close_scale = the same for the full close-up."""
    FACE.update(kw)
    import subprocess
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json",
                        os.path.join(OUT, FACE["src"])], capture_output=True, text=True)
    info = json.loads(r.stdout)
    FACE["sw"], FACE["sh"] = info["streams"][0]["width"], info["streams"][0]["height"]
    if FACE["vlen"] is None: FACE["vlen"] = round(float(info["format"]["duration"]), 3)


def word_t(i): return WORDS[i]["s"]


# ============================================================== text measuring
_fc = {}


def font(size, weight=700, family="jak"):
    k = (size, weight, family)
    if k not in _fc:
        p = {"jak": "PlusJakartaSans.ttf", "it": "InterTight.ttf", "ks": "KaushanScript-Regular.ttf"}[family]
        f = ImageFont.truetype(os.path.join(OUT, "assets/fonts", p), size)
        if family != "ks":
            try: f.set_variation_by_axes([weight])
            except Exception: pass
        _fc[k] = f
    return _fc[k]


def tw(s, size, weight=700, family="jak", ls=0.0):
    return font(size, weight, family).getlength(s) + ls * size * len(s)


# ============================================================== the split world, drawn once
def _world_png(path="assets/img/world.png"):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    g = 42
    for x in range(0, W + 1, g): d.line([(x, 0), (x, H)], fill=(27, 27, 27), width=1)
    for y in range(0, H + 1, g): d.line([(0, y), (W, y)], fill=(27, 27, 27), width=1)
    im.save(p, optimize=True)
    # the burst: 12 rounded rays, original shape, tinted with the accent; drawn big and blurred, turned by the root timeline
    b = os.path.join(OUT, "assets/img/burst.png")
    S = 900; bi = Image.new("RGBA", (S, S), (0, 0, 0, 0)); bd = ImageDraw.Draw(bi)
    a = ACCENT.lstrip("#"); col = tuple(int(a[i:i + 2], 16) for i in (0, 2, 4))
    for k in range(12):
        ang = 2 * math.pi * k / 12 + (0.12 if k % 2 else 0); L = 400 if k % 2 == 0 else 330
        for r in range(70, L, 6):
            w = 38 * (1 - (r - 70) / (L - 70)) + 16
            cx, cy = S / 2 + r * math.cos(ang), S / 2 + r * math.sin(ang)
            bd.ellipse([cx - w / 2, cy - w / 2, cx + w / 2, cy + w / 2], fill=col + (255,))
    bd.ellipse([S / 2 - 95, S / 2 - 95, S / 2 + 95, S / 2 + 95], fill=col + (255,))
    bi = bi.filter(ImageFilter.GaussianBlur(7))
    bi.save(b, optimize=True)


# ============================================================== the pixel mascot (an original character, "Bit")
BODY = ["......YY......",
        "......YY......",
        ".......K......",
        "..KKKKKKKKKK..",
        ".KLLLLLLLLLLK.",
        ".KLBBBBBBBBBK.",
        "KKBWWBBBBWWBKK",
        "KKBWPBBBBWPBKK",
        ".KBBBBBBBBBBK.",
        ".KBBBKKKKBBBK.",
        ".KBBBBBBBBBBK.",
        "..KKKKKKKKKK..",
        "...KBK..KBK...",
        "...KKK..KKK..."]
PROPS = {   # (dx, dy) origin in body pixels, rows; letters as in COLS
    "glasses": (2, 6, ["KKKKK..KKKKK",
                       "K...K..K...K",
                       "KKKKK..KKKKK"]),
    "sunglasses": (2, 6, ["KKKKKKKKKKKK",
                          "KDDDDKKDDDDK",
                          ".KDDK..KDDK."]),
    "hardhat": (1, -1, ["....OOOO....",
                        "..OOOOOOOO..",
                        ".OOOOOOOOOO.",
                        "OOOOOOOOOOOOO"]),
    "magnifier": (12, 5, ["..KKKK.",
                          ".KSSSSK",
                          ".KSSSSK",
                          ".KSSSSK",
                          "..KKKK.",
                          ".KK....",
                          "KK....."]),
    "marker": (12, 4, ["....YK",
                       "...YYK",
                       "..YYK.",
                       ".YYK..",
                       "KKK..."]),
    "question": (11, -4, [".WWW.",
                          "W...W",
                          "...W.",
                          "..W..",
                          ".....",
                          "..W.."]),
    "siren": (5, -3, ["..RR..",
                      ".RRRR.",
                      "KKKKKK"]),
    "laptop": (-3, 9, ["KKKKKKK",
                       "KSSSSSK",
                       "KSSSSSK",
                       "KKKKKKKK"]),
    "flag": (12, 0, ["KGGGG",
                     "KGGGG",
                     "KGG..",
                     "K....",
                     "K....",
                     "K...."]),
}
COLS = {"K": "#17172a", "B": "#4f7cff", "L": "#9db6ff", "W": "#ffffff", "P": "#17172a", "Y": "#ffd23f", "O": "#ffb020",
        "S": "#cfe3ff", "D": "#2b2b44", "R": "#ff4d4d", "G": "#2fd27a"}
PX = 7


def _rects(rows, ox, oy):
    out = []
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in COLS: out.append(f'<rect x="{(ox + x) * PX}" y="{(oy + y) * PX}" width="{PX}" height="{PX}" fill="{COLS[ch]}"/>')
    return "".join(out)


def mascot_svg(mid):
    """The mascot as one SVG: the body plus every prop in its own hidden group (#<mid>-<prop>)."""
    ox, oy = 5, 6                                   # body offset inside the canvas (room for props on every side)
    body = _rects(BODY, ox, oy)
    props = "".join(f'<g id="{mid}-{n}" opacity="0">{_rects(r, ox + dx, oy + dy)}</g>' for n, (dx, dy, r) in PROPS.items())
    w, h = (14 + 10) * PX, (14 + 9) * PX
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges">{body}{props}</svg>', w, h


# ============================================================== scenes
class Scene:
    """One beat. layout: split | full. Times are absolute seconds."""

    def __init__(self, name, t0, t1, layout="split"):
        self.name, self.t0, self.t1, self.layout = name, round(t0, 3), round(t1, 3), layout
        self.html = []; self.top = []; self.js = []; self.post = 0.0; self._cur = False; self._mascot = None
        SCENES.append(self)

    def T(self, t): return f"T({round(t, 3)})"

    def add(self, h, top=False): (self.top if top else self.html).append(h)

    def tl(self, js): self.js.append(js)

    def set(self, sel, t, **p): self.tl(f'tl.set({J(sel)}, {J(p)}, T({round(t, 3)}));')

    def to(self, sel, t, dur, ease="power2.out", **p):
        p = dict(p); p.update(duration=dur, ease=ease)
        self.tl(f'tl.to({J(sel)}, {J(p)}, T({round(t, 3)}));')

    def fromto(self, sel, t, dur, frm, to, ease="power3.out"):
        to = dict(to); to.update(duration=dur, ease=ease, immediateRender=False)
        self.tl(f'tl.fromTo({J(sel)}, {J(frm)}, {J(to)}, TF({round(t, 3)}));')

    # ---------------------------------------------------------- title + app pill
    def title(self, text, t=None, logo=None, invert=False, size=88, pill=None, y=TITLE_Y):
        """The section title, centred at y. logo = an image shown left of the text (invert=True turns a black logo
        white). pill = (icon_src, "PowerPoint") adds the white app pill under the title. Drops in with a blur."""
        t = self.t0 + 0.03 if t is None else t
        tid = uid("tt")
        lg = (f'<img src="{logo}" style="height:{size * 0.86:.0f}px;margin-right:{size * 0.18:.0f}px;vertical-align:-{size * 0.14:.0f}px;'
              f'{"filter:invert(1)" if invert else ""}" alt="">') if logo else ""
        self.add(f'<div id="{tid}" class="ttl" style="top:{y - size * 0.62:.0f}px;font-size:{size}px;opacity:0">{lg}{esc(text)}</div>', top=True)
        self.fromto(f"#{tid}", t, 0.32, {"opacity": 0, "y": -34, "filter": "blur(8px)"}, {"opacity": 1, "y": 0, "filter": "blur(0px)"})
        self._title = tid
        if pill:
            icon, label = pill; pid = uid("pl")
            ic = f'<img src="{icon}" style="height:44px;margin-right:12px;vertical-align:-11px" alt="">' if icon else ""
            self.add(f'<div class="abs" style="left:0;top:{PILL_Y}px;width:{W}px;text-align:center"><div id="{pid}" class="pill" style="opacity:0">{ic}{esc(label)}</div></div>', top=True)
            self.fromto(f"#{pid}", t + 0.12, 0.35, {"opacity": 0, "scale": 0.7}, {"opacity": 1, "scale": 1}, "back.out(2)")
            sfx("pop", t + 0.12, 0.35)
            self._pill = pid
        return tid

    # ---------------------------------------------------------- cards (the 3D part)
    def card(self, inner, x, y, w, h, t, enter="rise", cls="crd", style="", id=None, z=0, sound=True):
        """A UI card in the 3D stage. enter: rise | tilt | right | left | drop | pop | none.
        Returns its id; put children in `inner` (positions are card-local)."""
        cid = id or uid("c")
        self.add(f'<div id="{cid}" class="{cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0;z-index:{z};{style}">{inner}</div>')
        E = {"rise": ({"opacity": 0, "y": 70, "scale": 0.92, "rotationX": 24}, {"opacity": 1, "y": 0, "scale": 1, "rotationX": 0}, 0.5, "power3.out"),
             "tilt": ({"opacity": 0, "x": -90, "y": 30, "scale": 0.88, "rotationY": -32, "rotationX": 14}, {"opacity": 1, "x": 0, "y": 0, "scale": 1, "rotationY": 0, "rotationX": 0}, 0.55, "power3.out"),
             "right": ({"opacity": 1, "x": 1150, "rotationY": -18}, {"x": 0, "rotationY": 0}, 0.45, "power3.out"),
             "left": ({"opacity": 1, "x": -1150, "rotationY": 18}, {"x": 0, "rotationY": 0}, 0.45, "power3.out"),
             "drop": ({"opacity": 0, "y": -60, "rotationX": -30}, {"opacity": 1, "y": 0, "rotationX": 0}, 0.45, "power3.out"),
             "pop": ({"opacity": 0, "scale": 0.55}, {"opacity": 1, "scale": 1}, 0.45, "back.out(1.7)"),
             "none": ({"opacity": 1}, {"opacity": 1}, 0.01, "none")}[enter]
        self.fromto(f"#{cid}", t, E[2], E[0], E[1], E[3])
        if sound and enter != "none": sfx({"right": "whoosh", "left": "whoosh", "tilt": "whoosh"}.get(enter, "pop"), t, 0.4)
        return cid

    def leave(self, sel, t, kind="left", dur=0.4):
        """Take a card (or a list) out: left | right | flip (rotateX away, up) | fade | down."""
        P = {"left": {"x": -1150, "rotationY": 18, "ease": "power3.in"}, "right": {"x": 1150, "rotationY": -18, "ease": "power3.in"},
             "flip": {"y": -260, "rotationX": 75, "opacity": 0, "scale": 0.8, "ease": "power2.in"},
             "fade": {"opacity": 0, "filter": "blur(8px)", "ease": "power1.in"}, "down": {"y": 260, "opacity": 0, "ease": "power2.in"}}[kind]
        p = dict(P); ease = p.pop("ease"); p.update(duration=dur, ease=ease)
        self.tl(f'tl.to({J(sel)}, {J(p)}, T({round(t, 3)}));')
        sfx("flip" if kind == "flip" else "whoosh", t, 0.4)

    def exit(self, kind="left", t=None, dur=0.4):
        """Leave the whole scene at t (default: its end): cards go `kind`, the title and pill fade up. The scene host
        runs `dur` past its end so the next scene (on top) can come in at the same time."""
        t = self.t1 if t is None else t
        self.tl(f'tl.to("#stage-{self.name} > .crd, #stage-{self.name} > .crdx", {J(dict({"left": {"x": -1150, "rotationY": 18}, "flip": {"y": -260, "rotationX": 75, "opacity": 0, "scale": 0.8}, "fade": {"opacity": 0}}[kind], duration=dur, ease="power3.in" if kind != "flip" else "power2.in"))}, T({round(t, 3)}));')
        self.tl(f'tl.to("#{self.name}-ov > *", {{ opacity: 0, y: -24, filter: "blur(8px)", duration: 0.2, ease: "power1.in" }}, T({round(t, 3)}));')
        sfx("flip" if kind == "flip" else "whoosh", t, 0.4)
        self.post = max(self.post, round(t + dur + 0.05 - self.t1, 3))

    # ---------------------------------------------------------- the cursor
    def cursor(self, path, click_at=()):
        """path = [(t, x, y), ...] frame pixels (the arrow tip); click_at = times of clicks (squash + click sound).
        The cursor appears at the first point and moves along eased segments."""
        cid = f"cur-{self.name}"
        if not self._cur:
            self.add(f'<div id="{cid}" class="cur">{CURSOR_SVG}</div>', top=True); self._cur = True
        t0, x0, y0 = path[0]
        self.tl(f'tl.set("#{cid}", {{ opacity: 1, x: {x0}, y: {y0} }}, TF({t0}));')
        for (ta, xa, ya), (tb, xb, yb) in zip(path, path[1:]):
            self.tl(f'tl.to("#{cid}", {{ x: {xb}, y: {yb}, duration: {round(tb - ta, 3)}, ease: "power2.inOut" }}, T({ta}));')
        for tc in click_at:
            self.tl(f'tl.to("#{cid}", {{ scale: 0.8, duration: 0.07, yoyo: true, repeat: 1, transformOrigin: "10% 5%" }}, T({tc}));')
            sfx("click", tc, 0.5)
        return cid

    # ---------------------------------------------------------- the mascot
    def mascot(self, keys, scale=1.0):
        """keys = [(t, x, y, prop), ...]: the mascot appears at the first key (pop), then hops to each next spot (an
        arc jump of 0.3 s that lands at t) and changes prop on landing. x, y = where its feet stand (frame pixels).
        prop: none | glasses | sunglasses | hardhat | magnifier | marker | question | siren | laptop | flag."""
        mid = f"m-{self.name}"; svg, w, h = mascot_svg(mid)
        foot = 20 * PX                                 # feet line inside the svg (bottom of the body's last row)
        self.add(f'<div id="{mid}" class="msc" style="left:{-w / 2:.0f}px;top:{-foot}px;width:{w}px;height:{h}px;opacity:0;transform-origin:50% {foot}px">'
                 f'<div id="{mid}-b" class="mscb">{svg}</div></div>', top=True)
        t, x, y, prop = keys[0]
        self.tl(f'tl.set("#{mid}", {{ x: {x}, y: {y}, scale: {scale} }}, TF({t}));')
        self.fromto(f"#{mid}", t, 0.35, {"opacity": 0, "scale": 0.2 * scale}, {"opacity": 1, "scale": scale}, "back.out(2.2)")
        sfx("boing", t, 0.35)
        cur = None
        def setprop(p, tt):
            nonlocal cur
            if cur: self.tl(f'tl.set("#{mid}-{cur}", {{ attr: {{ opacity: 0 }} }}, TF({tt}));')
            if p and p != "none": self.tl(f'tl.set("#{mid}-{p}", {{ attr: {{ opacity: 1 }} }}, TF({tt}));')
            cur = p if p != "none" else None
        setprop(prop, t)
        last_t = t
        for (tb, xb, yb, pb) in keys[1:]:
            ta = round(tb - 0.32, 3); top = min(y, yb) - 90
            self.tl(f'tl.to("#{mid}", {{ x: {xb}, duration: 0.32, ease: "none" }}, T({ta}));')
            self.tl(f'tl.to("#{mid}", {{ y: {top}, duration: 0.16, ease: "power2.out" }}, T({ta}));')
            self.tl(f'tl.to("#{mid}", {{ y: {yb}, duration: 0.16, ease: "power2.in" }}, T({ta + 0.16}));')
            self.tl(f'tl.fromTo("#{mid}-b", {{ scaleY: 0.78, scaleX: 1.16 }}, {{ scaleY: 1, scaleX: 1, duration: 0.25, ease: "back.out(3)", immediateRender: false }}, T({tb}));')
            sfx("boing", ta, 0.3)
            setprop(pb, tb)
            x, y = xb, yb
        # idle bob for the whole scene (finite repeats, no infinite loops)
        n = max(1, int((self.t1 + self.post - keys[0][0]) / 0.5))
        self.tl(f'tl.to("#{mid}-b", {{ y: -4, duration: 0.25, ease: "sine.inOut", yoyo: true, repeat: {n * 2 - 1} }}, T({keys[0][0] + 0.35}));')
        self._mascot = mid
        return mid

    def mascot_out(self, t):
        if self._mascot:
            self.to(f"#{self._mascot}", t, 0.25, "back.in(2)", scale=0, opacity=0)

    # ---------------------------------------------------------- write
    def write(self):
        dur = round(self.t1 + self.post - self.t0, 3)
        doc = f'''<template>
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "JAK", sans-serif; -webkit-font-smoothing: antialiased; color: #fff; }}
{CSS}
  </style>
  <div id="root" data-composition-id="{self.name}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
    <div id="stage-{self.name}" class="stage">
{chr(10).join("      " + h for h in self.html)}
    </div>
    <div id="{self.name}-ov" class="ov">
{chr(10).join("      " + h for h in self.top)}
    </div>
  </div>
  <script>
    (function () {{
      const S0 = {self.t0};
      const T = (t) => Math.max(0, +(t - S0).toFixed(3));
      const TF = (t) => Math.max(0.034, T(t));   // a tween on a scene's very first frame is skipped by the renderer's seek
      const tl = gsap.timeline({{ paused: true }});
{LIBJS}
{chr(10).join("      " + j for j in self.js)}
      tl.set({{}}, {{}}, {dur});
      window.__timelines["{self.name}"] = tl;
    }})();
  </script>
</template>
'''
        # the title and pill belong to the overlay (so exit() can fade them separately from the cards)
        open(os.path.join(C, self.name + ".html"), "w", encoding="utf-8").write(doc)


FONTS = '''    @font-face { font-family: "JAK"; src: url("assets/fonts/PlusJakartaSans.ttf") format("truetype"); font-weight: 200 800; }
    @font-face { font-family: "IT"; src: url("assets/fonts/InterTight.ttf") format("truetype"); font-weight: 100 900; }
    @font-face { font-family: "KS"; src: url("assets/fonts/KaushanScript-Regular.ttf") format("truetype"); }'''

CSS = f'''    .abs {{ position: absolute; }}
    .stage {{ position: absolute; inset: 0; perspective: 1500px; perspective-origin: 50% 30%; }}
    .ov {{ position: absolute; inset: 0; }}
    .ttl {{ position: absolute; left: 0; width: {W}px; text-align: center; font-family: "IT", sans-serif; font-weight: 750; letter-spacing: -0.025em; line-height: 1.24; white-space: nowrap; color: #fff; }}
    .pill {{ display: inline-block; background: #fff; color: #111; border-radius: 22px; padding: 12px 30px 12px 22px; font-weight: 800; font-size: 38px; letter-spacing: -0.01em; box-shadow: 0 10px 30px rgba(0,0,0,.4); }}
    .crd, .crdx {{ position: absolute; transform-style: preserve-3d; }}
    .crd {{ background: #fff; border-radius: 22px; box-shadow: 0 26px 50px rgba(0,0,0,.5), 0 2px 0 rgba(255,255,255,.6) inset; color: {NAVY}; overflow: hidden; }}
    .crd.dark {{ background: #262321; border: 2px solid #3a3531; color: #fff; }}
    .crd.navy {{ background: linear-gradient(135deg, #10306e, #0a1f4d); color: #fff; }}
    .crd.clear {{ background: transparent; box-shadow: none; overflow: visible; }}
    .cur {{ position: absolute; left: 0; top: 0; width: 50px; height: 50px; opacity: 0; z-index: 80; filter: drop-shadow(0 3px 4px rgba(0,0,0,.45)); }}
    .msc {{ position: absolute; left: 0; top: 0; z-index: 70; filter: drop-shadow(0 6px 6px rgba(0,0,0,.45)); }}
    .mscb {{ transform-origin: 50% 100%; }}
    .ui {{ font-family: "JAK", sans-serif; }}
    .b {{ font-weight: 800; }}
    .sb {{ font-weight: 650; }}
    .m {{ color: {MUTED}; }}
    .mono {{ font-family: "JetBrains Mono", monospace; }}
    .chk {{ position: absolute; width: 44px; height: 44px; border-radius: 50%; background: {GREEN}; opacity: 0; }}
    .chk::after {{ content: ""; position: absolute; left: 15px; top: 8px; width: 11px; height: 21px; border: solid #fff; border-width: 0 5px 5px 0; transform: rotate(45deg); }}
    .dash {{ position: absolute; width: 44px; height: 44px; border-radius: 50%; background: #ffe1e1; opacity: 0; }}
    .dash::after {{ content: ""; position: absolute; left: 11px; top: 19px; width: 22px; height: 6px; border-radius: 3px; background: {RED}; }}
    .bar {{ position: absolute; border-radius: 6px; transform-origin: 0 50%; }}
    .hl {{ position: absolute; background: {YELLOW}; transform-origin: 0 50%; border-radius: 4px; }}
    .tag {{ position: absolute; background: {YELLOW}; color: #111; border-radius: 10px; padding: 4px 22px 6px; white-space: nowrap; opacity: 0; box-shadow: 0 10px 24px rgba(0,0,0,.35); }}
    .tag.script {{ font-family: "KS", cursive; }}
    .tag.bold {{ font-weight: 800; }}
    .sel {{ position: absolute; border: 3px solid #2f6fe4; opacity: 0; }}
    .sel i {{ position: absolute; width: 16px; height: 16px; background: #fff; border: 3px solid #2f6fe4; border-radius: 50%; margin: -9px 0 0 -9px; }}
    .ln {{ position: absolute; background: {ACCENT}; }}'''

LIBJS = '''      const typeText = (sel, text, t0, cps) => {
        const el = document.querySelector(sel); if (!el) return;
        const n = text.length, d = n / cps; const o = { k: 0 };
        tl.fromTo(o, { k: 0 }, { k: n, duration: d, ease: "none", immediateRender: false, onUpdate: () => { el.textContent = text.slice(0, Math.round(o.k)); } }, TF(t0));
      };
      const countTo = (sel, a, b, t0, d, pre, suf, dec) => {
        const el = document.querySelector(sel); if (!el) return; const o = { v: a };
        tl.fromTo(o, { v: a }, { v: b, duration: d, ease: "power2.out", immediateRender: false, onUpdate: () => { el.textContent = pre + o.v.toFixed(dec) + suf; } }, TF(t0));
      };'''

CURSOR_SVG = ('<svg viewBox="0 0 24 24" width="50" height="50"><path d="M5 2.5 L5 19.5 L9.3 15.6 L12.2 22 L15.1 20.7 L12.3 14.4 L18.2 14.2 Z" '
              'fill="#0b0b0b" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>')


# ============================================================== small reusable pieces (card-local HTML + timing)
def type_into(s, sel, text, t, cps=22, sound=True):
    """Type text into an element (its markup should be empty) at cps characters per second."""
    s.tl(f'typeText({J(sel)}, {J(text)}, {t}, {cps});')
    if sound: sfx("type", t, 0.3, round(len(text) / cps, 2))
    return t + len(text) / cps


def check(s, sel, t, kind="chk"):
    """Pop a green check (or red dash) placed with <div id=... class="chk|dash">."""
    s.fromto(sel, t, 0.35, {"opacity": 0, "scale": 0.2}, {"opacity": 1, "scale": 1}, "back.out(3)")
    sfx("tick", t, 0.4)


def grow(s, sel, t, dur=0.55):
    s.tl(f'tl.set({J(sel)}, {{ scaleX: 0 }}, 0);')
    s.to(sel, t, dur, "power3.out", scaleX=1)


def highlight(s, sel, t, dur=0.45):
    """Sweep a yellow highlighter (an element with class hl) left to right."""
    s.tl(f'tl.set({J(sel)}, {{ scaleX: 0 }}, 0);')
    s.to(sel, t, dur, "power2.inOut", scaleX=1)
    sfx("marker", t, 0.35)


def tag(s, text, x, y, t, size=46, kind="script", rot=-3, cps=16, typed=True, top=True, anchor="center"):
    """A yellow tag/sticker at frame (x, y) (centre). kind=script types its text in letter by letter (Kaushan);
    kind=bold pops in heavy caps. Returns its id."""
    tid = uid("tg")
    left = f"left:{x}px;transform:translateX(-50%)" if anchor == "center" else f"left:{x}px"
    s.add(f'<div class="abs" style="{left};top:{y - size * 0.75:.0f}px;rotate:{rot}deg"><div id="{tid}" class="tag {kind}" style="position:relative;font-size:{size}px">'
          f'<span id="{tid}-t">{"" if (typed and kind == "script") else esc(text)}</span></div></div>', top=top)
    s.fromto(f"#{tid}", t, 0.35, {"opacity": 0, "scale": 0.5}, {"opacity": 1, "scale": 1}, "back.out(2.4)")
    sfx("pop", t, 0.45)
    if typed and kind == "script":
        s.tl(f'typeText("#{tid}-t", {J(text)}, {t + 0.1}, {cps});')
        sfx("type", t + 0.1, 0.25, round(len(text) / cps, 2))
    return tid


def sel_box(s, x, y, w, h, t):
    """A blue selection box with 8 handles drawn around a frame-pixel rect at t (overlay)."""
    sid = uid("sb")
    hs = "".join(f'<i style="left:{a}px;top:{b}px"></i>' for a, b in [(0, 0), (w / 2, 0), (w, 0), (0, h / 2), (w, h / 2), (0, h), (w / 2, h), (w, h)])
    s.add(f'<div id="{sid}" class="sel" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{hs}</div>', top=True)
    s.fromto(f"#{sid}", t, 0.25, {"opacity": 0, "scale": 1.06}, {"opacity": 1, "scale": 1}, "power2.out")
    sfx("click", t, 0.35)
    return sid


def connector(s, x_top, y_top, xs, y_bot, t, w=5):
    """An accent tree line: down from (x_top, y_top) to a bar, across to every x in xs, and down to y_bot (frame px)."""
    mid_y = (y_top + y_bot) / 2; L, R = min(xs), max(xs)
    ids = []
    for (x, y, ww, hh, org) in [(x_top - w / 2, y_top, w, mid_y - y_top, "50% 0"), (L, mid_y - w / 2, R - L, w, "50% 50%")] + \
                                [(xx - w / 2, mid_y, w, y_bot - mid_y, "50% 0") for xx in xs]:
        i = uid("ln"); ids.append(i)
        s.add(f'<div id="{i}" class="ln" style="left:{x:.0f}px;top:{y:.0f}px;width:{ww:.0f}px;height:{hh:.0f}px;transform-origin:{org};opacity:0"></div>')
    s.fromto(f"#{ids[0]}", t, 0.18, {"opacity": 1, "scaleY": 0}, {"scaleY": 1}, "none")
    s.fromto(f"#{ids[1]}", t + 0.16, 0.2, {"opacity": 1, "scaleX": 0}, {"scaleX": 1}, "power1.out")
    for i in ids[2:]: s.fromto(f"#{i}", t + 0.34, 0.16, {"opacity": 1, "scaleY": 0}, {"scaleY": 1}, "none")
    sfx("draw", t, 0.35)
    return ids


# ============================================================== captions (hard-swapped chunks on a dark pill)
def _clean(w):
    return re.sub(r"[.,;:!?]+$", "", w) if not re.search(r"\d[.,]\d+$", w) else w


def captions(fix=None, breaks=(), joins=(), hide=(), max_words=3, max_w=760, size=54):
    """Caption every spoken word in 1-3 word chunks on the dark pill, swapped as hard cuts.
    fix = {word index: "Spelling"} ("" drops the word; "%" is glued to the number before it).
    breaks = indices that must START a chunk; joins = indices that must stay with the previous word;
    hide = [(t0, t1)] spans with no captions (the CTA keyword). Chunks never cross a sentence end or a layout change."""
    fix = fix or {}
    words = []
    for i, w in enumerate(WORDS):
        txt = fix.get(i, _clean(w["w"]))
        if txt == "": continue
        if any(a <= w["s"] < b for a, b in hide): continue
        words.append(dict(i=i, raw=w["w"], w=txt, s=max(0.0, round(w["s"] - 0.04, 3))))
    def layout_at(t):
        for sc in SCENES:
            if sc.t0 <= t < sc.t1: return sc.layout
        return "split"
    groups, cur = [], []
    for w in words:
        new = False
        if w["w"] == "%" and cur: cur[-1]["w"] += "%"; continue
        if cur:
            prev = cur[-1]
            if w["i"] in breaks: new = True
            elif w["i"] in joins: new = False
            elif re.search(r"[.,!?;:]$", prev["raw"]): new = True
            elif layout_at(w["s"]) != layout_at(cur[0]["s"]): new = True
            elif len(cur) >= max_words: new = True
            elif w["s"] - prev["s"] > 0.85: new = True
            elif tw(" ".join(x["w"] for x in cur + [w]), size, 650) > max_w: new = True
        if new: groups.append(cur); cur = []
        cur.append(w)
    if cur: groups.append(cur)
    for gi, g in enumerate(groups):
        t0 = g[0]["s"]; t1 = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else g[-1]["s"] + 1.0
        for a, b in hide:
            if t0 < a < t1: t1 = a
        CAPS.append(dict(t0=t0, t1=round(t1, 3), text=" ".join(x["w"] for x in g), layout=layout_at(t0)))
    return groups


def _caps_comp(size=54):
    if not CAPS: return False
    html, js = [], []
    for gi, g in enumerate(CAPS):
        y = CAP_Y[g["layout"]]
        html.append(f'<div id="cg{gi}" class="cg" style="top:{y - size * 0.82:.0f}px;opacity:0"><span class="cp" style="font-size:{size}px">{esc(g["text"])}</span></div>')
        js.append(f'tl.set("#cg{gi}", {{ opacity: 1 }}, {g["t0"]}); tl.set("#cg{gi}", {{ opacity: 0 }}, {g["t1"]});')
    doc = f'''<template>
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "JAK", sans-serif; -webkit-font-smoothing: antialiased; }}
    .cg {{ position: absolute; left: 0; width: {W}px; text-align: center; }}
    .cp {{ display: inline-block; font-weight: 650; color: #fff; letter-spacing: -0.01em; line-height: 1.25; background: rgba(40,40,40,.92);
           border-radius: 16px; padding: 4px 24px 8px; white-space: nowrap; box-shadow: 0 6px 18px rgba(0,0,0,.25); }}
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


# ============================================================== the CTA (full layout)
def cta(s, word, keys, y=1240, size=96, word_at=None):
    """The close-up CTA: a white brush-script `word` ("Comment") over a yellow box that holds each keyword in turn.
    keys = [(t, "READ"), (t, "MERGE"), ...]: the box pops at the first time and swaps its text on the next ones."""
    t0 = keys[0][0] if word_at is None else word_at + 0.12; wid = uid("cw")
    s.add(f'<div class="abs" style="left:0;top:{y - size}px;width:{W}px;text-align:center"><span id="{wid}" class="ctaw" style="font-size:{size}px;opacity:0">{esc(word)}</span></div>', top=True)
    s.fromto(f"#{wid}", t0 - 0.12, 0.35, {"opacity": 0, "y": 30, "scale": 0.8}, {"opacity": 1, "y": 0, "scale": 1}, "back.out(2)")
    bw = max(tw(f"“{k}”", 92, 800) for _, k in keys) + 70
    for j, (t, k) in enumerate(keys):
        kid = uid("ck")
        s.add(f'<div class="abs" style="left:{(W - bw) / 2:.0f}px;top:{y + 18}px;width:{bw:.0f}px"><div id="{kid}" class="ctak" style="opacity:0">“{esc(k)}”</div></div>', top=True)
        s.fromto(f"#{kid}", t, 0.4, {"opacity": 0, "scale": 0.4, "rotation": -6}, {"opacity": 1, "scale": 1, "rotation": 0}, "back.out(2.2)")
        sfx("cta", t, 0.6)
        if j + 1 < len(keys): s.set(f"#{kid}", keys[j + 1][0], opacity=0)
    return wid


CSS += '''
    .ctaw { display: inline-block; font-family: "KS", cursive; color: #fff; text-shadow: 0 6px 18px rgba(0,0,0,.45); }
    .ctak { background: #f7d64a; color: #111; border-radius: 16px; text-align: center; font-weight: 800; font-size: 92px; letter-spacing: -0.02em; line-height: 1.3; box-shadow: 0 14px 34px rgba(0,0,0,.35); }'''


# ============================================================== sound
def sfx(name, t, vol=0.5, dur=None):
    SFX.append((round(max(0, t), 3), name, vol, dur))


# ============================================================== root: world, presenter layers, hosts, audio
def build(music="assets/music/music.wav", music_vol=0.32, voice="assets/voice/voice.wav", sfx_gain=1.0):
    for s in SCENES: s.write()
    has_caps = _caps_comp()
    F = FACE; vlen = min(F["vlen"] or DUR, DUR)
    k = F["card_scale"]; vw, vh = F["sw"] * k, F["sh"] * k
    fx = 540 - F["cx"] * k; fy = FC_EYE - F["eye_y"] * k
    il, ir, it = FC_X0 - fx, vw - (FC_X1 - fx), FC_TOP - fy
    cut = os.path.exists(os.path.join(OUT, F["cutout"]))
    kc = F["close_scale"]; cw_, ch_ = F["sw"] * kc, F["sh"] * kc
    cx = 540 - F["cx"] * kc; cy = H * F["close_eye"] - F["eye_y"] * kc
    vid = lambda i, src, st, tr: f'<video id="{i}" class="clip" src="{src}" data-start="0" data-duration="{vlen}" data-track-index="{tr}" muted playsinline style="{st}"></video>'
    layers = f'''      <div id="wsplit" class="layer" style="opacity:0">
        <div class="layer" style="background:url(assets/img/world.png) 0 0 / {W}px {H}px no-repeat"></div>
        <img id="burst" src="assets/img/burst.png" alt="" style="position:absolute;left:{540 - 450}px;top:{560 - 450}px;width:900px;height:900px;opacity:.13">
        {vid("vcard", F["src"], f"position:absolute;left:{fx:.1f}px;top:{fy:.1f}px;width:{vw:.1f}px;height:{vh:.1f}px;clip-path:inset({it:.1f}px {ir:.1f}px 0px {il:.1f}px round {FC_R}px {FC_R}px 0 0)", 3)}
        <div class="rim" style="left:{FC_X0}px;top:{FC_TOP}px;width:{FC_X1 - FC_X0}px;height:{H - FC_TOP + 60}px"></div>
        {vid("vcut", F["cutout"], f"position:absolute;left:{fx:.1f}px;top:{fy:.1f}px;width:{vw:.1f}px;height:{vh:.1f}px;clip-path:inset(0px {ir + 3:.1f}px {vh - it - 60:.1f}px {il + 3:.1f}px)", 5) if cut else ""}
      </div>
      <div id="wfull" class="layer" style="opacity:0">{vid("vclose", F["src"], f"position:absolute;left:{cx:.1f}px;top:{cy:.1f}px;width:{cw_:.1f}px;height:{ch_:.1f}px", 4)}</div>'''
    js = [f'tl.to("#burst", {{ rotation: {DUR * 4:.0f}, duration: {DUR}, ease: "none" }}, 0);']
    for s in SCENES:
        on = "#wsplit" if s.layout == "split" else "#wfull"
        js.append(f'tl.set(["#wsplit", "#wfull"], {{ opacity: 0 }}, {s.t0}); tl.set("{on}", {{ opacity: 1 }}, {s.t0});')
    hosts = "\n".join(f'      <div id="h-{s.name}" class="host" data-composition-id="{s.name}" data-composition-src="compositions/{s.name}.html" data-start="{s.t0}" '
                      f'data-duration="{round(min(s.t1 + s.post, DUR) - s.t0, 3)}" data-track-index="{10 + i}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{10 + i}"></div>'
                      for i, s in enumerate(SCENES))
    if has_caps:
        hosts += f'\n      <div id="h-caps" class="host" data-composition-id="caps" data-composition-src="compositions/caps.html" data-start="0" data-duration="{DUR}" data-track-index="40" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:60"></div>'
    import wave as _wave
    lens = {}
    for (_, n, _, _) in SFX:
        if n not in lens:
            with _wave.open(os.path.join(OUT, "assets", "sfx", n + ".wav")) as wf: lens[n] = wf.getnframes() / wf.getframerate()
    SFX[:] = sorted({(t, n): (t, n, v, d) for (t, n, v, d) in SFX}.values())
    audio = "\n".join(f'      <audio id="sfx{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{round(min(d or lens[n], lens[n], DUR - t - 0.01), 3)}" data-track-index="{60 + i % 12}" data-volume="{round(v * sfx_gain, 3)}"></audio>'
                      for i, (t, n, v, d) in enumerate(SFX) if t < DUR - 0.05)
    with _wave.open(os.path.join(OUT, voice)) as wf: vl = round(min(DUR, wf.getnframes() / wf.getframerate()), 3)
    vtrack = f'      <audio id="voice" class="clip" src="{voice}" data-start="0" data-duration="{vl}" data-track-index="50" data-volume="1" data-timeline-role="voice"></audio>'
    mtrack = ""
    if music and os.path.exists(os.path.join(OUT, music)):
        mtrack = f'      <audio id="music" class="clip" src="{music}" data-start="0" data-duration="{DUR}" data-track-index="51" data-volume="{music_vol}" data-timeline-role="music"></audio>'
    index = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: {BG}; }}
      .host {{ position: absolute; inset: 0; }}
      .layer {{ position: absolute; inset: 0; overflow: hidden; }}
      .rim {{ position: absolute; border-radius: {FC_R}px {FC_R}px 0 0; border: 3px solid rgba(255,255,255,.55); border-bottom: none; }}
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
    print(f"scenes: {len(SCENES)}  caption chunks: {len(CAPS)}  sfx: {len(SFX)}  cuts: {','.join(str(c) for c in cuts)}")
