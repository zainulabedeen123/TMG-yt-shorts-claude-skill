---
name: aura-launch
description: Turn a voiceover + script into a SaaS / product launch video in the TMG "Aura Launch" style, as 16:9 (website, YouTube, X, LinkedIn, Product Hunt) or 9:16 (Reels/Shorts). It is 100% motion graphics on a clean white world with a signature "aura" gradient (orange core, pink, magenta, violet, periwinkle, melting to white) seen through reeded fluted-glass strips. Giant gradient words rise and collapse into a cloud, then a pill, then a dash. White and black words type in letter by letter out of a tinted blur. Product beats include a phone in a full-aura scene with floating glass tiles, a ring of creatives with tag pills, a giant word whose "o" becomes a glowing sphere with orbiting city pills, and the logo reveal on a beat drop. There is also a frosted typing pill that zooms out to a URL bar with a jet-past, a feature list beside a glowing product card that scrolls per feature, an iOS toggle "Autopilot" with a wall of creatives, a day-to-night desk monitor, an iOS wheel of tasks, a grid build, "Generating" with a flipping thumbnail, a panning creative wall, a phone on a desk, a title with 3D icons, a rolling counter over aura bars, and a self-typing URL end card. Swappable brand slots (name, logo, domain, screenshots, creatives, photos) and a synthesised pad-to-half-time-beat music bed finished at -14 LUFS. Use it when the user says "aura launch", "the SaaS launch style", "the launch video style", "the Holo style", "style 8", or gives a voiceover for a product/SaaS launch and asks for this template.
---

# Aura Launch

Everything this style needs is in this skill's folder (the folder this SKILL.md is in). Use its absolute path in commands; below it is written `<skill>`.

## What's in the folder
- `template/EDITING_GUIDELINES.md`: **read it first, every time.** It covers:
  - the formats and the pipeline;
  - the brand slots;
  - the timing rules;
  - the beat catalogue (which recipe for which phrase);
  - the look checks and the traps already hit.
- `template/STYLE_NOTES_reference.md`: the frame-by-frame analysis of the reel the style was copied from. Use it for every timing, size and colour.
- `template/tools/`:
  - `aura.py`: the engine (scenes, aura gradient map, reeded glass, letter typing, brand and placeholders, index builder).
  - `beats.py`: the 17 recipes.
  - `build.py`: the starter; rewrite it per video.
  - `build_example.py`: the worked example; don't edit it.
  - `prep.py`: voice → words.json + sound kit.
  - `sfx_make.py`, `music.py`, `finish.py`.
- `template/brand.json`: the product name, domain and logo path.
- `template/assets/`: the Urbanist font (OFL), 82 Fluent 3D emoji (MIT), and folders for the user's screenshots, creatives and photos.
- `preview/`: the finished worked example (`preview.mp4` 16:9, `preview_short.mp4` 9:16) and contact sheets. Look at them before planning.
- `example/`: the worked example's voice, word timings and brand file, plus the exact commands that rebuild it (`example/README.md`).
- `scripts/`: `check_setup.py` (is this computer ready?) and `new_project.py` (start a project).

It is a HyperFrames project, so also load `/hyperframes` for the contract.

The person asking is often an editor, not a developer: run every command for them, keep replies short, and never ask them to use a terminal.

## Steps
1. **Check the computer (first use on a machine).** Run `python "<skill>/scripts/check_setup.py"`, install what it lists as missing, and run it again.
2. **Set up.** Run `python "<skill>/scripts/new_project.py" "<project folder>"`. The default folder is `edit` next to the voiceover. Never edit files inside the skill folder.
3. **Brand.**
   - Fill `brand.json` with the product's name, its domain, and its logo (an SVG/PNG copied into the project).
   - Copy any real screenshots to `assets/img/screens/`, creatives to `assets/img/creatives/` and photos to `assets/img/photos/` (guidelines §3 lists the file names).
   - Ask for these once. Anything missing gets a drawn placeholder; list those placeholders at hand-off.
4. **Prep.** From the project folder, run `python tools/prep.py "<voiceover>"`. It levels the voice to −18 LUFS with one plain gain: no denoise, no gate. It prints every word with its index.
   - If the user has no voiceover, offer to write the script in this style (guidelines §6) and generate one, but only after they agree to the voice and any cost.
5. **Plan.**
   - Give each phrase one recipe (guidelines §5), in roughly the reference's order: hook → world → reveal on the beat drop → how it works → features → proof → URL.
   - For a first video, or when choices are unclear, show the user a short beat table first.
6. **Build.**
   - Rewrite the SCENES section of `tools/build.py`, using the user's exact wording through the recipes.
   - Run `python tools/build.py . --fmt long`, or `short` for 9:16.
   - Make the bed: `python tools/music.py assets/music/bed.wav <DUR> --drop <product-name time> --stops <...> --break <a-b> --end <URL time>`.
7. **Check and look.**
   - Run `npx hyperframes check --json`; it must report zero errors.
   - Snapshot the middle of every scene and 0.2 s after every morph, and read the contact sheet.
   - Fix what guidelines §7 lists.
8. **Render and finish.**
   - Render with `npx hyperframes render --fps 30 --quality delivery -o ../render.mp4`. Run it in the background, and don't touch the project while it renders.
   - Run `python tools/finish.py ../render.mp4 "../<name>.mp4"` to reach −14 LUFS.
   - Make a 2 fps contact sheet of the final file and review it.
9. **Hand off.** Give:
   - the file path, length and loudness;
   - a short beat table;
   - every placeholder used (the synthesised music and SFX, drawn UI screens, placeholder creatives, the drawn desk/phone scenes, the generic logo mark if no logo was given);
   - what was not checked.

   Remind the user to watch it with sound.

## Remember
- The voice drives everything; the product name lands on the beat drop.
- White world, one gradient (the aura), one font, black text. No other accent colours.
- Everything arrives out of blur with `expo.out`. Never bounce or shake. Prefer a morph to a cut.
- On-screen text is the key words only, in big sizes (see guidelines §8 for the measured sizes).
- This style is its own look: don't mix in Pop Type, Meadow UI or other TMG styles.
- Never put another company's logo, mascot, UI or artwork in a video. Use the user's own, or the placeholders.
- If unsure the setup works, rebuild the worked example first (`example/README.md`) and compare it with `preview/`.
