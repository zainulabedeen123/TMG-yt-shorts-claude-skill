"""The worked example: "Small Business AI Builder Tour" AI-news Short (55.6 s, 9:16). Do not edit; copy into build.py.

  python tools/build_example.py .
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cn as N, beats as B

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
DUR = 55.6
N.setup(OUT, words="assets/words.json", dur=DUR)
N.face(cx=962, eye_y=335, card_scale=1.13, close_scale=2.25, close_eye=0.36)

# ------------------------------------------------------------------ 1. hook (canvas): headline + app card
s = N.Scene("hook", 0.0, 4.26, world="canvas")
N.title(s, [("AI", 0.05), ("Builder", 0.25), ("Tour", 0.45)], "Coming to London", y=150, t_hl=0.75)
p = N.panel(s, t=0.1, rect=(108, 430, 864, 520), icons=("assets/img/mascot.svg", "assets/img/tile.svg"))
B.appcard(p, "my-ai-tool", "https://my-ai-tool.app/demo", button="Launch", t_type=0.5, t_click=1.9,
          results=[dict(label="Demo", icon="✓", sub1="works", sub2="in a demo", emoji="▶", color="green", t=1.22),
                   dict(label="Launch", icon="✕", sub1="not ready", sub2="nowhere near", emoji="🚀", color="orange", t=3.32)])
N.CAP_Y["canvas"] = 1035

# ------------------------------------------------------------------ 2. the event page (dark)
s = N.Scene("event", 4.26, 7.34, world="dark")
p = N.panel(s, t=4.26)
B.browser(p, "bluehost.com/ai-builder-tour", page=B.event_page("assets/img/bluehost_white.svg", "#196bde", "Small Business AI Builder Tour",
                                                               "London · Plexal", "assets/img/plexal_space.jpg", "Register"), scroll=(6.3, 7.2, 160))
N.zoom(p, 4.98, 1.3, 40, 230, dur=0.55, back=6.2)

# ------------------------------------------------------------------ 3. date + venue (canvas)
s = N.Scene("details", 7.34, 13.58, world="canvas")
p = N.panel(s, t=7.34)
B.plan(p, "Event details", rows=[dict(tag="Date", icon="📅", color="blue", text="1 December 2026", sub="one day, in person", t=7.6),
                                 dict(tag="Event", icon="✦", color="violet", text="AI Builder Tour", sub="Small Business edition", t=8.86),
                                 dict(tag="Venue", icon="📍", color="orange", text="Plexal", sub="innovation centre", thumb="assets/img/plexal_space.jpg", t=10.72),
                                 dict(tag="Where", icon="🏟", color="slate", text="Queen Elizabeth Olympic Park", sub="Stratford, London", t=11.7)])

# ------------------------------------------------------------------ 4. lonely (dark)
s = N.Scene("lonely", 13.58, 16.7, world="dark")
p = N.panel(s, t=13.58)
B.media(p, "assets/broll/night_dev.mp4", chip="1 builder online", chip_t=15.96)

# ------------------------------------------------------------------ 5. 20 browser tabs (canvas)
s = N.Scene("tabs", 16.7, 23.0, world="canvas")
p = N.panel(s, t=16.7, white=True)
proto = ('<div style="padding:40px 40px;font-family:IT,sans-serif;color:#111"><div style="font-size:44px;font-weight:800;letter-spacing:-0.02em">My prototype</div>'
         '<div style="margin-top:20px;height:240px;border-radius:16px;background:repeating-linear-gradient(45deg,#f1f1f1 0 18px,#e8e8e8 18px 36px)"></div>'
         '<div style="margin-top:22px;display:flex;gap:14px"><div style="flex:1;height:70px;border-radius:12px;background:#111;color:#fff;font-size:28px;font-weight:800;text-align:center;line-height:70px">Generate</div>'
         '<div style="flex:1;height:70px;border-radius:12px;border:2px solid #ddd;font-size:28px;font-weight:700;text-align:center;line-height:70px;color:#888">Settings</div></div>'
         '<div style="margin-top:22px;padding:18px 22px;border-radius:12px;background:#fde8e8;color:#b42318;font-size:26px;font-weight:700">Error 500: something went wrong</div></div>')
B.browser(p, "localhost:3000", page=proto, tabs=(20, 19.66, 20.84, "My prototype"))

# ------------------------------------------------------------------ 6. what's the problem? (dark)
s = N.Scene("diagnose", 23.0, 29.44, world="dark")
p = N.panel(s, t=23.0)
B.appcard(p, "launch-check", "Why isn't my AI tool ready?", button="Check", t_type=23.1, t_click=23.35, cps=40,
          results=[dict(label="Code", sub1="your code", emoji="&lt;/&gt;", color="orange", t=23.5),
                   dict(label="Offer", sub1="your offer", emoji="£", color="violet", t=24.24),
                   dict(label="Hosting", sub1="your setup", emoji="☁", color="blue", t=25.24),
                   dict(label="Testing", sub1="nobody yet", emoji="?", color="slate", t=27.7)])

# ------------------------------------------------------------------ 7. other builders (canvas)
s = N.Scene("builders", 29.44, 33.72, world="canvas")
p = N.panel(s, t=29.44)
B.media(p, "assets/broll/audience.mp4", chip="Builders in the room", chip_t=31.4)

# ------------------------------------------------------------------ 8. stuck -> fixed (dark)
s = N.Scene("stuck", 33.72, 39.4, world="dark")
p = N.panel(s, t=33.72)
B.plan(p, "Stuck → fixed", bar=("2 weeks stuck", "orange", "10 min", "violet", 0.86), bar_t=36.48,
       rows=[dict(tag="Stuck", icon="⏸", color="orange", text="2 weeks on one problem", sub="the thing you've been stuck on", t=35.76),
             dict(tag="Talk", icon="💬", color="violet", text="10-minute conversation", sub="with another builder", t=38.14),
             dict(tag="Fixed", icon="✓", color="green", text="Back to shipping", sub="problem solved", t=38.85)])

# ------------------------------------------------------------------ 9. prize (canvas)
s = N.Scene("prize", 39.4, 45.22, world="canvas")
p = N.panel(s, t=39.4)
B.prize(p, "Prize for a real business problem", 7500, pre="£", t_count=43.7, count_d=0.9,
        sub="Build it with AI. Apply. Win.", button="Apply", t_click=44.5, done="Applied ✓", img="assets/broll/workshop.mp4")

# ------------------------------------------------------------------ 10. sign-off (close-up)
N.Scene("signoff", 45.22, 49.35, world="close")

# ------------------------------------------------------------------ 11. end card (navy)
s = N.Scene("end", 49.35, DUR, world="navy")
B.endcard(s, "Building with AI?", "Meet the other builders", "Join the", "AI Builder Tour",
          card=dict(img="assets/img/plexal_space.jpg", brand="Bluehost · Small Business", title="Small Business AI Builder Tour",
                    url="Registration link below", desc="1 December 2026 at Plexal, Queen Elizabeth Olympic Park, London. Apply to win £7,500.",
                    stats=[("1 Dec", "2026"), ("London", "Plexal"), ("£7,500", "prize")], button="REGISTER"),
          logo="assets/img/plexal.svg")

# ------------------------------------------------------------------ captions: every spoken word
N.captions(accent=[(5, 6), 25, (32, 34), (69, 71), 94, (106, 107), (133, 135), 153, 159],
           script=[44, 57, 115],
           fix={153: "£7,500", 154: "", 66: "working", 65: "half-"}, joins=[66], hide=[(49.35, 99)])
N.build(music="assets/music/end.wav", music_t=round(49.35 - 0.5, 3), music_vol=0.55)
