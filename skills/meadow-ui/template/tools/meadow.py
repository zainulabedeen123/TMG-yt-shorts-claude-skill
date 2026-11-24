"""Meadow UI engine: voiceover-driven motion graphics in a macOS/iOS interface world on a sky-and-meadow wallpaper.

One engine, two formats:
  short  1080x1920 (Reels / Shorts / TikTok)
  long   1920x1080 (YouTube long form, explainers, inserts)

A build script (tools/build.py) does:
    import meadow as M, beats as B
    M.setup(out_dir, fmt="short", words="assets/words.json", dur=55.6)
    sc = M.Scene("hook", 0, 3.8, enter=None, exit="curtain", bg="dark")
    ... components + actions (all times are absolute video seconds) ...
    M.caption(...)                      # word-by-word captions
    M.wall(t, frac)                     # wallpaper re-frames
    M.build()                           # writes index.html + compositions/*.html

Every time passed to the engine is in absolute seconds of the final video. Scenes convert internally.
Read template/EDITING_GUIDELINES.md before building.
"""
import os, json, math, random, html as _html
from PIL import ImageFont, Image

# ============================================================== setup and layout
OUT = "."; C = "compositions"; FMT = "short"; W, H = 1080, 1920; DUR = 30.0
WORDS = []
SCENES = []; SFX = []; CAPS = []; WALL = []; MAIN_JS = []
FONT = None
L = {}
ACC = "#3a7bf2"; PINK = "#e8266e"; GREEN = "#34c759"; CORAL = "#e0704f"; INK = "#1d1d1f"
_uid = [0]


def uid(p="e"):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


def setup(out, fmt="short", words=None, dur=None, font="assets/fonts/Inter.ttf"):
    """Start a build. out = project folder. fmt = short | long. words = words.json path (relative to out)."""
    global OUT, C, FMT, W, H, DUR, WORDS, FONT, L
    OUT = out; C = os.path.join(out, "compositions"); os.makedirs(C, exist_ok=True)
    FMT = fmt
    W, H = (1080, 1920) if fmt == "short" else (1920, 1080)
    SCENES.clear(); SFX.clear(); CAPS.clear(); WALL.clear(); MAIN_JS.clear(); _uid[0] = 0
    FONT = os.path.join(out, font)
    if words:
        d = json.load(open(os.path.join(out, words), encoding="utf-8"))
        ws = d["words"] if isinstance(d, dict) else d
        WORDS = [{"w": w.get("w", w.get("text", w.get("word"))), "s": float(w.get("s", w.get("start"))), "e": float(w.get("e", w.get("end")))} for w in ws]
        if dur is None: dur = (d.get("duration") if isinstance(d, dict) else None) or WORDS[-1]["e"] + 1.0
    DUR = round(float(dur), 3)
    # layout tokens: every beat positions itself from these, so one build script renders both formats
    if fmt == "short":
        L = dict(cap_y=262, cap_w=972, cap_fs=48, cap_lh=72, cap_dark_y=830,
                 sx=54, sy=560, sw=972, sh=1140,          # stage box: where the main UI lives
                 low_y=1720, cols=2, gap=30, pad=54)
    else:
        L = dict(cap_y=74, cap_w=1500, cap_fs=46, cap_lh=66, cap_dark_y=470,
                 sx=330, sy=222, sw=1260, sh=800,
                 low_y=1000, cols=4, gap=28, pad=80)
    L["cx"] = W // 2
    return L


def stage(w=None, h=None, dy=0):
    """Centre a w x h box in the stage box. Returns (x, y, w, h)."""
    w = w or L["sw"]; h = h or L["sh"]
    return (L["sx"] + (L["sw"] - w) // 2, L["sy"] + (L["sh"] - h) // 2 + dy, w, h)


# ============================================================== text measuring (same font file as the render)
_fc = {}


def font(size, weight=500, opsz=32):
    k = (size, weight, opsz)
    if k not in _fc:
        f = ImageFont.truetype(FONT, size)
        try: f.set_variation_by_axes([min(32, max(14, opsz)), weight])
        except Exception: pass
        _fc[k] = f
    return _fc[k]


def tw(s, size, weight=500, ls=-0.01):
    return font(size, weight).getlength(s) + ls * size * len(s)


def esc(s):
    return _html.escape(str(s), quote=True)


def word_index(text, after=0):
    """Index of the first word (from `after`) whose text starts with `text` (case-insensitive, punctuation ignored)."""
    key = "".join(ch for ch in text.lower() if ch.isalnum())
    for i in range(after, len(WORDS)):
        if "".join(ch for ch in WORDS[i]["w"].lower() if ch.isalnum()).startswith(key): return i
    raise KeyError(text)


def wt(text, after=0, lead=0.0):
    """Start time of a spoken word (first match after word index `after`), minus `lead` seconds."""
    return round(WORDS[word_index(text, after)]["s"] - lead, 3)


# ============================================================== icons (original drawings, app-icon style)
def _sq(grad, inner, r=22):
    gid = uid("g")
    stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in grad)
    return (f'<svg viewBox="0 0 100 100" width="100%" height="100%"><defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient></defs>'
            f'<rect x="0" y="0" width="100" height="100" rx="{r}" fill="url(#{gid})"/>{inner}</svg>')


def _petals():
    cols = ["#f9c33a", "#f59331", "#ee4d4d", "#d8418d", "#8e5bd6", "#3d8ef0", "#3cc0d8", "#6cc24a"]
    return "".join(f'<ellipse cx="50" cy="31" rx="10" ry="17" fill="{c}" opacity="0.88" transform="rotate({i * 45} 50 50)"/>' for i, c in enumerate(cols))


def _spokes(n=12, col=CORAL, r0=6, r1=30, wdt=7):
    return "".join(f'<line x1="50" y1="{50 - r0}" x2="50" y2="{50 - r1}" stroke="{col}" stroke-width="{wdt}" stroke-linecap="round" transform="rotate({i * 360 / n} 50 50)"/>' for i in range(n))


def _gear():
    teeth = "".join(f'<rect x="46" y="16" width="8" height="12" rx="2" fill="#6b6f76" transform="rotate({i * 30} 50 50)"/>' for i in range(12))
    return teeth + '<circle cx="50" cy="50" r="24" fill="none" stroke="#6b6f76" stroke-width="8"/><circle cx="50" cy="50" r="7" fill="#6b6f76"/>'


