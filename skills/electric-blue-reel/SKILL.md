---
name: electric-blue-reel
description: Turn talking-head footage + a script into a vertical Short/Reel in the TMG "Electric Blue" style (the "Did you know your AI can be hacked?" video). The presenter sits on a black spotlight stage (the room is graded black), with glowing electric-blue words building letter by letter behind the head, editor-style selection boxes that fill blue and type, a glass panel with white crosses and glossy blue capsules, blue pixel blocks, corner brackets, swoosh arcs, phone cards, white outline words, full-frame worlds built from real screenshots with tall condensed headlines, black end cards, and a cyan halftone opening flash. Use it when the user says "electric blue", "the blue style", "the standout style", "style 4", "same style as the AI agent video", or gives footage + script and asks for this template.
---

# Electric Blue reel

Everything this style needs is in this skill's folder (the folder this SKILL.md is in). Use its absolute path in commands; below it is written `<skill>`.

- `template/EDITING_GUIDELINES.md`: **read it first, every time.** Pipeline, beat catalogue, layout numbers, timing, camera, checks and the traps already hit.
- `template/STYLE_NOTES_reference.md`: frame-by-frame analysis of the reference reel the style was copied from.
- `template/tools/`:
  - `electric.py`: the engine.
  - `build.py`: rewrite it for each video.
  - `build_example.py`: the worked example. Don't edit it.
  - `prep.py`, `stage.py`, `music.py`, `post_fx.py`, `finish.py`: pipeline tools.
- `template/assets/sfx/`: the sound effects.
- `preview/`: the finished worked example (55.2 s): `preview.mp4`, `strip.jpg`, and contact sheets in `frames/`. Look at them before planning.
- `example/`: the worked example's media and the exact rebuild commands (`example/README.md`).
- `scripts/`: `check_setup.py` (is this computer ready?) and `new_project.py` (start a project).

It is a HyperFrames project, so also load `/hyperframes` for the contract.

The person asking is often an editor, not a developer: run every command for them, keep replies short, and never ask them to use a terminal.

## Steps
1. **Check the computer (first use on a machine).** Run `python "<skill>/scripts/check_setup.py"`. Install whatever it lists as missing, then run it again.
2. **Set up.** Run `python "<skill>/scripts/new_project.py" "<project folder>"`. The default project folder is `edit` next to the footage. Never edit files inside the skill folder.
3. **Prep.** From the project folder:
   - Run `python tools/prep.py "<footage>"` in the background, because the cutout is slow.
   - Then run `python tools/stage.py` and look at `../stage_check.jpg`.
   - If the user has a cleaned or processed voice, put it in `assets/voice/voice.wav` (same timing).
4. **Collect real material.** Show real things: screenshots of the articles, reports, sites, profiles and products the script mentions, and real logos. Capture public pages yourself, hiding cookie banners locally and never accepting them. Report anything you had to recreate.
5. **Plan the beats.** Using `words.json` and the catalogue in the guidelines, give every line a beat type: panel hook, stage line, world or end card. Pick one glow hero per phrase from the script's own words. For a first video, or when choices are unclear, show the user a short beat table first.
6. **Build.** Rewrite `tools/build.py`, then:
   - Run `python tools/build.py .`
   - Make the music bed with `python tools/music.py assets/music/bed.wav <DUR> --drops ...`
7. **Check and look.**
   - Run `npx hyperframes check --json` (re-run once if Node crashes out of memory).
   - Snapshot the middle of every beat and read the contact sheets yourself.
   - Fix what guidelines §7 lists: face covered, edges clipped, unreadable worlds, text under 28 px.
8. **Render and finish.**
   - Render at 60 fps in the background.
   - Run `tools/post_fx.py --zoom <world/end-card cuts>`.
   - Run `tools/finish.py` for −14 LUFS.
   - Make a 2–4 fps contact sheet of the final file and review it.
9. **Hand off.** Give:
   - the file path, length and loudness;
   - a short beat table;
   - every recreation or placeholder (illustrative codes, rebuilt UI cards, the synthesised music);
   - what was not checked.

   Remind the user to watch it with sound.

## Remember
- The room is always graded to the black stage. Colour comes only from the blue graphics and the presenter.
- Everything behind the head goes in a room scene (`room=True`). Nothing in front may cover the face.
- Text follows the voice: heroes land 0.05–0.2 s before their word.
- Facts and numbers on screen come from the script and its real sources. Show the source line on every world.
- This style is its own look: don't mix in Red Italic or other TMG styles.
- If unsure the setup works, rebuild the worked example first (`example/README.md`) and compare it with `preview/`.
