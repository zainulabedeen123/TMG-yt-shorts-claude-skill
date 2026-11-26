"""Aura Launch recipes: one function per distinct design in the reference reel (STYLE_NOTES_reference.md section 5).
Each recipe draws into a Scene and is laid out from the frame size, so it works in long, short and square.
All times are absolute video seconds; get them from the voice with A.wt("word") / A.wi(index).
"""
import math, json, random
import aura as A
from aura import esc, text, chars, uid


def _c(): return A.W / 2, A.H / 2


# ============================================================== 1-3  giant aura word -> reeded cloud -> pill -> dash
def hero_cloud(s, word, t_word, line1, t_line1, line2=None, t_line2=None, t_gone=None):
    """The opening. A giant aura word ("You") rises out of a baseline wipe; it collapses into a reeded aura cloud
    with white line1 ("You built") typing on it; line2 ("something") replaces it while the cloud squeezes into a
    reeded pill, which shrinks to an orange dash and vanishes at t_gone (default: scene end)."""
    cx, cy = _c(); U = A.u()
    t_gone = t_gone or s.t1 - 0.05
    # ---- giant word
    fs = A.fit(word, int(880 * U), A.W * (0.8 if not A.tall() else 0.9), 600)
    af = s.aura_filter(blur=max(5, fs * 0.017), lo=0.3, crisp=True)
    gw = uid(s.name + "-gw")
    s.add(f'<div id="{gw}" class="ctr" style="left:{cx}px;top:{cy - fs * 0.04:.0f}px;filter:url(#{af})">'
          f'<div class="t flow" style="position:relative;font-size:{fs}px;font-weight:600;letter-spacing:-0.045em;">{chars(word)}</div></div>')
    s.j(f'tl.fromTo("#{gw} .flow", {{ "--fx": "20%" }}, {{ "--fx": "80%", duration: {s.dur:.2f}, ease: "sine.inOut", immediateRender: true }}, 0);')
    s.j(f'tl.fromTo("#{gw} .ch", {{ clipPath: "inset(100% -10% -10% -10%)", y: {fs * 0.18:.0f}, opacity: 0 }}, '
        f'{{ clipPath: "inset(-15% -10% -10% -10%)", y: 0, opacity: 1, duration: 0.5, ease: "expo.out", stagger: 0.05, immediateRender: true }}, T({t_word}));')
    s.j(f'tl.to("#{gw}", {{ scale: 0.42, opacity: 0, filter: "blur(40px)", duration: 0.45, ease: "power3.in" }}, T({t_line1 - 0.18}));')
    # ---- reeded cloud (+ the pill inside it)
    bw, bh = (int(A.W * 0.66), int(A.H * 0.8)) if not A.tall() else (int(A.W * 0.92), int(A.H * 0.46))
    n = 5 if not A.tall() else 4
    cl, pl = uid("cl"), uid("pl")
    pw, ph = int(bw * 0.5), int(bh * 0.2)
    inner = f'<div class="{cl}" style="position:absolute;inset:6% 4%;border-radius:50%;background:{A.aura_bg("cloud")};filter:blur(34px)"></div>'
    pill = (f'<div class="{pl}" style="position:absolute;left:{cx - pw / 2:.0f}px;top:{cy - ph / 2:.0f}px;width:{pw}px;height:{ph}px;border-radius:999px;opacity:0;'
             f'background:radial-gradient(60% 70% at 50% 50%, #f58a3a 0%, #f2763e 30%, #ee4273 60%, #e93f9b 78%, #a963d1 92%, #7f82ea 100%);'
             f'box-shadow:inset 0 0 {int(ph * 0.3)}px rgba(127,130,234,0.9);filter:blur(2px)"></div>')
    stack = uid(s.name + "-stk")
    s.add(f'<div id="{stack}" class="abs" style="left:0;top:0;width:{A.W}px;height:{A.H}px;transform-origin:{cx}px {cy}px">')
    gid = A.reeded(s, inner, cx - bw / 2, cy - bh / 2, bw, bh, n=n, squeeze=0.86, extra=f"transform-origin:50% 50%")
    s.add(pill)
    lfs = int(176 * U) if not A.tall() else int(130 * U)
    t1 = text(s, line1, cx, cy, A.fit(line1, lfs, bw * 0.8), 600, "#fff")
    t2 = text(s, line2, cx, cy, A.fit(line2, lfs, pw * 0.86), 600, "#fff") if line2 else None
    s.add('</div>')
    s.j(f'tl.fromTo("#{gid}", {{ opacity: 0, scale: 1.35, filter: "blur(30px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.7, ease: "expo.out", immediateRender: true }}, T({t_line1 - 0.22}));')
    s.j(f'tl.fromTo(".{cl}", {{ "--ax": "42%", "--ay": "58%" }}, {{ "--ax": "60%", "--ay": "46%", duration: {max(0.5, s.t1 - t_line1):.2f}, ease: "sine.inOut", immediateRender: true }}, T({t_line1}));')
    s.j(f'letters("#{t1}", {t_line1}, {{ tint: "#ffd2e6", col: "#ffffff", st: 0.055 }});')
    A.sfx("swell", t_line1 - 0.3, 0.45)
    if line2:
        s.j(f'bout("#{t1}", {t_line2 - 0.2}, {{ d: 0.16, b: 10 }});')
        s.j(f'letters("#{t2}", {t_line2}, {{ tint: "#ffd2e6", col: "#ffffff", st: 0.045 }});')
        # cloud squeezes into the pill
        s.j(f'tl.to(".{cl}", {{ scaleX: 0.55, scaleY: 0.25, opacity: 0, duration: 0.55, ease: "power3.inOut" }}, T({t_line2 - 0.1}));')
        s.j(f'tl.fromTo(".{pl}", {{ opacity: 0, scaleX: 1.7, scaleY: 3.2 }}, {{ opacity: 1, scaleX: 1, scaleY: 1, duration: 0.55, ease: "power3.inOut", immediateRender: true }}, T({t_line2 - 0.1}));')
        A.sfx("swoosh", t_line2 - 0.1, 0.3)
        # pill shrinks to a dash and vanishes
        tg = t_gone - 0.75
        s.j(f'tl.to("#{stack}", {{ scaleX: 0.34, scaleY: 0.3, duration: 0.55, ease: "power3.in" }}, T({tg}));')
        s.j(f'tl.to("#{t2}", {{ opacity: 0, filter: "blur(8px)", duration: 0.3 }}, T({tg + 0.18}));')
        s.j(f'tl.to(".{pl}", {{ background: "#f2763e", boxShadow: "inset 0 0 0px rgba(0,0,0,0)", duration: 0.3 }}, T({tg + 0.2}));')
        s.j(f'tl.to("#{stack}", {{ scaleX: 0.1, scaleY: 0.12, opacity: 0, duration: 0.2, ease: "power2.in" }}, T({t_gone - 0.2}));')
    return gid


# ============================================================== 4  full aura + phone + floating glass icons
def phone_html(w, h, screen_html):
    r = int(w * 0.16)
    return (f'<div style="position:absolute;inset:0;border-radius:{r}px;background:#111;padding:{int(w * 0.035)}px;box-shadow:0 30px 60px rgba(60,10,40,0.35)">'
            f'<div style="position:relative;width:100%;height:100%;border-radius:{int(r * 0.82)}px;overflow:hidden;background:#fff">{screen_html}'
            f'<div style="position:absolute;left:50%;top:{int(w * 0.03)}px;transform:translateX(-50%);width:{int(w * 0.3)}px;height:{int(w * 0.085)}px;border-radius:99px;background:#111"></div></div></div>')


