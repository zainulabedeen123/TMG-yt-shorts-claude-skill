"""Red Italic Kinetic reel engine: shared CSS/JS, scene writer, reusable beat builders, FX layer and index builder.
A per-video build.py imports this, calls init(), declares its scenes, then build_fx() and build_index()."""
import os, random
OUT = C = None
DUR = 0.0
def init(out, dur):
    """Set the HyperFrames project folder and the film length in seconds."""
    global OUT, C, DUR
    OUT, DUR = out, dur
    C = os.path.join(out, "compositions"); os.makedirs(C, exist_ok=True)
    for f in os.listdir(C):
        if f.endswith(".html"): os.remove(os.path.join(C, f))

CSS = r'''
    #root { position: absolute; inset: 0; overflow: hidden; }
    .grp { position: absolute; inset: 0; }
    .lead { position: absolute; font-family: "Inter", sans-serif; font-style: italic; font-weight: 300; font-size: 56px; letter-spacing: -0.02em; color: #8a1020; white-space: nowrap; }
    .lead span { display: inline-block; }
    .hero { position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Inter", sans-serif; font-style: italic; font-weight: 900; line-height: 1.1; letter-spacing: -0.045em; white-space: nowrap; filter: drop-shadow(0 10px 12px rgba(90, 0, 10, 0.2)); }
    .ch { display: inline-block; padding: 0 0.07em; margin: 0 -0.07em; color: transparent; -webkit-background-clip: text; background-clip: text;
      background-image: linear-gradient(180deg, rgba(255, 175, 185, 0.55) 0%, rgba(255, 255, 255, 0) 30%), linear-gradient(90deg, #630000 0%, #9d020d 45%, #e5021a 100%); }
    .cap { position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Montserrat", sans-serif; font-weight: 900; line-height: 1.1; letter-spacing: -0.02em; white-space: nowrap;
      filter: drop-shadow(0 0 2px #fff) drop-shadow(0 0 2px #fff) drop-shadow(0 0 3px #fff) drop-shadow(0 8px 10px rgba(90, 0, 10, 0.25)); }
    .pill { position: absolute; padding: 6px 26px 10px; border-radius: 40px; font-family: "Inter", sans-serif; font-style: italic; font-weight: 400; font-size: 44px; color: #fff; white-space: nowrap;
      background: linear-gradient(180deg, #ff3b4e 0%, #e5021a 45%, #b0000f 100%); box-shadow: inset 0 2px 0 rgba(255, 255, 255, 0.45), 0 8px 18px rgba(150, 0, 20, 0.3); }
    .rcard { position: absolute; border-radius: 32px; background: linear-gradient(160deg, #ff3b4e 0%, #e5021a 42%, #8d0010 100%); box-shadow: 0 16px 36px rgba(110, 0, 20, 0.27); }
    .rin { position: absolute; inset: 8px; border-radius: 25px; overflow: hidden; border: 3px solid rgba(255, 255, 255, 0.9); background: #fff; font-family: "Inter", sans-serif; }
    .icon3d { position: absolute; border-radius: 27%; background: linear-gradient(160deg, #ff4a5c 0%, #e5021a 45%, #9a0010 100%);
      box-shadow: inset 0 4px 0 rgba(255, 255, 255, 0.45), inset 0 -6px 10px rgba(80, 0, 10, 0.35), 0 16px 30px rgba(120, 0, 20, 0.35); color: #fff; text-align: center; font-family: "Inter", sans-serif; font-weight: 900; }
    .tw { position: absolute; font-family: "Inter", sans-serif; font-style: italic; font-weight: 400; font-size: 60px; letter-spacing: -0.02em; color: #7a0c1a; white-space: nowrap; }
    .tw span { display: inline-block; opacity: 0; margin-right: 0.26em; }
    .twbar { position: absolute; height: 34px; border-radius: 8px; opacity: 0; }
    .cloud { position: absolute; border-radius: 50%; background: radial-gradient(closest-side, rgba(255, 255, 255, 0.98), rgba(255, 255, 255, 0.86) 55%, rgba(255, 255, 255, 0) 100%); filter: blur(6px); }
    .sky { position: absolute; inset: 0; background: linear-gradient(180deg, #5fb0c6 0%, #7ec1cf 35%, #b4dde6 70%, #e6f3f6 100%); }
    .gphone { position: absolute; left: 150px; top: 170px; width: 780px; height: 1500px; border-radius: 120px; border: 8px solid rgba(255, 70, 90, 0.55);
      background: linear-gradient(180deg, rgba(255, 255, 255, 0.28), rgba(255, 255, 255, 0.08)); box-shadow: inset 0 0 0 3px rgba(255, 255, 255, 0.55), 0 30px 80px rgba(30, 60, 80, 0.18); }
    .gisland { position: absolute; left: 465px; top: 206px; width: 150px; height: 42px; border-radius: 22px; background: #e5021a; box-shadow: 0 0 18px rgba(229, 2, 26, 0.5); }
    .wlead { position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Oswald", sans-serif; font-weight: 500; font-size: 54px; line-height: 1; color: #8a1020; }
    .wlead span { display: inline-block; margin: 0 6px; }
    .wwith { position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Inter", sans-serif; font-style: italic; font-weight: 400; font-size: 40px; color: #8a1020; }
    .wwith i { display: inline-block; width: 120px; height: 3px; margin: 0 18px 10px; background: #e5021a; vertical-align: middle; }
    .mphone { position: absolute; border-radius: 48px; background: linear-gradient(160deg, #ffffff 0%, #d9dde6 100%); box-shadow: 0 20px 40px rgba(20, 30, 60, 0.28); }
    .mscr { position: absolute; inset: 10px; border-radius: 40px; overflow: hidden; background: linear-gradient(180deg, #2f7e9c 0%, #164f68 100%); font-family: "Inter", sans-serif; color: #fff; }
    .misl { position: absolute; left: 50%; top: 16px; width: 90px; height: 24px; margin-left: -45px; border-radius: 14px; background: #111; }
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
      function slide(id, t0, step, dx) {
        letters($(id)).forEach((s, i) => { const t = t0 + i * (step || 0.075);
          tl.fromTo(s, { x: dx || -120, opacity: 0 }, { x: 0, opacity: 1, duration: 0.16, ease: "expo.out" }, t);
          tl.fromTo(s._blur, { attr: { stdDeviation: "40 0" } }, { attr: { stdDeviation: "0 0" }, duration: 0.16, ease: "expo.out" }, t); });
      }
      function rise(id, t0, step, dy) {
        letters($(id)).forEach((s, i) => { const t = t0 + i * (step || 0.06);
          tl.fromTo(s, { y: dy || 80, opacity: 0 }, { y: 0, opacity: 1, duration: 0.15, ease: "expo.out" }, t);
          tl.fromTo(s._blur, { attr: { stdDeviation: "0 30" } }, { attr: { stdDeviation: "0 0" }, duration: 0.15, ease: "expo.out" }, t); });
      }
      function lead(sel, t, dx, dy) { tl.fromTo(sel, { x: dx, y: dy, opacity: 0 }, { x: 0, y: 0, opacity: 1, duration: 0.22, ease: "power3.out" }, t); }
      function pop(sel, t, r0, r1, e) { tl.fromTo(sel, { scale: 0.1, opacity: 0, rotation: r0 }, { scale: 1, opacity: 1, rotation: r1, duration: 0.32, ease: e || "back.out(2.2)" }, t); }
      function swipe(sel, t, dx) { tl.fromTo(sel, { x: dx, opacity: 0, filter: "blur(14px)" }, { x: 0, opacity: 1, filter: "blur(0px)", duration: 0.12, ease: "expo.out" }, t); }
      function exitTo(sel, t, sc) { tl.to(sel, { scale: sc, opacity: 0, filter: "blur(18px)", duration: sc > 1 ? 0.1 : 0.2, ease: sc > 1 ? "power2.in" : "expo.in" }, t); }
      function count(id, t, d, to, fmt) { const el = $(id), o = { v: 0 }; tl.fromTo(o, { v: 0 }, { v: to, duration: d, ease: "power2.out", onUpdate: () => { el.textContent = fmt(o.v); } }, t); }
      function typeBars(id, times) {
        const box = $(id), cols = ["#e5021a", "#19e0d2", "#34d058", "#e5021a", "#19e0d2"];
        [...box.querySelectorAll("span")].forEach((s, i) => {
          const b = document.createElement("div"); b.className = "twbar";
          b.style.left = s.offsetLeft - 4 + "px"; b.style.top = (i % 2 ? s.offsetTop + 44 : s.offsetTop - 6) + "px"; b.style.width = s.offsetWidth + 8 + "px"; b.style.background = cols[i % cols.length];
          if (i % 2) b.style.height = "14px";
          box.appendChild(b);
          tl.set(b, { opacity: 1 }, times[i]); tl.set(b, { opacity: 0 }, times[i] + 0.05);
          tl.set(s, { opacity: 1 }, times[i] + 0.034);
        });
      }
      function draw(sel, t, d) { tl.fromTo(sel, { attr: { "stroke-dasharray": "0 1" } }, { attr: { "stroke-dasharray": "1 0" }, duration: d, ease: "power2.inOut" }, t); }
'''

