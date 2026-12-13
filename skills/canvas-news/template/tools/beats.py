"""Canvas News beat recipes. Each fills a selection panel (cn.panel) or a scene.

  appcard   dark app card: logo + name, a URL typing into an input, a blue button clicked, 2-4 result cards that light up
  browser   macOS Safari window: URL pill, a page (your screenshot/recording, or built HTML), optional scroll and tab pile-up
  media     a screen recording / clip / image filling the panel, with an optional label chip
  plan      "Remake plan"-style list: a title, a two-colour split bar, rows sliding in with coloured borders
  prize     a big number counting up, a label, a button clicked into a blue "done" state (the "Copied" bar)
  shots     a header + a grid of thumbnails filling one by one with green % chips (the "11 shots" grid)
  endcard   (scene) navy CTA card: node graph, heading on an orange bar, product card, cursor click, confetti

All times are absolute seconds. Panel-local coordinates: (0, 0) = the panel's top-left.
"""
import cn as N
from cn import esc, uid, sfx

FILL = {"orange": "#f2873a", "violet": "#9b6bff", "slate": "#8fa0bd", "green": "#22c55e", "magenta": "#e04fd6", "blue": "#3d8bfd", "cyan": "#22b8e6"}


def _vid(i, src, t0, dur, st, mstart=0):
    return (f'<video id="{i}" class="clip" src="{src}" data-start="{t0}" data-duration="{round(dur, 3)}" data-media-start="{mstart}" '
            f'data-track-index="20" muted playsinline style="{st}"></video>')


def _media_el(p, mid, src, t_on, st):
    """Image or video element (video if the file is .mp4/.webm/.mov). Video clip times are scene-local."""
    if src.lower().endswith((".mp4", ".webm", ".mov")):
        return _vid(mid, src, p.s.T(t_on), p.s.t1 - t_on, st)
    return f'<img id="{mid}" src="{src}" alt="" style="{st}">'


