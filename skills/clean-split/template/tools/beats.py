"""Clean Split beats: the things that fill a card or a scene. Every time is absolute seconds.

media      a screenshot / screen recording / clip filling a card, pushing in 100 -> 104 %
wordmark   a cream card that types a wordmark letter by letter with a caret
icon_grid  app-style tiles popping into a grid on a soft gradient card, staggered 0.15 s
checklist  a vertical connector with dots; each step ticks in on its word
todo       a list card whose rows highlight one by one (tick + tinted row)
phone      an iPhone-style mockup whose list rows pop in
chat       a dark chat card: messages pop in, the reply under the request
bars       a mini Gantt / comparison: labelled bars grow
pricing    two or three plan cards side by side; a price can count up
broll      a full-bleed clip with big white bold centred words, word by word on the voice
endcard    the closing white page: header, title, image card, details, a button the cursor clicks
"""
import cs as N
from cs import esc, sfx, uid, pop_in


def _vid(i, src, t0, dur, st, mstart=0):
    return (f'<video id="{i}" class="clip" src="{src}" data-start="{t0}" data-duration="{round(dur, 3)}" data-media-start="{mstart}" '
            f'data-track-index="20" muted playsinline style="{st}"></video>')


def _media_el(s, mid, src, t_on, st, mstart=0):
    if src.lower().endswith((".mp4", ".webm", ".mov")):
        return _vid(mid, src, s.T(t_on), s.t1 - t_on, st, mstart)
    return f'<img id="{mid}" src="{src}" alt="" style="{st}">'


# ------------------------------------------------------------------------------------------- media
def media(c, src, push=(1.0, 1.04), fit="cover", pos="50% 50%", mstart=0):
    """Fill card c with an image or clip. push = Ken Burns scale over the scene (the house push is 100 -> 104 %)."""
    mid = f"{c.id}-m"
    c.add(_media_el(c.s, mid, src, c.t, f"position:absolute;left:0;top:0;width:100%;height:100%;object-fit:{fit};object-position:{pos}", mstart))
    if push:
        c.tl(f'tl.fromTo("#{mid}", {{ scale: {push[0]} }}, {{ scale: {push[1]}, duration: {round(c.s.t1 - c.t, 3)}, ease: "none", immediateRender: true }}, T({c.t}));')


# ------------------------------------------------------------------------------------------- wordmark
def wordmark(c, text, t=None, cps=14, size=None, weight=800, ls=0.06):
    """Type a wordmark into a cream card (use N.card(s, t, kind="cream")). One soft tick per letter run."""
    t = t if t is not None else c.t + 0.15
    size = size or int(min(150, (c.w - 120) / max(1, len(text)) * 1.45))
    wid = uid("wm")
    c.add(f'<div class="abs" style="left:60px;top:0;height:{c.h}px;display:flex;align-items:center;font-size:{size}px;font-weight:{weight};letter-spacing:{ls}em;color:#1d1d1b">'
          f'<span id="{wid}"></span><i id="{wid}-c" style="display:inline-block;width:{max(4, size // 22)}px;height:{int(size * 0.8)}px;background:#1d1d1b;margin-left:6px"></i></div>')
    c.tl(f'typeText("#{wid}", {repr(text)}, {t}, {cps});')
    c.tl(f'tl.to("#{wid}-c", {{ opacity: 0, duration: 0.01, repeat: {max(1, int((c.s.t1 - t) / 0.46) - 1)}, yoyo: true, repeatDelay: 0.45 }}, T({t}));')
    sfx("type", t, 0.25, dur=len(text) / cps)


