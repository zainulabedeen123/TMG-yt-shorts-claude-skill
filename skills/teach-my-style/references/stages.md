# The six stages

Paths are relative to the project folder made by `new_project.py`. `<skill>` is this skill's folder.

```
<project>/
  CLAUDE.md          read first every session: points to the style guide and progress
  STYLE_GUIDE.md     the look and motion (grows across stages 2–4)
  SCENE_PLAN.md      this video's plan (stage 5)
  PROGRESS.md        checklist of stages and checkpoints
  REVIEW_NOTES.md    timestamped change notes (stage 6)
  footage/           raw talking-head clips
  references/        screenshots and videos of the style to copy
  assets/            logo/, photos/, music/, sfx/, fonts/
  exports/           test renders, previews, review copies, final
  work/              transcripts, cut lists, reference study, stills
  edit/              the Remotion or HyperFrames project
```

---

## Stage 1: Setup
Goal: Claude can see and play everything, and a render works. Mistakes here clutter everything after.

1. Check the files the user gave: list `footage/`, `references/`, `assets/`. Say what is missing (for example no music, no logo) and whether it matters now.
2. Make the engine project in `edit/` (see `engines.md`). Remotion: install the official Remotion skill/plugin first if Claude does not have it.
3. Transcribe every footage clip with word timings:
   `python <skill>/scripts/transcribe.py footage/<clip>.mp4 work/<clip>.words.json`
   It writes every word with start/end and a `flag` on words it is unsure about, plus `work/<clip>.transcript.txt`.
4. Render a 3 s test that shows the footage with its audio and one line of text to `exports/test_setup.mp4`.

**Checkpoint:** the footage plays, the audio plays, the test render opens. Tick Stage 1 in `PROGRESS.md`.

---

## Stage 2: Rough cut, then the style
Do not jump to "edit my video". Get the cut right first, then teach the style.

### 2a. Rough cut
1. `python <skill>/scripts/cutlist.py propose work/<clip>.words.json --out work/cutlist.json`
   It proposes cuts for long pauses, filler words and retakes (a sentence restarted or repeated, keeping the last full take). Every cut has a reason and the words around it.
2. Show the user the cut list as a table (time, what is removed, why) and the **flagged words** from the transcript. Ask them to check names and technical terms, because that is where transcripts go wrong, and to say which pauses to keep because they help the delivery.
3. Fix the transcript words they correct (edit `text` in the words JSON; keep the times). Edit `work/cutlist.json` to their decisions (`"keep": true` on cuts they reject).
4. `python <skill>/scripts/cutlist.py apply footage/<clip>.mp4 work/cutlist.json --words work/<clip>.words.json --out exports/rough_cut.mp4 --words-out work/rough.words.json`
   It renders the rough cut with short audio crossfades at every join and writes the word times **after** the cuts, so captions and animations stay in sync later.

**Checkpoint (rough cut):** the user watches it all the way through. Use `checklists.md` → Rough cut. Fix everything now.

### 2b. Style guide
1. Study the references: `python <skill>/scripts/ref_frames.py references work/refs`
   For each video it writes the cut times, average shot length, key frames at every cut and a contact sheet; for every image and frame it writes the main colours. Open the contact sheets and key frames and look at them yourself.
2. Fill `STYLE_GUIDE.md` (every section). Be concrete: font family and weight, sizes as % of frame height, hex colours, caption position and box, backgrounds and textures, how the speaker is framed, which transitions and how long, how text enters and leaves (easing, duration), animation density, pacing (average shot length), sound style. Mark anything you are guessing as `(guess)`.
3. Make sure `CLAUDE.md` says to read `STYLE_GUIDE.md` first, and record any standing instructions the user gives ("never use emojis", "brand colour #FF4F2E").

**Checkpoint (style guide):** the user reads it and corrects it.

---

## Stage 3: Style test (three stills)
A storyboard you approve before anything moves. If the style is off here, you lose minutes, not the whole edit.

Make three still frames at the final size, using **real lines** from the transcript:
1. The speaker with captions.
2. A full-screen text scene.
3. A diagram (a process, comparison or number from the script).

Save them to `work/stills/`, plus a phone-size preview of each (about 390 px wide), and tell the user to judge them on a phone. Ask for specific feedback (font, spacing, colour, texture, crop, readability). Apply the feedback prompt from `prompts.md` and redo only what changed.

**Checkpoint:** the user likes all three. Then update `STYLE_GUIDE.md` with what was decided.

---

## Stage 4: Animation test
Does the style work when it moves?

1. Build a 5–10 s sample from the rough cut with synced captions (from `work/rough.words.json`) and **one** animation in the style. Text and graphics are separate components so they can change later.
2. Render `exports/sample_v1.mp4`. The user watches it with sound. Use `checklists.md` → Animation sample.
3. Take specific feedback and make v2, v3… until they are happy. Each round is small, so it costs few tokens.

**Checkpoint (lock-in):** the user says the sample is the standard. Write its exact timings, easings, durations, caption behaviour and transition into `STYLE_GUIDE.md` under "Motion (locked from the sample)" and keep the sample file in `exports/`.

---

## Stage 5: Storyboard
Plan every scene before building anything. Fill `SCENE_PLAN.md`, one row per scene:
time range · the exact words said · speaker on screen or full-screen visual · design · animation · assets needed · sound cue.

Rules (unless the style guide says otherwise):
- Speaker on screen when they say something personal.
- Graphics for an idea, a comparison, a process or a number.
- Never change what they say to fit a design.

List any missing assets at the end. **Checkpoint:** the user approves the plan.

---

## Stage 6: Final edit
1. **Build** the full video from `SCENE_PLAN.md`, the approved style and the locked sample. Captions come from the corrected transcript (`work/rough.words.json`).
2. **Check** before rendering: missing files, text overflowing its box, captions out of sync, audio sync, placeholders left in.
3. **Render a review copy** to `exports/review_v1.mp4`.
4. **Review round(s):** the user writes notes with timestamps in `REVIEW_NOTES.md` (or tells you). Apply them, render `review_v2`, and so on. Tell the user plainly that v1 is a first draft, not the limit; most of the quality comes from these rounds.
5. **Sound design** once the visuals are locked. Ask for the emotion of the video and the kind of music. Use the user's music folder or free libraries they choose (for example the YouTube Audio Library). Place SFX on visual hits (text pops, transitions), duck the music under the voice, and finish at about −14 LUFS with peaks under −1 dBTP.
6. **Final checks** (`checklists.md` → Final export): captions, framing, readability, missing assets, placeholders, audio.
7. **Export** to `exports/<name>_final.mp4`. The project in `edit/` stays editable (Remotion Studio or the HyperFrames studio) so the user can change things by hand later.

---

## Save as a skill (do this once the user is happy)
About 70% of this process does not need repeating. Turn it into a skill:
1. Copy `<skill>/template/style-skill/SKILL.md.tmpl` to `SKILL.md` in a new folder named after the style (ask for a name, lowercase-with-dashes, for example `my-clean-white`).
   - If the user keeps style skills in a repository (for example a TMG skills repo with a `skills/` folder), put it there, following that repo's README rules.
   - Otherwise put it in `~/.claude/skills/<name>/`.
2. Fill its `SKILL.md` from the approved `STYLE_GUIDE.md`, copy the style guide, the locked sample settings, the scene-plan rules and any reusable components (caption component, transitions, diagram templates) into it. Do not copy other creators' reference videos into a shared repo; describe them in words and numbers.
3. From then on, a new video is: drop footage in → Stage 1 → 2a (cut) → 5 (storyboard) → 6 (build), using the saved style.
