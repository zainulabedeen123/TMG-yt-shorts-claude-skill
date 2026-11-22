"""Electric Blue reel engine. Presenter on a black spotlight stage, electric-blue glowing type behind the head,
editor-style selection boxes, a glass panel with white crosses and glossy capsules, pixel blocks, corner brackets,
swoosh arcs, phone cards, outline words, full-frame b-roll worlds and black end cards.
A per-video build.py imports this, calls init(), declares scenes + hosts, then build_fx() and build_index()."""
import os, random
OUT = C = None
DUR = 0.0
def init(out, dur):
    global OUT, C, DUR
    OUT, DUR = out, dur
    C = os.path.join(out, "compositions"); os.makedirs(C, exist_ok=True)
    for f in os.listdir(C):
        if f.endswith(".html"): os.remove(os.path.join(C, f))

CSS = r'''
    #root { position: absolute; inset: 0; overflow: hidden; }
    .grp { position: absolute; inset: 0; }
    .glow { position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Outfit", sans-serif; font-weight: 800; line-height: 1.0; letter-spacing: -0.035em; white-space: nowrap;
      filter: drop-shadow(0 0 6px rgba(120, 190, 255, 0.95)) drop-shadow(0 0 26px rgba(30, 110, 255, 0.85)) drop-shadow(0 0 60px rgba(10, 70, 255, 0.55)); }
    .cond { position: absolute; left: 0; width: 1080px; text-align: center; font-family: "League Gothic", sans-serif; font-weight: 400; line-height: 0.92; letter-spacing: 0.005em; text-transform: uppercase; white-space: nowrap;
      filter: drop-shadow(0 0 8px rgba(120, 190, 255, 0.9)) drop-shadow(0 0 34px rgba(20, 100, 255, 0.8)); }
    .ch { display: inline-block; padding: 0 0.04em; margin: 0 -0.04em; color: transparent; -webkit-background-clip: text; background-clip: text;
      background-image: linear-gradient(180deg, #eaf7ff 0%, #8fd0ff 26%, #3c8dff 62%, #1544ff 100%); }
    .lead { position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Outfit", sans-serif; font-weight: 400; font-size: 52px; letter-spacing: -0.01em; color: #fff; white-space: nowrap;
      text-shadow: 0 2px 12px rgba(0, 0, 0, 0.7); }
    .lead span { display: inline-block; margin: 0 0.12em; }
    .sel { position: absolute; height: 62px; border: 2.5px solid #fff; box-shadow: 0 0 18px rgba(40, 120, 255, 0.35); }
    .sel .fill { position: absolute; inset: 0; background: linear-gradient(90deg, #1f5bff 0%, #2f8dff 55%, #7fd0ff 100%); transform-origin: 0 50%; }
    .sel .h { position: absolute; width: 13px; height: 13px; background: #fff; border: 2px solid #1f5bff; }
    .sel .t { position: absolute; left: 0; right: 0; top: 6px; text-align: center; font-family: "Outfit", sans-serif; font-weight: 500; font-size: 40px; color: #fff; white-space: nowrap; text-shadow: 0 1px 4px rgba(0, 20, 80, 0.5); }
    .panel { position: absolute; border-radius: 34px; background: linear-gradient(180deg, rgba(70, 110, 255, 0.12), rgba(60, 70, 230, 0.3));
      box-shadow: inset 0 0 0 3px rgba(130, 170, 255, 0.75), inset 0 0 60px rgba(90, 150, 255, 0.35), 0 0 50px rgba(40, 90, 255, 0.35);
      backdrop-filter: blur(6px); -webkit-backdrop-filter: blur(6px); }
    .panel::after { content: ""; position: absolute; inset: 0; border-radius: 34px; background: linear-gradient(160deg, rgba(160, 230, 255, 0.22), rgba(160, 230, 255, 0) 30%, rgba(150, 110, 255, 0) 70%, rgba(150, 110, 255, 0.25)); }
    .cross { position: absolute; width: 96px; height: 96px; }
    .cross::before, .cross::after { content: ""; position: absolute; left: 0; top: 37px; width: 96px; height: 22px; border-radius: 11px; background: #fff; box-shadow: 0 0 14px rgba(255, 255, 255, 0.45); }
    .cross::after { transform: rotate(90deg); }
    .caps { position: absolute; border-radius: 999px; background: linear-gradient(180deg, #9cc4ff 0%, #4c8cff 35%, #1d4fe0 100%);
      box-shadow: inset 0 6px 8px rgba(255, 255, 255, 0.55), inset 0 -8px 14px rgba(0, 20, 90, 0.45), 0 14px 30px rgba(0, 30, 140, 0.45); }
    .dots i { display: inline-block; width: 12px; height: 12px; margin-right: 8px; border-radius: 50%; background: #3d8bff; box-shadow: 0 0 8px #3d8bff; }
    .px { position: absolute; width: 46px; height: 46px; background: #2f7dff; box-shadow: 0 0 18px rgba(60, 140, 255, 0.85); }
    .brk { position: absolute; }
    .brk i { position: absolute; width: 38px; height: 38px; border-color: #fff; border-style: solid; border-width: 0; }
    .brk .a { left: 0; top: 0; border-left-width: 6px; border-top-width: 6px; }
    .brk .b { right: 0; top: 0; border-right-width: 6px; border-top-width: 6px; }
    .brk .c { left: 0; bottom: 0; border-left-width: 6px; border-bottom-width: 6px; }
    .brk .d { right: 0; bottom: 0; border-right-width: 6px; border-bottom-width: 6px; }
    .phone { position: absolute; border-radius: 34px; padding: 10px; background: linear-gradient(180deg, #ffffff, #e6ebf5); box-shadow: 0 24px 50px rgba(0, 0, 0, 0.6), 0 0 30px rgba(40, 110, 255, 0.35); }
    .phone .s { position: absolute; inset: 10px; border-radius: 26px; overflow: hidden; background: #fff; }
    .phone .s img { position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; object-position: top center; }
    .outl { position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Outfit", sans-serif; font-weight: 800; letter-spacing: -0.02em; color: #fff; white-space: nowrap;
      -webkit-text-stroke: 5px #0b0d16; paint-order: stroke fill; filter: drop-shadow(0 8px 14px rgba(0, 0, 0, 0.6)); }
    .outl span { display: inline-block; }
    .world { position: absolute; inset: 0; overflow: hidden; background: #05060a; }
    .world img.bg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; object-position: top center; }
    .world .shade { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(3, 6, 20, 0.95) 0%, rgba(3, 6, 20, 0.86) 30%, rgba(3, 6, 20, 0.45) 48%, rgba(3, 6, 20, 0.25) 70%, rgba(3, 6, 20, 0.8) 100%); }
    .endbg { position: absolute; inset: 0; background: radial-gradient(60% 40% at 50% 50%, #10131f 0%, #05060a 70%);
      }
    .endbg::after { content: ""; position: absolute; inset: 0; background-image: radial-gradient(circle, rgba(120, 150, 220, 0.16) 0 1.6px, transparent 2.2px); background-size: 42px 42px; }
    .src { position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Outfit", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255, 255, 255, 0.85); white-space: nowrap; text-shadow: 0 2px 8px rgba(0, 0, 0, 0.9); }
    .card { position: absolute; border-radius: 26px; background: linear-gradient(180deg, #ffffff, #eef2fa); box-shadow: 0 22px 46px rgba(0, 0, 0, 0.6), 0 0 26px rgba(40, 110, 255, 0.3); font-family: "Outfit", sans-serif; color: #0d1430; }
'''