# ------------------------------------------------------------------------------------------- icon grid
def icon_grid(c, tiles, cols=3, grad=("#b9a7ff", "#7d6bf0", "#f3b6d8"), size=200, label_size=30):
    """tiles = [dict(glyph="</>", label="Code", color="#111", bg="#fff", t=23.5), ...] (glyph: an emoji, a few letters
    or an <img> path ending .svg/.png). They pop in (back.out) at their own t on a soft gradient card."""
    c.add(f'<div class="abs" style="inset:0;background:linear-gradient(135deg,{grad[0]} 0%,{grad[1]} 55%,{grad[2]} 100%)"></div>')
    rows = (len(tiles) + cols - 1) // cols
    gx = (c.w - cols * size) / (cols + 1); gy = (c.h - rows * (size + 50)) / (rows + 1)
    for k, tl_ in enumerate(tiles):
        r, q = divmod(k, cols)
        n_in_row = min(cols, len(tiles) - r * cols)
        gxr = (c.w - n_in_row * size) / (n_in_row + 1)
        x = gxr + q * (size + gxr); y = gy + r * (size + 50 + gy)
        tid = f"{c.id}-t{k}"; g = tl_.get("glyph", "")
        inner = (f'<img src="{g}" alt="" style="width:62%;height:62%;object-fit:contain">' if str(g).lower().endswith((".svg", ".png", ".jpg"))
                 else f'<span style="font-size:{int(size * 0.36)}px;font-weight:800;color:{tl_.get("color", "#111")}">{esc(g)}</span>')
        c.add(f'<div id="{tid}" class="abs pop" style="left:{x:.0f}px;top:{y:.0f}px;width:{size}px;text-align:center">'
              f'<div style="width:{size}px;height:{size}px;border-radius:{int(size * 0.24)}px;background:{tl_.get("bg", "#fff")};box-shadow:0 10px 26px rgba(40,20,90,.22);display:flex;align-items:center;justify-content:center">{inner}</div>'
              f'<div style="margin-top:14px;font-size:{label_size}px;font-weight:600;color:#fff;text-shadow:0 1px 6px rgba(40,20,90,.35)">{esc(tl_.get("label", ""))}</div></div>')
        c.tl(f'tl.fromTo("#{tid}", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.2)", immediateRender: false }}, T({tl_["t"]}));')
        sfx("pop", tl_["t"], 0.32)


# ------------------------------------------------------------------------------------------- checklist
def checklist(s, steps, x=72, y=None, gap=96, size=46, colour=None):
    """A vertical connector with dots, straight on the scene (no card). steps = [(text, t), ...]. Each dot fills in the
    accent colour, the line grows to it and the text fades in. Default y: under the panel title."""
    colour = colour or N.BRAND["accent"]
    y = y if y is not None else (560 if s.world == "panel" else 190)
    cid = uid("ck")
    for k, (text, t) in enumerate(steps):
        yy = y + k * gap
        if k:
            s.add(f'<div id="{cid}-l{k}" class="abs" style="left:{x + 8}px;top:{yy - gap + 22}px;width:3px;height:{gap - 26}px;background:{colour};transform-origin:50% 0;transform:scaleY(0)"></div>')
            s.tl(f'tl.to("#{cid}-l{k}", {{ scaleY: 1, duration: 0.2, ease: "power2.out" }}, T({max(s.t0, t - 0.2)}));')
        s.add(f'<div class="abs" style="left:{x}px;top:{yy}px;width:19px;height:19px;border-radius:50%;border:3px solid {colour};box-sizing:border-box"></div>'
              f'<div id="{cid}-d{k}" class="abs" style="left:{x}px;top:{yy}px;width:19px;height:19px;border-radius:50%;background:{colour};transform:scale(0)"></div>'
              f'<div id="{cid}-t{k}" class="abs pop" style="left:{x + 44}px;top:{yy - size * 0.38:.0f}px;font-size:{size}px;font-weight:500;letter-spacing:-0.01em;white-space:nowrap">{esc(text)}</div>')
        s.tl(f'tl.to("#{cid}-d{k}", {{ scale: 1, duration: 0.2, ease: "back.out(3)" }}, T({t}));')
        s.tl(f'tl.fromTo("#{cid}-t{k}", {{ opacity: 0, x: -12 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out", immediateRender: false }}, T({t}));')
        sfx("tick", t, 0.3)
    return y + len(steps) * gap


