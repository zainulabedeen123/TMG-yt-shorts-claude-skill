"""Talking-head layer for Pop Type: the presenter's face as a framed card, a split card, a circle or hidden,
B-roll cards, overlay scenes on top of the face, an Instagram-style POV text box and a blurred face background.

Layers (z-index), bottom to top:
  5    #facebg          blurred, darkened copy of the face video (fills the sides around the framed card)
  10+  opaque Pop Type scenes (P.Scene with a world): graphics in the TOP part of a split, or full-screen
  60   B-roll cards     .brc (video or photo, Ken Burns, gradient)
  100  #facewrap        the face video, clipped by an animated inset() clip-path
  101  rings            white edges for the framed card, split card and circle
  200+ overlay scenes   transparent Pop Type scenes (words over the face or over a B-roll card)
  260  #pov             the POV text box

Use from a build script (see build.py / build_example.py):
    import pop as P, beats as B, face as FC
    P.setup(OUT, "short", words="assets/words.json", dur=DUR)
    FC.setup(vlen=49.349)                         # length of assets/face/th_reel.mp4
    FC.F(0, "full", 0); FC.F(4.1, "circle")       # face layout keyframes
    FC.ring("circ", 4.5, 6.9)                     # edge for that layout
    FC.bg(0, 4.25)                                # blurred background while the face is a framed card
    FC.broll("london", "assets/broll/london.mp4", 4.06, 7.2)
    s = FC.overlay("hook", 0, 2.2)                # words over the face
    ...
    n, nsfx = P.build(music_vol=0.08)
    FC.inject(OUT)                                # MUST run after P.build()

Only 9:16 (short) is supported. The face video is a 1920x1080 landscape talking head (60 fps).
"""
import os, json
import pop as P

W, H = 1080, 1920
SPLIT_TOP, CIRC_TOP, LOW_TOP, CARD_TOP = 0, 110, 740, 470     # where scenes put their stage (see top())

# clip insets (top, right, bottom, left, radius) in the 1080x1920 frame
CARD = (940, 40, 170, 40, 44)            # split card, bottom half (1000 x 810)
CIRC = (1180, 330, 320, 330, 210)        # circle, d=420, centre (540, 1390)
FULL = (210, 40, 310, 40, 48)            # framed "full" card 1000 x 1400
GEOM = dict(CARD=CARD, CIRC=CIRC, FULL=FULL)

VLEN = None; SRC = "assets/face/th_reel.mp4"; POV = None
FJS, BR_HTML, BR_JS = [], [], []
MODES = {}

SCRIM = (".w-low{background:linear-gradient(180deg,rgba(0,0,0,0) 50%,rgba(0,0,0,0.38) 66%,rgba(0,0,0,0.62) 82%,rgba(0,0,0,0.5) 100%)}"
         " .w-none{background:transparent}")
SHADOW = ".wi{text-shadow:0 4px 18px rgba(0,0,0,0.5),0 1px 3px rgba(0,0,0,0.35)}"