LIB = r'''
      const NS = "http://www.w3.org/2000/svg";
      const $ = (id) => document.getElementById(id);
      function letters(el) {
        const txt = el.textContent; el.textContent = "";
        const spans = [...txt].map((c) => { const s = document.createElement("span"); s.className = "ch"; s.textContent = c === " " ? " " : c; el.appendChild(s); return s; });
        const W = el.scrollWidth;
        spans.forEach((s, i) => {
          s.style.backgroundSize = W + "px 100%";
          s.style.backgroundPosition = -s.offsetLeft + "px 0";
          const f = document.createElementNS(NS, "filter"); f.setAttribute("id", el.id + "-f" + i); f.setAttribute("x", "-80%"); f.setAttribute("width", "260%"); f.setAttribute("y", "-80%"); f.setAttribute("height", "260%");
          const b = document.createElementNS(NS, "feGaussianBlur"); b.setAttribute("stdDeviation", "0 0"); f.appendChild(b);
          $(P + "-defs").appendChild(f);
          s.style.filter = "url(#" + el.id + "-f" + i + ")"; s._blur = b;
        });
        return spans;
      }
      // glow build: each letter comes in blurred and a bit large, then snaps sharp
      function build(id, t0, step) {
        letters($(id)).forEach((s, i) => { const t = t0 + i * (step || 0.045);
          tl.fromTo(s, { scale: 1.45, opacity: 0, y: -10 }, { scale: 1, opacity: 1, y: 0, duration: 0.22, ease: "expo.out" }, t);
          tl.fromTo(s._blur, { attr: { stdDeviation: "14 14" } }, { attr: { stdDeviation: "0 0" }, duration: 0.22, ease: "expo.out" }, t); });
      }
      function words(sel, t0, step) { [...document.querySelectorAll(sel + " span")].forEach((w, i) => {
          tl.fromTo(w, { y: 26, opacity: 0, rotation: i % 2 ? 8 : -8, scale: 0.7 }, { y: 0, opacity: 1, rotation: 0, scale: 1, duration: 0.24, ease: "back.out(2.4)" }, t0 + i * (step || 0.14)); }); }
      function selbox(id, t, cps) { const el = $(id), tx = el.querySelector(".t"), full = tx.textContent, o = { n: 0 }; tx.textContent = "";
        tl.fromTo(el, { opacity: 0, scaleX: 0.3 }, { opacity: 1, scaleX: 1, duration: 0.18, ease: "expo.out" }, t);
        tl.fromTo(el.querySelector(".fill"), { scaleX: 0 }, { scaleX: 1, duration: 0.3, ease: "power2.out" }, t + 0.08);
        tl.fromTo(o, { n: 0 }, { n: full.length, duration: full.length / (cps || 30), ease: "none", onUpdate: () => { tx.textContent = full.slice(0, Math.round(o.n)); } }, t + 0.2); }
      function drop(sel, t0, step) { [...document.querySelectorAll(sel + " span")].forEach((s, i) => {
          tl.fromTo(s, { y: -90, opacity: 0, rotation: (i % 3 - 1) * 12, scale: 1.3 }, { y: 0, opacity: 1, rotation: 0, scale: 1, duration: 0.26, ease: "back.out(2)" }, t0 + i * (step || 0.05)); }); }
      function brackets(sel, t) { tl.fromTo(sel, { scale: 1.35, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.25, ease: "expo.out" }, t); }
      function swoosh(id, t, d) { tl.set(id, { opacity: 1 }, t); tl.fromTo(id, { attr: { "stroke-dashoffset": 1.25 } }, { attr: { "stroke-dashoffset": -0.4 }, duration: d || 0.42, ease: "power2.inOut" }, t); tl.set(id, { opacity: 0 }, t + (d || 0.42)); }
      function card(sel, t, r) { tl.fromTo(sel, { x: 160, y: 80, rotation: (r || 8) + 14, opacity: 0, scale: 0.7 }, { x: 0, y: 0, rotation: r || 8, opacity: 1, scale: 1, duration: 0.38, ease: "back.out(1.6)" }, t); }
      function pop(sel, t, r) { tl.fromTo(sel, { scale: 0.2, opacity: 0, rotation: (r || 0) - 30 }, { scale: 1, opacity: 1, rotation: r || 0, duration: 0.32, ease: "back.out(2.2)" }, t); }
      function out(sel, t, d) { tl.to(sel, { opacity: 0, scale: 0.92, filter: "blur(10px)", duration: d || 0.18, ease: "power2.in" }, t); }
      function count(id, t, d, to) { const el = $(id), o = { v: 0 }; tl.fromTo(o, { v: 0 }, { v: to, duration: d, ease: "power2.out", onUpdate: () => { el.textContent = Math.round(o.v); } }, t); }
      function draw(sel, t, d) { tl.fromTo(sel, { attr: { "stroke-dasharray": "0 1" } }, { attr: { "stroke-dasharray": "1 0" }, duration: d, ease: "power2.inOut" }, t); }
      function flick(sel, t, n) { for (let k = 0; k < (n || 6); k++) tl.set(sel, { opacity: k % 2 ? 0.15 : 1 }, t + k * 0.05); }
'''

