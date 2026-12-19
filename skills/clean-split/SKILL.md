---
name: clean-split
description: Turn a talking-head recording + script into a clean, white product-launch or AI-news Short/Reel (9:16) in the TMG "Clean Split" style (style 13). One sentence = one world, hard cuts on the first word, about one cut every 3 s. The worlds are the presenter full frame; a split screen with a rounded shadow card of the product on a white top half and the presenter in the bottom half; a full white page with a small accent-icon + product-name header, a big title and a rounded shadow card; and a full-bleed B-roll clip with big white bold centred words. Captions are one phrase at a time in black on a white rounded pill (on the seam in a split), keywords tinted violet, hard-cut in with a small pop on tinted phrases. Beats include a wordmark that types itself on a cream card, app tiles popping into a grid on a soft violet gradient card, a checklist ticking in down a connector line, to-do rows highlighting, an iPhone mockup listing items, a dark chat card, comparison bars, plan/pricing cards with a counting price, screenshots and clips pushing in 100 to 104 percent, and a closing white page with a button the cursor clicks. A light 124 BPM music bed runs 18 dB under the voice with soft pops on every card and icon. Use it when the user says "clean split", "the Claude Meetings style", "the clean white split style", "the white launch style", "style 13", or gives talking-head footage for a product launch / feature announcement / AI news and asks for this template.
---

# Clean Split

Everything this style needs is in this skill's folder (the folder this SKILL.md is in). Use its absolute path in commands; below it is written `<skill>`.

## What's in the folder
- `template/EDITING_GUIDELINES.md`: **read it first, every time.** It covers:
  - the pipeline;
  - the four worlds and where everything sits;
  - the captions;
  - the beats and when to use each;
  - sound;
  - the checks before you hand off.
- `template/STYLE_NOTES_reference.md`: the analysis of the source reel, in words and numbers (look, timings, rhythm, sound).
- `template/tools/`:
  - `prep.py`: picture, voice, word timings (printed with indices), a probe frame, the sound kit;
  - `cs.py`: the engine (worlds, header, cards, captions, cursor, audio, the root composition);
  - `beats.py`: media, wordmark, icon_grid, checklist, todo, phone, chat, bars, pricing, broll, endcard;
  - `build.py`: the starter build script you rewrite for each video;
  - `build_example.py`: the worked example's build script, as a pattern library;
  - `music.py`: the synthesised music bed;
  - `sfx_make.py`: the synthesised sound kit (pop, click, tick, type, count);
  - `finish.py`: loudness finish (−14 LUFS, −1 dBTP, one linear gain);
  - `cut_face.py`: cuts a raw recording into the talking-head take from a `cut.json`;
  - `voice.py`: an optional natural studio voice chain (no denoise, no gate);
  - `measure_voice.py`: voice level check.
- `template/assets/`: Inter Tight (SIL OFL) and the sound kit.
- `preview/`: the rendered example (preview.mp4, poster, strip, frames).
- `example/`: the worked example's footage, voice, word timings, B-roll and images, plus `example/README.md` with the rebuild commands and the beat table.
- `scripts/check_setup.py` and `scripts/new_project.py`.

Load the `hyperframes` skill as well, for the composition contract (this style renders with HyperFrames).

**Run every command for the user.** They are often an editor, not a developer: never hand them commands to type.

## Steps
1. **Check the computer:** `python "<skill>/scripts/check_setup.py"`. Fix anything MISSING before going on.
2. **New project:** `python "<skill>/scripts/new_project.py" "<project folder>"`. Use `--example` for the worked example.
3. **Prep:** from the project folder, `python tools/prep.py "<talking head.mp4>"`.
   - If the footage is a raw recording with retakes, cut it first with `tools/cut_face.py` and a `cut.json`.
   - **Never denoise or gate the voice unless asked**; `--voice-chain` only if the user wants the studio chain.
4. **Gather real material** for every product beat: screenshots, screen recordings, logos, pricing, B-roll. Build HTML UI (chat, to-do, phone list) only when there is no real source, and list every mock-up in the hand-off.
5. **Plan:** one sentence = one world (EDITING_GUIDELINES §4) and one beat (§6). Write a beat table (time, words, world, beat). Show it first if this is the user's first video in this style.
6. **Build:** rewrite the SCENES part of `tools/build.py` (copy patterns from `build_example.py`), then:
   - `python tools/music.py assets/music/bed.wav <DUR>`;
   - `python tools/build.py .`
7. **Check:** `npx hyperframes check --json` must report zero errors. Snapshot the middle of every scene and 0.3 s after every cut, then read the frames yourself (EDITING_GUIDELINES §9).
8. **Render:** `npx hyperframes render --fps 30 --quality delivery -o ../render.mp4`. Run it in the background.
9. **Finish:** `python tools/finish.py ../render.mp4 "../<name>.mp4"`. Then make a 2 fps contact sheet of the final file and review it.
10. **Hand off:**
    - the path and length;
    - the loudness;
    - the beat table;
    - the mock-ups you built (anything not from real material);
    - what you didn't check (e.g. nobody listened to the mix).