# ---------------------------------------------------------------------------------------------- app card
def appcard(p, name, url, button="Break down", logo=None, t_type=None, t_click=None, results=(), heading=None, cps=26):
    """results = [dict(label="Filmed", icon="▶", sub1="99% sure", sub2="Original ad · shot 3", media="assets/..", color="orange", t=14.2), ...]
    Each card appears dim at t_click + 0.3 and lights up (glow border, full opacity) at its own t."""
    w = p.w; pid = p.id
    t_type = t_type if t_type is not None else p.t + 0.6
    lg = f'<img src="{logo}" alt="" style="width:46px;height:46px;border-radius:11px;object-fit:cover">' if logo else \
        '<div style="width:46px;height:46px;border-radius:11px;background:linear-gradient(135deg,#7b5cff,#5a3fe0)"></div>'
    p.add(f'<div class="abs ui" style="left:34px;top:34px;display:flex;align-items:center;gap:16px;font-size:40px;font-weight:800;letter-spacing:-0.02em">{lg}<span>{esc(name)}<span style="color:#7b5cff">.</span></span></div>')
    iw = w - 68
    p.add(f'<div class="abs ui" style="left:34px;top:112px;width:{iw}px;height:86px;border-radius:18px;background:#191a20;border:2px solid #2a2b33">'
          f'<div id="{pid}-url" class="abs mono ellip" style="left:26px;top:22px;width:{iw - 290}px;font-size:31px;color:#e8e8ec"></div>'
          f'<div id="{pid}-btn" class="abs" style="right:12px;top:11px;height:60px;padding:0 26px;border-radius:14px;background:#1d8cf8;font-size:29px;font-weight:800;line-height:60px">{esc(button)}</div></div>')
    p.tl(f'typeText("#{pid}-url", {esc_js(url)}, {t_type}, {cps});')
    sfx("type", t_type, 0.22, len(url) / cps)
    if t_click is not None:
        p.cursor_to(t_click - 0.45, w - 110, 155, 0.4, click=True)
        p.tl(f'tl.to("#{pid}-btn", {{ scale: 0.94, duration: 0.08, yoyo: true, repeat: 1 }}, T({t_click}));')
    if heading:
        p.add(f'<div id="{pid}-hd" class="abs ui" style="left:34px;top:228px;font-size:34px;font-weight:800;opacity:0">{heading}</div>')
        p.tl(f'tl.fromTo("#{pid}-hd", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.3, immediateRender: false }}, T({(t_click or t_type) + 0.25}));')
    n = len(results)
    if n:
        gap = 18; cw = (iw - gap * (n - 1)) / n; top = 290 if heading else 250; ch = p.h - top - 80
        mh = ch - 175
        for i, r in enumerate(results):
            col = FILL.get(r.get("color", "slate"), r.get("color"))
            rid = f"{pid}-r{i}"
            med = "" if mh < 90 else (_media_el(p, f"{rid}-m", r["media"], (t_click or p.t) + 0.3, f"width:100%;height:{mh}px;object-fit:cover;border-radius:10px;display:block") if r.get("media") else
                f'<div style="width:100%;height:{mh}px;border-radius:10px;background:#22232b;display:flex;align-items:center;justify-content:center;font-size:{int(min(cw, mh) * 0.42)}px;color:#cfd2dc;font-weight:800">{r.get("emoji", "")}</div>')
            p.add(f'<div id="{rid}" class="abs ui" style="left:{34 + i * (cw + gap):.0f}px;top:{top}px;width:{cw:.0f}px;height:{ch}px;border-radius:14px;border:3px solid {col};'
                  f'padding:14px;box-sizing:border-box;background:#121318;opacity:0">{med}'
                  f'<div style="margin-top:{16 if med else 4}px;font-size:36px;font-weight:800;letter-spacing:-0.02em">{r.get("icon", "")} {esc(r["label"])}</div>'
                  f'<div style="margin-top:8px;font-size:23px;color:#9a9aa6;font-weight:600">{esc(r.get("sub1", ""))}</div>'
                  f'<div style="margin-top:2px;font-size:23px;color:#9a9aa6;font-weight:600">{esc(r.get("sub2", ""))}</div></div>')
            t_in = (t_click or p.t) + 0.3 + i * 0.12
            p.tl(f'tl.fromTo("#{rid}", {{ opacity: 0, y: 24 }}, {{ opacity: 0.38, y: 0, duration: 0.35, ease: "power2.out", immediateRender: false }}, T({t_in}));')
            tl_ = max(r["t"], t_in + 0.36)
            p.tl(f'tl.to("#{rid}", {{ opacity: 1, boxShadow: "0 0 34px {col}88", duration: 0.25 }}, T({tl_}));')
            sfx("tick", tl_, 0.3)


def esc_js(s):
    import json
    return json.dumps(s)


