"""Pop Type beat recipes. Each takes a Scene and absolute times, and lays itself out on the 1080 x 1080 stage.

orbit       black pill types a phrase, app icons spiral in and orbit it, spin-out exit      ("challenging myself")
stepper     squircle card with a  - N $ +  stepper that counts up and fills blue, glow push  ("$1000")
caret_type  big text typed on the voice behind a thick glowing caret, camera follows, erase  ("For the last few years")
composer    dark AI composer: words light up as spoken, caret walks, dropdown items highlight ("I've been doing...")
segmented   iOS segmented control, the thumb slides to each word, zoom-whip onto the last      ("No audience / No agency")
imessage    blue iMessage bubbles growing out of a blob, words land as spoken, Read receipt   ("Just an obsession with")
carousel    heading + app tile carousel with arrow buttons; a hand cursor clicks through     ("Instagram, X and YouTube")
slam        one huge word at a time, hard swaps; the last word boxes up and shrinks to a dot ("land / my / first / client")
calendar    the dot becomes a date circle, the week bar fills, rows fly in, "?" at the end   ("how long this is going to take")
flash       one-to-three-frame world flips (black <-> white) on word hits
burst       zoom-burst of the last word (radial copies), the final hit                       ("exciting")
endcard     glowing handle typed letter by letter on black                                   ("thekrishray")
"""
import json, random
import pop as P
from pop import esc, uid, tw, sfx

CX, CY = 540, 540


# ------------------------------------------------------------------ orbit
def orbit(s, t, text, icons, t_type=None, cps=18, R=330, out=None, retype=(), size=92, spin=-28):
    """Black pill in the centre types `text` (sparkle as caret); icons spiral in and orbit.
    retype: [(t, new_text), ...] the pill clears and types again. out: spin-out exit time."""
    texts = [text] + [x[1] for x in retype]
    pw = max(tw(x, 31, 600, 0) for x in texts) + 104
    pid = uid("pill")
    star = P.STAR4.format(c="#fff").replace("<svg ", '<svg style="width:19px;height:19px;margin-left:6px;vertical-align:1px" ')
    s.add(f'<div id="{pid}" class="abs" style="left:{CX - pw / 2:.0f}px;top:{CY - 38}px;width:{pw:.0f}px;height:76px;border-radius:38px;background:#050505;'
          f'box-shadow:0 14px 30px rgba(0,0,0,0.22);display:flex;align-items:center;justify-content:center;opacity:0">'
          f'<span id="{pid}-t" style="color:#fff;font-size:31px;font-weight:600;letter-spacing:-0.01em;white-space:nowrap"></span></div>')
    s.j(f'tl.fromTo("#{pid}", {{ opacity: 0, scaleX: 0.4, scaleY: 0.7, filter: "blur(10px)", backgroundColor: "#8aa0bd" }}, '
        f'{{ opacity: 1, scaleX: 1, scaleY: 1, filter: "blur(0px)", backgroundColor: "#050505", duration: 0.45, ease: "expo.out", immediateRender: true }}, T({t}));')
    sfx("whoosh", t - 0.05, 0.3)
    tt = t_type if t_type is not None else t + 0.25
    s.j(f'typ("#{pid}-t", {tt}, {json.dumps(text)}, {cps}, {json.dumps(star)});')
    sfx("type", tt, 0.3, d=round(len(text) / cps + 0.05, 2))
    for (rt, nt) in retype:
        s.j(f'typ("#{pid}-t", {rt}, {json.dumps(nt)}, {cps}, {json.dumps(star)});')
        sfx("type", rt, 0.3, d=round(len(nt) / cps + 0.05, 2))
    rid = uid("ring")
    n = len(icons); arms = []
    for i, ic in enumerate(icons):
        a = -150 + i * 360 / n
        arms.append(f'<div id="{rid}-a{i}" class="abs" style="left:0;top:0;width:0;height:0">'
                    f'<div id="{rid}-i{i}" class="abs" style="left:{-size / 2}px;top:{-size / 2}px;opacity:0">{P.icon(ic, size)}</div></div>')
    s.add(f'<div id="{rid}" class="abs" style="left:{CX}px;top:{CY}px;width:0;height:0">{"".join(arms)}</div>')
    t_in = t + 0.2
    for i in range(n):
        a = -150 + i * 360 / n; ti = t_in + i * 0.07
        s.j(f'tl.set("#{rid}-a{i}", {{ rotation: {a} }}, 0); tl.set("#{rid}-i{i}", {{ x: {R}, rotation: {-a} }}, 0);')
        s.j(f'tl.fromTo("#{rid}-a{i}", {{ rotation: {a + 140} }}, {{ rotation: {a}, duration: 0.9, ease: "power3.out", immediateRender: false }}, T({ti}));')
        s.j(f'tl.fromTo("#{rid}-i{i}", {{ x: {R * 1.75:.0f}, rotation: {-a - 140}, opacity: 0, filter: "blur(14px)", scale: 0.6 }}, '
            f'{{ x: {R}, rotation: {-a}, opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.9, ease: "power3.out", immediateRender: false }}, T({ti}));')
        if i % 3 == 0: sfx("ping", ti + 0.1, 0.16)
    end = out if out is not None else s.t1
    s.j(f'tl.fromTo("#{rid}", {{ rotation: 0 }}, {{ rotation: {spin}, duration: {max(0.2, end - t_in - 0.9):.2f}, ease: "none", immediateRender: false }}, T({t_in + 0.9}));')
    for i in range(n):
        s.j(f'bob("#{rid}-i{i} .ico", {t_in + 0.9 + i * 0.1:.2f}, {end}, 6, 1.4);')
    if out is not None:
        s.j(f'tl.to("#{rid}", {{ rotation: "+=220", scale: 0.25, filter: "blur(12px)", opacity: 0, duration: 0.42, ease: "power3.in" }}, T({out}));')
        s.j(f'tl.to("#{pid}", {{ scaleX: 0.6, opacity: 0, filter: "blur(10px)", duration: 0.3, ease: "power2.in" }}, T({out + 0.1}));')
        sfx("whoosh", out, 0.45)
    return pid, rid


