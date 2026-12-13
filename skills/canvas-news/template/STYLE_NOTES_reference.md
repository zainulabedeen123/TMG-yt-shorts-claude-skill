# Reference analysis: "Reverse engineer any viral video" AI-tool news reel

**File:** `ref.mp4`
- 720×1280, 30 fps, 45.47 s, −14.2 LUFS integrated.
- It is a third-party reel. Keep it here; it never goes in the repo.

**Format:**
- An AI-news Short about one tool (an open-source GitHub plugin).
- 0–34.3 s: a talking head explains the tool over screen-recording panels.
- 34.3–38.8 s: a second camera (a close-up with a microphone) gives a sponsor read.
- 38.8–45.5 s: a sponsor card with music and no voice.

All pixel sizes below are given at 1080 wide (the reference × 1.5).

## 1. Worlds (backgrounds)

| World | Look | Used |
|---|---|---|
| `canvas` | Paper #e6e6e0 with a design-tool drafting grid (see below) | Every sentence about the presenter (0–4.5, 7.1–10.1, 16.0–21.7, 25.2–29.6) |
| `dark` | The presenter's own footage, blurred heavily (bokeh) and darkened to about 15–25 % | Product demo sentences (4.5–7.1, 10.1–16.0, 21.7–25.2, 29.6–34.3) |
| `close` | The second camera, full frame, face filling the frame | The sponsor read (34.3–38.8) |
| `navy` | #070b1e → a #16245e radial glow, faint dot grid, a node graph in two columns | The end card (38.8–45.5) |