def scene(name, body, js, css=""):
    html = f'''<template>
  <style>{CSS}{css}  </style>
  <div id="root" data-composition-id="{name}" data-width="1080" data-height="1920">
    <svg width="0" height="0" style="position:absolute"><defs id="{name}-defs"></defs></svg>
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

HOSTS = []  # (id, start, dur, z)
def host(name, start, end, z): HOSTS.append((name, start, round(end - start, 3), z))


# =============================================================== reusable beat builders
THUMB = '''
    .th { background: radial-gradient(120% 80% at 80% 10%, #3a1b6b 0%, #14121f 55%, #0b0b10 100%); }
    .th .code { position: absolute; left: 28px; height: 11px; border-radius: 6px; }
    .th .t1 { position: absolute; left: 26px; top: 236px; font-weight: 900; font-size: 54px; line-height: 0.95; color: #fff; letter-spacing: -0.03em; }
    .th .t1 b { color: #ff2d45; }
    .th .tag { position: absolute; left: 26px; top: 356px; font-weight: 800; font-size: 30px; color: #c9c3ff; letter-spacing: 0.08em; }
    .th .play { position: absolute; right: 22px; bottom: 22px; width: 74px; height: 52px; border-radius: 14px; background: #ff0033; }
    .th .play::after { content: ""; position: absolute; left: 29px; top: 15px; border-left: 22px solid #fff; border-top: 11px solid transparent; border-bottom: 11px solid transparent; }
    .pinkov { position: absolute; inset: 0; border-radius: 32px; background: rgba(255, 60, 90, 0.85); }
'''
CODE = ''.join(f'<div class="code" style="top: {34+22*i}px; left: {l}px; width: {w}px; background: {c}"></div>' for i, (l, w, c) in enumerate(
    [(28,120,'#8b7cff'),(52,210,'#4fd1c5'),(52,160,'#f6ad55'),(76,240,'#63b3ed'),(76,130,'#fc8181'),(52,190,'#68d391'),(28,90,'#8b7cff')]))
def ring(p):
    return '\n'.join(f"""      <div class="oc oc-{p}" style="position:absolute; left: 390px; top: 794px; width: 300px; height: 225px; opacity: 0"><div class="rcard" style="inset: 0; border-radius: 26px"><div class="rin" style="inset: 6px; border-radius: 21px; background: #000"><video id="{p}-v{i}" class="clip" src="assets/vid/orb{i}.mp4" data-start="0.1" data-duration="2.5" data-track-index="{i}" muted playsinline style="position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover"></video></div></div></div>""" for i in range(1, 7))
def ring_js(p, front):
    return f"""
      // Orbit (same geometry as the /effects orbit): cards circle the head, behind at the top, in front at the bottom
      const oc = [...document.querySelectorAll(".oc-{p}")], st = {{ t: 0 }}, FRONT = {str(front).lower()};
      const eo = (x) => 1 - Math.pow(1 - Math.min(Math.max(x, 0), 1), 3);
      function upd() {{
        const lt = st.t, intro = eo(lt / 0.4);
        oc.forEach((el, i) => {{
          const th = (i * 2 * Math.PI) / oc.length + lt * 1.9, d = Math.sin(th), vis = FRONT ? d >= 0 : d < 0;
          gsap.set(el, {{ x: 410 * intro * Math.cos(th), y: 231 * d, scale: (0.78 + 0.24 * (d + 1) / 2) * (0.5 + 0.5 * intro), rotation: -6 * Math.cos(th), opacity: vis ? Math.min(lt / 0.15, 1) : 0, zIndex: Math.round(d * 100) + 200 }});
        }});
      }}
      tl.fromTo(st, {{ t: 0 }}, {{ t: 2.45, duration: 2.45, ease: "none", onUpdate: upd }}, 0.12);
      upd();"""
CARDS = '''
    .vc .thumb { position: absolute; left: 14px; right: 14px; top: 14px; height: 140px; border-radius: 14px; background-color: #1b1a2a; background-size: cover; background-position: center; }
    .vc .l1 { position: absolute; left: 16px; top: 170px; width: 200px; height: 14px; border-radius: 7px; background: #2b2b33; }
    .vc .l2 { position: absolute; left: 16px; top: 194px; width: 140px; height: 14px; border-radius: 7px; background: #c9cad2; }
    .vc .v { position: absolute; left: 16px; top: 220px; font-size: 36px; font-weight: 800; color: #e5021a; letter-spacing: -0.02em; white-space: nowrap; }
    .cc .av { position: absolute; left: 18px; top: 18px; width: 72px; height: 72px; border-radius: 50%; object-fit: cover; border: 3px solid #e5021a; }
    .cc .nm { position: absolute; left: 102px; top: 22px; font-size: 28px; font-weight: 700; color: #18181d; white-space: nowrap; }
    .cc .sb { position: absolute; left: 102px; top: 58px; font-size: 28px; color: #6b6b76; }
    .cc .big { position: absolute; left: 18px; top: 108px; font-size: 42px; font-weight: 900; color: #e5021a; letter-spacing: -0.02em; white-space: nowrap; }
    .cc .sub { position: absolute; left: 18px; top: 168px; padding: 6px 22px; border-radius: 30px; background: #111; color: #fff; font-size: 28px; font-weight: 700; }
    .mscr .ttl { position: absolute; left: 26px; top: 46px; font-size: 30px; font-weight: 700; letter-spacing: 0.06em; }
    .mscr .lab { position: absolute; left: 26px; top: 92px; font-size: 28px; }
    .mscr .num { position: absolute; left: 24px; top: 120px; font-size: 92px; font-weight: 900; letter-spacing: -0.04em; white-space: nowrap; }
    .mscr svg { position: absolute; left: 16px; top: 270px; }
'''
def cards(p, v1, big, num, graph, line=True, thumb='earlythumb'):
    g = {'flat': '<path d="M 6 100 L 262 100" stroke="#fff" stroke-width="6" stroke-linecap="round" /><circle cx="262" cy="100" r="9" fill="#fff" />',
         'up': f'<path id="{p}-gr" d="M 6 112 C 60 108, 90 100, 130 84 S 200 40, 262 10" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" pathLength="1" /><circle id="{p}-dot" cx="262" cy="10" r="10" fill="#fff" />'}[graph]
    ln = f'''<svg style="position:absolute; left:0; top:0" width="1080" height="1920" viewBox="0 0 1080 1920">
      <path id="{p}-path" d="M 300 960 C 380 1030, 360 1080, 300 1110 M 280 1300 C 330 1350, 330 1390, 300 1420" fill="none" stroke="#e5021a" stroke-width="6" stroke-linecap="round" pathLength="1" />
      <path id="{p}-head" d="M 286 1404 L 300 1424 L 318 1406" fill="none" stroke="#e5021a" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" /></svg>''' if line else ''
    return f'''    {ln}
    <div id="{p}-c1" class="rcard vc" style="left: 52px; top: 740px; width: 262px; height: 300px"><div class="rin"><div class="thumb" style="background-image: url(assets/img/{thumb}.jpg)"></div><div class="l1"></div><div class="l2"></div><div id="{p}-v1" class="v">{v1}</div></div></div>
    <div id="{p}-c2" class="rcard cc" style="left: 18px; top: 1076px; width: 450px; height: 250px"><div class="rin"><img class="av" src="assets/img/avatar.jpg" /><div class="nm">@TheMetaverseGuy</div><div class="sb">YouTube</div><div id="{p}-big" class="big">{big}</div><div class="sub">Subscribe</div></div></div>
    <div id="{p}-ph" class="mphone" style="left: 160px; top: 1310px; width: 320px; height: 470px"><div class="mscr"><div class="misl"></div><div class="ttl">ANALYTICS</div><div class="lab">Views</div><div id="{p}-num" class="num">{num}</div>
      <svg width="268" height="130" viewBox="0 0 268 130">{g}<path d="M 6 40 L 262 40 M 6 78 L 262 78" stroke="#fff" stroke-width="2" opacity="0.25" /></svg></div></div>'''
def cards_js(p, t1, t2, t3, lt=None):
    lt = lt if lt is not None else t2 + 0.02
    return f'''
      pop("#{p}-c1", {t1}, -18, -5); pop("#{p}-c2", {t2}, 16, 4);
      tl.fromTo("#{p}-ph", {{ scale: 0.1, opacity: 0, rotation: -10, y: 60 }}, {{ scale: 1, opacity: 1, rotation: -2, y: 0, duration: 0.36, ease: "back.out(1.8)" }}, {t3});
      draw("#{p}-path", {lt}, 0.45);
      tl.fromTo("#{p}-head", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.06 }}, {lt + 0.42});
      tl.to("#{p}-c1", {{ y: -12, duration: 2.2, ease: "sine.inOut" }}, {t1 + 0.35});
      tl.to("#{p}-c2", {{ y: 10, duration: 2.2, ease: "sine.inOut" }}, {t2 + 0.35});
      tl.to("#{p}-ph", {{ y: -14, duration: 2.0, ease: "sine.inOut" }}, {t3 + 0.4});'''
def world_bg(p):
    return f'''    <div class="sky"></div>
    <div id="{p}-grp" class="grp" style="transform-origin: 540px 1000px" data-layout-allow-overlap>
      <div id="{p}-cl1" class="cloud" style="left: -260px; top: 80px; width: 760px; height: 520px"></div>
      <div id="{p}-cl2" class="cloud" style="left: 620px; top: 20px; width: 700px; height: 560px"></div>
      <div class="cloud" style="left: 260px; top: -120px; width: 620px; height: 380px"></div>
      <div id="{p}-cl4" class="cloud" style="left: -200px; top: 900px; width: 620px; height: 420px; opacity: 0.8"></div>
      <div id="{p}-cl5" class="cloud" style="left: 760px; top: 980px; width: 600px; height: 460px; opacity: 0.8"></div>
      <div id="{p}-phone" class="gphone"></div><div id="{p}-isl" class="gisland"></div>'''
def world_js(p, d):
    return f'''
      tl.fromTo("#{p}-grp", {{ scale: 1.07 }}, {{ scale: 1, duration: 0.32, ease: "expo.out" }}, 0);
      tl.fromTo("#{p}-cl1", {{ x: 0 }}, {{ x: 50, duration: {d}, ease: "none" }}, 0);
      tl.fromTo("#{p}-cl2", {{ x: 0 }}, {{ x: -60, duration: {d}, ease: "none" }}, 0);
      tl.fromTo("#{p}-cl4", {{ x: 0 }}, {{ x: 36, duration: {d}, ease: "none" }}, 0);
      tl.fromTo("#{p}-cl5", {{ x: 0 }}, {{ x: -36, duration: {d}, ease: "none" }}, 0);
      tl.fromTo(["#{p}-phone", "#{p}-isl"], {{ y: 30 }}, {{ y: -10, duration: {d}, ease: "sine.out" }}, 0);'''
FCLOUDS = lambda p: f'''      <div id="{p}-c1" class="cloud" style="left: -300px; top: 1560px; width: 900px; height: 520px"></div>
      <div id="{p}-c2" class="cloud" style="left: 380px; top: 1600px; width: 1000px; height: 560px"></div>
      <div class="cloud" style="left: 120px; top: 1700px; width: 900px; height: 420px"></div>
      <div class="cloud" style="left: 800px; top: 1160px; width: 520px; height: 480px"></div>'''
ROCKET = '''<svg id="wf-rocket" style="position:absolute; left: 60px; top: 820px; width: 210px; height: 210px" viewBox="0 0 200 200"><g transform="rotate(45 100 100)">
        <path d="M100 18 C 128 40 138 80 136 128 L 64 128 C 62 80 72 40 100 18 Z" fill="#f7f7f9" stroke="#2a2a33" stroke-width="5" />
        <path d="M100 18 C 112 28 120 40 125 56 L 75 56 C 80 40 88 28 100 18 Z" fill="#e5021a" stroke="#2a2a33" stroke-width="5" />
        <circle cx="100" cy="86" r="15" fill="#9fd3e3" stroke="#2a2a33" stroke-width="5" />
        <path d="M64 104 L 40 136 L 66 132 Z" fill="#e5021a" stroke="#2a2a33" stroke-width="5" stroke-linejoin="round" />
        <path d="M136 104 L 160 136 L 134 132 Z" fill="#e5021a" stroke="#2a2a33" stroke-width="5" stroke-linejoin="round" />
        <path d="M84 128 L 100 172 L 116 128 Z" fill="#ff5a3c" stroke="#2a2a33" stroke-width="4" stroke-linejoin="round" /></g></svg>'''
def prod(i, left, top, letter, name, bg):
    return f'''      <div id="w2f-p{i}" style="position:absolute; left: {left}px; top: {top}px; width: 190px; height: 230px">
        <div class="icon3d" style="left: 25px; top: 0; width: 140px; height: 140px; font-size: 84px; line-height: 140px; background: {bg}">{letter}</div>
        <div style="position:absolute; left: 0; width: 190px; top: 156px; text-align: center; font-family: Inter, sans-serif; font-weight: 800; font-size: 30px; color: #7a0c1a; text-shadow: 0 0 6px #fff, 0 0 6px #fff, 0 0 10px #fff">{name}</div></div>'''

# =============================================================== FX layer
def build_fx(extra=(), rings=(), pinks=(), rises=(), worlds=(), seed=1977):
    """Pixel-block clusters (auto + extra [(t,x,y)]), halftone rings [(t,cx,cy,scale,dur)], pink flashes, rising ribbons, world white-outs."""
    pinks, rises, worlds = list(pinks), list(rises), list(worlds)
    R = random.Random(seed)
    clusters = []
    t = 0.05
    while t < DUR - 0.3:
        side = R.random()
        x = R.choice([R.randint(40, 300), R.randint(720, 980)])
        y = R.randint(110, 420)
        clusters.append((round(t, 2), x, y, R.randint(4, 6)))
        t += R.uniform(0.22, 0.5)
    # extra clusters at action points (x, y near the event)
    for tt, x, y in extra:
        clusters.append((tt, x, y, 5))
    ring_html = '\n'.join(f'    <div id="fx-ht{i}" class="fx-ht" style="left: {cx-750}px; top: {cy-750}px" data-layout-ignore></div>' for i, (_, cx, cy, _, _) in enumerate(rings))
    ring_js = '\n'.join(f'      tl.fromTo("#fx-ht{i}", {{ scale: 0.22, opacity: 0 }}, {{ scale: 0.3, opacity: 1, duration: 0.03 }}, {t});\n      tl.to("#fx-ht{i}", {{ scale: {s}, opacity: 0, duration: {d-0.03:.2f}, ease: "power2.out" }}, {t+0.03:.2f});' for i, (t, _, _, s, d) in enumerate(rings))
    RIB1 = "M 470 2000 C 640 1700, 420 1450, 560 1250 S 460 900, 560 640"
    RIB2 = "M -150 1060 C 150 940, 350 1180, 560 1020 S 900 900, 1250 1000"
    def rib(i, d, dash):
        return f'''      <g id="rib{i}" style="opacity:0">
        <path class="rib-glow" d="{d}" fill="none" stroke="rgba(255,20,50,0.7)" stroke-width="74" stroke-linecap="round" pathLength="1" stroke-dasharray="{dash} 2" stroke-dashoffset="{dash}" />
        <path d="{d}" fill="none" stroke="#ff1030" stroke-width="23" stroke-linecap="round" pathLength="1" stroke-dasharray="{dash} 2" stroke-dashoffset="{dash}" />
        <path d="{d}" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" pathLength="1" stroke-dasharray="{dash} 2" stroke-dashoffset="{dash}" />
      </g>'''
    fx_html = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; pointer-events: none; }}
    .fx-px {{ position: absolute; width: 30px; height: 30px; opacity: 0; background: #e5021a; }}
    .fx-ht {{ position: absolute; width: 1500px; height: 1500px; opacity: 0;
      background-image: radial-gradient(circle, rgba(229, 2, 26, 0.95) 0 4.6px, transparent 5.8px), radial-gradient(circle, rgba(255, 120, 140, 0.35), rgba(255, 120, 140, 0) 70%);
      background-size: 19px 19px, 100% 100%;
      -webkit-mask-image: radial-gradient(circle, transparent 0 20%, #000 30%, #000 40%, transparent 52%);
      mask-image: radial-gradient(circle, transparent 0 20%, #000 30%, #000 40%, transparent 52%); }}
    .rib-glow {{ filter: blur(16px); }}
    #fx-white {{ position: absolute; inset: 0; background: #fff; opacity: 0; }}
    #fx-pink {{ position: absolute; inset: 0; opacity: 0; background: radial-gradient(60% 45% at 50% 52%, rgba(255, 60, 90, 0.55), rgba(255, 60, 90, 0) 70%); }}
  </style>
  <div id="root" data-composition-id="fx" data-width="1080" data-height="1920">
    <div id="fx-px" data-layout-ignore></div>
{ring_html}
    <svg id="fx-rib" style="position:absolute; left:0; top:0" width="1080" height="1920" viewBox="0 0 1080 1920" data-layout-ignore>
{rib(1, RIB1, 0.3)}
{rib(2, RIB2, 0.35)}
    </svg>
    <div id="fx-pink" data-layout-ignore></div>
    <div id="fx-white" data-layout-ignore></div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      function rng(a) {{ return function () {{ a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }}; }}
      const R = rng(1977);
      const shades = ["#e5021a", "#ff2a40", "#f0606f", "#f7a1ab", "#c4000f"];
      const clusters = {[list(c) for c in sorted(clusters)]};
      const host = document.getElementById("fx-px");
      const F = 1 / 15;
      clusters.forEach(([t, x, y, n]) => {{
        let gx = 0, gy = 0;
        for (let k = 0; k < n; k++) {{
          const d = document.createElement("div");
          d.className = "fx-px";
          d.style.left = x + gx * 30 + "px"; d.style.top = y + gy * 30 + "px";
          host.appendChild(d);
          for (let f = 0; f < 5; f++) {{
            const on = R() > 0.22;
            tl.set(d, {{ opacity: on ? (0.35 + 0.65 * R()) * (1 - f / 6) : 0, backgroundColor: shades[Math.floor(R() * shades.length)] }}, t + f * F);
          }}
          tl.set(d, {{ opacity: 0 }}, t + 5 * F);
          const step = R();
          if (step < 0.45) gx += R() < 0.5 ? 1 : -1; else if (step < 0.8) gy += R() < 0.5 ? 1 : -1; else {{ gx += 1; gy += 1; }}
        }}
      }});
{ring_js}
      {pinks}.forEach((t) => {{ tl.fromTo("#fx-pink", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.08 }}, t); tl.to("#fx-pink", {{ opacity: 0, duration: 0.3, ease: "power2.out" }}, t + 0.08); }});
      // rising ribbon (pull-out at 1.0, push to "thank you" at 38.12)
      {rises}.forEach((t) => {{ tl.set("#rib1", {{ opacity: 1 }}, t); tl.fromTo("#rib1 path", {{ attr: {{ "stroke-dashoffset": 0.3 }} }}, {{ attr: {{ "stroke-dashoffset": -1.0 }}, duration: 0.36, ease: "power1.in" }}, t); tl.set("#rib1", {{ opacity: 0 }}, t + 0.36); }});
      // horizontal streak + white-out into each world (7.75, 20.2)
      {worlds}.forEach((c) => {{
        tl.set("#rib2", {{ opacity: 1 }}, c - 0.32); tl.fromTo("#rib2 path", {{ attr: {{ "stroke-dashoffset": 0.35 }} }}, {{ attr: {{ "stroke-dashoffset": -1.0 }}, duration: 0.46, ease: "power1.inOut" }}, c - 0.32); tl.set("#rib2", {{ opacity: 0 }}, c + 0.14);
        tl.fromTo("#fx-white", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.21, ease: "power2.in" }}, c - 0.22); tl.to("#fx-white", {{ opacity: 0, duration: 0.34, ease: "power2.out" }}, c + 0.01);
      }});
      window.__timelines["fx"] = tl;
    }})();
  </script>
</template>
'''
    open(os.path.join(C, "fx.html"), "w", encoding="utf-8").write(fx_html)

    return len(clusters)


# =============================================================== sound effects + index
sfx_dur = {'whoosh-short':0.57,'whoosh':0.57,'pop':0.72,'click-soft':0.37,'click':0.37,'key-press':0.4,'typing':1.3,'glitch-3':0.6,'glitch-1':0.3,'impact-bass-1':1.2}
SFX = []
def s(name, vol, *times, d=None):
    for t in times: SFX.append((t, name, vol, round(min(d or sfx_dur[name], DUR - t - 0.01), 2)))

def build_index(camera_js, music_vol=0.3):
    """Writes index.html: footage plate, cutout, scene hosts, FX host, music, SFX and the presenter camera timeline."""
    SFX.sort()
    audio = '\n'.join(f'      <audio id="sfx{i}" class="clip" src="assets/sfx/{n}.mp3" data-start="{t}" data-duration="{d}" data-track-index="{21 + i % 9}" data-volume="{v}"></audio>' for i, (t, n, v, d) in enumerate(SFX))
    hosts = '\n'.join(f'      <div id="{n}" class="host" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{st}" data-duration="{du}" data-track-index="{2 + i}" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:{z}"></div>' for i, (n, st, du, z) in enumerate(HOSTS))
    index = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #d6dae1; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      #studio-bg {{ position: absolute; inset: 0; z-index: 0; background: radial-gradient(120% 70% at 50% 42%, #dadde4 0%, #d4d8e0 55%, #cfd3dc 100%); }}
      #studio-floor {{ position: absolute; left: 0; right: 0; bottom: 0; height: 46%; z-index: 0; background: linear-gradient(180deg, rgba(226,230,234,0) 0%, #dfe3e9 55%, #e4e8eb 100%); }}
      .cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 0 0; }}
      #camV {{ z-index: 1; }}
      #camC {{ z-index: 30; }}
      #footage, #cutout {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #footage {{
        -webkit-mask-image: linear-gradient(to right, transparent 0%, #000 10%, #000 90%, transparent 100%), linear-gradient(to bottom, transparent 0%, #000 7%, #000 96%, transparent 100%);
        -webkit-mask-composite: source-in;
        mask-image: linear-gradient(to right, transparent 0%, #000 10%, #000 90%, transparent 100%), linear-gradient(to bottom, transparent 0%, #000 7%, #000 96%, transparent 100%);
        mask-composite: intersect;
      }}
      #cutmask {{ position: absolute; inset: 0; --m: 44%;
        -webkit-mask-image: linear-gradient(to bottom, #000 0%, #000 var(--m), transparent calc(var(--m) + 7%));
        mask-image: linear-gradient(to bottom, #000 0%, #000 var(--m), transparent calc(var(--m) + 7%)); }}
      .host {{ position: absolute; inset: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <div id="studio-bg"></div>
      <div id="studio-floor"></div>
      <div id="camV" class="cam">
        <video id="footage" class="clip" src="assets/footage.mp4" data-start="0" data-media-start="0" data-duration="{DUR}" data-track-index="1" playsinline data-has-audio="true" data-volume="1"></video>
      </div>
      <div id="camC" class="cam">
        <div id="cutmask">
          <video id="cutout" class="clip" src="assets/cutout.webm" data-start="0" data-media-start="0" data-duration="{DUR}" data-track-index="19" muted playsinline data-layout-allow-occlusion></video>
        </div>
      </div>
{hosts}
      <div id="fx" class="host" data-composition-id="fx" data-composition-src="compositions/fx.html" data-start="0" data-duration="{DUR}" data-track-index="20" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:60"></div>
      <audio id="music" class="clip" src="assets/music/bed.wav" data-start="0" data-duration="{DUR}" data-track-index="30" data-volume="{music_vol}" data-timeline-role="music"></audio>
{audio}
    </div>
    <script>
      // Presenter camera. State = scale s, horizontal centre cx, feet line footY (source feet at y 1890).
      const S = (s, cx, footY) => ({{ x: cx - 540 * s, y: footY - 1890 * s, scale: s }});
      const about = (st, k, px, py) => ({{ x: px - (px - st.x) * k, y: py - (py - st.y) * k, scale: st.scale * k }});
      const cams = ["#camV", "#camC"];
      const OPEN = S(0.53, 540, 1700), BIG = S(0.8, 540, 1890), SMALL = S(0.52, 540, 1800), ORB = S(0.7, 540, 1880);
      const RIGHT0 = S(0.64, 600, 1770), RIGHT1 = S(0.62, 600, 1760), RIGHT2 = S(0.67, 610, 1760);
      const WORLD = {{ x: -27, y: 679, scale: 1.05 }};
      const tl = gsap.timeline({{ paused: true }});
      const zoomThrough = (c, from, slow) => {{
        tl.to(cams, {{ ...about(from, 1.3, 540, 900), duration: 0.1, ease: "power2.in" }}, c - 0.1);
        tl.set(cams, RIGHT0, c);
        tl.to(cams, {{ ...RIGHT1, duration: 0.25, ease: "expo.out" }}, c);
        tl.to(cams, {{ ...RIGHT2, duration: slow, ease: "sine.inOut" }}, c + 0.25);
      }};
      const world = (c, punches) => {{
        tl.set("#cutmask", {{ "--m": "50%" }}, c);
        tl.set("#camC", about(WORLD, 1.07, 540, 1000), c);
        tl.to("#camC", {{ ...WORLD, duration: 0.32, ease: "expo.out" }}, c);
        punches.forEach(([t, k, d, e]) => tl.to("#camC", {{ ...about(WORLD, k, 540, 1000), duration: d, ease: e }}, t));
      }};
{camera_js}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(index)
    return len(HOSTS) + 1, len(SFX)