# ------------------------------------------------------------------ stepper
def stepper(s, t, to, frm=0, t_count=None, d_count=1.0, pre="", suf=" $", label=None, t_label=None, lo="$0", hi="$1000",
            t_glow=None, push=1.5, fill_from=None):
    """Squircle card; a  - N $ +  stepper counts frm -> to (green while counting), the bar fills blue,
    the label types in above, then a blue glow blooms and the card pushes in."""
    cid = uid("stp")
    wC, hC = 380, 360
    s.add(f'''<div id="{cid}" class="abs" style="left:{CX - wC / 2}px;top:{CY - hC / 2}px;width:{wC}px;height:{hC}px;border-radius:92px;background:linear-gradient(180deg,#f4f4f5,#e9e9eb);
  box-shadow:0 18px 40px rgba(0,0,0,0.10), inset 0 2px 0 rgba(255,255,255,0.9);opacity:0">
  <div id="{cid}-glow" class="abs" style="inset:-60px;border-radius:150px;box-shadow:0 0 120px 40px rgba(40,130,255,0.45);opacity:0;z-index:-1"></div>
  <div id="{cid}-lbl" class="abs" style="left:0;right:0;top:56px;text-align:center;font-size:30px;font-weight:700;letter-spacing:-0.02em;color:#0b0b0c"></div>
  <div class="abs" style="left:38px;right:38px;top:136px;height:94px;border-radius:24px;background:#a5a7ab;overflow:hidden">
    <div id="{cid}-fill" class="abs" style="left:0;top:0;bottom:0;width:100%;background:#1f83fb;transform-origin:0 50%;transform:scaleX(0)"></div>
    <div class="abs" style="inset:0;display:flex;align-items:center;justify-content:center;gap:12px;color:#fff">
      <span style="font-size:44px;font-weight:300">&minus;</span><span id="{cid}-n" style="font-size:52px;font-weight:700;letter-spacing:-0.03em;color:#b6ff3a">{pre}{frm}{suf}</span><span style="font-size:40px;font-weight:300">+</span>
    </div>
  </div>
  <div class="abs" style="left:44px;top:262px;font-size:24px;color:#8b8d92">{esc(lo)}</div>
  <div class="abs" style="right:44px;top:262px;font-size:24px;color:#8b8d92">{esc(hi)}</div>
</div>''')
    s.j(f'tl.fromTo("#{cid}", {{ opacity: 0, scale: 0.55, filter: "blur(16px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "back.out(1.6)", immediateRender: true }}, T({t}));')
    sfx("bubble", t, 0.3)
    tc = t_count if t_count is not None else t + 0.15
    s.j(f'count("#{cid}-n", {tc}, {d_count}, {frm}, {to}, {{ pre: {json.dumps(pre)}, suf: {json.dumps(suf)}, e: "power1.out" }});')
    f0 = fill_from if fill_from is not None else 0.6
    s.j(f'tl.fromTo("#{cid}-fill", {{ scaleX: {f0} }}, {{ scaleX: 1, duration: {d_count}, ease: "power1.out", immediateRender: false }}, T({tc}));')
    s.j(f'tl.to("#{cid}-n", {{ color: "#ffffff", duration: 0.2 }}, T({tc + d_count}));')
    sfx("count", tc, 0.3, d=d_count)
    sfx("ping", tc + d_count, 0.3)
    if label:
        tl_ = t_label if t_label is not None else tc + d_count
        s.j(f'typ("#{cid}-lbl", {tl_}, {json.dumps(label)}, 22);')
        sfx("type", tl_, 0.25, d=round(len(label) / 22, 2))
    tg = t_glow if t_glow is not None else tc + d_count + 0.1
    s.j(f'tl.to("#{cid}-glow", {{ opacity: 1, duration: 0.6, ease: "power2.out" }}, T({tg}));')
    s.j(f'tl.to("#{cid}", {{ scale: {push}, duration: 0.7, ease: "power3.out" }}, T({tg}));')
    sfx("whoosh", tg - 0.05, 0.3)
    return cid