def setup(vlen, src="assets/face/th_reel.mp4", face_x=960, face_y=315):
    """vlen = face video length (s). face_x/face_y = where the face (between the eyes) sits in the 1920x1080 source.
    The defaults fit a centred, head-and-shoulders webcam/studio shot."""
    global VLEN, SRC, POV
    VLEN, SRC, POV = vlen, src, None
    FJS.clear(); BR_HTML.clear(); BR_JS.clear(); MODES.clear()
    fx, dy = face_x, 315 - face_y

    def m(c, s, y0):
        return dict(c=c, s=s, x=540 - fx * s, y=y0 + dy * s)
    MODES.update({
        "full":   m(FULL, 1.30, 210),                       # framed card, head + shoulders + mic
        "full2":  m(FULL, 1.38, 175),                       # end of the slow push-in
        "punch":  m(FULL, 1.60, 600 - 330 * 1.60),          # hard punch-in inside the frame
        "split":  m(CARD, 1.00, 920),                       # bottom card of a split
        "circle": m(CIRC, 0.58, 1365 - 300 * 0.58),         # small circle low in the frame
        "hide_c": m((1390, 540, 530, 540, 0), 0.58, 1365 - 300 * 0.58),   # circle shrinks to a point
        "hide_s": m((1920, 40, 0, 40, 44), 1.00, 920 + 980),               # card slides out at the bottom
    })
    for v in MODES.values():
        t_, r_, b_, l_, rad = v["c"]; v["clip"] = f"inset({t_}px {r_}px {b_}px {l_}px round {rad}px)"
    FJS.extend([
        f'const FM = {json.dumps({k: dict(clip=v["clip"], s=v["s"], x=round(v["x"], 1), y=round(v["y"], 1)) for k, v in MODES.items()})};',
        'function fset(t, m) { const M = FM[m]; tl.set("#face", { clipPath: M.clip }, t); tl.set("#facemov", { x: M.x, y: M.y, scale: M.s }, t); }',
        'function fto(t, m, d, e) { const M = FM[m]; tl.to("#face", { clipPath: M.clip, duration: d, ease: e }, t); tl.to("#facemov", { x: M.x, y: M.y, scale: M.s, duration: d, ease: e }, t); }',
        'tl.set("#ring-circ, #ring-card, #ring-full, #facebg", { opacity: 0, scale: 1 }, 0);',
        'function ring(id, t0, t1) { tl.fromTo(id, { opacity: 0, scale: 0.96 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power2.out", immediateRender: true }, t0); tl.to(id, { opacity: 0, duration: 0.12 }, t1); }'])


# ------------------------------------------------------------------ face keyframes
def F(t, mode, d=0.45, e="power3.inOut", snd=True):
    """Move the face to a layout at t. d=0 is a hard cut (punch-in); otherwise a morph with a swish."""
    if d == 0:
        FJS.append(f'fset({t}, "{mode}");')
    else:
        FJS.append(f'fto({t}, "{mode}", {d}, "{e}");')
        if snd: P.sfx("swish", t, 0.22)


def push(t0, d, frm="full", to="full2"):
    """Slow linear push-in between two layouts (the opening hook)."""
    FJS.append(f'tl.fromTo("#facemov", {{ x: FM.{frm}.x, y: FM.{frm}.y, scale: FM.{frm}.s }}, {{ x: FM.{to}.x, y: FM.{to}.y, scale: FM.{to}.s, '
               f'duration: {d}, ease: "none", immediateRender: false }}, {t0});')


def ring(kind, t0, t1):
    """White edge around the current layout: kind = full | card | circ. Show it once the morph has landed."""
    FJS.append(f'ring("#ring-{kind}", {t0}, {t1});')


def bg(a, b):
    """Blurred face background from a to b. Use it whenever the face is the framed 'full' card."""
    FJS.append(f'tl.fromTo("#facebg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power1.out", immediateRender: false }}, {a}); '
               f'tl.to("#facebg", {{ opacity: 0, duration: 0.3 }}, {round(b - 0.3, 3)});')


def pov(text_html, t0=0.12, t1=3.86, top=268, fs=44):
    """Instagram 'Classic' text box (white box, black text) on the top edge of the opening framed card.
    Keep it to 2 short lines that SET UP the video; never repeat what the voice says. Use <br> for the line break."""
    global POV
    POV = dict(text=text_html, top=top, fs=fs)
    FJS.append(f'tl.fromTo("#pov", {{ opacity: 0, scale: 0.86, y: -10 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.32, ease: "back.out(2)", immediateRender: true }}, {t0}); '
               f'tl.to("#pov", {{ opacity: 0, y: -14, duration: 0.22, ease: "power2.in" }}, {t1});')
    P.sfx("bubble", t0, 0.28)


# ------------------------------------------------------------------ B-roll cards
BOX = dict(x=40, y=170, w=1000, h=940)      # default card: top part of the frame, above a face circle


