"""Pixel Deck card kit: ready-made UI cards for deck.Scene. Each function draws one card in frame pixels, animates its
insides on the given times, and returns the card id (plus useful frame points for the cursor / mascot).

All cards live in the split layout's content zone: x 108-972, y ~330-950 (title above, caption pill at ~1012 below).
Swap the text, numbers and images per video; keep the sizes. Numbers on screen come from the script.
"""
import deck as U
from deck import esc, uid, sfx

X0, X1 = U.CARD_X0, U.CARD_X1
CW = X1 - X0


# ------------------------------------------------------------------ prompt bar + send click + tree connector
def prompt_bar(s, t, text, y=380, send_at=None, cps=24, placeholder="Ask anything...", enter="rise"):
    """A white rounded AI prompt bar: text types in, the cursor clicks the accent send button at send_at.
    Returns (card id, (send_x, send_y), bottom_y)."""
    h = 112; cid = uid("pb"); tid = cid + "-t"
    inner = (f'<div class="abs ui m" style="left:34px;top:34px;font-size:34px;font-weight:600;white-space:nowrap"><span id="{tid}" style="color:#1d1d1f"></span>'
             f'<span id="{cid}-car" style="display:inline-block;width:3px;height:38px;background:#1d1d1f;vertical-align:-7px;margin-left:2px"></span></div>'
             f'<div id="{cid}-btn" class="abs" style="right:22px;top:22px;width:68px;height:68px;border-radius:50%;background:{U.ACCENT}">'
             f'<svg viewBox="0 0 24 24" width="68" height="68"><path d="M12 17V7M7 11.5L12 6.5l5 5" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')
    U.Scene.card(s, inner, X0, y, CW, h, t, enter=enter, id=cid, style="border-radius:40px")
    end = U.type_into(s, f"#{tid}", text, t + 0.3, cps)
    send_at = send_at or end + 0.2
    s.tl(f'tl.to("#{cid}-car", {{ opacity: 0, duration: 0.01, repeat: {int((send_at - t) / 0.45) * 2 + 1}, yoyo: true, repeatDelay: 0.42 }}, T({t + 0.3}));')
    s.fromto(f"#{cid}-btn", send_at, 0.3, {"scale": 0.8}, {"scale": 1}, "back.out(3)")
    sfx("send", send_at, 0.45)
    return cid, (X1 - 56, y + 56), y + h


def chips(s, t, labels, y, icon="📄", gap=24, h=86, enter_gap=0.08):
    """A row of small white file / result chips (centred), popping in left to right. Returns their centre xs."""
    ws = [U.tw(l, 30, 700) + 96 for l in labels]; total = sum(ws) + gap * (len(ws) - 1); x = (U.W - total) / 2; xs = []
    for i, (l, w) in enumerate(zip(labels, ws)):
        inner = f'<div class="abs ui b" style="left:0;top:0;width:{w:.0f}px;height:{h}px;line-height:{h}px;text-align:center;font-size:30px">{icon} {esc(l)}</div>'
        U.Scene.card(s, inner, round(x), y, round(w), h, t + i * enter_gap, enter="pop", style="border-radius:18px", sound=(i == 0))
        xs.append(x + w / 2); x += w + gap
    return xs


