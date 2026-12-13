"""Starter build for a new Doc Story video. Rewrite the SHOTS section per video; keep the shape:
one Scene per world, a camera that never stops, layers on top, and one transition joining every pair.
    python tools/build.py .
Copy patterns from tools/build_example.py (all 14 shot types and every transition are used there).
Read EDITING_GUIDELINES.md first."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc as D

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
DUR = 30.0                      # = last word end + ~4.5 s CTA tail; music.py gets the same length
D.setup(OUT, dur=DUR)
I = "assets/img/"
TALL_Y = 1920 - 2519            # a 9:21 plate (878x2048 from Seedream) shown 1080 wide, bottom on the frame bottom

# ── SHOTS ─────────────────────────────────────────────────────────────────────
# 1 hook: establishing place + title banner (the first sentence's key words)
s1 = D.Scene("hook", 0.0, 2.8, bg="#5b93d6")
s1.plate(I + "hook.jpg", y=TALL_Y)
s1.cam([(0.0, 1.12, 0, 640), (0.17, 1.12, 0, 640), (0.29, 1.16, 0, 60, "power3.out"), (2.8, 1.0, 0, 0, "power2.out")])
s1.flash(0.1, "#8ff0ff", 2)
s1.fromto(".cam", 0.15, 0.2, {"filter": "blur(26px)"}, {"filter": "blur(0px)"}, "power2.out")
s1.banner(["LINE ONE", "LINE TWO"], [0.9, 1.25])
D.sfx("whoosh", 0.0, 0.55); D.sfx("swish", 0.88, 0.5); D.sfx("swish", 1.23, 0.5)

# 2 ... next world
s2 = D.Scene("two", 2.8, 6.0)
s2.plate(I + "two.jpg")
s2.cam([(2.8, 1.0, 0, 0), (6.3, 1.08, 0, 0)])
s2.display([("BIG", "white"), ("NUMBER", "gold")], 540, 820, size=170, t=3.4, mode="wipe")
D.cut(s1, s2, 2.8)
D.sfx("boom", 3.4, 0.6)

# CTA last: retro TV + green URL pill (see build_example.py shot 14)
# ──────────────────────────────────────────────────────────────────────────────
D.build(music="assets/music/music.wav", music_vol=0.5)
