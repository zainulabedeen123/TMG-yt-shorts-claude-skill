"""Your video's build script. Rewrite the SCENES part (copy patterns from build_example.py), then:

  python tools/build.py .
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cs as N, beats as B

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
DUR = 30.0                                    # last word end + about 6 s for the end card
N.setup(OUT, words="assets/words.json", dur=DUR)
N.brand(name="Your Product", accent="#D97757")   # icon="assets/img/logo.svg" for a real logo
N.face(cx=960, eye_y=335)                     # the point between the eyes in assets/face/probe.jpg

# ------------------------------------------------------------------ SCENES (one sentence = one world)
N.Scene("hook", 0.0, 2.0, world="face")

s = N.Scene("what", 2.0, 6.0, world="split")
N.header(s)
c = N.card(s, 2.0)
B.media(c, "assets/img/screenshot.png")

s = N.Scene("how", 6.0, 12.0, world="panel")
N.header(s, title="How it works")
B.checklist(s, [("Step one", 6.4), ("Step two", 8.0), ("Step three", 9.6)])

N.Scene("signoff", 12.0, 24.0, world="face")

s = N.Scene("end", 24.0, DUR, world="panel")
s.nocaps = True
B.endcard(s, "Try it today", "assets/img/screenshot.png", [("Free to start", 24.5)], "Link below", t_click=27.0)

# ------------------------------------------------------------------ captions + build
N.captions(tint=[], fix={})
N.build(music="assets/music/bed.wav", music_db=-18)
