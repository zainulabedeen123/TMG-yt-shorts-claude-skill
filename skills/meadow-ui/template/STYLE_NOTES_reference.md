# Style notes: "I didn't set a single keyframe in this video" reel (the Meadow UI style)

The source is a third-party Instagram reel (`ref.mp4`, 36.1 s, 1080×1920, 50 fps, AAC 48 kHz, −14.1 LUFS integrated).
- Its contact sheets (4 fps) are in `sheets/s_01..06.jpg`, the transition strips (12.5 fps) in `trans_a.jpg` / `trans_b.jpg`, and full-resolution stills in `frames/` (`look_*.jpg` tiles four at a time).
- The word timings (whisper) are in `tx/transcript.json`.

## 1. What kind of video it is
- **100% motion graphics, driven by one voiceover.** No cutout presenter, no b-roll footage.
- **The presenter appears only as UI:**
  - an avatar circle at the start;
  - a talking-head clip inside a phone preview (editor beat);
  - a Memoji avatar on the end card.
- **The world is a desktop OS.** macOS windows, the Dock, an iOS Dynamic-Island pill, notification banners, Instagram comments and a mouse cursor all float on a photographic **sky-and-meadow wallpaper** (blue sky, big white cumulus, a bright green meadow, a winding river reflecting the sky).
- **Story through UI actions:** every claim in the voiceover is *shown* as an interface doing it.
  - "without touching any editing software": the cursor removes the editing app from the Dock.
  - "connect X to Claude": the cursor clicks Connect and it turns into Connected.
  - "give it your script": files are dragged into a chat box.
  - "comment ANIMATE": the word is typed into a comment field and posted.

## 2. Global look
| Element | Value |
|---|---|
| Canvas | 1080×1920; safe content x 54–1026 |
| Font | SF Pro Display (system). Use **Inter** at −0.01 em tracking: same geometry |
| Caption type | 46–48 px, weight 500, colour #1d1d1f on light scenes / #fff on dark, line height 1.5, centred, max width ~980 px |
| Hero type | 92–96 px weight 700, tracking −0.03 em, white on the dark intro |
| Accent blue | #3a7bf2 (highlighted words like "invideo", "edit.", "ANIMATE", selection rings, timeline chips) |
| Pink | #e8266e (the circle in the "Motion" design) |
| Green | #34c759 (Connected button, Messages icon, waveform is darker #2c8a5e) |
| Coral | #e0704f (send button, sparkle spinner) |
| Dark window | #262624 body, #2f2f2d inner panels, 1 px rgba(255,255,255,0.08) border, radius 26 px |
| Light window | #f6f7f4 at ~92% with backdrop blur, 1 px white border, radius 26 px, shadow 0 30px 80px rgba(0,40,20,0.25) |
| Glass tiles/pills | rgba(255,255,255,0.55–0.75) + backdrop blur 20 px + 1 px rgba(255,255,255,0.8) border |
| Shadows | Soft and large; never hard |
| Traffic lights | 13 px dots #ff5f57 #febc2e #28c840, 8 px gap, top-left 20 px in |

## 3. Motion language (applies to everything)
- **Blur-in:** every element enters from blur.
  - Opacity 0 → 1, blur 12–20 px → 0, scale 0.94 → 1 (or x +20 px), 0.35–0.5 s, expo.out / power3.out.
  - Nothing pops in hard.
- **Blur-out:** the same in reverse, 0.2–0.3 s, power2.in.
- **Live camera:** content drifts slowly (scale 1 → 1.03 over a beat). The wallpaper pans vertically between scenes (horizon low, then high), so every scene has a different crop of sky and meadow.
- **The cursor is a character:**
  - It glides on eased curves (power2.inOut, 0.4–0.7 s).
  - A click squashes it (scale 0.85, 0.08 s) and spawns a **halftone ripple**: a ring of small blue dots (Ø 6 px, grid 14 px) expanding from 0 to ~360 px and fading over 0.6 s.
- **Typing** runs at ~30 characters/s with a blinking caret.
- **Selection:** a 3 px blue ring plus a round blue check badge top-right.

