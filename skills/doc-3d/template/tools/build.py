"""Starter build for a new Doc 3D video. Rewrite the SHOTS section per video; keep the shape:
one Scene per world, a camera that never stops, image planes at several depths, and one transition joining every pair.
    python tools/build.py .
Copy patterns from tools/build_example.py (every shot type, object and transition is used there).
Read EDITING_GUIDELINES.md first."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc3d as D

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
DUR = 30.0                      # = last word end + ~4.5 s CTA tail; music.py gets the same length
D.setup(OUT, dur=DUR)
I = "assets/img/"
ART = I + "artwork.jpg"; ART_A = 1.5     # the hero image and its width / height

# ── SHOTS ─────────────────────────────────────────────────────────────────────
# 1 hook: clouds roll away from a room, the hook stack builds word by word (red key word)
s1 = D.Scene("hook", 0.0, 2.6, bg="#1a1512")
s1.plate(I + "room.jpg", z=-2)
s1.cam([(0.0, dict(z=170, rotation=-1.6)), (2.6, dict(z=0, rotation=0), "power1.out")])
s1.hook([("What if", "lead", 0.0), ("Word", "key", 0.6), ("could become a", "mid", 1.0), ("Story?", "end", 1.6)], x=560, y=150)
s1.clouds(I + "clouds.jpg", 0.05, 0.6)

# 2 hard cut: a lamp-lit wall, the year types in over its red bar, then the hero frame swings in
s2 = D.Scene("wall", 2.6, 8.0, bg="#2a1c12")
s2.plate(I + "hallway.jpg")
s2.cam([(2.6, dict(z=0)), (8.3, dict(z=120))])
s2.year("1900", 540, 720, [2.75, 2.88, 3.01, 3.14], exit=3.9, z=5)
fr = s2.frame(ART, 299, 560, 420, ART_A, kind="gold")
s2.swing_in(fr, 4.0, 1.0)
s2.title(["TITLE", "HERE"], 540, 1170, 4.5, cps=13, size=104, z=10)
D.cut(s1, s2, 2.6)

# ... one world per sentence; CTA last: pull_back + scatter + letter_pop + card_hands + glass_pill (example shots 12-13)
# ──────────────────────────────────────────────────────────────────────────────
D.build(music="assets/music/music.wav", music_vol=0.5)