def scene(name, body, js, css=""):
    html = f'''<template>
  <style>{CSS}{css}  </style>
  <div id="root" data-composition-id="{name}" data-width="1080" data-height="1920">
    <svg width="0" height="0" style="position:absolute"><defs id="{name}-defs">
      <linearGradient id="{name}-sw" x1="0" x2="1"><stop offset="0" stop-color="#1f5bff" stop-opacity="0" /><stop offset="0.7" stop-color="#3d8bff" /><stop offset="1" stop-color="#ffffff" /></linearGradient></defs></svg>
{body}
  </div>
  <script>
    (function () {{
      const P = "{name}";
      const tl = gsap.timeline({{ paused: true }});
{LIB}
{js}
      window.__timelines["{name}"] = tl;
    }})();
  </script>
</template>
'''
    open(os.path.join(C, name + ".html"), "w", encoding="utf-8").write(html)

HOSTS = []
def host(name, start, end, z, room=False):
    HOSTS.append((name, start, round(end - start, 3), z, room))

# ---------- markup helpers
def sel(i, x, y, w, text, h=62, fs=40):
    hs = ''.join(f'<div class="h" style="left: {l}; top: {t}"></div>' for l, t in (("-9px", "-9px"), (f"{w - 9}px", "-9px"), ("-9px", f"{h - 9}px"), (f"{w - 9}px", f"{h - 9}px")))
    return f'<div id="{i}" class="sel" style="left: {x}px; top: {y}px; width: {w}px; height: {h}px; transform-origin: 50% 50%"><div class="fill"></div>{hs}<div class="t" style="font-size: {fs}px; top: {int((h - fs * 1.25) / 2)}px">{text}</div></div>'
