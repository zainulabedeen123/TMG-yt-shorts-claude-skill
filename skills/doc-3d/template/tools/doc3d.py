"""Doc 3D engine: a faceless documentary Short (9:16) built as real 3D layers.

Every world is a CSS 3D stage: a perspective camera (dolly z, pan x/y, tilt rotationX, pan rotationY, roll rotation)
looking at image planes placed at different depths, so background, objects and words move with true parallax.
On those planes sit the style's objects: a real painting in a frame that swings in, hangs under a lamp and turns
away in 3D; archive photos piled at several depths; a cut-out person who walks in; a waving flag; a hand that paints;
hands that slide cards in; light cones, a sweeping spotlight, bokeh. The type: a serif hook stack with a red key word,
a cream condensed year typed digit by digit over a red bar, a torn yellow name sticker, a heavy rounded title typed
letter by letter, floating labels, serif word-by-word lines, typed wall labels, a caption with highlight boxes,
words scattered in depth that collapse, a letter-pop word and a frosted glass URL pill.
Worlds are joined by the reference's transitions: cloud roll, hard cut, zoom-through a glowing white square,
flare dissolve and pull-back into a glowing square (plus whip / push for extra variety).

A build script (tools/build.py) does:
    import doc3d as D
    D.setup(".", dur=48.5)
    s = D.Scene("hook", 0.0, 2.55)
    s.plate("assets/img/studio.jpg", z=-300)
    s.cam([(0.0, dict(z=140, rotation=-2)), (2.55, dict(z=0, rotation=0))])
    s.hook([("What if an", "lead", 0.0), ("Insult", "key", 0.64), ...], x=700, y=260)
    D.cut(s, s2, 2.55)
    D.build()

Every time is absolute seconds of the final video. Coordinates are 1080 x 1920 frame pixels as seen at depth 0.
Depth z: negative = further away (a plane at z=-600 is drawn larger so it still fills the frame), positive = nearer.
Read template/EDITING_GUIDELINES.md before building.
"""
import os, json, math, wave, random, html as _html

OUT = "."; C = "compositions"; W, H = 1080, 1920; DUR = 30.0; P = 1200          # P = camera perspective (px)
SCENES = []; SFX = []
RED = "#d8141d"
_uid = [0]


def uid(p="e"):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


def esc(s): return _html.escape(str(s), quote=True)
def J(d): return json.dumps(d)
def kz(z): return round((P - z) / P, 4)        # scale that keeps a plane at depth z the same apparent size


def setup(out, dur):
    global OUT, C, DUR
    OUT = out; C = os.path.join(out, "compositions"); os.makedirs(C, exist_ok=True)
    SCENES.clear(); SFX.clear(); _uid[0] = 0; DUR = round(float(dur), 3)


def sfx(name, t, vol=0.6, dur=None):
    SFX.append((round(max(0.0, t), 3), name, vol, dur))


def _homography(src, dst):
    """3x3 projective matrix mapping 4 src points to 4 dst points (for matrix3d)."""
    A = []; b = []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    n = 8; M = [row[:] + [bb] for row, bb in zip(A, b)]
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[piv] = M[piv], M[i]
        for r in range(n):
            if r != i:
                f = M[r][i] / M[i][i]
                M[r] = [a - f * c for a, c in zip(M[r], M[i])]
    h = [M[i][n] / M[i][i] for i in range(n)] + [1]
    return h


