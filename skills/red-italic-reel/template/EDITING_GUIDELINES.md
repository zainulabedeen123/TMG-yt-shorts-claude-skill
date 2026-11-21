# Red Italic reel: editing guidelines

A talking-head Short/Reel style: the presenter sits full-body on a light studio backdrop, huge glossy red italic words build letter by letter behind their head, red-framed cards and pills pop around them, and every transition is a zoom, a light ribbon, a halftone burst, a white-out or a glitch. The worked example is "My Intro" (43.5 s): `tools/build_example.py`; its finished video and frames are in the skill's `preview/` folder and its source media in `example/`. The frame-by-frame analysis of the reference reel is `STYLE_NOTES_reference.md`.

It is a HyperFrames project. Load `/hyperframes` for the contract before building.

## 1. What the user provides

- **Footage:** vertical 1080×1920, one continuous take, presenter seated full-body and centred (feet near y≈1890, head top near y≈120), plain light backdrop, camera locked off, head steady. HeyGen avatar footage works. The speech in the footage is the voiceover.
- **Script:** the words spoken. Never rewrite their copy; only choose which words become hero words.
- **Optional real material:** thumbnails, clips of their videos, screenshots, logos, badges. Use real material wherever a card appears; a mock card is a placeholder and must be reported as one.

If the footage breaks the framing rule (standing, off-centre, busy background), say so before building: the camera states and head-occlusion numbers below assume it.

## 2. Pipeline

Work in a copy of this template folder, made with `python "<skill folder>/scripts/new_project.py" "<project folder>"` (default project folder: an `edit` folder next to the footage). Never edit the template itself.

