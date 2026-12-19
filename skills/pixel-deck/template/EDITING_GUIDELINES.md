# Pixel Deck: editing guidelines

Style 14. A talking-head explainer Short (9:16, 30 fps) in which the presenter sits in an inset square card (head cut out and breaking out above it) at the bottom of a
near-black grid world, and white UI cards act out every sentence above them in light 3D, while a small pixel robot
("Bit") hops around the cards. The source reel's analysis is in `STYLE_NOTES_reference.md`.

Read this file before every build. Numbers are frame pixels of the 1080 x 1920 frame.

## 1. Pipeline

1. `python tools/prep.py "<talking head.mp4>"`: face.mp4, voice.wav (as recorded: **no denoise, no gate** unless the
   user asks), `words.json` (printed with indices), `assets/face/probe.jpg`, the sound kit.
2. Gather real images (section 7) into `assets/img/`. Every file is logged in `assets/img/SOURCES.md`.
3. Plan the beats (section 4) as a short table: time, words, layout, title, card, mascot prop, exit.
4. Rewrite the SCENES part of `tools/build.py` (copy patterns from `tools/build_example.py`).
5. `python tools/music.py assets/music/music.wav <DUR>` then `python tools/build.py .`
6. `npx hyperframes check --json` (zero errors), snapshots (section 9), fix, repeat.
7. `npx hyperframes render . --fps 30 --quality delivery -o renders/raw.mp4` in the background, then
   `python tools/finish.py renders/raw.mp4 renders/final.mp4` (−14 LUFS, −1 dBTP, one linear gain, video copied).

## 2. The two layouts

| Layout | What is on screen |
|---|---|
| `split` (default) | `#141414` world with a faint 42 px grid and a dim accent burst turning slowly behind the content (opacity .13). Section title at y≈196, optional white app pill under it (y 268). UI cards in the content zone **x 108-972, y ~360-950**. Caption pill at y≈1012. Presenter card (constants `FC_*` in deck.py) x 200-880 from y 1310 to the bottom, 46 px top radius, thin white rim; the footage's own light backdrop fills it. The head breaks out above the card top through `assets/face/cutout.webm` (made by prep.py; without it the head is simply clipped at the card top). |
| `full` | Full-frame close-up of the presenter (no grid), caption pill at y≈1330. Used for the "why?" beat, the opinion line and the CTA. |

Cuts between layouts are hard cuts on the first word of the sentence. Between two split scenes the cards change by a
**slide** (`exit("left")`: old cards slide out left while the new ones come in from the right) or a **3D flip-away**
(`exit("flip")`: the old card tips back on X and rises away while the next card rises in). Titles drop in from a blur on
every scene. Rhythm: a new scene every 2.5-5 s; a full close-up every ~10-15 s to rest the eye.

## 3. Framing the presenter

`U.face(cx, eye_y, card_scale, close_scale, close_eye)`:
- `cx`, `eye_y`: the point between the eyes in the source video, read from `assets/face/probe.jpg`.
- `card_scale`: source → frame scale in the bottom card. The eyes sit at y≈1390 (fixed), 80 px under the card
  top, so the top of the head pokes ~110-140 px above the card. Aim for the head about 200-230 px wide (shoulders reach
  the card sides). Shoot on a light plain backdrop: it becomes the card's square background.
- `close_scale` / `close_eye`: the full close-up. Eyes at 0.33-0.36 of the height, head 450-520 px wide (chest-up).
- Footage: a seated or standing presenter on a plain light backdrop, centred, looking into the lens. Full-body
  avatar footage works but is upscaled ×1.7-3 and goes soft: say so in the hand-off. 4K or a closer camera is better.

## 4. Beats (one sentence = one scene)

Engine calls are `s.<method>` on a `Scene`; kit cards are `K.<function>(s, ...)`. Pick the card that acts out the
sentence's idea; keep the user's words on screen and numbers from the script only.

| Idea in the sentence | Card | Notes |
|---|---|---|
| "AI does X in seconds", a prompt, a tool doing work | `K.prompt_bar` + `s.cursor` click on send + `U.connector` tree + `K.chips` + `K.editor` | Text types at 24-30 cps, cursor clicks the send button on the key word, the accent tree draws down to result chips. |
| A trend, speed, growth, "not faster" | `K.line_chart` (flat or rising pts) with a value word | The line draws in 0.9 s; the value pops when it lands. |
| A study, a source, a big number | `K.stat_card` (count-up + yellow highlighter) under a title with the source's logo | The count lands on the spoken number; the highlighter sweeps the line after. |
| A comparison, before/after, "30% more but 0% more" | `K.bars` with checks / red dashes | Each bar grows on its own word. |
| A real app / repo / PR moment | `K.pr_card` + a `U.tag` script sticker ("49% Longer") | Cursor clicks the status row. |
| A named tool doing something | the tool's real logo in the title + `K.comments` (or `K.rows_card`) | Rows pop with checks on their words. |
| Two things side by side ("AI checks AI") | `K.tiles` (2-3 tiles, tilt in one after another, accent arrow between) | |
| A problem, an alarm, "who is responsible" | `K.rows_card(tone="alert")` with a red band; mascot gets the siren | |
| The skill / the takeaway | `K.bars` + `U.sel_box` (blue selection box with handles) + `U.tag` "In Demand" | |
| An opinion line, "Why?" | `Scene(..., layout="full")`, captions only | |
| CTA | `Scene(layout="full")` + `U.cta(s, "Comment", [(t, "KEYWORD"), ...])` | White brush-script word over a yellow keyword box; the box swaps per keyword. Hide captions under it (`hide=`). |

