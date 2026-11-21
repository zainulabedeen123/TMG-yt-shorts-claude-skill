---
name: red-italic-reel
description: Turn talking-head footage + a script into a vertical Short/Reel in the TMG "Red Italic" style (the "My Intro" video). The style is a seated presenter cut out on a light studio backdrop, huge glossy red italic words building letter by letter behind the head, red-framed cards, pills and counters, an orbit of video cards, sky-world poster beats, and zoom-through / light-ribbon / halftone / white-out / glitch transitions with a bass-drop music bed. Use it when the user says "red italic", "the My Intro style", "the red style", "style 3", "same style as my intro video", or gives footage + script and asks for this template.
---

# Red Italic reel

Everything this style needs is in this skill's folder (the folder this SKILL.md is in). Use its absolute path in commands; below it is written `<skill>`.

- `template/EDITING_GUIDELINES.md`: **read it first, every time.** Pipeline, beat catalogue, timing rules, camera framings, layout numbers, transitions, checks.
- `template/STYLE_NOTES_reference.md`: frame-by-frame analysis of the reel the style came from.
- `template/tools/`: `rik.py` (engine), `build_example.py` (the worked example, do not edit), `build.py` (rewrite per video), `prep.py`, `music.py`, `post_fx.py`.
- `template/assets/sfx/`: the ten sound effects the style uses.
- `preview/`: the finished worked example ("My Intro", 43.5 s): `preview.mp4`, and contact sheets in `frames/`. Look at the frames before planning.
- `example/`: the worked example's own media and the exact commands that rebuild it (`example/README.md`).
- `scripts/check_setup.py` (is this computer ready?) and `scripts/new_project.py` (start a project).

It is a HyperFrames project, so also load `/hyperframes` for the contract.

The person asking is often an editor, not a developer: run every command for them, keep replies short, and never ask them to use a terminal.

## Steps
1. **Check the computer (first use on a machine).** `python "<skill>/scripts/check_setup.py"`. Install whatever it lists as missing, using the fix it prints, then run it again.
2. **Set up.** `python "<skill>/scripts/new_project.py" "<project folder>"`. Default project folder: `edit` next to the footage, or wherever the user keeps their videos. Never edit files inside the skill folder.
3. **Prep.** From the project folder: `python tools/prep.py "<footage>"`. The cutout is slow (about 1 frame per second), so run it in the background and keep working. Check the footage against the framing rule in the guidelines (seated, centred, full body, light backdrop) and tell the user before building if it doesn't fit. Encode any real clips, thumbnails, logos or badges they gave into `assets/vid/` and `assets/img/`.
4. **Plan the beats.** Using the word timings, split the script into beats from the catalogue: pick each hero word, its lead-ins, a visual, a framing and the transition in. Keep the user's wording. For a first video in this style, or when choices are unclear, show the user the beat plan in a short table before building.
5. **Build.** Rewrite the four sections of `tools/build.py` (SCENES, FX, SFX, CAMERA), then `python tools/build.py .` and `python tools/music.py assets/music/bed.wav <DUR> --drops ...`.
6. **Check and look.** `npx hyperframes check --json`, then snapshot the middle of every beat and 0.1 s after every transition. Read the contact sheets yourself and fix what the guidelines' checklist names (head not overlapping a hero, clipped cards, text over the face).
7. **Render and finish.** Render at 60 fps in the background, run `tools/post_fx.py` with this video's `--zoom` and `--glitch` cut times, make a 4 fps contact sheet of the final file and review it, measure loudness.
8. **Hand off.** Give the file path, length and loudness, a short beat table, every placeholder used (mock cards, letter-tile icons, the synthesised music), and what was not checked. Remind the user to watch it with sound.

## Remember
- Text follows the voice: heroes start 0.1–0.3 s before their word.
- Use the user's real material in cards wherever they provide it; report mock-ups.
- Numbers on screen come from the script. Quote badges exactly as their image words them.
- Personal/achievement videos stay humble: credit the audience, no hard CTA unless asked.
- This style is its own look: do not mix in other TMG styles.
- If unsure the setup works, rebuild the worked example first (`example/README.md`) and compare it with `preview/`.
