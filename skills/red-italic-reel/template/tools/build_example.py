"""Per-video build for the Red Italic Kinetic style. This file is the worked example ("My Intro", 43.5 s).
Copy it into a new project as build.py, then rewrite the SCENES, FX, SFX and CAMERA sections for the new script.
Run:  python build.py <hyperframes project folder>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rik import *
import rik
DUR = 43.5                      # film length = footage length
init(sys.argv[1], DUR)

# =============================================================== SCENES (one block per beat; times are seconds on the film clock)
# ------------------------------------------------------------------ A. Two / Years / ago  (0 – 1.45)
scene("years-back", '''    <div id="yb-grp" class="grp" style="transform-origin: 540px 600px" data-layout-allow-overlap>
      <div id="yb-two" class="lead" style="left: 170px; top: 300px"><span>Two</span></div>
      <div id="yb-hero" class="hero" style="top: 330px; font-size: 244px">Years</div>
      <div id="yb-ago" class="lead" style="left: 790px; top: 612px"><span>ago</span></div>
    </div>''', '''
      lead("#yb-two span", 0.04, -26, 18);
      slide("yb-hero", 0.12, 0.08, -110);
      lead("#yb-ago span", 0.5, 30, -10);
      exitTo("#yb-grp", 1.05, 0.4);''')
host("years-back", 0, 1.45, 10)
# ------------------------------------------------------------------ B. First / AI coding / Tutorial  (1.0 – 3.6)
scene("orbit-back", f'''    <div id="ob-grp" class="grp" style="transform-origin: 540px 900px" data-layout-allow-overlap>
      <div id="ob-l" class="lead" style="left: 140px; top: 128px"><span>I posted my</span></div>
      <div id="ob-hero" class="hero" style="top: 150px; font-size: 290px; letter-spacing: -0.05em">First</div>
      <div id="ob-ai" class="pill" style="left: 250px; top: 468px">AI</div>
      <div id="ob-coding" class="pill" style="left: 640px; top: 468px">coding</div>
{ring("ob")}
    </div>''', ring_js("ob", False) + '''
      lead("#ob-l span", 0.18, -30, 14);
      slide("ob-hero", 0.4, 0.07);
      swipe("#ob-ai", 0.84, -220);
      swipe("#ob-coding", 1.22, 220);
      exitTo("#ob-grp", 2.5, 1.35);''')
scene("orbit-front", f'''    <div id="of-grp" class="grp" style="transform-origin: 540px 900px" data-layout-allow-overlap>
{ring("of")}
      <div id="of-hero" class="hero" style="top: 1318px; font-size: 196px">Tutorial</div>
      <div id="of-sub" style="position:absolute; left: 0; width: 1080px; top: 1518px; text-align: center; font-family: Inter, sans-serif; font-style: italic; font-weight: 300; font-size: 70px; color: #fff; text-shadow: 0 3px 0 rgba(40,0,6,.55), 0 6px 18px rgba(40,0,6,.5)">Nov 2024</div>
    </div>''', ring_js("of", True) + '''
      rise("of-hero", 1.5, 0.05);
      tl.fromTo("#of-sub", { y: 40, opacity: 0, filter: "blur(10px)" }, { y: 0, opacity: 1, filter: "blur(0px)", duration: 0.18, ease: "expo.out" }, 1.95);
      exitTo("#of-grp", 2.5, 1.35);''')
host("orbit-back", 1.0, 3.6, 11); host("orbit-front", 1.0, 3.6, 40)
# ------------------------------------------------------------------ C. Honestly / No idea / Anyone  (3.6 – 7.75)
scene("idea-back", '''    <div id="ib-grp" class="grp" data-layout-allow-overlap>
      <div id="ib-hon" class="lead" style="left: 74px; top: 246px"><span>Honestly,</span></div>
      <div id="ib-had" class="lead" style="left: 850px; top: 246px"><span>I had</span></div>
      <div id="ib-h1" class="hero" style="top: 300px; font-size: 214px; line-height: 1.05">No idea</div>
      <div id="ib-h2" class="hero" style="top: 486px; font-size: 214px; line-height: 1.05">Anyone</div>
      <div id="ib-tail" class="lead" style="left: 742px; top: 724px"><span>would watch</span></div>
    </div>''', '''
      lead("#ib-hon span", 0.2, -30, 16);
      lead("#ib-had span", 0.78, 30, -14);
      rise("ib-h1", 1.3, 0.06);
      rise("ib-h2", 2.58, 0.06);
      lead("#ib-tail span", 3.2, 30, -10);''')
scene("idea-front", cards("if", "0 views", "0 subscribers", "0", "flat"), cards_js("if", 0.34, 0.5, 0.7), CARDS)
host("idea-back", 3.6, 7.75, 12); host("idea-front", 3.6, 7.75, 41)
# ------------------------------------------------------------------ D. World 1: I just kept building REAL APPS with AI ON CAMERA  (7.75 – 11.26)
scene("world-back", world_bg("wb") + '''
      <div id="wb-l1" class="wlead" style="top: 290px"><span>I</span><span>just</span><span>kept</span></div>
      <div id="wb-l2" class="wlead" style="top: 348px"><span>building</span></div>
      <div id="wb-real" class="cap" style="top: 410px; font-size: 98px">REAL APPS</div>
      <div id="wb-with" class="wwith" style="top: 532px"><i></i>with<i></i></div>
      <div id="wb-ai" class="cap" style="top: 578px; font-size: 98px">AI</div>
      <div id="wb-cam" class="cap" style="top: 684px; font-size: 98px">ON CAMERA</div>
    </div>''', world_js("wb", 3.5) + '''
      const w = document.querySelectorAll("#wb-l1 span, #wb-l2 span");
      [0.13, 0.31, 0.51, 0.75].forEach((t, i) => tl.fromTo(w[i], { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.06, ease: "power2.out" }, t));
      tl.to("#wb-grp", { scale: 1.15, duration: 0.12, ease: "expo.out" }, 1.12);
      rise("wb-real", 1.12, 0.05, 60);
      tl.fromTo("#wb-with", { opacity: 0, scaleX: 0.4 }, { opacity: 1, scaleX: 1, duration: 0.16, ease: "expo.out" }, 1.82);
      rise("wb-ai", 2.02, 0.06, 60);
      rise("wb-cam", 2.33, 0.045, 60);''')
scene("world-front", f'''    <div id="wf-grp" class="grp" style="transform-origin: 540px 1000px" data-layout-allow-overlap>
{FCLOUDS("wf")}
      {ROCKET}
      <div id="wf-icon" class="icon3d" style="left: 820px; top: 500px; width: 150px; height: 150px; font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 58px; line-height: 150px; letter-spacing: -0.06em">&lt;/&gt;</div>
    </div>''', '''
      tl.fromTo("#wf-grp", { scale: 1.07 }, { scale: 1, duration: 0.32, ease: "expo.out" }, 0);
      tl.fromTo("#wf-c1", { x: 0 }, { x: 50, duration: 3.5, ease: "none" }, 0);
      tl.fromTo("#wf-c2", { x: 0 }, { x: -60, duration: 3.5, ease: "none" }, 0);
      tl.fromTo("#wf-rocket", { x: -380, y: 260, rotation: -20, opacity: 0 }, { x: 0, y: 0, rotation: 0, opacity: 1, duration: 0.42, ease: "power3.out" }, 0.22);
      tl.to("#wf-rocket", { y: -16, duration: 0.7, ease: "sine.inOut", yoyo: true, repeat: 3 }, 0.66);
      tl.fromTo("#wf-icon", { scale: 0, rotation: -25, opacity: 0 }, { scale: 1, rotation: 8, opacity: 1, duration: 0.34, ease: "back.out(2.6)" }, 0.4);
      tl.to("#wf-icon", { rotation: -4, duration: 0.5, ease: "sine.inOut", yoyo: true, repeat: 4 }, 0.76);
      tl.to("#wf-grp", { scale: 1.15, duration: 0.12, ease: "expo.out" }, 1.12);''')
host("world-back", 7.75, 11.26, 13); host("world-front", 7.75, 11.26, 42)
# ------------------------------------------------------------------ E. Then one Mobile App tutorial passed 230K views in just a few days  (11.27 – 17.85)
scene("mobile-back", f'''    <div id="mb-g1" class="grp" style="transform-origin: 540px 760px" data-layout-allow-overlap>
      <div id="mb-tw" class="tw" style="left: 150px; top: 520px"><span>Then</span><span>one</span></div>
      <div id="mb-h1" class="hero" style="top: 574px; font-size: 186px">Mobile App</div>
      <div id="mb-tut" class="lead" style="left: 770px; top: 800px"><span>tutorial</span></div>
    </div>
    <div id="mb-g2" class="grp" style="transform-origin: 540px 800px" data-layout-allow-overlap>
      <div id="mb-card2" class="rcard" style="left: 120px; top: 270px; width: 380px; height: 294px"><div class="rin" style="background: #000"><img src="assets/img/viral2.jpg" style="position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover" /></div></div>
      <div id="mb-card1" class="rcard" style="left: 380px; top: 196px; width: 500px; height: 384px"><div class="rin" style="background: #000"><video id="mb-viral" class="clip" src="assets/vid/viral.mp4" data-start="2.0" data-duration="4.55" data-track-index="1" muted playsinline style="position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover"></video></div></div>
      <div id="mb-pill" class="pill" style="left: 300px; top: 150px; font-size: 40px" data-layout-allow-occlusion>mobile app tutorial</div>
      <div id="mb-icon" class="icon3d" style="left: 836px; top: 330px; width: 130px; height: 130px"><div style="position:absolute; left: 47px; top: 35px; border-left: 46px solid #fff; border-top: 30px solid transparent; border-bottom: 30px solid transparent"></div></div>
      <div id="mb-h2" class="hero" style="top: 596px; font-size: 250px">230K</div>
      <div id="mb-views" class="lead" style="left: 820px; top: 846px"><span>views</span></div>
      <div id="mb-p1" class="pill" style="left: 96px; top: 936px">in just</div>
      <div id="mb-p2" class="pill" style="left: 760px; top: 968px">a few days</div>
    </div>''', '''
      typeBars("mb-tw", [0.09, 0.25]);
      slide("mb-h1", 0.42, 0.06);
      lead("#mb-tut span", 1.42, 30, -12);
      exitTo("#mb-g1", 1.92, 0.4);
      // cards pop above the head, layout shifts down
      tl.fromTo("#mb-card2", { scale: 0.1, opacity: 0, rotation: -24, x: -160, y: 380 }, { scale: 1, opacity: 1, rotation: -6, x: 0, y: 0, duration: 0.3, ease: "back.out(1.9)" }, 2.02);
      tl.fromTo("#mb-card1", { scale: 0.1, opacity: 0, rotation: 20, x: -260, y: 420 }, { scale: 1, opacity: 1, rotation: 4, x: 0, y: 0, duration: 0.32, ease: "back.out(1.9)" }, 2.1);
      pop("#mb-pill", 2.3, -20, -7);
      tl.fromTo("#mb-icon", { scale: 0, rotation: -30, opacity: 0 }, { scale: 1, rotation: 10, opacity: 1, duration: 0.34, ease: "back.out(2.6)" }, 2.4);
      tl.to("#mb-icon", { rotation: -3, duration: 0.6, ease: "sine.inOut", yoyo: true, repeat: 5 }, 2.76);
      tl.to("#mb-card1", { y: -10, rotation: 3, duration: 1.8, ease: "sine.inOut", yoyo: true, repeat: 1 }, 2.5);
      tl.to("#mb-card2", { y: 8, rotation: -7, duration: 1.8, ease: "sine.inOut", yoyo: true, repeat: 1 }, 2.4);
      slide("mb-h2", 2.36, 0.09);
      lead("#mb-views span", 3.88, 30, -10);
      swipe("#mb-p1", 4.95, -220);
      swipe("#mb-p2", 5.52, 220);
      exitTo("#mb-g2", 6.48, 1.35);''', THUMB)
host("mobile-back", 11.27, 17.85, 14)
# ------------------------------------------------------------------ F. and that Changed Everything  (17.85 – 20.2)
scene("changed-back", '''    <div class="grp" data-layout-allow-overlap>
      <div id="cg-l" class="lead" style="left: 74px; top: 246px"><span>and that</span></div>
      <div id="cg-h1" class="hero" style="top: 300px; font-size: 214px; line-height: 1.05">Changed</div>
      <div id="cg-h2" class="hero" style="top: 500px; font-size: 172px; line-height: 1.05">Everything</div>
    </div>''', '''
      lead("#cg-l span", 0.2, -30, 16);
      rise("cg-h1", 0.55, 0.06);
      rise("cg-h2", 1.22, 0.05);''')
scene("changed-front", cards("cf", "230K views", "+ subscribers", "230K", "up", thumb="viralthumb"), cards_js("cf", 0.3, 0.44, 0.6) + '''
      draw("#cf-gr", 0.8, 0.7);
      tl.fromTo("#cf-dot", { opacity: 0 }, { opacity: 1, duration: 0.05 }, 1.48);''', CARDS)
host("changed-back", 17.85, 20.2, 15); host("changed-front", 17.85, 20.2, 43)
# ------------------------------------------------------------------ G. World 2: 1,000+ videos / 450 brand collabs / products of my own  (20.2 – 26.99)
scene("w2-back", world_bg("w2") + '''
      <div id="w2-l0" class="wlead" style="top: 290px"><span>Since</span><span>then</span><span>I've</span><span>posted</span></div>
      <div id="w2-s1" class="wlead" style="top: 290px"><span>1,000+ videos</span></div>
      <div id="w2-s2" class="wlead" style="top: 350px"><span>450 brand collabs</span></div>
      <div id="w2-A" class="grp" style="transform-origin: 540px 560px">
        <div id="w2-a1" class="cap" style="top: 372px; font-size: 196px">1,000+</div>
        <div id="w2-a2" class="cap" style="top: 588px; font-size: 104px">VIDEOS</div>
      </div>
      <div id="w2-B" class="grp" style="transform-origin: 540px 560px">
        <div id="w2-b1" class="cap" style="top: 372px; font-size: 196px">450</div>
        <div id="w2-b2" class="cap" style="top: 594px; font-size: 76px">BRAND COLLABS</div>
      </div>
      <div id="w2-C" class="grp" style="transform-origin: 540px 560px">
        <div id="w2-cw" class="wwith" style="top: 424px"><i></i>and a few<i></i></div>
        <div id="w2-c1" class="cap" style="top: 470px; font-size: 118px">PRODUCTS</div>
        <div id="w2-c2" class="cap" style="top: 606px; font-size: 76px">OF MY OWN</div>
      </div>
    </div>''', world_js("w2", 6.8) + '''
      const w = document.querySelectorAll("#w2-l0 span");
      [0.08, 0.36, 0.66, 1.0].forEach((t, i) => tl.fromTo(w[i], { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.06, ease: "power2.out" }, t));
      // block A — 1,000+ videos (VO 21.88 / 22.32)
      tl.to("#w2-grp", { scale: 1.12, duration: 0.12, ease: "expo.out" }, 1.63);
      rise("w2-a1", 1.62, 0.05, 70);
      rise("w2-a2", 2.1, 0.05, 60);
      tl.to("#w2-A", { scale: 0.45, y: -200, opacity: 0, filter: "blur(14px)", duration: 0.16, ease: "expo.in" }, 2.66);
      tl.to("#w2-l0", { opacity: 0, duration: 0.1 }, 2.7);
      tl.fromTo("#w2-s1 span", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.14, ease: "expo.out" }, 2.8);
      // block B — 450 brand collabs (VO 23.04 / 23.64)
      tl.to("#w2-grp", { scale: 1.2, duration: 0.12, ease: "expo.out" }, 2.8);
      rise("w2-b1", 2.82, 0.07, 70);
      rise("w2-b2", 3.42, 0.04, 60);
      tl.to("#w2-B", { scale: 0.45, y: -200, opacity: 0, filter: "blur(14px)", duration: 0.16, ease: "expo.in" }, 5.14);
      tl.fromTo("#w2-s2 span", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.14, ease: "expo.out" }, 5.28);
      // block C — products of my own (VO 25.90 / 26.26)
      tl.to("#w2-grp", { scale: 1.08, duration: 0.5, ease: "power2.inOut" }, 5.2);
      tl.fromTo("#w2-cw", { opacity: 0, scaleX: 0.4 }, { opacity: 1, scaleX: 1, duration: 0.16, ease: "expo.out" }, 5.36);
      rise("w2-c1", 5.66, 0.045, 60);
      rise("w2-c2", 6.06, 0.04, 60);''')
scene("w2-front", f'''    <div id="w2f-grp" class="grp" style="transform-origin: 540px 1000px" data-layout-allow-overlap>
{FCLOUDS("w2f")}
      <div id="w2f-A" class="grp" style="transform-origin: 540px 900px">
        <div id="w2f-a1" class="rcard" style="left: 104px; top: 760px; width: 290px; height: 204px; border-radius: 24px"><div class="rin" style="inset: 6px; border-radius: 19px; background:#000"><video id="w2f-v1" class="clip" src="assets/vid/channel.mp4" data-start="1.6" data-duration="1.2" data-track-index="1" muted playsinline style="position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover"></video></div></div>
        <div id="w2f-a2" class="rcard" style="left: 690px; top: 735px; width: 280px; height: 164px; border-radius: 24px"><div class="rin" style="inset: 6px; border-radius: 19px; background:#000"><video id="w2f-v2" class="clip" src="assets/vid/recent1.mp4" data-start="1.6" data-duration="1.2" data-track-index="2" muted playsinline style="position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover"></video></div></div>
        <div id="w2f-a3" class="rcard" style="left: 722px; top: 925px; width: 250px; height: 148px; border-radius: 24px"><div class="rin" style="inset: 6px; border-radius: 19px; background:#000"><video id="w2f-v3" class="clip" src="assets/vid/recent2.mp4" data-start="1.6" data-duration="1.2" data-track-index="3" muted playsinline style="position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover"></video></div></div>
      </div>
      <div id="w2f-B" class="grp" style="transform-origin: 540px 900px">
        <div id="w2f-b1" class="rcard" style="left: 104px; top: 770px; width: 290px; height: 170px; border-radius: 24px"><div class="rin" style="inset: 6px; border-radius: 19px"><img src="assets/img/th1.jpg" style="position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover" /></div></div>
        <div id="w2f-b2" class="rcard" style="left: 690px; top: 735px; width: 280px; height: 164px; border-radius: 24px"><div class="rin" style="inset: 6px; border-radius: 19px"><img src="assets/img/th2.jpg" style="position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover" /></div></div>
        <div id="w2f-b3" class="rcard" style="left: 722px; top: 925px; width: 250px; height: 148px; border-radius: 24px"><div class="rin" style="inset: 6px; border-radius: 19px"><img src="assets/img/th3.jpg" style="position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover" /></div></div>
      </div>
{prod(1, 70, 800, "V", "Vybes.dev", "linear-gradient(160deg, #ff4a5c 0%, #e5021a 45%, #9a0010 100%)")}
{prod(2, 800, 730, "V", "Vibez.art", "linear-gradient(160deg, #ff8a4a 0%, #e5341a 45%, #9a1a00 100%)")}
{prod(3, 806, 990, "L", "LaunchGPT", "linear-gradient(160deg, #ff4a8c 0%, #d5024a 45%, #8a0030 100%)")}
    </div>''', '''
      tl.fromTo("#w2f-grp", { scale: 1.07 }, { scale: 1, duration: 0.32, ease: "expo.out" }, 0);
      tl.fromTo("#w2f-c1", { x: 0 }, { x: 60, duration: 6.8, ease: "none" }, 0);
      tl.fromTo("#w2f-c2", { x: 0 }, { x: -70, duration: 6.8, ease: "none" }, 0);
      tl.to("#w2f-grp", { scale: 1.12, duration: 0.12, ease: "expo.out" }, 1.63);
      tl.to("#w2f-grp", { scale: 1.2, duration: 0.12, ease: "expo.out" }, 2.8);
      tl.to("#w2f-grp", { scale: 1.08, duration: 0.5, ease: "power2.inOut" }, 5.2);
      [["#w2f-a1", 1.68, -20, -6], ["#w2f-a2", 1.82, 18, 5], ["#w2f-a3", 1.96, -14, -4], ["#w2f-b1", 2.88, -20, -5], ["#w2f-b2", 3.02, 18, 6], ["#w2f-b3", 3.16, -14, -3]].forEach(([q, t, a, b]) => pop(q, t, a, b));
      tl.to("#w2f-A", { opacity: 0, scale: 0.8, filter: "blur(12px)", duration: 0.14, ease: "power2.in" }, 2.64);
      tl.to("#w2f-B", { opacity: 0, scale: 0.8, filter: "blur(12px)", duration: 0.14, ease: "power2.in" }, 5.12);
      [["#w2f-p1", 5.72, -20, -6], ["#w2f-p2", 5.92, 20, 7], ["#w2f-p3", 6.12, -16, 4]].forEach(([s, t, a, b]) => {
        tl.fromTo(s, { scale: 0, rotation: a, opacity: 0 }, { scale: 1, rotation: b, opacity: 1, duration: 0.34, ease: "back.out(2.6)" }, t);
        tl.to(s, { y: -10, duration: 0.5, ease: "sine.inOut" }, t + 0.36); });''')
host("w2-back", 20.2, 26.99, 16); host("w2-front", 20.2, 26.99, 44)
# ------------------------------------------------------------------ H. one of the Leading / AI tech / Platform  (27.0 – 30.9)
scene("leading-back", '''    <div id="lb-grp" class="grp" style="transform-origin: 540px 900px" data-layout-allow-overlap>
      <div id="lb-cardwrap" style="position:absolute; left: 362px; top: 398px; width: 356px; height: 490px">
        <div class="rcard" style="inset: 0"><div class="rin" style="background: #0e1420"><img src="assets/img/vidiq.jpg" style="position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover" /></div></div>
        <div id="lb-pink" class="pinkov"></div>
      </div>
      <div id="lb-l" class="lead" style="left: 120px; top: 130px"><span>one of the</span></div>
      <div id="lb-hero" class="hero" style="top: 164px; font-size: 240px">Leading</div>
      <div id="lb-ai" class="pill" data-layout-allow-occlusion style="left: 190px; top: 428px">Top 5%</div>
      <div id="lb-tech" class="pill" data-layout-allow-occlusion style="left: 654px; top: 428px">of creators</div>
    </div>''', '''
      tl.fromTo("#lb-cardwrap", { scale: 0.6, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.22, ease: "expo.out" }, 0.3);
      tl.fromTo("#lb-pink", { opacity: 0.9 }, { opacity: 0, duration: 0.28, ease: "power2.out" }, 0.32);
      lead("#lb-l span", 0.98, -30, 14);
      slide("lb-hero", 1.3, 0.06);
      swipe("#lb-ai", 2.55, -220);
      swipe("#lb-tech", 3.1, 220);
      tl.to("#lb-cardwrap", { y: -10, duration: 1.8, ease: "sine.inOut" }, 0.6);
      exitTo("#lb-grp", 3.72, 0.4);''', THUMB)
scene("leading-front", '''    <div id="lf-grp" class="grp" style="transform-origin: 540px 900px" data-layout-allow-overlap>
      <div id="lf-hero" class="hero" style="top: 1262px; font-size: 190px">Platform</div>
      <div id="lf-sub" style="position:absolute; left: 0; width: 1080px; top: 1456px; text-align: center; font-family: Inter, sans-serif; font-style: italic; font-weight: 300; font-size: 70px; color: #fff; text-shadow: 0 3px 0 rgba(40,0,6,.55), 0 6px 18px rgba(40,0,6,.5)">in AI &amp; tech</div>
    </div>''', '''
      rise("lf-hero", 1.76, 0.05);
      tl.fromTo("#lf-sub", { y: 40, opacity: 0, filter: "blur(10px)" }, { y: 0, opacity: 1, filter: "blur(0px)", duration: 0.18, ease: "expo.out" }, 2.6);
      exitTo("#lf-grp", 3.72, 0.4);''')
host("leading-back", 27.0, 30.92, 17); host("leading-front", 27.0, 30.92, 45)
# ------------------------------------------------------------------ I. But none of it happened Alone  (30.9 – 32.8)
scene("alone-back", '''    <div id="al-grp" class="grp" style="transform-origin: 540px 600px" data-layout-allow-overlap>
      <div id="al-l" class="lead" style="left: 150px; top: 300px"><span>But&nbsp;</span><span>none&nbsp;</span><span>of it&nbsp;</span><span>happened</span></div>
      <div id="al-hero" class="hero" style="top: 330px; font-size: 250px">Alone</div>
    </div>''', '''
      const ws = document.querySelectorAll("#al-l span");
      [[0.26, -20, 16], [0.38, 14, -14], [0.56, -10, 18], [0.86, 20, -12]].forEach(([t, dx, dy], i) => lead(ws[i], t, dx, dy));
      slide("al-hero", 0.98, 0.08, -110);
      exitTo("#al-grp", 1.78, 1.35);''')
host("alone-back", 30.9, 32.8, 18)
# ------------------------------------------------------------------ J. 300K+ of you / 30M+ views  (32.8 – 38.2)
scene("subs-back", '''    <div id="sb-grp" class="grp" style="transform-origin: 540px 600px" data-layout-allow-overlap>
      <div id="sb-l1" class="lead" style="left: 74px; top: 246px"><span>More than</span></div>
      <div id="sb-l2" class="lead" style="left: 830px; top: 246px"><span>of you</span></div>
      <div id="sb-h1" class="hero" style="top: 300px; font-size: 214px; line-height: 1.05">300K+</div>
      <div id="sb-h2" class="hero" style="top: 486px; font-size: 214px; line-height: 1.05">30M+</div>
      <div id="sb-tail" class="lead" style="left: 800px; top: 724px"><span>views</span></div>
    </div>''', '''
      lead("#sb-l1 span", 0.08, -30, 16);
      rise("sb-h1", 0.24, 0.07);
      lead("#sb-l2 span", 1.06, 30, -14);
      rise("sb-h2", 3.26, 0.08);
      lead("#sb-tail span", 4.4, 30, -10);
      exitTo("#sb-grp", 5.2, 0.4);''')
scene("subs-front", '<div id="sf-grp" class="grp" style="transform-origin: 300px 1200px">' + cards("sf", "0 views", "0 subscribers", "0", "up", thumb="th4") + '</div>', cards_js("sf", 2.5, 0.4, 2.8, 2.56) + '''
      const K = (v) => (v >= 1000 ? Math.round(v / 1000) + "K" : Math.round(v) + "");
      const M = (v) => (v >= 1e6 ? (v / 1e6).toFixed(v >= 29.95e6 ? 0 : 1) + "M" : v >= 1000 ? Math.round(v / 1000) + "K" : Math.round(v) + "");
      count("sf-big", 0.5, 1.0, 300000, (v) => K(v) + (v >= 299500 ? "+" : "") + " subscribers");
      count("sf-v1", 3.2, 1.0, 30000000, (v) => M(v) + (v >= 29.95e6 ? "+" : "") + " views");
      count("sf-num", 3.2, 1.0, 30000000, (v) => M(v) + (v >= 29.95e6 ? "+" : ""));
      draw("#sf-gr", 3.1, 1.0);
      tl.fromTo("#sf-dot", { opacity: 0 }, { opacity: 1, duration: 0.05 }, 4.08);
      exitTo("#sf-grp", 5.2, 0.4);''', CARDS)
host("subs-back", 32.8, 38.25, 19); host("subs-front", 32.8, 38.25, 46)
# ------------------------------------------------------------------ K. So genuinely, Thank you / I'm still learning too  (38.2 – 41.35)
scene("thanks-back", '''    <div id="tk-grp" class="grp" style="transform-origin: 540px 600px" data-layout-allow-overlap>
      <div id="tk-l" class="lead" style="left: 110px; top: 306px"><span>So&nbsp;</span><span>genuinely,</span></div>
      <div id="tk-hero" class="hero" style="top: 344px; font-size: 196px">Thank you</div>
    </div>
    <div id="tk-twg" class="grp"><div id="tk-tw" class="tw" style="left: 196px; top: 372px"><span>I'm</span><span>still</span><span>learning</span><span>too</span></div></div>''', '''
      const ws = document.querySelectorAll("#tk-l span");
      lead(ws[0], 0.3, -20, 16); lead(ws[1], 0.5, 16, -14);
      slide("tk-hero", 0.78, 0.055, -110);
      exitTo("#tk-grp", 1.78, 0.4);
      typeBars("tk-tw", [1.86, 2.0, 2.26, 2.5]);
      tl.to("#tk-twg", { opacity: 0, filter: "blur(10px)", duration: 0.12, ease: "power2.in" }, 3.0);''')
host("thanks-back", 38.2, 41.36, 20)
# ------------------------------------------------------------------ L. So what should we Build next?  (41.35 – 43.5)
Q = "What should we build next?"
qspans = ''.join(f'<span class="qc">{"&nbsp;" if c == " " else c}</span>' for c in Q)
scene("next-back", f'''    <div class="grp" data-layout-allow-overlap>
      <div id="nx-card" class="rcard" style="left: 130px; top: 170px; width: 820px; height: 290px"><div class="rin" style="background: #fff">
        <img src="assets/img/avatar.jpg" style="position:absolute; left: 26px; top: 26px; width: 84px; height: 84px; border-radius: 50%; object-fit: cover; border: 3px solid #e5021a" />
        <div style="position:absolute; left: 128px; top: 30px; font-weight: 800; font-size: 32px; color: #15151a">@TheMetaverseGuy</div>
        <div style="position:absolute; left: 128px; top: 72px; font-size: 28px; color: #6b6b76">Add a comment…</div>
        <div id="nx-q" style="position:absolute; left: 30px; top: 140px; font-weight: 700; font-size: 52px; color: #15151a; letter-spacing: -0.02em; white-space: nowrap">{qspans}</div>
        <div style="position:absolute; right: 26px; top: 30px; width: 150px; height: 56px; border-radius: 30px; background: #e5021a; color: #fff; font-weight: 800; font-size: 28px; line-height: 56px; text-align: center">Reply</div>
      </div></div>
      <div id="nx-r1" class="pill" style="left: 70px; top: 486px; font-size: 40px">an AI agent</div>
      <div id="nx-r2" class="pill" style="left: 420px; top: 506px; font-size: 40px">a SaaS</div>
      <div id="nx-r3" class="pill" style="left: 690px; top: 486px; font-size: 40px">a mobile app</div>
      <div id="nx-l" class="lead" style="left: 110px; top: 608px"><span>So what should we</span></div>
      <div id="nx-hero" class="hero" style="top: 648px; font-size: 176px">Build next?</div>
    </div>''', f'''
      tl.fromTo("#nx-card", {{ scale: 0.1, opacity: 0, rotation: -10, y: 420 }}, {{ scale: 1, opacity: 1, rotation: -2, y: 0, duration: 0.34, ease: "back.out(1.7)" }}, 0.05);
      document.querySelectorAll("#nx-q .qc").forEach((s, i) => {{ tl.fromTo(s, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01 }}, 0.28 + i * 0.045); }});
      lead("#nx-l span", 0.2, -30, 14);
      slide("nx-hero", 0.86, 0.05);
      pop("#nx-r1", 1.0, -24, -5); pop("#nx-r2", 1.28, 18, 3); pop("#nx-r3", 1.56, 22, 5);
      tl.to("#nx-card", {{ y: -8, duration: 1.2, ease: "sine.inOut" }}, 0.5);''')
host("next-back", 41.35, DUR, 21)

# =============================================================== FX (pixel blocks are automatic; list the event-driven ones)
n_clusters = build_fx(
    extra=[(1.08,520,1180),(1.18,600,900),(1.32,300,420),(1.36,760,820),(3.95,250,760),(4.1,230,1090),(4.3,380,1330),(13.3,300,600),(13.4,800,560),(18.15,250,760),(18.3,230,1090),(18.45,380,1330),
                 (27.25,300,420),(27.3,770,820),(33.2,230,1090),(35.3,250,760),(35.6,380,1330),(38.3,520,1180),(38.4,600,900),(41.4,200,480),(41.5,860,470),(42.35,120,560),(42.6,560,590),(42.9,900,560)],
    rings = [(1.2, 540, 900, 1.6, 0.45), (3.62, 600, 1150, 1.6, 0.4), (7.85, 540, 1000, 1.7, 0.6), (13.3, 600, 400, 1.5, 0.45), (17.87, 600, 1150, 1.6, 0.4),
         (20.3, 540, 1000, 1.7, 0.6), (27.04, 540, 640, 1.5, 0.42), (32.82, 600, 1150, 1.6, 0.4), (39.0, 540, 620, 1.7, 0.6), (41.4, 540, 320, 1.5, 0.45)],
    pinks=[1.24, 27.02],          # soft pink flash behind a card reveal
    rises=[1.0, 38.12],           # rising light ribbon (pull-out / push-in transitions)
    worlds=[7.75, 20.2],          # streak + white-out into each sky world
)

# =============================================================== SFX  s(name, volume, *times)
s('glitch-3', .45, 0); s('whoosh-short', .35, .1, 1.82, 2.2, 7.97, 8.84, 13.25, 16.2, 16.76, 21.8, 22.96, 25.45, 29.55, 30.1, 41.36)
s('click-soft', .4, .14, .34, 1.42, 2.5, 4.96, 6.22, 11.72, 13.67, 18.4, 19.05, 28.3, 28.75, 31.9, 33.05, 36.05, 39.0, 42.2)
s('whoosh', .52, .98, 3.42, 7.42, 17.67, 19.87, 30.85, 32.62, 38.1)
s('pop', .4, 1.16, 1.26, 1.36, 21.9, 22.04, 22.18, 23.1, 23.24, 23.38, 3.95, 4.1, 4.3, 8.15, 13.3, 13.42, 13.67, 18.15, 18.3, 18.45, 25.95, 26.15, 26.35, 27.3, 33.2, 35.3, 35.6, 41.4, 42.35, 42.63, 42.91)
s('impact-bass-1', .3, 3.62, 17.87, 32.82); s('impact-bass-1', .45, 7.77, 20.22, d=1.4); s('impact-bass-1', .25, 39.0)
s('click', .3, 3.84, 9.82, 10.12, 22.3, 23.65)
s('key-press', .35, 7.88, 8.06, 8.26, 8.5, 11.36, 11.52, 20.28, 20.56, 20.86, 21.2, 40.06, 40.2, 40.46, 40.7)
s('glitch-1', .5, 11.1, 26.83); s('typing', .35, 41.62)

# =============================================================== CAMERA (presenter framing over time; see EDITING_GUIDELINES.md)
CAMERA = r'''
      tl.set(cams, OPEN, 0);
      tl.fromTo(cams, OPEN, { ...BIG, duration: 0.57, ease: "expo.out" }, 0.08);             // A push-in
      tl.to(cams, { ...ORB, duration: 0.42, ease: "power3.inOut" }, 1.03);                 // B pull-out with ribbon
      zoomThrough(3.6, ORB, 3.55);                                                          // C reframed right
      tl.to(cams, { ...about(RIGHT2, 1.04, 610, 1000), duration: 0.28, ease: "power2.in" }, 7.47);
      world(7.75, [[8.87, 1.15, 0.12, "expo.out"]]);                                          // D world 1
      const E0 = S(0.66, 540, 1795), E1 = S(0.63, 540, 1795), E2 = S(0.58, 540, 1790), E3 = S(0.56, 540, 1790);
      tl.set("#cutmask", { "--m": "44%" }, 11.26);
      tl.set(cams, E0, 11.26);
      tl.to(cams, { ...E1, duration: 1.95, ease: "none" }, 11.27);                            // E slow zoom-out
      tl.to(cams, { ...E2, duration: 0.25, ease: "expo.out" }, 13.27);                        //   layout drops for the cards
      tl.to(cams, { ...E3, duration: 4.2, ease: "none" }, 13.52);
      zoomThrough(17.85, E3, 1.8);                                                            // F reframed right
      tl.to(cams, { ...about(RIGHT2, 1.04, 610, 1000), duration: 0.28, ease: "power2.in" }, 19.92);
      world(20.2, [[21.83, 1.12, 0.12, "expo.out"], [23.0, 1.2, 0.12, "expo.out"], [25.4, 1.08, 0.5, "power2.inOut"]]); // G world 2
      tl.set("#cutmask", { "--m": "44%" }, 26.99);
      tl.set(cams, S(0.56, 540, 1810), 26.99);
      tl.to(cams, { ...SMALL, duration: 0.3, ease: "expo.out" }, 27.0);                       // H small wide, card above head
      tl.to(cams, { ...S(0.5, 540, 1795), duration: 3.4, ease: "none" }, 27.3);
      tl.to(cams, { ...BIG, duration: 0.5, ease: "expo.out" }, 30.9);                         // I push-in: "Alone"
      zoomThrough(32.8, BIG, 4.85);                                                           // J reframed right
      tl.to(cams, { ...BIG, duration: 0.45, ease: "power3.inOut" }, 38.12);                   // K "Thank you"
      tl.to(cams, { ...S(0.66, 540, 1800), duration: 1.33, ease: "sine.inOut" }, 40.0);       //   slow zoom-out
      tl.to(cams, { ...S(0.58, 540, 1790), duration: 0.25, ease: "expo.out" }, 41.36);        // L cards pop, layout drops
      tl.to(cams, { ...S(0.56, 540, 1790), duration: 1.85, ease: "none" }, 41.61);
'''
n_scenes, n_sfx = build_index(CAMERA, music_vol=0.3)
print("scenes:", n_scenes, "sfx:", n_sfx, "clusters:", n_clusters)
