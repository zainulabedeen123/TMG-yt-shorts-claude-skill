# Canvas News: editing guidelines

Read this before every build. The reference reel is analysed in `STYLE_NOTES_reference.md`. Use it for sizes, colours and timings.

## 1. What the style is
A **talking-head AI-news Short (9:16)** that looks like it was edited live on a design-tool canvas.

**The canvas:**
- warm paper (#e6e6e0) with a faint drafting grid, ruler numbers and compass arcs;
- the presenter sits in a framed card at the bottom with blue selection handles, **the head breaking out of the top of the card**;
- above the card, the news is shown in **selection panels**: blue frame, round corner handles, pill mid handles, and a cursor that drags each panel out to size.

**Captions:**
- build word by word under the panel, exactly on the voice;
- each word settles from grey blur to ink;
- one keyword per sentence is accent blue;
- now and then a key word is set in a blue brush script.

**Other worlds:**
- product-demo sentences cut to a **dark** world: the presenter's room, blurred and darkened, with a tall panel and white captions;
- the sign-off cuts to a full-frame **close-up**;
- the video ends on a **navy** call-to-action card with music and confetti.

**One sentence = one world = one panel.** Cuts are hard cuts on the first word of the sentence. There are no whooshes, no zooms between worlds and no transitions.

## 2. Inputs
- **Required:**
  - the presenter's talking-head video, already cut (or one clean take): landscape or vertical, any frame rate;
  - the user's script (for spellings).
- **For the panels, use real things wherever possible:**
  - screenshots or screen recordings of the tool, repo, website or post the news is about;
  - logos;
  - B-roll.
  - Build HTML UI only when there's no real source, and say so in the hand-off.
- **For the end card:** what to promote (newsletter, community, product), with its image, name, link text and button label.

If the footage needs cutting from a raw recording first, use `tools/cut_face.py` with a `cut.json` (the same tool as Pop Type Talking Head; set `"fps": 30`).

## 3. Pipeline
1. **New project:** `python "<skill>/scripts/new_project.py" "<folder>"`.
2. **Prep:** from the project folder, run `python tools/prep.py "<talking head.mp4>"`. Run it in the background: the cut-out takes about 1 s for every 2 frames.
   - It writes `face.mp4`, `voice.wav` and `words.json` (and prints every word with its index), plus `dark.mp4`, `probe.jpg`, the sound kit and `cutout.webm`.
   - Add `--voice-chain` only if the voice needs the studio chain; **never denoise or gate unless asked.**
3. **Face point:** open `assets/face/probe.jpg` and read the point between the eyes (`cx`, `eye_y` in source pixels).
   - `card_scale` sets the face size in the card: the hair should reach y ≈ 1110–1160, about 200 px above the card top at y = 1342.
   - `close_scale` sets the close-up: the face about 65 % of the width.
4. **Plan:** split the transcript into sentences. For each one choose a world (§4) and a beat (§6), and write a short beat table. Show it to the user first if this is their first video in this style.
5. **Build:** rewrite the SCENES part of `tools/build.py` (copy patterns from `build_example.py`), then run `python tools/build.py .`
6. **Music:** run `python tools/music.py assets/music/end.wav <DUR - card start + 0.5>`. The music starts 0.5 s before the end card (`music_t = card_start - 0.5`).
7. **Check:** run `npx hyperframes check --json`. It must report zero errors.
8. **Look:**
   - Snapshot the middle of every scene, 0.3 s after every cut, every button click, and the end card at +1 s and +3.5 s.
   - Read the frames yourself (§8).
9. **Render:** `npx hyperframes render --fps 30 --quality delivery -o ../render.mp4`. Run it in the background, and don't edit project files while it runs.
10. **Finish:**
    - Run `python tools/finish.py ../render.mp4 "../<name>.mp4"`: −14 LUFS, −1 dBTP, one linear gain.
    - Make a 2 fps contact sheet of the final file and review it.

## 4. Worlds and layout (frame pixels, 1080 × 1920)

| World | What shows | Panel | Caption |
|---|---|---|---|
| `canvas` | Drafting grid + the face card (x 108–972, top 1342) with the head breaking out | `rect=(108, 255, 864, 720)` (default); hook: `(108, 430, 864, 520)` under the title | Ink, y 1035 |
| `dark` | The room, blurred and darkened (`dark.mp4`); no face card | `rect=(92, 255, 896, 1020)` (default) | White, y 1410 |
| `close` | The face full frame (`close_scale`) | none | White with a soft shadow, 80 px, y 1170 |
| `navy` | The end card (`B.endcard`) | — | none (hide captions there) |

**Rhythm:**
- Alternate `canvas` and `dark`. Never put two `dark` scenes in a row; two `canvas` scenes in a row only if the panel content changes completely.
- A scene lasts 2.5–6.5 s.
- `close` is used once, for the sign-off or CTA line (the last 3–5 s of voice).

## 5. Captions (`N.captions`)
- **Every spoken word appears exactly when it is spoken** (0.03 s early).
- Groups are automatic: up to 3 words and 880 px wide. A new group starts after punctuation, after a pause of more than 0.9 s, or at a world change.
  - Use `breaks=[i]` to force a new group at word i, and `joins=[i]` to keep word i with the previous one.
- **Entrance:** each word starts at 35 % opacity, blurred 6 px and grey, then settles to ink (or white) in 0.25 s. There is no movement and no scale. That is the look.
- **Accent:** one keyword or phrase per sentence, `accent=[i or (a, b)]`. It is the blue gradient. Use it for the news noun, the number, the platform or the claim.
- **Script:** 2–4 per video, `script=[i]`. Brush italic blue on a feeling or a name ("lonely", "Plexal", "remake plan"); never two in a row.
- **Spelling:** `fix={i: "Script spelling"}` replaces what the transcript misheard (use the user's script); `""` drops a word.
  - A broken number like "�7", ",500" becomes `fix={153: "£7,500", 154: ""}`.
- **Punctuation:** commas and full stops are not shown; question and exclamation marks are.
- **Hide** the captions over the end card: `hide=[(card_start, 999)]`.

## 6. Beat catalogue (`beats.py`)

| Beat | Use it when the sentence… | Notes |
|---|---|---|
| `N.title` + `appcard` / `media` (hook, canvas) | opens the video | Line 1 = the news in 2–3 words (black, word by word on the voice); line 2 = the hook in a text-selection highlight with carets. Corner icons (`icons=`) perch on the panel. |
| `appcard` | shows a tool doing its job: input → button → results | A URL or prompt types in; the cursor clicks the blue button; 2–4 result cards light up on their spoken words (glowing orange/violet/blue/slate borders). |
| `browser` | names a website, repo, page or post | A Safari window. Use `img=` with a real screenshot whenever there is one; `page=` builds HTML (`B.event_page`). `scroll=` scrolls; `tabs=` piles up tabs on a number ("20 browser tabs"). `N.zoom()` punches into the headline on its word. |
| `media` | describes a scene, people or a feeling, or shows a demo recording | Clip, recording or image with a slow push; `chip=` is a label pill on a key word. |
| `plan` | is a list, a set of steps or facts, or a before → after | Rows slide in on their words with coloured borders; `bar=` is a two-colour split bar (percentages, before/after). |
| `prize` | has a number: money, users, stars, a benchmark | Counts up on the spoken number; `button=` plus `t_click` turns into the blue done state ("Copied", "Applied ✓"). |
| `shots` | has many items: a grid of results, models, screenshots | Thumbnails pop in one by one with green % chips. |
| `close` scene | is the sign-off or CTA | No graphics, just white captions. |
| `endcard` (navy) | — | Heading word by word, a second line on an orange bar, "Join **name**", a white product card, a cursor click on the yellow button, confetti. About 6 s, with the music. |

Panels always enter on the scene's first word with the drag-out (`grow=True`). Use `grow=False` only for a second panel that replaces the first inside the same scene.

## 7. Sound
- **0 → the end card: no music.** That is the reference: a dry voice and only small UI sounds, 25–30 dB under the voice:
  - a soft click on every panel grow-in and button click;
  - ticks on rows, chips and cards;
  - keyboard typing under typed text;
  - a fine tick-run under counters.

  All of these are automatic.
- **End card:** `music.py` makes a 120 BPM groove (kick, clap, hats, A-minor stabs, sub bass), with a confetti pop on the click. It is a placeholder: swap in a licensed track if the user has one.
- **Mix:** the voice is as recorded (or `voice.py`); `music_vol` is about 0.55 (the music is loud there, as in the reference, because nothing else is playing); the master is −14 LUFS from `finish.py`.

## 8. Look checks (read the frames yourself)
- **The head breaks out of the card** on every canvas scene: hair above the top edge, the card's top border passing behind the head.
  - If the head floats or is cut off, fix `card_scale`/`eye_y`.
  - If the cut-out is missing, the card shows a flat top edge: make `cutout.webm`.
- **Panel text is readable:** 22 px is the minimum for UI labels, and anything the viewer must read is 28 px or more.
- **No caption covers the panel or the face.** On canvas the caption sits between the panel (bottom ≤ 975) and the head (hair ≥ 1110).
- **Every caption word lands on its spoken word.** Check 0.1 s after a key word.
- **Colour:** no grey words left at the end of a group (a missing settle), no dark text on dark worlds.
- **The cursor** sits on the panel's bottom-right handle after the drag, or on the button it clicks.
- **End card:** the heading is in, the card fully up and the button visible before the click; the confetti leaves the button readable by the end.

## 9. Traps already hit
- **A `tl.set` of opacity right after a `fromTo` at the same time overrides it.** Words stayed half-grey. Put "hidden before t" states at time 0 or in the markup, never at t.
- **Result cards in a short panel:** the media block collapses. `appcard` drops it when there is no room (under 90 px), so give results `emoji` or a taller panel.
- **A result lit before its card appears stays dim:** the light-up is clamped to after the fade-in. Still, keep result words after the button click.
- **`<img>` with a video file shows nothing.** The beats pick `<video>` for .mp4/.webm/.mov automatically (`_media_el`).
- **Confetti over the button** trips `text_occluded`. The pieces carry `data-layout-allow-occlusion`.
- **Long panel labels** wrap into the number below. Labels are single-line with an ellipsis, so keep them short.
- **Transcript symbols** ("�7 ,500"): always fix them from the user's script.