def hero_device(s, title, t_title, icons=("speech_balloon", "envelope", "star-struck", "chart_increasing", "bell", "thumbs_up"), screen="dashboard", t_out=None):
    """A product (or a business) arrives: halftone dots rise from the bottom while a reeded full-frame aura wipes down
    from the top; white title at the top; a phone with the product screen rises into the middle; glass app tiles
    float around it. Exit at t_out: tiles and title fly up and blur."""
    cx, cy = _c(); U = A.u(); t0 = s.t0
    t_out = t_out or s.t1 - 0.35
    n = 8 if A.W > A.H else 5
    bgc = uid("ab")
    inner = f'<div class="{bgc}" style="position:absolute;inset:0;background:{A.aura_bg("top")};filter:blur(10px)"></div>'
    gid = A.reeded(s, inner, -20, -20, A.W + 40, A.H + 40, n=n, squeeze=0.8)
    s.j(f'tl.fromTo("#{gid}", {{ clipPath: "inset(0% 0% 100% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.7, ease: "power3.out", immediateRender: true }}, T({t0}));')
    s.j(f'tl.fromTo(".{bgc}", {{ "--ax": "35%" }}, {{ "--ax": "65%", duration: {s.dur}, ease: "sine.inOut", immediateRender: true }}, T({t0}));')
    cv = uid(s.name + "-dots")
    s.add(f'<canvas id="{cv}" class="fx" width="{A.W}" height="{A.H}"></canvas>')
    s.j(f'dots("#{cv}", {t0}, 0.9, {{ pitch: {int(18 * U)}, seed: 11 }});')
    # phone
    pw = int((360 if not A.tall() else 480) * U); ph = int(pw * 2.05)
    py = cy + (0.12 * A.H if not A.tall() else 0.1 * A.H)
    ph_id = uid(s.name + "-ph")
    s.add(f'<div id="{ph_id}" class="abs" style="left:{cx - pw / 2:.0f}px;top:{py - ph * 0.3:.0f}px;width:{pw}px;height:{ph}px;transform:rotate(-4deg)">'
          f'{phone_html(pw, ph, A.img_or("assets/img/screens/phone.png", ui_mock(screen, pw, ph)))}</div>')
    s.j(f'tl.fromTo("#{ph_id}", {{ y: {A.H * 0.5:.0f}, rotation: 6, opacity: 0 }}, {{ y: 0, rotation: -4, opacity: 1, duration: 0.9, ease: "expo.out", immediateRender: true }}, T({t0 + 0.25}));')
    # title
    tfs = A.fit(title, int(200 * U), A.W * 0.8, 600)
    tid = text(s, title, cx, A.H * (0.17 if not A.tall() else 0.17), tfs, 600, "#fff")
    s.j(f'letters("#{tid}", {t_title}, {{ tint: "#ffe0ee", col: "#ffffff", st: 0.045 }});')
    # glass tiles around the phone
    rnd = random.Random(3); ids = []
    ring = [(-0.62, -0.34), (0.6, -0.4), (-0.85, 0.1), (0.86, 0.05), (-0.55, 0.5), (0.62, 0.48), (-0.2, -0.62), (0.25, -0.66)]
    rx, ry = (pw * 1.35, ph * 0.45) if not A.tall() else (A.W * 0.42, ph * 0.42)
    for i, em in enumerate(icons):
        fx, fy = ring[i % len(ring)]; sz = int(rnd.uniform(92, 128) * U)
        x, y = cx + fx * rx, py + fy * ry
        e = uid(s.name + "-ic"); ids.append(e)
        s.add(f'<div id="{e}" class="abs" style="left:{x - sz / 2:.0f}px;top:{y - sz / 2:.0f}px;width:{sz}px;height:{sz}px;border-radius:{int(sz * 0.26)}px;'
              f'background:linear-gradient(160deg,rgba(255,255,255,0.85),rgba(255,255,255,0.45));box-shadow:0 14px 30px rgba(90,20,70,0.22), inset 0 1px 1px #fff;'
              f'display:flex;align-items:center;justify-content:center;transform:rotate({rnd.uniform(-14, 14):.0f}deg)">'
              f'<img src="assets/emoji/{em}.png" style="width:62%;height:62%" alt=""></div>')
        s.j(f'bin("#{e}", {t0 + 0.45 + i * 0.07}, {{ s: 0.6, y: 60, d: 0.8 }});')
        s.j(f'bob("#{e}", {t0 + 1.2}, {t_out}, {rnd.uniform(8, 16):.0f}, {rnd.uniform(1.6, 2.4):.2f});')
    A.sfx("riser_soft", t0 - 0.1, 0.35)
    A.sfx("pop_soft", t0 + 0.5, 0.25)
    # exit: everything flies up
    s.j(f'tl.to([{", ".join(json.dumps("#" + i) for i in ids + [tid])}], {{ y: {-A.H * 0.5:.0f}, opacity: 0, filter: "blur(14px)", duration: 0.4, ease: "power3.in", stagger: 0.02 }}, T({t_out}));')
    s.j(f'tl.to("#{ph_id}", {{ y: {-A.H * 0.25:.0f}, scale: 0.8, opacity: 0, filter: "blur(16px)", duration: 0.4, ease: "power3.in" }}, T({t_out + 0.05}));')
    A.sfx("whoosh", t_out, 0.35)


# ============================================================== 5  ring of cards + tags around a line
def card_ring(s, lines, tags=("Online Store", "Podcast", "Agency", "Coffee Shop", "Studio"), n=12):
    """White world. Black centre text that changes on each (text, t) in lines; a loose ring of n creative cards and
    grey tag pills drifts slowly clockwise around it. Use exit="collapse" on the scene for the spiral-in."""
    cx, cy = _c(); U = A.u(); rnd = random.Random(21)
    rx, ry = (A.W * 0.41, A.H * 0.42) if not A.tall() else (A.W * 0.4, A.H * 0.36)
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n + rnd.uniform(-0.15, 0.15)
        sz = int(rnd.uniform(200, 300) * U) if not A.tall() else int(rnd.uniform(190, 260) * U)
        r1 = rnd.uniform(0.92, 1.1)
        x0, y0 = cx + rx * r1 * math.cos(a), cy + ry * r1 * math.sin(a)
        a2 = a + 0.16
        x1, y1 = cx + rx * r1 * math.cos(a2), cy + ry * r1 * math.sin(a2)
        e = uid(s.name + "-cd")
        s.add(f'<div id="{e}" class="card" style="left:{x0 - sz / 2:.0f}px;top:{y0 - sz / 2:.0f}px;width:{sz}px;height:{sz}px;border-radius:{int(sz * 0.11)}px">{A.creative(i, sz, sz)}</div>')
        s.j(f'bin("#{e}", {s.t0 + 0.04 * i}, {{ s: 0.8, d: 0.7 }});')
        s.j(f'drift("#{e}", {s.t0}, {s.t1}, {{ x: {x1 - x0:.0f}, y: {y1 - y0:.0f} }});')
    for i, tg in enumerate(tags):
        a = -math.pi / 2 + (i + 0.5) * 2 * math.pi / len(tags)
        fs = int(32 * U)
        x0, y0 = cx + rx * 0.62 * math.cos(a), cy + ry * 0.62 * math.sin(a)
        e = uid(s.name + "-tg")
        s.add(f'<div id="{e}" class="tag ctr" style="left:{x0:.0f}px;top:{y0:.0f}px;font-size:{fs}px;padding:{int(fs * 0.5)}px {int(fs * 0.75)}px">{esc(tg)}</div>')
        s.j(f'bin("#{e}", {s.t0 + 0.2 + 0.06 * i}, {{ d: 0.6 }});')
        s.j(f'drift("#{e}", {s.t0}, {s.t1}, {{ x: {-math.sin(a) * 40:.0f}, y: {math.cos(a) * 30:.0f} }});')
    prev = None
    for k, (ln, t) in enumerate(lines):
        fs = A.fit(ln, int(190 * U), (A.W * 0.53 if not A.tall() else A.W * 0.8), 600)
        e = text(s, ln, cx, cy, fs, 600, A.INK)
        if prev: s.j(f'bout("#{prev}", {t - 0.12}, {{ d: 0.2, b: 10 }});')
        s.j(f'letters("#{e}", {t}, {{ tint: "#e93f9b", col: "{A.INK}", st: 0.035 }});')
        prev = e
    A.sfx("pop_soft", s.t0 + 0.05, 0.3)


