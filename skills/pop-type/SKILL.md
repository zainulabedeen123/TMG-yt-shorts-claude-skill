---
name: pop-type
description: Turn a voiceover + script into a 100% motion-graphics video in the TMG "Pop Type" style, as a Reel/Short (9:16), a square feed post (1:1) or long-form YouTube (16:9). One sentence = one world (white, sky blue, mist, amber spotlight, navy, black). Every spoken word pops in out of blur with overshoot and a colour flash, then the line settles straight; 3D emoji and sparkles float around the words. Apple-style interface beats tell the story. They include an app-icon orbit around a typing pill, a $ stepper that counts up and glows, a big typewriter line behind a glowing amber caret, and a dark AI composer whose words light up as spoken, with a dropdown. There are also an iOS segmented control, iMessage bubbles, an app carousel clicked by a hand cursor, one-word slams that shrink into a dot, and a calendar strip. Transitions are motion-blur whips, an iris into a bubble, glitch blocks, zoom-throughs, black/white flash cuts and a zoom burst, ending on a glowing handle end card, with a pop on every word and a soft ambient bed. Use it when the user says "pop type", "the pop style", "the kinetic type style", "the $1K challenge style", "the motion designer intro style", "the Krish style", "style 6", or gives a voiceover and asks for this template.
---

# Pop Type

Everything this style needs is in this skill's folder (the folder this SKILL.md is in). Use its absolute path in commands; below it is written `<skill>`.

## What's in the folder
- `template/EDITING_GUIDELINES.md`: **read it first, every time.** It covers:
  - the formats and the pipeline;
  - the word rules;
  - the beat catalogue (which recipe for which sentence);
  - transitions, sound and look checks;
  - the traps already hit.
- `template/STYLE_NOTES_reference.md`: frame-by-frame analysis of the reel the style was copied from. Use it for every timing, size and colour.
- `template/tools/`:
  - `pop.py`: the engine (worlds, camera, kinetic words, emoji, transitions, index builder).
  - `beats.py`: the recipes.
  - `build.py`: the starter; rewrite it per video.
  - `build_example.py`: the worked example; don't edit it.
  - `gallery.py`: the recipes the example doesn't use.
  - `prep.py`: voice → words.json + sound kit.
  - `sfx_make.py`, `music.py`, `finish.py`.
- `template/assets/`: the Inter font (OFL), 82 Fluent 3D emoji (MIT), and the synthesised sound kit.
- `preview/`: the finished worked example (`preview.mp4` 9:16, `preview_square.mp4` 1:1, `preview_long.mp4` 16:9) and contact sheets. Look at them before planning.
- `example/`: the worked example's voice and word timings, and the exact commands that rebuild it (`example/README.md`).
- `scripts/`: `check_setup.py` (is this computer ready?) and `new_project.py` (start a project).

It is a HyperFrames project, so also load `/hyperframes` for the contract.

The person asking is often an editor, not a developer: run every command for them, keep replies short, and never ask them to use a terminal.

## Steps
1. **Check the computer (first use on a machine).** Run `python "<skill>/scripts/check_setup.py"`, install what it lists as missing, and run it again.
2. **Set up.** Run `python "<skill>/scripts/new_project.py" "<project folder>"`. The default folder is `edit` next to the voiceover. Never edit files inside the skill folder.
3. **Prep.** From the project folder, run `python tools/prep.py "<voiceover>"`. The voice is used as given (no denoise, no gate). It prints every word with its index.
4. **Plan.**
   - One world and one recipe per sentence (guidelines §5).
   - Pick 2–5 words per line, a colour flash per line, and the emoji.
   - For a first video, or when choices are unclear, show the user a short beat table first.
5. **Build.**
   - Rewrite the SCENES section of `tools/build.py`. Use the user's exact wording through `say()`/`seq()`.
   - Run `python tools/build.py . --fmt short`, using `square` or `long` if asked.
   - Make the bed: `python tools/music.py assets/music/bed.wav <DUR> --cuts <printed cuts> --swell <big moments> --end <last line>`.
6. **Check and look.**
   - Run `npx hyperframes check --json`; it must report zero errors.
   - Snapshot the middle of every scene and 0.15 s after every whip, and read the contact sheet.
   - Fix what guidelines §8 lists.
7. **Render and finish.**
   - Render with `npx hyperframes render --fps 60 --quality delivery -o ../render.mp4`. Run it in the background, and don't touch the project while it renders.
   - Run `python tools/finish.py ../render.mp4 "../<name>.mp4"` to reach −14 LUFS.
   - Make a 2 fps contact sheet of the final file and review it.
8. **Hand off.** Give:
   - the file path, length and loudness;
   - a short beat table;
   - every placeholder (the synthesised music, the emoji set standing in for Apple's, the drawn platform glyphs, any recreated chat or UI);
   - what was not checked.

   Remind the user to watch it with sound.

## Remember
- The voice drives everything. A word appears 0.08 s before it is spoken; interface actions land on the word they show.
- One sentence = one world = one idea. Change the world on every sentence and keep scenes to 2–5 s.
- Words pop out of blur, overshoot, sit a little crooked, then settle straight: that settle is the signature.
- Use one accent colour per line. Emoji go around the words, never on them.
- This style is its own look: don't mix in Meadow UI, Red Italic, Electric Blue or other TMG styles.
- If unsure the setup works, rebuild the worked example first (`example/README.md`) and compare it with `preview/`.
