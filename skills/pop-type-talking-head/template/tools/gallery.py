"""Gallery: renders the recipes the worked example does not use (or uses differently), without a voice,
so a new beat can be checked on its own. Times are hand-set.

  python tools/gallery.py . [--fmt short|square|long]   then  npx hyperframes snapshot / render as usual

calendar (dot -> date circle, week bar, rows, "?")  |  stepper as a $ goal  |  orbit with emoji icons
letters line + flash cuts  |  slam -> dot -> calendar hand-off
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pop as P
import beats as B

OUT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "."
FMT = sys.argv[sys.argv.index("--fmt") + 1] if "--fmt" in sys.argv else "short"
P.setup(OUT, FMT, words=None, dur=17.0)
w = lambda text, t0, step=0.28, **o: [(x, round(t0 + i * step, 2), o) for i, x in enumerate(text.split())]

s = P.Scene("g_steps", 0, 3.4, world="white", enter=None, exit="zoom")
B.stepper(s, 0.1, 1000, frm=960, t_count=0.4, d_count=1.0, label="video editing", t_label=1.5, lo="$0", hi="$1000", t_glow=1.6, fill_from=0.7)

s = P.Scene("g_orbit", 3.4, 6.6, world="mist", enter=None, exit=None)
B.orbit(s, 3.5, "challenging myself", ["emo:rocket", "emo:fire", "emo:light_bulb", "emo:trophy", "emo:money_bag", "emo:bullseye", "emo:gem_stone", "emo:sparkles"],
        t_type=3.7, out=6.2)

s = P.Scene("g_slam", 6.6, 8.75, world="white", enter=None, exit=None, drift=1.0)
B.slam(s, w("until I land my first client", 6.65, 0.22)[3:], fs=118, box_t=7.95, dot_t=8.72)

s = P.Scene("g_cal", 8.72, 12.4, world="white", enter=None, exit=None, drift=1.0)
B.calendar(s, 8.72, start=15, q_t=11.4, out=11.95)

s = P.Scene("g_letters", 12.4, 17.0, world="black", enter=None, exit=None, drift=1.0)
a = P.line(s, w("I'll keep", 12.5, 0.3, style="letters") + [("making", 13.1, dict(style="letters", col=P.CORAL))], y=540, fs=96, col="#fff", out=14.3)
B.flash(s, 13.4, 0.05, "white", text=a[:2], text_col=P.INK)
B.endcard(s, 14.6, "@yourhandle")

n, nsfx = P.build(music=None, voice=None)
print("gallery scenes:", n, "sfx:", nsfx)