# ============================================================== 6-7  giant word whose "o" becomes the aura sphere, cities orbit
def hero_globe(s, word, t_word, t_globe, cities=("New York", "London", "Paris", "Berlin", "Tokyo", "Sydney", "Toronto", "Dubai", "São Paulo", "Madrid", "Seoul", "Lagos")):
    cx, cy = _c(); U = A.u()
    fs = A.fit(word, int(880 * U), A.W * 0.84, 600)
    af = s.aura_filter(blur=max(5, fs * 0.017), lo=0.3, crisp=True)
    gw = uid(s.name + "-gw")
    s.add(f'<div id="{gw}" class="ctr" style="left:{cx}px;top:{cy - fs * 0.04:.0f}px;filter:url(#{af})">'
          f'<div class="t flow" style="position:relative;font-size:{fs}px;font-weight:600;letter-spacing:-0.045em;">{chars(word)}</div></div>')
    s.j(f'tl.fromTo("#{gw} .flow", {{ "--fx": "20%" }}, {{ "--fx": "80%", duration: {s.dur:.2f}, ease: "sine.inOut", immediateRender: true }}, 0);')
    s.j(f'tl.fromTo("#{gw} .ch", {{ opacity: 0, x: -60, filter: "blur(24px)" }}, {{ opacity: 1, x: 0, filter: "blur(0px)", duration: 0.55, ease: "expo.out", stagger: 0.09, immediateRender: true }}, T({t_word}));')
    A.sfx("whoosh_up", t_word - 0.15, 0.4)
    # the letter that becomes the sphere: first o (else the middle letter)
    k = word.lower().find("o"); k = k if k >= 0 else len(word) // 2
    full = A.tw(word, fs, 600, -0.045)
    ox = cx - full / 2 + A.tw(word[:k], fs, 600, -0.045) + A.tw(word[k], fs, 600, -0.045) / 2
    oy = cy + fs * 0.12
    for i in range(len(word)):
        if i == k: s.j(f'tl.to("#{gw} .ch:nth-child({i + 1})", {{ opacity: 0, duration: 0.25 }}, T({t_globe}));')
        else: s.j(f'tl.to("#{gw} .ch:nth-child({i + 1})", {{ x: {(-1 if i < k else 1) * 260}, opacity: 0, filter: "blur(30px)", duration: 0.45, ease: "power3.in" }}, T({t_globe - 0.1}));')
    # sphere
    D = int((560 if not A.tall() else 640) * U)
    sp = uid(s.name + "-sp"); sw = uid("sw")
    blobs = "".join(f'<div style="position:absolute;left:{l}%;top:{t}%;width:{w}%;height:{h}%;border-radius:50%;background:{c};opacity:0.92;filter:blur({int(D * 0.07)}px)"></div>'
                    for l, t, w, h, c in [(52, -5, 55, 45, "#f2763e"), (60, 30, 40, 50, "#ee4273"), (5, 55, 60, 35, "#ee4273"), (20, 62, 40, 25, "#f58a3a"), (-10, 20, 30, 40, "#e93f9b")])
    s.add(f'<div id="{sp}" class="abs" style="left:{cx - D / 2:.0f}px;top:{cy - D / 2:.0f}px;width:{D}px;height:{D}px;border-radius:50%;overflow:hidden;opacity:0;'
          f'background:radial-gradient(circle at 36% 32%, #ffffff 0%, #eef1ff 26%, #b9c6f7 58%, #7f8cee 84%, #6f74e6 100%);box-shadow:inset 0 0 40px rgba(111,116,230,0.55), 0 30px 80px rgba(127,130,234,0.25)">'
          f'<div class="{sw}" style="position:absolute;inset:0">{blobs}</div>'
          f'<div style="position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 34% 30%, rgba(255,255,255,0.95) 0%, rgba(255,255,255,0.5) 22%, rgba(255,255,255,0) 50%)"></div></div>')
    s.j(f'tl.fromTo("#{sp}", {{ opacity: 0, x: {ox - cx:.0f}, y: {oy - cy:.0f}, scale: {fs * 0.5 / D:.3f} }}, {{ opacity: 1, x: 0, y: 0, scale: 1, duration: 0.8, ease: "expo.out", immediateRender: true }}, T({t_globe}));')
    s.j(f'tl.fromTo(".{sw}", {{ rotation: 0 }}, {{ rotation: 160, duration: {s.t1 - t_globe:.2f}, ease: "none", immediateRender: true }}, T({t_globe}));')
    A.sfx("whoosh", t_globe - 0.1, 0.35)
    # orbiting city pills (3D ring: front ones bigger and on top)
    R = D * 0.78; tilt = 0.32; pids = []
    for i, cname in enumerate(cities):
        e = uid(s.name + "-cy"); pids.append(e)
        col = ["#e5484d", "#2f6fea", "#22a559", "#f5a524", "#7c3aed", "#0ea5e9"][i % 6]
        s.add(f'<div id="{e}" class="abs" style="left:{cx}px;top:{cy}px;white-space:nowrap;opacity:0;font-size:{int(20 * U)}px;font-weight:500;color:#3a3a40;'
              f'background:rgba(255,255,255,0.92);border-radius:99px;padding:{int(6 * U)}px {int(12 * U)}px {int(6 * U)}px {int(8 * U)}px;box-shadow:0 4px 14px rgba(40,40,80,0.14)">'
              f'<span style="display:inline-block;width:{int(14 * U)}px;height:{int(14 * U)}px;border-radius:50%;background:{col};margin-right:{int(6 * U)}px;vertical-align:-1px"></span>{esc(cname)}</div>')
    s.j(f'''(function () {{ const ids = {json.dumps(pids)}, n = ids.length, o = {{ p: 0 }};
        const place = () => ids.forEach((id, i) => {{ const a = o.p * 2.4 + i * 6.2832 / n + (i % 3) * 0.3, z = Math.sin(a), yy = (i % 4 - 1.5) * {D * 0.16:.1f};
          const el = document.getElementById(id), sc = 0.75 + 0.35 * (z + 1) / 2;
          el.style.transform = "translate(-50%,-50%) translate(" + ({R:.1f} * Math.cos(a)).toFixed(1) + "px," + (yy + {R * tilt:.1f} * z).toFixed(1) + "px) scale(" + sc.toFixed(3) + ")";
          el.style.zIndex = z > -0.25 ? 5 : 0; el.style.filter = "blur(" + (z < -0.2 ? 1.5 : 0) + "px)"; }});
        tl.fromTo(o, {{ p: 0 }}, {{ p: 1, duration: {s.t1 - t_globe:.2f}, ease: "none", onUpdate: place, immediateRender: true }}, T({t_globe}));
        tl.fromTo(ids.map(i => "#" + i), {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, stagger: 0.04, immediateRender: true }}, T({t_globe + 0.3}));
      }})();''')
    s.j(f'tl.set("#{sp}", {{ zIndex: 2 }}, 0);')


# ============================================================== 8  "Meet" -> logo
def meet_logo(s, t_meet, t_logo, word="Meet"):
    cx, cy = _c(); U = A.u()
    e = text(s, word, cx, cy, int(150 * U), 600, A.INK)
    s.j(f'letters("#{e}", {t_meet - 0.1}, {{ tint: "#a963d1", col: "{A.INK}", st: 0.05, d: 0.4 }});')
    s.j(f'bout("#{e}", {t_logo - 0.12}, {{ d: 0.18, b: 8 }});')
    lg = uid(s.name + "-lg")
    s.add(f'<div id="{lg}" class="ctr" style="left:{cx}px;top:{cy}px">{A.logo_html(int(150 * U))}</div>')
    s.j(f'bin("#{lg}", {t_logo}, {{ b: 12, s: 1.06, d: 0.5 }});')
    A.sfx("chime", t_logo, 0.35)


# ============================================================== 9-10  typing pill on full aura -> zoom-out to URL bar -> launch
def launch(s, typed, t_type, t_out, url=None, t_end=None, flyer="rocket"):
    """Phase 1: full-frame aura, a huge frosted pill, white text typing `typed` (letter by letter from t_type).
    Phase 2 (t_out): zoom-out to a small URL bar (`url`) on a reeded aura cloud; a flyer (emoji) jets past leaving
    a smoke trail and the bar fills with an aura progress gradient."""
    cx, cy = _c(); U = A.u(); url = url or typed
    t_end = t_end or s.t1
    p1 = uid(s.name + "-p1")
    pfs = int((210 if not A.tall() else 150) * U)
    pl_l = A.W * (0.3 if not A.tall() else 0.1); pl_h = pfs * 1.45
    s.add(f'<div id="{p1}" class="abs" style="left:0;top:0;width:{A.W}px;height:{A.H}px;transform-origin:{cx}px {cy}px">'
          f'<div class="aura-fill fl1" style="inset:-60px;background:{A.aura_bg("full")};filter:blur(20px)"></div>'
          f'<div class="abs" style="left:{pl_l:.0f}px;top:{cy - pl_h / 2:.0f}px;width:{A.W * 1.2:.0f}px;height:{pl_h:.0f}px;border-radius:999px;'
          f'background:linear-gradient(90deg,rgba(255,255,255,0.22),rgba(255,255,255,0.08));border:2px solid rgba(255,255,255,0.35);box-shadow:0 10px 50px rgba(120,0,60,0.12)"></div>')
    tid = text(s, typed, pl_l + pfs * 0.6, cy, pfs, 400, "#fff", anchor="l")
    s.add('</div>')
    s.j(f'tl.fromTo("#{p1}", {{ scale: 1.12 }}, {{ scale: 1.0, duration: {t_out - s.t0:.2f}, ease: "none", immediateRender: true }}, 0);')
    s.j(f'tl.fromTo(".fl1", {{ "--ax": "25%", "--ay": "70%" }}, {{ "--ax": "45%", "--ay": "50%", duration: {t_out - s.t0:.2f}, ease: "sine.inOut", immediateRender: true }}, 0);')
    st = min(0.09, max(0.04, (t_out - t_type - 0.2) / max(1, len(typed))))
    s.j(f'typ("#{tid}", {t_type}, {{ col: "#ffffff", st: {st:.3f} }});')
    for i in range(len(typed)): A.sfx("tick", t_type + i * st, 0.22)
    # phase 2
    p2 = uid(s.name + "-p2")
    bw, bh = (int(A.W * 0.7), int(A.H * 0.85)) if not A.tall() else (int(A.W * 0.98), int(A.H * 0.42))
    cl = uid("cl2")
    inner = f'<div class="{cl}" style="position:absolute;inset:4%;border-radius:50%;background:{A.aura_bg("cloud")};filter:blur(40px)"></div>'
    s.add(f'<div id="{p2}" class="abs" style="left:0;top:0;width:{A.W}px;height:{A.H}px;opacity:0;transform-origin:{cx}px {cy}px">')
    A.reeded(s, inner, cx - bw / 2, cy - bh / 2, bw, bh, n=5 if not A.tall() else 4, squeeze=0.8)
    uw, uh = int((640 if not A.tall() else 760) * U), int(76 * U)
    prog = uid(s.name + "-pg")
    s.add(f'<div class="abs" style="left:{cx - uw / 2:.0f}px;top:{cy - uh / 2:.0f}px;width:{uw}px;height:{uh}px;border-radius:999px;overflow:hidden;'
          f'background:rgba(255,255,255,0.86);box-shadow:0 10px 30px rgba(120,20,80,0.18)">'
          f'<div id="{prog}" style="position:absolute;inset:0;transform-origin:0 50%;transform:scaleX(0);background:linear-gradient(90deg,rgba(255,255,255,0) 0%,#f2763e 70%,#ee4273 100%);opacity:0.9"></div>'
          f'<div class="t" style="left:{int(uh * 0.42)}px;top:50%;transform:translateY(-50%);font-size:{int(uh * 0.46)}px;font-weight:400;color:#3a3540">{esc(url)}</div>'
          f'<div style="position:absolute;right:{int(uh * 0.12)}px;top:{int(uh * 0.12)}px;width:{int(uh * 0.76)}px;height:{int(uh * 0.76)}px;border-radius:50%;background:#6f8ff0;'
          f'display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="{int(uh * 0.42)}" height="{int(uh * 0.42)}"><path d="M12 19V5M5 12l7-7 7 7" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>')
    # flyer + smoke trail
    fz = int(230 * U); fl = uid(s.name + "-fly")
    pts = [(-0.15, 0.9), (0.2, 0.62), (0.45, 0.48), (0.7, 0.35), (1.2, 0.1)]
    pts = [(A.W * x, A.H * y) for x, y in pts]
    puffs = []
    for i in range(14):
        k = i / 13; seg = min(3, int(k * 4)); f = k * 4 - seg
        (x0, y0), (x1, y1) = pts[seg], pts[seg + 1]
        px, py = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        pz = int((90 + 60 * math.sin(i * 1.7)) * U)
        e = uid("pf"); puffs.append((e, k))
        s.add(f'<div id="{e}" class="abs" style="left:{px - pz / 2:.0f}px;top:{py - pz / 2:.0f}px;width:{pz}px;height:{pz}px;border-radius:50%;background:rgba(255,255,255,0.85);filter:blur({int(pz * 0.22)}px);opacity:0"></div>')
    s.add(f'<div id="{fl}" class="abs" style="left:{-fz / 2:.0f}px;top:{-fz / 2:.0f}px;width:{fz}px;height:{fz}px">{A.emoji(flyer, fz)}</div>')
    s.add('</div>')
    s.j(f'tl.to("#{p1}", {{ scale: 0.22, opacity: 0, filter: "blur(10px)", duration: 0.45, ease: "expo.out" }}, T({t_out}));')
    s.j(f'tl.fromTo("#{p2}", {{ scale: 2.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.55, ease: "expo.out", immediateRender: false }}, T({t_out}));')
    A.sfx("whoosh", t_out - 0.05, 0.35)
    tf = t_out + 0.45; fd = max(0.9, min(1.6, t_end - tf - 0.4))
    s.j(f'tl.fromTo("#{fl}", {{ x: {pts[0][0]:.0f}, y: {pts[0][1]:.0f}, rotation: 10 }}, {{ keyframes: [' +
        ", ".join(f'{{ x: {x:.0f}, y: {y:.0f}, rotation: {r} }}' for (x, y), r in zip(pts[1:], [-8, 4, -6, -20])) +
        f'], duration: {fd:.2f}, ease: "power1.inOut", immediateRender: true }}, T({tf}));')
    for e, k in puffs:
        s.j(f'tl.fromTo("#{e}", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 0.9, scale: 1, duration: 0.35, ease: "power2.out", immediateRender: true }}, T({tf + k * fd * 0.95}));')
        s.j(f'tl.to("#{e}", {{ opacity: 0, scale: 1.6, duration: 0.7, ease: "power1.in" }}, T({tf + k * fd * 0.95 + 0.4}));')
    s.j(f'tl.to("#{prog}", {{ scaleX: 1, duration: {fd + 0.2:.2f}, ease: "power2.inOut" }}, T({tf}));')
    A.sfx("jet", tf, 0.45)


