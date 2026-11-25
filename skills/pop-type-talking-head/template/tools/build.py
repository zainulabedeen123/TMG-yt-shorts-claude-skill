"""Pop Type + talking head: STARTER. Rewrite the three marked sections for each video (see build_example.py for a full one).
   python tools/build.py .
Read EDITING_GUIDELINES.md (Pop Type rules) and TALKING_HEAD.md (face layouts, B-roll, cut, voice) first."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pop as P
import beats as B
import face as FC

OUT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "."
VLEN = 30.0                     # th_reel.mp4 length printed by cut_face.py
DUR = round(VLEN + 2.5, 2)      # + end card
P.setup(OUT, "short", words="assets/words.json", dur=DUR)
FC.setup(VLEN)                  # FC.setup(VLEN, face_x=960, face_y=315) if the face is off-centre in the 1920x1080 source
say, wt = P.say, P.wt
_line = P.line
P.line = lambda *a, **k: _line(*a, **{"maxw": 800, **k})
FS = 84

# ================================================================= 1. POV box (optional; sets up the story, never repeats the voice)
FC.pov("POV: &lt;line one&gt;<br>&lt;line two&gt;")

# ================================================================= 2. face layouts + B-roll (one change per sentence)
FC.F(0, "full", 0); FC.push(0, 2.2); FC.ring("full", 0, 3.0); FC.bg(0, 3.2)
FC.F(3.0, "circle", 0.5); FC.ring("circ", 3.45, 6.0)
FC.broll("b1", "assets/broll/clip1.mp4", 2.98, 6.0, mstart=1.0)
# FC.F(6.0, "split", 0.5); FC.ring("card", 6.45, 9.0)      graphics scene on top (FC.top(scene, FC.SPLIT_TOP))
# FC.F(9.0, "full", 0.4); FC.ring("full", 9.35, 12.0); FC.bg(8.85, 12.2)
FC.F(VLEN - 0.3, "hide_c", 0.28)

# ================================================================= 3. scenes (words follow the voice: say(text, first_word_index))
s = FC.overlay("hook", 0, 3.0)
P.line(s, say("first words of the hook", 0), y=478, fs=FS, col="#fff")

base_ = FC.base("b1_bg", 2.7, 6.0, "navy")
s = FC.overlay("b1", 3.0, 6.0, y=FC.CARD_TOP, world="none", exit="fade")
P.line(s, say("the line over the B-roll", 5), y=478, fs=66, col="#fff", style="rise")

s = P.Scene("end", VLEN, DUR, world="black", enter=None, exit=None, drift=1.0)
B.endcard(s, VLEN + 0.1, "@TheMetaverseGuy", fs=58)

n, nsfx = P.build(music_vol=0.08)
FC.inject(OUT)
print("scenes:", n, "sfx:", nsfx)
print("music cuts:", ",".join(str(round(x.t0, 2)) for x in P.SCENES[1:]))