# ------------------------------------------------------------------ caret typing
def caret_type(s, words, fs=74, y=CY, x0=150, col="rgba(255,236,200,0.62)", caret="#ffc21a", erase=None, view=760, t_caret=None, weight=600):
    """Big text typed on the voice behind a thick glowing caret. words = say(...). The camera follows the caret.
    erase: time the text back-spaces away (fast, blurred)."""
    tid = uid("ct")
    chars = []          # (char, t, x_after)
    full = ""
    for k, (wd, tw_, *_) in enumerate(words):
        nxt = words[k + 1][1] if k + 1 < len(words) else tw_ + 0.45
        seg = wd + (" " if k + 1 < len(words) else "")
        span = max(0.12, min(len(wd) * 0.055, (nxt - tw_) * 0.85))
        for j, ch in enumerate(seg):
            full += ch
            chars.append((ch, round(tw_ + span * j / max(1, len(seg)), 3), P.tw(full, fs, weight)))
    spans = "".join(f'<span id="{tid}-c{i}" style="opacity:0">{esc(ch) if ch != " " else "&nbsp;"}</span>' for i, (ch, _, _) in enumerate(chars))
    ch_h = int(fs * 1.25)
    s.add(f'<div id="{tid}-trk" class="abs" style="left:0;top:0;width:1080px;height:1080px">'
          f'<div class="abs" style="left:{x0}px;top:{y - fs * 0.55:.0f}px;font-size:{fs}px;font-weight:{weight};letter-spacing:-0.022em;color:{col};white-space:nowrap;line-height:1.1">{spans}</div>'
          f'<div id="{tid}-car" class="abs" style="left:{x0 + 4}px;top:{y - ch_h / 2:.0f}px;width:{max(10, fs // 7)}px;height:{ch_h}px;border-radius:4px;background:{caret};'
          f'box-shadow:0 0 18px rgba(255,190,0,0.95), 0 0 50px rgba(255,170,0,0.55);opacity:0"></div></div>')
    tc = t_caret if t_caret is not None else chars[0][1] - 0.3
    s.j(f'tl.fromTo("#{tid}-car", {{ opacity: 0, scaleY: 3.2, scaleX: 2.2, filter: "blur(10px)" }}, {{ opacity: 1, scaleY: 1, scaleX: 1, filter: "blur(0px)", duration: 0.4, ease: "expo.out", immediateRender: true }}, T({tc}));')
    trk = 0
    for i, (ch, t, xa) in enumerate(chars):
        s.j(f'tl.set("#{tid}-c{i}", {{ opacity: 1 }}, T({t})); tl.set("#{tid}-car", {{ x: {xa:.1f} }}, T({t}));')
        need = min(0, view - (x0 + xa))
        if need < trk - 40:
            trk = need
            s.j(f'tl.to("#{tid}-trk", {{ x: {trk:.0f}, duration: 0.35, ease: "power2.out" }}, T({t}));')
    sfx("type", chars[0][1], 0.35, d=round(chars[-1][1] - chars[0][1] + 0.1, 2))
    if erase is not None:
        n = len(chars); d = 0.4
        for i in range(n - 1, -1, -1):
            te = erase + d * (n - 1 - i) / n
            xb = chars[i - 1][2] if i > 0 else 0
            s.j(f'tl.set("#{tid}-c{i}", {{ opacity: 0 }}, T({te:.3f})); tl.set("#{tid}-car", {{ x: {xb:.1f} }}, T({te:.3f}));')
        s.j(f'tl.to("#{tid}-trk", {{ x: 0, filter: "blur(6px)", duration: {d}, ease: "power2.in" }}, T({erase}));')
        sfx("type", erase, 0.25, d=d)
    return tid


# ------------------------------------------------------------------ AI composer
_ICO_IMG = ('<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#cfe0ff" stroke-width="1.6"><rect x="6" y="3" width="15" height="15" rx="2.5"/>'
            '<path d="M3 7v12a2 2 0 0 0 2 2h12"/><circle cx="13.5" cy="9" r="2.2"/><path d="M8 16l3.5-3.5 3 3 2-2 2.5 2.5"/></svg>')
_ICO_MIC = ('<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="#e8e8ea" stroke-width="1.6" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/>'
            '<path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/></svg>')


