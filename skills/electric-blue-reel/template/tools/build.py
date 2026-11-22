"""Electric Blue build for ONE video. Rewrite the BEATS, FX/SFX and CAMERA sections for each new video.
tools/build_example.py is the full worked example ("Did you know your AI can be hacked?", 55.2 s): copy patterns from it.

Times in the JS strings are written as @<seconds on the video clock> and converted to each scene's own clock.

Layers (z-index):
  room scenes  (room=True, z 10)  move with the camera and sit BEHIND the presenter cutout: leads, selection boxes,
                                  glow heroes, the glass panel, crosses, capsules, pixel blocks, brackets
  front scenes (z 45)             in front of the presenter: phone cards, outline words, cursors, swooshes, source labels
  worlds / end cards (z 46)       full frame, hide the presenter: a real screenshot or image world, or a black end card
"""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
import electric as E
from electric import scene, host, s, sel, lead, glow, cond, outl, brk, phone, swoosh_svg, scrib_svg, stage_props, stage_js, pixels

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
DUR = 10.0                       # <- the footage length printed by tools/prep.py
E.init(OUT, DUR)
def J(js, t0): return re.sub(r"@(\d+(?:\.\d+)?)", lambda m: f"{float(m.group(1)) - t0:.3f}", js)
def S(name, t0, t1, z, body, js, css="", room=False):
    scene(name, body, J(js, t0), css); host(name, t0, t1, z, room)
IMG = "assets/img/"
TOPPX = [(60, 120, 46), (106, 166, 46), (960, 150, 46), (914, 104, 46), (1010, 196, 30), (30, 70, 30)]

# ============================================================ BEATS
# Beat 1 (0 - 4): hook on the stage with the glass panel: lead words, a selection box, a glow hero
S("a-room", 0, 4.0, 10, f'''
    {stage_props("a")}
    {lead("a-l1", 214, "Lead words here")}
    {sel("a-s1", 300, 284, 480, "selected text")}
    {glow("a-h1", 356, "Hero", 196)}''', stage_js("a", 0.15, 3.8) + '''
      words("#a-l1", @0.05, 0.2);
      selbox("a-s1", @0.6, 28);
      build("a-h1", @1.4, 0.05);
      out(["#a-l1", "#a-s1", "#a-h1"], @3.8);''', room=True)
S("a-front", 0, 4.0, 45, f'''
    {outl("a-o", 1280, "OUTLINE", 150)}''', '''
      drop("#a-o", @2.6, 0.06); out("#a-o", @3.8);''')

# Beat 2 (4 - 7): full-frame world from a real image (screenshot, article, photo), condensed hero
S("b-world", 4.0, 7.0, 46, f'''
    <div class="world"><img id="b-bg" class="bg" src="{IMG}world.jpg" /><div class="shade"></div></div>
    {sel("b-s1", 300, 170, 480, "Selected lead")}
    {cond("b-h1", 270, "CONDENSED", 300)}
    <div class="src" style="top: 1820px">Source name · date</div>''', '''
      tl.fromTo("#b-bg", { scale: 1.35, filter: "blur(18px)" }, { scale: 1.05, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }, @4.0);
      selbox("b-s1", @4.05, 30); build("b-h1", @4.8, 0.05);''')

# Beat 3 (7 - DUR): black end card with brackets
S("c-end", 7.0, DUR, 46, f'''
    <div class="endbg"></div>
    {brk("c-bk", 170, 820, 740, 300)}
    {lead("c-l1", 800, "Small lead", 52)}
    {glow("c-h1", 880, "Ending", 190)}''', '''
      brackets("#c-bk", @7.02); words("#c-l1", @7.04, 0.14); build("c-h1", @7.6, 0.06);''')

# ============================================================ FX + SFX
E.build_fx(flashes=[4.0, 7.0], halftone=[0.0])     # white flash on each world / end-card cut, cyan halftone at the start
s('glitch-3', 0.32, 0.0)
s('whoosh-short', 0.3, 4.0, 7.0)
s('typing', 0.22, 0.8, 4.25)
s('impact-bass-1', 0.4, 1.4, 4.8, 7.6)

# ============================================================ CAMERA (moves the stage, the cutout and every room scene together)
camera = '''
      tl.set(cams, M, 0);
      tl.to(cams, { ...Z(1.28, 540, 600, 540, 650), duration: 3.8, ease: "sine.inOut" }, 0.1);
      punch(1.4, Z(1.28, 540, 600, 540, 650), 1.06);'''
n, ns = E.build_index(camera, music_vol=0.22)
print("scenes:", n, "sfx:", ns)