# ------------------------------------------------------------------------------------------- to-do rows
def todo(c, title, rows, hl="#EEE9FF", tick=None):
    """rows = [dict(text="...", sub="...", t=35.7), ...]: all rows sit there grey; each highlights (tinted row, ticked
    box, ink text) at its t."""
    tick = tick or N.TINT
    c.add(f'<div class="abs" style="left:40px;top:34px;font-size:40px;font-weight:600;letter-spacing:-0.01em">{esc(title)}</div>')
    rh = min(118, (c.h - 120) / max(1, len(rows)))
    for k, r in enumerate(rows):
        y = 110 + k * rh; rid = f"{c.id}-r{k}"
        c.add(f'<div id="{rid}-bg" class="abs" style="left:20px;top:{y:.0f}px;width:{c.w - 40}px;height:{rh - 12:.0f}px;border-radius:14px;background:{hl};opacity:0"></div>'
              f'<div class="abs" style="left:44px;top:{y + (rh - 12) / 2 - 18:.0f}px;width:36px;height:36px;border-radius:9px;border:3px solid #cfcfcf;box-sizing:border-box"></div>'
              f'<div id="{rid}-k" class="abs" style="left:44px;top:{y + (rh - 12) / 2 - 18:.0f}px;width:36px;height:36px;border-radius:9px;background:{tick};color:#fff;font-size:26px;font-weight:800;text-align:center;line-height:36px;transform:scale(0)">✓</div>'
              f'<div id="{rid}-tx" class="abs" style="left:104px;top:{y + (rh - 12) / 2 - (30 if r.get("sub") else 20):.0f}px;color:#a3a3a3">'
              f'<div style="font-size:36px;font-weight:600;letter-spacing:-0.01em;white-space:nowrap">{esc(r["text"])}</div>'
              + (f'<div style="font-size:24px;font-weight:500;color:#9a9a9a;margin-top:2px;white-space:nowrap">{esc(r["sub"])}</div>' if r.get("sub") else "") + '</div>')
        c.tl(f'tl.to("#{rid}-bg", {{ opacity: 1, duration: 0.2 }}, T({r["t"]}));')
        c.tl(f'tl.to("#{rid}-k", {{ scale: 1, duration: 0.22, ease: "back.out(3)" }}, T({r["t"]}));')
        c.tl(f'tl.to("#{rid}-tx", {{ color: "{N.INK}", duration: 0.2 }}, T({r["t"]}));')
        sfx("tick", r["t"], 0.32)


# ------------------------------------------------------------------------------------------- phone
def phone(s, title, items, t=None, x=None, y=None, w=620, h=1080, row_h=118):
    """An iPhone-style mockup straight on the scene with a white screen, a title and rows that pop in.
    items = [dict(text="...", glyph="●", color="#4f7cff", t=19.7), ...]. Default place: centred in the white area."""
    t = t if t is not None else s.t0
    x = x if x is not None else (1080 - w) // 2
    y = y if y is not None else (150 if s.world == "panel" else 60)
    if s.world == "split": h = min(h, 960 - 60 - 40)
    pid = uid("ph")
    rows = ""
    for k, it in enumerate(items):
        rows += (f'<div id="{pid}-i{k}" class="abs pop" style="left:34px;top:{170 + k * row_h}px;width:{w - 96}px;height:{row_h - 16}px;border-radius:16px;background:#f4f4f6;display:flex;align-items:center;gap:16px;padding:0 20px">'
                 f'<span style="flex:none;width:48px;height:48px;border-radius:12px;background:{it.get("color", "#4f7cff")};color:#fff;font-size:22px;font-weight:800;display:flex;align-items:center;justify-content:center">{esc(it.get("glyph", ""))}</span>'
                 f'<span style="font-size:34px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{esc(it["text"])}</span></div>')
    s.add(f'<div id="{pid}" class="abs pop" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:72px;background:#111;padding:14px;box-shadow:0 24px 50px rgba(0,0,0,.18)">'
          f'<div class="abs" style="left:14px;top:14px;right:14px;bottom:14px;border-radius:60px;background:#fff;overflow:hidden">'
          f'<div class="abs" style="left:50%;top:18px;width:130px;height:36px;margin-left:-65px;border-radius:20px;background:#111"></div>'
          f'<div class="abs" style="left:34px;top:84px;font-size:48px;font-weight:700;letter-spacing:-0.02em">{esc(title)}</div>{rows}</div></div>')
    pop_in(s, f"#{pid}", t)
    for k, it in enumerate(items):
        s.tl(f'tl.fromTo("#{pid}-i{k}", {{ opacity: 0, y: 14, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.25, ease: "power3.out", immediateRender: false }}, T({it["t"]}));')
        sfx("pop", it["t"], 0.25)


# ------------------------------------------------------------------------------------------- chat
def chat(c, msgs, top=36):
    """A chat card (use N.card(s, t, rect, kind="dark")). msgs = [dict(who="You", text="...", color="#5b8def", t=35.0), ...]."""
    y = top
    for k, m in enumerate(msgs):
        mid = f"{c.id}-m{k}"
        lines = max(1, int(N.tw(m["text"], 32, 500) / (c.w - 170)) + 1)
        hh = 58 + lines * 42
        c.add(f'<div id="{mid}" class="abs pop" style="left:30px;top:{y}px;width:{c.w - 60}px;display:flex;gap:18px">'
              f'<div style="flex:none;width:58px;height:58px;border-radius:50%;background:{m.get("color", "#5b8def")};color:#fff;font-size:26px;font-weight:700;display:flex;align-items:center;justify-content:center">{esc(m["who"][:1])}</div>'
              f'<div style="color:#fff"><div style="font-size:26px;font-weight:700;opacity:.9">{esc(m["who"])}</div>'
              f'<div style="font-size:32px;font-weight:500;line-height:42px;color:#e9e9e9">{esc(m["text"])}</div></div></div>')
        c.tl(f'tl.fromTo("#{mid}", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out", immediateRender: false }}, T({m["t"]}));')
        sfx("pop", m["t"], 0.3)
        y += hh + 26


