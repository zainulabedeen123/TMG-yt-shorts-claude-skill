---
name: doc-story
description: Turn a script or voiceover into a faceless documentary Short/Reel (9:16) in the TMG "Doc Story" style, the "rise and fall of a company / person / product" story format. A narrator tells the story over photoreal worlds, each one image plate with a camera that never stops (sky whips, push-ins, tilt-downs). Real people are cut out of real photos and slide in with a pulsing red glow behind the head. The isolation grade turns the world black-and-white and the hero object red. Heavy condensed italic gradient titles (white, gold accent, red for the bad word) pop or wipe on. Title banners swing in on 3D-tilted bars. Years rise or roll digit by digit with a teal glitch flash. Torn-paper chart bars grow under brand stickers. Press-release pages curl in and a hand with a red marker highlights the key line. Products swap stop-motion under paper stickers. Logo lockups rise, a red "year" tag pops, a red duotone flash lands on the failure, the earth rises with old products orbiting, then turns red and burns away into a retro-TV CTA with a green self-typing URL pill. Transitions are the zoom-blur cut, push-up, disc wipe, whip pans, tilt-roll, push-left, smear-out and burn-hole, with a halftone/grain/vignette finish, a dark drone bed that turns into a beat on the CTA, and a cue on every cut. Images come from Google first, then Wikimedia Commons, and Seedream 5.5 generates the places and props nothing real fits; real people are never generated. Use it when the user says "doc story", "the documentary style", "the Nokia style", "the rise and fall style", "the faceless documentary style", "style 11", or gives a script/voiceover for a story-documentary Short and asks for this template.
---

# Doc Story

Everything this style needs is in this skill's folder (the folder this SKILL.md is in). Use its absolute path in commands; below it is written `<skill>`.

## What's in the folder
- `template/EDITING_GUIDELINES.md`: **read it first, every time.** It covers:
  - the pipeline and timing rules;
  - the image rules (Google, then Commons, then Seedream 5.5);
  - the shot catalogue and layout numbers;
  - the transitions and the sound;
  - the look checks and the traps already hit.
- `template/STYLE_NOTES_reference.md`: the frame-by-frame analysis of the reel the style came from.
- `template/tools/`:
  - `doc.py`: the engine (scenes, camera, people, titles, years, stickers, tags, documents, highlighter, orbit, URL pill, transitions).
  - `images.py`: image search (`google`, `commons`), download (`get`), Seedream 5.5 (`gen`), `cutout`, `isolate`, `redden`. Every file is logged in `assets/img/SOURCES.md`.
  - `prep.py`: voiceover → `assets/voice/voice.wav`, `assets/words.json`, the sound kit.
  - `build.py`: the starter; rewrite it per video.
  - `build_example.py`: the worked example ("The fall of Nokia", 43.2 s); don't edit it, copy from it.
  - `music.py` (drone bed → CTA beat), `sfx_make.py` (the synthesised sound kit), `finish.py` (halftone, grain, vignette, −14 LUFS), `bars.py` (torn-paper chart bars), `fix_cuts.py` (cut-out clean-up recipes).
- `template/assets/`: the Anton, Bebas Neue and Manrope fonts (OFL) and the 14 synthesised sounds.
- `preview/`: the finished worked example (`preview.mp4`), poster, strip, GIF and a 2 fps contact sheet. Look at them before planning.
- `example/`: the worked example's media and the exact commands (`example/README.md`).
- `scripts/`: `check_setup.py` and `new_project.py`.

It is a HyperFrames project, so also load `/hyperframes` for the contract.

The person asking is often an editor, not a developer. Run every command for them, keep replies short, and never ask them to use a terminal.

## Steps
1. **Check the computer (first use on a machine).** Run `python "<skill>/scripts/check_setup.py"`. Install whatever it lists as missing with the fix it prints, then run it again. The Google key is optional; without one you search Google Images with your own web or browser tools.
2. **Set up.** `python "<skill>/scripts/new_project.py" "<project folder>"`. Never edit files inside the skill folder.
3. **Script and voice.** Use the user's script and voiceover if they give them. Otherwise draft the script (guidelines §1) and get it approved, then voice it (Fish Audio "Documentary Narrator", or the user's own voice). Run `python tools/prep.py "<voice file>"` from the project folder.
4. **Plan the shots.** One world per sentence, from the catalogue. Each layer lands on its word. Show the user a short shot table for a first video in this style.
5. **Get the images**, in this order: Google, then Wikimedia Commons, then Seedream 5.5 only for places, rooms, textures and props. Never generate a real person. Cut out people and products, and make the isolate/red versions. Look at every image and cut-out before you use it.
6. **Build.** Rewrite `tools/build.py`, then run `python tools/music.py assets/music/music.wav <DUR> --cta <t>` and `python tools/build.py .`.
7. **Check and look.** Run `npx hyperframes check --json` (0 errors), then snapshot mid-shot and just after every cut. Read the sheets against the look checks and fix what's wrong.
8. **Render and finish.** Render at 30 fps in the background, then run `python tools/finish.py renders/raw.mp4 renders/final.mp4`. Make a 2 fps contact sheet of the final file and review it.
9. **Hand off.** Give the file path, length and loudness, and the shot table. Also give:
   - the image sources: which images are real (with their licences, from `SOURCES.md`) and which came from Seedream, plus its cost;
   - every placeholder (TTS voice, mock cards);
   - what was not checked.
   Remind them to listen with sound, and to put the CC BY/BY-SA credits in the description.

## Remember
- Facts, numbers and dates on screen must come from the script, and the script's claims should be checked against real sources. Quote real headlines and documents only as they really read; anything mocked up is reported as a mock-up.
- Real people only from real photos. Logos from official or Commons files.
- No subtitles. Only key words, numbers and names go on screen.
- The music and sound are synthesised by the tools. Never take audio from the reference or from other videos.
- This style is its own look: don't mix in other TMG styles. Each new video keeps the grammar but not the Nokia shot order.
- If you're unsure the setup works, rebuild the worked example first (`example/README.md`) and compare it with `preview/`.