ICONS = {
    "messages": lambda: _sq([(0, "#6ff07a"), (1, "#19c23c")], '<path d="M50 24c-17 0-30 10.5-30 23.5 0 7.5 4.3 14.1 11 18.4L28 77l13-6.3c2.8.7 5.8 1.1 9 1.1 17 0 30-10.5 30-23.5S67 24 50 24z" fill="#fff"/>'),
    "photos": lambda: _sq([(0, "#ffffff"), (1, "#f2f2f2")], _petals()),
    "clapper": lambda: _sq([(0, "#3a3a44"), (1, "#121218")], '<rect x="20" y="40" width="60" height="38" rx="5" fill="#2b2b33" stroke="#cfcfd8" stroke-width="3"/><path d="M20 30l58-10 2 12-58 10z" fill="#e9e9ef"/><path d="M30 28l8 11M45 25l8 11M60 23l8 11" stroke="#2b2b33" stroke-width="5"/><path d="M45 50l16 9-16 9z" fill="#a259ff"/>'),
    "sparkle": lambda: _sq([(0, "#fbf3ea"), (1, "#f1e4d6")], _spokes()),
    "agent": lambda: _sq([(0, "#1b1b1f"), (1, "#050507")], '<path d="M50 24c-13 0-22 9-22 21v25c0 3 3 4 5 2l5-4 5 4c2 1.5 4 1.5 6 0l1-.8 1 .8c2 1.5 4 1.5 6 0l5-4 5 4c2 2 5 1 5-2V45c0-12-9-21-22-21z" fill="#fff"/><circle cx="42" cy="46" r="4.5" fill="#111"/><circle cx="58" cy="46" r="4.5" fill="#111"/>'),
    "settings": lambda: _sq([(0, "#e9eaee"), (1, "#b9bcc4")], _gear()),
    "mail": lambda: _sq([(0, "#5ab8ff"), (1, "#1a76f0")], '<rect x="18" y="30" width="64" height="42" rx="6" fill="#fff"/><path d="M20 33l30 22 30-22" fill="none" stroke="#1a76f0" stroke-width="4"/>'),
    "safari": lambda: _sq([(0, "#ffffff"), (1, "#eef1f5")], '<circle cx="50" cy="50" r="31" fill="#2f8cf5"/><circle cx="50" cy="50" r="27" fill="#5fb0ff"/><path d="M62 38L54 54 38 62 46 46z" fill="#fff"/><path d="M62 38L54 54 46 46z" fill="#ff3b30"/>'),
    "folder": lambda: _sq([(0, "#e9f3ff"), (1, "#d6e8fb")], '<path d="M18 34c0-3 2-5 5-5h17l6 6h31c3 0 5 2 5 5v31c0 3-2 5-5 5H23c-3 0-5-2-5-5z" fill="#4aa3f5"/><path d="M18 42h64v29c0 3-2 5-5 5H23c-3 0-5-2-5-5z" fill="#73bdfa"/>'),
    "notes": lambda: _sq([(0, "#fff7c9"), (1, "#ffe680")], '<rect x="0" y="0" width="100" height="26" rx="0" fill="#ffd44a"/><path d="M22 44h56M22 56h56M22 68h40" stroke="#c9b25a" stroke-width="3"/>'),
    "terminal": lambda: _sq([(0, "#3b3b3f"), (1, "#151517")], '<path d="M26 38l14 12-14 12" fill="none" stroke="#e8e8ea" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M46 64h26" stroke="#e8e8ea" stroke-width="6" stroke-linecap="round"/>'),
    "lock": lambda: _sq([(0, "#4b4f57"), (1, "#1f2126")], '<rect x="28" y="46" width="44" height="32" rx="7" fill="#f5c542"/><path d="M36 46V36c0-8 6-14 14-14s14 6 14 14v10" fill="none" stroke="#f5c542" stroke-width="7"/><circle cx="50" cy="61" r="5" fill="#4b4f57"/>'),
    "key": lambda: _sq([(0, "#fff3d6"), (1, "#ffdf91")], '<circle cx="38" cy="50" r="13" fill="none" stroke="#b8860b" stroke-width="7"/><path d="M50 50h28M68 50v10M76 50v7" stroke="#b8860b" stroke-width="7" stroke-linecap="round"/>'),
    "card": lambda: _sq([(0, "#7a6cff"), (1, "#4b3fd6")], '<rect x="20" y="30" width="60" height="40" rx="6" fill="#fff"/><rect x="20" y="38" width="60" height="8" fill="#4b3fd6"/><rect x="26" y="56" width="20" height="5" rx="2" fill="#bbb"/>'),
    "doc": lambda: _sq([(0, "#ffffff"), (1, "#f1f3f6")], '<path d="M30 18h28l14 14v50H30z" fill="#fff" stroke="#c8ccd4" stroke-width="3"/><path d="M38 44h26M38 54h26M38 64h18" stroke="#9aa3b2" stroke-width="4"/>'),
    "shield": lambda: _sq([(0, "#5fd07a"), (1, "#20a24a")], '<path d="M50 18l26 10v18c0 17-11 30-26 36-15-6-26-19-26-36V28z" fill="#fff"/><path d="M39 50l8 8 15-16" fill="none" stroke="#20a24a" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'),
    "camera": lambda: _sq([(0, "#8a5cf6"), (0.5, "#e8336e"), (1, "#f59e3b")], '<rect x="24" y="24" width="52" height="52" rx="16" fill="none" stroke="#fff" stroke-width="6"/><circle cx="50" cy="50" r="12" fill="none" stroke="#fff" stroke-width="6"/><circle cx="66" cy="34" r="3.5" fill="#fff"/>'),
    "warn": lambda: _sq([(0, "#ff7a6b"), (1, "#e5372a")], '<path d="M50 20l32 58H18z" fill="#fff"/><path d="M50 42v18" stroke="#e5372a" stroke-width="7" stroke-linecap="round"/><circle cx="50" cy="68" r="4" fill="#e5372a"/>'),
}


def icon(name, size=64, extra=""):
    """An app icon: a built-in name (see ICONS), or a path to an image/svg (real logos go in assets/img/logos)."""
    if name in ICONS:
        return f'<div class="ico" style="width:{size}px;height:{size}px;{extra}">{ICONS[name]()}</div>'
    return f'<div class="ico img" style="width:{size}px;height:{size}px;{extra}"><img src="{esc(name)}" alt=""></div>'


def sparkle_svg(size=28, col=CORAL, cls="spin"):
    return f'<svg class="{cls}" viewBox="0 0 100 100" width="{size}" height="{size}">{_spokes(12, col, 8, 46, 9)}</svg>'


CURSOR_SVG = ('<svg viewBox="0 0 28 40" width="36" height="51"><path d="M2 2v31l8-7.5 5.2 11.6 5.3-2.4-5.1-11.4H26z" '
              'fill="#111" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"/></svg>')

