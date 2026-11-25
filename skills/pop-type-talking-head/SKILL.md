---
name: pop-type-talking-head
description: Turn a talking-head recording + script into a vertical Reel/Short (9:16) in the TMG "Pop Type Talking Head" style. It is Pop Type's kinetic words and Apple-style interface beats woven around the presenter's real face. The face morphs between a framed card on a blurred background, a split card under graphics, a small glowing circle under B-roll cards, and hidden. B-roll cards (places, events, people) blur in with Ken Burns. An Instagram-style POV text box opens the video. Words pop over the chest, then the reel ends on a glowing end card. It includes the cut from the raw recording (best takes spliced, one clean cut per change) and a natural studio voice chain (no denoise) with the music well under the voice, finished at -14 LUFS. Use it when the user says "pop type talking head", "the talking head pop style", "the Bluehost reel style", "style 7", or gives talking-head footage and asks for Pop Type with their face and B-roll.
---

# Pop Type Talking Head

Everything this style needs is in this skill's folder (the folder this SKILL.md is in). Use its absolute path in commands; below it is written `<skill>`.

## What's in the folder
- `template/TALKING_HEAD.md`: **read it first, every time.** It covers:
  - the pipeline;
  - the face layouts and when to use each;
  - B-roll, the POV box and the cut (takes, splices, holds);
  - the voice chain and mix;
  - the checks, including the traps already hit.
- `template/EDITING_GUIDELINES.md`: the Pop Type rulebook (word rules, recipes, transitions, sound). `template/STYLE_NOTES_reference.md`: Pop Type's reference timings.
- `template/tools/`:
  - `cut_face.py`: `cut.json` → face video (60 fps) + raw voice, frame-exact.
  - `measure_voice.py`, `voice.py`: measure, then the natural studio chain.
  - `prep.py`: voice → `words.json` + sound kit.
  - `pop.py`, `beats.py`: the Pop Type engine and recipes.
  - `face.py`: the talking-head layer (layouts, rings, blurred background, B-roll cards, overlays, POV box, injection).
  - `build.py`: the starter; rewrite it per video.
  - `build_example.py`: the worked example; don't edit it.
  - `music.py`, `finish.py`, `sfx_make.py`, `gallery.py`.
- `template/assets/`: the Inter font (OFL), 82 Fluent 3D emoji (MIT), and the synthesised sound kit.
- `preview/`: the finished worked example (`preview.mp4`), poster, strip and contact sheet. Look at them before planning.
- `example/`: the worked example's face video, voice, words, B-roll, images and `cut.json`, plus the exact commands (`example/README.md`).
- `scripts/`: `check_setup.py` and `new_project.py`.

It is a HyperFrames project, so also load `/hyperframes` for the contract.

The person asking is often an editor, not a developer: run every command for them, keep replies short, and never ask them to use a terminal.

## Steps
1. **Check the computer (first use).** Run `python "<skill>/scripts/check_setup.py"`, install what's missing, and run it again.
2. **Set up.** Run `python "<skill>/scripts/new_project.py" "<project folder>"`. The default folder is `reel/edit` next to the footage.
3. **Transcribe and pick the cut.**
   - Transcribe the recording with word timings.
   - Choose the reel's sentences (45–60 s), using the best take of each line. Check that weak words aren't swallowed, and splice a better take where needed.
   - Write `cut.json` and run `python tools/cut_face.py cut.json`. It prints VLEN.
4. **Voice.**
   - Run `python tools/measure_voice.py assets/face/voice_raw.wav` and tell the user what's wrong.
   - Run `python tools/voice.py assets/face/voice_raw.wav [--eq ...]`, then `python tools/prep.py assets/voice/voice_proc.wav`. It prints every word with its index.
   - No denoise and no gate unless asked.
5. **Plan.** One layout + one world or recipe per sentence:
   - B-roll + circle when the voice names a place, event or people;
   - split + interface beat for lists, numbers, dates and chats;
   - framed card + words over the chest for direct-to-camera lines;
   - a punch for one-line hits.

   Write a POV line that sets up the story. For a first video, show the user a short beat table first.
6. **Build.**
   - Rewrite the three sections of `tools/build.py` (POV, face/B-roll timeline, scenes) using the user's exact wording through `say()`.
   - Run `python tools/build.py .`
   - Make the bed: `python tools/music.py assets/music/bed.wav <DUR> --cuts <printed cuts> --swell <big moments> --end <last line>`.
7. **Check and look.**
   - Run `npx hyperframes check --json`; it must report zero errors.
   - Snapshot every layout change, B-roll entry, the POV box and the end card.
   - Look at every splice and hold at 60 fps (TALKING_HEAD.md §7).
8. **Render and finish.**
   - Render with `npx hyperframes render --fps 60 --quality delivery -o ../render.mp4`. Run it in the background and don't touch the project while it renders.
   - Run `python tools/finish.py ../render.mp4 "../<name>.mp4"`.
   - Make a 1 fps contact sheet of the final file and review it.
9. **Hand off.** Give:
   - the file path, length and loudness;
   - the beat table;
   - which takes were spliced;
   - the placeholders (the synthesised music, the stock B-roll, the emoji set);
   - what wasn't checked (nobody has listened).

   Remind the user to watch it with sound. Offer the Instagram caption and the YouTube title and description.

## Remember
- The voice drives everything. A word appears 0.08 s before it is spoken. The face video and the voice come from one EDL, so never shift one alone.
- Never go edge-to-edge full screen. Use the framed card at about 1.3× on the blurred background.
- One visible cut per change. Never leave a short sliver of another pose: hold the next frame instead.
- Words always stay inside the frame. Captions over the chest sit on the scrim, and words over B-roll sit on the card's gradient.
- Keep the voice clearly over the music (music_vol about 0.08), and finish at −14 LUFS.