def lead(i, y, text, fs=52):
    return f'<div id="{i}" class="lead" style="top: {y}px; font-size: {fs}px">' + ''.join(f'<span>{w}</span>' for w in text.split()) + '</div>'
def glow(i, y, text, fs):
    return f'<div id="{i}" class="glow" style="top: {y}px; font-size: {fs}px">{text}</div>'
def cond(i, y, text, fs):
    return f'<div id="{i}" class="cond" style="top: {y}px; font-size: {fs}px">{text}</div>'
def outl(i, y, text, fs):
    return f'<div id="{i}" class="outl" style="top: {y}px; font-size: {fs}px">' + ''.join(f'<span>{c if c != " " else "&nbsp;"}</span>' for c in text) + '</div>'
def brk(i, x, y, w, h):
    return f'<div id="{i}" class="brk" style="left: {x}px; top: {y}px; width: {w}px; height: {h}px"><i class="a"></i><i class="b"></i><i class="c"></i><i class="d"></i></div>'
def phone(i, x, y, w, h, img, rot=8):
    return f'<div id="{i}" class="phone" style="left: {x}px; top: {y}px; width: {w}px; height: {h}px; transform: rotate({rot}deg)"><div class="s"><img src="{img}" /></div></div>'
def swoosh_svg(i, d, name, width=14):
    return f'<svg style="position:absolute; left:0; top:0; overflow: visible" width="1080" height="1920" viewBox="0 0 1080 1920"><path id="{i}" d="{d}" fill="none" stroke="url(#{name}-sw)" stroke-width="{width}" stroke-linecap="round" pathLength="1" stroke-dasharray="0.42 1.2" stroke-dashoffset="1.25" style="opacity: 0; filter: drop-shadow(0 0 8px #3d8bff)" /></svg>'