# ============================================================== shared CSS + JS library for every scene
CSS = r'''
    @font-face { font-family: "InterV"; src: url("assets/fonts/Inter.ttf") format("truetype"); font-weight: 100 900; }
    #root { position: absolute; inset: 0; overflow: hidden; font-family: "InterV", sans-serif; font-variation-settings: "opsz" 32; -webkit-font-smoothing: antialiased; color: #1d1d1f; }
    #wrap { position: absolute; inset: 0; }
    .box { position: absolute; }
    .abs { position: absolute; }
    .ico { position: relative; flex: none; filter: drop-shadow(0 6px 10px rgba(0, 0, 0, 0.18)); }
    .ico svg { display: block; }
    .ico.img { border-radius: 22%; overflow: hidden; background: #fff; display: flex; align-items: center; justify-content: center; }
    .ico.img img { width: 72%; height: 72%; object-fit: contain; }
    .ico.flat { filter: none; }
    .win { position: absolute; border-radius: 28px; overflow: hidden; }
    .win.dark { background: #262624; border: 1.5px solid rgba(255, 255, 255, 0.09); color: #ececea; box-shadow: 0 40px 90px rgba(10, 30, 20, 0.38), 0 10px 24px rgba(0, 0, 0, 0.25); }
    .win.light { background: rgba(248, 249, 247, 0.93); border: 1.5px solid rgba(255, 255, 255, 0.95); color: #1d1d1f; box-shadow: 0 40px 90px rgba(10, 50, 30, 0.26), 0 10px 24px rgba(0, 0, 0, 0.08); backdrop-filter: blur(24px); }
    .tl3 { position: absolute; left: 24px; top: 22px; display: flex; gap: 10px; }
    .tl3 i { display: block; width: 15px; height: 15px; border-radius: 50%; }
    .wtitle { position: absolute; left: 0; right: 0; top: 16px; display: flex; justify-content: center; align-items: center; gap: 9px; font-size: 21px; font-weight: 500; opacity: 0.8; }
    .wtitle .ico { width: 22px; height: 22px; filter: none; }
    .glass { background: rgba(255, 255, 255, 0.62); border: 1.5px solid rgba(255, 255, 255, 0.85); backdrop-filter: blur(22px); box-shadow: 0 18px 44px rgba(20, 60, 40, 0.18); }
    .glass.dk { background: rgba(28, 28, 30, 0.82); border: 1.5px solid rgba(255, 255, 255, 0.08); color: #f2f2f2; }
    .pill { position: absolute; border-radius: 999px; display: flex; align-items: center; white-space: nowrap; }
    .lbl { position: absolute; left: 18px; bottom: 18px; padding: 9px 18px; border-radius: 999px; font-size: 22px; font-weight: 600; background: rgba(255, 255, 255, 0.78); color: #1d1d1f; border: 1px solid rgba(255, 255, 255, 0.9); white-space: nowrap; }
    .lbl.dk { background: rgba(40, 40, 42, 0.75); color: #f2f2f2; border-color: rgba(255, 255, 255, 0.12); }
    .tile { position: absolute; border-radius: 34px; overflow: hidden; }
    .phone { position: absolute; border-radius: 34px; overflow: hidden; background: #0c0c10; box-shadow: 0 26px 60px rgba(10, 40, 20, 0.3); border: 1.5px solid rgba(255, 255, 255, 0.5); }
    .phone.lt { background: #fbfbfd; }
    .shot { position: absolute; left: 0; top: 0; width: 100%; }
    .cur { position: absolute; left: 0; top: 0; z-index: 90; opacity: 0; transform-origin: 2px 2px; filter: drop-shadow(0 3px 5px rgba(0, 0, 0, 0.35)); }
    .rip { position: absolute; left: -230px; top: -230px; width: 460px; height: 460px; z-index: 89; opacity: 0; border-radius: 50%;
      background-image: radial-gradient(circle, #3a7bf2 0 3px, transparent 3.6px); background-size: 15px 15px;
      -webkit-mask-image: radial-gradient(circle, transparent 0 34%, #000 46%, #000 60%, transparent 71%); mask-image: radial-gradient(circle, transparent 0 34%, #000 46%, #000 60%, transparent 71%); }
    .puff { position: absolute; left: -170px; top: -170px; width: 340px; height: 340px; z-index: 88; opacity: 0; border-radius: 50%;
      background-image: radial-gradient(circle, rgba(120, 140, 170, 0.95) 0 3px, transparent 3.6px); background-size: 13px 13px;
      -webkit-mask-image: radial-gradient(circle, #000 0 30%, rgba(0,0,0,0.6) 50%, transparent 70%); mask-image: radial-gradient(circle, #000 0 30%, rgba(0,0,0,0.6) 50%, transparent 70%); }
    .caret { display: inline-block; width: 2.5px; height: 1.05em; background: currentColor; vertical-align: -0.15em; margin-left: 2px; }
    .spin { transform-origin: 50% 50%; }
    .row { position: absolute; left: 0; right: 0; display: flex; align-items: center; }
    .btn { position: absolute; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-weight: 600; white-space: nowrap; }
    .bub { position: absolute; padding: 16px 24px; border-radius: 28px; font-size: 28px; line-height: 1.3; max-width: 78%; }
    .bub.me { right: 24px; background: #3a7bf2; color: #fff; border-bottom-right-radius: 8px; }
    .bub.them { left: 24px; background: #e9e9eb; color: #1d1d1f; border-bottom-left-radius: 8px; }
    .bub.them.dk { background: #2c2c2e; color: #f2f2f2; }
    canvas.pix { position: absolute; left: 0; top: 0; width: 100%; height: 100%; z-index: 5; pointer-events: none; }
    .sel { position: absolute; border-radius: 6px; background: rgba(58, 123, 242, 0.28); transform-origin: 0 50%; }
    .ring { position: absolute; border: 4px solid #3a7bf2; border-radius: 38px; opacity: 0; }
    .check { position: absolute; width: 44px; height: 44px; border-radius: 50%; background: #3a7bf2; border: 3px solid #fff; display: flex; align-items: center; justify-content: center; opacity: 0; box-shadow: 0 4px 10px rgba(0,0,0,0.2); }
'''