def composer(s, t, words, x=95, y=410, w=1150, h=350, fs=42, menu=None, t_menu=None, menu_label="Flash", view=860, cam_menu=(-330, -230)):
    """Dark AI composer. words = say(...): the full line shows dim, each word lights blue as it is spoken and fades
    to pale after; a blue caret walks along. menu = [(label, t), ...] opens under the model picker; the highlight
    walks down the items on the voice and the camera moves to it."""
    cid = uid("cmp")
    wg = 430
    xs = []; xcur = 0
    for (wd, _, *_) in words:
        xs.append(xcur); xcur += P.tw(wd, fs, wg, 0) + P.tw(" ", fs, wg, 0)
    spans = "".join(f'<span id="{cid}-w{i}" style="color:#7d8188">{esc(wd)} </span>' for i, (wd, *_) in enumerate(words))
    mx = max(430, w - 550)            # picker/mic/send follow the card width (600 at the default 1150)
    s.add(f'''<div id="{cid}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:78px;background:linear-gradient(180deg,rgba(66,70,78,0.86),rgba(46,49,56,0.86));
  border:1.5px solid rgba(255,255,255,0.08);box-shadow:0 40px 80px rgba(0,0,0,0.45);opacity:0">
  <div id="{cid}-txt" class="abs" style="left:92px;top:86px;font-size:{fs}px;font-weight:{wg};white-space:nowrap;letter-spacing:0">{spans}</div>
  <div id="{cid}-car" class="abs" style="left:90px;top:80px;width:4px;height:{fs + 16}px;border-radius:2px;background:#2f86ff;box-shadow:0 0 10px rgba(47,134,255,0.9)"></div>
  <div class="abs" style="left:96px;top:236px;width:60px;height:60px">
    <svg viewBox="0 0 24 24" width="60" height="60" stroke="#eee" stroke-width="1.3" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg></div>
  <div class="abs" style="left:205px;top:230px;width:196px;height:74px;border-radius:37px;background:rgba(40,100,220,0.6);display:flex;align-items:center;justify-content:center;gap:22px">
    {_ICO_IMG}<span style="width:1.5px;height:30px;background:rgba(255,255,255,0.25)"></span>
    <svg viewBox="0 0 24 24" width="30" height="30" stroke="#dfe8ff" stroke-width="1.8" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></div>
  <div id="{cid}-pick" class="abs" style="left:{mx}px;top:228px;width:206px;height:80px;border-radius:40px;background:rgba(24,26,30,0.8);display:flex;align-items:center;justify-content:center;gap:24px;color:#eee;font-size:25px;font-weight:500">
    {esc(menu_label)}<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="#eee" stroke-width="2" stroke-linecap="round"><path d="M6 9l6 6 6-6"/></svg></div>
  <div class="abs" style="left:{mx + 238}px;top:248px">{_ICO_MIC}</div>
  <div class="abs" style="left:{mx + 330}px;top:236px;width:64px;height:64px;border-radius:50%;background:#1f7cf6;display:flex;align-items:center;justify-content:center">
    <svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M6 11l6-6 6 6"/></svg></div>
</div>''')
    s.j(f'tl.fromTo("#{cid}", {{ opacity: 0, scale: 1.12, filter: "blur(18px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: true }}, T({t}));')
    s.j(f'tl.fromTo("#{cid}-car", {{ opacity: 1 }}, {{ opacity: 0.2, duration: 0.25, yoyo: true, repeat: 1, ease: "steps(1)", immediateRender: false }}, T({t + 0.2}));')
    sfx("whoosh", t - 0.05, 0.3)
    trk = 0
    for i, (wd, tw_, *_) in enumerate(words):
        xe = 92 + xs[i] + P.tw(wd, fs, wg, 0)
        s.j(f'tl.to("#{cid}-w{i}", {{ color: "#3d8bff", duration: 0.12 }}, T({tw_}));')
        s.j(f'tl.to("#{cid}-car", {{ x: {xe - 90 + 2:.0f}, duration: 0.18, ease: "power2.out" }}, T({tw_}));')
        nxt = words[i + 1][1] if i + 1 < len(words) else tw_ + 0.6
        s.j(f'tl.to("#{cid}-w{i}", {{ color: "#cfe1ff", duration: 0.3 }}, T({nxt + 0.25}));')
        need = min(0, view - (x + xe))
        if need < trk - 30:
            trk = need
            s.j(f'tl.to("#{cid}", {{ x: {trk:.0f}, duration: 0.5, ease: "power2.out" }}, T({tw_}));')
        if i % 2 == 0: sfx("tick", tw_, 0.12)
    if menu:
        mid = f"{cid}-m"
        tm = t_menu if t_menu is not None else menu[0][1] - 0.25
        items = "".join(f'<div id="{mid}-{k}" style="height:64px;display:flex;align-items:center;padding:0 24px;font-size:25px;color:#e4e6ea;white-space:nowrap;position:relative;z-index:1">{esc(lb)}</div>'
                        for k, (lb, _) in enumerate(menu))
        mw = max(P.tw(lb, 25, 500, 0) for lb, _ in menu) + 60
        s.add(f'<div id="{mid}" class="abs" style="left:{x + mx + 8}px;top:{y + 322}px;width:{mw:.0f}px;padding:10px 0;border-radius:22px;background:rgba(30,33,40,0.92);'
              f'border:1px solid rgba(255,255,255,0.06);box-shadow:0 20px 40px rgba(0,0,0,0.45);opacity:0;transform-origin:50% 0">'
              f'<div id="{mid}-hl" class="abs" style="left:6px;right:6px;top:10px;height:64px;border-radius:14px;background:rgba(56,84,200,0.6);opacity:0"></div>{items}</div>')
        s.j(f'tl.fromTo("#{mid}", {{ opacity: 0, scaleY: 0.4, filter: "blur(8px)" }}, {{ opacity: 1, scaleY: 1, filter: "blur(0px)", duration: 0.35, ease: "back.out(1.6)", immediateRender: true }}, T({tm}));')
        sfx("pop1", tm, 0.25)
        s.j(f'tl.to("#{mid}", {{ x: {trk}, duration: 0.01 }}, T({tm}));')
        s.cam(tm, 0.8, "power3.inOut", x=cam_menu[0], y=cam_menu[1])
        for k, (lb, tk) in enumerate(menu):
            if k == 0: s.j(f'tl.to("#{mid}-hl", {{ opacity: 1, duration: 0.15 }}, T({tk}));')
            else: s.j(f'tl.to("#{mid}-hl", {{ y: {64 * k}, duration: 0.25, ease: "power3.out" }}, T({tk}));')
            sfx("tick", tk, 0.2)
    return cid