def scrib_svg(i, cx, cy, rx, ry):
    d = f"M {cx - rx} {cy} C {cx - rx} {cy - ry * 1.1}, {cx + rx * 1.05} {cy - ry * 1.15}, {cx + rx} {cy - ry * 0.1} S {cx - rx * 0.4} {cy + ry * 1.3}, {cx - rx * 0.95} {cy - ry * 0.25}"
    return f'<svg style="position:absolute; left:0; top:0; overflow: visible" width="1080" height="1920" viewBox="0 0 1080 1920"><path id="{i}" d="{d}" fill="none" stroke="#2f7dff" stroke-width="9" stroke-linecap="round" pathLength="1" stroke-dasharray="0 1" style="filter: drop-shadow(0 0 6px #2f7dff)" /></svg>'
def stage_props(p, panel=(300, 640, 480, 740)):
    x, y, w, h = panel
    return f'''<div id="{p}-panel" class="panel" style="left: {x}px; top: {y}px; width: {w}px; height: {h}px"></div>
    <div id="{p}-x1" class="cross" style="left: {x - 40}px; top: {y - 30}px; transform: rotate(45deg) scale(0.62)"></div>
    <div id="{p}-x2" class="cross" style="left: {x + w - 50}px; top: {y + int(h * 0.42)}px; transform: rotate(45deg)"></div>
    <div id="{p}-c1" class="caps" style="left: 150px; top: 250px; width: 190px; height: 74px; transform: rotate(-38deg)"></div>
    <div id="{p}-c2" class="caps" style="left: 790px; top: 330px; width: 160px; height: 70px; transform: rotate(-52deg)"></div>
    <div id="{p}-dots" class="dots" style="position:absolute; left: 262px; top: 296px"><i></i><i></i><i></i></div>'''
def stage_js(p, t_in, t_out):
    return f'''
      tl.fromTo("#{p}-panel", {{ opacity: 0, scaleY: 0.6, y: 120 }}, {{ opacity: 1, scaleY: 1, y: 0, duration: 0.35, ease: "expo.out" }}, {t_in});
      pop("#{p}-x1", {t_in + 0.08}, 45); pop("#{p}-x2", {t_in + 0.14}, 45);
      tl.to("#{p}-x1", {{ rotation: 0, duration: 0.5, ease: "back.out(2)" }}, {t_in + 0.9}); tl.to("#{p}-x2", {{ rotation: 0, duration: 0.5, ease: "back.out(2)" }}, {t_in + 1.1});
      tl.fromTo("#{p}-c1", {{ x: -260, y: -120, opacity: 0 }}, {{ x: 0, y: 0, opacity: 1, duration: 0.45, ease: "expo.out" }}, {t_in + 0.05});
      tl.fromTo("#{p}-c2", {{ x: 260, y: -120, opacity: 0 }}, {{ x: 0, y: 0, opacity: 1, duration: 0.45, ease: "expo.out" }}, {t_in + 0.1});
      tl.fromTo("#{p}-dots", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.25 }}, {t_in + 0.3});
      tl.to(["#{p}-c1", "#{p}-c2"], {{ y: -14, duration: 1.6, ease: "sine.inOut", yoyo: true, repeat: 3 }}, {t_in + 0.5});
      out(["#{p}-panel", "#{p}-x1", "#{p}-x2", "#{p}-c1", "#{p}-c2", "#{p}-dots"], {t_out}, 0.2);'''