# ============================================================== 11  feature list + glowing UI card
def feature_list(s, items, kinds=None):
    """Left: big list of features (grey); the spoken one turns black and the aura dot slides to it.
    Right: a white card in an aura glow frame; its screen scrolls to the matching UI on each item.
    items: [(label, t), ...]. kinds: placeholder UI per item (tickets, chat, inbox, reviews, dashboard, search, ad,
    profile); a real screenshot at assets/img/screens/<label lower>.png wins."""
    cx, cy = _c(); U = A.u(); n = len(items)
    kinds = kinds or ["tickets", "chat", "inbox", "reviews", "dashboard", "search"][:n]
    if A.tall():
        fs = int(104 * U); x0 = A.W * 0.12; ys = [A.H * 0.09 + i * fs * 1.12 for i in range(n)]
        fw, fh = A.W * 0.86, A.H * 0.52; fcx, fcy = cx, A.H * 0.7
    elif A.sq():
        fs = int(92 * U); x0 = A.W * 0.1; ys = [cy + (i - (n - 1) / 2) * fs * 1.15 for i in range(n)]
        fw, fh = A.W * 0.5, A.H * 0.84; fcx, fcy = A.W * 0.72, cy
    else:
        fs = int(184 * U); x0 = A.W * 0.115; ys = [cy + (i - (n - 1) / 2) * fs * 1.17 for i in range(n)]
        fw, fh = A.W * 0.46, A.H * 0.88; fcx, fcy = A.W * 0.74, cy
    room = (A.W * 0.8) if A.tall() else ((fcx - fw / 2) - x0 - fs * 0.62 - 50 * U)
    fs = min(fs, min(A.fit(l, fs, room) for l, _ in items))
    ids = []
    lst = uid(s.name + "-ls")
    s.add(f'<div id="{lst}" class="abs" style="left:0;top:0;width:{A.W}px;height:{A.H}px">')
    for i, (lb, t) in enumerate(items):
        ids.append(text(s, lb, x0 + fs * 0.62, ys[i], fs, 500, A.GREY, anchor="l", split=False))
    ds = int(fs * 0.5); dot = uid(s.name + "-dt")
    s.add(f'<div id="{dot}" class="dot" style="left:{x0 - ds / 2 + fs * 0.1:.0f}px;top:{ys[0] - ds / 2:.0f}px;width:{ds}px;height:{ds}px;opacity:0"></div>')
    s.add('</div>')
    s.j(f'bin([{", ".join(json.dumps("#" + i) for i in ids)}], {s.t0}, {{ st: 0.05, x: -30, d: 0.6 }});')
    # frame + card
    fr = uid(s.name + "-fr"); pad = int(fw * 0.075); cw, ch = fw - 2 * pad, fh - 2 * pad
    screens = "".join(f'<div style="position:relative;width:{cw:.0f}px;height:{ch:.0f}px;overflow:hidden">'
                      f'{A.img_or("assets/img/screens/" + lb.lower().strip(",.") + ".png", ui_mock(kinds[i % len(kinds)], cw, ch))}</div>' for i, (lb, _) in enumerate(items))
    scr = uid(s.name + "-sc")
    s.add(f'<div id="{fr}" class="abs" style="left:{fcx - fw / 2:.0f}px;top:{fcy - fh / 2:.0f}px;width:{fw:.0f}px;height:{fh:.0f}px">'
          f'<div style="position:absolute;inset:-2%;border-radius:{int(fw * 0.09)}px;background:{A.aura_bg("frame")};filter:blur({int(18 * U)}px);opacity:0.95"></div>'
          f'<div style="position:absolute;inset:{pad * 0.35:.0f}px;border-radius:{int(fw * 0.07)}px;background:rgba(255,255,255,0.55)"></div>'
          f'<div style="position:absolute;left:{pad}px;top:{pad}px;width:{cw:.0f}px;height:{ch:.0f}px;border-radius:{int(fw * 0.055)}px;overflow:hidden;background:#fff">'
          f'<div id="{scr}" style="position:absolute;left:0;top:0">{screens}</div></div></div>')
    s.j(f'bin("#{fr}", {s.t0 + 0.1}, {{ y: 120, s: 0.96, d: 0.8 }});')
    for i, (lb, t) in enumerate(items):
        s.j(f'tl.to("#{ids[i]}", {{ color: "{A.INK}", duration: 0.25 }}, T({t}));')
        if i: s.j(f'tl.to("#{ids[i - 1]}", {{ color: "{A.GREY}", duration: 0.25 }}, T({t}));')
        if i == 0: s.j(f'tl.fromTo("#{dot}", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "expo.out", immediateRender: true }}, T({t}));')
        else:
            s.j(f'tl.to("#{dot}", {{ y: {ys[i] - ys[0]:.0f}, duration: 0.45, ease: "power3.inOut" }}, T({t - 0.05}));')
            s.j(f'tl.to("#{scr}", {{ y: {-i * ch:.0f}, duration: 0.6, ease: "power3.inOut" }}, T({t - 0.08}));')
            A.sfx("swoosh", t - 0.08, 0.22)
    s.j(f'tl.to("#{fr}", {{ filter: "blur(22px)", opacity: 0, scale: 0.97, duration: 0.4, ease: "power2.in" }}, T({s.t1 - 0.42}));')
    s.j(f'tl.to("#{lst}", {{ x: {-A.W * 0.3:.0f}, opacity: 0, filter: "blur(12px)", duration: 0.4, ease: "power3.in" }}, T({s.t1 - 0.42}));')


