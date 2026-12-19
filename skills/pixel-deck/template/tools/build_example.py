"""The worked example ("AI Code Review", 48.4 s). Do not edit: copy it to build.py and rewrite per video.

  python tools/build_example.py .
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deck as U, kit as K
from deck import Scene, W

out = sys.argv[1] if len(sys.argv) > 1 else "."
U.setup(out, dur=48.43, accent="#ff6a2b")
U.face(cx=548, eye_y=445, card_scale=1.45, close_scale=3.0, close_eye=0.35)
GH, HV = "assets/img/github_mark.png", "assets/img/harvard_arms.png"
CR = "assets/img/coderabbit_mark.svg"
MS = 0.9

# 1 -- "AI writes your code in seconds" : prompt bar -> send -> tree -> file chips -> editor
s = Scene("hook", 0.0, 2.5)
s.title("AI Coding", t=0.04)
pb, send, bot = K.prompt_bar(s, 0.05, "Build me a checkout page", y=370, send_at=1.0, cps=30)
s.cursor([(0.45, 760, 560), (0.95, send[0] - 8, send[1] - 4), (1.6, 820, 720)], click_at=[0.98])
xs = K.chips(s, 1.32, ["checkout.tsx", "api.ts", "db.sql"], y=610)
U.connector(s, 540, bot, xs, 610, 1.1)
K.editor(s, 1.4, [(0, [("export ", K.PY["kw"]), ("function ", K.PY["kw"]), ("Checkout", K.PY["fn"]), ("() {", K.PY["tx"])]),
                  (1, [("const ", K.PY["kw"]), ("cart = ", K.PY["tx"]), ("useCart", K.PY["fn"]), ("()", K.PY["tx"])]),
                  (1, [("return ", K.PY["kw"]), ("<Pay total={cart.sum} />", K.PY["st"])])],
         y=736, h=230, fname="checkout.tsx", enter="rise", t_lines=[1.6, 1.8, 2.0])
s.mascot([(0.3, 900, 370, "hardhat")], scale=MS)
s.exit("left", 2.5)

# 2 -- "so why are we not shipping any faster?" : a flat release chart
s = Scene("speed", 2.5, 5.4)
s.title("Shipping Speed", t=2.53)
lc, end = K.line_chart(s, 2.5, "Releases per month", "Before and after AI tools", [0.4, 0.42, 0.39, 0.41, 0.4, 0.41],
                       y=380, h=500, labels=["Jan", "Feb", "Mar", "Apr", "May", "Jun"], draw_at=3.0, value=("Flat", U.RED), enter="right")
s.mascot([(3.1, 220, 380, "none"), (4.75, 880, 380, "question")], scale=MS)
s.exit("flip", 5.4)

# 3 -- "Harvard researchers checked 718 companies"
s = Scene("harvard", 5.4, 8.0)
s.title("Harvard Research", t=5.45, logo=HV, size=84)
K.stat_card(s, 5.5, None, "Researchers checked", 718, "companies", "a big study, not a hunch", y=390, h=430, count_at=6.35, hl_at=7.45)
s.mascot([(5.95, 880, 390, "glasses")], scale=MS)
s.exit("left", 8.0)

# 4 -- "30% more code but no more software shipped"
s = Scene("output", 8.0, 13.5)
s.title("The Result", t=8.03)
K.bars(s, 8.0, [("Code written", 0.72, U.GREEN, "+30%", 9.0, "chk"), ("Software shipped", 0.0, U.RED, "+0%", 11.6, "dash")],
       y=390, h=470, title="With AI coding tools", enter="right")
s.mascot([(8.6, 230, 390, "marker"), (12.1, 880, 390, "question")], scale=MS)

# 5 -- "Why?" (full close-up)
Scene("why", 13.5, 14.15, layout="full")

# 6 -- "getting that AI written code through review took 49% longer"
s = Scene("review", 14.15, 18.5)
s.title("Code Review", t=14.18, pill=(GH, "GitHub"))
pr, st = K.pr_card(s, 14.3, "acme / web-app", "Add AI-written checkout flow", 482, "2,431", "112", "Review required", "3 days",
                   y=380, h=420, status_at=16.0)
U.tag(s, "49% Longer", 690, 845, 16.75, size=64, rot=-4)
s.cursor([(15.6, 820, 940), (16.0, st[0] + 120, st[1] + 10)], click_at=[16.05])
s.mascot([(14.8, 230, 380, "laptop")], scale=MS)
s.exit("left", 18.5)

# 7 -- "tools like CodeRabbit where AI can review the code as well"
s = Scene("rabbit", 18.5, 23.6)
s.title("CodeRabbit", t=18.53, logo=CR, size=88)
K.comments(s, 18.5, CR, "CodeRabbit", [("Possible null on user.id: add a guard", 21.55), ("Unused import in api.ts", 22.25), ("Tests cover the new flow", 22.95)],
           y=380, h=560, enter="right")
s.mascot([(19.2, 880, 380, "magnifier")], scale=MS)
s.exit("flip", 23.6)

# 8 -- "but that's like AI checking the AI's code"
s = Scene("loop", 23.6, 26.8)
s.title("AI Checks AI", t=23.63)
K.tiles(s, 23.7, [(f'<span style="font-family:JetBrains Mono,monospace;font-weight:800;color:{U.ACCENT}">&lt;/&gt;</span>', "AI writes", 25.05),
                  ('<span style="font-family:IT;font-weight:800;color:#2f6fe4">AI</span>', "AI reviews", 26.1)], y=420, h=380)
s.mascot([(24.3, 540, 420, "none"), (26.35, 540, 420, "question")], scale=MS)
s.exit("left", 26.8)

# 9 -- "if no human reads it, who is responsible when it breaks"
s = Scene("blame", 26.8, 30.8)
s.title("Who's Responsible?", t=26.83, size=80)
K.rows_card(s, 26.8, "Production is down", [("Written by", "AI", None, 27.2), ("Reviewed by", "AI", None, 27.5),
                                              ("Read by a human", "Nobody", "dash", 27.85), ("Responsible", "?", None, 29.2)],
            y=380, h=520, enter="right", tone="alert")
s.mascot([(27.3, 880, 380, "question"), (30.4, 230, 380, "siren")], scale=MS)

# 10 -- "writing code is not the skill anymore..." (full close-up)
Scene("skill", 30.8, 35.5, layout="full")

# 11 -- "but reading and reviewing code is a skill that is more in demand now"
s = Scene("demand", 35.5, 39.9)
s.title("The New Skill", t=35.53)
br = K.bars(s, 35.5, [("Writing code", 0.3, "#9aa0aa", "AI", 36.0, None), ("Reading & reviewing code", 0.92, U.GREEN, "You", 36.75, "chk")],
            y=380, h=470, title="What teams need now", enter="right")
s.cursor([(37.0, 820, 950), (37.45, 700, 700)], click_at=[37.5])
U.sel_box(s, U.CARD_X0 + 18, 380 + 268, U.CARD_X1 - U.CARD_X0 - 36, 150, 37.55)
U.tag(s, "In Demand", 700, 885, 38.95, size=64, rot=-4)
s.mascot([(36.2, 880, 380, "flag")], scale=MS)

# 12 -- full close-up, CTA
s = Scene("cta", 39.9, 48.43, layout="full")
U.cta(s, "Comment", [(44.05, "READ"), (46.12, "MERGE")], y=1250, word_at=43.38)

U.captions(fix={50: "CodeRabbit", 51: "", 13: "faster?"}, hide=[(43.3, 48.5)])
U.build(music="assets/music/music.wav", music_vol=0.3)