# ------------------------------------------------------------------ segmented control
def segmented(s, t, items, seg_w=270, h=112, zoom_t=None, zoom=1.8, fs=31):
    """iOS segmented control on a dark world; the thumb slides to each item on its word. items = [(label, t), ...].
    zoom_t: the camera whips in onto the last segment."""
    gid = uid("seg")
    n = len(items); wtot = seg_w * n + 16
    x0 = CX - wtot / 2
    labs = "".join(f'<div class="abs" style="left:{8 + k * seg_w}px;top:0;width:{seg_w}px;height:{h}px;display:flex;align-items:center;justify-content:center;'
                   f'font-size:{fs}px;font-weight:500;color:#eef2f8;z-index:2;white-space:nowrap">{esc(lb)}</div>' for k, (lb, _) in enumerate(items))
    s.add(f'<div id="{gid}" class="abs" style="left:{x0:.0f}px;top:{CY - h / 2}px;width:{wtot}px;height:{h}px;border-radius:{h / 2}px;background:rgba(84,104,134,0.42);'
          f'border:1.5px solid rgba(170,190,220,0.32);box-shadow:0 30px 60px rgba(0,0,0,0.4);opacity:0">'
          f'<div id="{gid}-th" class="abs" style="left:8px;top:8px;width:{seg_w}px;height:{h - 16}px;border-radius:{(h - 16) / 2}px;background:rgba(255,255,255,0.17);opacity:0"></div>{labs}</div>')
    s.j(f'tl.fromTo("#{gid}", {{ opacity: 0, scale: 0.92, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: true }}, T({t}));')
    sfx("whoosh", t - 0.05, 0.25)
    for k, (lb, tk) in enumerate(items):
        if k == 0:
            s.j(f'tl.fromTo("#{gid}-th", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: true }}, T({tk}));')
        else:
            s.j(f'tl.to("#{gid}-th", {{ x: {k * seg_w}, duration: 0.36, ease: "power3.inOut" }}, T({tk}));')
            s.j(f'tl.to("#{gid}-th", {{ scaleX: 1.18, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.inOut" }}, T({tk}));')
        sfx("click", tk, 0.3); sfx("swish", tk + 0.02, 0.15)
    if zoom_t is not None:
        lastc = x0 + 8 + (n - 1) * seg_w + seg_w / 2
        s.j(f'tl.to("#cam", {{ scale: {zoom}, x: {(CX - lastc) * zoom:.0f}, duration: 0.42, ease: "power3.inOut" }}, T({zoom_t}));')
        s.j(f'tl.to("#{s.name}-mb feGaussianBlur", {{ attr: {{ stdDeviation: "30 0" }}, duration: 0.2, yoyo: true, repeat: 1, ease: "power2.in" }}, T({zoom_t}));')
        sfx("whoosh", zoom_t, 0.4)
    return gid


# ------------------------------------------------------------------ iMessage
def imessage(s, t, bubbles, fs=40, receipt="Read 3:15 PM", gap=30, cy=CY, from_blob=True):
    """Blue iMessage bubbles. bubbles = [say(...), say(...)]: each bubble appears at its first word, its words land as
    spoken; older bubbles move up. The first bubble grows out of a blob (pairs with an iris exit before it)."""
    bh = int(fs * 2.3)
    ws = [P.tw(" ".join(w[0] for w in b), fs, 500, 0) + fs * 1.9 for b in bubbles]
    right = CX + max(ws) / 2
    nb = len(bubbles)
    tail = ('<svg class="abs" viewBox="0 0 20 20" width="34" height="34" style="right:-11px;bottom:-4px"><path d="M0 0C2 12 10 18 20 20C10 20 2 18 0 12Z" fill="#1a84f6"/></svg>')
    ids = []
    for k, b in enumerate(bubbles):
        bid = uid("bub"); ids.append(bid)
        wspans = "".join(f'<span id="{bid}-w{i}" style="display:inline-block;opacity:0">{esc(w[0])}</span>' + ("&nbsp;" if i + 1 < len(b) else "") for i, w in enumerate(b))
        yk = cy - bh / 2
        s.add(f'<div id="{bid}" class="abs" style="left:{right - ws[k]:.0f}px;top:{yk:.0f}px;width:{ws[k]:.0f}px;height:{bh}px;border-radius:{bh / 2}px;background:#1a84f6;'
              f'color:#fff;font-size:{fs}px;font-weight:500;display:flex;align-items:center;justify-content:center;white-space:nowrap;opacity:0;transform-origin:100% 50%">'
              f'{tail}<span style="position:relative">{wspans}</span></div>')
        tb = b[0][1] - 0.12
        if k == 0 and from_blob:
            s.j(f'tl.fromTo("#{bid}", {{ opacity: 0.7, scaleX: 0.5, scaleY: 1.9, filter: "blur(14px)", transformOrigin: "50% 50%" }}, '
                f'{{ opacity: 1, scaleX: 1, scaleY: 1, filter: "blur(0px)", duration: 0.5, ease: "back.out(1.3)", immediateRender: false }}, T({tb}));')
        else:
            s.j(f'tl.fromTo("#{bid}", {{ opacity: 0, y: 70, scale: 0.85, filter: "blur(12px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: true }}, T({tb}));')
            for j in range(k):
                s.j(f'tl.to("#{ids[j]}", {{ y: {-(bh + gap) * (k - j)}, duration: 0.45, ease: "power3.out" }}, T({tb}));')
        sfx("bubble", tb, 0.35)
        for i, w in enumerate(b):
            s.j(f'tl.fromTo("#{bid}-w{i}", {{ opacity: 0, y: 14, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "power3.out", immediateRender: true }}, T({w[1]}));')
    rid = uid("rcpt")
    s.add(f'<div id="{rid}" class="abs" style="left:{right - 300:.0f}px;width:296px;top:{cy + bh / 2 + 10:.0f}px;text-align:right;font-size:22px;color:#9a9aa0;opacity:0">{esc(receipt)}</div>')
    for k, b in enumerate(bubbles):
        tr = b[-1][1] + 0.35
        s.j(f'tl.fromTo("#{rid}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, immediateRender: false }}, T({tr}));')
        if k + 1 < nb:
            s.j(f'tl.to("#{rid}", {{ opacity: 0, duration: 0.15 }}, T({bubbles[k + 1][0][1] - 0.2}));')
    return ids