**Drafting grid (canvas):**
- A major grid of 1 px lines at about #cfcfca, spaced every ~240 px. Between them, minor lines at about 60 px, very faint.
- Ruler numbers ("10", "15", "20" … "45") in tiny grey type at both edges, one at each major line.
- Two or three big compass arcs (1 px, #b8b8b2) cross the upper half, with short tick marks along them and labels "R10" and "#10".
- The grid is static; it never moves.

## 2. Layout on `canvas` (9:16)

**Panel:** the screen-recording "selection panel".
- Centred, x 108–972, normally y 255–975 (720 tall); a landscape panel is about 864×450.
- Fill: the content's own (dark UI #0f1014 or a white page).
- Border: 4.5 px #1a85ec.
- Handles:
  - corner circles 22 px (white fill, 4 px blue ring);
  - mid-edge pills 44×22 (white, blue ring);
  - the left/right mid pills stand vertical (22×44).
- A macOS arrow cursor (black with a white outline, about 40 px) rests on the bottom-right handle, or on a button being clicked.

**Caption:** the line of spoken words.
- Centred at y ≈ 1035, just under the panel; on the hook it is under the title stack.

**Face card:**
- Box x 108–972, top y ≈ 1342, running off the bottom of the frame.
- The same blue selection border and handles: corner circles at the top corners, mid pills on the top and sides.
- The presenter's room shows inside the box (mauve-grey wall).
- **The head breaks out of the top of the box** (a cutout of the person laid over the box): the hair reaches y ≈ 1110, about 230 px above the box edge.
- The face is about 330 px wide.

**Hook title stack (0–4.5 s only):**
- Line 1: "Reverse Engineer", black #111, Inter-Tight-like Bold, 80 px, centred at y ≈ 293.
- Line 2: "Any Viral Video", same weight and size, inside a text-selection highlight:
  - a #bcd4ec box, 30 px pad;
  - a blue selection caret at each end: a 3 px line with a 16 px dot, the left dot at the bottom and the right dot at the top.
- Small brand icons perch on the panel's top corners, about 70 px: a pixel-art mascot at the left, a rounded logo tile at the right.
- Line 1 types in word by word on the voice; line 2's highlight appears with it.

## 3. Layout on `dark`
- **Panel:** centred, x 92–985, y 255–1275 (a taller, portrait-ish panel), with the same blue frame, handles and cursor.
- **Caption:** white, centred at y ≈ 1410.
- There is no face card.
- The blurred room fills the whole frame.

## 4. Layout on `close`
- **Face:** the second camera full-frame, eyes at about 38 % of the height, a microphone in the lower frame.
- **Caption:** white with a soft dark shadow, 80 px, centred at y ≈ 1170, over the chin and microphone.
- One or two words at a time.

## 5. Captions (the heart of the style)
- **Font:** a heavy, tight grotesk (Inter Tight ExtraBold 800 is a close free match), 88 px, letter-spacing −0.02 em.
- **Line rule:** 1–4 words per caption group.
  - The group builds word by word, exactly on the voice.
  - When a new phrase starts, the next group replaces the old one with a hard cut.
- **Word entrance:** each word appears at its spoken start.
  - It starts at about 35 % opacity, blurred about 6 px, and grey (#9b9b9b on canvas, #8a8a8a on dark).
  - It settles to full ink in about 0.25 s: #161616 on canvas, white on dark.
  - There is no movement and no scale.
- **Accent:** one keyword per sentence is accent blue, a vertical gradient #2c7fe8 → #5aa9f7 ("reverse engineer", "free", "viral", "AI generated", "link", "prompt", "pacing").
- **Script word:** sometimes a key noun is set in a blue brush script, italic and the same height ("*remake* *plan*").
  - It sits on its own line when it is long.
  - It enters with the same blur and settle.
- **On the hook,** the first word sits under the title stack while the panel is still black.

## 6. Panel animation
- **Grow-in (resize):** the panel enters small (about 45 % size, anchored at its top-left corner), and the cursor drags the bottom-right handle out to full size over 0.5–0.7 s (power3.out).
  - Some panels appear small mid-frame and then resize larger (the browser panel at 7.1 → 9.4).
- **Content** is a live screen recording inside the panel:
  - pages scroll;
  - a URL types into an input and a blue "Break down" button is clicked;
  - results fill in shot by shot;
  - a prompt types out;
  - "Copy prompt" becomes a blue "Copied" bar with a check.
- **Zoom-in** inside a panel: the content scales 1 → 1.6 on a key phrase ("rea-video." logo, "REA: Reverse Engineer Anything").
- **Cuts between worlds** are hard cuts on a word. The panel's new geometry starts small again on the new world.

## 7. Panel content seen (as recreated beats)
- **Shot grid:**
  - "11 shots · 20.7 s · all filmed" header;
  - a reel thumbnail at the left;
  - a 6 × 2 grid of shots, each with a green "#n 99%" chip, filling one by one.
- **Browser:** a macOS Safari window (traffic lights, sidebar and back icons, URL pill "github.com/…", share/plus/tabs icons), showing a GitHub README:
  - a highlighted title;
  - a badge row;
  - a "#1 Repository Of The Day" badge.
- **App card:** dark #101116.
  - Logo and name "rea-video.".
  - A URL input that types "https://instagram.com/reel/…", then a blue (#1d8cf8) "Break down" pill button is clicked.
  - Results: 3 portrait cards with glowing borders (orange "Filmed", purple "AI video", slate "Code"), each with "99% sure" and a grey sub-label. The cards light up as their word is spoken.
- **Editor timeline:**
  - a dark NLE with a magenta caption track and a green audio track;
  - clips are added and a playhead moves;
  - a timecode counts up at the top left.
- **Prompt card:**
  - "Shot 5 · 5.8–7.5 s" with a magenta "AI video 72%" tag;
  - a thumbnail;
  - prompt text typing in;
  - a "Copy prompt" bar → blue "Copied ✓".
- **Remake plan:**
  - the title "Remake plan" (white bold);
  - a gradient split bar ("Code 59%" cyan → "AI video 41%" violet);
  - rows that slide in one by one with coloured borders: orange Film, violet Generate, slate Code.
- **Compare:**
  - "Original" | "Remake · your elements", two videos side by side;
  - two waveform/beat strips below with a moving playhead.

## 8. Timing
- The voice runs almost continuously (about 3.2 words/s).
- A world changes every 2.5–6 s, always on a sentence start.
- Caption groups change every 0.3–1.2 s.
- The panel's grow-in starts on the first word of the sentence.

## 9. Sound
- **0–38.8 s: no music.**
  - The voice is dry, at about −14 LUFS.
  - Very quiet UI sounds, about 25–30 dB under the voice: a soft click at panel grow-ins and button clicks, faint keyboard ticks under typing.
  - There are no whooshes on cuts.
- **34.3 s:** a second camera with a different room tone. The voice is close-miked and warmer.
- **38.8–45.5 s, the end card:**
  - a 120 BPM groove (kick, a clap on 2 and 4, a light hat), bass around A1 (55 Hz), synth stabs around G4 (A minor 7 colour);
  - it is loud (the end card's music sits at about −14 LUFS short-term);
  - there is no voice;
  - confetti plays with a pop/burst.

## 10. End card (`navy`)
- **Background and corners:**
  - a dark navy radial glow and a faint dot grid;
  - two vertical columns of node pills (dark chips with coloured icon squares: "CRM", "Slack", "Webhook", "AI Agent", "Gmail", "Sheets"), joined by thin glowing orange/white wires that draw in;
  - tilted white logo tiles (about 150 px, rotated about ±12°) in the top-right and bottom-left corners.
- **Heading:**
  - "Want to get paid" (white, 56 px bold) types in word by word at y ≈ 60;
  - "to build AI automations?" types in on an orange #f26b1d box below it (white text);
  - then "Join **Maker School**" (white, with the name in orange) at y ≈ 765/1920 on the 720 canvas (about y 510 at 720).
- **Card:** a white product card rises in with a slight scale.
  - It has a hero image, a title, a URL, a 4-line description, a 3-stat row and a yellow #f2cd5c "JOIN $184/month" button.
  - The cursor clicks JOIN, and a confetti burst follows (streamers, squares, gears and small emoji in brand colours).
  - The card holds for about 5 s.