# ---------------------------------------------------------------------------------------------- browser
def browser(p, url, page=None, img=None, scroll=None, tabs=None, page_h=None):
    """Safari window. page = HTML string for the page body (built), or img = a screenshot (full width).
    scroll = (t0, t1, dy) scrolls the page up by dy px. tabs = (n, t0, t1, label) piles n tabs into the tab bar."""
    w, h = p.w, p.h; pid = p.id; bar = 92
    icons = ('<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#666" stroke-width="2"><rect x="3" y="4" width="18" height="16" rx="3"/><path d="M9 4v16"/></svg>'
             '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#666" stroke-width="2.4"><path d="M15 5l-7 7 7 7"/></svg>')
    p.add(f'<div class="abs" style="left:0;top:0;width:{w}px;height:{bar}px;background:#f6f6f6;border-bottom:1px solid #ddd">'
          f'<div class="abs" style="left:22px;top:34px;display:flex;gap:10px"><i style="width:18px;height:18px;border-radius:50%;background:#ff5f57;display:block"></i>'
          f'<i style="width:18px;height:18px;border-radius:50%;background:#febc2e;display:block"></i><i style="width:18px;height:18px;border-radius:50%;background:#28c840;display:block"></i></div>'
          f'<div class="abs" style="left:110px;top:30px;display:flex;gap:18px;align-items:center">{icons}</div>'
          f'<div class="abs ellip" style="left:220px;top:20px;width:{w - 380}px;height:54px;border-radius:14px;background:#fff;border:1px solid #e2e2e2;'
          f'font-size:27px;line-height:54px;text-align:center;color:#222;font-weight:600">&#128274; {esc(url)}</div>'
          f'<div class="abs" style="right:24px;top:30px;display:flex;gap:20px;color:#777;font-size:30px;line-height:30px">&#8679; + &#10697;</div></div>')
    top = bar
    if tabs:
        n, t0, t1, lab = tabs; th = 52; top = bar + th
        p.add(f'<div class="abs" style="left:0;top:{bar}px;width:{w}px;height:{th}px;background:#ececec;overflow:hidden;border-bottom:1px solid #ddd"><div id="{pid}-tabs" class="abs" style="left:0;top:6px;display:flex;gap:2px">'
              + "".join(f'<div id="{pid}-t{i}" style="flex:none;width:{max(40, (w - 20) / n):.0f}px;height:40px;border-radius:9px 9px 0 0;background:{"#fff" if i == 0 else "#f8f8f8"};'
                        f'font-size:20px;line-height:40px;padding:0 10px;overflow:hidden;white-space:nowrap;color:#444;opacity:{1 if i == 0 else 0}">{esc(lab if i == 0 else "New Tab")}</div>' for i in range(n))
              + '</div></div>')
        for i in range(1, n):
            ti = t0 + (t1 - t0) * (i - 1) / max(1, n - 2)
            p.tl(f'tl.fromTo("#{pid}-t{i}", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.12, immediateRender: false }}, T({ti:.3f}));')
            if i % 3 == 1: sfx("tick", ti, 0.18)
    body = page if page else (f'<img src="{img}" alt="" style="width:100%;display:block">' if img else "")
    p.add(f'<div class="abs" style="left:0;top:{top}px;width:{w}px;height:{h - top}px;overflow:hidden;background:#fff"><div id="{pid}-pg" class="abs" style="left:0;top:0;width:{w}px">{body}</div></div>')
    if scroll:
        t0, t1, dy = scroll
        p.tl(f'tl.to("#{pid}-pg", {{ y: {-dy}, duration: {t1 - t0}, ease: "power2.inOut" }}, T({t0}));')


def event_page(brand_logo, brand_bg, title, meta, hero, button, w=864):
    """A built event/product landing page for browser(page=...)."""
    return (f'<div style="height:96px;background:{brand_bg};display:flex;align-items:center;padding:0 34px"><img src="{brand_logo}" alt="" style="height:40px"></div>'
            f'<div style="padding:34px 34px 0 34px;font-family:IT,sans-serif">'
            f'<div style="font-size:24px;font-weight:700;color:{brand_bg};letter-spacing:0.04em;text-transform:uppercase">{esc(meta)}</div>'
            f'<div style="margin-top:12px;font-size:58px;line-height:1.02;font-weight:800;color:#111;letter-spacing:-0.025em">{esc(title)}</div>'
            f'<div style="margin-top:26px;display:inline-block;padding:16px 34px;border-radius:40px;background:{brand_bg};color:#fff;font-size:28px;font-weight:800">{esc(button)}</div></div>'
            f'<img src="{hero}" alt="" style="margin-top:30px;width:100%;height:520px;object-fit:cover;display:block">')