# ============================================================== 12  toggle -> "Autopilot" + creative wall rushes in
def autopilot(s, label, t_on, n=20):
    cx, cy = _c(); U = A.u()
    TW, TH = int(690 * U), int(330 * U)
    tg = uid(s.name + "-tg"); kn = uid(s.name + "-kn")
    s.add(f'<div id="{tg}" class="abs" style="left:{cx - TW / 2:.0f}px;top:{cy - TH / 2:.0f}px;width:{TW}px;height:{TH}px;border-radius:999px;background:{A.TOGGLE_OFF};z-index:3">'
          f'<div id="{kn}" style="position:absolute;left:{int(TH * 0.12)}px;top:{int(TH * 0.12)}px;width:{int(TH * 0.76)}px;height:{int(TH * 0.76)}px;border-radius:50%;background:#fff;'
          f'box-shadow:0 3px 8px rgba(0,0,0,0.12)"></div></div>')
    s.j(f'bin("#{tg}", {s.t0}, {{ s: 0.9, d: 0.5 }});')
    lfs = A.fit(label, int(150 * U), A.W * 0.6, 600)
    lw = A.tw(label, lfs); sTW = TW * 0.35; gap = lfs * 0.25
    lx = cx - (lw + gap + sTW) / 2
    lid = text(s, label, lx, cy, lfs, 600, A.INK, anchor="l", extra="z-index:3")
    s.j(f'letters("#{lid}", {t_on + 0.05}, {{ tint: "#e93f9b", col: "{A.INK}", st: 0.04 }});')
    tx = lx + lw + gap + sTW / 2
    s.j(f'tl.to("#{kn}", {{ x: {TW - TH:.0f}, duration: 0.28, ease: "power3.inOut" }}, T({t_on - 0.12}));')
    s.j(f'tl.to("#{tg}", {{ backgroundColor: "{A.GREEN}", duration: 0.2 }}, T({t_on - 0.08}));')
    s.j(f'tl.to("#{tg}", {{ x: {tx - cx:.0f}, scale: 0.35, duration: 0.5, ease: "expo.out" }}, T({t_on + 0.05}));')
    A.sfx("click", t_on - 0.12, 0.55)
    _wall_ring(s, n, t_on + 0.05, clear=(lw + gap + sTW + 80 * U, lfs * 2.4))
    A.sfx("whoosh", t_on, 0.35)


def _wall_ring(s, n, t, clear):
    """Cards packed around a clear rectangle in the centre; they rush in from outside and keep drifting out."""
    cx, cy = _c(); U = A.u(); rnd = random.Random(8)
    cwid, chei = clear; placed = []; tries = 0; i = 0
    while i < n and tries < 4000:
        tries += 1
        sz = rnd.uniform(220, 330) * U; ar = rnd.choice([1.0, 1.0, 0.8, 1.25])
        w, h = sz, sz * ar
        x = rnd.uniform(-w * 0.3, A.W - w * 0.7); y = rnd.uniform(-h * 0.3, A.H - h * 0.7)
        if not (x + w < cx - cwid / 2 or x > cx + cwid / 2 or y + h < cy - chei / 2 or y > cy + chei / 2): continue
        if any(not (x + w < px + 8 or x > px + pw - 8 or y + h < py + 8 or y > py + ph - 8) for px, py, pw, ph in placed): continue
        placed.append((x, y, w, h))
        e = uid(s.name + "-wl")
        dx, dy = (x + w / 2 - cx), (y + h / 2 - cy); dd = math.hypot(dx, dy) or 1
        s.add(f'<div id="{e}" class="card" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;border-radius:{int(sz * 0.09)}px">{A.creative(i + 3, w, h)}</div>')
        s.j(f'tl.fromTo("#{e}", {{ x: {dx / dd * A.W * 0.5:.0f}, y: {dy / dd * A.H * 0.5:.0f}, opacity: 0, filter: "blur(16px)" }}, '
            f'{{ x: 0, y: 0, opacity: 1, filter: "blur(0px)", duration: 0.75, ease: "expo.out", immediateRender: true }}, T({t + rnd.uniform(0, 0.15):.3f}));')
        s.j(f'drift("#{e}", {t + 0.75:.3f}, {s.t1}, {{ x: {dx / dd * 40:.0f}, y: {dy / dd * 30:.0f} }});')
        i += 1


# ============================================================== 13  monitor: "All day" -> "All night"
def day_night(s, lines, t_night=None):
    """A desk scene with a monitor; its screen shows each (text, t) of lines (with a small sun / moon). At t_night
    (default: the second line) the room grades to night. Drop a real photo at assets/img/photos/desk.jpg to use it
    as the room (the screen text is still drawn on top - set brand.json "desk_screen" to [x, y, w, h] in % of the
    photo). Use exit="shrink" for the shrink-to-card exit."""
    cx, cy = _c(); U = A.u()
    t_night = t_night if t_night is not None else (lines[1][1] if len(lines) > 1 else None)
    room = A.img_or("assets/img/photos/desk.jpg", "")
    if room:
        s.add(f'<div class="abs" style="inset:0;width:{A.W}px;height:{A.H}px">{room.replace("<img ", "<img style=\"width:100%;height:100%;object-fit:cover\" ")}</div>')
        sx, sy, sw_, sh_ = A.brand("desk_screen", [36, 32, 28, 26])
        mx, my, mw, mh = A.W * sx / 100, A.H * sy / 100, A.W * sw_ / 100, A.H * sh_ / 100
    else:
        peg = "radial-gradient(circle, #59616b 0 2.4px, transparent 3px) 0 0 / 26px 26px"
        mw = A.W * (0.36 if not A.tall() else 0.7); mh = mw * 0.58
        mx, my = cx - mw / 2, A.H * (0.38 if not A.tall() else 0.36)
        dk = my + mh + mh * 0.32
        s.add(f'<div class="abs" style="left:0;top:0;width:{A.W}px;height:{A.H}px;background:{peg}, linear-gradient(180deg,#a9b0b8 0%,#9aa3ad 100%)"></div>'
              f'<div class="abs" style="left:{A.W * 0.06:.0f}px;top:{A.H * 0.08:.0f}px;width:{A.W * 0.2:.0f}px;height:{A.H * 0.1:.0f}px;border-radius:8px;background:#3f454d;box-shadow:inset 0 0 0 4px #2d3238"></div>'
              f'<div class="abs" style="left:{A.W * 0.78:.0f}px;top:{A.H * 0.1:.0f}px;width:{A.W * 0.09:.0f}px;height:{A.W * 0.09:.0f}px;border-radius:50%;background:#f4f4f4;box-shadow:inset 0 0 0 6px #2d3238"></div>'
              f'<div class="abs" style="left:{A.W * 0.62:.0f}px;top:{A.H * 0.14:.0f}px;width:{A.W * 0.1:.0f}px;height:{A.H * 0.14:.0f}px;border-radius:6px;background:#b88a52"></div>'
              f'<div class="abs" style="left:0;top:{dk:.0f}px;width:{A.W}px;height:{A.H - dk:.0f}px;background:linear-gradient(180deg,#e6e3de 0%,#cfd6df 18%,#a7b4c4 100%)"></div>'
              f'<div class="abs" style="left:{cx - mw * 0.04:.0f}px;top:{my + mh:.0f}px;width:{mw * 0.08:.0f}px;height:{mh * 0.32:.0f}px;background:#55595f"></div>'
              f'<div class="abs" style="left:{cx - mw * 0.2:.0f}px;top:{dk - mh * 0.04:.0f}px;width:{mw * 0.4:.0f}px;height:{mh * 0.05:.0f}px;border-radius:6px;background:#55595f"></div>'
              + "".join(f'<div class="abs" style="left:{x:.0f}px;top:{dk - mh * 0.42:.0f}px;width:{mw * 0.13:.0f}px;height:{mh * 0.42:.0f}px;border-radius:8px;background:#ecebe8;'
                        f'box-shadow:inset 0 -{mh * 0.08:.0f}px 0 #d8d6d1"><div style="margin:{mh * 0.08:.0f}px auto 0;width:{mw * 0.07:.0f}px;height:{mw * 0.07:.0f}px;border-radius:50%;background:#2a2c30"></div></div>'
                        for x in (mx - mw * 0.22, mx + mw * 1.09)))
        s.add(f'<div class="abs" style="left:{mx - 10:.0f}px;top:{my - 10:.0f}px;width:{mw + 20:.0f}px;height:{mh + 20:.0f}px;border-radius:10px;background:#26282c"></div>')
    night = uid(s.name + "-nt")
    s.add(f'<div id="{night}" class="abs" style="left:0;top:0;width:{A.W}px;height:{A.H}px;background:linear-gradient(180deg,rgba(8,14,40,0.72),rgba(10,20,60,0.6));opacity:0"></div>')
    scr = uid(s.name + "-sc")
    s.add(f'<div id="{scr}" class="abs" style="left:{mx:.0f}px;top:{my:.0f}px;width:{mw:.0f}px;height:{mh:.0f}px;background:#fff;box-shadow:0 0 40px rgba(255,255,255,0.0)"></div>')
    prev = None
    for k, (ln, t) in enumerate(lines):
        fs = A.fit(ln, int(mh * 0.17), mw * 0.6, 600)
        icon = "sun" if k == 0 else "moon"
        e = uid(s.name + "-ln")
        glyph = ('<svg viewBox="0 0 20 20" width="{0}" height="{0}"><circle cx="10" cy="10" r="4.5" fill="#ffd84d"/>'
                 + "".join(f'<line x1="10" y1="1.5" x2="10" y2="4" stroke="#ffd84d" stroke-width="1.6" stroke-linecap="round" transform="rotate({a} 10 10)"/>' for a in range(0, 360, 45))
                 + '</svg>') if icon == "sun" else '<svg viewBox="0 0 20 20" width="{0}" height="{0}"><path d="M13 3a7 7 0 1 0 4 12 6 6 0 1 1-4-12z" fill="#c9d3fa"/></svg>'
        s.add(f'<div id="{e}" class="t" style="left:{mx + mw / 2:.0f}px;top:{my + mh / 2:.0f}px;transform:translate(-50%,-50%);font-size:{fs}px;font-weight:600;color:{A.INK}">'
              f'{chars(ln)}<span class="ch" style="margin-left:{fs * 0.2:.0f}px;vertical-align:{fs * 0.25:.0f}px">{glyph.format(int(fs * 0.5))}</span></div>')
        if prev: s.j(f'bout("#{prev}", {t - 0.1}, {{ d: 0.18, b: 8 }});')
        s.j(f'letters("#{e}", {t}, {{ tint: "#ffd84d", col: "{A.INK}", st: 0.045 }});')
        prev = e
    if t_night:
        s.j(f'tl.to("#{night}", {{ opacity: 1, duration: 0.6, ease: "power2.inOut" }}, T({t_night - 0.25}));')
        s.j(f'tl.to("#{scr}", {{ boxShadow: "0 0 90px rgba(220,230,255,0.55)", duration: 0.6 }}, T({t_night - 0.25}));')


