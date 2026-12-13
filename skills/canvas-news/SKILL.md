---
name: canvas-news
description: Turn a talking-head recording + script into a day-to-day AI-news Short/Reel (9:16) in the TMG "Canvas News" style. The video looks edited live on a design-tool canvas. Warm paper has a drafting grid, ruler numbers and compass arcs. The presenter sits in a framed card at the bottom with blue editor selection handles, the head breaking out of the top of the card. Above it the news plays in selection panels that a cursor drags out to size. They hold screenshots and screen recordings of the tool or repo, a Safari window with scrolling and tab pile-ups, a dark app card that types a URL, clicks a blue button and lights up result cards, a list/plan card with a split bar, a counting number with a "Copied/Applied" button, and a shots grid. A text-selection-highlight headline opens it. Captions build word by word under the panel, each word settling from grey blur to ink, with one accent-blue keyword and the odd blue brush-script word. Demo sentences hard-cut to a dark blurred-room world, the sign-off to a full-frame close-up, and the end is a navy CTA card with a node graph, an orange highlight bar, a product card, a cursor click and confetti. The body is voice-only with soft UI clicks; the music starts only on the end card. Use it when the user says "canvas news", "the AI news style", "the daily news style", "the reverse engineer style", "the design canvas style", "style 10", or gives talking-head footage for an AI news update and asks for this template.
---

# Canvas News

Everything this style needs is in this skill's folder (the folder this SKILL.md is in). Use its absolute path in commands; below it is written `<skill>`.

## What's in the folder
- `template/EDITING_GUIDELINES.md`: **read it first, every time.** It covers:
  - the pipeline;
  - the worlds and layout numbers;
  - the caption rules;
  - the beat catalogue and sound;
  - the look checks and the traps already hit.
- `template/STYLE_NOTES_reference.md`: the frame-by-frame analysis of the reel the style came from.
- `template/tools/`:
  - `prep.py`: video → face, voice, words, dark plate, cut-out, sound kit.
  - `cn.py`: the engine (canvas, face card, panels, captions, worlds).
  - `beats.py`: the panel recipes and the end card.
  - `build.py`: the starter; rewrite it per video.
  - `build_example.py`: the worked example; don't edit it.
  - `music.py` (the end-card groove), `sfx_make.py`, `finish.py`.
  - `cut_face.py`, `voice.py`, `measure_voice.py`: cutting a raw recording and the optional studio voice chain.
- `template/assets/`: the Inter Tight and Caveat Brush fonts (OFL), the corner icons and the synthesised sound kit.
- `preview/`: the finished worked example (`preview.mp4`), poster, strip and contact sheet. Look at them before planning.
- `example/`: the worked example's media and the exact commands (`example/README.md`).
- `scripts/`: `check_setup.py` and `new_project.py`.

It is a HyperFrames project, so also load `/hyperframes` for the contract.

The person asking is often an editor, not a developer: run every command for them, keep replies short, and never ask them to use a terminal.

## Steps
1. **Check the computer (first use).** Run `python "<skill>/scripts/check_setup.py"`, install what's missing, and run it again.
2. **Set up.** Run `python "<skill>/scripts/new_project.py" "<project folder>"`. The default folder is `edit` next to the footage.
3. **Prep.** From the project folder, run `python tools/prep.py "<talking head.mp4>"` in the background (the cut-out is slow).
   - If the footage is a raw recording with retakes, cut it first with `tools/cut_face.py`.
   - Read the eye point from `assets/face/probe.jpg`.
   - No denoise and no gate unless asked.
4. **Gather the real material.** Get screenshots or recordings of the tool, repo, page or post the news is about, plus logos and B-roll. Put them in `assets/img` and `assets/broll`.
   - Ask the user for them if they weren't given. A captured page (`npx hyperframes capture <url>`) or a screenshot is better than a built mock-up.
5. **Plan.** One world and one beat per sentence: canvas and dark alternate, the hook gets a title stack, the sign-off is a close-up, and the end card is navy.
   - Pick one accent keyword per sentence and 2–4 script words.
   - For a first video, show the user a short beat table first.
6. **Build.** Rewrite the SCENES section of `tools/build.py` using the user's exact wording (`fix=` for misheard words), then run:
   - `python tools/build.py .`
   - `python tools/music.py assets/music/end.wav <length>`
7. **Check and look.**
   - Run `npx hyperframes check --json`; it must report zero errors.
   - Snapshot every scene, every click and the end card, and read the frames against the guidelines' look checks.
8. **Render and finish.**
   - Run `npx hyperframes render --fps 30 --quality delivery -o ../render.mp4` in the background.
   - Run `python tools/finish.py ../render.mp4 "../<name>.mp4"`.
   - Make a 2 fps contact sheet and review it.
9. **Hand off.** Give the user:
   - the file path, length and loudness;
   - a short beat table;
   - every panel that is a built mock-up rather than a real screenshot;
   - the placeholder music;
   - what was not checked (always: nobody has listened yet).

## Remember
- News is about real things: show the real repo, page, post or product wherever you can. Numbers on screen come from the script or a source you checked.
- The body has no music. Don't add a bed under the voice: that changes the style.
- Hard cuts only, on the sentence's first word. No whooshes, no whip transitions.
- This style is its own look; don't mix in other TMG styles.
- If unsure the setup works, rebuild the worked example first (`example/README.md`) and compare it with `preview/`.