# ------------------------------------------------------------------ carousel
def carousel(s, t, tiles, y=600, size=196, cursor=True):
    """App tile carousel with blue arrow buttons. tiles = [(icon, t_show), ...]; the first shows at t (rising out of
    blur), each next one slides in from the right on a cursor click at its time."""
    cid = uid("car")
    s.add(f'<div id="{cid}" class="abs" style="left:{CX - size / 2}px;top:{y - size / 2}px;width:{size}px;height:{size}px;border-radius:52px;'
          f'background:linear-gradient(180deg,#ffffff,#f4f4f6);box-shadow:0 22px 44px rgba(30,60,110,0.16), inset 0 2px 0 #fff;opacity:0;overflow:hidden"></div>')
    inner = []
    for k, (ic, tk) in enumerate(tiles):
        inner.append(f'<div id="{cid}-{k}" class="abs" style="left:{CX - 60}px;top:{y - 60}px;opacity:0">{P.icon(ic, 120)}</div>')
    s.add(*inner)
    arrow = lambda d: (f'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
                       f'<path d="{"M15 6l-6 6 6 6" if d < 0 else "M9 6l6 6-6 6"}"/></svg>')
    ax = size / 2 + 74
    for d in (-1, 1):
        s.add(f'<div id="{cid}-ar{d + 1}" class="abs" style="left:{CX + d * ax - 22:.0f}px;top:{y - 22}px;width:44px;height:44px;border-radius:50%;background:#3a7ef5;'
              f'display:flex;align-items:center;justify-content:center;box-shadow:0 6px 12px rgba(40,100,220,0.3);opacity:0">{arrow(d)}</div>')
    s.j(f'tl.fromTo("#{cid}", {{ opacity: 0, y: 120, scale: 0.8, filter: "blur(16px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.55, ease: "expo.out", immediateRender: true }}, T({t}));')
    s.j(f'pop("#{cid}-ar0, #{cid}-ar2", {t + 0.2}, {{ s: 0.2 }});')
    sfx("whoosh", t, 0.3)
    for k, (ic, tk) in enumerate(tiles):
        if k == 0:
            s.j(f'tl.fromTo("#{cid}-{k}", {{ opacity: 0, scale: 0.5, filter: "blur(10px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "back.out(1.8)", immediateRender: true }}, T({tk}));')
            sfx("pop2", tk, 0.3)
        else:
            s.j(f'tl.to("#{cid}-{k - 1}", {{ x: -110, opacity: 0, filter: "blur(10px)", duration: 0.28, ease: "power2.in" }}, T({tk}));')
            s.j(f'tl.fromTo("#{cid}-{k}", {{ x: 110, opacity: 0, filter: "blur(10px)" }}, {{ x: 0, opacity: 1, filter: "blur(0px)", duration: 0.4, ease: "expo.out", immediateRender: true }}, T({tk + 0.1}));')
            s.j(f'tl.to("#{cid}", {{ scale: 0.94, duration: 0.1, yoyo: true, repeat: 1, ease: "power1.inOut" }}, T({tk}));')
            if cursor: s.click(tk - 0.02, 0.45)
            sfx("swish", tk + 0.02, 0.2)
    if cursor and len(tiles) > 1:
        s.cursor(tiles[1][1] - 0.6, CX + ax - 4, y + 6)
    return cid


# ------------------------------------------------------------------ slam words -> dot
def slam(s, words, fs=104, weight=700, col=P.INK, y=CY, box_t=None, dot_t=None, box_col="#b9b6fb", dot_col=P.INDIGO, dot=56):
    """One huge word at a time, hard swaps on the voice (words = say(...)). If box_t is set, a lilac box grows behind
    the last word, the word dims, and the box shrinks into a dot at dot_t (hand the dot to calendar())."""
    ids = []
    for k, (wd, tk, *_) in enumerate(words):
        wid = uid("sl"); ids.append(wid)
        s.add(f'<div id="{wid}" class="abs" style="left:0;width:1080px;top:{y - fs * 0.6:.0f}px;text-align:center;font-size:{fs}px;font-weight:{weight};letter-spacing:-0.03em;color:{col};line-height:1.2;opacity:0">{esc(wd)}</div>')
        s.j(f'tl.fromTo("#{wid}", {{ opacity: 0, scale: 1.3, filter: "blur(10px)", y: {random.Random(k).uniform(-20, 20):.0f} }}, '
            f'{{ opacity: 1, scale: 1, filter: "blur(0px)", y: 0, duration: 0.22, ease: "power4.out", immediateRender: true }}, T({tk}));')
        if k + 1 < len(words): s.j(f'tl.set("#{wid}", {{ opacity: 0 }}, T({words[k + 1][1]}));')
        sfx("thump", tk, 0.5); sfx("pop3", tk, 0.2)
    if box_t is not None:
        last = words[-1][0]; bw = P.tw(last, fs, weight) + 70; bh = fs * 1.35
        bid = uid("box")
        s.add(f'<div id="{bid}" class="abs" style="left:{CX - bw / 2:.0f}px;top:{y - bh / 2:.0f}px;width:{bw:.0f}px;height:{bh:.0f}px;border-radius:34px;background:{box_col};opacity:0;z-index:-1"></div>')
        s.html.insert(0, s.html.pop())    # the box sits behind the words
        s.j(f'tl.fromTo("#{bid}", {{ opacity: 0, scale: 1.25, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.35, ease: "expo.out", immediateRender: true }}, T({box_t}));')
        s.j(f'tl.to("#{ids[-1]}", {{ color: "#5d5a9e", filter: "blur(2px)", duration: 0.3 }}, T({box_t}));')
        dt = dot_t if dot_t is not None else box_t + 0.45
        s.j(f'tl.to("#{ids[-1]}", {{ opacity: 0, scale: 0.4, filter: "blur(8px)", duration: 0.28, ease: "power3.in" }}, T({dt - 0.3}));')
        did = uid("dot")
        s.add(f'<div id="{did}" class="abs" style="left:{CX - dot / 2}px;top:{y - dot / 2}px;width:{dot}px;height:{dot}px;border-radius:50%;background:{dot_col};opacity:0"></div>')
        s.j(f'tl.to("#{bid}", {{ scaleX: {dot / bw:.3f}, scaleY: {dot / bh:.3f}, backgroundColor: "{dot_col}", opacity: 0.0, duration: 0.3, ease: "power3.inOut" }}, T({dt - 0.3}));')
        s.j(f'tl.fromTo("#{did}", {{ opacity: 0, scaleX: {bw / dot * 0.5:.2f}, scaleY: {bh / dot * 0.5:.2f} }}, {{ opacity: 1, scaleX: 1, scaleY: 1, duration: 0.3, ease: "power3.inOut", immediateRender: false }}, T({dt - 0.3}));')
        sfx("swish", dt - 0.3, 0.3)
    return ids


