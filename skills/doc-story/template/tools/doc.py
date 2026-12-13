"""Doc Story engine: a faceless documentary Short (9:16) told in photoreal "worlds".

Every shot is one image plate (a real photo or a Seedream render) with a camera that never stops, plus composited
layers: people cut out of real photos with a pulsing red glow behind their heads, heavy condensed italic gradient
titles, years that rise or roll, paper stickers, a red year tag, documents with a highlighter, logos. Worlds are
joined by the reference's transitions: zoom-blur cut, push-up, disc wipe, whip pan, tilt-roll, push-left, glitch
flash, red flash, smear-out and burn-hole. The grain, halftone and vignette are added after the render (finish.py).

A build script (tools/build.py) does:
    import doc as D
    D.setup(".", dur=43.2)
    s = D.Scene("hook", 0.0, 2.75)
    s.plate("assets/img/tower.jpg", y=-900)
    s.cam([(0.0, 1.25, 0, 700), (0.35, 1.08, 0, 0, "power3.out"), (2.75, 1.0, 0, 0)])
    s.banner(["THE BIGGEST", "PHONE COMPANY"], [0.9, 1.2])
    ...
    D.whip(s1, s2, 17.6, "left")        # transitions join two scenes at a time
    D.build(music="assets/music/music.wav")

Every time is absolute seconds of the final video. Coordinates are 1080 x 1920 frame pixels.
Read template/EDITING_GUIDELINES.md before building.
"""
import os, json, math, wave, html as _html

OUT = "."; C = "compositions"; W, H = 1080, 1920; DUR = 30.0
SCENES = []; SFX = []
RED = "#e0121b"; GOLD = "linear-gradient(180deg,#fff27a 0%,#ffd21f 45%,#f39a12 100%)"
SILVER = "linear-gradient(180deg,#ffffff 0%,#f2f2f2 50%,#b9b9b9 100%)"
REDG = "linear-gradient(180deg,#ff6a4a 0%,#ff2b20 50%,#b3100f 100%)"
BLUEG = "linear-gradient(180deg,#5d8cff 0%,#2f6bff 55%,#1d47c9 100%)"
FILLS = {"white": SILVER, "gold": GOLD, "red": REDG, "blue": BLUEG}
_uid = [0]


def uid(p="e"):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


def esc(s): return _html.escape(str(s), quote=True)


def setup(out, dur):
    global OUT, C, DUR
    OUT = out; C = os.path.join(out, "compositions"); os.makedirs(C, exist_ok=True)
    SCENES.clear(); SFX.clear(); _uid[0] = 0; DUR = round(float(dur), 3)


def sfx(name, t, vol=0.6, dur=None):
    SFX.append((round(max(0.0, t), 3), name, vol, dur))


def J(d): return json.dumps(d)