# ---------------------------------------------------------------------------------------------- media
def media(p, src, kb=(1.0, 1.08), chip=None, chip_t=None, label=None):
    """A clip / screen recording / image filling the panel with a slow push (kb). chip = small label pill (top-left)."""
    mid = f"{p.id}-m"
    p.add(f'<div class="abs" style="inset:0;overflow:hidden">{_media_el(p, mid, src, p.t, "position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover")}</div>')
    p.tl(f'tl.fromTo("#{mid}", {{ scale: {kb[0]} }}, {{ scale: {kb[1]}, duration: {round(p.s.t1 - p.t, 3)}, ease: "none", immediateRender: true }}, T({p.t}));')
    if chip:
        p.add(f'<div id="{p.id}-chip" class="abs ui" style="left:24px;top:24px;padding:10px 20px;border-radius:12px;background:rgba(10,10,14,.78);font-size:28px;font-weight:800;opacity:0">{chip}</div>')
        p.tl(f'tl.fromTo("#{p.id}-chip", {{ opacity: 0, y: -10 }}, {{ opacity: 1, y: 0, duration: 0.3, immediateRender: false }}, T({chip_t or p.t + 0.6}));')
        sfx("tick", chip_t or p.t + 0.6, 0.25)


# ---------------------------------------------------------------------------------------------- plan
def plan(p, title, bar=None, bar_t=None, rows=()):
    """bar = (left_label, left_color, right_label, right_color, split 0-1). rows = [dict(tag="Film", icon="▣", color="orange",
    text="8.2 s screen recording", sub="real material you supply", thumb=None, t=27.8), ...]"""
    pid = p.id; w = p.w
    p.add(f'<div class="abs ui" style="left:34px;top:30px;font-size:42px;font-weight:800;letter-spacing:-0.02em">{esc(title)}</div>')
    y = 100
    if bar:
        l, lc, r, rc, sp = bar; bw = w - 68
        lc, rc = FILL.get(lc, lc), FILL.get(rc, rc)
        p.add(f'<div id="{pid}-bar" class="abs ui" style="left:34px;top:{y}px;width:{bw}px;height:44px;border-radius:10px;overflow:hidden;background:#1b1c22;transform-origin:0 50%;transform:scaleX(0)">'
              f'<div class="abs" style="left:0;top:0;width:{bw * sp:.0f}px;height:44px;background:linear-gradient(90deg,{lc},#7fd3ff)"></div>'
              f'<div class="abs" style="left:{bw * sp:.0f}px;top:0;width:{bw * (1 - sp):.0f}px;height:44px;background:linear-gradient(90deg,#6c5cff,{rc})"></div>'
              f'<div class="abs" style="left:16px;top:0;line-height:44px;font-size:24px;font-weight:800;color:#06202c">{esc(l)}</div>'
              f'<div class="abs" style="right:16px;top:0;line-height:44px;font-size:24px;font-weight:800">{esc(r)}</div></div>')
        p.tl(f'tl.to("#{pid}-bar", {{ scaleX: 1, duration: 0.55, ease: "power3.out" }}, T({bar_t or p.t + 0.4}));')
        y += 70
    rh = 118
    for i, r in enumerate(rows):
        col = FILL.get(r.get("color", "slate"), r.get("color"))
        rid = f"{pid}-row{i}"
        th = f'<img src="{r["thumb"]}" alt="" style="width:64px;height:64px;border-radius:8px;object-fit:cover">' if r.get("thumb") else \
            (f'<div style="width:64px;height:64px;border-radius:8px;background:#26272f;display:flex;align-items:center;justify-content:center;font-size:30px">{r["emoji"]}</div>' if r.get("emoji") else "")
        p.add(f'<div id="{rid}" class="abs ui" style="left:34px;top:{y + i * (rh + 16)}px;width:{w - 68}px;height:{rh}px;border-radius:14px;border:3px solid {col};'
              f'background:#14151a;display:flex;align-items:center;gap:22px;padding:0 24px;box-sizing:border-box;opacity:0">'
              f'<div style="width:150px;font-size:30px;font-weight:800">{r.get("icon", "")} {esc(r["tag"])}</div>{th}'
              f'<div><div style="font-size:32px;font-weight:800;letter-spacing:-0.01em">{esc(r["text"])}</div><div style="font-size:22px;color:#8f8f9a;font-weight:600;margin-top:4px">{esc(r.get("sub", ""))}</div></div></div>')
        p.tl(f'tl.fromTo("#{rid}", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out", immediateRender: false }}, T({r["t"]}));')
        sfx("tick", r["t"], 0.3)


