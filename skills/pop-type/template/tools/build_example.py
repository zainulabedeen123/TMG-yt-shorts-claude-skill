"""Worked example: "Did you know your AI can be hacked?" in the Pop Type style.
Do not edit; copy it to tools/build.py for a new video and rewrite the SCENES section.

  python tools/build_example.py . [--fmt short|square|long]
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pop as P
import beats as B

OUT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "."
FMT = sys.argv[sys.argv.index("--fmt") + 1] if "--fmt" in sys.argv else "short"
P.setup(OUT, FMT, words="assets/words.json", dur=56.0)
say, seq, wt = P.say, P.seq, P.wt
WHIP = 0.32                     # whip overlap: the next scene starts this long before the previous one ends
FS = 84                         # main type size on the 1080 stage (lines shrink to fit 900 px)

# ---------------------------------------------------------------- 1. hook: white, words pop in with emoji
s = P.Scene("hook", 0, 2.92, world="white", enter=None, exit="whip")
P.line(s, say("Did you know your AI", 0, hl={"AI": dict(flash=P.PINK)}), y=478, fs=FS, flash=None)
P.line(s, say("can be hacked", 5, hl={"hacked": dict(col=P.PINK)}), y=590, fs=FS + 8)
P.emoji(s, "robot", 205, 330, 92, 0.75)
P.emoji(s, "unlocked", 880, 320, 84, 1.15)
P.emoji(s, "face_screaming_in_fear", 215, 730, 88, 1.7)
P.emoji(s, "warning", 860, 745, 80, 1.95)

# ---------------------------------------------------------------- 2. sky: soft rise + sparkles
s = P.Scene("sky", 2.92 - WHIP, 5.05, world="sky", enter="whip", exit="fade")
P.line(s, say("with one sentence", 8), y=430, fs=FS, col="#fff", style="rise", out=4.75)
P.line(s, say("that you will never even see?", 11, hl={"see?": dict(col="#0b2a6b")}), y=548, fs=FS, col="#fff", style="rise", out=4.75)
for (x, y, sz, t) in ((200, 330, 34, 2.7), (880, 320, 46, 2.85), (170, 650, 40, 3.0), (900, 660, 56, 3.1)):
    P.sparkle(s, x, y, sz, t, out=4.85)

# ---------------------------------------------------------------- 3. orbit: the agent reads everything
s = P.Scene("orbit", 4.75, 8.02, world="mist", enter="fade", exit=None, drift=1.06)
B.orbit(s, 4.85, "AI agent", ["mail", "browser", "notes", "calendar", "terminal", "chat", "key", "card", "stocks", "list", "lock", "alarm"],
        t_type=wt("AI", 17) - 0.1, retype=[(wt("instructions", 20) - 0.15, "your instructions"), (wt("text", 24) - 0.1, "or the text it reads?")],
        out=7.62)

# ---------------------------------------------------------------- 4. amber: typed behind a glowing caret
s = P.Scene("amber", 8.02, 11.32, world="amber", enter=None, exit="glitch", next_world="navy", drift=1.03)
B.caret_type(s, say("so attackers hide the instruction inside of a page.", 29, lead=0.02), fs=76, erase=11.0, t_caret=8.04)

# ---------------------------------------------------------------- 5. navy: AI composer + dropdown
s = P.Scene("brave", 11.32, 14.05, world="navy", enter=None, exit="fade", drift=1.02)
B.composer(s, 11.32, say("Brave's researchers hid one", 38, lead=0.04),
           menu=[("in a", wt("in", 42) - 0.05), ("Reddit", wt("reddit", 44) - 0.05), ("comment.", wt("comment", 45) - 0.05)], t_menu=12.55)

# ---------------------------------------------------------------- 6. segmented control, zoom-whip, iris
s = P.Scene("click", 13.78, 16.25, world="navy", enter="fade", exit="iris", next_world="white", drift=1.0)
B.segmented(s, 13.85, [("One click", wt("One", 46) - 0.05), ("Summarize", wt("summarize", 49) - 0.05), ("this page", wt("page", 51) - 0.08)],
            zoom_t=15.5)

# ---------------------------------------------------------------- 7. iMessage: what the AI did
s = P.Scene("imsg", 16.25, 21.95, world="white", enter=None, exit="push", drift=1.08)
B.imessage(s, 16.25, [say("and the AI opened Gmail,", 52, lead=0.04),
                      say("copied a login code", 57, lead=0.04),
                      say("and pasted it back to them.", 61, lead=0.04)], receipt="Read 3:15 PM")

# ---------------------------------------------------------------- 8. stepper: 341 fake skills
s = P.Scene("count", 21.95, 25.05, world="white", enter=None, exit="zoom", drift=1.0)
B.stepper(s, 22.0, 341, frm=0, t_count=wt("341", 70) - 0.1, d_count=0.85, suf="", label="fake skills", t_label=wt("fake", 71) - 0.05,
          lo="2026", hi="ClawHub", t_glow=wt("were", 70) - 0.6, push=1.55, fill_from=0.0)
P.line(s, seq(67, "Just this year", hl={"year": dict(col=P.BLUE)}), y=275, fs=52, out=22.9)

# ---------------------------------------------------------------- 9. slam: stealing passwords, API keys -> dot
s = P.Scene("slam", 25.05, 28.62, world="white", enter=None, exit=None, drift=1.0)
B.slam(s, say("caught stealing passwords", 75, lead=0.03) + [("API keys", wt("API", 80) - 0.03)], fs=118,
       box_t=wt("keys", 80) + 0.05, dot_t=28.6)

# ---------------------------------------------------------------- 10. letters: hackers talked Meta's AI support bot
s = P.Scene("meta", 28.62, 31.78, world="white", enter=None, exit=None, drift=1.04)
dot = P.uid("dot")
s.add(f'<div id="{dot}" class="abs" style="left:512px;top:512px;width:56px;height:56px;border-radius:50%;background:{P.INDIGO}"></div>')
s.j(f'tl.to("#{dot}", {{ scale: 0, filter: "blur(8px)", duration: 0.3, ease: "power3.in" }}, T(28.66));')
P.line(s, say("And shockingly,", 84, hl={"shockingly": dict(col=P.PINK)}), y=540, fs=FS, out=29.7)
P.emoji(s, "exploding_head", 540, 380, 96, 29.15, out=29.7)
P.line(s, seq(86, "hackers talked", lead=0.06), y=470, fs=FS + 6, style="letters")
P.line(s, seq(88, "Meta's AI support bot", lead=0.06, hl={"Meta's": dict(col=P.CORAL), "AI": dict(col=P.CORAL)}), y=585, fs=FS + 6, style="letters")
s.exit = "whip"

# ---------------------------------------------------------------- 11. black flicker: into handing over Instagram accounts
s = P.Scene("insta", 31.78 - WHIP, 35.95, world="black", enter="whip", exit=None, drift=1.0)
a = P.line(s, say("into handing over Instagram accounts,", 92, hl={"Instagram": dict(col=P.BLUE), "accounts": dict(col=P.BLUE)}),
           y=520, fs=FS, col="#fff", style="pop", follow=True, out=33.85)
B.flash(s, wt("handing", 92) - 0.05, 0.05, "white", text=[a[0], a[1]], text_col=P.INK)
B.flash(s, wt("Instagram", 92) - 0.04, 0.034, "white", text=a[:3], text_col=P.INK)
b = P.line(s, say("even the Obama White House.", 97, hl={"Obama": dict(col=P.RED), "White": dict(col=P.RED), "House": dict(col=P.RED)}),
           y=540, fs=FS, col="#fff", style="pop")
B.flash(s, wt("Obama", 97) - 0.05, 0.05, "white", text=b[:2], text_col=P.INK)

# ---------------------------------------------------------------- 12. sky: not evil, just obedient
s = P.Scene("evil", 35.95, 40.12, world="sky", enter=None, exit="whip")
P.line(s, say("Your agent is not evil.", 102, hl={"evil": dict(col="#dff0ff")}), y=540, fs=FS, col="#fff", style="rise", out=37.45)
P.line(s, say("It is just obedient", 107, hl={"obedient": dict(col="#0b2a6b")}), y=478, fs=FS, col="#fff", style="rise", out=39.85)
P.line(s, say("to whatever it reads.", 111), y=590, fs=FS, col="#fff", style="rise", out=39.85)
for (x, y, sz, t) in ((240, 380, 36, 36.0), (840, 370, 50, 36.3), (180, 700, 44, 37.7), (900, 690, 58, 37.9)):
    P.sparkle(s, x, y, sz, t, out=39.8)

# ---------------------------------------------------------------- 13. white: only the access it needs
s = P.Scene("access", 40.12 - WHIP, 42.05, world="white", enter="whip", exit="glitch", next_world="navy")
P.line(s, say("So give it only", 115, hl={"only": dict(flash=P.PINK)}), y=478, fs=FS)
P.line(s, say("the access that it needs.", 119, hl={"access": dict(col=P.BLUE)}), y=590, fs=FS)
P.emoji(s, "key", 210, 330, 90, 40.5)
P.emoji(s, "locked", 870, 760, 84, 41.0)

# ---------------------------------------------------------------- 14. composer: ask before it sends, pays or logs in
s = P.Scene("ask", 42.05, 44.98, world="navy", enter=None, exit="glitch", next_world="amber", drift=1.02)
B.composer(s, 42.05, say("Make it ask before it", 124, lead=0.04), menu_label="Ask first",
           menu=[("sends", wt("sends", 124) - 0.05), ("pays", wt("pays", 124) - 0.05), ("logs in", wt("logs", 124) - 0.05)], t_menu=42.9)

# ---------------------------------------------------------------- 15. amber caret: never install a skill you have not read
s = P.Scene("never", 44.98, 47.95, world="amber", enter=None, exit="whip", drift=1.03)
B.caret_type(s, say("And never install a skill that you have not read.", 134, lead=0.02), fs=76, t_caret=45.0)

# ---------------------------------------------------------------- 16. carousel: what does your agent have access to?
s = P.Scene("honest", 47.95 - WHIP, 50.78, world="skylite", enter="whip", exit="whip")
P.line(s, say("Now, be honest", 144, hl={"honest": dict(flash=P.PURPLE)}), y=540, fs=FS, out=48.95)
P.line(s, say("what does your AI agent", 150, hl={"does": dict(flash=P.GREEN), "agent": dict(flash=P.PURPLE)}), y=330, fs=62, flash=P.PURPLE)
P.line(s, say("have access to?", 155), y=410, fs=62, flash=P.PURPLE)
B.carousel(s, 49.2, [("mail", 49.35), ("browser", wt("have", 155) - 0.05), ("lock", wt("to", 155) - 0.05)], y=660)

# ---------------------------------------------------------------- 17. black: comment ... burst
s = P.Scene("cta", 50.78 - WHIP, 53.62, world="black", enter="whip", exit=None, drift=1.0)
c = P.line(s, say("Comment EMAIL, BROWSER or EVERYTHING.", 158, hl={"EMAIL": dict(col=P.CYAN), "BROWSER": dict(col=P.CYAN), "EVERYTHING": dict(col=P.CYAN)}),
           y=540, fs=FS + 4, col="#fff", style="pop", follow=True, out=53.38, out_style="cut")
B.burst(s, "EVERYTHING", 53.38, fs=104)

# ---------------------------------------------------------------- 18. end card
s = P.Scene("end", 53.62, 56.0, world="black", enter=None, exit=None, drift=1.0)
B.endcard(s, 53.75, "@TheMetaverseGuy", fs=64)

n, nsfx = P.build(music_vol=0.22)
print("scenes:", n, "sfx:", nsfx)
print("music cuts:", ",".join(str(round(x.t0, 2)) for x in P.SCENES[1:]))
