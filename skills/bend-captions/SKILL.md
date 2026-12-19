---
name: bend-captions
description: Caption any talking-head video in the TMG "Bend Captions" style (style 15), for Shorts/Reels (9:16), long-form YouTube (16:9) or a custom size. One phrase on screen at a time, built word by word on the voice. Each word slides in sideways out of a horizontal motion-blur smear and the phrase leaves with a quick blur-fade. Every phrase has small white lowercase lead words and one big hero word, either glossy "glass blue" (#6AB0DE gradient with a 3D extruded edge) or bevelled white, in heavy Inter Tight with tight tracking. Phrases wrap around the head and sit BEHIND the person (the presenter is cut out and laid over the text). The layouts are stacked beside the head, the hero over the top of the head behind the hair, a scattered tilted opener, a bent slanted baseline, an arch of letters curving round the head, and mid-size lines. Placement is mask-aware and keeps off the face. Hard cuts with a slow push-in per shot, captions cleared just before each cut. There are optional cards in front: a frosted "me:" note, dark comment bubbles and a white Claude prompt card. Sound is a soft click per word, a sub hit per cut, a pop per card and a quiet synthesised pad bed, finished at -14 LUFS. Use it whenever the user asks for captions or subtitles in this style, and when they say "bend captions", "bend text", "glass blue captions", "the blue 3D captions", "text behind me captions", "captions behind my head", "the revix caption style", "the Video-799 caption style", "style 15", or "caption this video like the reference". Also use it when another TMG style or edit needs this captions layer.
---

# Bend Captions

Everything this style needs is in this skill's folder (the folder this SKILL.md is in). Use its absolute path in commands; below it is written `<skill>`.

## What's in the folder
- `template/EDITING_GUIDELINES.md`: **read it first, every time.** It covers:
  - the pipeline;
  - the engine API;
  - how to plan the phrases (layouts, heroes, blue vs white, rhythm, Shorts vs long-form);
  - cards and sound;
  - the checks before hand-off;
  - the traps.
- `template/STYLE_NOTES_reference.md`: the frame-by-frame analysis of the reference reel, with type, sizes, colours, each layout with its timestamps, motion timings, cuts, cards and sound.
- `template/tools/`:
  - `prep.py`: fits the picture (9:16, 16:9 or `--size`), takes the voice, gets word timings (printed with indices), finds the cuts, cuts the presenter out, and finds the person mask and the head per shot;
  - `bc.py`: the engine (phrase chunking, hero picking, the six layouts, mask-aware placement, motion, cards, sound, the root composition);
  - `build.py`: the starter build script you rewrite for each video;
  - `build_example.py`: the worked example's plan;
  - `build_reference.py`: the reference reel's 16 phrases as `group()` calls (a pattern library);
  - `music.py`: the synthesised pad bed;
  - `sfx_make.py`: the synthesised click / sub / pop / whoosh kit;
  - `finish.py`: the loudness finish (−14 LUFS, −1 dBTP, one linear gain).
- `template/assets/fonts/`: Inter Tight (SIL OFL).
- `preview/`: the rendered example (preview.mp4, poster, strip, gif, frames).
- `example/`: the worked example's footage, presenter cut-out and checked word timings, plus `example/README.md` with the commands and the plan.
- `scripts/check_setup.py` and `scripts/new_project.py`.

Load the `hyperframes` skill as well, for the composition contract (this style renders with HyperFrames).

**Run every command for the user.** They are often an editor, not a developer: never hand them commands to type.

## Steps
1. **Check the computer:** `python "<skill>/scripts/check_setup.py"`. Fix anything MISSING before going on.
2. **New project:** `python "<skill>/scripts/new_project.py" "<project folder>"`. Use `--example` for the worked example.
3. **Prep:** from the project folder, `python tools/prep.py "<video.mp4>"`. Add these options when needed:
   - `--fmt short|long`;
   - `--size WxH`;
   - `--cuts t1,t2`;
   - `--focus-x`.

   The cut-out is slow, so run prep in the background for anything over a minute. **Never denoise or gate the voice.**
4. **Check prep:** fix misheard words (product names) in `assets/words.json`, in the `w` field only. Open every `assets/face/shot_N.jpg` and check that the head box is on the head; if not, use `B.head()`.
5. **Plan:** write `tools/build.py`:
   - `auto(keys=[...])` first, with keys = the product, brand, number and subject words;
   - then `group()` overrides: a `scatter` opener, one `arch` on the key line, `top` for short noun-ending phrases;
   - optional cards.

   Run `python tools/build.py`. It prints the plan table. For the user's first video in this style, show the table first.
6. **Check:** `npx hyperframes check` must report 0 errors. Snapshot the middle of every phrase and just before every cut, then read the frames yourself (EDITING_GUIDELINES §7).
7. **Render:** `npx hyperframes render --fps 30 --quality delivery -o ../render.mp4`. Run it in the background.
8. **Finish:** `python tools/finish.py ../render.mp4 "../<name>.mp4"`. Then make a 2 fps contact sheet of the final file and review it.
9. **Hand off:**
   - the path and length;
   - the loudness;
   - the plan table;
   - what you overrode by hand;
   - what you didn't check (for example, that nobody listened to the mix).

## Using it as the captions layer of another edit
Render the other edit first, without captions. Then run this pipeline on that render, with `--cuts` at its edit points. Phrases over B-roll or graphics (nobody to sit behind) get `layer="front"`.