# ---------------------------------------------------------------------------------------------- prize / counter
def prize(p, label, value, pre="", suf="", frm=0, t_count=None, count_d=1.0, sub=None, button=None, t_click=None, done=None, img=None):
    """A big number counting frm -> value on its spoken word, a label above, an optional image, and a button that the cursor
    clicks into a blue done state ("Copied" -> e.g. "Applied ✓")."""
    pid = p.id; w, h = p.w, p.h
    t_count = t_count or p.t + 0.5
    y = 40
    if img:
        p.add(f'<div class="abs" style="left:34px;top:34px;width:{w - 68}px;height:{int(h * 0.36)}px;overflow:hidden;border-radius:14px">'
              + _media_el(p, f"{pid}-img", img, p.t, "width:100%;height:100%;object-fit:cover;display:block") + '</div>')
        y = int(h * 0.36) + 64
    p.add(f'<div class="abs ui ellip" style="left:34px;top:{y}px;font-size:34px;font-weight:700;color:#a8a8b3;width:{w - 68}px">{esc(label)}</div>')
    p.add(f'<div id="{pid}-num" class="abs ui" style="left:30px;top:{y + 44}px;font-size:170px;font-weight:800;letter-spacing:-0.04em;line-height:1;'
          f'background:linear-gradient(180deg,#ffffff,#9fc6ff);-webkit-background-clip:text;background-clip:text;color:transparent">{pre}{frm}{suf}</div>')
    p.tl(f'countTo("#{pid}-num", {frm}, {value}, {t_count}, {count_d}, {esc_js(pre)}, {esc_js(suf)});')
    sfx("count", t_count, 0.3, count_d)
    if sub:
        p.add(f'<div id="{pid}-sub" class="abs ui" style="left:34px;top:{y + 230}px;font-size:30px;font-weight:600;color:#c9c9d2;opacity:0">{sub}</div>')
        p.tl(f'tl.fromTo("#{pid}-sub", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.3, immediateRender: false }}, T({t_count + count_d * 0.6}));')
    if button:
        by = h - 120
        p.add(f'<div id="{pid}-b" class="abs ui" style="left:34px;top:{by}px;width:{w - 68}px;height:84px;border-radius:16px;background:#22232b;text-align:center;line-height:84px;font-size:32px;font-weight:800">{esc(button)}</div>'
              f'<div id="{pid}-bd" class="abs ui" style="left:34px;top:{by}px;width:{w - 68}px;height:84px;border-radius:16px;background:#1d8cf8;text-align:center;line-height:84px;font-size:32px;font-weight:800;opacity:0">{esc(done or "Done ✓")}</div>')
        if t_click:
            p.cursor_to(t_click - 0.45, w / 2 + 60, by + 46, 0.4, click=True)
            p.tl(f'tl.set("#{pid}-bd", {{ opacity: 1 }}, T({t_click + 0.08}));')
            p.tl(f'tl.fromTo("#{pid}-bd", {{ scale: 0.96 }}, {{ scale: 1, duration: 0.25, ease: "back.out(3)", immediateRender: false }}, T({t_click + 0.08}));')