def broll(bid, src, t0, t1, mstart=0.0, box=None, kb=(1.0, 1.1), img=False, enter=0.5, leave=0.3, grad=True, src_w=1920, src_h=1080):
    """A rounded B-roll card (video, or a photo with img=True) that blurs in, drifts (Ken Burns kb=(from, to)) and blurs out.
    leave=0 cuts it on t1 (use when the next thing covers it). Low-res photos: give a smaller box."""
    b = dict(BOX, **(box or {}))
    sc = max(b["w"] / src_w, b["h"] / src_h) * 1.01
    st = f'position:absolute;left:50%;top:50%;width:{src_w}px;height:{src_h}px;transform:translate(-50%,-50%) scale({sc:.4f})'
    if img:
        media = f'<img id="v-{bid}" class="clip" src="{src}" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="41" alt="" style="{st}">'
    else:
        media = (f'<video id="v-{bid}" class="clip" src="{src}" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-media-start="{mstart}" '
                 f'data-track-index="41" muted playsinline style="{st}"></video>')
    g = ('<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0.12) 0%,rgba(0,0,0,0) 30%,rgba(0,0,0,0) 52%,rgba(0,0,0,0.72) 100%)"></div>'
         if grad else "")
    BR_HTML.append(f'      <div id="br-{bid}" class="brc" style="left:{b["x"]}px;top:{b["y"]}px;width:{b["w"]}px;height:{b["h"]}px;opacity:0">'
                   f'<div id="brk-{bid}" class="brk">{media}</div>{g}<div class="brl"></div></div>')
    BR_JS.append(f'tl.fromTo("#br-{bid}", {{ opacity: 0, scale: 0.9, y: 60, filter: "blur(18px)" }}, {{ opacity: 1, scale: 1, y: 0, filter: "blur(0px)", duration: {enter}, ease: "expo.out", immediateRender: true }}, {t0});')
    BR_JS.append(f'tl.fromTo("#brk-{bid}", {{ scale: {kb[0]} }}, {{ scale: {kb[1]}, duration: {round(t1 - t0, 3)}, ease: "none", immediateRender: true }}, {t0});')
    if leave:
        BR_JS.append(f'tl.to("#br-{bid}", {{ opacity: 0, scale: 0.95, filter: "blur(14px)", duration: {leave}, ease: "power2.in" }}, {round(t1 - leave, 3)});')
    else:
        BR_JS.append(f'tl.set("#br-{bid}", {{ opacity: 0 }}, {t1});')
    P.sfx("whoosh", t0 - 0.05, 0.32)


# ------------------------------------------------------------------ scene helpers
def top(s, y):
    """Re-anchor a Pop Type scene's 1080 stage: y=SPLIT_TOP puts it in the top half above a split card."""
    s.style(f"#cam{{top:{y}px !important}}")
    return s


def overlay(name, t0, t1, y=LOW_TOP, world="low", enter=None, exit=None, drift=1.0):
    """Transparent scene ABOVE the face (z 200). world='low' adds a dark scrim at the bottom for words over the chest;
    world='none' for words over a B-roll card (y=CARD_TOP). Lines inside use y=478 / 590 (stage coordinates)."""
    s = P.Scene(name, t0, t1, world=world, z=200, enter=enter, exit=exit, drift=drift)
    s.style(SCRIM + SHADOW)
    return top(s, y)


def base(name, t0, t1, world="navy"):
    """Plain opaque world behind a B-roll card + face circle."""
    return P.Scene(name, t0, t1, world=world, enter=None, exit=None, drift=1.0)


