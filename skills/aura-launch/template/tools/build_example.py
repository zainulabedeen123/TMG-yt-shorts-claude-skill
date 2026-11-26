"""The worked example: a 42 s launch video for "Brightdesk", a placeholder AI customer-support product.
Every beat of the reference is used once, in the reference's order. Don't edit this file; copy it to build.py.

  python tools/build_example.py . --fmt long        (or --fmt short / --fmt square)
"""
import sys, os, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aura as A, beats as B

ap = argparse.ArgumentParser(); ap.add_argument("out", nargs="?", default="."); ap.add_argument("--fmt", default="long")
a = ap.parse_args()
A.setup(a.out, fmt=a.fmt, words="assets/words.json", dur=42.0)
wi = A.wi

# 1-3  "You built something."  giant aura word -> reeded cloud -> pill -> dash
s = A.Scene("open", 0.0, 2.4, drift=1.03)
B.hero_cloud(s, "You", 0.0, "You built", 0.8, "something", 1.3, t_gone=2.38)

# 4  "A product."  full aura wipe + dots + phone + glass tiles
s = A.Scene("product", 2.4, 3.78, drift=1.05)
B.hero_device(s, "A product", wi(3), screen="dashboard", t_out=3.42)

# 5  "An idea worth talking about."  ring of cards + tags
s = A.Scene("idea", 3.78, 6.98, exit="collapse", drift=1.04)
B.card_ring(s, [("An", wi(5)), ("An idea", wi(6)), ("Worth talking about", wi(7))],
            tags=("Online Store", "Agency", "SaaS", "Coffee Shop", "App"))

# 6-7  "Now, you need every customer to feel it."  giant Now -> the o becomes the sphere, cities orbit
s = A.Scene("now", 6.98, 10.5, drift=1.12)
B.hero_globe(s, "Now", wi(10, 0.12), 7.95)

# 8  "Meet Brightdesk."  (the beat drops here)
s = A.Scene("meet", 10.5, 12.5, drift=1.03)
B.meet_logo(s, wi(18, 0.02), wi(19, 0.02))

# 9-10  "Drop in your help center and watch it get to work."
s = A.Scene("launch", 12.5, 16.0, drift=1.0)
B.launch(s, "acme.help", wi(21, 0.0), wi(26, 0.0), url="acme.help", flyer="rocket")

# 11  "Tickets, chats, emails, reviews."
s = A.Scene("features", 16.0, 19.75, drift=1.02)
B.feature_list(s, [("Tickets", wi(32)), ("Chats", wi(33)), ("Emails", wi(34)), ("Reviews", wi(35))], kinds=["tickets", "chat", "inbox", "reviews"])

# 12  "Answering customers on autopilot."
s = A.Scene("autopilot", 19.75, 22.5, drift=1.04)
B.autopilot(s, "Autopilot", wi(39, 0.0))

# 13  "All day, all night."
s = A.Scene("daynight", 22.5, 24.95, exit="shrink", drift=1.03)
B.day_night(s, [("All day", wi(40)), ("All night", wi(42))])

# 14  "Reading, sorting, replying."
s = A.Scene("wheel", 24.95, 27.9, drift=1.02)
B.wheel(s, ["Checking the inbox", "Triaging chats", "Reading tickets", "Sorting by urgency", "Replying in seconds", "Tagging bugs", "Updating the FAQ", "Closing tickets", "Translating chats", "Learning what works"],
        steps=[wi(45, 0.1), wi(46, 0.1), 27.05, 27.5])

# 15  (Then,)  grid builds
s = A.Scene("grid", 27.9, 29.05, drift=1.03)
B.grid_build(s, 28.28, 28.62)

# 16  "it finds what works"
s = A.Scene("gen", 29.05, 30.0, drift=1.02)
B.generating(s, "Resolving", wi(49, 0.05), [29.42, 29.64, 29.84])

# 17  "and does more of it."
s = A.Scene("wall", 30.0, 32.15, drift=1.0)
B.creative_wall(s)

# 18  "So while you focus on building your product,"
s = A.Scene("desk", 32.15, 35.15, drift=1.08)
B.desk_phone(s, "Inbox")

# 19  "your support team"
s = A.Scene("title", 35.15, 36.1, drift=1.02)
B.title_icons(s, [("Your", wi(65, 0.04), None), ("support", wi(66, 0.04), "robot"), ("team", wi(67, 0.04), "handshake")])

# 20  "runs itself."
s = A.Scene("counter", 36.1, 37.95, drift=1.03)
B.counter_bars(s, 61, 98, wi(68, 0.0), d=1.3, suffix="%")

# 21  "Try Brightdesk now."
s = A.Scene("end", 37.95, 42.0, drift=1.0)
B.end_url(s, A.brand("domain", "brightdesk.app"), wi(71, 0.1))

n, k = A.build(music_vol=0.3)
print(f"scenes: {n} sfx: {k}  ({A.FMT} {A.W}x{A.H}, {A.DUR}s)")
print("music: python tools/music.py assets/music/bed.wav 42.0 --drop 10.62 --stops 16.0,22.55,32.1 --break 27.85-30.0 --end 37.95")