## 4. Captions (the spine of the video)
- **One caption block, top-centre.** On light scenes its top is y ≈ 230–330. On the dark intro it sits mid-screen, at y ≈ 880.
- **Words build in one at a time as they are spoken**, about 0.05 s before the word.
  - Each word: opacity 0, blur 10 px, x +18 px → sharp, 0.25 s, power3.out.
  - The block stays centred, so earlier words slide left slightly as the line grows (re-centre over 0.25 s).
- **The line wraps** onto 2–3 lines: the whole sentence stays on screen until the next sentence.
- **One or two key words per sentence turn accent blue** ("invideo", "edit.", "ANIMATE").
- **On the scene change** the caption leaves with the scene: a horizontal whip with motion blur, or a blur-out. The next sentence starts on the new scene.
- **The intro uses a hero caption:**
  - a small lead "You can now create";
  - a huge bold "motion graphics" with a blue-white shimmer sweeping through the letters;
  - a small line with an app icon: "[icon] like these".

## 5. Beat catalogue (timeline of the reference)
| t (s) | Voice | Visual |
|---|---|---|
| 0.0–0.6 | "You can now" | Dark navy stage with a radial blue glow. Words blur in centre. A white dot drops in from the top, bounces |
| 0.6–2.2 | "create motion graphics like these" | The dot grows into an avatar circle (white ring, blue glow). The caption becomes the hero stack. The avatar then shrinks and the hero dissolves |
| 2.2–2.6 | "without" | Hero blur-out. The avatar shrinks into the icon of a dark Dynamic-Island pill "invideo · Building your timeline" with a spinning coral sparkle |
| 2.6–3.0 | "touching" | **Curtain lift:** the dark stage is a huge rounded panel that slides up off screen (0.35 s), revealing the meadow wallpaper. The pill turns light glass, the caption turns dark |
| 3.0–4.8 | "any editing software" | The Dock slides up and blurs in (6 icons). The cursor hovers the editing app, a tooltip "Editing software" appears, right-click opens a context menu (Open / Show in Finder / Options / **Remove from Dock** highlighted). Click: the icon lifts out and **dissolves into a halftone puff**, the Dock closes the gap |
| 4.8–5.3 | (whip) | **Horizontal whip:** the whole scene (caption, Dock, pill) slides left about one screen width with heavy horizontal motion blur |
| 5.3–7.4 | "And every graphic in this video was made that way" | 2×2 grid of phone screens builds in with **pixel-block reveals** (blocks appear in random order, then the screen resolves). Each phone shows a mini version of another scene and a label pill (Pixel, Halftone, Slice, Glass). The screens swap content once. A pill "Claude + invideo" pops in at the bottom |
| 7.4–8.1 | (whip) | Grid and caption whip left. The wallpaper re-frames (more meadow) |
| 8.1–9.5 | "And here's how you can do it for yourself" | A dark Claude-style window (Settings › Connectors) blurs in. Rows fade in: Notion, YouTube, invideo, each with a Connect button |
| 9.6–11.4 | "First, connect invideo to Claude" | The cursor glides to the invideo row (coral highlight border) and clicks Connect: ripple, the button turns green "Connected". "invideo" in the caption is blue |
| 11.5–15.4 | "Give it your script, your voiceover and the look you want by dropping some references" | The window cross-fades to a chat composer ("✳ Afternoon, Daniel", input "How can I help you today?", + button, connector chip, coral send, suggestion chips). Files sit on the meadow below the window (TXT, WAV and three phone "references"). The cursor drags each one up into the composer: it lands as an attachment chip with a ripple. The prompt types itself: "Make a motion graphics Reel from my voiceover." |
| 15.6–16.2 | (whip) | Window whips left with motion blur |
| 16.1–21.3 | "Animated text, Apple morph animations, 3D camera moves, anything you can imagine" | **Feature tiles**, frosted glass, label pill bottom-left, popping in one per phrase: (1) "Animated text": the word "Motion" with a colour wave running through its letters; (2) "Apple morph": blue tile, a white circle morphing into a pill and back (gooey); (3) "3D camera": phones orbiting in 3D on green; (4) "Anything": a dark iMessage-style thread. The grid sits low, then rises as row 2 arrives |
| 21.3–22.0 | (whip) | Tiles whip left; a light window slides in from the right |
| 22.0–25.3 | "It then designs a look for each one, which you can pick from" | Light window "Choose a look": three phone cards build in one by one (Clean, Bold, Glass), each a live mini design. The cursor hovers Bold and clicks: blue ring + check badge, ripple; the others blur away |
| 25.3–27.7 | "Then it animates every word to your voice" | The selected card grows into an **editor**: a phone with the talking-head clip and big bold captions highlighting word by word (blue for the active word), a progress bar; below, a Timeline panel with a ruler, blue word chips appearing at their times, a green waveform and a red playhead sweeping in sync |
| 27.7–30.4 | "Every piece is its own layer, which you can edit" | The phone design tilts into 3D (rotateX ~55°, rotateZ ~−35°) and **explodes into stacked layers** with labels (Text, Shapes, Image, Background). The cursor hovers the top layer: blue outline, ripple. "edit." in blue |
| 30.4–30.9 | (match cut) | The layers collapse back into one flat card, which grows to fill an Instagram-style window: the same design (pink circle, "Motion") becomes the post |
| 30.8–34.0 | "Comment ANIMATE and we send you the setup and all the prompts I used" | IG window: a big "Motion" title, heart/comment counts on the right. The Comments sheet slides up (two comments). "ANIMATE" types into the comment field, the cursor clicks Post, the comment lands at the top with a heart pop. A green glass notification "justdodani sent you a message" drops in, then reply chips "The setup" and "All my prompts". "ANIMATE" is blue in the caption |
| 34.0–34.4 | (iris) | Everything dims to black with a vignette closing in |
| 34.4–36.1 | — | End card: black, Memoji avatar with a dark blue halo, the handle "@justdodani" blurs in letter by letter. The avatar winks |

