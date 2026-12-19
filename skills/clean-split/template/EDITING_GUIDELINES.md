# Clean Split: editing guidelines

Read this before every build. The source reel is analysed in `STYLE_NOTES_reference.md`. Use it for sizes, colours and timings.

## 1. What the style is
A **clean, white talking-head Short (9:16)** for product launches, feature announcements and AI news. It is calm and bright: white pages, rounded cards with soft shadows, black text, one accent colour. The energy comes from the **cutting rhythm** (about one cut every 3 s), not from effects.

**One sentence = one world.** Cuts are hard cuts on the first word of the sentence. There are no whips, no zooms between worlds, no light leaks and no glitches.

## 2. Inputs
- **Required:**
  - the presenter's talking-head video, already cut (or one clean take), landscape or vertical, roughly centred;
  - the user's script (for spellings).
- **For the product beats, use real things wherever possible:** screenshots, screen recordings, logos, pricing pages, B-roll. Build HTML UI (chat, to-do, phone list, plan cards) only when there is no real source, and say so in the hand-off.
- **Brand:**
  - the product or show name for the header row;
  - optionally a square logo (svg/png) for the header icon (without one, a generic spark is drawn in the accent colour);
  - an accent colour (default #D97757).

## 3. Pipeline
1. **New project:** `python "<skill>/scripts/new_project.py" "<folder>"`.
2. **Prep:** `python tools/prep.py "<talking head.mp4>"`.
   - It writes `face.mp4`, `voice.wav`, `words.json` (and prints every word with its index), `probe.jpg` and the sound kit.
   - It takes about a minute; no cut-out is needed in this style.
3. **Face point:** open `assets/face/probe.jpg` and read the point between the eyes (`cx`, `eye_y` in source pixels). Pass them to `N.face(...)`.
   - `full_scale` (default 1.85 for 1920 × 1080 footage) and `full_eye` (0.31) frame the full-frame world: head and shoulders, eyes a third of the way down.
   - `split_scale` (1.1) and `split_eye` (1200 px) frame the bottom half: the eyes in the top third of the half.
   - The engine always keeps the picture covering its area, so you can't open a gap.
4. **Plan:** split the transcript into sentences, choose a world (§4) and a beat (§6) for each one, and write a beat table.
5. **Music:** `python tools/music.py assets/music/bed.wav <DUR>`.
6. **Build:** rewrite the SCENES part of `tools/build.py`, then `python tools/build.py .`
7. **Check:** `npx hyperframes check --json` must report zero errors (safe-area warnings for the header row and the bottom-half caption are expected; check them by eye).
8. **Look:** snapshot the middle of every scene and 0.3 s after every cut (`npx hyperframes snapshot --at ...`), and read the frames (§9).
9. **Render:** `npx hyperframes render --fps 30 --quality delivery -o ../render.mp4`. Run it in the background, and don't edit project files while it runs.
10. **Finish:** `python tools/finish.py ../render.mp4 "../<name>.mp4"` (−14 LUFS, −1 dBTP). Then a 2 fps contact sheet of the final file.

## 4. Worlds and layout (frame pixels, 1080 × 1920)

| World | What shows | Graphics | Caption pill |
|---|---|---|---|
| `face` | the presenter full frame | none | y 880 (over the chest) |
| `split` | white top half 0–960, presenter 960–1920 | a card at `(60, 150, 960, 700)`; optional header at y 46 (`N.header(s)`), with an optional title at y 98 | **y 925, on the seam** |
| `panel` | a white page | header row at y 360 + big title at y 418 (`N.header(s, title=...)`); card at `(60, 560, 960, 760)` | y 1420 (move it with `s.cap_y` to sit about 90 px under the card) |
| `broll` | a full-bleed clip, dimmed 28 % | big white bold centred words (`B.broll`) | none (the big words replace it) |

**Rhythm:**
- Open on `face` for 0.5–1.5 s, then cut to graphics within the first sentence.
- Alternate the presenter (`face` / `split`) with `panel`. Never run three `panel` scenes in a row; two in a row only if their titles differ.
- About one cut every 2.5–4 s; no scene longer than about 6.5 s. Split a long sentence at a comma into two scenes.
- **`broll` once, maybe twice, per video**, on the emotional line ("can feel strangely lonely", "at the speed of thought").
- Come back to `face` for the line that matters most to the viewer, and for the sign-off.
- End on a `panel` end card (`B.endcard`) with `s.nocaps = True`.

## 5. Captions (`N.captions`)
- **Every spoken word is captioned.** Phrases are automatic:
  - up to 4 words and 860 px wide;
  - a new phrase starts after punctuation, after a pause of more than 0.9 s, or at a world change.
  - `breaks=[i]` forces a new phrase at word i; `joins=[i]` keeps word i with the one before.
- **Look:** Inter Tight 500, 50 px, black #111 on a white pill (2 px #D9D9D9 border, radius 8, padding 8 × 20).
- **Entrance:** a hard cut, 0.03 s before the first word. Phrases that hold a tinted word pop (scale 0.9 → 1 in 0.12 s, back.out). Nothing else moves.
- **Tint:** `tint=[i or (a, b)]` sets the keyword violet #7B5CFF.
  - Use it on the product name, the number, the place, the claim: about one per sentence.
  - Never tint a whole phrase.
- **Spelling:** `fix={i: "Script spelling"}` replaces a misheard word; `""` drops one. Join split tokens yourself ("10" + "-minute" → `{133: "10-minute", 134: ""}`).
- Captions are off automatically in `broll` scenes and in any scene with `s.nocaps = True`.

## 6. Beats (`beats.py`) and when to use them

| Beat | Where | Use it for |
|---|---|---|
| `media(card, src)` | any card | **the default**: the real screenshot or screen recording, pushing 100 → 104 % |
| `wordmark(card, text)` | cream card (`kind="cream"`) | the hook: a product name, a URL or a company wordmark typing in |
| `icon_grid(card, tiles)` | a card filling the white area | "all these tools / options / problems": tiles pop in on their words, 2–6 tiles |
| `checklist(s, steps)` | panel, under the title | the steps / features / facts, one dot per spoken item, on the word |
| `todo(card, title, rows)` | panel or split card | a list being worked through: rows highlight and tick on their words |
| `phone(s, title, items)` | panel | apps, tabs, notifications, a "list of things" on a phone |
| `chat(card, msgs)` | dark card | a request and a reply ("ask it to…", "someone told me…") |
| `bars(card, title, rows)` | card | before/after, a timeline, a comparison (two or three bars) |
| `pricing(s, plans)` | split or panel | plans, prices, a prize; a price can count up and a button can be pressed |
| `broll(s, src, (a, b))` | broll world | the emotional line, big white words over a clip |
| `endcard(s, ...)` | panel, last scene | the call to action: title, image card, detail rows, a button the cursor clicks |

- Every card enters with **scale 0.9 → 1 + fade, 0.25 s power3.out** and a soft pop. Don't add other entrances.
- One card per scene, two at most (a chat over bars, a checklist over a photo).
- Every item that is spoken (a tile, a step, a row, a phone item) appears **on its word**. Take the time from the printed word list.
- **The header row:** the brand mark + name, on pages and the first split of a topic. Titles are 1–3 words in sentence case ("Save the date", "Stuck → fixed"); never a full sentence.

## 7. Sound
- **Music:** `tools/music.py` writes a light 124 BPM A-minor bed. It runs from 0 s to the end, and the engine sets it **18 dB under the voice** (`music_db=-18`). If the user has a licensed track, put it at `assets/music/bed.wav` and keep `music_db`.
- **Pops:** the engine adds a soft pop on every card, tile, phone row and chat message; ticks on checklist/to-do rows and bars; typing under the wordmark; a count under counting prices; a click on button presses.
- **Nothing else:** no whooshes, risers, impacts or transitions.
- **Finish:** at −14 LUFS, −1 dBTP with `finish.py`.

## 8. Things that look wrong (fix them)
- A caption pill covering the presenter's mouth in `face` (move it with `N.CAP_Y["face"]`), or covering a card's content in `panel` (move it with `s.cap_y`).
- An empty white page: a panel needs a title **and** a card or checklist.
- Text in a card smaller than 30 px.
- A product beat using an invented UI when the user gave you a real screenshot.
- Two `broll` scenes close together, or B-roll with readable text or logos that compete with the big words.
- Captions on the end card.

## 9. Reading the frames
For each snapshot, check:
- the pill is on the seam in `split` and fully on white in `panel`;
- the face isn't cut at the eyes in `split`;
- each spoken item is visible by its word;
- nothing touches the frame edges except full-bleed media;
- the end card button is visible with the cursor on it.

Then make the 2 fps contact sheet of the finished file. The rhythm should read as hard alternation: face, white, face, white.
