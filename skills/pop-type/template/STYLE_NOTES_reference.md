# Reference analysis: "Building From Zero… The $1K Challenge" (Instagram reel, a motion designer's intro)

The reel itself is not stored in the skill. This file describes it in words and numbers.

## The file
- 1080 × 1080 (1:1), 60 fps, 33.6 s, AAC stereo.
- Mastered to −14.2 LUFS integrated, LRA 2.8 LU (very even), true peak +1.5 dBFS (it clips slightly).

## What it is
- A 100% motion-graphics piece driven by a voiceover: a creator introduces himself and his $1000 challenge.
- There is no footage and no presenter.
- Each sentence gets its own world: a new background colour and a new interface idea. Every spoken word, or small group of words, is animated on its own.
- No keyframes are visible in the result. Every element arrives out of blur, overshoots slightly and settles.

## Look
- **Type:** SF Pro Display, mostly Semibold (600), with tight tracking (about −0.02 em).
  - Main lines are 78–96 px on the 1080 frame: "Hey I'm a motion designer." runs about 920 px wide.
  - A line holds at most 2–5 words. When a line would run wider than the frame, the camera pans with it instead.
  - Bold (700) is used for single-word slams and "I'll keep making".
  - The interface pieces use SF Pro Text or an Inter-like face at 400–500.
- **Worlds** (sampled colours):
  - **white** `#fcfcfc`
  - **sky:** a radial blue `#5fa6f8`, with lighter `#9ec9fd`/`#b9dcff` clouds in the top-right and bottom-left corners. White type.
  - **mist:** white in the centre falling off to `#dde9fb`. Used under the icon orbit.
  - **skylite:** a vertical gradient from white at the top to `#b3dcf9` at the bottom. Used under the app carousel.
  - **amber spotlight:** a corner glow `#8a5a00`/`#754c00` in the top-right falling to black in the bottom-left. Used under the typewriter.
  - **navy:** black at the top, `#00254d`/`#003a75` in the bottom-left corner. Used under the composer and the segmented control.
  - **black** `#000`
- **Accent colours** (each word flashes in its accent colour as it enters, then usually settles to the base colour):
  - magenta `#e8177a` on "motion designer";
  - purple `#7b2ff2` and lime `#7fdc2a` on "I'll be posting on";
  - coral `#ec5a6a` on "making" and "happens";
  - blue `#2f7ff5` on "posting";
  - cyan `#1aa8ff` on "exciting".
- **Emoji:** Apple 3D emoji (wave, palette, sunglasses, desktop) pop in around the first line and bob gently.
  - The skill uses Microsoft Fluent 3D emoji (MIT licence) instead.
- **Sparkles:** white four-point stars on the sky world, spinning slowly.