## 6. Transitions (exact recipes)
1. **Curtain lift** (dark → light):
   - The dark stage is a rounded-bottom panel (radius ~60 px) that slides up −110% in 0.35 s, power2.in.
   - It has a soft 40 px shadow edge.
   - The wallpaper under it starts blurred (8 px) and sharpens over 0.4 s.
2. **Whip left** (scene → scene):
   - The outgoing scene does x 0 → −1.1 W over 0.32 s, power3.in, with a **horizontal motion blur** ramping 0 → 60 px (directional, x only).
   - The incoming scene does x +0.6 W → 0 over 0.4 s, power3.out, its blur 40 → 0, starting 0.12 s before the outgoing one finishes.
   - The caption whips with its scene.
   - The wallpaper moves the opposite way vertically (re-frame) at the same time.
3. **Pixel reveal** (element in):
   - A grid of 10–14 px blocks in the element's dominant colours (black, blue, white, green) appears in random order over 0.3 s.
   - The real element then fades up under them while the blocks drop out, 0.25 s.
4. **Halftone dissolve** (element out): the element blurs and shrinks while a cloud of blue/grey dots expands from it and fades (0.5 s).
5. **Window cross-morph:** inside the same window frame, the old content blurs out and the new content blurs in. The frame stays and resizes smoothly.
6. **3D match cut:** tilt → explode → collapse → flatten → grow into the next scene's main element.
7. **Iris to black:** a vignette closes in while everything dims to black over 0.35 s; the end card blurs in on black.

## 7. Sound (measured; the mix sits near mono)
- **Voice** carries it: clean, close, bright, −14 LUFS integrated for the mix.
- **Music:** a soft electronic bed, low in the mix. The low-band autocorrelation peaks at 0.47 s, so about 126–128 BPM. It is barely audible under speech and fills the gaps.
- **SFX on nearly every visible action.** The high band onsets come every 0.15–0.4 s:
  - soft UI clicks (cursor);
  - light "tick" pops on each element appearing;
  - airy whooshes on whips (low-band hits at 4.82, 7.91, 15.99, 21.65 and 30.49 s line up with the whips);
  - keyboard ticks while typing;
  - a glassy shimmer on halftone ripples;
  - a bright confirmation chime on Connected and on Post.
- **Nothing is loud or cinematic:** no booms or risers. Everything is short and soft.

## 8. What makes it look expensive
- Everything is sharp at 1080 (vector UI, real text). Only motion is blurred.
- Generous spacing, real UI proportions, true macOS details (traffic lights, menu highlight, tooltip arrow, Dock reflection dots).
- Constant small motion: the camera drifts, the wallpaper pans, the cursor never teleports.
- Every scene is staged where the caption tells you what to look at and the UI proves it a beat later.