| Step | Command (from the project folder) | Notes |
|---|---|---|
| Prep | `python tools/prep.py "<footage>"` | Encodes `assets/footage.mp4`, prints word timings (`assets/words.json`), crops `assets/img/avatar.jpg`, cuts out `assets/cutout.webm`. The cutout runs at about 1 frame/s on CPU: run it in the background and plan the beats meanwhile |
| Media | ffmpeg | Put clips in `assets/vid/` (H.264, `-g 12`, muted, cropped to the card's aspect, 1.5–5 s) and images in `assets/img/` |
| Plan | — | Split the script into beats (section 3). Write the plan down before coding |
| Build | `python tools/build.py .` | Rewrite `tools/build.py` for this video first (section 6). It regenerates `compositions/*.html` and `index.html` |
| Music | `python tools/music.py assets/music/bed.wav <DUR> --drops ... --soft ...` | Placeholder bed. Drops end on each transition |
| Check | `npx hyperframes check --json` | Section 8 lists the known false positives |
| Look | `npx hyperframes snapshot --at <times> --no-end -o ../work/snap` | Mid-point of every beat, plus 0.1 s after each transition. Read the contact sheets |
| Render | `npx hyperframes render --fps 60 --quality delivery --skill hyperframes -o ../work/render_60.mp4` | 60 fps is required: several effects last 1–2 frames. Run in the background |
| Post | `python tools/post_fx.py ../work/render_60.mp4 "../<Title> - edit v1.mp4" --zoom <cuts> --glitch <cuts>` | Adds the opening negative flash, zoom-through blur and glitch cuts. Re-run after every re-render |
| Review | ffmpeg contact sheet of the final file at 4 fps | Check every beat; measure loudness with `ebur128` (target about −14 LUFS) |

## 3. Planning the beats

One beat per spoken phrase, 1.0–4 s each (a 2-line hero beat can run to 5 s; a sky world to 7 s with internal punch-ins). A new animated element should start every 0.3–1 s. Alternate framings so the presenter is never static for more than about a second.

For each beat choose:
- **Hero word(s):** 1–2 words, Title case, the meaning of the line ("Years", "No idea", "230K", "Thank you"). Numbers make the best heroes.
- **Lead-ins:** the small italic words around it ("Two … ago", "Honestly, … I had").
- **A visual:** card, pills, counter, clip, or nothing for sincere lines.
- **The framing and the transition in.**

### Beat catalogue (all built in `tools/build_example.py`)

| Beat | Use for | Framing | Built with |
|---|---|---|---|
| **Hero push** ("Years", "Alone", "Thank you") | Opening line, sincere/short lines | `BIG`, fast push-in | lead-ins scatter in, hero `slide()` behind the head |
| **Orbit** | "my first videos", a body of work | `ORB` | `ring()` + `ring_js()` in a back and a front scene: 6 clip cards circle the head, behind at the top, in front at the bottom. Hero on top, second hero over the legs |
| **Card above head** ("Leading / Platform") | A credential, badge, profile | `SMALL` | red-framed card revealed in a halftone burst, hero above it, two pills swipe onto its corners, second hero in front over the legs with a white italic sub-line |
| **Reframed right + cards** ("No idea / Anyone", "300K+ / 30M+") | Contrast, stats, counters | `RIGHT0→RIGHT2` after a zoom-through | two stacked `rise()` heroes top, lead-ins bracket them, `cards()` at left (video card, channel card, phone graph) with `count()` counters and `draw()` graph |
| **Sky world** ("REAL APPS / AI / ON CAMERA", "1,000+ / 450 / PRODUCTS") | A list, a claim, a change of energy | cutout only, `WORLD`, punch-ins | `world_bg()` + `world_js()`; typed Oswald lead line, extended-caps Montserrat `.cap` words `rise()`; front scene holds clouds, rocket, 3D icons, popping cards. Finished lines can collapse into a running list |
| **Typewriter + cards pop** ("Then one / Mobile App" → "230K") | A story turn with proof | slow zoom-out, then layout drops | `typeBars()` lead, hero `slide()`, then cards pop above the head (real clip), number hero behind the head, pills swipe beside the head |
| **Comment card** ("Build next?") | Closing question / CTA | layout drops | comment card types the question, reply pills pop, hero behind the head, hold to the end |

End on a hold, not an end card. Loud claims use red; nothing in this style marks a "problem" with a different colour.

## 4. Timing rules

- Everything follows the **voice**: a hero's first letter starts 0.1–0.3 s **before** its word is spoken; lead-ins land on their own word.
- Per-letter stagger: `slide()` 0.06–0.09 s, `rise()` 0.04–0.07 s. Shorter stagger for longer words.
- Transitions sit in the gaps between phrases. Scene hosts start/end exactly on the cut time.
- Exits are always zoom-scale with blur (`exitTo(sel, t, 0.4)` sucks into the presenter, `1.35` flies at the camera). Nothing slides out sideways.
- A scene host's `start` is its clock zero: every time inside a scene is local (`global − host start`).

## 5. Layout numbers (1080×1920)

Camera state = `S(scale, centreX, feetY)`; the source feet are at y 1890 and the head spans about y 120–520.

| State | Value | Head top lands at | Hero placement |
|---|---|---|---|
| `OPEN` | `S(0.53, 540, 1700)` | — | start of the opening push |
| `BIG` | `S(0.8, 540, 1890)` | ≈ 474 | hero `top: 330–344`, 190–250 px |
| `ORB` | `S(0.7, 540, 1880)` | ≈ 641 | ring centre y 906, hero top 150 |
| `SMALL` | `S(0.52, 540, 1800)` | ≈ 880 | card at y 400–890, hero top 150–164 |
| `RIGHT0/1/2` | `S(0.64→0.62→0.67, 600–610, 1760)` | ≈ 610 | heroes at top 300 and 486–500, cards at x < 480 |
| mid | `S(0.66→0.56, 540, 1790–1800)` | 620–810 | hero top 574–650 |
| `WORLD` | `{x: -27, y: 679, scale: 1.05}` (cutout only) | ≈ 805 | poster block y 290–760 inside the glass phone |

- **Head occlusion:** a hero behind the head reads best with the head covering 30–55% of it; under 15% it floats. Tune the hero `top` or the camera scale, then check a snapshot.
- Hero font: Inter 900 italic, `letter-spacing: -0.045em`, 172–290 px; keep each hero inside 1000 px of width (about 9 characters at 196 px, 5 at 290 px).
- Lead-ins: Inter 300 italic 56 px `#8a1020`. Pills: 40–44 px. Nothing meant to be read under 28 px.
- Sky-world items must survive the punch-in: at scale 1.2 about (540, 1000), keep unscaled x within 98–981.
- The bottom 30% (y > 1330) is covered by platform UI on TikTok/Reels/Shorts. The style puts a second hero there anyway ("Tutorial", "Platform"); keep anything essential above it.

## 6. Writing `tools/build.py`

`tools/build.py` starts as a copy of the worked example. Keep its skeleton and rewrite four sections:

1. **SCENES.** One `scene(name, body_html, js, css="")` per layer per beat, then `host(name, start, end, z)`. z 10–29 sits behind the presenter cutout (which is z 30), z 40+ in front. Prefix every id with the scene (`ib-h1`). Engine helpers available inside a scene's JS: `slide(id, t, step, dx)`, `rise(id, t, step, dy)`, `lead(sel, t, dx, dy)`, `pop(sel, t, rot0, rot1)`, `swipe(sel, t, dx)`, `exitTo(sel, t, scale)`, `count(id, t, dur, to, fmt)`, `typeBars(id, [times])`, `draw(sel, t, dur)`. CSS classes: `.grp .lead .hero .cap .pill .rcard .rin .icon3d .tw .cloud .sky .gphone .gisland .wlead .wwith .mphone .mscr`. Python builders: `ring/ring_js`, `cards/cards_js`, `world_bg/world_js`, `FCLOUDS`, `ROCKET`, `prod`, `THUMB`, `CODE`, `CARDS`.
2. **FX.** `build_fx(extra=[(t,x,y)], rings=[(t,cx,cy,scale,dur)], pinks=[t], rises=[t], worlds=[t])`. Pixel-block clusters are automatic every 0.2–0.5 s in the top band; add `extra` ones beside each pop. A halftone ring goes on every card reveal, zoom-through resolve and world arrival. `rises` = rising light ribbon (start time, 0.36 s). `worlds` = cut time into each sky world (streak + white-out).
3. **SFX.** `s(name, volume, *times)`: `whoosh` on scale moves, `whoosh-short` on swipes and punch-ins, `pop` on cards and icons, `click-soft` on each hero's first letter, `key-press` on typed words, `impact-bass-1` on landings, `glitch-1` 0.16 s before each glitch cut, `glitch-3` at 0, `typing` under typed sentences.
4. **CAMERA.** GSAP on `cams` (plate + cutout together). Helpers: `zoomThrough(cut, fromState, slowDriftSeconds)`, `world(cut, [[t, k, dur, ease], ...])`. When leaving a world: `tl.set("#cutmask", {"--m": "44%"}, cut − 0.01)` then `tl.set(cams, state, cut − 0.01)`.

Videos inside scenes: `<video class="clip" muted playsinline data-start="<local>" data-duration="…">` with a unique id; transform a wrapper, never the video.

## 7. Transitions

| Transition | When | Pieces |
|---|---|---|
| Negative-glitch open | frame 0 | `post_fx.py` (default on) + `glitch-3` + push-in to `BIG` |
| Rising ribbon | pull-out or push between studio framings | `rises` + camera tween 0.42–0.45 s `power3.inOut` + `whoosh` |
| Zoom-through | into a reframed-right beat | `zoomThrough(cut, …)` + `post_fx --zoom cut` + ring at cut + 0.02 + `whoosh` at cut − 0.18 + `impact-bass-1` at cut + 0.02 |
| Streak + white-out | into a sky world | `worlds` + `world(cut, …)` + `whoosh` at cut − 0.33 + impact at cut + 0.02 |
| Glitch cut | out of a sky world | `post_fx --glitch cut` + `glitch-1` at cut − 0.16; the world host ends 0.01 s before the cut |
| Layout drop | cards pop above the head | camera to a smaller state in 0.25 s `expo.out` + ring + pops |
| Music drop-out | 0.07–0.2 s ending on every transition above | `music.py --drops` |

## 8. Checks and known false positives

- `text_occluded` (heroes behind the cutout), `outside_safe_zone` (top lead-ins, bottom hero), `panel_out_of_canvas` (clouds), `line_unread`, and `content_overlap` inside the small rotated cards are expected. Fix anything else, especially `text_box_overflow` and clipped card text.
- Look for: a hero not overlapped by the head, cards clipped by the frame edge during a punch-in, a connector line drawn before its card, text over the face, a counter stuck at 0.
- The `count()` text and the orbit positions are driven by `onUpdate`; if a still looks wrong, snapshot that exact time again before changing code.

## 9. Honesty rules

- Numbers on screen come from the user's script or material. If the script and their website disagree, use the script and tell them.
- Report every placeholder (mock thumbnails, letter-tile product icons, the synthesised music bed) in the hand-off.
- Quote badges and awards exactly as the source image words them.
- Say what was not checked (motion and audio are only checked as stills and a loudness number).
