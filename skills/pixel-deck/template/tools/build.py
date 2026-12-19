"""Build script for THIS video. Rewrite the SCENES part per video (copy patterns from build_example.py).

  python tools/music.py assets/music/music.wav <DUR>
  python tools/build.py .
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deck as U, kit as K
from deck import Scene

out = sys.argv[1] if len(sys.argv) > 1 else "."
U.setup(out, accent="#ff6a2b")                      # dur defaults to the last word + 0.6 s; pass dur=<video length>
U.face(cx=540, eye_y=440, card_scale=1.45, close_scale=3.0, close_eye=0.35)   # from assets/face/probe.jpg (EDITING_GUIDELINES §3)

# ---------------------------------------------------------------- SCENES (one sentence = one scene; times from words.json)
s = Scene("hook", 0.0, 3.0)
s.title("Your Topic", t=0.04)
K.prompt_bar(s, 0.05, "Type the hook prompt here", y=370)
s.mascot([(0.4, 900, 370, "glasses")], scale=0.9)
s.exit("left", 3.0)

Scene("close", 3.0, U.DUR, layout="full")
# ---------------------------------------------------------------- end of SCENES

U.captions(fix={}, hide=[])
U.build(music="assets/music/music.wav", music_vol=0.3)