# ------------------------------------------------------------------ calendar strip
def calendar(s, t, start=15, q_t=None, row_y=CY + 30, x0=360, step=165, n_row=7, pan_to=None, dot=56, col=P.INDIGO, out=None):
    """A dot becomes the date circle `start`; the week bar fills to the right, the rows above and below fly in,
    the camera pans along, and a "?" circle closes the row at q_t."""
    cid = uid("cal")
    D = 150
    s.add(f'<div id="{cid}-bar" class="abs" style="left:{x0}px;top:{row_y - D / 2 + 6}px;width:{step * n_row + 200}px;height:{D - 12}px;border-radius:0 {D}px {D}px 0;'
          f'background:linear-gradient(90deg,#ebe9fe,#efedff);transform-origin:0 50%;transform:scaleX(0)"></div>')
    nums = []
    for k in range(1, n_row):
        nums.append(f'<div id="{cid}-r{k}" class="abs" style="left:{x0 + k * step - 60}px;width:120px;top:{row_y - 34}px;text-align:center;font-size:56px;font-weight:450;color:#7f62f5;opacity:0">{start + k}</div>')
    for r, dy in ((-1, -250), (1, 250)):
        for k in range(0, n_row + 1):
            v = start + r * 8 + k
            if v < 1 or v > 31: continue
            nums.append(f'<div id="{cid}-g{r + 1}-{k}" class="abs" style="left:{x0 + k * step - 60}px;width:120px;top:{row_y + dy - 34}px;text-align:center;font-size:56px;font-weight:450;color:#111;opacity:0">{v}</div>')
    s.add(*nums)
    s.add(f'<div id="{cid}-c" class="abs" style="left:{x0 - D / 2}px;top:{row_y - D / 2}px;width:{D}px;height:{D}px;border-radius:50%;background:{col};'
          f'display:flex;align-items:center;justify-content:center;color:#fff;font-size:56px;font-weight:500;transform:scale({dot / D:.3f})"><span id="{cid}-cn" style="opacity:0">{start}</span></div>')
    s.j(f'tl.fromTo("#{cid}-c", {{ scale: {dot / D:.3f} }}, {{ scale: 1, duration: 0.45, ease: "back.out(1.5)", immediateRender: true }}, T({t + 0.1}));')
    s.j(f'tl.fromTo("#{cid}-cn", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)", immediateRender: true }}, T({t + 0.2}));')
    sfx("pop1", t + 0.1, 0.35)
    tb = t + 0.4
    s.j(f'tl.to("#{cid}-bar", {{ scaleX: 1, duration: 1.4, ease: "power2.out" }}, T({tb}));')
    for k in range(1, n_row):
        tk = tb + 0.1 * k
        s.j(f'tl.fromTo("#{cid}-r{k}", {{ opacity: 0, x: 40, filter: "blur(8px)" }}, {{ opacity: 1, x: 0, filter: "blur(0px)", duration: 0.35, ease: "expo.out", immediateRender: true }}, T({tk:.2f}));')
        sfx("tick", tk, 0.18)
    rr = random.Random(5)
    for r in (0, 2):
        for k in range(0, n_row + 1):
            tk = tb + 0.35 + 0.05 * k + (0.08 if r else 0)
            s.j(f'tl.fromTo("#{cid}-g{r}-{k}", {{ opacity: 0, y: {rr.uniform(-40, 40):.0f}, rotation: {rr.uniform(-10, 10):.0f}, filter: "blur(10px)" }}, '
                f'{{ opacity: 1, y: 0, rotation: 0, filter: "blur(0px)", duration: 0.5, ease: "back.out(1.4)", immediateRender: true }}, T({tk:.2f}));')
    sfx("swish", tb + 0.35, 0.3)
    pt = pan_to if pan_to is not None else -(step * (n_row - 3))
    s.j(f'tl.to("#cam", {{ x: {pt}, duration: {max(0.6, (q_t or tb + 2) - tb):.2f}, ease: "power1.inOut" }}, T({tb + 0.3:.2f}));')
    if q_t is not None:
        qx = x0 + n_row * step
        s.add(f'<div id="{cid}-q" class="abs" style="left:{qx - D / 2}px;top:{row_y - D / 2}px;width:{D}px;height:{D}px;border-radius:50%;background:{col};display:flex;align-items:center;justify-content:center;'
              f'color:#fff;font-size:68px;font-weight:700;opacity:0">?</div>')
        s.j(f'pop("#{cid}-q", {q_t}, {{ s: 0.3 }});')
        sfx("ping", q_t, 0.3); sfx("pop2", q_t, 0.3)
    if out is not None:
        s.j(f'tl.to("#cam", {{ opacity: 0.25, filter: "blur(10px)", x: "-=160", duration: 0.45, ease: "power2.in" }}, T({out}));')
    return cid