class Scene:
    """One world. t0..t1 is when it owns the screen; pre/post extend it for transitions (set by the joiners)."""

    def __init__(self, name, t0, t1, bg="#000"):
        self.name, self.t0, self.t1, self.bg = name, round(t0, 3), round(t1, 3), bg
        self.pre = 0.0; self.post = 0.0; self.zboost = 0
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
        sel = self._s(sel); props.update(duration=round(dur, 3), ease=ease)
        self.tl(f'tl.to({J(sel)}, {J(props)}, {self.T(t)});')

    def fromto(self, sel, t, dur, frm, to, ease="power2.out"):
        sel = self._s(sel); to = dict(to, duration=round(dur, 3), ease=ease, immediateRender=False)
        self.tl(f'tl.fromTo({J(sel)}, {J(frm)}, {J(to)}, TF({round(t, 3)}));')

    def set(self, sel, t, **props):
        sel = self._s(sel)
        self.tl(f'tl.set({J(sel)}, {J(props)}, {self.T(t)});')

    def depth(self, inner, z=0, top=False, id=None):
        """Put HTML on a full-frame plane at depth z (scaled so frame coordinates still match at the start)."""
        id = id or uid("dz")
        self.add(f'<div id="{id}" class="dz" style="transform:translateZ({z}px) scale({kz(z)})">{inner}</div>', top)
        return "#" + id

    # ---------------------------------------------------------------- camera
    def cam(self, keys):
        """keys: [(t, {z, x, y, rotation, rotationX, rotationY}[, ease]), ...]. z > 0 dollies in (everything grows,
        near planes faster = parallax), x/y pan (+ = world moves right/down), rotation = roll, rotationX = tilt,
        rotationY = pan-turn. The first key is set, the rest tween from the previous key (default ease sine.inOut)."""
        t, p = keys[0][:2]
        self.set(".cam", t, **p)
        for (pt, *_), k in zip(keys, keys[1:]):
            t, p = k[:2]; ease = k[2] if len(k) > 2 else "sine.inOut"
            self.to(".cam", pt, t - pt, ease, **p)

    # ---------------------------------------------------------------- planes and objects
    def plate(self, src, z=-20, cover=1.14, x=0, y=0, blur=0, id=None, cls="", style=""):
        """A full-frame image plane at depth z, oversized by `cover` so camera moves never show an edge.
        Returns the image id (animate it for its own drift). Never put an object on exactly the same depth as a
        plate (coplanar planes z-fight and the object can vanish): walls that carry frames sit at z=-20, objects at 0."""
        id = id or uid("pl"); w, h = W * cover, H * cover
        bl = f"filter:blur({blur}px);" if blur else ""
        self.depth(f'<img id="{id}" class="abs {cls}" src="{src}" style="left:{(W - w) / 2 + x:.0f}px;top:{(H - h) / 2 + y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;object-fit:cover;{bl}{style}">', z)
        return "#" + id

    def img(self, src, x, y, w, z=0, rot=0, blur=0, opacity=1, id=None, cls="", style="", top=False):
        id = id or uid("im")
        bl = f"filter:blur({blur}px);" if blur else ""
        h = (f'<div id="{id}" class="abs {cls}" style="left:{x}px;top:{y}px;width:{w}px;opacity:{opacity};{bl}{style}">'
             f'<img src="{src}" style="width:100%;display:block;rotate:{rot}deg"></div>')
        if top: self.add(h, True)
        else: self.depth(h, z)
        return "#" + id

    def quad(self, src, corners, z=0, id=None, opacity=1):
        """Map an image onto 4 frame points (TL, TR, BR, BL) with a projective matrix3d: a painting on an easel
        canvas, a photo on a table, a screen in a plate."""
        id = id or uid("qd"); S = 1000
        h = _homography([(0, 0), (S, 0), (S, S), (0, S)], corners)
        m = [h[0], h[3], 0, h[6], h[1], h[4], 0, h[7], 0, 0, 1, 0, h[2], h[5], 0, h[8]]
        ms = ",".join(f"{v:.8f}" for v in m)
        self.depth(f'<img id="{id}" class="abs" src="{src}" style="left:0;top:0;width:{S}px;height:{S}px;object-fit:cover;transform-origin:0 0;transform:matrix3d({ms});opacity:{opacity}">', z)
        return "#" + id

    def frame(self, src, x, y, w, aspect, z=0, kind="gold", light=True, shadow=True, hidden=True, id=None, rot=0):
        """The painting in its frame: kind gold (ornate, the hallway) | wood (thin orange wood) | dark.
        aspect = image width / height. light adds the warm lamp hotspot from above. Hidden until an entrance
        (swing_in / slide_in / reveal). Returns the frame id (animate it in 3D: rotationY, rotationX, rotation, z)."""
        id = id or uid("fr"); pad = {"gold": 0.075, "wood": 0.038, "dark": 0.05}[kind]
        ih = w / aspect
        hot = '<div class="hot"></div>' if light else ""
        sh = " shd" if shadow else ""
        self.depth(f'<div id="{id}" class="abs" style="left:{x}px;top:{y}px;width:{w + 2 * pad * w:.0f}px;opacity:{0 if hidden else 1};transform-origin:50% 50%">'
                   f'<div class="frm {kind}{sh}" style="padding:{pad * w:.1f}px;rotate:{rot}deg">'
                   f'<div class="lip"><img src="{src}" style="width:{w:.0f}px;height:{ih:.0f}px;object-fit:cover;display:block"></div>{hot}</div></div>', z)
        return "#" + id

    def swing_in(self, sel, t, dur=1.0, frm="tr"):
        """The frame swings in from a corner in 3D (rotated -35, turned -50) and settles flat."""
        dx, dy = {"tr": (620, -760), "tl": (-620, -760), "br": (620, 760), "bl": (-620, 760)}[frm]
        sg = 1 if frm in ("tr", "br") else -1
        self.fromto(sel, t, dur, {"opacity": 1, "x": dx, "y": dy, "z": 320, "rotation": -32 * sg, "rotationY": -55 * sg, "rotationX": 18},
                    {"x": 0, "y": 0, "z": 0, "rotation": 0, "rotationY": 0, "rotationX": 0}, "power3.out")
        sfx("swing", t - 0.1, 0.6)

    def slide_in(self, sel, t, dx=0, dy=0, dur=0.55, blur=12, sound="impact", vol=0.6):
        self.fromto(sel, t, dur, {"opacity": 1, "x": dx, "y": dy, "filter": f"blur({blur}px)"}, {"x": 0, "y": 0, "filter": "blur(0px)"}, "power3.out")
        if sound: sfx(sound, t, vol)

    def slide_out(self, sel, t, dx=0, dy=0, dur=0.45, blur=12):
        self.to(sel, t, dur, "power2.in", x=dx, y=dy, filter=f"blur({blur}px)")

    def reveal(self, sel, t, dur=0.4):
        self.fromto(sel, t, dur, {"opacity": 0}, {"opacity": 1}, "power1.out")

    def rotate_out(self, sel, t, dur=0.7, dx=-260, dy=200):
        """The object turns away in 3D (tilts back, turns and rolls) while it shrinks and leaves."""
        self.to(sel, t, dur, "power2.in", rotationX=38, rotationY=-42, rotation=-24, scale=0.55, x=dx, y=dy, z=380, opacity=0)
        sfx("whoosh", t, 0.5)

    def focus(self, sel, t, dur, blur):
        """Depth-of-field: blur an object (or plate) in or out of focus."""
        self.to(sel, t, dur, "sine.inOut", filter=f"blur({blur}px)")

    def photo(self, src, x, y, w, z=0, rot=0, bw=True, blur=0, id=None):
        """An archive photo/print with a white border and a soft shadow (piles in depth)."""
        id = id or uid("ph")
        f = "grayscale(1) contrast(1.08)" if bw else "none"
        bl = f" blur({blur}px)" if blur else ""
        self.depth(f'<div id="{id}" class="abs pht" style="left:{x}px;top:{y}px;width:{w}px;rotate:{rot}deg;filter:{f}{bl}"><img src="{src}" style="width:100%;display:block"></div>', z)
        return "#" + id

    def person(self, src, x, y, w, t_in, side="right", t_out=None, out_side="left", z=60, dist=760, walk=True, out_dist=1400):
        """A cut-out person who walks in (slides with motion blur and a step bob) and later walks out."""
        id = uid("pp")
        self.depth(f'<div id="{id}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;opacity:0"><img id="{id}i" src="{src}" style="width:100%;display:block;transform-origin:50% 100%"></div>', z)
        dx = {"left": -dist, "right": dist}[side]
        self.fromto("#" + id, t_in, 0.55, {"x": dx, "opacity": 1, "filter": "blur(14px)"}, {"x": 0, "filter": "blur(0px)"}, "power3.out")
        if walk:
            self.tl(f'tl.fromTo("#{id}i", {{ y: 0, rotation: 0 }}, {{ y: -16, rotation: {1.6 if side == "right" else -1.6}, duration: 0.14, repeat: 3, yoyo: true, ease: "sine.inOut", immediateRender: false }}, {self.T(t_in)});')
        self.to("#" + id, t_in + 0.6, 3.0, "sine.inOut", scale=1.03)
        sfx("whoosh", t_in - 0.15, 0.55)
        if t_out:
            ox = {"left": -out_dist, "right": out_dist}[out_side]
            self.to("#" + id, t_out, 0.42, "power2.in", x=ox, filter="blur(14px)")
            sfx("whoosh", t_out - 0.1, 0.45)
        return "#" + id

    def flag(self, x, y, w, h, colors, t0, t1, z=-40, strips=24, pole=True, hidden=False):
        """A cloth flag on a pole, waving: vertical strips ride a travelling sine wave (colors left->right bands).
        hidden: starts invisible (bring it in with a fromto that sets opacity 1)."""
        id = uid("fg"); sw = w / strips; bands = len(colors)
        parts = []
        for i in range(strips):
            fx = i / strips; col = colors[min(bands - 1, int(fx * bands))]
            shade = 0.84 + 0.16 * math.cos(i * 0.9)
            parts.append(f'<div id="{id}s{i}" class="abs" style="left:{i * sw:.1f}px;top:0;width:{sw + 1:.1f}px;height:{h}px;background:{col};filter:brightness({shade:.2f})"></div>')
        pl = f'<div class="abs" style="left:-10px;top:-20px;width:9px;height:{h * 3.4:.0f}px;background:linear-gradient(90deg,#6b6b6b,#e5e5e5,#7a7a7a);border-radius:4px"></div>' if pole else ""
        self.depth(f'<div id="{id}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:{0 if hidden else 1}">{pl}{"".join(parts)}</div>', z)
        n = int((t1 - t0) / 0.5)
        for i in range(strips):
            amp = 4 + 22 * (i / strips)
            self.tl(f'tl.fromTo("#{id}s{i}", {{ y: {-amp:.1f} }}, {{ y: {amp:.1f}, duration: 0.5, repeat: {n}, yoyo: true, ease: "sine.inOut", immediateRender: false }}, {self.T(t0 + i * 0.045)});')
        return "#" + id

    def hand_brush(self, src, w, tip, dabs, t_in, t_out, z=120):
        """A hand holding a fine brush paints: enters from the bottom right, makes a small stroke at each
        dab = (t, x, y) (frame px where the brush tip lands), then leaves. tip = brush tip in the image as fractions."""
        id = uid("hb"); iw = w; tx, ty = tip[0] * iw, tip[1] * iw * (1398 / 1129)
        x0, y0 = dabs[0][1] - tx, dabs[0][2] - ty
        self.depth(f'<img id="{id}" class="abs" src="{src}" style="left:{x0:.0f}px;top:{y0:.0f}px;width:{iw}px;opacity:0;filter:drop-shadow(-20px 30px 30px rgba(0,0,0,.45))">', z)
        self.fromto("#" + id, t_in, 0.5, {"opacity": 1, "x": 520, "y": 760}, {"x": 0, "y": 0}, "power3.out")
        for t, x, y in dabs:
            ox, oy = x - dabs[0][1], y - dabs[0][2]
            self.to("#" + id, t - 0.22, 0.22, "power2.inOut", x=ox, y=oy)
            self.to("#" + id, t, 0.09, "sine.inOut", x=ox - 14, y=oy + 8)
            self.to("#" + id, t + 0.09, 0.09, "sine.inOut", x=ox + 6, y=oy - 4)
            sfx("brush", t, 0.4)
        self.to("#" + id, t_out, 0.45, "power2.in", x=600, y=820)
        return "#" + id

    def cone(self, x, y, w_top, w_bot, h, t, color="255,255,255", alpha=0.5, dur=0.6, z=40, top=False):
        """A soft cone of light hanging from (x, y) (apex centre), grows down at t."""
        id = uid("cn")
        l = (w_bot - w_top) / 2 / w_bot * 100
        hs = (f'<div class="abs" style="left:{x - w_bot / 2:.0f}px;top:{y}px;width:{w_bot}px;height:{h}px;filter:blur(10px)">'
              f'<div id="{id}" style="width:100%;height:100%;transform-origin:50% 0;opacity:0;clip-path:polygon({l:.1f}% 0,{100 - l:.1f}% 0,100% 100%,0 100%);'
              f'background:linear-gradient(180deg,rgba({color},{alpha}) 0%,rgba({color},{alpha * 0.45}) 55%,rgba({color},0) 100%)"></div></div>')
        if top: self.add(hs, True)
        else: self.depth(hs, z)
        self.fromto("#" + id, t, dur, {"opacity": 0, "scaleY": 0.15}, {"opacity": 1, "scaleY": 1}, "power2.out")
        return "#" + id

    def bokeh(self, n, t0, t1, area=(60, 200, 960, 1500), z=200, seed=5, size=(40, 120)):
        """Soft glowing particles drifting in front of the scene (out of focus)."""
        rnd = random.Random(seed); hs = []; ids = []
        for i in range(n):
            id = uid("bk"); s = rnd.uniform(*size); x = rnd.uniform(area[0], area[2]); y = rnd.uniform(area[1], area[3])
            hs.append(f'<div id="{id}" class="abs bok" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px;filter:blur({rnd.uniform(2, 8):.1f}px);opacity:0"></div>')
            ids.append((id, rnd))
        self.depth("".join(hs), z)
        for id, _ in ids:
            d0 = rnd.uniform(0, 0.8)
            self.fromto("#" + id, t0 + d0, 0.6, {"opacity": 0}, {"opacity": rnd.uniform(0.45, 0.95)}, "sine.out")
            self.to("#" + id, t0 + d0, t1 - t0 - d0, "sine.inOut", x=rnd.uniform(-90, 90), y=rnd.uniform(-160, -40))

    def spotlight(self, src, keys, rx=420, ry=330, z=-300, dark=0.22, cover=1.14):
        """A dark wall with a moving pool of light: the plate is shown dim, and a bright copy shows through a soft
        elliptical mask that travels along keys = [(t, cx, cy), ...] (frame px)."""
        id = uid("sp"); w, h = W * cover, H * cover; l, tp = (W - w) / 2, (H - h) / 2
        c0 = keys[0]
        inner = (f'<img class="abs" src="{src}" style="left:{l:.0f}px;top:{tp:.0f}px;width:{w:.0f}px;height:{h:.0f}px;object-fit:cover;filter:brightness({dark})">'
                 f'<div id="{id}" class="abs full" style="-webkit-mask-image:radial-gradient(ellipse {rx}px {ry}px at {c0[1]}px {c0[2]}px,#000 35%,transparent 75%);mask-image:radial-gradient(ellipse {rx}px {ry}px at {c0[1]}px {c0[2]}px,#000 35%,transparent 75%)">'
                 f'<img id="{id}i" class="abs" src="{src}" style="left:{l:.0f}px;top:{tp:.0f}px;width:{w:.0f}px;height:{h:.0f}px;object-fit:cover;filter:brightness(1.25) saturate(1.1)"></div>')
        self.depth(inner, z)
        for (pt, px, py), (t, cx, cy) in zip(keys, keys[1:]):
            dx, dy = cx - c0[1], cy - c0[2]
            self.to("#" + id, pt, t - pt, "sine.inOut", x=dx, y=dy)
            self.to(f"#{id}i", pt, t - pt, "sine.inOut", x=-dx, y=-dy)
        return "#" + id

    def stamp(self, text, x, y, t, rot=-12, size=150, color=RED, z=30):
        """A red rubber-stamp word slammed onto the pile (x = centre)."""
        id = uid("sm")
        self.depth(f'<div class="abs" style="left:0;top:{y}px;width:{W}px;text-align:center"><div id="{id}" class="stp" style="font-size:{size}px;color:{color};border-color:{color};opacity:0;margin-left:{2 * (x - 540)}px">{esc(text)}</div></div>', z)
        self.fromto("#" + id, t, 0.22, {"opacity": 0, "scale": 2.4, "rotation": rot}, {"opacity": 0.88, "scale": 1, "rotation": rot}, "power4.in")
        sfx("stamp", t + 0.18, 0.7)
        return "#" + id

    def magnifier(self, src, crop, x, y, w, h, t, origin, aspect=1.5, z=80, top=False):
        """A glass pill with a glowing red rim that pops over the object and shows part of it enlarged, joined to
        the spot by a red light cone. crop = (cx, cy, zoom): centre of the detail as fractions of src, zoom factor
        of the pill's view vs. the pill width (2 = the pill shows half the image width). origin = (x, y) frame px.
        aspect = src width / height."""
        id = uid("mg"); cx, cy, zoom = crop
        bs = w * zoom; bx = w / 2 - cx * bs
        cone = (f'<svg id="{id}c" class="abs" viewBox="0 0 {W} {H}" style="left:0;top:0;width:{W}px;height:{H}px;opacity:0;overflow:visible">'
                f'<defs><linearGradient id="{id}g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff2020" stop-opacity=".15"/><stop offset="1" stop-color="#ff2020" stop-opacity=".7"/></linearGradient></defs>'
                f'<polygon points="{origin[0]},{origin[1]} {x + w * 0.15:.0f},{y + h:.0f} {x + w * 0.85:.0f},{y:.0f}" fill="url(#{id}g)" style="filter:blur(6px)"/></svg>')
        pill = (f'<div id="{id}" class="abs mag" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{h / 2}px;opacity:0;'
                f'background-image:url({src});background-size:{bs:.0f}px auto;background-position:{bx:.0f}px {h / 2 - cy * bs / aspect:.0f}px"></div>')
        self._place(cone + pill, z, top)
        self.fromto(f"#{id}c", t, 0.35, {"opacity": 0}, {"opacity": 1}, "power2.out")
        self.fromto("#" + id, t, 0.42, {"opacity": 0, "scale": 0.3, "rotation": -8}, {"opacity": 1, "scale": 1, "rotation": 0}, "back.out(1.8)")
        sfx("lens", t, 0.5)
        return "#" + id

    def card_hands(self, hand, t, cards, z=40):
        """Hands slide file cards in from the four corners (top pair at t, bottom pair 0.15 s later).
        cards = [(label, glyph), x4] for TL, TR, BL, BR; glyph "play" draws a play triangle. Cards are CSS (no brand logos)."""
        spots = [(70, 150, 14, -1), (640, 150, -14, -1), (70, 1250, -10, 1), (640, 1250, 10, 1)]
        for i, ((label, glyph), (cx, cy, rot, side)) in enumerate(zip(cards, spots)):
            id = uid("ch"); flip = "scaleY(-1)" if side < 0 else "none"
            hx = cx + 70; hy = cy - 470 if side < 0 else cy + 140
            card = (f'<div class="abs fcard" style="left:{cx}px;top:{cy}px;rotate:{rot + (180 if side < 0 else 0)}deg">'
                    + (f'<div class="fg"><svg viewBox="0 0 10 10" width="150" height="150"><path d="M2.6 1.4 L8.6 5 L2.6 8.6 Z" fill="#c9c7ff" stroke="#c9c7ff" stroke-width="0.9" stroke-linejoin="round"/></svg></div>' if glyph == "play" else f'<div class="fg">{esc(glyph)}</div>') + f'<div class="fl">{esc(label)}</div></div>')
            hd = f'<img class="abs" src="{hand}" style="left:{hx}px;top:{hy}px;width:300px;rotate:{-rot * 0.6:.0f}deg;transform:{flip};filter:drop-shadow(0 18px 24px rgba(0,0,0,.5))">'
            self.depth(f'<div id="{id}" class="abs full" style="opacity:0">{card}{hd}</div>', z)
            ts = t + (0 if i < 2 else 0.15)
            dx = -520 if i % 2 == 0 else 520; dy = -620 if i < 2 else 620
            self.fromto("#" + id, ts, 0.55, {"opacity": 1, "x": dx, "y": dy, "filter": "blur(10px)"}, {"x": 0, "y": 0, "filter": "blur(0px)"}, "power3.out")
            self.to("#" + id, ts + 0.6, 3.5, "sine.inOut", x=-dx * 0.03, y=-dy * 0.03)
        sfx("paper", t, 0.55); sfx("paper", t + 0.15, 0.5); sfx("swish", t - 0.05, 0.5)

    # ---------------------------------------------------------------- type
    def _place(self, inner, z, top):
        if top: self.add(inner, True)
        else: self.depth(inner, z)

    def hook(self, items, x=540, y=240, z=0, top=True, scale=1.0):
        """The serif hook stack. items = [(text, kind, t)], kind: lead (small serif italic) | key (huge red serif,
        the word that matters) | mid (small light sans) | end (big white serif). Each line pops in at its time.
        x = stack centre."""
        id = uid("hk"); rows = []
        for i, (txt, kind, t) in enumerate(items):
            rows.append(f'<div id="{id}r{i}" class="hk {kind}" style="opacity:0">{esc(txt)}</div>')
        self._place(f'<div class="abs" style="left:{x - 540}px;top:{y}px;width:{W}px;text-align:center"><div id="{id}" class="hks" style="display:inline-block;scale:{scale}">{"".join(rows)}</div></div>', z, top)
        for i, (txt, kind, t) in enumerate(items):
            big = kind in ("key", "end")
            self.fromto(f"#{id}r{i}", t, 0.38 if big else 0.3, {"opacity": 0, "scale": 1.35 if big else 0.8, "filter": "blur(12px)", "y": 14},
                        {"opacity": 1, "scale": 1, "filter": "blur(0px)", "y": 0}, "back.out(1.7)" if big else "power2.out")
            if big: sfx("pop", t, 0.45)
        return "#" + id

    def year(self, text, x, y, times, size=190, z=0, top=False, exit=None):
        """Cream condensed italic year typed one digit at a time (times per character) over a red bar that grows
        with each digit. exit = t: blurs back and fades (the next layer passing in front)."""
        id = uid("yr"); n = len(text)
        digs = "".join(f'<span id="{id}d{i}" class="yrd" style="opacity:0">{esc(c)}</span>' for i, c in enumerate(text))
        self._place(f'<div class="abs" style="left:{x - 540}px;top:{y}px;width:{W}px;text-align:center"><div id="{id}" class="yr" style="font-size:{size}px">'
                    f'<span class="yrt">{digs}</span><div id="{id}b" class="ybar" style="transform:scaleX(0)"></div></div></div>', z, top)
        for i, t in enumerate(times):
            self.fromto(f"#{id}d{i}", t, 0.16, {"opacity": 0, "filter": "blur(10px)", "y": 18}, {"opacity": 1, "filter": "blur(0px)", "y": 0}, "power2.out")
            self.to(f"#{id}b", t, 0.18, "power2.out", scaleX=round((i + 1) / n, 3))
            sfx("key", t, 0.5)
        if exit:
            self.to("#" + id, exit, 0.5, "power2.in", opacity=0, scale=0.85, filter="blur(14px)")
        return "#" + id

    def sticker(self, text, x, y, t, rot=-3, size=40, z=70, top=False, seed=3):
        """Torn yellow paper strip with heavy red caps (a name). x = centre."""
        id = uid("st"); rnd = random.Random(seed); pts = []
        for i in range(19): pts.append(f"{i * 100 / 18:.1f}% {rnd.uniform(0, 9):.1f}%")
        for i in range(10): pts.append(f"{100 - rnd.uniform(0, 2.5):.1f}% {i * 100 / 9:.1f}%")
        for i in range(19): pts.append(f"{100 - i * 100 / 18:.1f}% {100 - rnd.uniform(0, 9):.1f}%")
        for i in range(10): pts.append(f"{rnd.uniform(0, 2.5):.1f}% {100 - i * 100 / 9:.1f}%")
        self._place(f'<div class="abs" style="left:{x - 540}px;top:{y}px;width:{W}px;text-align:center"><div id="{id}" class="stk" style="font-size:{size}px;opacity:0">'
                    f'<div class="stkp" style="clip-path:polygon({",".join(pts)})">{esc(text)}</div></div></div>', z, top)
        self.fromto("#" + id, t, 0.32, {"opacity": 0, "scale": 1.6, "rotation": rot - 10}, {"opacity": 1, "scale": 1, "rotation": rot}, "back.out(2.2)")
        sfx("pop", t, 0.5)
        return "#" + id

    def title(self, lines, x, y, t, cps=14, size=118, z=0, top=False):
        """Heavy rounded white caps typed letter by letter (two lines stacked). x = centre."""
        id = uid("tt"); k = 0; rows = []
        for ln in lines:
            sp = []
            for ch in ln:
                sp.append(f'<span id="{id}c{k}" style="opacity:0;display:inline-block">{esc(ch) if ch != " " else "&nbsp;"}</span>'); k += 1
            rows.append("".join(sp))
        self._place(f'<div class="abs" style="left:{x - 540}px;top:{y}px;width:{W}px;text-align:center"><div id="{id}" class="ttl" style="font-size:{size}px">{"<br>".join(rows)}</div></div>', z, top)
        for i in range(k):
            ti = t + i / cps
            self.fromto(f"#{id}c{i}", ti, 0.12, {"opacity": 0, "scale": 1.5, "filter": "blur(6px)"}, {"opacity": 1, "scale": 1, "filter": "blur(0px)"}, "power2.out")
        sfx("type", t, 0.35, round(k / cps, 2))
        return "#" + id

    def label(self, text, x, y, t, size=54, z=10, top=False, color="#fff"):
        """A floating white sans label (feature words beside or on the object). x, y = its top-left."""
        id = uid("lb")
        self._place(f'<div id="{id}" class="abs lbl" style="left:{x}px;top:{y}px;font-size:{size}px;color:{color};opacity:0">{esc(text)}</div>', z, top)
        self.fromto("#" + id, t, 0.35, {"opacity": 0, "filter": "blur(10px)", "y": 12, "scale": 0.9}, {"opacity": 1, "filter": "blur(0px)", "y": 0, "scale": 1}, "power2.out")
        sfx("pop", t, 0.4)
        return "#" + id

    def serif_seq(self, words, times, x=540, y=900, size=104, z=0, top=True, hold=None):
        """Serif italic words that replace each other in the same spot, one per spoken word (x = centre)."""
        id = uid("sq"); hs = []
        for i, w in enumerate(words):
            hs.append(f'<div class="abs" style="left:{x - 540}px;top:{y}px;width:{W}px;text-align:center"><span id="{id}w{i}" class="srf" style="font-size:{size}px;opacity:0">{esc(w)}</span></div>')
        self._place("".join(hs), z, top)
        for i, t in enumerate(times):
            self.fromto(f"#{id}w{i}", t, 0.18, {"opacity": 0, "filter": "blur(10px)", "scale": 1.15}, {"opacity": 1, "filter": "blur(0px)", "scale": 1}, "power2.out")
            end = times[i + 1] if i + 1 < len(times) else (hold or t + 0.8)
            self.to(f"#{id}w{i}", end, 0.08, "none", opacity=0)
        return "#" + id

    def wall_label(self, text, x, y, t, cps=16, size=78, z=0, top=False, color="#151515"):
        """Black serif italic label typed in letter by letter on a wall (x, y = top-left)."""
        id = uid("wl")
        sp = "".join(f'<span id="{id}c{i}" style="opacity:0">{esc(c) if c != " " else "&nbsp;"}</span>' for i, c in enumerate(text))
        self._place(f'<div id="{id}" class="abs srf" style="left:{x}px;top:{y}px;font-size:{size}px;color:{color};text-shadow:none">{sp}</div>', z, top)
        for i in range(len(text)):
            self.set(f"#{id}c{i}", t + i / cps, opacity=1)
        sfx("type", t, 0.3, round(len(text) / cps, 2))
        return "#" + id

    def caption(self, words, times, x, y, size=46, rot=-3, z=20, top=False, end=None):
        """Small white words appearing one by one along a slanted line, each lit by a translucent highlight box
        while it is spoken."""
        id = uid("cp")
        sp = " ".join(f'<span id="{id}w{i}" class="cw" style="opacity:0">{esc(w)}</span>' for i, w in enumerate(words))
        self._place(f'<div id="{id}" class="abs cap" style="left:{x}px;top:{y}px;font-size:{size}px;rotate:{rot}deg">{sp}</div>', z, top)
        for i, t in enumerate(times):
            self.fromto(f"#{id}w{i}", t, 0.2, {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0, "backgroundColor": "rgba(255,255,255,0.32)"}, "power2.out")
            nxt = times[i + 1] if i + 1 < len(times) else (end or t + 0.6)
            self.to(f"#{id}w{i}", nxt, 0.2, "power1.out", backgroundColor="rgba(255,255,255,0)")
        return "#" + id

    def scatter(self, words, t_collapse=None, size=58):
        """Words scattered in depth (each its own plane): words = [(text, x, y, z, t)]. With the camera rolling and
        dollying they drift apart with parallax; at t_collapse they all fall into the centre."""
        for txt, x, y, z, t in words:
            id = uid("sc")
            self.depth(f'<div id="{id}" class="abs lbl" style="left:{x}px;top:{y}px;font-size:{size}px;opacity:0">{esc(txt)}</div>', z)
            self.fromto("#" + id, t, 0.3, {"opacity": 0, "filter": "blur(10px)", "scale": 0.7}, {"opacity": 1, "filter": "blur(0px)", "scale": 1}, "power2.out")
            sfx("pop", t, 0.3)
            if t_collapse:
                self.to("#" + id, t_collapse, 0.4, "power3.in", x=540 - x - 40, y=960 - y, scale=0.1, opacity=0)
        if t_collapse: sfx("impact", t_collapse + 0.3, 0.55)

    def letter_pop(self, word, x, y, t, stagger=0.07, size=170, rot=9, t_level=None, z=0, top=False, seed=4):
        """Heavy rounded caps whose letters pop one by one at odd angles, tilted; at t_level the word levels out."""
        id = uid("lp"); rnd = random.Random(seed)
        sp = "".join(f'<span id="{id}c{i}" style="opacity:0;display:inline-block">{esc(c)}</span>' for i, c in enumerate(word))
        self._place(f'<div class="abs" style="left:{x - 540}px;top:{y}px;width:{W}px;text-align:center"><div id="{id}" class="ttl" style="font-size:{size}px;display:inline-block">{sp}</div></div>', z, top)
        self.set("#" + id, t - 0.2, rotation=rot)
        for i in range(len(word)):
            r = rnd.uniform(-40, 40)
            self.fromto(f"#{id}c{i}", t + i * stagger, 0.3, {"opacity": 0, "scale": 0.1, "rotation": r, "y": -40}, {"opacity": 1, "scale": 1, "rotation": round(r * 0.15, 1), "y": 0}, "back.out(2.4)")
            sfx("pop", t + i * stagger, 0.35)
        tl_ = t_level or t + len(word) * stagger + 0.5
        for i in range(len(word)): self.to(f"#{id}c{i}", tl_, 0.35, "power2.out", rotation=0)
        self.to("#" + id, tl_, 0.45, "power2.out", rotation=0)
        return "#" + id

    def glass_pill(self, text, x, y, t, cps=18, w=820, h=140, size=50, z=0, top=True):
        """Frosted glass search pill (x = centre) that opens at t and types the text, with a white search button."""
        id = uid("gp")
        self._place(f'<div class="abs" style="left:{x - 540}px;top:{y}px;width:{W}px;text-align:center"><div id="{id}" class="gls" style="width:{w}px;height:{h}px;border-radius:{h / 2}px;opacity:0">'
                    f'<span id="{id}t" class="glt" style="font-size:{size}px"></span><span id="{id}c" class="glt" style="font-size:{size}px;font-weight:300">|</span>'
                    f'<div class="glb" style="width:{h * 0.74:.0f}px;height:{h * 0.74:.0f}px"><svg viewBox="0 0 24 24" width="55%" height="55%"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="#333" stroke-width="2.4"/><line x1="15.5" y1="15.5" x2="21" y2="21" stroke="#333" stroke-width="2.6" stroke-linecap="round"/></svg></div></div></div>', z, top)
        self.fromto("#" + id, t, 0.42, {"opacity": 0, "scaleX": 0.25, "scaleY": 0.6, "filter": "blur(8px)"}, {"opacity": 1, "scaleX": 1, "scaleY": 1, "filter": "blur(0px)"}, "back.out(1.6)")
        self.tl(f'typeText("#{id}t", {J(text)}, {round(t + 0.35, 3)}, {cps});')
        self.tl(f'tl.to("#{id}c", {{ opacity: 0, duration: 0.01, repeat: 13, yoyo: true, repeatDelay: 0.25 }}, {self.T(t + 0.35)});')
        sfx("swish", t, 0.5); sfx("type", t + 0.35, 0.35, round(len(text) / cps, 2))
        return "#" + id

    def html(self, h, z=0, top=False): self._place(h, z, top)

    # ---------------------------------------------------------------- moments
    def clouds(self, src, t, dur=0.55):
        """The opening: white clouds fill the frame and roll up and away like fog, revealing the scene."""
        id = uid("cl")
        self.add(f'<img id="{id}" class="abs" src="{src}" style="left:-80px;top:-140px;width:1240px;height:2200px;object-fit:cover;z-index:90;filter:brightness(1.15)">', True)
        self.fromto("#" + id, t, dur, {"y": 0, "scale": 1, "opacity": 1, "filter": "blur(0px) brightness(1.15)"},
                    {"y": -1500, "scale": 1.7, "opacity": 0, "filter": "blur(18px) brightness(1.4)"}, "power2.in")
        sfx("cloud", max(0, t - 0.15), 0.6)

    def flash(self, t, color="#fff", dur=0.35, peak=1.0, z=95):
        id = uid("fl")
        self.add(f'<div id="{id}" class="abs full" style="background:{color};opacity:0;z-index:{z}"></div>', True)
        self.fromto("#" + id, t, dur, {"opacity": peak}, {"opacity": 0}, "power2.out")

    def write(self):
        dur = round(self.t1 + self.post - self.s0, 3)
        doc = f'''<template>
  <style>
    @font-face {{ font-family: "Playfair"; src: url("assets/fonts/PlayfairDisplay-Italic.ttf") format("truetype"); font-weight: 400 900; font-style: italic; }}
    @font-face {{ font-family: "Lilita"; src: url("assets/fonts/LilitaOne-Regular.ttf") format("truetype"); }}
    @font-face {{ font-family: "Inter"; src: url("assets/fonts/Inter.ttf") format("truetype"); font-weight: 100 900; }}
    @font-face {{ font-family: "Barlow"; src: url("assets/fonts/BarlowCondensed-BlackItalic.ttf") format("truetype"); }}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: transparent; font-family: "Inter", sans-serif; -webkit-font-smoothing: antialiased; }}
{CSS}
  </style>
  <div id="root" data-composition-id="{self.name}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
    <div class="tr" id="{self.name}-tr" style="background:{self.bg}">
      <div class="stage">
        <div class="cam" id="{self.name}-cam">
{chr(10).join("          " + h for h in self.cam_html)}
        </div>
      </div>
{chr(10).join("      " + h for h in self.top_html)}
    </div>
  </div>
  <script>
    (function () {{
      const S0 = {self.s0};
      const T = (t) => Math.max(0, +(t - S0).toFixed(3));
      const TF = (t) => Math.max(0.034, T(t));   // a fromTo on a scene's very first frame is skipped by the renderer's seek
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
    .full {{ left: 0; top: 0; width: 1080px; height: 1920px; }}
    .tr {{ position: absolute; inset: 0; overflow: hidden; transform-origin: 50% 50%; }}
    .stage {{ position: absolute; inset: 0; perspective: {P}px; perspective-origin: 50% 50%; }}
    .cam {{ position: absolute; inset: 0; transform-style: preserve-3d; transform-origin: 50% 50%; }}
    .dz {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-style: preserve-3d; transform-origin: 50% 50%; }}
    .frm {{ box-sizing: border-box; transform-origin: 50% 50%; }}
    .frm .lip {{ position: relative; box-shadow: inset 0 0 0 1px rgba(0,0,0,.5); }}
    .frm.gold {{ background: linear-gradient(135deg,#5e4211 0%,#f3d47a 14%,#9b6d1f 28%,#ffe9a6 42%,#8a6119 58%,#e7c35f 74%,#6e4d14 88%,#d9b257 100%);
                box-shadow: inset 0 0 0 3px #4a3209, inset 0 0 0 9px #c99b3c, inset 0 0 0 12px #3c2706, inset 0 0 22px 10px rgba(60,35,5,.55); }}
    .frm.gold .lip {{ outline: 6px solid #2e1f07; box-shadow: 0 0 0 10px #b98b33, inset 0 0 18px rgba(0,0,0,.5); }}
    .frm.wood {{ background: linear-gradient(160deg,#b9561e 0%,#e8893c 30%,#c5662a 55%,#f09a4c 75%,#a64818 100%); box-shadow: inset 0 0 0 2px rgba(80,25,5,.6), inset 0 0 10px rgba(80,25,5,.5); }}
    .frm.dark {{ background: linear-gradient(160deg,#1c1612,#3a2c22 40%,#15100c); box-shadow: inset 0 0 0 2px #000; }}
    .frm.shd {{ filter: drop-shadow(14px 34px 34px rgba(0,0,0,.55)); }}
    .frm .hot {{ position: absolute; inset: 0; background: radial-gradient(ellipse 70% 55% at 50% 0%, rgba(255,226,170,.55) 0%, rgba(255,210,150,.18) 45%, rgba(0,0,0,0) 75%); mix-blend-mode: screen; pointer-events: none; }}
    .pht {{ background: #f4f1ea; padding: 14px 14px 18px; box-shadow: 0 16px 34px rgba(0,0,0,.55); transform-origin: 50% 50%; }}
    .bok {{ border-radius: 50%; background: radial-gradient(circle, rgba(255,255,255,.95) 0%, rgba(220,235,255,.55) 40%, rgba(255,255,255,0) 70%); }}
    .stp {{ display: inline-block; font-family: "Barlow", sans-serif; text-transform: uppercase; line-height: 1; padding: 6px 26px 2px; border: 9px solid; border-radius: 14px;
           mix-blend-mode: multiply; letter-spacing: 0.02em; filter: blur(0.6px) contrast(1.2); }}
    .mag {{ border: 7px solid rgba(255,255,255,.92); box-shadow: 0 0 0 5px rgba(255,40,40,.95), 0 0 46px 16px rgba(255,30,30,.7), inset 0 0 26px rgba(255,255,255,.55); background-color: #ddd; filter: contrast(1.35) brightness(1.05); }}
    .fcard {{ width: 330px; height: 400px; border-radius: 34px; background: linear-gradient(160deg,#3a3ad8,#2420a8); border: 9px solid #8f8cff;
             box-shadow: 0 0 34px rgba(110,110,255,.6), 0 20px 30px rgba(0,0,0,.5); clip-path: polygon(0 0, 78% 0, 100% 18%, 100% 100%, 0 100%); text-align: center; color: #c8c6ff; }}
    .fcard .fg {{ font-family: "Lilita", sans-serif; font-size: 170px; line-height: 1; margin-top: 52px; color: #c9c7ff; }}
    .fcard .fl {{ font-family: "Lilita", sans-serif; font-size: 64px; letter-spacing: .04em; }}
    .hks {{ text-align: center; line-height: 0.9; }}
    .hk {{ white-space: nowrap; }}
    .hk.lead {{ font-family: "Playfair", serif; font-style: italic; font-weight: 700; font-size: 50px; color: #fff; text-shadow: 0 4px 14px rgba(0,0,0,.6); margin-bottom: -12px; }}
    .hk.key {{ font-family: "Playfair", serif; font-style: italic; font-weight: 900; font-size: 190px; letter-spacing: -0.03em; color: transparent; -webkit-background-clip: text; background-clip: text;
              background-image: linear-gradient(180deg,#ff4a3a 0%,#e8141c 55%,#a80c12 100%); filter: drop-shadow(0 8px 0 rgba(40,0,0,.45)) drop-shadow(0 14px 22px rgba(0,0,0,.55)); padding: 0 0.08em; }}
    .hk.mid {{ font-family: "Inter", sans-serif; font-weight: 400; font-size: 34px; color: #fff; text-shadow: 0 3px 12px rgba(0,0,0,.7); margin: 6px 0 4px; }}
    .hk.end {{ font-family: "Playfair", serif; font-style: italic; font-weight: 900; font-size: 120px; letter-spacing: -0.03em; color: #fff; text-shadow: 0 8px 0 rgba(0,0,0,.35), 0 12px 26px rgba(0,0,0,.6); padding: 0 0.06em; }}
    .yr {{ position: relative; display: inline-block; font-family: "Barlow", sans-serif; line-height: 1; letter-spacing: -0.01em; }}
    .yrt {{ padding: 0 0.06em; }}
    .yrd {{ display: inline-block; color: transparent; -webkit-background-clip: text; background-clip: text; background-image: linear-gradient(180deg,#fffaf0 0%,#f1e6cf 50%,#c9b48e 100%);
           text-shadow: none; padding: 0 0.01em; }}
    .yr {{ filter: drop-shadow(0 8px 14px rgba(0,0,0,.45)); }}
    .ybar {{ position: absolute; left: 4%; right: 4%; bottom: -0.1em; height: 0.085em; background: {RED}; transform-origin: 0 50%; box-shadow: 0 4px 10px rgba(0,0,0,.4); }}
    .stk {{ display: inline-block; filter: drop-shadow(0 8px 12px rgba(0,0,0,.4)); }}
    .stkp {{ background: linear-gradient(180deg,#ffe04a,#ffd000 60%,#f5c400); color: #d6121b; font-family: "Lilita", sans-serif; letter-spacing: .03em; padding: 22px 46px 18px; white-space: nowrap; }}
    .ttl {{ font-family: "Lilita", sans-serif; color: #fff; line-height: 0.95; letter-spacing: 0.01em; text-shadow: 0 8px 22px rgba(0,0,0,.55); white-space: nowrap; }}
    .lbl {{ font-family: "Inter", sans-serif; font-weight: 500; color: #fff; letter-spacing: -0.02em; white-space: nowrap; text-shadow: 0 3px 14px rgba(0,0,0,.6); transform-origin: 0 50%; }}
    .srf {{ font-family: "Playfair", serif; font-style: italic; font-weight: 600; color: #fff; white-space: nowrap; display: inline-block; text-shadow: 0 6px 22px rgba(0,0,0,.6); }}
    .cap {{ font-family: "Inter", sans-serif; font-weight: 600; color: #fff; white-space: nowrap; transform-origin: 0 50%; letter-spacing: -0.01em; }}
    .cw {{ display: inline-block; padding: 2px 10px; border-radius: 8px; text-shadow: 0 2px 10px rgba(0,0,0,.45); }}
    .gls {{ display: inline-flex; align-items: center; justify-content: flex-start; position: relative; padding-left: 52px; box-sizing: border-box;
           background: linear-gradient(180deg,rgba(255,255,255,.34),rgba(255,255,255,.14)); border: 3px solid rgba(255,255,255,.6);
           box-shadow: inset 0 2px 0 rgba(255,255,255,.55), inset 0 -10px 24px rgba(255,255,255,.12), 0 18px 40px rgba(0,0,0,.45); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); }}
    .glt {{ font-family: "Inter", sans-serif; font-weight: 500; color: #fff; white-space: pre; letter-spacing: -0.02em; text-shadow: 0 2px 8px rgba(0,0,0,.35); }}
    .glb {{ position: absolute; right: 13px; top: 50%; margin-top: -0.37em; border-radius: 50%; background: #f2f2f2; display: flex; align-items: center; justify-content: center; box-shadow: 0 4px 12px rgba(0,0,0,.3); }}'''