# ------------------------------------------------------------------ write the layers into index.html
def inject(out):
    """Call once, after P.build(). Adds CSS, the B-roll cards, the face, the rings and the POV box, and the face/B-roll timeline."""
    idx = os.path.join(out, "index.html")
    h = open(idx, encoding="utf-8").read()
    css = """      .brc { position: absolute; z-index: 60; border-radius: 44px; overflow: hidden; box-shadow: 0 30px 70px rgba(0,0,0,0.5); }
      .brk { position: absolute; inset: 0; transform-origin: 50% 50%; }
      .brl { position: absolute; inset: 0; border-radius: 44px; box-shadow: inset 0 0 0 2px rgba(255,255,255,0.22); }
      #facewrap { position: absolute; inset: 0; z-index: 100; filter: drop-shadow(0 22px 40px rgba(0,0,0,0.45)); }
      #face { position: absolute; inset: 0; overflow: hidden; }
      #facemov { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; transform-origin: 0 0; }
      #facebg { position: absolute; inset: 0; z-index: 5; overflow: hidden; filter: blur(38px) brightness(0.45) saturate(1.15); }
      .ring { position: absolute; z-index: 101; pointer-events: none; opacity: 0; }
"""
    if POV:
        css += f"""      #pov {{ position: absolute; left: 90px; right: 90px; top: {POV["top"]}px; z-index: 260; text-align: center; opacity: 0; transform-origin: 50% 0; }}
      #pov .pl {{ display: inline; font-family: "InterV", sans-serif; font-variation-settings: "opsz" 32; background: #fff; color: #0b0b0d; font-weight: 650; font-size: {POV["fs"]}px; line-height: {round(POV["fs"] * 1.55)}px; letter-spacing: -0.3px;
                 padding: 8px 22px; border-radius: 16px; -webkit-box-decoration-break: clone; box-decoration-break: clone; box-shadow: 0 10px 30px rgba(0,0,0,0.28); }}
"""
    pov_html = f'      <div id="pov"><span class="pl">{POV["text"]}</span></div>\n' if POV else ""
    layers = "\n".join(BR_HTML) + f"""
      <div id="facebg"><video id="thbg" class="clip" src="{SRC}" data-start="0" data-duration="{VLEN}" data-track-index="39" muted playsinline style="position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform:translate(-50%,-50%) scale(1.9)"></video></div>
      <div id="facewrap"><div id="face"><div id="facemov">
        <video id="thv" class="clip" src="{SRC}" data-start="0" data-duration="{VLEN}" data-track-index="40" muted playsinline style="position:absolute;left:0;top:0;width:1920px;height:1080px"></video>
      </div></div></div>
      <div id="ring-circ" class="ring" style="left:{CIRC[3] - 6}px;top:{CIRC[0] - 6}px;width:{W - CIRC[1] - CIRC[3] + 12}px;height:{H - CIRC[0] - CIRC[2] + 12}px;border-radius:50%;border:6px solid #fff;box-shadow:0 0 0 1px rgba(0,0,0,0.08), 0 0 34px rgba(120,190,255,0.55)"></div>
      <div id="ring-full" class="ring" style="left:{FULL[3]}px;top:{FULL[0]}px;width:{W - FULL[1] - FULL[3]}px;height:{H - FULL[0] - FULL[2]}px;border-radius:{FULL[4]}px;box-shadow:inset 0 0 0 3px rgba(255,255,255,0.8)"></div>
{pov_html}      <div id="ring-card" class="ring" style="left:{CARD[3]}px;top:{CARD[0]}px;width:{W - CARD[1] - CARD[3]}px;height:{H - CARD[0] - CARD[2]}px;border-radius:{CARD[4]}px;box-shadow:inset 0 0 0 3px rgba(255,255,255,0.85)"></div>
"""
    anchor_css, anchor_html, anchor_js = "      .host { position: absolute; inset: 0; }\n", '      <audio id="voice"', "      tl.set({}, {}, " + str(P.DUR) + ");"
    for a in (anchor_css, anchor_html, anchor_js):
        if a not in h: raise SystemExit(f"face.inject: anchor not found in index.html: {a.strip()}")
    h = h.replace(anchor_css, anchor_css + css)
    h = h.replace(anchor_html, layers + anchor_html, 1)
    h = h.replace(anchor_js, "\n".join("      " + x for x in FJS + BR_JS) + "\n" + anchor_js)
    open(idx, "w", encoding="utf-8").write(h)
