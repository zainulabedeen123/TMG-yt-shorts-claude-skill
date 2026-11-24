---
name: meadow-ui
description: Turn a voiceover + script into a motion-graphics video in the TMG "Meadow UI" style, as a vertical Short/Reel (9:16) or a long-form YouTube video (16:9). Everything happens in a macOS/iOS interface world floating on a sky-and-meadow wallpaper. A word-by-word caption sits at the top. The hook is a dark spotlight intro (dot grows into the avatar, three-tier hero words), followed by a curtain lift. A cursor with halftone-dot click ripples drives the beats. Other pieces are dark and light windows, a Dynamic-Island status pill, a Dock with right-click removal and halftone puff, connect buttons that turn green, files dragged into a chat composer, real screenshots in browser windows, and frosted feature tiles (counter, letter wave, gooey Apple morph, 3D phones). There are also phone grids with pixel-block reveals, a look picker, an editor with the presenter clip, word chips, waveform and playhead, a 3D layer explode, toggles, Finder menus, an Instagram comment CTA, horizontal motion-blur whips and a black end card. Use it when the user says "meadow UI", "meadow style", "the UI style", "the mac/apple UI style", "the invideo style", "the keyframe reel style", "style 5", or gives a voiceover and asks for this template, for Shorts or for long form.
---

# Meadow UI

Everything this style needs is in this skill's folder (the folder this SKILL.md is in). Use its absolute path in commands; below it is written `<skill>`.

## What's in the folder
- `template/EDITING_GUIDELINES.md`: **read it first, every time.** It covers:
  - formats (short / long);
  - the pipeline and caption rules;
  - the beat catalogue;
  - transitions, motion and sound rules, look checks;
  - the traps already hit.
- `template/STYLE_NOTES_reference.md`: frame-by-frame analysis of the reel the style was copied from. Use it for every timing, size and colour.
- `template/tools/`:
  - `meadow.py`: the engine (scenes, components, captions, wallpaper camera, index builder).
  - `beats.py`: the beat recipes.
  - `build.py`: the starter; rewrite it per video.
  - `build_example.py`: the worked example; don't edit it.
  - `gallery.py`: renders the recipes the example doesn't use.
  - `prep.py`: voice → words.json, wallpaper, sound kit.
  - `wallpaper.py`, `sfx_make.py`, `music.py`, `finish.py`.
- `template/assets/`: the Inter font (OFL), the synthesised sound kit, and the default wallpapers.
- `preview/`: the finished worked example in both formats (`preview.mp4` 9:16, `preview_long.mp4` 16:9) and contact sheets. Look at them before planning.
- `example/`: the worked example's media and the exact commands that rebuild it (`example/README.md`).
- `scripts/`: `check_setup.py` (is this computer ready?) and `new_project.py` (start a project).

It is a HyperFrames project, so also load `/hyperframes` for the contract.

The person asking is often an editor, not a developer: run every command for them, keep replies short, and never ask them to use a terminal.

## Steps
1. **Check the computer (first use on a machine).** Run `python "<skill>/scripts/check_setup.py"`. Install whatever it lists as missing, then run it again.
2. **Set up.** Run `python "<skill>/scripts/new_project.py" "<project folder>"`. The default project folder is `edit` next to the voiceover. Never edit files inside the skill folder.
3. **Prep.** From the project folder, run `python tools/prep.py "<voiceover>" --fmt short|long`.
   - Add `--clip "<talking head>"` if the user has a presenter clip for the editor beat.
   - Add `--avatar "<photo>"` for the hook and end card.
   - Add `--wallpaper "<photo>"` if they have their own sky/meadow image.
   - The voice is used as given (no denoise, no gate).
4. **Collect real material.** Screenshots of everything the script names go in `assets/img/`, and real logos in `assets/img/logos/`.
   - Capture public pages yourself, hiding cookie banners locally and never accepting them.
   - Anything you have to recreate gets an "Illustration" pill on screen.
5. **Plan the beats.** Give every sentence one recipe from the catalogue. For a first video, or when choices are unclear, show the user a short beat table first.
6. **Build.**
   - Rewrite `tools/build.py` (CAPTIONS with the user's exact wording, SCENES with recipes), then run `python tools/build.py . [--fmt long]`.
   - Make the music bed: `python tools/music.py assets/music/bed.wav <DUR> --cuts <printed cuts>`.
7. **Check and look.**
   - Run `npx hyperframes check --json` (zero errors).
   - Snapshot the middle of every beat and 0.15 s after every whip, and read the contact sheets.
   - Fix what guidelines §8 lists.
8. **Render and finish.**
   - Render with `npx hyperframes render --fps 60 --quality delivery -o ../render.mp4`.
   - Run `python tools/finish.py ../render.mp4 "../<name>.mp4"` to reach −14 LUFS.
   - Make a 2 fps contact sheet of the final file and review it.
9. **Hand off.** Give:
   - the file path, length and loudness;
   - a short beat table;
   - every illustration or placeholder (synthesised music, procedural wallpaper, recreated chats or inboxes);
   - what was not checked.

   Remind the user to watch it with sound.

## Remember
- The voice drives everything. Caption words land 0.06 s before they're spoken; UI actions land on the word they prove.
- Show, don't tell: every claim becomes an interface doing it. Use real screenshots for anything real.
- One beat per sentence, new information every 1–2 s, scenes of 3–8 s, a whip between scenes, and the wallpaper re-framed on each whip.
- Long form: build in 45–90 s chapters and join them, or render single beats as 16:9 inserts.
- This style is its own look: don't mix in Red Italic, Electric Blue or other TMG styles.
- If unsure the setup works, rebuild the worked example first (`example/README.md`) and compare it with `preview/`.