def pixels(p, spots, t0, t1, seed=3):
    R = random.Random(seed)
    html = '\n'.join(f'<div id="{p}-px{i}" class="px" style="left: {x}px; top: {y}px; width: {s}px; height: {s}px; opacity: 0"></div>' for i, (x, y, s) in enumerate(spots))
    js = '\n'.join(f'      flick("#{p}-px{i}", {t0 + R.uniform(0, 0.4):.2f}, {R.randint(3, 7)}); tl.to("#{p}-px{i}", {{ opacity: {R.uniform(0.35, 0.9):.2f}, duration: 0.01 }}, {t0 + 0.5:.2f}); tl.to("#{p}-px{i}", {{ opacity: 0, duration: 0.15 }}, {t1:.2f});' for i in range(len(spots)))
    return html, js


# =============================================================== FX layer: opening halftone flash, pixel glitches, flashes
def build_fx(flashes=(), halftone=(0.0,)):
    fx_html = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; pointer-events: none; }}
    #fx-ht {{ position: absolute; inset: -200px; opacity: 0;
      background-image: radial-gradient(circle, rgba(255, 255, 255, 0.95) 0 5px, transparent 6.5px); background-size: 22px 22px;
      -webkit-mask-image: radial-gradient(ellipse 48% 40% at 50% 46%, transparent 0 48%, #000 62%, #000 82%, transparent 100%);
      mask-image: radial-gradient(ellipse 48% 40% at 50% 46%, transparent 0 48%, #000 62%, #000 82%, transparent 100%); }}
    #fx-cyan {{ position: absolute; inset: 0; opacity: 0; background: radial-gradient(70% 55% at 50% 45%, rgba(40, 200, 255, 0.55), rgba(0, 120, 255, 0.75)); mix-blend-mode: screen; }}
    #fx-flash {{ position: absolute; inset: 0; opacity: 0; background: #e8f4ff; }}
    #fx-vig {{ position: absolute; inset: 0; background: radial-gradient(120% 80% at 50% 42%, rgba(0,0,0,0) 60%, rgba(0, 0, 0, 0.5) 100%); }}
  </style>
  <div id="root" data-composition-id="fx" data-width="1080" data-height="1920">
    <div id="fx-vig" data-layout-ignore></div>
    <div id="fx-cyan" data-layout-ignore></div>
    <div id="fx-ht" data-layout-ignore></div>
    <div id="fx-flash" data-layout-ignore></div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      {list(halftone)}.forEach((t) => {{
        tl.fromTo("#fx-cyan", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.34, ease: "power2.in" }}, t);
        tl.fromTo("#fx-ht", {{ opacity: 1, scale: 0.85 }}, {{ opacity: 0, scale: 1.35, duration: 0.42, ease: "power2.out" }}, t + 0.06);
      }});
      {list(flashes)}.forEach((t) => {{ tl.set("#fx-flash", {{ opacity: 0.85 }}, t); tl.to("#fx-flash", {{ opacity: 0, duration: 0.22, ease: "power2.out" }}, t + 0.01); }});
      window.__timelines["fx"] = tl;
    }})();
  </script>
