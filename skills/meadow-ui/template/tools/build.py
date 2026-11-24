"""Build script for ONE video in the Meadow UI style. Rewrite the CAPTIONS and SCENES sections per video.
tools/build_example.py is the full worked example: copy patterns from it.

  python tools/build.py . [--fmt short|long]

Rules of thumb (details in EDITING_GUIDELINES.md):
- Times are absolute video seconds. Take them from words.json: M.wt("word", after_index) or M.WORDS[i]["s"].
- A whip scene change: next Scene starts 0.2 s before the previous one ends (t0 = prev.t1 - 0.2).
- Every scene change also re-frames the wallpaper: M.wall(prev.t1 - 0.34, frac).
- One caption per sentence (two or three for long sentences). Blue = one or two key words.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meadow as M
import beats as B

OUT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "."
FMT = "long" if "--fmt" in sys.argv and sys.argv[sys.argv.index("--fmt") + 1] == "long" else "short"
DUR = 30.0                                   # voice length + ~2.2 s for the end card (prep.py prints it)
L = M.setup(OUT, FMT, words="assets/words.json", dur=DUR)
SHORT = FMT == "short"
wt = M.wt
AV = "assets/img/avatar.jpg"
CY_ISL = 290 if SHORT else 128               # caption top when the island pill is showing

# ---------------------------------------------------------------- CAPTIONS (script wording, spoken timing)
ptr = [0]
def say(text, **kw):
    n = len(text.split()); i0 = ptr[0]
    M.caption(i0, i0 + n, text, **kw); ptr[0] = i0 + n
    return i0

# the hook builds its own words (here words 0..8); captions start after them
ptr[0] = 9
say("...", theme="dark", y=CY_ISL, flip=3.4)          # TODO: the rest of the first sentence (white, turns dark at the curtain)
# say("Second sentence with one key word.", blue=(3,))

# ---------------------------------------------------------------- SCENES
ISL = ("agent", "App name", "Doing something…")
B.hook("hook", 0, 3.75,
       ("Lead words here", [M.WORDS[i]["s"] - 0.05 for i in range(0, 3)]),
       ("hero words", [M.WORDS[i]["s"] - 0.05 for i in range(3, 5)]),
       ("small line", [M.WORDS[i]["s"] - 0.05 for i in range(5, 9)]),
       AV, small_icon="sparkle", island_spec=ISL)

s = M.Scene("s2", 3.4, 8.0, enter=None)
B.island(s, 3.33, ISL)
# ... one beat recipe per scene: B.composer / B.browser / B.tiles / B.connect / B.dock_remove / B.editor / B.layers / ...
M.wall(7.66, 0.55)

# ... more scenes ...

B.endcard("end", DUR - 2.4, DUR, AV, "@handle")

if __name__ == "__main__":
    n = M.build()
    print("format:", FMT, "scenes:", n[0], "captions:", n[1], "sfx:", n[2])
    print("music cuts:", ",".join(str(round(sc.t1 - 0.34, 2)) for sc in M.SCENES if sc.exit == "whip"))