# ---------------------------------------------------------------------------------------------- shots grid
def shots(p, header, sub, thumbs, t0, step=0.18, cols=4, chip="99%"):
    """A header line + a grid of thumbnails (images or clips) popping in one by one with green chips."""
    pid = p.id; w = p.w
    p.add(f'<div class="abs ui" style="left:30px;top:26px;font-size:36px;font-weight:800">{esc(header)} <span style="color:#9a9aa6;font-weight:600;font-size:28px">{esc(sub)}</span></div>')
    gap = 12; cw = (w - 60 - gap * (cols - 1)) / cols; ch = cw * 1.3
    for i, src in enumerate(thumbs):
        r, c = divmod(i, cols); tid = f"{pid}-s{i}"
        el = _media_el(p, f"{tid}-m", src, t0, "width:100%;height:100%;object-fit:cover;display:block")
        p.add(f'<div id="{tid}" class="abs" style="left:{30 + c * (cw + gap):.0f}px;top:{86 + r * (ch + gap):.0f}px;width:{cw:.0f}px;height:{ch:.0f}px;border-radius:10px;overflow:hidden;opacity:0">{el}'
              f'<div class="abs ui" style="left:0;bottom:0;width:100%;height:38px;background:#1f9d55;font-size:22px;font-weight:800;line-height:38px;padding-left:10px">#{i + 1} {chip}</div></div>')
        p.tl(f'tl.fromTo("#{tid}", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)", immediateRender: false }}, T({t0 + i * step:.3f}));')
        if i % 2 == 0: sfx("tick", t0 + i * step, 0.2)


# ---------------------------------------------------------------------------------------------- end card
NODES = [("CRM", "#3b82f6"), ("Slack", "#a855f7"), ("Webhook", "#ef4444"), ("AI Agent", "#f59e0b"), ("Gmail", "#ef4444"), ("Sheets", "#22c55e")]


