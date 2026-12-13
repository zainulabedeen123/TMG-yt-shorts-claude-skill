"""Canvas News build script: REWRITE the SCENES section for each video (copy patterns from build_example.py).

  python tools/build.py .

Rules (template/EDITING_GUIDELINES.md has the full rulebook):
- One sentence = one world. Alternate canvas (face card + panel) and dark (product demo, tall panel); never two dark in a row.
- Every scene's panel enters on the sentence's first word (panel(s, t=s.t0)).
- The hook is canvas with a title stack (title()) + a landscape panel at rect=(108, 430, 864, 520).
- The sign-off is "close"; the video ends on a navy endcard() with the music.
- Times are absolute seconds; take them from assets/words.json (prep.py printed them with their index).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cn as N, beats as B

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
DUR = 30.0                      # face length (prep.py printed it) + about 6.2 s of end card
N.setup(OUT, words="assets/words.json", dur=DUR)
N.face(cx=960, eye_y=335, card_scale=1.13, close_scale=2.25)   # eye point from assets/face/probe.jpg

# ============================================================== SCENES (rewrite)
s = N.Scene("hook", 0.0, 4.0, world="canvas")
N.title(s, [("Headline", 0.05), ("words", 0.3)], "Highlighted line", y=150)
p = N.panel(s, t=0.1, rect=(108, 430, 864, 520), icons=("assets/img/mascot.svg", "assets/img/tile.svg"))
B.media(p, "assets/broll/clip.mp4")

s = N.Scene("demo", 4.0, 8.0, world="dark")
p = N.panel(s, t=4.0)
B.browser(p, "example.com", img="assets/img/screenshot.png", scroll=(5.0, 7.0, 300))

# ... one scene per sentence ...

N.Scene("signoff", 20.0, 23.8, world="close")
s = N.Scene("end", 23.8, DUR, world="navy")
B.endcard(s, "Want the next one?", "Follow for daily AI news", "Join", "the newsletter",
          card=dict(img="assets/img/screenshot.png", brand="Daily AI news", title="Title", url="link below", desc="One line.",
                    stats=[("1", "a"), ("2", "b"), ("3", "c")], button="SUBSCRIBE"), logo="assets/img/tile.svg")

# ============================================================== captions + build
N.captions(accent=[], script=[], fix={}, hide=[(23.8, 999)])
N.build(music="assets/music/end.wav", music_t=round(23.8 - 0.5, 3), music_vol=0.55)