# ------------------------------------------------------------------ world flash
def flash(s, t, d=0.05, to="white", text=(), text_col=P.INK):
    """Flip the world for d seconds (1 frame at 0.017, 3 frames at 0.05). text = word ids whose colour flips too."""
    bg = {"white": "#fcfcfc", "black": "#000000"}[to]
    s.j(f'tl.set("#bg", {{ background: "{bg}" }}, T({t})); tl.set("#bg", {{ clearProps: "background" }}, T({t + d}));')
    for w in text:
        s.j(f'tl.set("#{w}i", {{ color: "{text_col}" }}, T({t})); tl.set("#{w}i", {{ color: "{P.COLS.get(w, "#fff")}" }}, T({t + d}));')
    sfx("tick", t, 0.25)


# ------------------------------------------------------------------ burst
def burst(s, text, t, fs=110, col=P.CYAN, y=CY, n=9, weight=700):
    """Zoom-burst on a word: radial copies fly out of it, the word blows past the camera."""
    bid = uid("bst")
    for i in range(n):
        s.add(f'<div id="{bid}-{i}" class="abs" style="left:0;width:1080px;top:{y - fs * 0.6:.0f}px;text-align:center;font-size:{fs}px;font-weight:{weight};letter-spacing:-0.03em;color:{col};opacity:0">{esc(text)}</div>')
        s.j(f'tl.fromTo("#{bid}-{i}", {{ opacity: {0.75 - i * 0.06:.2f}, scale: 1, filter: "blur(1px)" }}, {{ opacity: 0, scale: {1.5 + i * 0.55:.2f}, filter: "blur({4 + i * 2}px)", duration: {0.45 + i * 0.03:.2f}, ease: "power2.out", immediateRender: false }}, T({t + i * 0.012:.3f}));')
    s.add(f'<div id="{bid}-fl" class="abs" style="left:-500px;top:-500px;width:2080px;height:2080px;background:radial-gradient(circle at 50% 50%, {col}55 0%, transparent 45%);opacity:0"></div>')
    s.j(f'tl.fromTo("#{bid}-fl", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.5, ease: "power2.out", immediateRender: false }}, T({t}));')
    sfx("riser", t - 1.05, 0.35); sfx("boom", t, 0.55); sfx("whoosh_big", t, 0.4)
    return bid


# ------------------------------------------------------------------ end card
def endcard(s, t, handle, fs=60, glow="rgba(255,255,255,0.9)"):
    """Glowing handle typed letter by letter on black, letters swinging in.
    The glow is a blurred copy of the handle behind it (no text-shadow / per-letter filters: those render dark)."""
    eid = uid("end")
    letters = "".join(f'<span class="ch" id="{eid}-{i}" style="display:inline-block;opacity:0">{esc(c)}</span>' for i, c in enumerate(handle))
    box = f'left:0;width:1080px;top:{CY - fs * 0.6:.0f}px;text-align:center;font-size:{fs}px;font-weight:700;letter-spacing:-0.02em;white-space:nowrap'
    s.add(f'<div id="{eid}-g" class="abs" style="{box};color:#fff;filter:blur(16px);opacity:0">{esc(handle)}</div>'
          f'<div id="{eid}-g2" class="abs" style="{box};color:#fff;filter:blur(5px);opacity:0">{esc(handle)}</div>'
          f'<div id="{eid}" class="abs" style="{box};color:#fff">{letters}</div>')
    n = len(handle); dt = 0.05 * n
    s.j(f'tl.fromTo("#{eid} .ch", {{ opacity: 0, scaleX: 0.15, scaleY: 1.5, rotation: 16, y: 16 }}, {{ opacity: 1, scaleX: 1, scaleY: 1, rotation: 0, y: 0, duration: 0.36, ease: "back.out(2)", stagger: 0.05, immediateRender: true }}, T({t}));')
    s.j(f'tl.fromTo("#{eid}-g", {{ opacity: 0, clipPath: "inset(0 100% 0 0)" }}, {{ opacity: 1, clipPath: "inset(0 0% 0 0)", duration: {dt + 0.3:.2f}, ease: "power1.inOut", immediateRender: true }}, T({t}));')
    s.j(f'tl.fromTo("#{eid}-g2", {{ opacity: 0, clipPath: "inset(0 100% 0 0)" }}, {{ opacity: 0.7, clipPath: "inset(0 0% 0 0)", duration: {dt + 0.3:.2f}, ease: "power1.inOut", immediateRender: true }}, T({t}));')
    s.j(f'tl.fromTo("#{eid}, #{eid}-g, #{eid}-g2", {{ rotation: -4, scale: 0.94 }}, {{ rotation: 0, scale: 1.04, duration: {max(0.5, s.t1 - t):.2f}, ease: "power1.out", immediateRender: true }}, T({t}));')
    sfx("shimmer", t, 0.35); sfx("type", t, 0.2, d=round(n * 0.05, 2))
    return eid
