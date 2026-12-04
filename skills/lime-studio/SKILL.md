---
name: lime-studio
description: Turn a talking-head recording (or a voiceover) + script into a vertical Short/Reel (9:16) in the TMG "Lime Studio" style. A presenter sits full body on a seamless light-grey studio background, with two-font kinetic captions above the head: small serif-italic lead-in words typed on the voice, then one huge heavy grotesk keyword per phrase that slams in from blur on its stressed syllable. Concrete ideas cut to full-screen dark UI worlds (a green "live inbox" world for growth/yes, a blurred crimson world for pain/danger) where believable app interfaces act out the sentence with moving numbers (counters, timers, rings, invoices, chats). Lime means good and crimson means bad. Transitions are rack-focus, pixel-block wipes and white flashes. The music bed sits about 20 dB under the voice, with a sub thump on every keyword and UI blips and whooshes. Use it when the user says "lime studio", "the studio UI style", "the freelancer client reel style", "style 9", or asks for a talking head with serif + bold keyword captions and dark app-interface cutaways.
---

# Lime Studio

Everything this style needs is in this skill's folder (the folder this SKILL.md is in). Below it is written `<skill>`.

## What's in the folder
- `template/EDITING_GUIDELINES.md`: **the rulebook. Read it first, every time.** It covers captions, scenes, worlds, transitions, the SFX map, the mix and the look checks.
- `template/STYLE_NOTES_reference.md`: the measured reference: a beat-by-beat table, colours, motion timings and the sound analysis. Read it before planning a first video.

- `template/tools/`: **the engine** (no Node needed: Python + Playwright driving the installed Google Chrome, piped to ffmpeg).
  - `lime.js` + `lime.css` + `index.html`: a deterministic, frame-exact motion engine. Every visual is a function of time; `L.seek(t)` draws frame t. It gives you animated nodes (`A`, `fly`, `pop`, `smash`), scenes in the `green` / `crimson` / `th` (talking head) worlds, talking-head frame sequences with jump-cut framing, transitions (`rack`, `pull`, `flash`, `blocks`, `drain`), the two-font captions and an icon set.
  - `assemble.py`: builds the voice track and timeline from talking-head clips + voiceover units (pause squeeze, −16 LUFS per segment).
  - `build_captions.py`: phrases file (`[Keyword]`, `~skip`, `+shown-not-said`) + word-timed transcript → `captions.js`.
  - `render.py`: stills (`--stills 2.2,7.8 --outdir stills`) or the full render.
  - `audio.py`: synthesised high-energy bed (G minor, 126 BPM, sidechained) + the SFX map from the caption keyword times and scene events, mixed and mastered to −14 LUFS; writes voice / music / sfx stems.
  - `vibezcut_project.py` (+ `vc_mcp.py`): builds a VibezCut `.fcproj` with the graphics on V1, Voice / Music / SFX on A1–A3 and section markers.
- `template/assets/fonts/`: Inter and Instrument Serif Italic, with their OFL licences.
- `example/`: the first build ("Your bank account could be emptied overnight", 55 s): `bank.js` (every scene), `phrases.txt`, `units.json` and a README with the real sources it cites.
- `preview/`: poster, strip, GIF, the full preview MP4 and a contact sheet.

The person asking is often an editor, not a developer: run every command for them, keep replies short, and never ask them to use a terminal.

## Steps
1. **Inputs.** You need:
   - a talking-head recording, ideally on a plain background so it can be matted (the presenter is a cut-out on a synthetic grey studio), or a **voiceover only** (see "Voiceover only" below);
   - the script;
   - optional real assets: logos, screenshots, a photo or clip for the crimson world's background.
2. **Transcribe and cut.** Use word-level timings. Splice the best take of each line and remove retakes and fillers. Leave no gap over 0.35 s. Re-transcribe the cut so every word has an exact onset.
3. **Plan, and show the user the beat table before building.** Following `EDITING_GUIDELINES.md` §3, split the script into phrases and pick each phrase's keyword (the stressed word). Mark each phrase STUDIO or WORLD, and pick green or crimson for each world. Write the beat table: time, voice, lead-in / **KEYWORD** / trailing, scene, framing, what the UI does, which number moves, SFX.
4. **Build.**
   - Use the engine in `template/tools/`: copy `index.html`, `lime.js`, `lime.css` into a project `engine/` folder, link `fonts/`, talking-head `frames/` (JPG sequences at 30 fps, 1080×1920) and `src/` (source screenshots) beside them, and write one scene file like `example/bank.js`. HyperFrames or Remotion also work if Node is available. Fonts: Instrument Serif Italic + Inter Black (both OFL).
   - When the story cites news, show the **real source**: a screenshot of the article in a browser card (highlighter sweep on the quoted line) plus a lime `SOURCE` tag with outlet, date and who they quote. Mark unproven claims with a crimson `UNVERIFIED` stamp.
   - Make the captions word-synced from the transcript, never from the script.
   - Build each world as a real HTML/React interface with live counters.
5. **Sound.**
   - Bring the voice to −14 LUFS with a dry, bright chain.
   - Lay a minor-key bed ≈ 20 dB under the voice that stops at the hard end.
   - Add the SFX map from §7: a sub thump on every keyword, whooshes on world swaps, blips on chips and ticks under counters.
6. **Check.** Make a contact sheet (one frame every 0.5 s) and read it against §8 of the guidelines. Check the keyword timing frame by frame. Render, then measure loudness (−14 LUFS, ≤ −1 dBTP).

## Voiceover only (no presenter footage)
The style still works, with one change:
- the studio scenes use **either** a still or AI-generated presenter cut-out on the grey studio (ask the user which they prefer, and never invent a real person's likeness), **or** an empty studio where the caption block moves to the vertical centre and a single hero card or object replaces the presenter;
- worlds carry a larger share of the video (about 60 %).

## Talking-head variant (first build)
Talking-head clips that are not matted (a presenter in their own room) are used as full-frame **TH scenes** instead of the grey studio: 1080×1920 crop, a slow push-in, one jump-cut punch per phrase, a top shade so the captions read, and cards over the chest. TH phrases put the caption block at `top: 64`.

## Music energy
The reference bed is ≈ 20 dB under the voice. For high-energy versions `audio.py` puts it ≈ 10 LU under, with extra ducking under speech, drops on world entries and risers into the flashes.

## Status
- Analysis and rulebook: done, from a 27 s reference reel (not stored, described in numbers).
- Engine, worked example and preview: done, from the first build (Dec 2026).