# ============================================================== 14  wheel picker of tasks
def wheel(s, items, steps, x=None, start=2):
    """An iOS-style wheel of task names. The item in the centre is black with the aura dot; the rest grey and
    receding. steps: times at which the wheel turns one item up. start: index of the item in the centre at the
    beginning (2 leaves two items above it, like the reference)."""
    cx, cy = _c(); U = A.u()
    fs = int((112 if not A.tall() else 80) * U)
    fs = min(fs, min(A.fit(it, fs, A.W * (0.56 if not A.tall() else 0.78)) for it in items))
    x = x if x is not None else (A.W * 0.42 if not A.tall() else A.W * 0.12)
    gap = fs * 1.42; R = gap * 3.2; ids = []
    for i, it in enumerate(items):
        e = uid(s.name + "-wh"); ids.append(e)
        s.add(f'<div id="{e}" class="t" style="left:{x + fs * 0.62:.0f}px;top:{cy}px;font-size:{fs}px;font-weight:600;color:{A.GREY2};transform-origin:0 50%">{esc(it)}</div>')
    ds = int(fs * 0.42)
    s.add(f'<div class="dot" style="left:{x - ds / 2:.0f}px;top:{cy - ds / 2:.0f}px;width:{ds}px;height:{ds}px"></div>')
    s.j(f'''(function () {{ const ids = {json.dumps(ids)}, o = {{ p: {start} }};
        const ink = [31, 28, 32], gr = [204, 204, 204];
        const place = () => ids.forEach((id, i) => {{ const d = i - o.p, a = Math.max(-1.45, Math.min(1.45, d * {gap / R:.4f})), el = document.getElementById(id);
          const y = {R:.1f} * Math.sin(a), c = Math.cos(a), k = Math.max(0, 1 - Math.abs(d) * 1.6);
          el.style.transform = "translate(0," + (y - {fs / 2:.1f}).toFixed(1) + "px) scale(" + (0.86 + 0.14 * c).toFixed(3) + "," + (c * (0.86 + 0.14 * c)).toFixed(3) + ")";
          el.style.opacity = Math.max(0, (c - 0.15) / 0.85).toFixed(3);
          el.style.color = "rgb(" + ink.map((v, j) => Math.round(gr[j] + (v - gr[j]) * k)).join(",") + ")"; }});
        place();
        {"".join(f'tl.to(o, {{ p: {start + k + 1}, duration: 0.5, ease: "power3.inOut", onUpdate: place }}, T({t}));' for k, t in enumerate(steps))}
        tl.fromTo(ids.map(i => "#" + i), {{ filter: "blur(12px)" }}, {{ filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: true }}, T({s.t0}));
      }})();''')
    for t in steps: A.sfx("tick", t, 0.18)


# ============================================================== 15  creative grid builds: 1 -> 3 -> mosaic
def grid_build(s, t_three, t_grid):
    cx, cy = _c(); U = A.u()
    S = int((330 if not A.tall() else 320) * U); g = int(8 * U)
    ids = []
    for i in range(6):
        e = uid(s.name + "-gb"); ids.append(e)
        s.add(f'<div id="{e}" class="card" style="left:{cx - S / 2:.0f}px;top:{cy - S / 2:.0f}px;width:{S}px;height:{S}px;border-radius:2px;box-shadow:none;opacity:0">{A.creative(i + 7, S, S)}</div>')
    s.j(f'bin("#{ids[0]}", {s.t0}, {{ s: 0.9 }});')
    for k, i in enumerate((1, 2)):
        s.j(f'tl.fromTo("#{ids[i]}", {{ opacity: 0, x: 0 }}, {{ opacity: 1, x: {(S + g) * (-1 if k == 0 else 1)}, duration: 0.5, ease: "expo.out", immediateRender: true }}, T({t_three}));')
    A.sfx("pop_soft", t_three, 0.3)
    # mosaic: 3 x 2
    pos = [(-1, -0.5), (0, -0.5), (1, -0.5), (-1, 0.5), (0, 0.5), (1, 0.5)]
    for i, (gx, gy) in enumerate(pos):
        if i < 3: s.j(f'tl.to("#{ids[i]}", {{ x: {gx * (S + g):.0f}, y: {gy * (S + g):.0f}, duration: 0.55, ease: "power3.inOut" }}, T({t_grid}));')
        else: s.j(f'tl.fromTo("#{ids[i]}", {{ opacity: 0, x: {gx * (S + g):.0f}, y: {(gy + 0.4) * (S + g):.0f} }}, {{ opacity: 1, y: {gy * (S + g):.0f}, duration: 0.55, ease: "expo.out", immediateRender: true }}, T({t_grid + 0.06 * i}));')
    A.sfx("pop_soft", t_grid, 0.3)


# ============================================================== 16  "Generating" + flipping thumbnail
def generating(s, word, t, flips):
    cx, cy = _c(); U = A.u()
    fs = A.fit(word, int(150 * U), A.W * 0.62, 600)
    th = int(fs * 0.95); w = A.tw(word, fs) + fs * 0.22 + th
    e = text(s, word, cx - w / 2, cy, fs, 600, A.INK, anchor="l")
    s.j(f'letters("#{e}", {t}, {{ tint: "#e93f9b", col: "{A.INK}", st: 0.035 }});')
    x = cx - w / 2 + A.tw(word, fs) + fs * 0.22
    for k, tf in enumerate([t + 0.25] + list(flips)):
        c = uid(s.name + "-th")
        s.add(f'<div id="{c}" class="card" style="left:{x:.0f}px;top:{cy - th / 2:.0f}px;width:{th}px;height:{th}px;border-radius:4px;opacity:0;box-shadow:none">{A.creative(k + 11, th, th)}</div>')
        s.j(f'tl.set("#{c}", {{ opacity: 1 }}, T({tf}));')
        if k < len(flips): s.j(f'tl.set("#{c}", {{ opacity: 0 }}, T({flips[k]}));')
        A.sfx("tick", tf, 0.2)


# ============================================================== 17  wall of creatives, camera pans through it
def creative_wall(s, n=22):
    cx, cy = _c(); U = A.u(); rnd = random.Random(31)
    PW, PH = A.W * 2.0, A.H * 2.0
    pl = uid(s.name + "-pl")
    s.add(f'<div id="{pl}" class="abs" style="left:{-A.W * 0.5:.0f}px;top:{-A.H * 0.5:.0f}px;width:{PW:.0f}px;height:{PH:.0f}px">')
    cols = 6; rows = 5
    for i in range(cols * rows):
        if rnd.random() < 0.25: continue
        gx, gy = i % cols, i // cols
        sz = rnd.uniform(240, 400) * U
        x = (gx + 0.5) * PW / cols + rnd.uniform(-60, 60) * U - sz / 2
        y = (gy + 0.5) * PH / rows + rnd.uniform(-50, 50) * U - sz / 2
        e = uid(s.name + "-cw")
        s.add(f'<div id="{e}" class="card" style="left:{x:.0f}px;top:{y:.0f}px;width:{sz:.0f}px;height:{sz:.0f}px;border-radius:{int(sz * 0.1)}px">{A.creative(i + 2, sz, sz)}</div>')
        s.j(f'bin("#{e}", {s.t0 + rnd.uniform(0, 0.35):.3f}, {{ s: 0.85, d: 0.7 }});')
    s.add('</div>')
    s.j(f'tl.fromTo("#{pl}", {{ x: {A.W * 0.25:.0f}, y: {A.H * 0.2:.0f} }}, {{ x: {-A.W * 0.25:.0f}, y: {-A.H * 0.22:.0f}, duration: {s.dur}, ease: "sine.inOut", immediateRender: true }}, 0);')
    A.sfx("whoosh_soft", s.t0, 0.3)


