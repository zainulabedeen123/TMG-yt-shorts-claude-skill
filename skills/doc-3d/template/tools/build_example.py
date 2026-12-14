"""The worked example: "Impression, Sunrise" (48.5 s). Do not edit; copy patterns from it into tools/build.py.
Every shot type, object and transition of the style is used here, in the reference's order:
  1 clouds roll -> studio, painting on the easel, hand painting, serif hook stack
  2 hard cut -> panelled hallway, year typed over a red bar
  3 harbour layer rises in front, the person walks in, waving flag, torn name sticker
  4 person walks out, the framed painting swings in under the lamp, rounded title typed, floating labels
  5 zoom-through a white square -> archive pile in 3D depth, red stamps
  6 cut + tilt reveal -> picture-light wall, push in, labels on the painting
  7 hard cut -> dark grid wall, sweeping spotlight, serif words one by one
  8 cut -> white wall, four frames slide in, depth of field, typed wall labels
  9 the others slide out, one frame grows, magnifier pill with a red cone, frame turns away in 3D
 10 cut -> green mat, painting slides in, a hand steals it, caption with highlight boxes, year
 11 flare dissolve -> blue spotlit wall, light cone, bokeh
 12 pull-back into a glowing square -> dark concrete, words scattered in depth collapse
 13 letter-pop word, hands slide cards in, the word becomes a glass search pill typing the URL
    python tools/build_example.py .
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc3d as D

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
DUR = 48.5
D.setup(OUT, dur=DUR)
I = "assets/img/"
SUN = I + "sunrise.jpg"; SUN_A = 1920 / 1489


def cov(x, y, c=1.14):           # a point of a plate image (1080x1920 frame px) -> where it shows with cover c at depth 0
    return (round(540 + (x - 540) * c), round(960 + (y - 960) * c))


# 1 ── studio: clouds roll away, hook stack, a hand paints the canvas ───────────────────────────────────────────
s1 = D.Scene("studio", 0.0, 2.55, bg="#1a1512")
s1.plate(I + "studio.jpg", z=-2)
s1.quad(SUN, [cov(513, 843), cov(878, 845), cov(840, 1245), cov(480, 1178)], z=0)
s1.hand_brush(I + "cut_hand_brush.png", 520, (0.15, 0.105), [(0.85, 760, 975), (1.25, 700, 1035), (1.65, 640, 1090), (2.05, 735, 1005)], 0.35, 2.3, z=2)
s1.cam([(0.0, dict(z=170, rotation=-1.6, x=-20)), (2.55, dict(z=0, rotation=0, x=0), "power1.out")])
s1.hook([("What if an", "lead", 0.0), ("Insult", "key", 0.62), ("could start an", "mid", 0.96), ("Art Movement?", "end", 1.58)], x=560, y=150)
s1.clouds(I + "clouds.jpg", 0.05, 0.6)

# 2-4 ── hallway: year, harbour rises + Monet walks in, then the framed painting ───────────────────────────────
s2 = D.Scene("hall", 2.55, 11.2, bg="#2a1c12")
s2.plate(I + "hallway.jpg")
s2.cam([(2.55, dict(z=0, x=0)), (6.9, dict(z=50, x=10)), (11.2, dict(z=130, x=0))])
s2.year("1874", 540, 720, [2.72, 2.85, 2.98, 3.11], exit=3.85, z=5)
hb = s2.plate(I + "harbour.jpg", z=40, style="opacity:0", cover=1.2)
s2.fromto(hb, 3.65, 0.6, {"opacity": 1, "y": 1900}, {"y": 0}, "power3.out")
s2.to(hb, 6.85, 0.5, "power2.in", y=2500)
fg = s2.flag(110, 860, 210, 140, ["#1f3f9a", "#f4f4f4", "#d8202a"], 3.9, 6.9, z=50, hidden=True)
s2.fromto(fg, 3.65, 0.6, {"opacity": 1, "y": 1900}, {"y": 0}, "power3.out")
s2.to(fg, 6.85, 0.5, "power2.in", y=2500)
s2.person(I + "cut_monet_photo.png", 290, 990, 830, 3.75, side="right", t_out=6.85, out_side="left", z=70)
st = s2.sticker("CLAUDE MONET", 690, 1390, 4.4, rot=-4, size=44, z=80)
s2.to(st, 6.85, 0.42, "power2.in", x=-900, filter="blur(12px)")
fr = s2.frame(SUN, 299, 560, 420, SUN_A, z=0, kind="gold")
s2.swing_in(fr, 7.0, 1.0)
s2.title(["IMPRESSION,", "SUNRISE"], 540, 1170, 7.48, cps=13, size=104, z=10)
s2.label("Oil", 150, 600, 9.12); s2.label("Canvas", 790, 770, 9.66); s2.label("Le Havre", 150, 990, 10.62)
D.cut(s1, s2, 2.55)

# 5 ── zoom-through -> archive pile in depth, red stamps ─────────────────────────────────────────────────────
s3 = D.Scene("pile", 11.2, 16.1, bg="#1b1b1b")
s3.plate(I + "concrete.jpg", z=-500, blur=4, style="filter:blur(4px) brightness(.55)")
s3.photo(I + "catalogue1874.jpg", 600, 120, 420, z=-260, rot=9)
s3.photo(I + "havre_print.jpg", 520, 1250, 560, z=-140, rot=7)
s3.photo(I + "charivari.jpg", 150, 420, 640, z=0, rot=-6)
s3.photo(I + "nadar_atelier.jpg", -40, 1180, 420, z=170, rot=-11, blur=3)
s3.cam([(11.2, dict(z=0, rotation=4, x=30, y=-40)), (16.1, dict(z=190, rotation=-3, x=-30, y=40))])
s3.stamp("MOCKED", 540, 760, 12.08, rot=-12, size=160, z=40)
s3.stamp("IMPRESSIONISTS", 540, 1110, 14.95, rot=7, size=96, z=40)
D.zoom_through(s2, s3, 11.2, 540, 731)

# 6 ── picture-light wall: tilt reveal, push in, labels on the painting ─────────────────────────────────────────
s4 = D.Scene("light", 16.1, 21.9, bg="#2b241e")
s4.plate(I + "picwall.jpg")
f4 = s4.frame(SUN, 200, 350, 630, SUN_A, z=0, kind="wood", hidden=False)
s4.cam([(16.1, dict(z=-40, rotation=15, y=-260, x=80)), (17.6, dict(z=20, rotation=0, y=0, x=0), "power2.out"), (21.9, dict(z=200, rotation=0, y=40))])
s4.label("Light", 290, 430, 19.3, z=12); s4.label("Colour", 650, 600, 20.12, z=12); s4.label("Moment", 330, 780, 21.02, z=12)
D.cut(s3, s4, 16.1)
D.sfx("whoosh", 16.1, 0.5)

# 7 ── dark grid wall, sweeping spotlight, serif words ─────────────────────────────────────────────────────────
s5 = D.Scene("grid", 21.9, 23.3, bg="#120804")
s5.spotlight(I + "gridwall.jpg", [(21.9, 260, 1350), (22.6, 620, 960), (23.3, 560, 900)], rx=480, ry=380, dark=0.3)
s5.cam([(21.9, dict(z=0, rotation=-2)), (23.3, dict(z=60, rotation=1))])
s5.serif_seq(["And", "here's", "a", "strange", "fact"], [21.96, 22.12, 22.28, 22.44, 22.66], y=880, hold=23.3)
D.cut(s4, s5, 21.9)

# 8-9 ── white wall: frames slide in, DOF, wall labels; one frame grows, magnifier, turns away ─────────────────
s6 = D.Scene("white", 23.3, 33.6, bg="#e9e7e2")
s6.plate(I + "whitewall.jpg")
fa = s6.frame(I + "haystacks.jpg", 80, 500, 410, 1197 / 711, kind="wood", light=False)
fb = s6.frame(I + "cathedral.jpg", 650, 360, 300, 1920 / 2955, kind="wood", light=False)
fc = s6.frame(I + "lilies.jpg", 110, 950, 360, 1920 / 1845, kind="wood", light=False)
fd = s6.frame(SUN, 590, 1010, 400, SUN_A, kind="wood", light=False)
s6.slide_in(fa, 23.4, dx=-700, sound=None); s6.slide_in(fb, 23.4, dy=-900, sound=None)
s6.slide_in(fc, 23.45, dy=900, sound=None); s6.slide_in(fd, 23.45, dx=700, sound="impact", vol=0.8)
s6.cam([(23.3, dict(z=0, x=40)), (25.0, dict(z=110, x=-30)), (28.5, dict(z=80, x=0))])
s6.focus(fa, 24.3, 0.6, 6); s6.focus(fc, 24.3, 0.6, 6); s6.focus(fa, 25.4, 0.5, 0); s6.focus(fc, 25.4, 0.5, 0)
wa = s6.wall_label("Haystacks", 100, 805, 26.2, size=62)
wb = s6.wall_label("Cathedrals", 650, 905, 26.66, size=62)
wc = s6.wall_label("Water Lilies", 120, 1350, 27.68, size=62)
for f, dx, dy in ((fa, -900, 0), (fb, 0, -1100), (fc, -900, 0), (wa, -900, 0), (wb, 0, -1100), (wc, -900, 0)):
    s6.slide_out(f, 28.55, dx, dy)
D.sfx("whoosh", 28.5, 0.5)
s6.to(fd, 28.6, 0.8, "power3.inOut", x=-265, y=-270, scale=1.75)
s6.magnifier(SUN, (0.146, 0.944, 4.2), 200, 1215, 640, 150, 30.3, (274, 1155), aspect=SUN_A, top=True)
s6.wall_label("1872", 400, 1440, 31.0, size=90)
s6.wall_label("two years before the show", 300, 1560, 32.3, size=46, cps=26, color="#444")
s6.rotate_out(fd, 33.2, 0.55)
D.cut(s5, s6, 23.3, sound=None)

# 10 ── green mat: painting slides in, a hand steals it, caption, year ─────────────────────────────────────────
s7 = D.Scene("mat", 33.6, 38.3, bg="#173a2a")
s7.plate(I + "mat.jpg")
f7 = s7.frame(SUN, 217, 660, 600, SUN_A, kind="wood", light=False, rot=-4)
s7.fromto(f7, 33.6, 0.6, {"opacity": 1, "y": 1100, "rotation": -18}, {"y": 0, "rotation": 0}, "power3.out")
D.sfx("paper", 33.6, 0.55)
hid = s7.img(I + "cut_hand_push.png", 620, 1020, 330, z=0, rot=-28, opacity=0)
s7.fromto(hid, 35.05, 0.4, {"opacity": 1, "x": 520, "y": 760}, {"x": 0, "y": 0}, "power3.out")
for sel in (f7, hid):
    s7.to(sel, 35.6, 0.5, "power2.in", x=-1200, y=-420, rotation=-22)
D.sfx("swish", 35.05, 0.5); D.sfx("whoosh", 35.55, 0.6)
s7.fromto(f7, 37.0, 0.55, {"x": 1200, "y": 0, "rotation": 14}, {"x": 0, "y": 0, "rotation": 0}, "power3.out")
D.sfx("whoosh", 36.9, 0.5)
s7.caption(["In", "1985,", "it", "was", "stolen", "in", "broad", "daylight"], [34.02, 34.12, 34.8, 35.08, 35.18, 35.56, 35.8, 36.1], 80, 250, end=36.9)
s7.year("1990", 540, 1330, [37.3, 37.42, 37.54, 37.66], size=170, z=10)
s7.cam([(33.6, dict(z=170, rotation=3)), (38.3, dict(z=0, rotation=0), "power1.out")])
D.cut(s6, s7, 33.6)

# 11 ── blue spotlit wall: flare dissolve, light cone, bokeh ───────────────────────────────────────────────────
s8 = D.Scene("blue", 38.3, 40.8, bg="#0c1622")
s8.plate(I + "bluewall.jpg")
s8.frame(SUN, 292, 760, 460, SUN_A, kind="wood", light=False, hidden=False)
s8.cone(540, -120, 140, 980, 1700, 38.35, alpha=0.42, dur=0.9, z=30)
s8.bokeh(11, 38.3, 40.9, z=150)
s8.cam([(38.3, dict(z=0, rotation=0)), (40.8, dict(z=110, rotation=3))])
D.flare(s7, s8, 38.3, 0.7)

# 12-13 ── concrete: pull-back square, scattered words, letter pop, hands + cards, glass pill ──────────────────
s9 = D.Scene("end", 40.8, DUR, bg="#1d1e1d")
s9.plate(I + "concrete.jpg", z=-200, style="filter:brightness(.8)")
D.pull_back(s8, s9, 40.8, 0.75, hold=42.85)
s9.cam([(40.8, dict(z=-60, rotation=0)), (42.9, dict(z=120, rotation=-6)), (43.3, dict(z=0, rotation=0), "power2.out")])
s9.scatter([("It", 160, 470, 120, 41.36), ("gave", 650, 610, -150, 41.48), ("a", 300, 780, 60, 41.6), ("whole", 700, 900, 200, 41.76),
            ("movement", 170, 1080, -80, 41.98), ("its", 760, 1250, 40, 42.4), ("name", 380, 1400, 160, 42.66)], t_collapse=42.85)
lp = s9.letter_pop("STORIES", 540, 830, 43.55, size=170, rot=9, t_level=44.25)
s9.card_hands(I + "cut_hand_push.png", 44.45, [("SHORTS", "play"), ("STORY", "play"), ("EDIT", "play"), ("4K", "play")])
s9.to(lp, 44.62, 0.25, "power2.in", scaleX=0.2, opacity=0)
s9.glass_pill("youtube.com/@TheMetaverseGuy", 540, 860, 44.7, cps=18, size=44, w=920)

D.build(music="assets/music/music.wav", music_vol=0.5)