def endcard(s, head1, head2, join_pre, join_name, card, logo=None, t_click=None, nodes=None):
    """card = dict(img=..., brand=..., title=..., url=..., desc=..., stats=[(v, label)]*3, button=...).
    The heading types in word by word, the orange bar wipes in, the card rises, the cursor clicks the button, confetti bursts."""
    t0 = s.t0; nodes = nodes or NODES
    # dot grid + node columns
    s.add('<div class="abs" style="inset:0;background-image:radial-gradient(rgba(255,255,255,.07) 1.4px, transparent 1.6px);background-size:34px 34px"></div>')
    for side, x in (("L", 30), ("R", 920)):
        s.add(f'<svg class="abs" style="left:{x + 52}px;top:120px" width="40" height="1760"><path id="wire{side}" d="M20 0 C 0 300, 40 600, 20 880 S 0 1500, 20 1760" stroke="#ff8a3d" stroke-width="2.5" fill="none" opacity=".7" stroke-dasharray="1800" stroke-dashoffset="1800"/></svg>')
        s.tl(f'tl.to("#wire{side}", {{ strokeDashoffset: 0, duration: 1.6, ease: "power2.out" }}, T({t0 + 0.05}));')
        for i in range(7):
            lab, col = nodes[(i + (3 if side == "R" else 0)) % len(nodes)]; y = 150 + i * 225 + (90 if side == "R" else 0); nid = f"nd{side}{i}"
            s.add(f'<div id="{nid}" class="abs ui" style="left:{x}px;top:{y}px;display:flex;align-items:center;gap:8px;padding:7px 12px 7px 7px;border-radius:10px;background:rgba(18,24,52,.92);border:1px solid rgba(255,255,255,.12);font-size:17px;font-weight:700;opacity:0">'
                  f'<i style="width:22px;height:22px;border-radius:6px;background:{col};display:block"></i>{esc(lab)}<i style="width:8px;height:8px;border-radius:50%;background:#22c55e;display:block"></i></div>')
            s.tl(f'tl.fromTo("#{nid}", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, T({t0 + 0.1 + i * 0.12}));')
    if logo:
        for k, (x, y, r) in enumerate([(880, -30, 12), (-20, 1700, -12)]):
            s.add(f'<div id="lg{k}" class="abs" style="left:{x}px;top:{y}px;width:200px;height:200px;border-radius:44px;background:#fff;box-shadow:0 12px 30px rgba(0,0,0,.4);'
                  f'display:flex;align-items:center;justify-content:center;transform:rotate({r}deg);opacity:0"><img src="{logo}" alt="" style="width:70%;height:70%;object-fit:contain"></div>')
            s.tl(f'tl.fromTo("#lg{k}", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)", immediateRender: false }}, T({t0 + 0.3 + k * 0.15}));')
    # heading
    ws = head1.split(); hid = uid("eh")
    s.add(f'<div class="abs ui" style="left:0;top:80px;width:1080px;text-align:center;font-size:62px;font-weight:800;letter-spacing:-0.02em">'
          + " ".join(f'<span id="{hid}{i}" style="display:inline-block;opacity:0">{esc(w)}</span>' for i, w in enumerate(ws)) + '</div>')
    for i in range(len(ws)):
        s.tl(f'tl.fromTo("#{hid}{i}", {{ opacity: 0.3, filter: "blur(6px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.22, immediateRender: false }}, T({t0 + 0.35 + i * 0.22:.3f}));')
    t_bar = t0 + 0.35 + len(ws) * 0.22
    bw = N.tw(head2, 56, 800) + 40
    s.add(f'<div id="{hid}b" class="abs" style="left:{(1080 - bw) / 2:.0f}px;top:160px;width:{bw:.0f}px;height:76px;background:{N.ORANGE};border-radius:6px;transform-origin:0 50%;transform:scaleX(0)"></div>'
          f'<div id="{hid}t" class="abs ui" style="left:0;top:168px;width:1080px;text-align:center;font-size:56px;font-weight:800;letter-spacing:-0.02em;opacity:0">{esc(head2)}</div>')
    s.tl(f'tl.to("#{hid}b", {{ scaleX: 1, duration: 0.4, ease: "power3.out" }}, T({t_bar:.3f}));')
    s.tl(f'tl.to("#{hid}t", {{ opacity: 1, duration: 0.25 }}, T({t_bar + 0.15:.3f}));')
    sfx("tick", t_bar, 0.4)
    t_join = t_bar + 0.55
    s.add(f'<div id="{hid}j" class="abs ui" style="left:0;top:300px;width:1080px;text-align:center;font-size:60px;font-weight:800;letter-spacing:-0.02em;opacity:0">{esc(join_pre)} <span style="color:{N.ORANGE}">{esc(join_name)}</span></div>')
    s.tl(f'tl.fromTo("#{hid}j", {{ opacity: 0, filter: "blur(8px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.35, immediateRender: false }}, T({t_join:.3f}));')
    # product card
    c = card; cx, cy, cw, chh = 190, 410, 700, 1120
    stats = "".join(f'<div style="text-align:center"><div style="font-size:34px;font-weight:800;color:#111">{esc(v)}</div><div style="font-size:21px;color:#888;font-weight:600">{esc(l)}</div></div>' for v, l in c.get("stats", []))
    s.add(f'<div id="ecard" class="abs" style="left:{cx}px;top:{cy}px;width:{cw}px;border-radius:26px;background:#fff;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.5);opacity:0;font-family:IT,sans-serif;color:#111;padding-bottom:36px">'
          f'<img src="{c["img"]}" alt="" style="width:100%;height:430px;object-fit:cover;display:block">'
          f'<div style="padding:30px 36px 0 36px"><div style="font-size:24px;font-weight:700;color:{N.ORANGE};letter-spacing:.04em;text-transform:uppercase">{esc(c.get("brand", ""))}</div>'
          f'<div style="margin-top:8px;font-size:44px;font-weight:800;letter-spacing:-0.02em;line-height:1.05">{esc(c["title"])}</div>'
          f'<div style="margin-top:8px;font-size:24px;color:#777;font-weight:600">{esc(c.get("url", ""))}</div>'
          f'<div style="margin-top:22px;font-size:28px;line-height:1.4;color:#333;font-weight:500">{esc(c.get("desc", ""))}</div>'
          f'<div style="margin-top:28px;display:flex;justify-content:space-around;border-top:1px solid #eee;padding-top:22px">{stats}</div></div>'
          f'<div id="ebtn" style="margin:34px 36px 0 36px;height:98px;border-radius:18px;background:{N.YELLOW};text-align:center;line-height:98px;font-size:36px;font-weight:800;color:#3a2a00">{esc(c["button"])}</div></div>')
    t_card = t_join + 0.3
    s.tl(f'tl.fromTo("#ecard", {{ opacity: 0, y: 90, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.6, ease: "power3.out", immediateRender: false }}, T({t_card:.3f}));')
    sfx("whoosh_soft", t_card - 0.05, 0.35)
    # cursor click + confetti
    t_click = t_click or t_card + 1.3
    s.add(f'<div id="ecur" class="cur">{N.CURSOR_SVG}</div>')
    s.tl(f'tl.fromTo("#ecur", {{ opacity: 1, x: 760, y: 1700 }}, {{ x: {cx + cw / 2 + 40}, y: {cy + 875}, duration: 0.7, ease: "power2.inOut", immediateRender: false }}, T({t_click - 0.7:.3f}));')
    s.tl(f'tl.to("#ecur", {{ scale: 0.82, duration: 0.07, yoyo: true, repeat: 1, transformOrigin: "20% 10%" }}, T({t_click:.3f}));')
    s.tl(f'tl.to("#ebtn", {{ scale: 0.95, duration: 0.08, yoyo: true, repeat: 1 }}, T({t_click:.3f}));')
    sfx("click", t_click, 0.6); sfx("confetti", t_click + 0.02, 0.55)
    confetti(s, t_click + 0.05, cx + cw / 2 + 40, cy + 875)