</template>
'''
    open(os.path.join(C, "fx.html"), "w", encoding="utf-8").write(fx_html)


# =============================================================== SFX + index
sfx_dur = {'whoosh-short':0.57,'whoosh':0.57,'pop':0.72,'click-soft':0.37,'click':0.37,'key-press':0.4,'typing':1.3,'glitch-3':0.6,'glitch-1':0.3,'impact-bass-1':1.2}
SFX = []
def s(name, vol, *times, d=None):
    for t in times: SFX.append((t, name, vol, round(min(d or sfx_dur[name], DUR - t - 0.01), 2)))

def build_index(camera_js, music_vol=0.25):
    SFX.sort()
    audio = '\n'.join(f'      <audio id="sfx{i}" class="clip" src="assets/sfx/{n}.mp3" data-start="{t}" data-duration="{d}" data-track-index="{40 + i % 9}" data-volume="{v}"></audio>' for i, (t, n, v, d) in enumerate(SFX))
    hosts = '\n'.join(f'      <div id="{n}" class="host{" cam" if room else ""}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{st}" data-duration="{du}" data-track-index="{2 + i}" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:{z}"></div>' for i, (n, st, du, z, room) in enumerate(HOSTS))
    room_ids = [f'"#{n}"' for (n, _, _, _, room) in HOSTS if room]
    index = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #05060a; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      #stage-bg {{ position: absolute; inset: 0; z-index: 0; background: #05060a; }}
      .cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 0 0; }}
      #camV {{ z-index: 1; }}
      #camC {{ z-index: 30; }}
      #stage, #cutout {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #light {{ position: absolute; inset: 0; z-index: 2; pointer-events: none; }}
      #cone {{ position: absolute; left: 290px; top: -60px; width: 500px; height: 1500px; background: linear-gradient(180deg, rgba(255, 255, 255, 0.34) 0%, rgba(230, 236, 255, 0.12) 45%, rgba(230, 236, 255, 0) 92%);
        clip-path: polygon(40% 0, 60% 0, 100% 100%, 0 100%); filter: blur(22px); mix-blend-mode: screen; }}
      #lamp {{ position: absolute; left: 470px; top: -40px; width: 140px; height: 90px; border-radius: 50%; background: radial-gradient(closest-side, #fff, rgba(255,255,255,0)); filter: blur(4px); }}
      #pool {{ position: absolute; left: 90px; top: 1180px; width: 900px; height: 330px; border-radius: 50%; background: radial-gradient(closest-side, rgba(220, 228, 255, 0.28), rgba(220, 228, 255, 0)); mix-blend-mode: screen; }}
      .host {{ position: absolute; inset: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <div id="stage-bg"></div>
      <div id="camV" class="cam">
        <video id="stage" class="clip" src="assets/stage.mp4" data-start="0" data-media-start="0" data-duration="{DUR}" data-track-index="1" muted playsinline></video>
        <div id="light"><div id="cone"></div><div id="lamp"></div><div id="pool"></div></div>
      </div>
      <div id="camC" class="cam">
        <video id="cutout" class="clip" src="assets/cutout.webm" data-start="0" data-media-start="0" data-duration="{DUR}" data-track-index="38" muted playsinline data-layout-allow-occlusion></video>
      </div>
{hosts}
      <div id="fx" class="host" data-composition-id="fx" data-composition-src="compositions/fx.html" data-start="0" data-duration="{DUR}" data-track-index="39" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:70"></div>
      <audio id="voice" class="clip" src="assets/voice/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="50" data-volume="1" data-timeline-role="voice"></audio>
      <audio id="music" class="clip" src="assets/music/bed.wav" data-start="0" data-duration="{DUR}" data-track-index="51" data-volume="{music_vol}" data-timeline-role="music"></audio>
{audio}
    </div>
    <script>
      const Z = (s, fx, fy, sx, sy) => {{ let x = sx - fx * s, y = sy - fy * s; x = Math.min(0, Math.max(1080 - 1080 * s, x)); y = Math.min(0, Math.max(1920 - 1920 * s, y)); return {{ x, y, scale: s }}; }};
      const cams = ["#camV", "#camC", {", ".join(room_ids)}];
      const W = Z(1, 540, 600, 540, 600), M = Z(1.2, 540, 600, 540, 640), C = Z(1.38, 540, 590, 540, 690);
      const tl = gsap.timeline({{ paused: true }});
      const punch = (t, a, k) => {{ tl.set(cams, {{ x: a.x - (k - 1) * 540 * a.scale, y: a.y - (k - 1) * 700 * a.scale, scale: a.scale * k }}, t); tl.to(cams, {{ ...a, duration: 0.4, ease: "expo.out" }}, t); }};
{camera_js}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(index)
    return len(HOSTS) + 1, len(SFX)
