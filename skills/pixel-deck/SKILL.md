---
name: pixel-deck
description: Turn a talking-head recording + script into an explainer / documentary-style Short or Reel (9:16) in the TMG "Pixel Deck" style (style 14). The presenter sits in an inset light-grey square card at the bottom of a near-black grid world, their cut-out head breaking out above the card's top edge, with a dim turning accent burst; above them a bold section title (with a real logo or a white app pill) and white UI cards act out every sentence in light 3D. Cards rise with an X-tilt, swing in on Y, slide out left while the next slides in from the right, or flip away in 3D. Beats include an AI prompt bar that types and is clicked by a cursor, an accent tree connector to file chips, a code editor typing, a line chart drawing flat or rising, a stat card counting up under a yellow highlighter, comparison bars with checks and red dashes, a GitHub-style PR card with a typed yellow script sticker, bot review comments ticking in, side-by-side tiles, an alert card with a red band, a blue selection box with handles, and full-frame close-ups that end on a "Comment" brush-script CTA over a yellow keyword box. An original pixel robot mascot ("Bit") hops between card corners and swaps props (hard hat, glasses, magnifier, siren...). Captions are 1-3 word chunks on a dark pill, hard-swapped. Real logos and images come from Google first, then Wikimedia Commons, and Seedream 5.5 generates only what has no real source. A synthesised lo-fi bed sits far under the voice with soft UI sounds on every action, finished at -14 LUFS. Use it when the user says "pixel deck", "the mascot style", "the deck style", "the McKinsey deck style", "the hire-your-McKinsey style", "the UI cards over talking head style", "style 14", or gives talking-head footage for an explainer / documentary Short and asks for this template.
---

# Pixel Deck

Everything this style needs is in this skill's folder (the folder this SKILL.md is in). Use its absolute path in commands; below it is written `<skill>`.

## What's in the folder
- `template/EDITING_GUIDELINES.md`: **read it first, every time.** Layouts and numbers, framing, the beat catalogue, the mascot, captions, the image order (Google → Commons → Seedream 5.5), sound, checks.
- `template/STYLE_NOTES_reference.md`: the analysis of the source reel (look, type, every shot, transitions, sound).
- `template/tools/`:
  - `prep.py`: picture, voice (as recorded), word timings printed with indices, a probe frame, the sound kit;
  - `deck.py`: the engine (layouts, titles, 3D card enters/exits, cursor, mascot, tags, captions, CTA, audio, root);
  - `kit.py`: the cards (prompt_bar, chips, editor, line_chart, stat_card, bars, pr_card, comments, tiles, rows_card);
  - `build.py`: the starter build script you rewrite for each video;
  - `build_example.py`: the worked example, as a pattern library (do not edit);
  - `images.py`: image finder (google, commons, get, gen = Seedream 5.5, cutout);
  - `music.py`: the synthesised lo-fi bed; `sfx_make.py`: the synthesised sound kit;
  - `finish.py`: loudness finish (−14 LUFS, −1 dBTP, one linear gain).
- `template/assets/`: fonts (Plus Jakarta Sans, Inter Tight, Kaushan Script; SIL OFL) and the sound kit.
- `preview/`: the rendered example (preview.mp4, poster, strip, gif, frames).
- `example/`: the worked example's footage, voice, word timings and logos, plus `example/README.md` with the rebuild commands and the beat table.
- `scripts/check_setup.py` and `scripts/new_project.py`.

Load the `hyperframes` skill as well, for the composition contract (this style renders with HyperFrames).

**Run every command for the user.** They are often an editor, not a developer: never hand them commands to type.

## Steps
1. **Check the computer:** `python "<skill>/scripts/check_setup.py"`. Fix anything MISSING before going on.
2. **New project:** `python "<skill>/scripts/new_project.py" "<project folder>"` (`--example` for the worked example).
3. **Prep:** from the project folder, `python tools/prep.py "<talking head.mp4>"`. Read the eye point from `assets/face/probe.jpg`. **Never denoise or gate the voice unless asked.**
4. **Images:** for every beat that shows a real thing (logo, product, person, place), search Google first, then Wikimedia Commons, with `tools/images.py`; generate with Seedream 5.5 (`images.py gen`) only when nothing real fits, and never a real person's likeness, logo or artwork. Log sources in `assets/img/SOURCES.md`.
5. **Plan:** one sentence = one scene (guidelines §4). Write a beat table (time, words, layout, title, card, mascot prop, exit). Show it first if this is the user's first video in this style.
6. **Build:** rewrite the SCENES part of `tools/build.py`, then `python tools/music.py assets/music/music.wav <DUR>` and `python tools/build.py .`
7. **Check:** `npx hyperframes check --json` must report zero errors. Snapshot 0.15 s after every cut and the middle of every scene, and read the frames yourself (guidelines §9).
8. **Render** in the background: `npx hyperframes render . --fps 30 --quality delivery -o renders/raw.mp4`.
9. **Finish:** `python tools/finish.py renders/raw.mp4 renders/final.mp4`, then a 2 fps contact sheet of the final file; review it.
10. **Hand off:** path, length, loudness, the beat table, the mock-up cards and image sources, that the music and SFX are synthesised, and what you didn't check (e.g. nobody listened to the mix).

## Remember
- The mascot is this style's own original character. Never draw another brand's mascot.
- Numbers on screen come from the script; quote real UI exactly.
- Every new video gets its own titles, cards and accent where it helps; don't mix in other TMG styles.