LIB = r'''
      const $ = (s) => (typeof s === "string" ? document.querySelector(s.match(/^[#.\[]/) || s.includes(" ") ? s : "#" + s) : s);
      const $$ = (s) => [...document.querySelectorAll(s)];
      const T = (t) => Math.max(0, +(t - S0).toFixed(4));          // absolute video seconds -> scene seconds
      // blur-in: the house entrance. Everything arrives sharp out of blur.
      function bin(s, t, o = {}) { tl.fromTo(s, { opacity: 0, filter: "blur(" + (o.b ?? 16) + "px)", scale: o.s ?? 0.94, x: o.x ?? 0, y: o.y ?? 22, rotation: o.r ?? 0 },
        { opacity: 1, filter: "blur(0px)", scale: 1, x: 0, y: 0, rotation: 0, duration: o.d ?? 0.5, ease: o.e ?? "expo.out", stagger: o.st ?? 0, immediateRender: true }, T(t)); }
      function bout(s, t, o = {}) { tl.to(s, { opacity: 0, filter: "blur(" + (o.b ?? 14) + "px)", scale: o.s ?? 0.96, x: o.x ?? 0, y: o.y ?? 0, duration: o.d ?? 0.28, ease: o.e ?? "power2.in", stagger: o.st ?? 0 }, T(t)); }
      function show(s, t) { tl.set(s, { opacity: 1 }, T(t)); }
      function hide(s, t) { tl.set(s, { opacity: 0 }, T(t)); }
      function pop(s, t, o = {}) { tl.fromTo(s, { opacity: 0, scale: o.s ?? 0.4, filter: "blur(8px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: o.d ?? 0.42, ease: o.e ?? "back.out(2.2)", immediateRender: true }, T(t)); }
      function mv(s, t, v, d, e) { tl.to(s, { ...v, duration: d ?? 0.5, ease: e ?? "power3.inOut" }, T(t)); }
      // seeded random so every render is identical
      function rng(seed) { let x = seed || 7; return () => ((x = (x * 16807) % 2147483647) / 2147483647); }
      // pixel reveal: coloured blocks appear in random order, the element resolves under them, the blocks drop out
      function pix(cv, target, t, o = {}) { const c = $(cv), g = c.getContext("2d"), cs = o.cell || 18, cols = o.cols || ["#0b0b10", "#3a7bf2", "#ffffff", "#1d1d1f", "#9cc3ff"];
        const nx = Math.ceil(c.width / cs), ny = Math.ceil(c.height / cs), N = nx * ny, r = rng(o.seed || 11), ord = [], col = [];
        for (let i = 0; i < N; i++) { ord.push(r()); col.push(cols[Math.floor(r() * cols.length)]); }
        const st = { p: 0 }, d = o.d || 0.7;
        const draw = () => { g.clearRect(0, 0, c.width, c.height); const p = st.p;
          for (let i = 0; i < N; i++) { const a = ord[i]; const on = p <= 1 ? a < p * 0.9 : a > (p - 1) * 1.05; if (on && p > 0) { g.fillStyle = col[i]; g.fillRect((i % nx) * cs, Math.floor(i / nx) * cs, cs - 1, cs - 1); } } };
        tl.fromTo(st, { p: 0 }, { p: 2, duration: d, ease: "none", onUpdate: draw, immediateRender: true }, T(t));
        if (target) tl.fromTo(target, { opacity: 0 }, { opacity: 1, duration: d * 0.25, ease: "none", immediateRender: true }, T(t) + d * 0.42); }
      // cursor
      const CUR = { x: 0, y: 0 }, CS = "#" + P + "-cur";
      function cur(t, x, y, o = {}) { CUR.x = x; CUR.y = y; tl.fromTo(CS, { x: x + (o.fx ?? 60), y: y + (o.fy ?? 90), opacity: 0 }, { x, y, opacity: 1, duration: o.d ?? 0.5, ease: "power3.out", immediateRender: false }, T(t)); }
      function go(t, x, y, d, e) { CUR.x = x; CUR.y = y; tl.to(CS, { x, y, duration: d ?? 0.55, ease: e ?? "power2.inOut" }, T(t)); }
      function curOut(t) { tl.to(CS, { opacity: 0, duration: 0.25 }, T(t)); }
      function rip(id, t, x, y, o = {}) { tl.set(id, { x, y }, T(t)); tl.fromTo(id, { scale: o.s0 ?? 0.12, opacity: 1 }, { scale: o.s ?? 1, opacity: 0, duration: o.d ?? 0.75, ease: "power2.out", immediateRender: false }, T(t)); }
      function clk(t, ripId) { tl.to(CS, { scale: 0.8, duration: 0.07, yoyo: true, repeat: 1, ease: "power1.inOut" }, T(t)); if (ripId) rip(ripId, t, CUR.x, CUR.y); }
      function puff(id, t, x, y) { tl.set(id, { x, y }, T(t)); tl.fromTo(id, { scale: 0.3, opacity: 1 }, { scale: 1.5, opacity: 0, duration: 0.7, ease: "power2.out", immediateRender: false }, T(t)); }
      // typing with a caret: the element's text is empty in the markup
      function typ(id, t, text, cps, caret) { const el = $(id), o = { n: 0 }, k = caret ? '<span class="caret"></span>' : "";
        tl.fromTo(o, { n: 0 }, { n: text.length, duration: text.length / (cps || 26), ease: "none", immediateRender: true,
          onUpdate: () => { el.innerHTML = text.slice(0, Math.round(o.n)).replace(/&/g, "&amp;").replace(/</g, "&lt;") + k; } }, T(t)); }
      function untyp(id, t) { tl.call(() => {}, null, T(t)); tl.set(id, { innerHTML: "" }, T(t)); }
      function count(id, t, d, to, o = {}) { const el = $(id), v = { v: o.from || 0 };
        tl.fromTo(v, { v: o.from || 0 }, { v: to, duration: d, ease: o.e || "power2.out", immediateRender: true, onUpdate: () => { el.textContent = (o.pre || "") + Math.round(v.v).toLocaleString("en-US") + (o.suf || ""); } }, T(t)); }
      // continuous spin for loaders, finite (no repeat: -1)
      function spin(s, t0, t1, turns) { tl.fromTo(s, { rotation: 0 }, { rotation: 360 * (turns ?? (t1 - t0) * 0.8), duration: t1 - t0, ease: "none", immediateRender: true }, T(t0)); }
      // letter colour wave through a word (Animated text tile)
      function wave(sel, t, o = {}) { tl.to($$(sel), { color: o.col || "#3a7bf2", duration: 0.18, ease: "power1.inOut", stagger: { each: o.each || 0.11, repeat: 1, yoyo: true }, repeat: o.n ?? 1, repeatDelay: 0.3 }, T(t)); }
      // slow live drift on any element
      function drift(s, t0, t1, v) { tl.fromTo(s, { scale: 1, x: 0, y: 0 }, { ...(v || { scale: 1.035 }), duration: t1 - t0, ease: "none", immediateRender: false }, T(t0)); }
'''


# ============================================================== scenes
class Scene:
    """One sub-composition. Times passed to every method are absolute video seconds.

    enter / exit: "whip" (horizontal motion-blur slide), "fade" (blur in/out), "curtain" (exit only: the dark stage lifts),
                  "iris" (exit only: dims to black), None (hard).
    bg: None (transparent over the wallpaper), "dark" (navy spotlight stage), "black".
    """
    def __init__(self, name, t0, t1, z=10, enter="whip", exit="whip", bg=None):
        self.name, self.t0, self.t1, self.z = name, round(t0, 3), round(t1, 3), z
        self.enter, self.exit, self.bg = enter, exit, bg
        self.html, self.js, self.css, self.fixed = [], [], [], []
        self.nrip = 0; self.has_cur = False
        SCENES.append(self)

    def add(self, *parts):
        self.html.extend(parts); return self

    def fix(self, *parts):
        """Markup that does not move with the whip (above #wrap)."""
        self.fixed.extend(parts); return self

    def j(self, code):
        self.js.append(code); return self

    def style(self, css):
        self.css.append(css); return self

    def sfx(self, name, t, vol=0.5, d=None):
        sfx(name, t, vol, d); return self

    # ---- cursor
    def cursor(self, t, x, y):
        self.has_cur = True
        self.j(f"cur({t}, {x}, {y});"); return self

    def go(self, t, x, y, d=0.55, e="power2.inOut"):
        self.j(f"go({t}, {x}, {y}, {d}, '{e}');"); return self

    def click(self, t, ripple=True, vol=0.55):
        rid = "null"
        if ripple:
            self.nrip += 1; rid = f'"#{self.name}-rip{self.nrip}"'
        self.j(f"clk({t}, {rid});"); sfx("click", t, vol)
        if ripple: sfx("shimmer", t + 0.02, 0.22)
        return self

    def ripple(self, t, x, y, s=1.0):
        self.nrip += 1; self.j(f'rip("#{self.name}-rip{self.nrip}", {t}, {x}, {y}, {{ s: {s} }});'); sfx("shimmer", t, 0.22); return self

    def puff(self, t, x, y):
        self.nrip += 1; self.html.append(f'<div id="{self.name}-pf{self.nrip}" class="puff"></div>')
        self.j(f'puff("#{self.name}-pf{self.nrip}", {t}, {x}, {y});'); sfx("puff", t, 0.4); return self

    def type(self, sel, t, text, cps=26, caret=True, vol=0.32):
        self.j(f"typ({json.dumps(sel)}, {t}, {json.dumps(text)}, {cps}, {str(caret).lower()});")
        sfx("typing", t, vol, d=round(len(text) / cps + 0.05, 2)); return self

    def write(self):
        p = self.name
        bg = ""
        if self.bg == "dark":
            bg = ('<div id="darkstage" class="abs" style="left:-40px;top:-40px;width:' + str(W + 80) + 'px;height:' + str(H + 220) + 'px;border-radius:0 0 90px 90px;'
                  'background: radial-gradient(60% 38% at 50% 42%, #1c3358 0%, #101a2c 45%, #090d16 100%); box-shadow: 0 30px 80px rgba(0,0,0,0.45)"></div>')
        elif self.bg == "black":
            bg = '<div id="blackstage" class="abs" style="inset:0;background:#000"></div>'
        rips = "".join(f'<div id="{p}-rip{i + 1}" class="rip"></div>' for i in range(self.nrip) if f'id="{p}-pf{i + 1}"' not in "".join(self.html))
        cur = f'<div id="{p}-cur" class="cur">{CURSOR_SVG}</div>' if self.has_cur else ""
        enter_exit = []
        dur = round(self.t1 - self.t0, 3)
        if self.enter == "whip":
            enter_exit.append(f'tl.fromTo("#{p}-mb feGaussianBlur", {{ attr: {{ stdDeviation: "46 0" }} }}, {{ attr: {{ stdDeviation: "0 0" }}, duration: 0.42, ease: "power3.out", immediateRender: true }}, 0);')
            enter_exit.append(f'tl.fromTo("#wrap", {{ x: {int(W * 0.62)} }}, {{ x: 0, duration: 0.42, ease: "power3.out", immediateRender: true }}, 0);')
        elif self.enter == "fade":
            enter_exit.append('tl.fromTo("#wrap", { opacity: 0, filter: "blur(18px)", scale: 0.97 }, { opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.45, ease: "expo.out", immediateRender: true }, 0);')
        if self.exit == "whip":
            enter_exit.append(f'tl.to("#{p}-mb feGaussianBlur", {{ attr: {{ stdDeviation: "70 0" }}, duration: 0.34, ease: "power3.in" }}, {dur - 0.34});')
            enter_exit.append(f'tl.to("#wrap", {{ x: {-int(W * 1.12)}, duration: 0.34, ease: "power3.in" }}, {dur - 0.34});')
            sfx("whip", self.t1 - 0.36, 0.5)
        elif self.exit == "fade":
            enter_exit.append(f'tl.to("#wrap", {{ opacity: 0, filter: "blur(16px)", scale: 0.98, duration: 0.3, ease: "power2.in" }}, {dur - 0.3});')
        elif self.exit == "curtain":
            enter_exit.append(f'tl.to("#darkstage", {{ y: -{H + 320}, duration: 0.42, ease: "power2.in" }}, {dur - 0.42});')
            sfx("swoosh", self.t1 - 0.45, 0.45)
        elif self.exit == "iris":
            enter_exit.append(f'tl.to("#{p}-iris", {{ opacity: 1, duration: 0.4, ease: "power1.in" }}, {dur - 0.4});')
        iris = f'<div id="{p}-iris" class="abs" style="inset:0;opacity:0;z-index:99;background:radial-gradient(closest-side, rgba(0,0,0,0.55), #000 120%)"></div>' if self.exit == "iris" else ""
        body = "\n".join(self.html)
        doc = f'''<template>
  <style>{CSS}{"".join(self.css)}
  </style>
  <div id="root" data-composition-id="{p}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
    <svg width="0" height="0" style="position:absolute"><defs>
      <filter id="{p}-mb" x="-20%" y="-5%" width="140%" height="110%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="0 0" /></filter>
      <filter id="{p}-goo" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur in="SourceGraphic" stdDeviation="16" /><feColorMatrix values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 28 -12" /></filter>
    </defs></svg>
    {bg}
    <div id="wrap" style="filter:url(#{p}-mb)">
{body}
{rips}
{cur}
    </div>
    {"".join(self.fixed)}
    {iris}
  </div>
  <script>
    (function () {{
      const P = "{p}", S0 = {self.t0};
      const tl = gsap.timeline({{ paused: true }});
{LIB}
{chr(10).join(self.js)}
{chr(10).join(enter_exit)}
      tl.set({{}}, {{}}, {dur});
      window.__timelines["{p}"] = tl;
    }})();
  </script>
</template>
'''
        open(os.path.join(C, p + ".html"), "w", encoding="utf-8").write(doc)