LIBJS = '''      const typeText = (sel, text, t0, cps) => {
        const el = document.querySelector(sel); if (!el) return;
        const n = text.length, d = n / cps; const o = { k: 0 };
        tl.fromTo(o, { k: 0 }, { k: n, duration: d, ease: "none", immediateRender: false, onUpdate: () => { el.textContent = text.slice(0, Math.round(o.k)); } }, T(t0));
      };'''


# ====================================================================== transitions (join two scenes)
def _overlap(a, b, t, before, after):
    """b starts `before` s ahead of t (its pre-roll); a runs on `after` s past t."""
    b.pre = max(b.pre, round(b.t0 - (t - before), 3)); a.post = max(a.post, round(t + after - a.t1, 3))


def cut(a, b, t=None, sound="whoosh", vol=0.45):
    """Hard cut (the reference's most common join), with a soft whoosh under it."""
    t = b.t0 if t is None else t
    if sound: sfx(sound, t - 0.18, vol)


def zoom_through(a, b, t, cx, cy, dur=0.55, z=94):
    """A glowing white square opens at (cx, cy) in the current shot and grows to fill the frame, showing the next
    shot inside it; lands with a white flash."""
    _overlap(a, b, t - dur, 0, dur)
    s = 24
    b.fromto(".tr", t - dur, dur, {"clipPath": f"inset({cy - s}px {W - cx - s}px {H - cy - s}px {cx - s}px)"}, {"clipPath": "inset(0px 0px 0px 0px)"}, "power3.in")
    b.fromto(".cam", t - dur, dur + 0.5, {"scale": 1.35}, {"scale": 1}, "power3.out")
    g = uid("zg")
    a.add(f'<div id="{g}" class="abs" style="left:{cx - 30}px;top:{cy - 30}px;width:60px;height:60px;z-index:{z};opacity:0;background:#fff;'
          f'box-shadow:0 0 30px 14px rgba(255,255,255,.95),0 0 90px 40px rgba(255,255,255,.6)"></div>', True)
    a.fromto("#" + g, t - dur - 0.12, 0.14, {"opacity": 0, "scale": 0.2}, {"opacity": 1, "scale": 0.8}, "power2.out")
    a.to("#" + g, t - dur + 0.02, dur, "power3.in", scale=40)
    b.flash(t, "#fff", 0.4, 0.9)
    sfx("whiteout", t - 0.6, 0.6); sfx("impact", t, 0.55)