# ------------------------------------------------------------------------------------------- bars
def bars(c, title, rows, top=30):
    """A mini Gantt / comparison. rows = [dict(label="Stuck", text="2 weeks", frac=0.95, color="#f28c6b", t=36.5), ...].
    The bar grows from the left in 0.5 s at its t."""
    c.add(f'<div class="abs" style="left:36px;top:{top}px;font-size:34px;font-weight:600">{esc(title)}</div>')
    lw = 190; bw = c.w - lw - 72
    for k, r in enumerate(rows):
        y = top + 74 + k * 76; bid = f"{c.id}-b{k}"
        c.add(f'<div class="abs" style="left:36px;top:{y + 8}px;font-size:28px;font-weight:600;color:#555">{esc(r["label"])}</div>'
              f'<div class="abs" style="left:{36 + lw}px;top:{y}px;width:{bw}px;height:50px;border-radius:10px;background:#f1f0ec"></div>'
              f'<div id="{bid}" class="abs" style="left:{36 + lw}px;top:{y}px;width:{bw * r["frac"]:.0f}px;height:50px;border-radius:10px;background:{r.get("color", N.TINT)};transform-origin:0 50%;transform:scaleX(0)">'
              + (f'<span style="position:absolute;left:16px;top:0;line-height:50px;font-size:25px;font-weight:700;color:#fff;white-space:nowrap">{esc(r.get("text", ""))}</span>' if r["frac"] >= 0.25 else
                 f'<span style="position:absolute;left:{bw * r["frac"] + 14:.0f}px;top:0;line-height:50px;font-size:25px;font-weight:700;color:{r.get("color", N.TINT)};white-space:nowrap">{esc(r.get("text", ""))}</span>') + '</div>')
        c.tl(f'tl.to("#{bid}", {{ scaleX: 1, duration: 0.5, ease: "power3.out" }}, T({r["t"]}));')
        sfx("tick", r["t"], 0.28)


# ------------------------------------------------------------------------------------------- pricing
def pricing(s, plans, y=None, h=560):
    """Two or three plan cards side by side, straight on the scene. plans = [dict(name="Build", price="£0", note="...",
    lines=["..", ".."], button="Apply", dark=False, t=39.6, count=(0, 7500, "£", "", 43.7, 0.9)), ...].
    count = (from, to, prefix, suffix, t, duration) counts the price up."""
    n = len(plans); gap = 28; w = (1080 - 2 * 60 - (n - 1) * gap) / n
    y = y if y is not None else (150 if s.world == "split" else 560)
    for k, p in enumerate(plans):
        x = 60 + k * (w + gap); pid = uid("pl"); dark = p.get("dark")
        fg = "#fff" if dark else N.INK; sub = "#bdbdbd" if dark else "#707070"
        lines = "".join(f'<div style="font-size:32px;font-weight:500;color:{sub};margin-top:14px">• {esc(l)}</div>' for l in p.get("lines", []))
        s.add(f'<div id="{pid}" class="card{" dark" if dark else ""}" style="left:{x:.0f}px;top:{y}px;width:{w:.0f}px;height:{h}px;padding:34px">'
              f'<div style="font-size:40px;font-weight:600;color:{fg}">{esc(p["name"])}</div>'
              f'<div id="{pid}-p" style="margin-top:18px;font-size:96px;font-weight:700;letter-spacing:-0.03em;color:{fg}">{esc(p["price"])}</div>'
              f'<div style="font-size:30px;font-weight:500;color:{sub}">{esc(p.get("note", ""))}</div>{lines}'
              + (f'<div id="{pid}-b" style="position:absolute;left:34px;right:34px;bottom:34px;height:70px;border-radius:35px;background:{"#fff" if dark else N.INK};color:{"#111" if dark else "#fff"};font-size:28px;font-weight:700;text-align:center;line-height:70px">{esc(p["button"])}</div>' if p.get("button") else "")
              + '</div>')
        pop_in(s, f"#{pid}", p["t"])
        if p.get("count"):
            a, b, pre, suf, tc, d = p["count"]
            s.tl(f'countTo("#{pid}-p", {a}, {b}, {tc}, {d}, "{pre}", "{suf}");')
            sfx("count", tc, 0.3, dur=d)
        if p.get("click"):
            s.tl(f'tl.to("#{pid}-b", {{ scale: 0.94, duration: 0.08, yoyo: true, repeat: 1 }}, T({p["click"]}));')
            sfx("click", p["click"], 0.45)