# ============================================================== components (return HTML; place them with Scene.add)
def box(id, x, y, w, h, inner="", cls="", style=""):
    return f'<div id="{id}" class="box {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{inner}</div>'


def window(id, x, y, w, h, theme="dark", title="", icon_=None, body="", style=""):
    """macOS window: traffic lights, centred title with icon, body markup positioned inside."""
    ic = icon(icon_, 22) if icon_ else ""
    return (f'<div id="{id}" class="win {theme}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">'
            f'<div class="tl3"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i></div>'
            f'<div class="wtitle">{ic}<span>{esc(title)}</span></div>{body}</div>')


def island(id, x, y, w, icon_, title, sub, theme="dark", h=96):
    """Dynamic-Island style pill: app icon, title + subtitle, spinning sparkle on the right."""
    cls = "glass dk" if theme == "dark" else "glass"
    return (f'<div id="{id}" class="pill {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:0 30px 0 22px;gap:18px">'
            f'{icon(icon_, h - 38)}<div style="flex:1;min-width:0"><div id="{id}-t" style="font-size:27px;font-weight:600;line-height:1.2">{esc(title)}</div>'
            f'<div id="{id}-s" style="font-size:22px;opacity:0.62;line-height:1.3">{esc(sub)}</div></div>{sparkle_svg(34, CORAL, "spin " + id + "-sp")}</div>')


def dock(id, x, y, names, size=118, gap=20, hide=()):
    """Glass Dock with app icons. Icon ids: {id}-i0, {id}-i1, ... Running-app dots under the ones in `dots`."""
    n = len(names); w = n * size + (n - 1) * gap + 2 * 22; h = size + 44
    items = "".join(f'<div id="{id}-i{i}" class="abs" style="left:{22 + i * (size + gap)}px;top:20px;width:{size}px;height:{size}px">{icon(nm, size)}</div>' for i, nm in enumerate(names))
    return f'<div id="{id}" class="box glass" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:44px">{items}</div>', w, h


def tooltip(id, x, y, text, fs=26):
    w = int(tw(text, fs, 600)) + 44
    return f'<div id="{id}" class="pill glass" style="left:{x - w // 2}px;top:{y}px;height:{fs + 30}px;padding:0 22px;font-size:{fs}px;font-weight:600;border-radius:14px">{esc(text)}</div>'


def menu(id, x, y, items, hl=-1, w=360, fs=30):
    """Right-click context menu. Item ids {id}-m0..; the highlighted one gets class hl (blue) when menu_hl() runs."""
    rows = "".join(f'<div id="{id}-m{i}" style="position:relative;padding:0 22px;height:{int(fs * 1.75)}px;line-height:{int(fs * 1.75)}px;border-radius:10px;font-size:{fs}px;font-weight:500">'
                   f'<div id="{id}-h{i}" class="abs" style="inset:0;border-radius:10px;background:#3a7bf2;opacity:0"></div><span id="{id}-x{i}" style="position:relative">{esc(t)}</span></div>' for i, t in enumerate(items))
    return f'<div id="{id}" class="box glass" style="left:{x}px;top:{y}px;width:{w}px;padding:10px;border-radius:18px;background:rgba(246,246,248,0.9)">{rows}</div>'


def pill(id, x, y, text, fs=26, theme="light", h=None, icon_=None, cls="", style=""):
    h = h or fs + 34
    w = int(tw(text, fs, 600)) + 48 + (h - 10 if icon_ else 0)
    ic = icon(icon_, h - 16, "margin-right:12px") if icon_ else ""
    th = "glass" if theme == "light" else ("glass dk" if theme == "dark" else theme)
    return f'<div id="{id}" class="pill {th} {cls}" style="left:{x}px;top:{y}px;height:{h}px;padding:0 24px 0 {14 if icon_ else 24}px;font-size:{fs}px;font-weight:600;{style}">{ic}{esc(text)}</div>', w


def avatar(id, x, y, d, src, ring=6, glow="rgba(70,140,255,0.55)"):
    return (f'<div id="{id}" class="box" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:{ring}px solid #fff;'
            f'box-shadow:0 0 0 1px rgba(255,255,255,0.4), 0 0 90px {glow}, 0 20px 40px rgba(0,0,0,0.45)"><img src="{esc(src)}" style="width:100%;height:100%;object-fit:cover"></div>')