def flare(a, b, t, dur=0.7):
    """Cross-dissolve through a warm lens flare."""
    _overlap(a, b, t - dur / 2, 0, dur)
    b.fromto(".tr", t - dur / 2, dur, {"opacity": 0}, {"opacity": 1}, "sine.inOut")
    f = uid("lf")
    b.add(f'<div id="{f}" class="abs full" style="z-index:93;opacity:0;mix-blend-mode:screen;background:radial-gradient(circle at 70% 30%, rgba(255,250,235,1) 0%, rgba(255,215,160,.75) 12%, rgba(255,170,90,.25) 32%, rgba(0,0,0,0) 60%),'
          f'linear-gradient(100deg, rgba(0,0,0,0) 40%, rgba(255,230,200,.35) 50%, rgba(0,0,0,0) 60%)"></div>', True)
    b.fromto("#" + f, t - dur / 2, dur / 2, {"opacity": 0, "x": -120}, {"opacity": 1, "x": 0}, "sine.in")
    b.to("#" + f, t, dur * 0.8, "sine.out", opacity=0, x=120)
    sfx("shimmer", t - dur / 2, 0.5)


def pull_back(a, b, t, dur=0.75, side=620, scale=0.32, hold=None):
    """The camera pulls back: the current shot shrinks into a small glowing square in the middle of the next world,
    stays there (a glowing window) until `hold`, then shrinks away."""
    hold = hold or t + dur + 1.0
    _overlap(a, b, t, 0, hold + 0.35 - t)
    a.zboost = 3
    ins_x = (W - side) / 2; ins_y = (H - side) / 2
    a.fromto(".tr", t, dur, {"clipPath": "inset(0px 0px 0px 0px)", "scale": 1}, {"clipPath": f"inset({ins_y:.0f}px {ins_x:.0f}px {ins_y:.0f}px {ins_x:.0f}px)", "scale": scale}, "power3.inOut")
    a.to(".tr", hold, 0.3, "power2.in", scale=0.0, opacity=0)
    g = uid("pg"); sq = side * scale
    b.add(f'<div class="abs" style="left:0;top:{H / 2 - sq / 2:.0f}px;width:{W}px;text-align:center;z-index:5"><div id="{g}" style="display:inline-block;width:{sq:.0f}px;height:{sq:.0f}px;opacity:0;'
          f'box-shadow:0 0 0 6px #fff,0 0 60px 26px rgba(255,255,255,.75),0 0 220px 120px rgba(255,255,255,.28)"></div></div>', False)
    b.fromto("#" + g, t + dur * 0.55, 0.3, {"opacity": 0}, {"opacity": 1}, "power2.out")
    b.to("#" + g, hold, 0.3, "power2.in", scale=0.0, opacity=0)
    sfx("whoosh", t, 0.55); sfx("shimmer", t + dur * 0.6, 0.4)
    return "#" + g


def whip(a, b, t, direction="left", dur=0.32):
    """Whip pan: both shots streak sideways with heavy horizontal blur."""
    _overlap(a, b, t, 0, dur)
    s = -1 if direction == "left" else 1
    b.fromto(".tr", t, dur, {"x": -s * 1080, "filter": "blur(22px)"}, {"x": 0, "filter": "blur(0px)"}, "power3.out")
    a.to(".tr", t, dur * 0.8, "power2.in", x=s * 1080, filter="blur(22px)")
    sfx("whoosh", t - 0.08, 0.6)


# ====================================================================== root
def build(music="assets/music/music.wav", music_vol=0.5, voice="assets/voice/voice.wav", sfx_gain=1.0):
    for s in SCENES: s.write()
    hosts = "\n".join(f'      <div id="h-{s.name}" class="host" data-composition-id="{s.name}" data-composition-src="compositions/{s.name}.html" data-start="{s.s0}" '
                      f'data-duration="{round(s.t1 + s.post - s.s0, 3)}" data-track-index="{10 + i}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{10 + i + s.zboost}"></div>'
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
