"""The worked example: "Small Business AI Builder Tour" event Short (55.6 s, 9:16). Do not edit; copy into build.py.

  python tools/build_example.py .
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cs as N, beats as B

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
DUR = 55.6
N.setup(OUT, words="assets/words.json", dur=DUR)
N.brand(name="AI Builder Tour", accent="#D97757")
N.face(cx=956, eye_y=330, full_scale=1.85, full_eye=0.31, split_scale=1.1, split_eye=1210)

# 1. hook: full frame
N.Scene("hook", 0.0, 1.04, world="face")

# 2. the problem: wordmark card types the tool's address (split)
s = N.Scene("demo", 1.04, 4.26, world="split")
c = N.card(s, 1.04, rect=(60, 210, 960, 520), kind="cream")
B.wordmark(c, "my-ai-tool.app", t=1.2, cps=12, size=104, weight=700, ls=0.0)

# 3. the event exists: header + venue photo card (split)
s = N.Scene("event", 4.26, 7.34, world="split")
N.header(s)
c = N.card(s, 4.26)
B.media(c, "assets/img/plexal_space.jpg")

# 4. the details tick in on a connector (panel)
s = N.Scene("details", 7.34, 13.58, world="panel")
N.header(s, title="Save the date")
B.checklist(s, [("1 December 2026", 7.6), ("Small Business AI Builder Tour", 8.86),
                ("Plexal, London", 10.72), ("Queen Elizabeth Olympic Park", 11.7)], y=600, gap=96)
c = N.card(s, 10.72, rect=(60, 1000, 960, 330))
B.media(c, "assets/img/plexal_space.jpg", pos="50% 70%")
s.cap_y = 1430

# 5. lonely: full-bleed b-roll with big words
s = N.Scene("lonely", 13.58, 16.7, world="broll")
B.broll(s, "assets/broll/night_dev.mp4", (50, 57), tint=(56, 57))

# 6. full frame
N.Scene("idea", 16.7, 19.28, world="face")

# 7. 20 browser tabs: phone list (panel)
s = N.Scene("tabs", 19.28, 23.0, world="panel")
tabs = [("How to deploy an AI app", "#4f7cff"), ("Error 500 fix???", "#e5484d"), ("Pricing page ideas", "#22a06b"),
        ("Best hosting for side projects", "#7B5CFF"), ("Is my prompt wrong", "#f5a524"), ("Stripe test mode", "#635bff"),
        ("Why is it slow", "#0ea5e9")]
B.phone(s, "20 tabs open", [dict(text=t, glyph="●", color=c, t=19.66 + k * 0.16) for k, (t, c) in enumerate(tabs)], t=19.28, y=110, h=1160)
s.cap_y = 1430

# 8. what's the problem: icon grid on a gradient card (split)
s = N.Scene("diagnose", 23.0, 29.44, world="split")
c = N.card(s, 23.0, rect=(60, 60, 960, 790))
B.icon_grid(c, [dict(glyph="</>", label="Your code", color="#111", t=23.5),
                dict(glyph="£", label="Your offer", color="#22a06b", t=24.24),
                dict(glyph="☁", label="Hosting", color="#4f7cff", t=25.24),
                dict(glyph="?", label="Testing", color="#e5484d", t=27.7)], cols=2, size=210)

# 9. other builders: b-roll in the split card
s = N.Scene("builders", 29.44, 33.72, world="split")
N.header(s, title="Talk to builders")
c = N.card(s, 29.44, rect=(60, 210, 960, 640))
B.media(c, "assets/broll/audience.mp4", push=(1.0, 1.05))

# 10. stuck -> fixed: chat card + bars (panel)
s = N.Scene("stuck", 33.72, 39.4, world="panel")
N.header(s, title="Stuck → fixed")
c = N.card(s, 33.72, rect=(60, 560, 960, 300), kind="dark")
B.chat(c, [dict(who="You", text="I've been stuck on this for two weeks.", color="#5b8def", t=35.76),
           dict(who="Another builder", text="Oh, I hit that too. Try this.", color="#D97757", t=38.14)])
c2 = N.card(s, 36.3, rect=(60, 890, 960, 290))
B.bars(c2, "Time to fix", [dict(label="Alone", text="2 weeks", frac=0.96, color="#f28c6b", t=36.6),
                          dict(label="Together", text="10 min", frac=0.1, color=N.TINT, t=38.3)])
s.cap_y = 1420

# 11. the prize: plan cards (split)
s = N.Scene("prize", 39.4, 45.22, world="split")
B.pricing(s, [dict(name="Build it", price="with AI", note="a real business problem", lines=["Small business", "Any tool"], t=39.84),
              dict(name="Win", price="£0", note="prize for the best build", lines=["Apply below"], button="Apply", dark=True, t=42.7,
                   count=(0, 7500, "£", "", 43.7, 0.9), click=44.6)], y=130, h=660)

# 12. sign-off: full frame
N.Scene("signoff", 45.22, 49.35, world="face")

# 13. end card (panel, no captions)
s = N.Scene("end", 49.35, DUR, world="panel")
s.nocaps = True
B.endcard(s, "See you there", "assets/img/plexal_space.jpg",
          [("1 December 2026", 49.9), ("Plexal, Queen Elizabeth Olympic Park", 50.3), ("Apply to win £7,500", 50.7)],
          "Register: link below", t_click=52.6, sub="Small Business AI Builder Tour · London")

# captions: every spoken word, phrase by phrase on white pills
N.captions(tint=[(5, 6), 11, 25, (31, 34), (39, 40), 44, (69, 71), 82, 84, 86, 94, 107, (126, 127), (133, 135), (153, 154), 160],
           fix={153: "£7,500", 154: "", 65: "half-working", 66: "", 133: "10-minute", 134: ""})
N.build(music="assets/music/bed.wav", music_db=-18)