def confetti(s, t, ox, oy, n=70, seed=7):
    """Deterministic confetti burst (streamers, squares, dots) from (ox, oy): flies out, then falls and spins."""
    import random
    rnd = random.Random(seed)
    cols = ["#3b82f6", "#f26b1d", "#22c55e", "#ffffff", "#f2cd5c", "#a855f7", "#ef4444"]
    for i in range(n):
        cid = f"cf{i}"; col = rnd.choice(cols); kind = rnd.random()
        if kind < 0.45: st = f"width:{rnd.randint(8, 12)}px;height:{rnd.randint(30, 52)}px;border-radius:6px;background:{col}"
        elif kind < 0.8: st = f"width:{rnd.randint(14, 22)}px;height:{rnd.randint(14, 22)}px;border-radius:3px;background:{col}"
        else: st = f"width:16px;height:16px;border-radius:50%;background:{col}"
        s.add(f'<div id="{cid}" class="cf" data-layout-allow-occlusion style="{st}"></div>')
        a = rnd.uniform(0, 6.283); v = rnd.uniform(300, 900)
        import math
        dx, dy = math.cos(a) * v, math.sin(a) * v * 0.8 - 300
        fall = rnd.uniform(500, 1100); rot = rnd.uniform(-720, 720); d1 = rnd.uniform(0.45, 0.7); d2 = rnd.uniform(1.8, 3.2)
        s.tl(f'tl.fromTo("#{cid}", {{ x: {ox}, y: {oy}, opacity: 1, rotation: 0, scale: 0.4 }}, {{ x: {ox + dx:.0f}, y: {oy + dy:.0f}, rotation: {rot / 3:.0f}, scale: 1, duration: {d1:.2f}, ease: "power3.out", immediateRender: false }}, T({t:.3f}));')
        s.tl(f'tl.to("#{cid}", {{ y: "+={fall:.0f}", x: "+={rnd.uniform(-120, 120):.0f}", rotation: {rot:.0f}, duration: {d2:.2f}, ease: "power1.in" }}, T({t + d1:.3f}));')