# ------------------------------------------------------------------ code editor
def editor(s, t, lines, y=520, h=380, fname="app.py", t_lines=None, enter="tilt", title_at=None):
    """A dark code editor with traffic lights and a file tab; each line types in at t_lines[i] (default: fast, one after
    another). lines = [(indent, [(text, colour), ...]), ...]. Returns the card id."""
    cid = uid("ed")
    body = []
    for i, (ind, toks) in enumerate(lines):
        spans = "".join(f'<span style="color:{c}">{esc(tx)}</span>' for tx, c in toks)
        body.append(f'<div id="{cid}-l{i}" class="abs mono" style="left:{84 + ind * 34}px;top:{92 + i * 46}px;font-size:29px;white-space:pre;opacity:0;clip-path:inset(0 100% 0 0)">{spans}</div>'
                    f'<div class="abs mono" style="left:24px;top:{92 + i * 46}px;width:40px;text-align:right;font-size:28px;color:#8a8a99">{i + 1}</div>')
    inner = ('<div class="abs" style="left:0;top:0;right:0;height:62px;background:#2b2a33;border-bottom:1px solid #3a3944"></div>'
             + "".join(f'<div class="abs" style="left:{24 + k * 30}px;top:22px;width:18px;height:18px;border-radius:50%;background:{c}"></div>' for k, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]))
             + f'<div class="abs mono" style="left:130px;top:12px;height:50px;line-height:46px;padding:0 22px;background:#1e1d24;border-radius:10px 10px 0 0;color:#ddd;font-size:28px">{esc(fname)}</div>'
             + "".join(body))
    U.Scene.card(s, inner, X0, y, CW, h, t, enter=enter, id=cid, cls="crd", style="background:#1e1d24;color:#fff")
    t_lines = t_lines or [t + 0.4 + 0.22 * i for i in range(len(lines))]
    for i, tl in enumerate(t_lines):
        s.fromto(f"#{cid}-l{i}", tl, 0.22, {"opacity": 1, "clipPath": "inset(0 100% 0 0)"}, {"clipPath": "inset(0 0% 0 0)"}, "none")
    sfx("type", t_lines[0], 0.3, round(t_lines[-1] - t_lines[0] + 0.25, 2))
    return cid


PY = {"kw": "#ff7ab2", "fn": "#6bdfff", "st": "#fc6a5d", "tx": "#e6e6e6", "cm": "#7f8c98", "nm": "#d0bf69"}


