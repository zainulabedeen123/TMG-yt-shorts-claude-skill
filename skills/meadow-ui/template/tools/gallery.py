"""Component gallery: every beat recipe the worked example does not use, in 18 silent seconds.
Use it to check a change to the engine, or to show an editor what each recipe looks like.

  python tools/gallery.py <empty project folder with assets/> [--fmt short|long]
  npx hyperframes snapshot --at 1.5,3.2,5.5,6.8,9.5,11.5,13.5,15.8 --no-end
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meadow as M
import beats as B

OUT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "."
FMT = "long" if "--fmt" in sys.argv and sys.argv[sys.argv.index("--fmt") + 1] == "long" else "short"
L = M.setup(OUT, FMT, dur=18.0)


def mini(bg, txt, col="#fff", fs=34):
    return (f'<div class="abs" style="inset:0;background:{bg}"></div>'
            f'<div class="abs" style="left:10%;right:10%;top:38%;text-align:center;font-size:{fs}px;font-weight:700;color:{col};line-height:1.15">{txt}</div>')


# 1. phone grid with pixel reveals + combo pill
s = M.Scene("grid", 0, 4.2, enter="fade")
B.phone_grid(s, [(mini("linear-gradient(180deg,#0d1b3a,#05070d)", "Did you know"), "Pixel", None),
                 (mini("linear-gradient(180deg,#eaf3ff,#cfe3ff)", "It reads<br>everything", "#1d1d1f"), "Halftone", None),
                 (mini("#111", "<span style='color:#3a7bf2'>Hidden</span> text"), "Slice", None),
                 (mini("#fff", "Ask first", "#1d1d1f"), "Glass", None)], 0.4, 0.3, combo=("Claude + HyperFrames", 2.2))
M.wall(0, 0.4, 1.0, 0.01)

# 2. connect: rows, click, Connected
s = M.Scene("conn", 4.0, 8.2)
B.connect(s, 4.2, "Connectors", "Settings", [("notes", "Notes", "Pages and databases", "Connect"), ("mail", "Mail", "Messages and drafts", "Connect"),
                                               ("agent", "Studio", "Create and edit videos", "Connect")], 2, 6.6)
M.wall(7.86, 0.6)

# 3. tiles: word wave, gooey morph, 3D phones, chat
s = M.Scene("feat", 8.0, 12.6)
B.tiles(s, [dict(kind="word", text="Motion", label="Animated text", t=8.4), dict(kind="morph", label="Apple morph", t=8.9),
            dict(kind="phones3d", label="3D camera", t=9.5), dict(kind="chat", label="Anything", t=10.1,
            bubbles=[("them", "dude I bought a new camera", 10.4), ("me", "no wayyy", 11.0)])])
M.wall(12.26, 0.45)

# 4. look picker
s = M.Scene("look", 12.4, 18.0, exit="fade")
B.look_picker(s, 12.6, [(mini("#0b0b10", "Clean"), "Clean", 13.0), (mini("linear-gradient(160deg,#4f8ff7,#2e63e0)", "Bold"), "Bold", 13.3),
                        (mini("#fff", "Glass", "#1d1d1f"), "Glass", 13.6)], 15.4, pick=1)

if __name__ == "__main__":
    print(M.build(music=None, voice=None))
