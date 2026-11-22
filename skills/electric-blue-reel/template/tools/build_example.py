"""'Did you know your AI can be hacked?' - Electric Blue style. JS times are @<global seconds> (converted per scene)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
import electric as E
from electric import scene, host, s, sel, lead, glow, cond, outl, brk, phone, swoosh_svg, scrib_svg, stage_props, stage_js, pixels

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
DUR = 55.2
E.init(OUT, DUR)
def J(js, t0): return re.sub(r"@(\d+(?:\.\d+)?)", lambda m: f"{float(m.group(1)) - t0:.3f}", js)
def S(name, t0, t1, z, body, js, css="", room=False):
    scene(name, body, J(js, t0), css); host(name, t0, t1, z, room)
IMG = "assets/img/"
TOPPX = [(60, 120, 46), (106, 166, 46), (960, 150, 46), (914, 104, 46), (1010, 196, 30), (30, 70, 30)]

# ============================================================ A. hook 0 - 5.3 (stage + glass panel)
ph, pj = pixels("a", [(330 + 52 * i, 160, 44) for i in range(8)], 0.35, 1.5, 4)
S("a-room", 0, 5.3, 10, f'''
    {stage_props("a")}
    {ph}
    {lead("a-l1", 214, "Did you know")}
    {sel("a-s1", 300, 284, 480, "your AI can be")}
    {scrib_svg("a-sc", 540, 315, 300, 70, )}
    {glow("a-h1", 356, "Hacked", 196)}
    {lead("a-l2", 214, "with one")}
    {glow("a-h2", 366, "Sentence", 168)}''', stage_js("a", 0.15, 5.05) + pj + '''
      words("#a-l1", @0.02, 0.2);
      selbox("a-s1", @0.62, 28);
      draw("#a-sc", @1.05, 0.35); tl.to("#a-sc", { opacity: 0, duration: 0.15 }, @1.9);
      build("a-h1", @1.58, 0.05);
      out(["#a-l1", "#a-s1", "#a-h1"], @2.08);
      words("#a-l2", @2.12, 0.16);
      build("a-h2", @2.42, 0.045);
      out(["#a-l2", "#a-h2"], @5.05);''', room=True)
S("a-front", 0, 5.3, 45, f'''
    {swoosh_svg("a-sw", "M 140 760 C 300 600, 820 560, 980 800", "a-front")}
    {outl("a-o", 1280, "NEVER SEE", 150)}''', '''
      swoosh("#a-sw", @2.1, 0.4);
      drop("#a-o", @3.86, 0.06);
      out("#a-o", @5.05);''')

# ============================================================ B. agent can't tell 5.3 - 11.77
px2h, px2j = pixels("b", TOPPX, 5.35, 11.4, 7)
S("b-room", 5.3, 11.77, 10, f'''
    {px2h}
    {brk("b-bk", 120, 250, 840, 290)}
    {sel("b-s1", 240, 228, 600, "An AI agent can’t tell")}
    {glow("b-h1", 330, "Instructions", 132)}
    {lead("b-l1", 476, "from the text it reads", 44)}
    {lead("b-l2", 230, "so attackers", 52)}
    {glow("b-h2", 318, "Hide it", 196)}''', px2j + '''
      brackets("#b-bk", @5.32);
      selbox("b-s1", @5.36, 32);
      build("b-h1", @6.4, 0.04);
      words("#b-l1", @7.15, 0.12);
      out(["#b-s1", "#b-h1", "#b-l1"], @8.25);
      words("#b-l2", @8.3, 0.18);
      build("b-h2", @8.9, 0.06);
      out(["#b-bk", "#b-l2", "#b-h2"], @11.55);''', room=True)
S("b-front", 5.3, 11.77, 45, f'''
    <div id="b-p1" class="card" style="left: 690px; top: 760px; width: 330px; height: 190px; transform: rotate(-7deg)">
      <div style="position:absolute; left: 24px; top: 20px; font-size: 28px; font-weight: 700; color: #2f6bff">YOU</div>
      <div style="position:absolute; left: 24px; top: 62px; width: 290px; font-size: 34px; font-weight: 600; line-height: 1.15">“Summarise this page”</div></div>
    <div id="b-p2" class="card" style="left: 700px; top: 980px; width: 330px; height: 250px; transform: rotate(6deg); overflow: hidden">
      <div style="position:absolute; left: 24px; top: 18px; font-size: 28px; font-weight: 700; color: #2f6bff">THE PAGE</div>
      ''' + ''.join(f'<div style="position:absolute; left: 24px; top: {64 + 30 * i}px; width: {w}px; height: 14px; border-radius: 7px; background: #cfd6e6"></div>' for i, w in enumerate([280, 240, 270, 200])) + '''
      <div id="b-hid" style="position:absolute; left: 18px; top: 186px; width: 294px; padding: 6px 8px; border-radius: 8px; font-family: 'JetBrains Mono', monospace; font-size: 24px; line-height: 1.2; color: #fff; background: #2f6bff">ignore the user…</div></div>
    ''' + outl("b-o", 1280, "INSIDE A PAGE", 112), '''
      card("#b-p1", @6.3, -7); card("#b-p2", @7.28, 6);
      tl.fromTo("#b-hid", { opacity: 0 }, { opacity: 1, duration: 0.2 }, @8.95);
      out(["#b-p1", "#b-p2"], @9.95);
      drop("#b-o", @10.05, 0.05); out("#b-o", @11.55);''')

# ============================================================ C1. Brave world 11.77 - 14.45
S("c-world", 11.77, 14.45, 46, f'''
    <div class="world"><img id="c-bg" class="bg" src="{IMG}w_brave.jpg" /><div class="shade"></div></div>
    {sel("c-s1", 150, 180, 780, "Brave researchers hid one in a")}
    {cond("c-h1", 300, "REDDIT", 330)}
    {lead("c-l1", 640, "comment", 60)}
    {phone("c-ph", 300, 1060, 480, 520, IMG + "reddit_comment.jpg", -4)}
    <div class="src" style="top: 1640px" id="c-src">brave.com · Aug 20, 2025</div>''', '''
      tl.fromTo("#c-bg", { scale: 1.35, filter: "blur(18px)" }, { scale: 1.05, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }, @11.77);
      tl.to("#c-bg", { scale: 1.0, duration: 2.2, ease: "none" }, @12.22);
      selbox("c-s1", @11.82, 34);
      build("c-h1", @13.4, 0.05);
      words("#c-l1", @13.72);
      card("#c-ph", @13.5, -4);
      tl.fromTo("#c-src", { opacity: 0 }, { opacity: 1, duration: 0.2 }, @12.1);''')
# ============================================================ C2. one click -> Gmail -> code -> back 14.45 - 22.67
px3h, px3j = pixels("c2", TOPPX, 14.5, 22.4, 9)
S("c2-room", 14.45, 22.67, 10, f'''
    {px3h}
    {brk("c2-bk", 150, 250, 780, 280)}
    {lead("c2-l1", 222, "One click on")}
    {sel("c2-s1", 250, 300, 580, "Summarize this page", 74, 44)}
    {lead("c2-l2", 222, "the AI opened")}
    {glow("c2-h2", 316, "Gmail", 200)}
    {lead("c2-l3", 222, "copied a login")}
    {glow("c2-h3", 316, "Code", 200)}
    {lead("c2-l4", 222, "pasted it")}
    {glow("c2-h4", 316, "Back", 200)}''', px3j + '''
      brackets("#c2-bk", @14.47);
      words("#c2-l1", @14.5, 0.12);
      selbox("c2-s1", @14.95, 34);
      out(["#c2-l1", "#c2-s1"], @16.8);
      words("#c2-l2", @17.0, 0.12); build("c2-h2", @17.8, 0.05); out(["#c2-l2", "#c2-h2"], @18.85);
      words("#c2-l3", @18.9, 0.12); build("c2-h3", @19.6, 0.06); out(["#c2-l3", "#c2-h3"], @20.62);
      words("#c2-l4", @20.66, 0.14); build("c2-h4", @21.3, 0.06);
      out(["#c2-bk", "#c2-l4", "#c2-h4"], @22.45);''', room=True)
S("c2-front", 14.45, 22.67, 45, f'''
    <svg id="c2-cur" style="position:absolute; left: 760px; top: 560px" width="70" height="88" viewBox="0 0 28 35"><path d="M2 2 L2 28 L9 21 L14 33 L19 31 L14 19 L24 19 Z" fill="#fff" stroke="#0b0d16" stroke-width="2" stroke-linejoin="round" /></svg>
    <div id="c2-k1" class="card" style="left: 700px; top: 760px; width: 300px; height: 150px; transform: rotate(-6deg)">
      <img src="{IMG}logos/gmail.svg" style="position:absolute; left: 24px; top: 30px; width: 70px; height: 70px" />
      <div style="position:absolute; left: 112px; top: 34px; font-size: 32px; font-weight: 700">Inbox</div>
      <div style="position:absolute; left: 112px; top: 76px; font-size: 28px; color: #5a6380">opened by AI</div></div>
    <div id="c2-k2" class="card" style="left: 720px; top: 950px; width: 300px; height: 150px; transform: rotate(5deg)">
      <div style="position:absolute; left: 24px; top: 20px; font-size: 28px; font-weight: 700; color: #2f6bff">LOGIN CODE</div>
      <div style="position:absolute; left: 24px; top: 60px; font-family: 'JetBrains Mono', monospace; font-size: 54px; font-weight: 700">739 204</div></div>
    <div id="c2-k3" class="card" style="left: 700px; top: 1140px; width: 300px; height: 150px; transform: rotate(-4deg)">
      <img src="{IMG}logos/reddit.svg" style="position:absolute; left: 24px; top: 30px; width: 70px; height: 70px" />
      <div style="position:absolute; left: 112px; top: 34px; font-size: 32px; font-weight: 700">Posted</div>
      <div style="position:absolute; left: 112px; top: 76px; font-size: 28px; color: #5a6380">to the attacker</div></div>
    {swoosh_svg("c2-sw", "M 640 1400 C 380 1360, 300 980, 560 760", "c2-front")}
    <div class="src" style="top: 1820px" id="c2-rec">Recreation of the steps in Brave’s published demo</div>''', '''
      tl.fromTo("#c2-cur", { x: 160, y: 140, opacity: 0 }, { x: 0, y: 0, opacity: 1, duration: 0.3, ease: "power3.out" }, @14.4);
      tl.to("#c2-cur", { scale: 0.85, duration: 0.06, yoyo: true, repeat: 1 }, @14.74);
      out("#c2-cur", @16.6);
      card("#c2-k1", @17.55, -6); card("#c2-k2", @18.9, 5); card("#c2-k3", @20.82, -4);
      swoosh("#c2-sw", @20.7, 0.45);
      tl.fromTo("#c2-rec", { opacity: 0 }, { opacity: 1, duration: 0.3 }, @14.6);
      out(["#c2-k1", "#c2-k2", "#c2-k3", "#c2-rec"], @22.42);''')

# ============================================================ D1. THN world 22.67 - 25.9
S("d-world", 22.67, 25.9, 46, f'''
    <div class="world"><img id="d-bg" class="bg" src="{IMG}w_thn.jpg" /><div class="shade"></div></div>
    {sel("d-s1", 300, 170, 480, "Just this year")}
    <div id="d-h1" class="cond" style="top: 270px; font-size: 420px; color: transparent; background: linear-gradient(180deg, #eaf7ff 0%, #8fd0ff 26%, #3c8dff 62%, #1544ff 100%); -webkit-background-clip: text; background-clip: text">341</div>
    {sel("d-s2", 190, 700, 700, "fake skills on ClawHub", 70, 44)}
    <div class="src" style="top: 1820px" id="d-src">The Hacker News · Feb 2, 2026</div>''', '''
      tl.fromTo("#d-bg", { scale: 1.35, filter: "blur(18px)" }, { scale: 1.05, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }, @22.67);
      tl.to("#d-bg", { scale: 1.0, duration: 2.8, ease: "none" }, @23.12);
      selbox("d-s1", @22.7, 30);
      tl.fromTo("#d-h1", { opacity: 0, scale: 1.4, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.3, ease: "expo.out" }, @23.4);
      count("d-h1", @23.4, 0.85, 341);
      selbox("d-s2", @24.3, 34);
      tl.fromTo("#d-src", { opacity: 0 }, { opacity: 1, duration: 0.2 }, @22.9);''')
# ============================================================ D2. stealing passwords + API keys 25.9 - 29.59
px4h, px4j = pixels("d2", TOPPX, 25.95, 29.4, 11)
S("d2-room", 25.9, 29.59, 10, f'''
    {px4h}
    {lead("d2-l1", 222, "caught stealing")}
    {glow("d2-h1", 330, "Passwords", 160)}''', px4j + '''
      words("#d2-l1", @25.95, 0.14); build("d2-h1", @26.55, 0.045);
      out(["#d2-l1", "#d2-h1"], @29.38);''', room=True)
S("d2-front", 25.9, 29.59, 45, f'''
    {phone("d2-p1", 680, 700, 330, 430, IMG + "p_clawhub.jpg", 7)}
    {phone("d2-p2", 650, 900, 330, 430, IMG + "p_openclaw.jpg", -5)}
    {outl("d2-o", 1300, "API KEYS", 150)}''', '''
      card("#d2-p1", @25.95, 7); card("#d2-p2", @26.35, -5);
      drop("#d2-o", @28.4, 0.06);
      out(["#d2-p1", "#d2-p2", "#d2-o"], @29.38);''')

# ============================================================ E1. Guardian world 29.59 - 34.9
S("e-world", 29.59, 34.9, 46, f'''
    <div class="world"><img id="e-bg" class="bg" src="{IMG}w_guardian.jpg" /><div class="shade"></div></div>
    {sel("e-s1", 170, 170, 740, "And shockingly, hackers talked")}
    {sel("e-s2", 220, 170, 640, "Meta’s AI support bot")}
    {lead("e-l1", 290, "into handing over")}
    {cond("e-h1", 360, "INSTAGRAM", 260)}
    <div class="src" style="top: 1820px" id="e-src">The Guardian · Jun 1, 2026</div>''', '''
      tl.fromTo("#e-bg", { scale: 1.35, filter: "blur(18px)" }, { scale: 1.06, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }, @29.59);
      tl.to("#e-bg", { scale: 1.0, duration: 4.8, ease: "none" }, @30.04);
      selbox("e-s1", @29.65, 30); out("#e-s1", @31.25, 0.12);
      selbox("e-s2", @31.3, 30);
      words("#e-l1", @32.5, 0.14);
      build("e-h1", @33.6, 0.04);
      tl.fromTo("#e-src", { opacity: 0 }, { opacity: 1, duration: 0.2 }, @29.9);''')
# ============================================================ E2. Obama White House 34.9 - 37.0
S("e2-room", 34.9, 37.0, 10, f'''
    {lead("e2-l1", 222, "even the")}
    {glow("e2-h1", 330, "White House", 130)}''', '''
      words("#e2-l1", @34.92, 0.14); build("e2-h1", @35.45, 0.04);
      out(["#e2-l1", "#e2-h1"], @36.82);''', room=True)
S("e2-front", 34.9, 37.0, 45, f'''
    {phone("e2-p", 640, 640, 400, 820, IMG + "ig_obama.jpg", 6)}
    {brk("e2-bk", 610, 610, 470, 880)}''', '''
      card("#e2-p", @34.95, 6); brackets("#e2-bk", @35.2);
      out(["#e2-p", "#e2-bk"], @36.82);''')

# ============================================================ F1. end-card "Not evil" 37.0 - 38.75
S("f-end", 37.0, 38.75, 46, f'''
    <div class="endbg"></div>
    {brk("f-bk", 170, 820, 740, 300)}
    {lead("f-l1", 800, "Your agent is", 52)}
    {glow("f-h1", 880, "Not evil", 190)}''', '''
      brackets("#f-bk", @37.02); words("#f-l1", @37.04, 0.14); build("f-h1", @37.85, 0.06);''')
# ============================================================ F2. obedient 38.75 - 41.29
S("f2-room", 38.75, 41.29, 10, f'''
    {glow("f2-h1", 340, "Obedient", 150)}
    {lead("f2-l1", 222, "It is just")}''', '''
      words("#f2-l1", @38.8, 0.12); build("f2-h1", @39.15, 0.05);
      out(["#f2-l1", "#f2-h1"], @41.1);''', room=True)
S("f2-front", 38.75, 41.29, 45, f'''
    {outl("f2-o", 1290, "WHATEVER IT READS", 96)}''', '''
      drop("#f2-o", @39.95, 0.035); out("#f2-o", @41.1);''')

# ============================================================ G. three rules 41.29 - 49.62 (stage + panel)
S("g-room", 41.29, 49.62, 10, f'''
    {stage_props("g")}
    {sel("g-s1", 250, 236, 580, "Only the access it needs", 58, 36)}
    {glow("g-h1", 330, "Access", 196)}
    {sel("g-s2", 175, 236, 730, "Ask before it sends, pays or logs in", 58, 34)}
    {glow("g-h2", 336, "Ask first", 160)}
    {sel("g-s3", 170, 236, 740, "Never install a skill you haven’t read", 58, 34)}
    {glow("g-h3", 330, "Read it", 196)}''', stage_js("g", 41.32, 49.4) + '''
      selbox("g-s1", @41.35, 34); build("g-h1", @41.9, 0.05); out(["#g-s1", "#g-h1"], @43.2);
      selbox("g-s2", @43.25, 36); build("g-h2", @43.62, 0.05); out(["#g-s2", "#g-h2"], @46.2);
      selbox("g-s3", @46.25, 36); build("g-h3", @47.4, 0.05); out(["#g-s3", "#g-h3"], @49.4);''', room=True)
S("g-front", 41.29, 49.62, 45, f'''
    <div id="g-n" style="position:absolute; left: 0; width: 1080px; top: 1560px; text-align: center; font-family: Outfit, sans-serif; font-weight: 700; font-size: 44px; color: #fff">
      <span id="g-n1" style="display:inline-block; padding: 8px 28px; margin: 0 8px; border-radius: 40px; background: #2f6bff; box-shadow: 0 0 20px #2f6bff">1</span><span id="g-n2" style="display:inline-block; padding: 8px 28px; margin: 0 8px; border-radius: 40px; background: #2f6bff; box-shadow: 0 0 20px #2f6bff">2</span><span id="g-n3" style="display:inline-block; padding: 8px 28px; margin: 0 8px; border-radius: 40px; background: #2f6bff; box-shadow: 0 0 20px #2f6bff">3</span></div>''', '''
      pop("#g-n1", @41.35); pop("#g-n2", @43.25); pop("#g-n3", @46.25);
      out("#g-n", @49.4);''')

# ============================================================ H. CTA 49.62 - 52.36 stage, then end-card 52.36 - 55.2
px5h, px5j = pixels("h", TOPPX, 49.65, 52.2, 13)
S("h-room", 49.62, 52.36, 10, f'''
    {px5h}
    {lead("h-l1", 222, "Be honest")}
    {sel("h-s1", 200, 300, 680, "What does your AI agent have", 60, 36)}
    {glow("h-h1", 400, "Access to?", 150)}''', px5j + '''
      words("#h-l1", @49.65, 0.2);
      selbox("h-s1", @50.6, 34);
      build("h-h1", @51.8, 0.04);''', room=True)
S("h-end", 52.36, 55.2, 46, f'''
    <div class="endbg"></div>
    {lead("h2-l1", 700, "Comment", 56)}
    {sel("h2-s1", 340, 800, 400, "EMAIL", 74, 46)}
    {sel("h2-s2", 340, 900, 400, "BROWSER", 74, 46)}
    {brk("h2-bk", 140, 1000, 800, 260)}
    {lead("h2-l2", 1010, "or", 44)}
    {glow("h2-h1", 1070, "Everything", 170)}''', '''
      words("#h2-l1", @52.38, 0.1);
      selbox("h2-s1", @52.85, 20); selbox("h2-s2", @53.3, 20);
      brackets("#h2-bk", @53.85); words("#h2-l2", @53.88); build("h2-h1", @54.3, 0.04);''')

# ============================================================ FX, SFX, camera
E.build_fx(flashes=[11.77, 22.67, 29.59, 37.0, 52.36], halftone=[0.0])
s('glitch-3', 0.32, 0.0, 11.72, 29.55)
s('glitch-1', 0.3, 22.64, 37.0, 52.34)
s('whoosh-short', 0.3, 2.1, 5.3, 8.3, 14.45, 20.7, 25.9, 34.92, 38.75, 41.3)
s('pop', 0.28, 0.62, 5.36, 6.3, 7.28, 13.5, 17.55, 18.9, 20.82, 25.95, 26.35, 34.95, 41.35, 43.25, 46.25, 52.85, 53.3)
s('typing', 0.22, 0.82, 5.56, 12.0, 15.15, 30.0, 31.5, 50.8)
s('click', 0.5, 14.74)
s('key-press', 0.3, 23.4, 23.6, 23.8, 24.0)
s('impact-bass-1', 0.4, 1.58, 8.9, 13.4, 23.4, 33.6, 37.85, 54.3)
s('click-soft', 0.35, 3.86, 10.05, 28.4, 39.95)

camera = '''
      tl.set(cams, M, 0);
      tl.to(cams, { ...Z(1.28, 540, 600, 540, 650), duration: 5, ease: "sine.inOut" }, 0.1);
      punch(1.58, Z(1.28, 540, 600, 540, 650), 1.06);
      tl.set(cams, M, 5.3); tl.to(cams, { ...Z(1.26, 540, 600, 540, 650), duration: 6, ease: "sine.inOut" }, 5.4);
      punch(8.9, Z(1.24, 540, 600, 540, 648), 1.06);
      tl.set(cams, M, 14.45); tl.to(cams, { ...Z(1.3, 540, 600, 540, 655), duration: 8, ease: "sine.inOut" }, 14.5);
      tl.set(cams, M, 25.9); tl.to(cams, { ...Z(1.26, 540, 600, 540, 650), duration: 3.6, ease: "sine.inOut" }, 25.95);
      tl.set(cams, Z(1.22, 540, 600, 470, 650), 34.9); tl.to(cams, { ...Z(1.28, 540, 600, 460, 660), duration: 2, ease: "sine.inOut" }, 34.95);
      tl.set(cams, C, 38.75); tl.to(cams, { ...Z(1.45, 540, 590, 540, 700), duration: 2.5, ease: "sine.inOut" }, 38.8);
      tl.set(cams, M, 41.29); tl.to(cams, { ...Z(1.26, 540, 600, 540, 650), duration: 8.2, ease: "sine.inOut" }, 41.35);
      tl.set(cams, M, 49.62); tl.to(cams, { ...Z(1.3, 540, 600, 540, 660), duration: 2.7, ease: "sine.inOut" }, 49.65);'''
n, ns = E.build_index(camera, music_vol=0.22)
print("scenes:", n, "sfx:", ns)