# ------------------------------------------------------------------ chart card (line, flat or rising)
def line_chart(s, t, title, sub, pts, y=360, h=470, colour=None, labels=None, draw_at=None, value=None, enter="rise"):
    """A white chart card: title + sub, an axis, and a line through pts (0..1 values, left to right) that draws in.
    value = (text, colour) shows a big number/word at the top right. Returns (card id, (end_x, end_y) frame)."""
    colour = colour or U.ACCENT; cid = uid("lc"); pw, ph = CW - 120, h - 230
    xs = [60 + pw * i / (len(pts) - 1) for i in range(len(pts))]; ys = [170 + ph * (1 - v) for v in pts]
    d = "M" + " L".join(f"{x:.0f},{y_:.0f}" for x, y_ in zip(xs, ys))
    grid = "".join(f'<line x1="60" x2="{60 + pw}" y1="{170 + ph * k / 3:.0f}" y2="{170 + ph * k / 3:.0f}" stroke="#eef0f4" stroke-width="2"/>' for k in range(4))
    lab = "".join(f'<text x="{x:.0f}" y="{170 + ph + 44}" text-anchor="middle" font-size="28" font-weight="600" fill="#8a909c" font-family="JAK">{esc(l)}</text>' for x, l in zip(xs, labels or []))
    val = (f'<div id="{cid}-v" class="abs ui b" style="right:40px;top:36px;font-size:58px;color:{value[1]};opacity:0">{esc(value[0])}</div>') if value else ""
    inner = (f'<div class="abs ui b" style="left:40px;top:34px;font-size:40px">{esc(title)}</div><div class="abs ui sb m" style="left:40px;top:88px;font-size:26px">{esc(sub)}</div>{val}'
             f'<svg class="abs" style="left:0;top:0" width="{CW}" height="{h}">{grid}{lab}'
             f'<path id="{cid}-p" d="{d}" fill="none" stroke="{colour}" stroke-width="9" stroke-linecap="butt" stroke-linejoin="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/>'
             f'<circle id="{cid}-d" cx="{xs[-1]:.0f}" cy="{ys[-1]:.0f}" r="15" fill="{colour}" stroke="#fff" stroke-width="6" opacity="0"/></svg>')
    U.Scene.card(s, inner, X0, y, CW, h, t, enter=enter, id=cid)
    da = draw_at or t + 0.45
    s.tl(f'tl.fromTo("#{cid}-p", {{ attr: {{ "stroke-dashoffset": 100 }} }}, {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.9, ease: "power2.inOut", immediateRender: false }}, TF({da}));')
    s.fromto(f"#{cid}-d", da + 0.85, 0.3, {"opacity": 0, "scale": 0}, {"opacity": 1, "scale": 1}, "back.out(3)")
    sfx("draw", da, 0.3)
    if value: s.fromto(f"#{cid}-v", da + 0.9, 0.35, {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, "back.out(2)"); sfx("pop", da + 0.9, 0.4)
    return cid, (X0 + xs[-1], y + ys[-1])


# ------------------------------------------------------------------ stat / study card with a counting number and a highlighter
def stat_card(s, t, logo, kicker, number, unit, line, y=360, h=420, count_at=None, hl_at=None, frm=0, invert=False):
    """A white card: a logo + kicker on top, a huge counting number with a unit, and a line of text under it that a
    yellow highlighter sweeps at hl_at. Returns the card id."""
    cid = uid("st"); n = str(number)
    lg = f'<img src="{logo}" class="abs" style="left:40px;top:34px;height:84px;{"filter:invert(1)" if invert else ""}" alt="">' if logo else ""
    lw = U.tw(line, 40, 700) + 24
    inner = (f'{lg}<div class="abs ui b m" style="left:{150 if logo else 40}px;top:56px;font-size:32px;letter-spacing:.04em;text-transform:uppercase">{esc(kicker)}</div>'
             f'<div class="abs ui b" style="left:40px;top:136px;font-size:150px;letter-spacing:-.04em;line-height:1"><span id="{cid}-n">{frm}</span>'
             f'<span style="font-size:60px;letter-spacing:0;margin-left:16px">{esc(unit)}</span></div>'
             f'<div id="{cid}-hl" class="hl" style="left:28px;top:{h - 112}px;width:{lw:.0f}px;height:60px"></div>'
             f'<div class="abs ui b" style="left:40px;top:{h - 112}px;font-size:40px;line-height:60px">{esc(line)}</div>')
    U.Scene.card(s, inner, X0, y, CW, h, t, enter="tilt", id=cid)
    ca = count_at or t + 0.4
    s.tl(f'countTo("#{cid}-n", {frm}, {float(n.replace(",", ""))}, {ca}, 0.9, "", "", 0);')
    sfx("tick", ca + 0.85, 0.4)
    U.highlight(s, f"#{cid}-hl", hl_at or ca + 1.0)
    return cid


# ------------------------------------------------------------------ comparison bars (grow / flat)
def bars(s, t, rows, y=380, h=470, title=None, enter="rise"):
    """A white card of labelled bars: rows = [(label, value 0..1, colour, right_text, at, mark)], mark = "chk" | "dash" | None.
    Each bar grows at its own `at` and its right text counts / pops. Returns the card id."""
    cid = uid("br"); top = 110 if title else 50; rh = (h - top - 30) / len(rows); bw = CW - 300; parts = []
    if title: parts.append(f'<div class="abs ui b" style="left:40px;top:34px;font-size:40px">{esc(title)}</div>')
    for i, (lab, v, col, rt, at, mark) in enumerate(rows):
        y0 = top + i * rh
        parts.append(f'<div class="abs ui b" style="left:40px;top:{y0:.0f}px;font-size:34px">{esc(lab)}</div>'
                     f'<div class="abs" style="left:40px;top:{y0 + 56:.0f}px;width:{bw}px;height:46px;border-radius:8px;background:#f1f2f5"></div>'
                     f'<div id="{cid}-b{i}" class="bar" style="left:40px;top:{y0 + 56:.0f}px;width:{max(14, bw * v):.0f}px;height:46px;background:{col}"></div>'
                     f'<div id="{cid}-r{i}" class="abs ui b" style="left:{60 + bw}px;top:{y0 + 48:.0f}px;font-size:52px;color:{col};opacity:0">{esc(rt)}</div>'
                     + (f'<div id="{cid}-m{i}" class="{mark}" style="left:{CW - 70}px;top:{y0 + 4:.0f}px"></div>' if mark else ""))
    U.Scene.card(s, "".join(parts), X0, y, CW, h, t, enter=enter, id=cid)
    for i, (lab, v, col, rt, at, mark) in enumerate(rows):
        U.grow(s, f"#{cid}-b{i}", at, 0.7)
        s.fromto(f"#{cid}-r{i}", at + 0.45, 0.3, {"opacity": 0, "x": -16}, {"opacity": 1, "x": 0}, "back.out(2)")
        sfx("draw", at, 0.25)
        if mark: U.check(s, f"#{cid}-m{i}", at + 0.6)
    return cid


# ------------------------------------------------------------------ pull-request card
def pr_card(s, t, repo, title, number, adds, dels, status, waited, y=360, h=430, enter="tilt", status_at=None):
    """A GitHub-style pull-request card: repo line, PR title with number, +adds / -dels, a status row ("Review
    required" amber dot) and a waiting timer chip. Returns (card id, status row frame point)."""
    cid = uid("pr")
    inner = (f'<div class="abs ui sb m" style="left:40px;top:34px;font-size:28px">{esc(repo)}</div>'
             f'<div class="abs ui b" style="left:40px;top:80px;width:{CW - 80}px;font-size:44px;line-height:1.15">{esc(title)} <span class="m" style="font-weight:600">#{number}</span></div>'
             f'<div class="abs" style="left:40px;top:196px;padding:6px 18px;border-radius:30px;background:#1f883d;color:#fff;font-size:28px;font-weight:700">Open</div>'
             f'<div class="abs ui b" style="left:170px;top:200px;font-size:30px"><span style="color:#1a7f37">+{esc(adds)}</span> <span style="color:#cf222e;margin-left:10px">−{esc(dels)}</span></div>'
             f'<div class="abs" style="left:0;right:0;top:270px;height:2px;background:#eceef2"></div>'
             f'<div id="{cid}-s" class="abs ui b" style="left:40px;top:298px;font-size:34px;opacity:0"><span style="display:inline-block;width:22px;height:22px;border-radius:50%;background:#d4a72c;margin-right:14px;vertical-align:1px"></span>{esc(status)}</div>'
             f'<div id="{cid}-w" class="abs ui b" style="right:36px;top:290px;padding:8px 20px;border-radius:14px;background:#fff4d6;color:#9a6700;font-size:30px;opacity:0">⏱ {esc(waited)}</div>')
    U.Scene.card(s, inner, X0, y, CW, h, t, enter=enter, id=cid)
    sa = status_at or t + 0.6
    s.fromto(f"#{cid}-s", sa, 0.3, {"opacity": 0, "x": -20}, {"opacity": 1, "x": 0}, "power3.out")
    s.fromto(f"#{cid}-w", sa + 0.25, 0.35, {"opacity": 0, "scale": 0.5}, {"opacity": 1, "scale": 1}, "back.out(2.4)")
    sfx("pop", sa + 0.25, 0.4)
    return cid, (X0 + 260, y + 318)


# ------------------------------------------------------------------ review comments (bot review)
def comments(s, t, avatar, name, items, y=360, h=560, enter="rise"):
    """A white card with a header (avatar + name + "reviewed") and comment rows that pop in at their times, each with
    a green check: items = [(text, at), ...]. Returns the card id."""
    cid = uid("cm"); parts = [f'<img src="{avatar}" class="abs" style="left:36px;top:30px;width:64px;height:64px;border-radius:14px" alt="">'
                              f'<div class="abs ui b" style="left:118px;top:30px;font-size:36px">{esc(name)} <span class="m" style="font-weight:600;font-size:28px">reviewed</span></div>'
                              f'<div class="abs" style="left:0;right:0;top:120px;height:2px;background:#eceef2"></div>']
    rh = (h - 150) / len(items)
    for i, (tx, at) in enumerate(items):
        y0 = 150 + i * rh
        parts.append(f'<div id="{cid}-c{i}" class="abs" style="left:30px;top:{y0:.0f}px;width:{CW - 60}px;height:{rh - 20:.0f}px;border-radius:16px;background:#f6f7f9;opacity:0">'
                     f'<div class="abs ui sb" style="left:26px;top:0;width:{CW - 200}px;height:{rh - 20:.0f}px;display:flex;align-items:center;font-size:30px;line-height:1.25">{esc(tx)}</div></div>'
                     f'<div id="{cid}-k{i}" class="chk" style="left:{CW - 96}px;top:{y0 + (rh - 20) / 2 - 22:.0f}px"></div>')
    U.Scene.card(s, "".join(parts), X0, y, CW, h, t, enter=enter, id=cid)
    for i, (tx, at) in enumerate(items):
        s.fromto(f"#{cid}-c{i}", at, 0.35, {"opacity": 0, "y": 30, "scale": 0.96}, {"opacity": 1, "y": 0, "scale": 1}, "back.out(1.8)")
        sfx("pop", at, 0.35)
        U.check(s, f"#{cid}-k{i}", at + 0.3)
    return cid


# ------------------------------------------------------------------ tiles (two or three square cards side by side)
def tiles(s, t, items, y=420, h=360, gap=40, enter_gap=0.18, arrow=True):
    """Side-by-side tiles: items = [(icon html or emoji, label, at_check), ...]; each tile tilts in after the one before,
    a green check pops on it at at_check (None = no check). An accent arrow joins them. Returns the tile ids."""
    n = len(items); w = (CW - gap * (n - 1)) / n; ids = []
    for i, (ic, lab, at) in enumerate(items):
        x = X0 + i * (w + gap); cid = uid("tl")
        inner = (f'<div class="abs" style="left:0;top:50px;width:{w:.0f}px;text-align:center;font-size:120px;line-height:1">{ic}</div>'
                 f'<div class="abs ui b" style="left:0;top:{h - 110}px;width:{w:.0f}px;text-align:center;font-size:40px">{esc(lab)}</div>'
                 + (f'<div id="{cid}-k" class="chk" style="left:{w - 64:.0f}px;top:18px"></div>' if at else ""))
        U.Scene.card(s, inner, round(x), y, round(w), h, t + i * enter_gap, enter="tilt", id=cid)
        if at: U.check(s, f"#{cid}-k", at)
        ids.append(cid)
    if arrow and n == 2:
        aid = uid("ar")
        s.add(f'<div id="{aid}" class="abs" style="left:{X0 + w - 10:.0f}px;top:{y + h / 2 - 30:.0f}px;width:{gap + 20}px;height:60px;z-index:5;opacity:0">'
              f'<svg viewBox="0 0 60 60" width="{gap + 20}" height="60"><circle cx="30" cy="30" r="28" fill="{U.ACCENT}"/><path d="M20 30h20M32 21l9 9-9 9" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>', top=True)
        s.fromto(f"#{aid}", t + enter_gap + 0.35, 0.3, {"opacity": 0, "scale": 0}, {"opacity": 1, "scale": 1}, "back.out(3)")
    return ids


# ------------------------------------------------------------------ checklist rows (who did what)
def rows_card(s, t, title, rows, y=360, h=500, enter="rise", tone=None):
    """A card of rows: rows = [(left label, right value, mark "chk"|"dash"|None, at)]. tone="alert" gives it a red
    header band. Returns (card id, frame point of the last row's value)."""
    cid = uid("rw"); head = 110; rh = (h - head - 20) / len(rows)
    band = (f'<div class="abs" style="left:0;right:0;top:0;height:{head - 14}px;background:{U.RED}"></div>' if tone == "alert" else "")
    parts = [band, f'<div class="abs ui b" style="left:40px;top:28px;font-size:40px;color:{"#fff" if tone == "alert" else "inherit"}">{esc(title)}</div>']
    for i, (l, r, mark, at) in enumerate(rows):
        y0 = head + i * rh
        parts.append(f'<div id="{cid}-r{i}" class="abs" style="left:0;top:{y0:.0f}px;width:{CW}px;height:{rh:.0f}px;opacity:0">'
                     f'<div class="abs ui sb m" style="left:40px;top:0;height:{rh:.0f}px;display:flex;align-items:center;font-size:32px">{esc(l)}</div>'
                     f'<div class="abs ui b" style="right:110px;top:0;height:{rh:.0f}px;display:flex;align-items:center;font-size:36px">{esc(r)}</div></div>'
                     + (f'<div id="{cid}-m{i}" class="{mark}" style="left:{CW - 84}px;top:{y0 + rh / 2 - 22:.0f}px"></div>' if mark else "")
                     + (f'<div class="abs" style="left:40px;right:40px;top:{y0 + rh - 1:.0f}px;height:2px;background:#eceef2"></div>' if i < len(rows) - 1 else ""))
    U.Scene.card(s, "".join(parts), X0, y, CW, h, t, enter=enter, id=cid)
    for i, (l, r, mark, at) in enumerate(rows):
        s.fromto(f"#{cid}-r{i}", at, 0.3, {"opacity": 0, "x": -24}, {"opacity": 1, "x": 0}, "power3.out")
        sfx("tick", at, 0.3)
        if mark: U.check(s, f"#{cid}-m{i}", at + 0.2)
    return cid, (X1 - 200, y + head + (len(rows) - 0.5) * rh)