def phone(id, x, y, w, h, inner="", label=None, light=False, label_dark=False, pixel=False, style=""):
    """Phone screen card (used for 'looks', references and mini scenes). pixel=True adds a canvas for pix() reveals."""
    lb = f'<div id="{id}-lb" class="lbl{" dk" if label_dark else ""}">{esc(label)}</div>' if label else ""
    cv = f'<canvas id="{id}-cv" class="pix" width="{w}" height="{h}"></canvas>' if pixel else ""
    return f'<div id="{id}" class="phone{" lt" if light else ""}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}"><div id="{id}-in" class="abs" style="inset:0">{inner}</div>{lb}{cv}</div>'


def tile(id, x, y, w, h, inner="", label=None, bg="rgba(255,255,255,0.6)", glass=True, pixel=False, style=""):
    """Frosted feature tile with a label pill bottom-left."""
    lb = f'<div id="{id}-lb" class="lbl">{esc(label)}</div>' if label else ""
    cv = f'<canvas id="{id}-cv" class="pix" width="{w}" height="{h}"></canvas>' if pixel else ""
    g = ("border:1.5px solid rgba(255,255,255,0.85);" + ("" if pixel else "backdrop-filter:blur(22px);") + "box-shadow:0 22px 50px rgba(20,60,40,0.2);") if glass else ""
    return f'<div id="{id}" class="tile" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};{g}{style}"><div id="{id}-in" class="abs" style="inset:0">{inner}</div>{lb}{cv}</div>'


def letters(id, text, fs, weight=500, col=INK, style=""):
    sp = "".join(f'<span class="{id}-ch" style="display:inline-block">{esc(c) if c != " " else "&nbsp;"}</span>' for c in text)
    return f'<div id="{id}" style="font-size:{fs}px;font-weight:{weight};letter-spacing:-0.03em;color:{col};white-space:nowrap;{style}">{sp}</div>'


def morph_svg(id, w, h, col="#fff"):
    """Gooey morph (circle -> pill -> double blob): three circles under the scene's goo filter."""
    cx, cy, r = w / 2, h / 2, min(h * 0.2, w * 0.14)
    return (f'<svg width="{w}" height="{h}" style="position:absolute;left:0;top:0"><g style="filter:url(#__P__-goo)">'
            f'<circle id="{id}-a" cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/><circle id="{id}-b" cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/><circle id="{id}-c" cx="{cx}" cy="{cy}" r="{r * 0.8}" fill="{col}"/></g></svg>')