## Beat table (reference timing)
| Time (s) | World | What happens |
|---|---|---|
| 0–1.6 | white | **"Hey I'm a motion designer."** Each word pops out of blur with overshoot. Words sit at different baselines, sizes and rotations while entering. "motion designer." flash magenta, then the whole line straightens and turns black (about 1.0 s). Four emoji fly in around it and bob. |
| 1.6–1.9 | → sky | **Whip:** the blue world slides in from the left under heavy horizontal motion blur, and the white world leaves to the right. |
| 1.9–3.5 | sky | **"my name is krish":** white words rise softly from the right with blur, at uneven heights that settle. Four sparkles pop and spin. The words blur out left to right. |
| 3.6–5.1 | mist | A grey blurred pill becomes a black pill. It types "challenging myself" with a sparkle as the caret. About 12 app icons spiral in (rotating in from a wider radius, blurred) and orbit the pill. At 5.0 the ring spins out (rotates, shrinks, blurs). |
| 5.2–7.3 | white | A squircle card with a grey "− 985 $ +" stepper counts up (number green while counting) and the bar fills blue to "1000 $". "video editing" types in above. A blue glow blooms and the card pushes in to about 1.6×. At 7.2 it zooms out to a point. |
| 7.3–9.2 | amber | A huge, thick yellow glowing caret drops in (blurred, tall), then **"For the last few years"** types on the voice in large translucent beige type. The camera follows the caret. The text backspaces fast and blurred, then a pixel-block glitch takes the frame. |
| 9.2–13.7 | navy | An AI chat composer (dark glass, "+", an image chip, a "Flash ⌄" model picker, a mic and a blue send button). The full sentence sits dim. As each word is spoken it lights blue and a blue caret walks after it, then it fades to pale. A dropdown opens under the picker, the camera moves to it, and the highlight steps down "Right now / I have / zero clients" on the voice. |
| 13.8–15.8 | navy | The composer blurs into an iOS segmented control "No audience / No agency / behind me". The thumb slides on each phrase, then the camera whip-zooms onto "behind me". |
| 15.8–16.1 | → white | **Iris:** the dark frame closes to a circle on white. The circle squashes into a blue blob, and the blob becomes an iMessage bubble. |
| 16.1–19.4 | white | Blue iMessage bubbles, "Just an obsession with" then "creating better videos", with words landing as spoken. The older bubble moves up and "Read 3:15 PM" sits under the latest one. The exit is a zoom-in blur. |
| 19.4–22.6 | skylite | **"I'll be posting on"** pops in (purple and lime flashes). A white app tile rises out of blur with blue arrow buttons either side. A hand cursor clicks next, and the tile slides through Instagram → X → YouTube on the voice. It blurs out. |
| 22.7–23.8 | white | **"I'll keep making"** cascades in letter by letter (each letter scaled up, rotated and blurred). "making" is coral. |
| 23.8–25.6 | white ↔ black | **"keep posting and see what happens":** hard world flips between black and white for 1–3 frames on word hits, and the camera whip-pans left with the line. "happens" is red. |
| 25.6–27.3 | white | **"land / my / first / client":** one huge bold word at a time, with hard swaps. A lilac box grows behind "client", the word dims, and the box shrinks into a deep-blue dot. |
| 27.3–30.0 | white | The dot becomes a "15" date circle and a lavender week bar fills to the right (16, 17… in purple). The rows above and below fly in wobbling, the camera pans right, and a "?" circle ends the row. It fades as the next words enter. |
| 30.0–31.9 | black | **"and that's what makes it exciting":** a pop line wider than the frame, so the camera follows it. "exciting" is cyan. |
| 32.0 | black | **Zoom burst** on "exciting": radial copies fly out with a blue flash. |
| 32.2–33.6 | black | **End card:** "thekrishray" types in letter by letter, swinging in (rotateY) with a strong white glow. |

## Motion rules measured
- **Word entrance:**
  - 0.35–0.45 s from blur 12–16 px and scale about 1.6–1.9, with a back-out overshoot.
  - The word lands at a jittered baseline (±0.3 em), scale (0.85–1.15) and rotation (±5°).
  - Everything straightens about 0.3 s after the line's last word.
- **Line growth:** each new word re-centres the whole line (0.4 s, power3.out). When the line is wider than the frame, the camera pans instead.
- **Whips:** 0.3–0.4 s of horizontal Gaussian blur (60–80 px). The incoming world slides in from the left.
- **Camera:** every scene drifts (a slow push of 3–8%), and UI scenes pan to follow the caret or the menu.
- **Exits:** blur-out left to right (0.03–0.04 s stagger), zoom to a point, zoom-through, spin-out, iris, glitch blocks, hard cut.

## Sound
- **Stems** (separated with HDemucs):
  - voice about −16 LUFS;
  - a low sustained pad and sub at about −24 dB under everything. There is no beat. The roots move slowly (G, E♭, A♭, F, C);
  - sparse bright bell notes (C, D, G, B, F♯ up to 1.5 kHz);
  - the bed stops at about 28.7 s, so the last line plays over sound effects only.
- **SFX:** almost one per word. Onset analysis shows:
  - airy pops, centroid 5–7 kHz, 60–130 ms;
  - high ticks at 14 kHz on the counter and on the flicker flips (5.25–5.7, 24.45–25.0);
  - glassy pings at about 7.4 kHz on the icon orbit (4.2–4.5);
  - soft whooshes on every whip (3.2–3.7, 11.4–12.0);
  - keyboard typing under the typewriter;
  - mouse clicks on the carousel (20.8–21.8);
  - punchy thumps on each slam word (25.7–26.3);
  - a swell into "exciting" and an impact on the burst (30.2, 32.0).
- **Mix:** dense but quiet: the sound effects sit 10–20 dB under the voice.