# ============================================================== 18  phone on a desk (top-down)
def desk_phone(s, title="Tasks", rows=None):
    """Top-down phone on grid paper showing a task list (or a real photo at assets/img/photos/phone_desk.jpg)."""
    cx, cy = _c(); U = A.u()
    photo = A.img_or("assets/img/photos/phone_desk.jpg", "")
    rows = rows or ["Answer 14 new tickets", "Tag the billing bugs", "Update the refund FAQ", "Draft the weekly digest", "Follow up with VIPs", "Translate 3 chats"]
    if photo:
        s.add(f'<div class="abs" style="left:0;top:0;width:{A.W}px;height:{A.H}px">{photo.replace("<img ", "<img style=\"width:100%;height:100%;object-fit:cover\" ")}</div>')
        return
    grid = ("linear-gradient(rgba(70,80,100,0.16) 1px, transparent 1px) 0 0 / 34px 34px, linear-gradient(90deg, rgba(70,80,100,0.16) 1px, transparent 1px) 0 0 / 34px 34px,"
            "linear-gradient(rgba(70,80,100,0.3) 2px, transparent 2px) 0 0 / 170px 170px, linear-gradient(90deg, rgba(70,80,100,0.3) 2px, transparent 2px) 0 0 / 170px 170px, #dfe2e7")
    s.add(f'<div class="abs" style="left:-60px;top:-60px;width:{A.W + 120}px;height:{A.H + 120}px;background:{grid}"></div>')
    for k, (l, t, w, h, r) in enumerate([(0.18, 0.12, 0.42, 0.95, -18), (0.4, 0.05, 0.38, 0.9, 12)]):
        lines = "".join(f'<div style="height:2px;margin:{18 * U:.0f}px 10%;background:rgba(60,60,140,0.18);width:{50 + (j * 37) % 40}%"></div>' for j in range(12))
        s.add(f'<div class="abs" style="left:{A.W * l:.0f}px;top:{A.H * t:.0f}px;width:{A.W * w:.0f}px;height:{A.H * h:.0f}px;background:#f7f7f5;transform:rotate({r}deg);box-shadow:0 6px 18px rgba(0,0,0,0.08)">{lines}</div>')
    s.add(f'<div class="abs" style="left:{A.W * 0.86:.0f}px;top:{-A.H * 0.1:.0f}px;width:{A.W * 0.08:.0f}px;height:{A.H * 0.5:.0f}px;background:#5b46d6;transform:rotate(-38deg);border-radius:6px"></div>'
          f'<div class="abs" style="left:{A.W * 0.08:.0f}px;top:{A.H * 0.62:.0f}px;width:{A.W * 0.025:.0f}px;height:{A.H * 0.6:.0f}px;background:#222;transform:rotate(38deg);border-radius:12px"></div>')
    pw = int((300 if not A.tall() else 420) * U); ph = int(pw * 2.05)
    rows_html = "".join(f'<div style="display:flex;align-items:center;gap:{8 * U:.0f}px;margin:{9 * U:.0f}px 0;font-size:{pw * 0.045:.1f}px;color:#333">'
                        f'<span style="width:{pw * 0.04:.0f}px;height:{pw * 0.04:.0f}px;border-radius:50%;background:{["#ee4273", "#f2a33a", "#7f82ea", "#22a559"][j % 4]}"></span>{esc(r)}</div>' for j, r in enumerate(rows))
    screen = (f'<div style="padding:{pw * 0.16:.0f}px {pw * 0.08:.0f}px;font-family:UrbanistV">'
              f'<div style="font-size:{pw * 0.075:.1f}px;font-weight:600;color:#111">{esc(A.brand("name", "Product"))} {esc(title)}</div>'
              f'<div style="font-size:{pw * 0.04:.1f}px;color:#999;margin:4px 0 10px">Done for you this week</div>{rows_html}</div>')
    e = uid(s.name + "-ph")
    s.add(f'<div id="{e}" class="abs" style="left:{cx - pw / 2:.0f}px;top:{cy - ph / 2:.0f}px;width:{pw}px;height:{ph}px;transform:rotate(-3deg)">{phone_html(pw, ph, screen)}</div>')
    s.add(f'<div class="abs" style="left:0;top:0;width:{A.W}px;height:{A.H}px;background:linear-gradient(115deg, rgba(255,255,255,0.0) 40%, rgba(60,70,90,0.18) 70%, rgba(255,255,255,0) 90%)"></div>')


# ============================================================== 19  words + 3D icons in between
def title_icons(s, words, fs=None):
    """A title that builds word by word, re-centring; each word arrives aura-tinted and settles black.
    words: [(word, t, emoji_or_None), ...] - the emoji pops in right after that word."""
    cx, cy = _c(); U = A.u()
    fs = fs or int(136 * U)
    ic = fs * 0.95; gap = fs * 0.3
    tot = sum(A.tw(w, fs) for w, _, _ in words) + sum((gap * 2 + ic) if e else gap for _, _, e in words[:-1]) + (gap + ic if words[-1][2] else 0)
    if tot > A.W * 0.9: fs = int(fs * A.W * 0.9 / tot); ic = fs * 0.95; gap = fs * 0.3
    items = []
    for w, t, e in words:
        items.append(("w", w, t, A.tw(w, fs)))
        if e: items.append(("e", e, t + 0.22, ic))
    lay = []
    for k in range(1, len(items) + 1):
        tot = sum(it[3] for it in items[:k]) + gap * (k - 1); x = cx - tot / 2; xs = []
        for it in items[:k]: xs.append(x); x += it[3] + gap
        lay.append(xs)
    for i, (kind, v, t, wd) in enumerate(items):
        e = uid(s.name + "-ti")
        if kind == "w":
            s.add(f'<div id="{e}" class="t" style="left:0;top:{cy - fs * 0.5:.0f}px;font-size:{fs}px;font-weight:600;color:{A.INK}">{chars(v)}</div>')
            s.j(f'letters("#{e}", {t}, {{ tint: "#e93f9b", col: "{A.INK}", st: 0.04 }});')
        else:
            s.add(f'<div id="{e}" class="abs" style="left:0;top:{cy - wd / 2:.0f}px;width:{wd:.0f}px;height:{wd:.0f}px">{A.emoji(v, int(wd))}</div>')
            s.j(f'tl.fromTo("#{e} .emo", {{ opacity: 0, scale: 0.4, filter: "blur(8px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: true }}, T({t}));')
            A.sfx("pop_soft", t, 0.22)
        for k in range(i + 1, len(items)):
            s.j(f'tl.to("#{e}", {{ x: {lay[k][i]:.0f}, duration: 0.45, ease: "power3.out" }}, T({items[k][2]}));')
        s.j(f'tl.set("#{e}", {{ x: {lay[i][i]:.0f} }}, 0);')


# ============================================================== 20  rolling counter over aura bars
def counter_bars(s, start, end, t, d=None, suffix="", prefix="", bars=8):
    cx, cy = _c(); U = A.u()
    d = d or max(0.8, s.t1 - t - 0.4)
    sample = prefix + f"{end:,}".replace(",", " ") + suffix
    fs = A.fit(sample, int(400 * U), A.W * 0.84, 700)
    # bars under the aura gradient map
    af = s.aura_filter(blur=int(A.W / (bars + 1.2) * 0.32), gain=1.9, alpha="0 0.5 0.9 1 1 1", lo=0.12, crisp=False)
    bw = A.W / (bars + 1.2); bh = []
    s.add(f'<div class="abs" style="left:0;top:0;width:{A.W}px;height:{A.H}px;filter:url(#{af})">')
    bids = []
    for i in range(bars):
        h = A.H * (0.16 + 0.62 * (i / (bars - 1)) ** 1.15)
        e = uid(s.name + "-br"); bids.append(e)
        s.add(f'<div id="{e}" class="abs" style="left:{bw * 0.25 + i * bw * 1.1:.0f}px;top:{A.H - h:.0f}px;width:{bw * 0.8:.0f}px;height:{h + 60:.0f}px;border-radius:{bw * 0.12:.0f}px;background:#fff;transform-origin:50% 100%"></div>')
    s.add('</div>')
    s.j(f'tl.fromTo([{", ".join(json.dumps("#" + b) for b in bids)}], {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.9, ease: "expo.out", stagger: 0.05, immediateRender: true }}, T({s.t0}));')
    # number: last two digits rendered as rolling columns, the rest static (enough for a short count)
    e = uid(s.name + "-cn")
    s.add(f'<div id="{e}" class="t" style="left:{cx}px;top:{cy - A.H * 0.04:.0f}px;transform:translate(-50%,-50%);font-size:{fs}px;font-weight:700;color:{A.INK};letter-spacing:-0.02em;'
          f'font-variant-numeric:tabular-nums">{esc(prefix + f"{start:,}".replace(",", " ") + suffix)}</div>')
    s.j(f'count("#{e}", {t}, {d:.2f}, {start}, {end}, {{ pre: {json.dumps(prefix)}, suf: {json.dumps(suffix)}, e: "power3.out" }});')
    s.j(f'tl.fromTo("#{e}", {{ opacity: 0, filter: "blur(16px)", scale: 1.04 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.5, ease: "expo.out", immediateRender: true }}, T({s.t0}));')
    for k in range(8): A.sfx("tick", t + k * d / 10, 0.14)
    A.sfx("shimmer", t + d * 0.7, 0.35)