def rows_list(id, x, y, w, rows, theme="dark", rh=104, fs=30):
    """Settings-style list. rows = [(icon, title, subtitle, button_text)]. Row ids {id}-r0.., button ids {id}-b0..
    Returns (html, anchors) with anchors[f'b{i}'] = button centre (absolute)."""
    out = []; A = {}
    sub_c = "rgba(236,236,234,0.55)" if theme == "dark" else "rgba(29,29,31,0.55)"
    btn_bg = "#f4f4f2" if theme == "dark" else "#1d1d1f"; btn_c = "#1d1d1f" if theme == "dark" else "#fff"
    for i, (ic, t, s, b) in enumerate(rows):
        bw = int(tw(b, fs - 6, 600)) + 44
        out.append(f'<div id="{id}-r{i}" class="row" style="top:{i * (rh + 12)}px;height:{rh}px;padding:0 22px;border-radius:18px;background:{"#2f2f2d" if theme == "dark" else "rgba(255,255,255,0.7)"}">'
                   f'<div id="{id}-hl{i}" class="abs" style="inset:0;border-radius:18px;border:2.5px solid {CORAL};opacity:0"></div>'
                   f'{icon(ic, rh - 40)}<div style="margin-left:20px"><div style="font-size:{fs}px;font-weight:600">{esc(t)}</div><div style="font-size:{fs - 8}px;color:{sub_c};margin-top:2px">{esc(s)}</div></div>'
                   f'<div id="{id}-b{i}" class="btn" style="right:22px;top:{(rh - (fs + 22)) // 2}px;height:{fs + 22}px;width:{bw}px;background:{btn_bg};color:{btn_c};font-size:{fs - 6}px">'
                   f'<span id="{id}-bt{i}">{esc(b)}</span></div></div>')
        A[f"b{i}"] = (x + w - 22 - bw // 2, y + i * (rh + 12) + rh // 2)
        A[f"r{i}"] = (x + w // 2, y + i * (rh + 12) + rh // 2)
    col = "#ececea" if theme == "dark" else "#1d1d1f"
    return f'<div id="{id}" class="box" style="left:{x}px;top:{y}px;width:{w}px;height:{len(rows) * (rh + 12)}px;color:{col}">{"".join(out)}</div>', A


def toggle(id, on=False, w=92, h=54):
    return (f'<div id="{id}" style="position:relative;width:{w}px;height:{h}px;border-radius:{h}px;background:#d5d6da;flex:none">'
            f'<div id="{id}-on" class="abs" style="inset:0;border-radius:{h}px;background:{GREEN};opacity:{1 if on else 0}"></div>'
            f'<div id="{id}-k" class="abs" style="left:3px;top:3px;width:{h - 6}px;height:{h - 6}px;border-radius:50%;background:#fff;box-shadow:0 2px 6px rgba(0,0,0,0.25);transform:translateX({w - h if on else 0}px)"></div></div>')


def chip(id, kind, label, fs=24, theme="dark"):
    """Attachment chip (file in a composer)."""
    colors = {"txt": "#3a7bf2", "wav": "#f08a3e", "img": "#7b61ff", "pdf": "#e5483b", "md": "#1d1d1f", "html": "#e34c26"}
    bg = "#34342f" if theme == "dark" else "#fff"
    return (f'<div id="{id}" style="display:inline-flex;align-items:center;gap:12px;height:{fs + 34}px;padding:0 18px 0 10px;border-radius:14px;background:{bg};border:1px solid rgba(255,255,255,0.1);margin-right:12px;opacity:0">'
            f'<div style="width:{fs + 14}px;height:{fs + 14}px;border-radius:8px;background:{colors.get(kind, "#666")};color:#fff;font-size:{int(fs * 0.5)}px;font-weight:800;display:flex;align-items:center;justify-content:center">{kind.upper()}</div>'
            f'<span style="font-size:{fs}px;font-weight:500">{esc(label)}</span></div>')


def file_icon(id, x, y, kind, label, size=120, theme="light"):
    colors = {"txt": "#3a7bf2", "wav": "#f08a3e", "img": "#7b61ff", "pdf": "#e5483b", "md": "#1d1d1f", "html": "#e34c26", "zip": "#8e8e93"}
    c = colors.get(kind, "#666")
    return (f'<div id="{id}" class="box" style="left:{x}px;top:{y}px;width:{size}px;height:{int(size * 1.5)}px;text-align:center">'
            f'<div style="position:relative;width:{size}px;height:{int(size * 1.2)}px;border-radius:12px;background:#fff;box-shadow:0 10px 24px rgba(0,0,0,0.18)">'
            f'<div style="position:absolute;left:{size * 0.18}px;top:{size * 0.38}px;padding:4px 8px;border-radius:6px;background:{c};color:#fff;font-size:{int(size * 0.16)}px;font-weight:800">{kind.upper()}</div>'
            + "".join(f'<div style="position:absolute;left:{size * 0.18}px;right:{size * 0.18}px;top:{size * (0.66 + k * 0.1)}px;height:{max(2, size * 0.035)}px;border-radius:2px;background:#d9dde5"></div>' for k in range(3))
            + f'</div><div style="margin-top:10px;font-size:{int(size * 0.2)}px;font-weight:600;color:#1d1d1f;text-shadow:0 1px 8px rgba(255,255,255,0.8)">{esc(label)}</div></div>')


def browser(id, x, y, w, h, url, img, theme="light", shot_w=None):
    """Browser window with a URL bar and a real screenshot that can scroll (mv on #{id}-shot)."""
    sw = shot_w or w
    bar = (f'<div class="abs" style="left:150px;right:150px;top:13px;height:40px;border-radius:12px;background:{"rgba(0,0,0,0.06)" if theme == "light" else "rgba(255,255,255,0.08)"};'
           f'display:flex;align-items:center;justify-content:center;gap:10px;font-size:21px;font-weight:500;opacity:0.85">'
           f'<svg width="14" height="18" viewBox="0 0 14 18"><rect x="1" y="7" width="12" height="10" rx="2" fill="currentColor"/><path d="M4 7V5a3 3 0 0 1 6 0v2" stroke="currentColor" stroke-width="2" fill="none"/></svg>{esc(url)}</div>')
    body = f'<div class="abs" style="left:0;right:0;top:66px;bottom:0;overflow:hidden;background:#fff"><img id="{id}-shot" class="shot" src="{esc(img)}" style="width:{sw}px"></div>'
    return (f'<div id="{id}" class="win {theme}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="tl3"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i></div>{bar}{body}</div>')


def notif(id, x, y, w, icon_, title, body, theme="glass", h=118):
    bg = {"glass": "rgba(255,255,255,0.72)", "green": "rgba(140,210,90,0.55)", "dark": "rgba(30,30,32,0.85)"}[theme]
    col = "#f2f2f2" if theme == "dark" else "#1d1d1f"
    return (f'<div id="{id}" class="box" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:30px;background:{bg};border:1.5px solid rgba(255,255,255,0.8);'
            f'backdrop-filter:blur(24px);box-shadow:0 18px 40px rgba(20,60,40,0.18);display:flex;align-items:center;gap:20px;padding:0 26px;color:{col}">'
            f'{icon(icon_, h - 44)}<div style="min-width:0"><div style="font-size:27px;font-weight:700">{esc(title)}</div><div style="font-size:24px;opacity:0.75;margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{esc(body)}</div></div></div>')


def comment_row(id, y, user, text, ava, w, accent=False, ago="1m"):
    tcol = ACC if accent else "#1d1d1f"
    return (f'<div id="{id}" class="row" style="top:{y}px;height:96px;padding:0 30px;gap:20px">'
            f'<div style="width:60px;height:60px;border-radius:50%;overflow:hidden;flex:none;background:#ccc">{"<img src=" + chr(34) + esc(ava) + chr(34) + " style=" + chr(34) + "width:100%;height:100%;object-fit:cover" + chr(34) + ">" if ava else ""}</div>'
            f'<div><div style="font-size:24px;font-weight:700">{esc(user)} <span style="font-weight:400;opacity:0.5">{ago}</span></div>'
            f'<div style="font-size:26px;font-weight:{700 if accent else 400};color:{tcol}">{esc(text)}</div></div>'
            f'<svg id="{id}-heart" style="position:absolute;right:34px;top:30px;opacity:0" width="34" height="30" viewBox="0 0 34 30"><path d="M17 29S2 19.5 2 9.5C2 5 5.5 2 9.5 2c3 0 5.6 1.8 7.5 4.5C18.9 3.8 21.5 2 24.5 2 28.5 2 32 5 32 9.5 32 19.5 17 29 17 29z" fill="#ff2d55"/></svg></div>')


def ava_circle(src, d, extra=""):
    return f'<div style="width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;flex:none;{extra}"><img src="{esc(src)}" style="width:100%;height:100%;object-fit:cover"></div>'


# ============================================================== captions
def caption(i0, i1, text=None, y=None, theme="light", blue=(), out=None, fs=None, flip=None, lead=0.06, maxw=None, weight=500):
    """Word-by-word caption for spoken words i0..i1-1 (indices into words.json).

    text   corrected wording (same word count maps 1:1; otherwise spread over the spoken span)
    y      top of the caption block (default: layout cap_y, or cap_dark_y for theme="dark")
    blue   word positions (0-based within this caption) shown in the accent blue
    out    ("whip", t) | ("blur", t) | None (auto: whips with the scene, else blurs before the next caption)
    flip   time at which a dark-theme caption turns light-theme (curtain lift)
    """
    spoken = WORDS[i0:i1]
    toks = (text.split() if text else [w["w"] for w in spoken])
    if len(toks) == len(spoken):
        times = [w["s"] for w in spoken]
    else:
        a, b = spoken[0]["s"], spoken[-1]["s"]
        times = [a + (b - a) * k / max(1, len(toks) - 1) for k in range(len(toks))]
    fs = fs or L["cap_fs"]; lh = int(fs * 1.5)
    maxw = maxw or L["cap_w"]
    if y is None: y = L["cap_dark_y"] if theme == "dark" else L["cap_y"]
    CAPS.append(dict(toks=toks, times=[round(t - lead, 3) for t in times], y=y, theme=theme, blue=set(blue), out=out, fs=fs, lh=lh, maxw=maxw, flip=flip, weight=weight))


def cap(phrase_start, n, text=None, after=0, **kw):
    """Caption by spoken words: starts at the first spoken word matching `phrase_start` (after index `after`), covering n words."""
    i0 = word_index(phrase_start, after)
    caption(i0, i0 + n, text, **kw)
    return i0 + n


def _cap_layout(toks, k, fs, maxw, weight):
    """Greedy centred wrap of the first k tokens. Returns [(x, line)] for each of the k tokens (x = left edge)."""
    sp = tw(" ", fs, weight)
    lines = [[]]; widths = [0.0]
    for i in range(k):
        wd = tw(toks[i], fs, weight)
        add = wd if not lines[-1] else sp + wd
        if lines[-1] and widths[-1] + add > maxw:
            lines.append([i]); widths.append(wd)
        else:
            lines[-1].append(i); widths[-1] += add
    pos = {}
    for li, (ln, wd) in enumerate(zip(lines, widths)):
        x = (W - wd) / 2
        for i in ln:
            pos[i] = (round(x, 1), li); x += tw(toks[i], fs, weight) + sp
    return [pos[i] for i in range(k)]


def _write_captions():
    """One sub-composition holding every caption group as its own clip."""
    whips = sorted(s.t1 - 0.34 for s in SCENES if s.exit == "whip")
    fades = sorted(s.t1 - (0.5 if s.exit == "iris" else 0.3) for s in SCENES if s.exit in ("fade", "iris"))
    groups, js = [], []
    for gi, c in enumerate(CAPS):
        n = len(c["toks"]); t0 = c["times"][0]
        nxt = CAPS[gi + 1]["times"][0] if gi + 1 < len(CAPS) else DUR
        out = c["out"]
        if out is None:
            w = [t for t in whips if t0 + 0.2 < t < nxt + 0.25]
            f = [t for t in fades if t0 + 0.2 < t < nxt + 0.25]
            out = ("whip", w[0]) if w else (("blur", f[0]) if f else ("blur", round(nxt - 0.16, 3)))
        t_end = round(min(DUR, out[1] + 0.4), 3)
        gid = f"c{gi}"
        final = _cap_layout(c["toks"], n, c["fs"], c["maxw"], c["weight"])
        col = "#fff" if c["theme"] == "dark" else INK
        shadow = "0 2px 18px rgba(0,0,0,0.45)" if c["theme"] == "dark" else "0 0 22px rgba(255,255,255,0.65), 0 1px 2px rgba(255,255,255,0.6)"
        spans = []
        for i, tok in enumerate(c["toks"]):
            x, li = final[i]
            wc = ACC if i in c["blue"] else ""
            spans.append(f'<span id="{gid}w{i}" class="cw" style="left:{x}px;top:{li * c["lh"]}px;{"color:" + wc + ";" if wc else ""}">{esc(tok)}</span>')
        groups.append(f'<div id="{gid}" class="clip cg" data-start="{round(t0 - 0.02, 3)}" data-duration="{round(t_end - t0 + 0.02, 3)}" data-track-index="{1 + gi % 2}" '
                      f'style="top:{c["y"]}px;font-size:{c["fs"]}px;font-weight:{c["weight"]};color:{col};text-shadow:{shadow};filter:url(#cmb{gi})">{"".join(spans)}</div>')
        # word k appears at times[k]; earlier words glide to their re-centred positions
        for k in range(n):
            t = c["times"][k]
            gap = (c["times"][k + 1] - t - 0.005) if k + 1 < n else 0.3
            gd = round(max(0.05, min(0.3, gap)), 3)
            lay = _cap_layout(c["toks"], k + 1, c["fs"], c["maxw"], c["weight"])
            prev = _cap_layout(c["toks"], k, c["fs"], c["maxw"], c["weight"]) if k else []
            for i in range(k):
                if prev and prev[i] == lay[i]: continue
                dx = lay[i][0] - final[i][0]; dy = (lay[i][1] - final[i][1]) * c["lh"]
                js.append(f'tl.to("#{gid}w{i}", {{ x: {dx}, y: {dy}, duration: {gd}, ease: "power3.out" }}, {t});')
            dx = lay[k][0] - final[k][0]; dy = (lay[k][1] - final[k][1]) * c["lh"]
            js.append(f'tl.fromTo("#{gid}w{k}", {{ opacity: 0, x: {dx + 22}, y: {dy}, filter: "blur(10px)" }}, {{ opacity: 1, x: {dx}, y: {dy}, filter: "blur(0px)", duration: {gd}, ease: "power3.out", immediateRender: true }}, {t});')
        if c["flip"]:
            nonblue = ",".join(f'"#{gid}w{i}"' for i in range(n) if i not in c["blue"])
            if nonblue:
                js.append(f'tl.to([{nonblue}], {{ color: "{INK}", duration: 0.35 }}, {c["flip"]});')
            js.append(f'tl.to("#{gid}", {{ textShadow: "0 0 22px rgba(255,255,255,0.65), 0 1px 2px rgba(255,255,255,0.6)", duration: 0.35 }}, {c["flip"]});')
        if out[0] == "whip":
            js.append(f'tl.to("#cmb{gi} feGaussianBlur", {{ attr: {{ stdDeviation: "70 0" }}, duration: 0.34, ease: "power3.in" }}, {out[1]});')
            js.append(f'tl.to("#{gid}", {{ x: {-int(W * 1.12)}, duration: 0.34, ease: "power3.in" }}, {out[1]});')
        else:
            js.append(f'tl.to("#{gid}", {{ opacity: 0, filter: "blur(12px)", duration: 0.24, ease: "power2.in" }}, {out[1]});')
    filters = "".join(f'<filter id="cmb{i}" x="-30%" y="-50%" width="160%" height="200%"><feGaussianBlur stdDeviation="0 0"/></filter>' for i in range(len(CAPS)))
    doc = f'''<template>
  <style>
    @font-face {{ font-family: "InterV"; src: url("assets/fonts/Inter.ttf") format("truetype"); font-weight: 100 900; }}
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "InterV", sans-serif; font-variation-settings: "opsz" 32; -webkit-font-smoothing: antialiased; }}
    .cg {{ position: absolute; left: 0; width: {W}px; height: 400px; letter-spacing: -0.01em; }}
    .cw {{ position: absolute; white-space: nowrap; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
    <svg width="0" height="0" style="position:absolute"><defs>{filters}</defs></svg>
{chr(10).join(groups)}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join("      " + l for l in js)}
      tl.set({{}}, {{}}, {DUR});
      window.__timelines["captions"] = tl;
    }})();
  </script>
</template>
'''
    open(os.path.join(C, "captions.html"), "w", encoding="utf-8").write(doc)


# ============================================================== wallpaper camera, sound, index
def wall(t, f, scale=1.0, d=0.6, blur=None):
    """Re-frame the wallpaper at time t: f = 0 shows the most sky, 1 the most meadow. Usually on each whip."""
    WALL.append((round(t, 3), f, scale, d, blur))


SFX_FILES = {}


def sfx(name, t, vol=0.5, d=None):
    if t < 0 or t >= DUR: return
    SFX.append((round(t, 3), name, vol, d))


def main_js(code):
    MAIN_JS.append(code)


def build(music="assets/music/bed.wav", music_vol=0.16, voice="assets/voice/voice.wav", wallpaper="assets/wallpaper.jpg", tail_silence=True):
    for s in SCENES: s.write()
    _write_captions()
    # sfx durations from the files themselves
    import wave as _wave
    lens = {}
    for (_, n, _, _) in SFX:
        if n not in lens:
            pth = os.path.join(OUT, "assets", "sfx", n + ".wav")
            with _wave.open(pth) as wf: lens[n] = wf.getnframes() / wf.getframerate()
    SFX.sort()
    audio = "\n".join(f'      <audio id="sfx{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{round(min(d or lens[n], lens[n], DUR - t - 0.01), 3)}" data-track-index="{60 + i % 12}" data-volume="{v}"></audio>'
                      for i, (t, n, v, d) in enumerate(SFX))
    hosts = "\n".join(f'      <div id="h-{s.name}" class="host" data-composition-id="{s.name}" data-composition-src="compositions/{s.name}.html" data-start="{s.t0}" data-duration="{round(s.t1 - s.t0, 3)}" '
                      f'data-track-index="{2 + i}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{s.z}"></div>' for i, s in enumerate(SCENES))
    # wallpaper geometry: cover the frame with room to pan vertically
    iw, ih = Image.open(os.path.join(OUT, wallpaper)).size
    sc = max(W / iw, H / ih) * (1.0 if ih / iw * W >= H * 1.15 else 1.18)
    dw, dh = iw * sc, ih * sc
    rx, ry = max(0, dw - W), max(0, dh - H)
    keys = []
    for (t, f, s, d, blur) in sorted(WALL):
        y = -ry * f; x = -rx / 2
        v = f"x: {x:.1f}, y: {y:.1f}, scale: {s}"
        if blur is not None: v += f', filter: "blur({blur}px)"'
        keys.append(f'tl.to("#wallimg", {{ {v}, duration: {d}, ease: "power3.inOut" }}, {t});')
    f0 = sorted(WALL)[0][1] if WALL else 0.5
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #6fa8e6; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      #wall {{ position: absolute; inset: 0; z-index: 0; overflow: hidden; }}
      #wallimg {{ position: absolute; left: 0; top: 0; width: {dw:.0f}px; height: {dh:.0f}px; transform-origin: 50% 50%; }}
      .host {{ position: absolute; inset: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
      <div id="wall"><img id="wallimg" src="{wallpaper}" alt="" /></div>
{hosts}
      <div id="h-captions" class="host" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{DUR}" data-track-index="40" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:80"></div>
{vtrack}
{mtrack}
{audio}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.set("#wallimg", {{ x: {-rx / 2:.1f}, y: {-ry * f0:.1f}, scale: 1 }}, 0);
      {chr(10).join("      " + k for k in keys)}
      {chr(10).join(MAIN_JS)}
      tl.set({{}}, {{}}, {DUR});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(index)
    return len(SCENES), len(CAPS), len(SFX)