# ------------------------------------------------------------------------------------------- b-roll
def broll(s, src, words, fix=None, y=930, size=96, max_chars=14, tint=(), mstart=0, push=(1.0, 1.06), dim=0.28):
    """A full-bleed clip with big white bold centred words, word by word on the voice (the pill captions are off in a
    broll scene). words = (first, last) word indices from words.json; fix = {i: "Spelling"}; tint = indices to tint."""
    fix = fix or {}
    s.add(f'<div class="abs" style="inset:0;overflow:hidden">{_media_el(s, s.name + "-bv", src, s.t0, "position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover", mstart)}</div>'
          f'<div class="abs" style="inset:0;background:rgba(0,0,0,{dim})"></div>')
    if push: s.tl(f'tl.fromTo("#{s.name}-bv", {{ scale: {push[0]} }}, {{ scale: {push[1]}, duration: {round(s.t1 - s.t0, 3)}, ease: "none", immediateRender: true }}, 0);')
    ws = [(i, fix.get(i, N._clean(N.WORDS[i]["w"]))) for i in range(words[0], words[1] + 1)]
    ws = [(i, w) for i, w in ws if w]
    lines, cur = [], []
    for i, w in ws:
        if cur and len(" ".join(x for _, x in cur + [(i, w)])) > max_chars: lines.append(cur); cur = []
        cur.append((i, w))
    if cur: lines.append(cur)
    lh = size * 1.08; top = y - len(lines) * lh / 2
    for li, ln in enumerate(lines):
        spans = " ".join(f'<span id="{s.name}-w{i}" style="opacity:0{";color:" + N.TINT if i in tint else ""}">{esc(w)}</span>' for i, w in ln)
        s.add(f'<div class="abs" style="left:0;width:1080px;top:{top + li * lh:.0f}px;text-align:center;font-size:{size}px;font-weight:800;letter-spacing:-0.025em;color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.45);white-space:nowrap">{spans}</div>')
        for i, _ in ln:
            s.tl(f'tl.set("#{s.name}-w{i}", {{ opacity: 1 }}, T({max(s.t0, N.WORDS[i]["s"] - 0.03)}));')


# ------------------------------------------------------------------------------------------- end card
def endcard(s, title, img, lines, button, t_click=None, sub=None):
    """The closing white page (world="panel", hide its captions with s.nocaps = True): header + title, an image card,
    detail rows that tick in, and a black button the cursor clicks. lines = [(text, t), ...]."""
    N.header(s, title=title, sub=sub)
    c = N.card(s, s.t0 + 0.15, rect=(60, 560 + (40 if sub else 0), 960, 520))
    media(c, img)
    y = 1150 + (40 if sub else 0)
    for k, (text, t) in enumerate(lines):
        lid = uid("el")
        s.add(f'<div id="{lid}" class="row pop" style="left:70px;top:{y + k * 70}px;gap:18px;font-size:36px;font-weight:500">'
              f'<span style="width:14px;height:14px;border-radius:50%;background:{N.BRAND["accent"]}"></span>{esc(text)}</div>')
        s.tl(f'tl.fromTo("#{lid}", {{ opacity: 0, x: -12 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out", immediateRender: false }}, T({t}));')
        sfx("tick", t, 0.3)
    by = y + len(lines) * 70 + 50; bid = uid("btn")
    s.add(f'<div id="{bid}" class="abs pop" style="left:60px;top:{by}px;width:960px;height:110px;border-radius:55px;background:{N.INK};color:#fff;font-size:40px;font-weight:700;text-align:center;line-height:110px">{esc(button)}</div>')
    tb = lines[-1][1] + 0.4 if lines else s.t0 + 0.6
    pop_in(s, f"#{bid}", tb)
    if t_click:
        N.cursor(s, [(t_click - 0.7, 900, 1900), (t_click, 640, by + 60)], click_at=t_click)
        s.tl(f'tl.to("#{bid}", {{ scale: 0.95, duration: 0.08, yoyo: true, repeat: 1 }}, T({t_click}));')
