"""Aura Launch build script for ONE video. Rewrite the SCENES section per video (tools/build_example.py is a full one).

  python tools/build.py . [--fmt long|short|square]

Rules of thumb (template/EDITING_GUIDELINES.md has the full set):
  - one beat (recipe) per phrase, 1-3.5 s each, in roughly the reference's order: hook -> product -> problem ->
    reveal (logo on the beat drop) -> how it works -> features -> proof -> payoff -> URL
  - scenes butt-join (next t0 = previous t1); the recipes' own morphs and the Scene exits do the transitions
  - on-screen text is the key words only, never full captions; use the user's wording and product name
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aura as A
import beats as B

OUT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "."
FMT = sys.argv[sys.argv.index("--fmt") + 1] if "--fmt" in sys.argv else "long"
DUR = 30.0                                   # voice length + ~2.2 s for the URL end card (prep.py prints it)
A.setup(OUT, FMT, words="assets/words.json", dur=DUR)     # brand.json (name, domain, logo) is read automatically
wi, wt = A.wi, A.wt

# ---------------------------------------------------------------- SCENES (absolute seconds)
s = A.Scene("open", 0.0, 2.4)
B.hero_cloud(s, "You", 0.0, "You built", 0.8, "something", 1.3, t_gone=2.38)

s = A.Scene("meet", 2.4, 4.6)
B.meet_logo(s, 2.5, 2.9)

s = A.Scene("end", 4.6, DUR, drift=1.0)
B.end_url(s, A.brand("domain", "yourproduct.com"), 5.0)

n, nsfx = A.build(music_vol=0.3)
print("scenes:", n, "sfx:", nsfx)
print("music: python tools/music.py assets/music/bed.wav", DUR, "--drop <product-name time> --end <URL time>")