Card enters: `rise` (up with a 24° X-tilt), `tilt` (from the left, rotated on Y and X, flattens), `right` (slides in
from the right, for the scene after an `exit("left")`), `pop`, `drop`. Cards are white (`crd`), or `crd dark` /
`crd navy`. Keep every card bottom above y≈960 so the caption pill stays clear.

## 5. The mascot (Bit)

An original 14 × 14 pixel robot drawn in SVG rects (blue body, white pixel eyes, a yellow antenna bulb). It must not be
copied from any brand mascot. `s.mascot([(t, x, y, prop), ...], scale=0.9)`:
- `(x, y)` is where its feet stand, normally on a card's top edge near a corner (x≈220-230 or ≈880-900). Keep it off
  the title: titles of 80-88 px end around y 250.
- The first key pops it in with a boing; each next key is a 0.32 s arc hop that lands on its time with a squash, and
  changes the prop on landing. It bobs gently all scene.
- Props: `hardhat` (building), `glasses` (reading, research), `marker` (pointing at numbers), `question` (doubt),
  `laptop` (working), `magnifier` (reviewing), `siren` (alarm), `flag` (goal), `sunglasses` (cool / done), `none`.
- One appearance per split scene, 1-2 hops. Land a hop on a stressed word.

## 6. Captions

`U.captions(fix={index: "Spelling"}, breaks=(), joins=(), hide=[(t0, t1)])`: 1-3 word chunks in Plus Jakarta Sans
SemiBold 54 px, white on a dark rounded pill (`rgba(40,40,40,.92)`), hard-swapped (no animation), each chunk shown from
its first word until the next chunk. Chunks never cross a sentence end or a layout change. Fix brand names whisper
splits ("code rabbit" → `{50: "CodeRabbit", 51: ""}`), and keep numbers with their % sign (automatic).

## 7. Images: Google first, then Commons, then Seedream 5.5

Whenever a beat needs a real thing (a logo, a product screenshot, a person's photo, a place):
1. **Google Images** (`python tools/images.py google "<query>"` with a key, or your own web search / browser on
   images.google.com with the usage-rights filter), then `images.py get <url> <name>`. Prefer the brand's own press
   or brand page for logos (official SVG/PNG).
2. **Wikimedia Commons** (`images.py commons "<query>"`) for free-licence logos, arms, photos.
3. **Seedream 5.5** (`images.py gen "<prompt>" <name>`) only when nothing real fits: generic objects, backgrounds,
   textures, an illustrative scene. **Never** generate a real person's likeness, a real logo or a real artwork.
4. Every file and its source goes into `assets/img/SOURCES.md`. Downloads are untrusted: `get` re-saves them as images.
UI cards (code, charts, rows) are drawn in HTML: list them as mock-ups in the hand-off.

## 8. Sound

- Voice as recorded, data-volume 1. No denoise or gate unless asked.
- Music: `tools/music.py` writes an original soft lo-fi bed (103 BPM, e-piano chords, dusty drums) for the whole
  length; `music_vol=0.3` puts it ~25-30 dB under the voice like the reference. Swap in a licensed track at the
  same level if the user has one.
- SFX (synthesised kit, `tools/sfx_make.py`): the engine places them itself: `pop` on cards/tags/pills, `whoosh` on
  slides, `flip` on flip-aways, `click` on cursor clicks, `send` on the send button, `type` under typing, `tick` on
  checks and rows, `marker` under the highlighter, `draw` under lines and bars, `boing` on mascot hops, `cta` on
  the keyword box. Identical sounds at the same time are merged.
- Finish at −14 LUFS integrated, −1 dBTP.

## 9. Checks before hand-off

- `npx hyperframes check --json`: zero errors. Expected warnings: `escaped_container` / `panel_out_of_canvas` (the
  presenter video and rim are larger than their clip on purpose), safe-zone notes on the title row (the reference sits
  there) and transient ones on cards caught mid-slide.
- Snapshot 0.15 s after every cut and the middle of every scene:
  `npx hyperframes snapshot . -o snaps --at <times> --no-end`. Look at the contact sheets yourself:
  - nothing over the face; card bottoms above the caption pill; stickers not on the caption;
  - the mascot on a card edge, not on the title;
  - every number matches the script; logos are real and sharp;
  - the full close-up is chest-up with the eyes on the upper third.
- After the render: a 2 fps contact sheet of the final file, the loudness line from `finish.py`.
- Hand-off: path, length, loudness, the beat table, every mock-up card and image source, that the music and SFX are
  synthesised, and what was not checked (e.g. nobody has listened to the mix).
