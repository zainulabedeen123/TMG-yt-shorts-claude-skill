---
name: doc-3d
description: Turn a script or voiceover into a faceless 3D documentary Short/Reel (9:16) in the TMG "Doc 3D" style, the art/history story format ("What if fear could be turned into a painting?"). Every world is built as real 3D layers. A photoreal room plate sits at the back, with real objects on planes at other depths (a framed artwork, archive photos, a cut-out person, a waving flag, a hand that paints or steals, cards pushed in by hands). A perspective camera dollies, tilts and rolls through them with true parallax. The opening clouds roll away from a painter's studio while a serif hook stack builds with a red key word. A cream condensed year types over a red bar. A sky layer rises in front as the person walks in, and a torn yellow name sticker pops. A gold-framed painting swings in under a lamp while a rounded title types and labels float. A zoom-through a glowing white square lands on an archive pile in depth with red stamps. Further shots: a tilt reveal under a picture light; a sweeping spotlight with serif words; frames sliding onto a white wall with depth-of-field and typed wall labels; a magnifier pill with a red cone over a detail and the frame turning away in 3D; a green mat where a hand steals the painting under a highlighted caption; a flare dissolve into a blue spotlit wall with a light cone and bokeh. It ends with a pull-back into a glowing square, words scattered in depth that collapse, a letter-pop word, hands sliding cards in and a frosted-glass URL pill. The finish is halftone, grain and vignette, over a synthesised drone-then-pulse underscore and a cue on every move. Images come from Google first, then Wikimedia Commons; Seedream 5.5 generates the rooms, skies and hands nothing real fits; real people and real artworks are never generated. Use it when the user says "doc 3d", "3D documentary", "the 3D doc style", "the Scream style", "the Monet style", "the art story style", "style 12", or gives a script/voiceover for a story documentary in 3D layers and asks for this template.
---

# Doc 3D

Everything this style needs is in this skill's folder (the folder this SKILL.md is in). Use its absolute path in commands; below it is written `<skill>`.

## What's in the folder
- `template/EDITING_GUIDELINES.md`: **read it first, every time.** It covers:
  - the pipeline and timing rules;
  - the image rules (Google, then Commons, then Seedream 5.5);
  - the shot catalogue;
  - **the 3D rules** (depth, parallax, camera, the entrance clamp, static tilts);
  - layout numbers, transitions and sound;
  - the look checks and the traps already hit.
- `template/STYLE_NOTES_reference.md`: the frame-by-frame analysis of the reel the style came from.
- `template/tools/`:
  - `doc3d.py`: the 3D engine. It holds the scenes, the camera, depth planes, frames, photos, people, flag, hands, spotlight, magnifier, cards, the type system and the transitions.
  - `images.py`: image search (`google`, `commons`), download (`get`), Seedream 5.5 (`gen`) and `cutout`. Every file is logged in `assets/img/SOURCES.md`.
  - `prep.py`: turns the voiceover into `assets/voice/voice.wav`, `assets/words.json` and the sound kit.
  - `build.py`: the starter; rewrite it per video.
  - `build_example.py`: the worked example ("Impression, Sunrise", 48.5 s). Don't edit it; copy from it.
  - `music.py`: the underscore, a drone that turns into a pulse, with silence on the CTA.
  - `sfx_make.py`: the synthesised sound kit.
  - `finish.py`: halftone, grain, vignette and −14 LUFS.
- `template/assets/`:
  - fonts: Playfair Display, Barlow Condensed, Lilita One and Inter (OFL);
  - the 14 synthesised sounds.
- `preview/`: the finished worked example (`preview.mp4`), plus a poster, strip, GIF and 2 fps contact sheet. Look at them before planning.
- `example/`: the worked example's media and the exact commands (`example/README.md`).
- `scripts/`: `check_setup.py` and `new_project.py`.

It is a HyperFrames project, so also load `/hyperframes` for the contract.

The person asking is often an editor, not a developer. Run every command for them, keep replies short, and never ask them to use a terminal.

## Steps
1. **Check the computer (first use on a machine).** Run `python "<skill>/scripts/check_setup.py"`. Install whatever it lists as missing with the fix it prints, then run it again.
2. **Set up.** Run `python "<skill>/scripts/new_project.py" "<project folder>"`. Never edit files inside the skill folder.
3. **Script and voice.** Use the user's script and voiceover if they give them. Otherwise draft the script (guidelines §1), get it approved, then voice it (Fish Audio "Documentary Narrator", or the user's own voice). Then run `python tools/prep.py "<voice file>"`.
4. **Plan the shots.** Use one world per sentence, picked from the catalogue. For each world, choose the objects and their depths, the camera keys, and the word each layer lands on. For a first video in this style, show the user a short shot table.
5. **Get the images**, in this order:
   - Google first.
   - Then Wikimedia Commons, which is best for artworks, archive photos and portraits.
   - Then Seedream 5.5, only for rooms, walls, skies and hands. Never generate a real person or a real artwork.

   Cut out the people and hands. Look at every image and every cut-out before you use it.
6. **Build.** Rewrite `tools/build.py`. Then run `python tools/music.py assets/music/music.wav <DUR> --b <t> --out-at <t>` and `python tools/build.py .`.
7. **Check and look.** Run `npx hyperframes check --json` until it reports 0 errors. Then snapshot mid-shot and 0.1 s after every cut. Read the frames against the look checks and the 3D rules, and fix what's wrong.
8. **Render and finish.** Render at 30 fps in the background, then run `python tools/finish.py renders/raw.mp4 renders/final.mp4`. Make a 2 fps contact sheet of the final file and review it.
9. **Hand off.** Give the file path, length and loudness, and the shot table. Also give:
   - the image sources: which are real (with licences from `SOURCES.md`) and which came from Seedream, plus the cost;
   - every placeholder (the TTS voice, the CSS cards);
   - what was not checked.

   Remind them to listen with sound, and to credit any CC BY / BY-SA images in the description.

## Remember
- Facts, dates and names on screen must come from the script. Check the script's claims against real sources. Archive pages are shown as what they really are; say when one is generic (for example, an issue from another year).
- Real people only from real photos. Real artworks only from real files.
- No subtitles. Only key words, years, names and labels go on screen.
- The music and sound are synthesised by the tools. Never take audio from the reference or from other videos.
- This style is its own look: don't mix in other TMG styles. Each new video keeps the grammar but not the Monet shot order.
- If you're unsure the setup works, rebuild the worked example first (`example/README.md`) and compare it with `preview/`.
