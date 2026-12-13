"""The worked example: "The fall of Nokia" (43.2 s). Do not edit; copy tools/build.py for a new video.
    python tools/build_example.py .
Times follow assets/words.json (Fish Audio "Documentary Narrator" voice)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc as D

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
D.setup(OUT, dur=43.2)
I = "assets/img/"
TALL = 2519          # a 9:21 plate shown 1080 wide
TALL_Y = 1920 - TALL  # = -599: its bottom on the frame's bottom

# 1 ── hook: sky, cyan flash, whip down onto the tower, title banner, birds
s1 = D.Scene("hook", 0.0, 2.75, bg="#5b93d6")
s1.plate(I + "tower.jpg", y=TALL_Y)
s1.cam([(0.0, 1.12, 0, 640), (0.17, 1.12, 0, 640), (0.29, 1.16, 0, 60, "power3.out"), (2.75, 1.0, 0, 0, "power2.out")])
s1.flash(0.1, "#8ff0ff", 2)
s1.fromto(".cam", 0.15, 0.2, {"filter": "blur(26px)"}, {"filter": "blur(0px)"}, "power2.out")
s1.birds(0.0, 2.75)
s1.banner(["THE BIGGEST", "PHONE COMPANY"], [0.88, 1.22], y=300)
D.sfx("whoosh", 0.0, 0.55); D.sfx("swish", 0.86, 0.5); D.sfx("swish", 1.2, 0.5); D.sfx("pop", 2.1, 0.35)

# 2 ── isolation grade: B/W world, red tower, the two CEOs, "$7.2 BILLION"
s2 = D.Scene("deal", 2.75, 7.3)
s2.plate(I + "tower_iso.jpg", y=TALL_Y)
s2.cam([(2.75, 1.0, 0, 0), (7.6, 1.08, 0, 40)])
s2.person(I + "cut_elop3.png", -210, 1290, 900, 2.95, "left", t_out=4.85, glow=(200, 1480, 200, 3.1))
s2.person(I + "cut_ballmer3.png", 500, 1170, 640, 3.15, "right", t_out=4.9, glow=(820, 1270, 190, 3.3))
s2.display([("$7.2", "white"), ("BILLION", "gold")], 540, 800, size=172, t=5.02, mode="wipe")
D.cut(s1, s2, 2.75)
D.sfx("thud", 3.08, 0.6); D.sfx("swish", 2.95, 0.45); D.sfx("swish", 3.2, 0.45); D.sfx("swish", 4.85, 0.4); D.sfx("boom", 5.05, 0.65)

# 3 ── graph paper: "1998" rises + glitch, torn bars, brand stickers, caption
s3 = D.Scene("chart", 7.3, 12.8, bg="#eeede6")
s3.plate(I + "paper.jpg")
s3.cam([(7.3, 1.0, 0, 0), (8.55, 1.0, 0, 0), (12.9, 1.08, 0, -30)])
s3.year("1998", 360, 7.45, size=230, exit=(8.55,), glitch=7.9)
s3.bar(220, 1560, 280, 780, 8.7, "blue", dur=1.2)
s3.bar(590, 1560, 280, 560, 9.45, "red", dur=1.2)
s3.sticker("NOKIA", 240, 1560 - 780 - 96, 9.85, rot=-3, kind="blue", size=50)
s3.sticker("MOTOROLA", 570, 1560 - 560 - 96, 10.6, rot=3, kind="red", size=50)
s3.words([["The"], ["World's", "No.1"], ["Mobile", "Brand."]], 110, 170, [10.45, 10.6, 10.78, 11.0, 11.2], size=78)
D.push_up(s2, s3, 7.3)
D.sfx("thud", 7.62, 0.5); D.sfx("pop", 10.5, 0.4)

# 4 ── documents on a cutting mat: disc wipe, page curl, hand + red marker
PAGE = '''<div style="padding:46px 52px;font-size:21px;line-height:1.5">
<div style="font:800 30px Manrope;letter-spacing:.08em;color:#111">PRESS RELEASE</div>
<div style="height:3px;background:#111;margin:10px 0 22px"></div>
<div style="font:700 26px Manrope;margin-bottom:18px">{h}</div>
{rows}</div>'''
L = lambda w: f'<div style="height:13px;background:#c9c9c4;border-radius:3px;margin:15px 0;width:{w}%"></div>'
p1 = PAGE.format(h="Mobile market update", rows="".join(L(w) for w in (96, 88, 92, 70, 95, 84, 90, 60, 93, 80, 88, 74)))
row = '<div style="font:700 27px Manrope;color:#111;margin:20px 0">Nokia: four in every ten phones sold</div>'
p2 = PAGE.format(h="Global handset sales, 2007", rows="".join(L(w) for w in (94, 86, 90, 72)) + row + "".join(L(w) for w in (91, 83, 88, 66, 90, 78)))
s4 = D.Scene("docs", 12.8, 17.6, bg="#b89a72")
s4.plate(I + "mat.jpg")
s4.cam([(12.8, 1.0, 0, 0), (17.9, 1.1, 0, -40)])
s4.doc(p1, 120, 380, 720, 1000, -5, 13.0)
s4.doc(p2, 250, 560, 720, 1000, 2, 13.3)
s4.highlight(290, 872, 580, 50, 14.28, 16.35, rot=2, hand=I + "cut_hand.png", hand_w=520, hand_off=(-8, -10))
D.disc(s3, s4, 12.8)

# 5 ── dark stage: whip in, Apple logo + "iPhone" wordmark, presenter cut-out
s5 = D.Scene("iphone", 17.6, 20.5, bg="#08090b")
s5.plate(I + "stage.jpg")
s5.cam([(17.6, 1.0, 0, 0), (20.8, 1.07, 0, 10)])
s5.img(I + "logo_apple.png", 470, 250, 140, top=True, cls="logo", style="filter:brightness(0) invert(1) drop-shadow(0 0 24px rgba(255,255,255,.5))", id="aplogo", opacity=0)
s5.html('<div id="iphw" class="abs" style="left:540px;top:410px;transform:translateX(-50%);font:600 150px Manrope;color:#fff;letter-spacing:-0.04em;text-shadow:0 0 40px rgba(255,255,255,.45);opacity:0">iPhone</div>')
s5.fromto("#aplogo", 18.0, 0.5, {"opacity": 0, "scale": 0.7}, {"opacity": 1, "scale": 1}, "power3.out")
s5.fromto("#iphw", 18.9, 0.5, {"opacity": 0, "filter": "blur(14px)", "scale": 1.15}, {"opacity": 1, "filter": "blur(0px)", "scale": 1}, "power3.out")
s5.person(I + "cut_jobs2.png", 230, 820, 640, 17.72, "bottom", glow=(410, 960, 200, 18.98), top=True, dist=900)
D.whip(s4, s5, 17.6, "left")
D.sfx("thud", 18.98, 0.5); D.sfx("pop", 18.95, 0.35)

# 6 ── Google: whip, logo, headline card, tilt-roll out
s6 = D.Scene("google", 20.5, 22.6, bg="#08090b")
s6.plate(I + "stage.jpg")
s6.cam([(20.5, 1.05, 0, 0), (22.6, 1.1, 0, 0)])
s6.img(I + "logo_google.png", 190, 330, 700, top=True, id="glogo", style="filter:drop-shadow(0 0 30px rgba(255,255,255,.35))")
s6.html('''<div id="gcard" class="abs" style="left:110px;top:760px;width:860px;background:#fff;border-radius:18px;padding:34px 40px;box-shadow:0 24px 60px rgba(0,0,0,.55);opacity:0">
  <div style="font:800 28px Manrope;letter-spacing:.14em;color:#d8232a">TECH NEWS</div>
  <div style="font:800 50px/1.08 Manrope;letter-spacing:-0.03em;color:#111;margin:12px 0 16px">Google gives away Android, a free and open phone platform</div>
  <div style="font:500 28px Manrope;color:#777">Nov 2007</div></div>''')
s6.fromto("#gcard", 21.1, 0.45, {"opacity": 1, "y": 700}, {"y": 0}, "power3.out")
D.whip(s5, s6, 20.5, "left")
D.sfx("swish", 21.1, 0.45); D.sfx("pop", 21.94, 0.35)

# 7 ── grey wall: stop-motion phone swaps + feature stickers
s7 = D.Scene("symbian", 22.6, 26.0, bg="#9a9a9a")
s7.plate(I + "greywall.jpg")
s7.cam([(22.6, 1.0, 0, 0), (26.3, 1.06, 0, 0)])
PH = [("cut_e71.png", 500), ("cut_n5800.png", 640), ("cut_e71.png", 500), ("cut_n5800.png", 640)]
for k, (src, w) in enumerate(PH):
    t = 22.6 + 0.85 * k
    pid = s7.img(I + src, 540 - w // 2, 760, w, rot=(-6 if k % 2 else 5), id=f"ph{k}", opacity=0, style="filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))")
    s7.set(pid, t, opacity=1)
    s7.fromto(pid, t, 0.18, {"scale": 1.08}, {"scale": 1.0}, "power2.out")
    if k < len(PH) - 1: s7.set(pid, t + 0.85, opacity=0)
    if k: D.sfx("tick", t, 0.55)
s7.sticker("Symbian OS", 90, 480, 23.5, rot=-4, size=58)
s7.sticker("Slow", 700, 640, 24.3, rot=5, size=58)
s7.sticker("Outdated System", 260, 1560, 24.62, rot=-3, size=58)
D.tiltroll(s6, s7, 22.6)

# 8 ── 2011: dark disc wipe, digits roll, year recedes
s8 = D.Scene("y2011", 26.0, 27.6, bg="radial-gradient(circle at 50% 45%, #2a2a2e 0%, #0b0b0d 70%)")
s8.cam([(26.0, 1.0, 0, 0), (27.6, 1.05, 0, 0)])
s8.year("2011", 760, 26.22, mode="roll", size=280, color="#e9e9e9", exit=(27.0,))
D.disc(s7, s8, 26.0)
D.sfx("boom", 26.3, 0.5)

# 9 ── NOKIA × Microsoft lockup, handshake, Elop with the phone + "Lumia 800" tag
s9 = D.Scene("lumia", 27.6, 30.55, bg="#08090b")
s9.plate(I + "stage.jpg")
s9.cam([(27.6, 1.0, 0, 0), (30.6, 1.07, 0, 0)])
s9.html('''<div id="lock" class="abs" style="left:0;top:220px;width:1080px;text-align:center">
  <img src="assets/img/logo_nokia.png" style="width:520px;filter:brightness(0) invert(1)"><div style="font:300 70px Manrope;color:#fff;margin:6px 0">&times;</div>
  <img src="assets/img/logo_ms.png" style="width:560px;filter:brightness(0) invert(1)"></div>''')
s9.fromto("#lock", 27.62, 0.5, {"y": 900, "filter": "blur(20px)"}, {"y": 0, "filter": "blur(0px)"}, "power3.out")
s9.glow(260, 1330, 190, 27.95, top=True); s9.glow(820, 1260, 180, 28.1, top=True)
a = s9.person(I + "cut_elop3.png", -230, 1150, 900, 27.8, "bottom", top=True)
b = s9.person(I + "cut_ballmer3.png", 500, 1150, 640, 27.9, "bottom", top=True)
s9.html('<div id="cut2" class="abs full" style="background:#08090b;opacity:0;z-index:40"><img src="assets/img/stage.jpg" class="abs" style="left:0;top:0;width:1080px"></div>')
s9.set("#cut2", 28.9, opacity=1)
s9.glow(560, 1150, 230, 28.95, top=True)
e = s9.img(I + "cut_elop_lumia_b.png", 60, 900, 1000, top=True, z=45, opacity=0, id="elopl")
s9.set("#elopl", 28.9, opacity=1)
s9.img(I + "cut_lumia.png", 640, 520, 360, rot=10, top=True, z=46, opacity=0, id="lumia")
s9.fromto("#lumia", 28.95, 0.4, {"opacity": 0, "y": 200, "rotation": -10}, {"opacity": 1, "y": 0, "rotation": 10}, "back.out(1.6)")
s9.to("#lumia", 29.4, 1.2, "sine.inOut", y=-20)
s9.tag("Lumia 800", 540, 420, 29.12, size=96)
D.cut(s8, s9, 27.6, blur=False, sound="whoosh", vol=0.5)
D.sfx("thud", 28.0, 0.5); D.sfx("boom", 29.12, 0.55); D.sfx("swish", 28.9, 0.4)

# 10 ── "It still flopped": red duotone flash on a B/W Elop
s10 = D.Scene("flop", 30.55, 31.6, bg="#0a0a0a")
s10.plate(I + "stage.jpg", cls="bw")
s10.cam([(30.55, 1.06, 0, 0), (31.7, 1.12, 0, 30)])
s10.img(I + "cut_elop3_bw.png", -60, 1060, 1200, top=False)
s10.red_flash(30.64, 0.45)
D.cut(s9, s10, 30.55, blur=False, sound=None)
D.sfx("hit_big", 30.6, 0.8); D.sfx("boom", 31.2, 0.4)

# 11 ── 2014: push left into the boardroom, red tag, tilt down to the table
s11 = D.Scene("y2014", 31.6, 35.0, bg="#10181a")
s11.plate(I + "boardroom.jpg", y=0)
s11.cam([(31.6, 1.0, 0, 0), (32.75, 1.0, 0, 0), (33.6, 1.04, 0, TALL_Y, "power2.inOut"), (35.2, 1.08, 0, TALL_Y - 20)])
tg = s11.tag("2014", 540, 1120, 31.7, size=130)
s11.to(tg, 32.75, 0.7, "power2.inOut", y=-960, scale=0.55)
D.push_left(s10, s11, 31.6)
D.sfx("boom", 31.72, 0.6); D.sfx("whoosh", 32.7, 0.35); D.sfx("paper", 33.4, 0.35)

# 12 ── earth with orbiting 3310s, "THE KING OF PHONES / WAS FINISHED"
s12 = D.Scene("king", 35.0, 37.3, bg="#020308")
s12.plate(I + "space.jpg")
s12.cam([(35.0, 1.0, 0, 0), (37.4, 1.06, 0, 0)])
s12.img(I + "earth_cut.png", 110, 740, 860, top=True, id="earth")
s12.fromto("#earth", 35.0, 0.5, {"y": 1100}, {"y": 0}, "power3.out")
s12.orbit(I + "cut_n3310.png", 540, 1170, 520, 150, 3, 110, 35.2, 37.3, turns=0.3)
t = s12.display([("THE", "white"), ("KING", "gold"), ("OF", "white"), ("PHONES", "white"), ("\n", ""), ("WAS", "white"), ("FINISHED", "red")],
                540, 250, size=118, stagger=[35.05, 35.15, 35.38, 35.52, 35.8, 36.0])
s12.smear_out(t, 36.9)
D.cut(s11, s12, 35.0)
D.sfx("pop", 35.15, 0.35); D.sfx("boom", 36.02, 0.55); D.sfx("whoosh", 36.85, 0.4)

# 13 ── red earth glitch, burn-hole into the TV room
s13 = D.Scene("red", 37.3, 38.1, bg="#020308")
s13.plate(I + "space.jpg")
s13.color("rgba(200,10,10,.35)", top=False)
s13.cam([(37.3, 1.06, 0, 0), (38.7, 1.1, 0, 0)])
s13.img(I + "earth_cut.png", 110, 740, 860, top=True)
r = s13.img(I + "earth_red.png", 110, 740, 860, top=True, opacity=0, id="rearth")
s13.red_turn("#rearth", 37.3)
D.cut(s12, s13, 37.3, blur=False, sound=None)
D.sfx("riser", 36.75, 0.35)

# 14 ── retro TV: tilt down, screen text, channel card, green URL pill
s14 = D.Scene("tv", 38.1, 43.2, bg="#2b1a0e")
s14.plate(I + "tvroom.jpg", y=0)
s14.cam([(38.1, 1.0, 0, 0), (38.62, 1.0, 0, TALL_Y, "power3.out"), (43.3, 1.04, 0, TALL_Y)])
SX, SY, SW, SH = 238, 850, 500, 370       # the TV screen in frame pixels after the tilt
s14.html(f'<div id="scr" class="abs" style="left:{SX}px;top:{SY}px;width:{SW}px;height:{SH}px;overflow:hidden;border-radius:26px;background:radial-gradient(circle,#2b3036 0%,#0d0f12 80%);opacity:0"></div>')
s14.set("#scr", 38.6, opacity=1)
tv = s14.display([("WANT", "white"), ("MORE", "white"), ("\n", ""), ("STORIES", "blue"), ("\n", ""), ("LIKE", "white"), ("THIS?", "white")],
                 SX + SW // 2, SY + 40, size=86, stagger=[38.62, 38.8, 39.0, 39.2, 39.32])
s14.smear_out(tv, 39.75, 0.3)
s14.html(f'''<div id="chan" class="abs" style="left:{SX}px;top:{SY}px;width:{SW}px;height:{SH}px;border-radius:26px;overflow:hidden;opacity:0;background:#0f0f10;color:#fff">
  <div style="display:flex;align-items:center;gap:18px;padding:40px 30px 18px"><div style="width:96px;height:96px;border-radius:50%;background:linear-gradient(135deg,#ff3b35,#7a0f12);font:800 34px Manrope;display:flex;align-items:center;justify-content:center">TMG</div>
  <div><div style="font:800 34px Manrope;letter-spacing:-0.02em">The Metaverse Guy</div><div style="font:500 28px Manrope;color:#aaa">AI stories, every week</div></div></div>
  <div style="display:flex;gap:12px;padding:10px 30px"><div style="flex:1;height:120px;border-radius:12px;background:#3a2a1a"></div><div style="flex:1;height:120px;border-radius:12px;background:#1c2a3a"></div><div style="flex:1;height:120px;border-radius:12px;background:#2a1a2e"></div></div></div>''')
s14.fromto("#chan", 39.85, 0.4, {"opacity": 1, "x": SW}, {"x": 0}, "power3.out")
s14.url_pill("youtube.com/@TheMetaverseGuy", 540, 640, 39.96, cps=19)
D.burn(s13, s14, 38.1)
D.sfx("pop", 38.64, 0.4); D.sfx("swish", 39.75, 0.4); D.sfx("pop", 39.96, 0.4)

D.build(music="assets/music/music.wav", music_vol=0.5)