class Scene:
    """One world. t0..t1 is when it owns the screen; pre/post extend it for transitions (set by the joiners)."""

    def __init__(self, name, t0, t1, bg="#000"):
        self.name, self.t0, self.t1, self.bg = name, round(t0, 3), round(t1, 3), bg
        self.pre = 0.0; self.post = 0.0
        self.cam_html = []; self.top_html = []; self.js = []
        SCENES.append(self)

    # ---------------------------------------------------------------- basics
    @property
    def s0(self): return round(self.t0 - self.pre, 3)

    def add(self, h, top=False): (self.top_html if top else self.cam_html).append(h)

    def tl(self, js): self.js.append(js)

    def T(self, t): return f"T({round(t, 3)})"

    def _s(self, sel):
        return {".tr": f"#{self.name}-tr", ".cam": f"#{self.name}-cam"}.get(sel, sel)

    def to(self, sel, t, dur, ease="power2.out", **props):
        sel = self._s(sel); props.update(duration=dur, ease=ease)
        self.tl(f'tl.to({J(sel)}, {J(props)}, {self.T(t)});')

    def fromto(self, sel, t, dur, frm, to, ease="power2.out"):
        sel = self._s(sel); to = dict(to, duration=dur, ease=ease, immediateRender=False)
        self.tl(f'tl.fromTo({J(sel)}, {J(frm)}, {J(to)}, {self.T(t)});')

    def set(self, sel, t, **props):
        sel = self._s(sel)
        self.tl(f'tl.set({J(sel)}, {J(props)}, {self.T(t)});')

    # ---------------------------------------------------------------- camera + plates
    def plate(self, src, y=0, x=0, w=W, h=None, id=None, cls=""):
        """A full-width image plate inside the camera. Tall plates (9:21) sit at y < 0 for tilts."""
        id = id or uid("pl")
        hs = f"height:{h}px;object-fit:cover;" if h else ""
        self.add(f'<img id="{id}" class="abs {cls}" src="{src}" style="left:{x}px;top:{y}px;width:{w}px;{hs}">')
        return "#" + id

    def color(self, css, id=None, top=False, opacity=1):
        id = id or uid("bg")
        self.add(f'<div id="{id}" class="abs full" style="background:{css};opacity:{opacity}"></div>', top)
        return "#" + id

    def cam(self, keys):
        """keys: [(t, scale, x, y[, ease]), ...] for the camera (x/y move the world, + = right/down).
        The first key is set, the rest tween from the previous key."""
        t, s, x, y = keys[0][:4]
        self.set(".cam", t, scale=s, x=x, y=y)
        for (pt, *_), k in zip(keys, keys[1:]):
            t, s, x, y = k[:4]; ease = k[4] if len(k) > 4 else "sine.inOut"
            self.to(".cam", pt, round(t - pt, 3), ease, scale=s, x=x, y=y)

    # ---------------------------------------------------------------- layers
    def img(self, src, x, y, w, rot=0, top=False, id=None, z=None, cls="", style="", opacity=1):
        id = id or uid("im")
        zs = f"z-index:{z};" if z is not None else ""
        self.add(f'<img id="{id}" class="abs {cls}" src="{src}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);opacity:{opacity};{zs}{style}">', top)
        return "#" + id

    def glow(self, cx, cy, r, t, top=False, pulse=True):
        """The red radial glow that pops behind a person's head on their mention."""
        id = uid("gl")
        self.add(f'<div id="{id}" class="abs glow" style="left:{cx - r}px;top:{cy - r}px;width:{2 * r}px;height:{2 * r}px;opacity:0"></div>', top)
        self.fromto("#" + id, t, 0.35, {"opacity": 0, "scale": 0.4}, {"opacity": 1, "scale": 1}, "back.out(2)")
        if pulse:
            self.to("#" + id, t + 0.4, 0.5, "sine.inOut", scale=1.12, opacity=0.75)
            self.to("#" + id, t + 0.9, 0.6, "sine.inOut", scale=1.0, opacity=0.9)
        return "#" + id

    def person(self, src, x, y, w, t_in, side="left", t_out=None, glow=None, top=False, dist=700, flip=False, z=5):
        """A cut-out person. side: left | right | bottom (where they enter from). glow=(head_cx, head_cy, r, t):
        frame coordinates of the head and when the glow pops. Enters with motion blur in 0.45 s."""
        gsel = self.glow(*glow, top=top) if glow else None
        id = uid("pp")
        fl = "scaleX(-1)" if flip else "none"
        self.add(f'<div id="{id}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;z-index:{z};opacity:0"><img src="{src}" style="width:100%;display:block;transform:{fl}"></div>', top)
        dx, dy = {"left": (-dist, 0), "right": (dist, 0), "bottom": (0, dist)}[side]
        self.fromto("#" + id, t_in, 0.5, {"x": dx, "y": dy, "opacity": 1, "filter": "blur(14px)"}, {"x": 0, "y": 0, "filter": "blur(0px)"}, "power3.out")
        self.to("#" + id, t_in + 0.5, 3.0, "sine.inOut", scale=1.025)
        if t_out:
            self.to("#" + id, t_out, 0.4, "power2.in", x=dx, y=dy, filter="blur(12px)")
            if gsel: self.to(gsel, t_out, 0.3, "power2.in", opacity=0, scale=0.5)
        return "#" + id

    def birds(self, t0, t1, n=14, y0=180, y1=700, seed=3):
        """Small black birds crossing the sky, drifting left->right with a flap."""
        import random
        rnd = random.Random(seed)
        for i in range(n):
            id = uid("bd"); x = rnd.uniform(-100, 1000); y = rnd.uniform(y0, y1); s = rnd.uniform(0.5, 1.1)
            self.add(f'<svg id="{id}" class="abs bird" viewBox="0 0 40 20" style="left:{x:.0f}px;top:{y:.0f}px;width:{34 * s:.0f}px"><path d="M0 8 Q10 0 20 9 Q30 0 40 8 Q30 5 20 14 Q10 5 0 8Z" fill="#1b1b1b"/></svg>', True)
            self.fromto("#" + id, t0, t1 - t0, {"x": 0, "y": 0, "rotation": rnd.uniform(-8, 8)}, {"x": rnd.uniform(160, 340), "y": rnd.uniform(-60, 20)}, "none")
            self.tl(f'tl.to("#{id}", {{ scaleY: 0.35, duration: 0.14, repeat: {int((t1 - t0) / 0.28)}, yoyo: true, ease: "sine.inOut" }}, {self.T(t0 + rnd.uniform(0, 0.2))});')

    # ---------------------------------------------------------------- type
    def display(self, parts, x, y, size=150, t=0.0, mode="pop", align="center", skew=-9, stagger=None, id=None, top=True, track=0.0):
        """Heavy condensed italic gradient title. parts: [(text, fill), ...] with fill white|gold|red|blue, each part
        one word or phrase; use "\\n" as a part for a line break. mode: pop (words scale in one by one at t or at the
        times in stagger) | wipe (left->right blurred wipe over 0.8 s from t)."""
        id = id or uid("ds")
        spans = []; k = 0; times = []
        for txt, fill in parts:
            if txt == "\n": spans.append("<br>"); continue
            sid = f"{id}w{k}"; k += 1
            hide = "opacity:0;" if mode == "pop" else ""
            spans.append(f'<span id="{sid}" class="dw" style="{hide}background-image:{FILLS[fill]}">{esc(txt)}</span>')
        ax = {"center": "translateX(-50%)", "left": "none", "right": "translateX(-100%)"}[align]
        clip = "clip-path:inset(0% 100% 0% 0%);" if mode != "pop" else ""
        self.add(f'<div id="{id}" class="abs disp" style="{clip}left:{x}px;top:{y}px;font-size:{size}px;letter-spacing:{track}em;text-align:{align};transform:{ax}">'
                 f'<div class="sk" style="transform:skewX({skew}deg)">{" ".join(spans)}</div></div>', top)
        if mode == "pop":
            ts = stagger or [t + 0.12 * i for i in range(k)]
            for i in range(k):
                self.fromto(f"#{id}w{i}", ts[i], 0.32, {"opacity": 0, "scale": 1.6, "filter": "blur(10px)"}, {"opacity": 1, "scale": 1, "filter": "blur(0px)"}, "back.out(1.6)")
        else:
            self.fromto(f"#{id}", t, 0.8, {"clipPath": "inset(0% 100% 0% 0%)", "filter": "blur(12px)"}, {"clipPath": "inset(0% 0% 0% 0%)", "filter": "blur(0px)"}, "power2.out")
        return "#" + id

    def smear_out(self, sel, t, dur=0.35):
        """Text smears off to the left: stretches, blurs and fades (the title exit)."""
        self.to(sel, t, dur, "power2.in", x=-520, scaleX=2.6, opacity=0, filter="blur(18px)")

    def banner(self, lines, times, x=540, y=300, size=78, rotY=-14, rotZ=-4):
        """The title banner: line 1 = gold text on a dark glossy bar, line 2 = dark text on a gold bar. Both swing in
        from the top-right in 3D at their times, then the banner settles and drifts."""
        id = uid("bn"); rows = []
        for i, txt in enumerate(lines):
            cls = "bnd" if i % 2 == 0 else "bng"
            rows.append(f'<div id="{id}r{i}" class="bnrow {cls}" style="opacity:0;font-size:{size if i == 0 else size * 0.86:.0f}px"><span>{esc(txt)}</span></div>')
        self.add(f'<div id="{id}" class="abs bnw" style="left:{x}px;top:{y}px"><div class="bn3" style="transform:perspective(900px) rotateY({rotY}deg) rotateZ({rotZ}deg)">{"".join(rows)}</div></div>', True)
        for i, t in enumerate(times):
            self.fromto(f"#{id}r{i}", t, 0.45, {"opacity": 0, "x": 520, "y": -160, "rotation": 14, "filter": "blur(10px)"}, {"opacity": 1, "x": 0, "y": 0, "rotation": 0, "filter": "blur(0px)"}, "power3.out")
        self.to("#" + id, times[0] + 0.5, 2.5, "sine.inOut", scale=0.88, y=-20)
        return "#" + id

    def year(self, text, y, t, mode="rise", size=150, color="#121212", x=540, exit=None, glitch=None):
        """A year/number. mode: rise (comes up from the bottom of the frame to y over 0.8 s, then keeps drifting up)
        | roll (each digit rolls up out of a slot with vertical blur, staggered 0.07 s). exit=(t, "recede") drifts
        up and shrinks into the distance. glitch=t: 2 teal frames with red text, 1 black inverted frame."""
        id = uid("yr")
        if mode == "roll":
            digs = "".join(f'<span class="slot"><span id="{id}d{i}" class="dg" style="opacity:0">{esc(c)}</span></span>' for i, c in enumerate(text))
            self.add(f'<div id="{id}" class="abs yr" style="left:{x}px;top:{y}px;font-size:{size}px;color:{color}">{digs}</div>', True)
            for i in range(len(text)):
                self.fromto(f"#{id}d{i}", t + 0.07 * i, 0.42, {"yPercent": 110, "opacity": 1, "filter": "blur(8px)"}, {"yPercent": 0, "filter": "blur(0px)"}, "power3.out")
        else:
            self.add(f'<div id="{id}" class="abs yr" style="opacity:0;left:{x}px;top:{y}px;font-size:{size}px;color:{color}">{esc(text)}</div>', True)
            self.fromto("#" + id, t, 0.8, {"y": 1920 - y, "opacity": 1, "filter": "blur(6px)"}, {"y": 0, "filter": "blur(0px)"}, "power3.out")
            self.to("#" + id, t + 0.8, 2.0, "sine.inOut", y=-90)
        if exit:
            self.to("#" + id, exit[0], 0.8, "power2.in", y=-160, scale=0.35, opacity=0)
        if glitch:
            g1 = uid("gt"); g2 = uid("gk")
            self.add(f'<div id="{g1}" class="abs full gl1" style="opacity:0"><div class="abs yr" style="left:{x}px;top:{y - 40}px;font-size:{size}px;color:#d0182a">{esc(text)}</div></div>'
                     f'<div id="{g2}" class="abs full gl2" style="opacity:0"><div class="abs yr" style="left:{x}px;top:{y - 50}px;font-size:{size}px;color:#f2f2f2">{esc(text)}</div></div>', True)
            self.set("#" + g1, glitch, opacity=1); self.set("#" + g1, glitch + 0.067, opacity=0)
            self.set("#" + g2, glitch + 0.067, opacity=1); self.set("#" + g2, glitch + 0.1, opacity=0)
            sfx("glitch", glitch, 0.5)
        return "#" + id

    def sticker(self, text, x, y, t, rot=-3, kind="white", size=40, top=True):
        """White paper sticker (feature labels) or a brand sticker (kind=blue/red: white text on colour)."""
        id = uid("st")
        self.add(f'<div id="{id}" class="abs stk {kind}" style="left:{x}px;top:{y}px;font-size:{size}px;transform:rotate({rot}deg);opacity:0">{esc(text)}</div>', top)
        self.fromto("#" + id, t, 0.3, {"opacity": 0, "scale": 1.5, "rotation": rot - 10}, {"opacity": 1, "scale": 1, "rotation": rot}, "back.out(2.2)")
        sfx("tick", t, 0.45)
        return "#" + id

    def tag(self, text, x, y, t, size=96, top=True):
        """The red bevelled tag ("2014", "Lumia 800"), centred on x."""
        id = uid("tg")
        self.add(f'<div id="{id}" class="abs rtag" style="left:{x}px;top:{y}px;font-size:{size}px;opacity:0"><span>{esc(text)}</span></div>', top)
        self.fromto("#" + id, t, 0.4, {"opacity": 0, "scale": 0.2}, {"opacity": 1, "scale": 1}, "back.out(2.6)")
        return "#" + id

    def words(self, lines, x, y, times, size=64, top=True):
        """Light geometric caption (the chart's "The / World's No.1 / Mobile Brand."). Each word fades grey->ink
        at its time. lines: list of lists of words; times: one per word, in order."""
        id = uid("wd"); k = 0; rows = []
        for ln in lines:
            ws = []
            for w in ln:
                ws.append(f'<span id="{id}w{k}" class="lw" style="opacity:0">{esc(w)}</span>'); k += 1
            rows.append(" ".join(ws))
        self.add(f'<div id="{id}" class="abs lwrap" style="left:{x}px;top:{y}px;font-size:{size}px">{"<br>".join(rows)}</div>', top)
        for i, t in enumerate(times[:k]):
            self.fromto(f"#{id}w{i}", t, 0.4, {"opacity": 0, "color": "#a9a69c", "y": 10}, {"opacity": 1, "color": "#141414", "y": 0}, "power2.out")
        return "#" + id

    def bar(self, x, base_y, w, h, t, color="blue", dur=1.6, top=False):
        """A torn-paper chart bar growing up from base_y (uses assets/img/bar_<color>.png)."""
        id = uid("br")
        self.add(f'<img id="{id}" class="abs bar" src="assets/img/bar_{color}.png" style="opacity:0;left:{x}px;top:{base_y - h}px;width:{w}px;height:{h}px">', top)
        self.fromto("#" + id, t, dur, {"scaleY": 0.02, "opacity": 1}, {"scaleY": 1}, "power2.inOut")
        return "#" + id

    def doc(self, inner, x, y, w, h, rot, t, frm=(-700, 700), curl=True, id=None):
        """A paper document sliding in from the bottom-left with a page-curl corner that flattens."""
        id = id or uid("dc")
        cu = f'<div id="{id}c" class="curl"></div>' if curl else ""
        self.add(f'<div id="{id}" class="abs page" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);opacity:0">{inner}{cu}</div>')
        self.fromto("#" + id, t, 0.6, {"opacity": 1, "x": frm[0], "y": frm[1], "rotation": rot - 18}, {"x": 0, "y": 0, "rotation": rot}, "power3.out")
        if curl: self.fromto(f"#{id}c", t, 0.75, {"scale": 1}, {"scale": 0}, "power2.inOut")
        sfx("paper", t, 0.55)
        return "#" + id

    def highlight(self, x, y, w, h, t0, t1, rot=0, hand=None, hand_w=520, hand_off=(-40, -30)):
        """Red marker highlight drawn left->right from t0 to t1; hand = cut-out of a hand holding a marker whose
        tip sits at the image's top-left area, offset by hand_off from the stroke's leading edge."""
        id = uid("hl")
        self.add(f'<div id="{id}w" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);transform-origin:0 50%">'
                 f'<div id="{id}" class="mk" style="transform-origin:0 50%;transform:scaleX(0)"></div></div>')
        self.fromto("#" + id, t0, t1 - t0, {"scaleX": 0}, {"scaleX": 1}, "sine.inOut")
        sfx("marker", t0, 0.45, t1 - t0)
        if hand:
            hid = uid("hd"); cos, sin = math.cos(math.radians(rot)), math.sin(math.radians(rot))
            hx, hy = x + hand_off[0], y + hand_off[1]
            self.add(f'<img id="{hid}" class="abs" src="{hand}" style="left:{hx}px;top:{hy}px;width:{hand_w}px;opacity:0;z-index:30">')
            self.fromto("#" + hid, t0 - 0.6, 0.6, {"opacity": 1, "x": -500, "y": 700}, {"x": 0, "y": 0}, "power3.out")
            self.to("#" + hid, t0, t1 - t0, "sine.inOut", x=round(w * cos), y=round(w * sin))
            self.to("#" + hid, t1 + 0.15, 0.5, "power2.in", x=round(w * cos) + 300, y=900)
        return "#" + id

    def html(self, h, top=True): self.add(h, top)

    def flash(self, t, color="#7fe9ff", frames=3, z=96):
        """A solid colour flash for a few frames (the cyan flash before the opening whip)."""
        id = uid("fl")
        self.add(f'<div id="{id}" class="abs full" style="background:{color};opacity:0;z-index:{z}"></div>', True)
        self.set("#" + id, t, opacity=1); self.set("#" + id, t + frames / 30, opacity=0)

    def orbit(self, src, cx, cy, rx, ry, n, w, t0, t1, turns=0.35, top=True):
        """n objects (old phones) circling a centre on a tilted ellipse; front ones bigger."""
        for i in range(n):
            id = uid("ob"); a0 = 2 * math.pi * i / n
            self.add(f'<img id="{id}" class="abs" src="{src}" style="left:{cx - w / 2:.0f}px;top:{cy - w:.0f}px;width:{w}px;z-index:20">', top)
            steps = 24; d = (t1 - t0) / steps
            for k in range(steps + 1):
                a = a0 + 2 * math.pi * turns * k / steps
                x, y = rx * math.cos(a), ry * math.sin(a); sc = 0.75 + 0.35 * (math.sin(a) + 1) / 2
                if k == 0: self.set("#" + id, t0, x=round(x), y=round(y), scale=round(sc, 3), rotation=round(math.degrees(a) * 0.15, 1))
                else: self.to("#" + id, t0 + (k - 1) * d, d, "none", x=round(x), y=round(y), scale=round(sc, 3), rotation=round(math.degrees(a) * 0.15, 1))

    def url_pill(self, text, x, y, t, cps=18, size=46):
        """The green URL pill: opens from a dot, then types the URL with a blinking caret. x = centre."""
        id = uid("up")
        self.add(f'<div class="abs" style="left:{x - 540}px;top:{y}px;width:1080px;text-align:center"><div id="{id}" style="display:inline-block;opacity:0">'
                 f'<div class="pill" style="font-size:{size}px;padding:18px 34px;white-space:nowrap"><span id="{id}t"></span><span id="{id}c" style="font-weight:300">|</span></div></div></div>', True)
        self.fromto("#" + id, t, 0.35, {"opacity": 0, "scale": 0.2}, {"opacity": 1, "scale": 1}, "back.out(2)")
        self.tl(f'typeText("#{id}t", {J(text)}, {round(t + 0.3, 3)}, {cps});')
        self.tl(f'tl.to("#{id}c", {{ opacity: 0, duration: 0.01, repeat: 9, yoyo: true, repeatDelay: 0.25 }}, {self.T(t + 0.3)});')
        sfx("type", t + 0.3, 0.35, round(len(text) / cps, 2))
        return "#" + id

    # ---------------------------------------------------------------- moments inside a scene
    def zoom_blur_in(self, t=None, dur=0.18):
        """The hard cut that lands blurred and over-bright, then snaps sharp (cut 1 -> 2)."""
        t = self.t0 if t is None else t
        self.fromto(".tr", t, dur, {"scale": 1.12, "filter": "blur(16px) brightness(1.5)"}, {"scale": 1, "filter": "blur(0px) brightness(1)"}, "power2.out")

    def red_flash(self, t, dur=0.4):
        """Red duotone flash decaying to the plain (B/W) picture: the failure moment."""
        id = uid("rf")
        self.add(f'<div id="{id}" class="abs full" style="background:#ff1a1a;mix-blend-mode:multiply;opacity:0;z-index:90"></div>'
                 f'<div id="{id}s" class="abs full" style="background:#7a0000;mix-blend-mode:screen;opacity:0;z-index:91"></div>', True)
        for s in ("#" + id, f"#{id}s"):
            self.fromto(s, t, dur, {"opacity": 1}, {"opacity": 0}, "power2.in")
        self.fromto(".tr", t, dur, {"filter": "blur(6px)"}, {"filter": "blur(0px)"}, "power2.out")

    def red_turn(self, sel_red, t, dur=0.25):
        """Swap to the red version of a layer with a smeared glitch (the red-earth moment)."""
        self.fromto(sel_red, t, dur, {"opacity": 0, "filter": "blur(20px)", "scaleX": 1.15}, {"opacity": 1, "filter": "blur(0px)", "scaleX": 1}, "power2.out")
        sfx("glitch", t, 0.45)

    def write(self):
        dur = round(self.t1 + self.post - self.s0, 3)
        doc = f'''<template>
  <style>
    @font-face {{ font-family: "Anton"; src: url("assets/fonts/Anton-Regular.ttf") format("truetype"); }}
    @font-face {{ font-family: "Bebas"; src: url("assets/fonts/BebasNeue-Regular.ttf") format("truetype"); }}
    @font-face {{ font-family: "Manrope"; src: url("assets/fonts/Manrope.ttf") format("truetype"); font-weight: 200 800; }}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: transparent; font-family: "Manrope", sans-serif; -webkit-font-smoothing: antialiased; }}
{CSS}
  </style>
  <div id="root" data-composition-id="{self.name}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
    <div class="tr" id="{self.name}-tr" style="background:{self.bg}">
      <div class="cam" id="{self.name}-cam">
{chr(10).join("        " + h for h in self.cam_html)}
      </div>
{chr(10).join("      " + h for h in self.top_html)}
    </div>
  </div>
  <script>
    (function () {{
      const S0 = {self.s0};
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


CSS = '''    .abs { position: absolute; }
    .full { left: 0; top: 0; width: 1080px; height: 1920px; }
    .tr, .cam { position: absolute; inset: 0; transform-origin: 50% 50%; }
    .glow { border-radius: 50%; background: radial-gradient(circle, rgba(235,40,40,.62) 0%, rgba(225,30,30,.38) 42%, rgba(220,20,20,0) 70%); }
    .disp { font-family: "Anton", sans-serif; line-height: 0.98; white-space: nowrap; text-transform: uppercase; }
    .disp .sk { filter: drop-shadow(0 6px 0 rgba(0,0,0,.35)) drop-shadow(0 10px 18px rgba(0,0,0,.45)); }
    .dw { display: inline-block; color: transparent; -webkit-background-clip: text; background-clip: text; padding: 0 0.03em; }
    .bnw { transform: translateX(-50%); }
    .bn3 { display: flex; flex-direction: column; align-items: center; gap: 10px; }
    .bnrow { font-family: "Anton", sans-serif; text-transform: uppercase; padding: 6px 26px 2px; line-height: 1.05; white-space: nowrap; border-radius: 6px;
             box-shadow: 0 10px 22px rgba(0,0,0,.45), inset 0 2px 0 rgba(255,255,255,.35); }
    .bnrow span { display: inline-block; transform: skewX(-8deg); }
    .bnd { background: linear-gradient(180deg,#4a4a4a 0%,#1d1d1d 55%,#2c2c2c 100%); }
    .bnd span { color: transparent; -webkit-background-clip: text; background-clip: text; background-image: linear-gradient(180deg,#ffd75a 0%,#ff9a1f 60%,#e46a0c 100%); }
    .bng { background: linear-gradient(180deg,#ffcf5a 0%,#ff9c1c 55%,#e9740c 100%); }
    .bng span { color: #2a1606; }
    .yr { font-family: "Bebas", sans-serif; line-height: 1; transform: translateX(-50%); white-space: nowrap; letter-spacing: -0.01em; }
    .slot { display: inline-block; overflow: hidden; vertical-align: top; }
    .dg { display: inline-block; }
    .gl1 { background: #2ef5cf; } .gl2 { background: #050608; }
    .stk { font-family: "Manrope", sans-serif; font-weight: 700; padding: 10px 22px; border-radius: 8px; white-space: nowrap; letter-spacing: -0.02em;
           box-shadow: 0 6px 14px rgba(0,0,0,.28); }
    .stk.white { background: #fbfbf8; color: #1d1d1d; }
    .stk.blue { background: #2a5fd8; color: #fff; border: 5px solid #fff; font-family: "Anton", sans-serif; font-weight: 400; letter-spacing: 0.06em; padding: 6px 22px; }
    .stk.red { background: #d8232a; color: #fff; border: 5px solid #fff; font-family: "Anton", sans-serif; font-weight: 400; letter-spacing: 0.06em; padding: 6px 22px; }
    .rtag, .stk { z-index: 60; }
    .rtag { transform: translateX(-50%); font-family: "Manrope", sans-serif; font-weight: 800; color: #fff; line-height: 1; white-space: nowrap; }
    .rtag span { display: inline-block; padding: 12px 26px 14px; border-radius: 10px; letter-spacing: -0.03em;
                 background: linear-gradient(180deg,#ff3b35 0%,#e3141d 55%,#b80d14 100%); box-shadow: 0 8px 18px rgba(0,0,0,.45), inset 0 3px 0 rgba(255,255,255,.35), inset 0 -4px 0 rgba(0,0,0,.25); }
    .lwrap { font-family: "Manrope", sans-serif; font-weight: 500; line-height: 0.98; letter-spacing: -0.045em; color: #141414; }
    .lw { display: inline-block; }
    .bar { transform-origin: 50% 100%; }
    .page { background: #fbfbf9; box-shadow: 0 18px 40px rgba(0,0,0,.35); transform-origin: 50% 50%; color: #222; font-family: "Times New Roman", serif; overflow: hidden; }
    .curl { position: absolute; left: 0; top: 0; width: 46%; height: 30%; transform-origin: 0 0;
            background: linear-gradient(135deg, rgba(0,0,0,0) 49.5%, #ffffff 50%, #e9e9e6 70%, #c9c9c4 100%); box-shadow: 6px 6px 18px rgba(0,0,0,.25); }
    .mk { position: absolute; inset: 0; background: rgba(232,30,36,.82); mix-blend-mode: multiply; border-radius: 4px; }
    .bird { transform-origin: 50% 50%; }
    .bw { filter: grayscale(1) brightness(.8); }
    .logo { filter: drop-shadow(0 0 22px rgba(255,255,255,.45)); }
    .pill { background: #3ee865; border-radius: 22px; box-shadow: 0 0 0 4px rgba(0,0,0,.12), 0 10px 26px rgba(0,0,0,.35); color: #0d2414; font-weight: 600; }'''

LIBJS = '''      const typeText = (sel, text, t0, cps) => {
        const el = document.querySelector(sel); if (!el) return;
        const n = text.length, d = n / cps; const o = { k: 0 };
        tl.fromTo(o, { k: 0 }, { k: n, duration: d, ease: "none", immediateRender: false, onUpdate: () => { el.textContent = text.slice(0, Math.round(o.k)); } }, T(t0));
      };'''


# ====================================================================== transitions (join two scenes)
def _overlap(a, b, t, before, after):
    """b starts `before` s ahead of t (its pre-roll); a runs on `after` s past t."""
    b.pre = max(b.pre, round(b.t0 - (t - before), 3)); a.post = max(a.post, round(t + after - a.t1, 3))


def cut(a, b, t=None, blur=True, sound="boom", vol=0.5):
    """Hard cut; blur=True lands it with the zoom-blur."""
    t = b.t0 if t is None else t
    if blur: b.zoom_blur_in(t)
    if sound: sfx(sound, t - 0.02, vol)


def push_up(a, b, t, dur=0.4):
    """The next world slides up over the current one (paper rising)."""
    _overlap(a, b, t, 0, dur)
    b.fromto(".tr", t, dur, {"y": 1920}, {"y": 0}, "power3.out")
    a.to(".tr", t, dur, "power3.out", y=-500)
    sfx("whoosh", t - 0.2, 0.5)


def push_left(a, b, t, dur=0.3):
    """The next shot slides in from the right, pushing the current one out left."""
    _overlap(a, b, t, 0, dur)
    b.fromto(".tr", t, dur, {"x": 1080, "filter": "blur(10px)"}, {"x": 0, "filter": "blur(0px)"}, "power3.inOut")
    a.to(".tr", t, dur, "power3.inOut", x=-1080, filter="blur(10px)")
    sfx("whip", t - 0.05, 0.55)


def whip(a, b, t, direction="left", dur=0.32):
    """Whip pan: both shots streak sideways with heavy horizontal blur."""
    _overlap(a, b, t, 0, dur)
    s = -1 if direction == "left" else 1
    b.fromto(".tr", t, dur, {"x": -s * 1080, "filter": "blur(22px)"}, {"x": 0, "filter": "blur(0px)"}, "power3.out")
    a.to(".tr", t, dur * 0.8, "power2.in", x=s * 1080, filter="blur(22px)")
    sfx("whip", t - 0.08, 0.6)


def disc(a, b, t, dur=0.5, spin=-8):
    """Disc wipe: a big disc of the next world drops from the top while turning, until it covers the frame."""
    _overlap(a, b, t, 0, dur)
    b.fromto(".tr", t, dur, {"clipPath": "circle(560px at 540px -620px)"}, {"clipPath": "circle(1500px at 540px 760px)"}, "power2.in")
    b.fromto(".cam", t, dur + 0.3, {"rotation": spin}, {"rotation": 0}, "power2.out")
    sfx("whoosh", t - 0.1, 0.55)


def tiltroll(a, b, t, dur=0.32):
    """The current shot tips over (rotate + slide down-right + blur) and the next one cuts in under it."""
    a.to(".tr", t - dur, dur, "power2.in", rotation=-16, x=260, y=520, filter="blur(10px)")
    sfx("whoosh", t - dur, 0.45)


def burn(a, b, t, dur=0.55, cx=540, cy=900):
    """Burn-hole: an irregular scorched hole opens at (cx, cy) and grows until the next shot fills the frame."""
    import random
    _overlap(a, b, t, 0, dur)
    rnd = random.Random(7); n = 28
    rad = [1 + rnd.uniform(-0.14, 0.14) for _ in range(n)]

    def poly(r):
        return "polygon(" + ",".join(f"{cx + r * rad[i] * math.cos(2 * math.pi * i / n):.0f}px {cy + r * rad[i] * math.sin(2 * math.pi * i / n):.0f}px" for i in range(n)) + ")"
    b.fromto(".tr", t, dur, {"clipPath": poly(4)}, {"clipPath": poly(1900)}, "power2.in")
    ring = uid("rg")
    pts = " ".join(f"{100 + 100 * rad[i] * math.cos(2 * math.pi * i / n):.1f},{100 + 100 * rad[i] * math.sin(2 * math.pi * i / n):.1f}" for i in range(n))
    b.add(f'<svg id="{ring}" class="abs" viewBox="0 0 200 200" style="left:{cx - 100}px;top:{cy - 100}px;width:200px;height:200px;overflow:visible;z-index:95">'
          f'<polygon points="{pts}" fill="none" stroke="#2a1205" stroke-width="7" stroke-linejoin="round" opacity=".9"/>'
          f'<polygon points="{pts}" fill="none" stroke="#ff8a1f" stroke-width="2.4" stroke-linejoin="round" opacity=".9" transform="translate(100 100) scale(0.985) translate(-100 -100)"/></svg>', True)
    b.fromto("#" + ring, t, dur, {"scale": 0.04, "opacity": 1}, {"scale": 19, "opacity": 0.6}, "power2.in")
    sfx("burn", t - 0.3, 0.6)


# ====================================================================== root
def build(music="assets/music/music.wav", music_vol=0.55, voice="assets/voice/voice.wav", sfx_gain=1.0):
    for s in SCENES: s.write()
    hosts = "\n".join(f'      <div id="h-{s.name}" class="host" data-composition-id="{s.name}" data-composition-src="compositions/{s.name}.html" data-start="{s.s0}" '
                      f'data-duration="{round(s.t1 + s.post - s.s0, 3)}" data-track-index="{10 + i}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{10 + i}"></div>'
                      for i, s in enumerate(SCENES))
    lens = {}
    for (_, n, _, _) in SFX:
        if n not in lens:
            with wave.open(os.path.join(OUT, "assets", "sfx", n + ".wav")) as wf: lens[n] = wf.getnframes() / wf.getframerate()
    SFX.sort()
    audio = "\n".join(f'      <audio id="sfx{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{round(min(d or lens[n], lens[n], DUR - t - 0.01), 3)}" '
                      f'data-track-index="{60 + i % 12}" data-volume="{round(v * sfx_gain, 3)}"></audio>' for i, (t, n, v, d) in enumerate(SFX))
    tracks = ""
    if voice and os.path.exists(os.path.join(OUT, voice)):
        with wave.open(os.path.join(OUT, voice)) as wf: vl = round(min(DUR, wf.getnframes() / wf.getframerate()), 3)
        tracks += f'      <audio id="voice" class="clip" src="{voice}" data-start="0" data-duration="{vl}" data-track-index="50" data-volume="1" data-timeline-role="voice"></audio>\n'
    if music and os.path.exists(os.path.join(OUT, music)):
        with wave.open(os.path.join(OUT, music)) as wf: ml = round(min(DUR, wf.getnframes() / wf.getframerate()), 3)
        tracks += f'      <audio id="music" class="clip" src="{music}" data-start="0" data-duration="{ml}" data-track-index="51" data-volume="{music_vol}" data-timeline-role="music"></audio>\n'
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
{tracks}{audio}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.set({{}}, {{}}, {DUR});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(index)
    print(f"scenes: {len(SCENES)}  sfx: {len(SFX)}  cuts: {','.join(str(s.t0) for s in SCENES[1:])}")
