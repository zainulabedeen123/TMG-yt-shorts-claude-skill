"""Pop Type build script for ONE video. Rewrite the SCENES section per video (see tools/build_example.py for a full one).

  python tools/build.py . [--fmt short|square|long]

Rules of thumb (template/EDITING_GUIDELINES.md has the full set):
  - one world per sentence; scenes 2-5 s; never two scenes in a row in the same world
  - a word appears ~0.08 s before it is spoken (say()/seq() do this); 2-5 words per line, at most 2 lines on screen
  - a whip needs the next scene to start WHIP (0.32 s) before the previous one ends; other exits are hard joins
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pop as P
import beats as B

OUT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "."
FMT = sys.argv[sys.argv.index("--fmt") + 1] if "--fmt" in sys.argv else "short"
DUR = 30.0                                  # voice length + ~2.4 s (prep.py prints it)
P.setup(OUT, FMT, words="assets/words.json", dur=DUR)
say, seq, wt = P.say, P.seq, P.wt
WHIP = 0.32
FS = 84

# ---------------------------------------------------------------- SCENES (absolute seconds)
s = P.Scene("hook", 0, 2.9, world="white", enter=None, exit="whip")
P.line(s, say("Hey I'm a motion designer", 0, hl={"motion": dict(flash=P.PINK), "designer": dict(flash=P.PINK)}), y=540, fs=FS)
P.emoji(s, "waving_hand", 230, 380, 84, 0.5)

s = P.Scene("name", 2.9 - WHIP, 5.0, world="sky", enter="whip", exit="fade")
P.line(s, say("my name is Krish", 5), y=540, fs=FS, col="#fff", style="rise", out=4.7)

s = P.Scene("end", 5.0, DUR, world="black", enter="fade", exit=None, drift=1.0)
B.endcard(s, 5.2, "@yourhandle")

n, nsfx = P.build(music_vol=0.22)
print("scenes:", n, "sfx:", nsfx)
print("music cuts:", ",".join(str(round(x.t0, 2)) for x in P.SCENES[1:]))