# ============================================================== 21  end: the URL types itself
def end_url(s, url, t, logo=False):
    cx, cy = _c(); U = A.u()
    fs = A.fit(url, int(116 * U), A.W * 0.8, 600)
    e = text(s, url, cx, cy, fs, 600, A.INK)
    s.j(f'typ("#{e}", {t}, {{ ghost: "#d6d4d8", col: "{A.INK}", st: 0.075 }});')
    s.j(f'tl.fromTo("#{e}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, immediateRender: true }}, T({t - 0.2}));')
    for i in range(len(url)): A.sfx("tick", t + i * 0.075, 0.18)
    if logo:
        lg = uid(s.name + "-lg")
        s.add(f'<div id="{lg}" class="ctr" style="left:{cx}px;top:{cy - fs * 1.6:.0f}px">{A.logo_html(int(fs * 1.1))}</div>')
        s.j(f'bin("#{lg}", {t - 0.2}, {{}});')


# ============================================================== placeholder product UI (until real screenshots go in)
def ui_mock(kind, w, h):
    """Generic, brand-free product screens drawn in HTML. Swap for real screenshots (assets/img/screens/)."""
    k = min(w, h) / 600.0
    f = lambda px: f"{px * k * 1.25:.1f}px"
    name = esc(A.brand("name", "Product"))
    head = (f'<div style="display:flex;align-items:center;gap:{f(8)};padding:{f(22)} {f(24)} {f(12)};font-size:{f(17)};color:#1f1c20;font-weight:600">'
            f'<span style="width:{f(12)};height:{f(12)};border-radius:50%;background:#22c55e"></span>{name}<span style="margin-left:auto;font-weight:400;color:#999;font-size:{f(13)}">Live</span></div>')
    av = lambda c: f'<span style="flex:none;width:{f(34)};height:{f(34)};border-radius:50%;background:{c}"></span>'
    bar = lambda w_, c="#e9e9ee": f'<div style="height:{f(8)};width:{w_}%;border-radius:4px;background:{c};margin-top:{f(6)}"></div>'
    cols = ["#ffb38a", "#9fc3ff", "#c6a7ff", "#8fe3b0", "#ffd36e", "#ff9fb8"]
    if kind == "tickets":
        rows = "".join(f'<div style="display:flex;gap:{f(12)};align-items:center;padding:{f(14)} {f(24)};border-top:1px solid #f0f0f3">{av(cols[i % 6])}'
                       f'<div style="flex:1"><div style="font-size:{f(15)};font-weight:600;color:#222">{t}</div>{bar(60 + (i * 13) % 30)}</div>'
                       f'<span style="font-size:{f(12)};padding:{f(4)} {f(10)};border-radius:99px;background:{b};color:{c}">{s}</span></div>'
                       for i, (t, s, b, c) in enumerate([("Can't log in after reset", "Solved", "#dcfce7", "#15803d"), ("Refund for order #4821", "Solved", "#dcfce7", "#15803d"),
                                                         ("Where is my invoice?", "Replied", "#e0e7ff", "#4338ca"), ("Feature request: dark mode", "Tagged", "#fef3c7", "#b45309"),
                                                         ("App crashes on upload", "Escalated", "#fee2e2", "#b91c1c"), ("Change billing email", "Solved", "#dcfce7", "#15803d"),
                                                         ("How do I invite my team?", "Replied", "#e0e7ff", "#4338ca")]))
        return f'<div style="position:absolute;inset:0;background:#fff">{head}{rows}</div>'
    if kind == "chat":
        msgs = [("l", "Hi! My order still says pending 😕"), ("r", "Sorry about that! It shipped this morning, here's the tracking link."), ("l", "Oh perfect, thank you!"),
                ("r", "Anything else I can help with?"), ("l", "Can I change the delivery address?"), ("r", "Done ✓ Updated to 12 Park Lane.")]
        b = "".join(f'<div style="display:flex;justify-content:{"flex-start" if sd == "l" else "flex-end"};margin:{f(10)} {f(22)}">'
                    f'<div style="max-width:72%;padding:{f(12)} {f(16)};border-radius:{f(20)};font-size:{f(15)};line-height:1.3;'
                    f'background:{"#f1f1f4" if sd == "l" else "linear-gradient(135deg,#ee4273,#a963d1)"};color:{"#222" if sd == "l" else "#fff"}">{esc(m)}</div></div>' for sd, m in msgs)
        return f'<div style="position:absolute;inset:0;background:#fff">{head}{b}</div>'
    if kind == "inbox":
        rows = "".join(f'<div style="display:flex;gap:{f(12)};align-items:flex-start;padding:{f(14)} {f(20)};margin:{f(8)} {f(16)};border-radius:{f(14)};box-shadow:0 2px 10px rgba(0,0,0,0.06);background:#fff">'
                       f'{av(cols[i % 6])}<div style="flex:1"><div style="font-size:{f(15)};font-weight:600;color:#222">{t}</div>'
                       f'<div style="font-size:{f(12)};color:#888;margin-top:{f(3)}">{p}</div></div><span style="color:#f5a524;font-size:{f(14)}">☆</span></div>'
                       for i, (t, p) in enumerate([("Welcome aboard 👋", "Here's how to get set up in 2 minutes"), ("Your weekly support digest", "312 tickets solved, 98% happy"),
                                                   ("We fixed the upload bug", "Thanks for flagging it, it's live now"), ("Quick question about plans", "Reply drafted, ready to send"),
                                                   ("A message from our team", "New: replies in 30 languages")]))
        return f'<div style="position:absolute;inset:0;background:#fafafb">{head}{rows}</div>'
    if kind == "reviews":
        rows = "".join(f'<div style="padding:{f(14)} {f(24)};border-top:1px solid #f0f0f3"><div style="display:flex;gap:{f(10)};align-items:center">{av(cols[i % 6])}'
                       f'<div style="font-size:{f(15)};font-weight:600;color:#222">{n_}</div><div style="margin-left:auto;color:#f5a524;font-size:{f(16)}">★★★★★</div></div>'
                       f'<div style="font-size:{f(14)};color:#555;margin-top:{f(8)};line-height:1.35">{esc(r)}</div></div>'
                       for i, (n_, r) in enumerate([("Maya R.", "Answered in seconds, at 2am. Unreal."), ("Tom K.", "Fixed my billing issue before I finished my coffee."),
                                                    ("Priya S.", "Friendlier than most humans I've chatted with."), ("Leo M.", "Support that actually solves things.")]))
        top = (f'<div style="padding:{f(6)} {f(24)} {f(16)};display:flex;align-items:baseline;gap:{f(10)}"><span style="font-size:{f(46)};font-weight:700;color:#1f1c20">4.9</span>'
               f'<span style="color:#f5a524;font-size:{f(20)}">★★★★★</span><span style="font-size:{f(13)};color:#999">2,481 reviews</span></div>')
        return f'<div style="position:absolute;inset:0;background:#fff">{head}{top}{rows}</div>'
    if kind == "search":
        rows = "".join(f'<div style="padding:{f(12)} {f(24)}"><div style="font-size:{f(12)};color:#3a7a3a">{name.lower()}.app › help</div>'
                       f'<div style="font-size:{f(17)};color:#1a0dab;margin:{f(4)} 0">{t}</div>{bar(85)}{bar(60)}</div>'
                       for t in ("How to reset your password", "Refunds and returns", "Billing and invoices", "Getting started guide"))
        return (f'<div style="position:absolute;inset:0;background:#fff">{head}<div style="margin:0 {f(24)} {f(10)};padding:{f(12)} {f(18)};border-radius:99px;'
                f'border:1px solid #e3e3e8;font-size:{f(14)};color:#666">{name.lower()} help center</div>{rows}</div>')
    # dashboard (default)
    tiles = "".join(f'<div style="flex:1;padding:{f(14)};border-radius:{f(14)};background:{bg}"><div style="font-size:{f(12)};color:#777">{a}</div>'
                    f'<div style="font-size:{f(26)};font-weight:700;color:#1f1c20;margin-top:{f(4)}">{b}</div></div>'
                    for a, b, bg in (("Solved today", "312", "#fff1ea"), ("Avg. reply", "4s", "#f2efff"), ("CSAT", "98%", "#eafaf0")))
    bars_ = "".join(f'<div style="flex:1;align-self:flex-end;height:{30 + v}%;border-radius:{f(6)} {f(6)} 0 0;background:linear-gradient(180deg,#ee4273,#f58a3a)"></div>'
                    for v in (12, 25, 20, 38, 33, 50, 46, 64))
    rows = "".join(f'<div style="display:flex;gap:{f(10)};align-items:center;padding:{f(10)} 0;border-top:1px solid #f0f0f3">{av(cols[i])}<div style="flex:1">{bar(70)}{bar(40, "#f3f3f6")}</div>'
                   f'<span style="color:#22a559;font-size:{f(14)}">✓</span></div>' for i in range(4))
    return (f'<div style="position:absolute;inset:0;background:#fff">{head}<div style="padding:0 {f(20)}"><div style="display:flex;gap:{f(10)}">{tiles}</div>'
            f'<div style="display:flex;gap:{f(8)};height:{f(150)};margin:{f(18)} 0;padding:{f(12)};border-radius:{f(14)};background:#fafafb">{bars_}</div>{rows}</div></div>')
