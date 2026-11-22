# Electric Blue: editing guidelines

Read this before planning a video. The look is described frame by frame in `STYLE_NOTES_reference.md`; the full worked example is `tools/build_example.py` (55.2 s), and its result is `../preview/preview.mp4`.

## 1. Pipeline
1. `python tools/prep.py "<footage>"`: encodes `assets/footage.mp4`, writes word timings to `assets/words.json`, crops `assets/img/avatar.jpg`, and cuts the presenter out to `assets/cutout.webm` (slow, about 1 frame per second: run it in the background).
2. `python tools/stage.py`: grades the footage into the black spotlight stage (`assets/stage.mp4`) and writes the voice to `assets/voice/voice.wav`. Look at `../stage_check.jpg`: the room must be near-black, and the presenter, the seat and the floor under them softly lit. Move the light with `--cx`, `--body-y` and `--pool-y` if the presenter is off-centre.
   - If the voice has been cleaned or processed separately, overwrite `assets/voice/voice.wav` with that file. It must be exactly the same length and timing as the footage.
3. Plan the beats (section 3) from `words.json`. Collect real material (screenshots, articles, logos, photos) into `assets/img/`.
4. Rewrite `tools/build.py` (BEATS, FX + SFX, CAMERA), then `python tools/build.py .`
5. `python tools/music.py assets/music/bed.wav <DUR> --drops <0.13 s windows ending on each cut> [--soft a-b:0.6]`
6. `npx hyperframes check --json`, then snapshot every beat (section 7) and fix.
7. `npx hyperframes render --fps 60 --quality delivery --skill hyperframes -o ../render_60.mp4` (in the background, about 5 min per minute of video).
8. `python tools/post_fx.py ../render_60.mp4 ../fx.mp4 --zoom <world and end-card cut times>`. Keep the default opening flash: it is the style's cyan negative open.
9. `python tools/finish.py ../fx.mp4 "../<title>.mp4"` gives −14 LUFS with one gain, so the mix balance is unchanged.

## 2. What the footage must be
A seated, centred, full-body presenter (head near y 580, feet near y 1370 in 1080×1920), shot on any plain room: the stage grade turns it black. Their seat stays visible through the grade, so they never float. The cutout only covers the person; the seat and floor come from the graded plate.

## 3. Beat catalogue
Every line of the script is one of these. A video alternates stage beats with worlds and ends on an end card.

| Beat | Layers | Use for |
|---|---|---|
| **Panel hook** | room: `stage_props` + `stage_js` (glass panel, two crosses, two capsules, dots), pixel row, `lead` words, `sel` box, `scrib_svg` ring, `glow` hero; front: `outl` word | The opening line, the list of rules. At most twice per video. |
| **Stage line** | room: `pixels(TOPPX)`, `brk` brackets, `lead` + `glow` hero (often swapped two or three times); front: phone cards / `card` UI, `swoosh_svg`, `outl` word | Most lines. One glow hero per phrase, the lead says the words before it. |
| **World** | one full-frame scene (z 46): `.world` with a real image or screenshot, `.shade`, `sel` box lead, `cond` hero (or a counter), a phone card, `.src` source line | Any fact with a real source: an article, a report, a profile, a product. Cut in with a flash and a zoom blur. |
| **End card** | one full-frame scene (z 46): `.endbg` (black + dot grid), `brk`, small `lead`, `glow` hero; or stacked `sel` boxes for options | A punchline ("Not evil") and the closing call to action. |

## 4. Layout numbers (room coordinates, camera M)
- Lead words: `lead(id, 214–232, text)`, 52 px. Selection box: y 228–300, height 58–74, text 34–46 px, width at most 760 (they grow with the camera zoom).
- Glow hero: y 316–366, 130–200 px. Keep it under about 820 px wide: 7 letters at 196 px, 9 at 160 px, 11 at 130 px.
- Condensed hero (worlds): y 270–360, 260–420 px.
- Glass panel: `(300, 640, 480, 740)`, from the shoulders to the floor.
- Front cards and phones: right side x 640–1040, y 640–1300. Outline words: y 1280–1300, 96–150 px, across the knees.
- Source lines: `.src` at y 1640–1820, at least 28 px.

## 5. Timing
- Lead words start on their first spoken word; `words()` steps 0.12–0.2 s per word.
- Glow heroes start 0.05–0.2 s before their word; `build()` steps 0.04–0.06 s per letter.
- Selection boxes start on the first word they contain; type speed 28–36 characters per second.
- Every element leaves with `out()` 0.1–0.2 s before the next beat or the cut.
- Worlds start exactly on the cut: add the cut time to `build_fx(flashes=[...])` and to `post_fx.py --zoom`.

## 6. Camera
`M` (1.2 about the head) is home. Drift slowly to about 1.28 over a beat, `punch()` on a hero hit, `C` (1.38) for an intimate line. Every room scene moves with the camera, so text behind the head stays locked to the stage.

## 7. Checks (look at every snapshot)
- The face is never covered: everything behind the head goes in a room scene, and front cards stay right of the body.
- Nothing is cut off at the frame edge after the camera zoom (long selection boxes, wide heroes).
- Worlds: the hero sits on the dark top of `.shade`, not on body text.
- Text is at least 28 px (the check flags it). Long lines stay on screen about 0.5 s + 0.3 s per word.

## 8. Known traps (all hit while building the example)
- **A `fromTo` placed later in a timeline shows its "from" state from 0 s.** Never use `fromTo` for something that must be invisible until its cue (flashes, stamps). Use `tl.set(...)` at the cue, then `tl.to(...)`, with CSS `opacity: 0` on the element.
- **Counters replace the text,** so letter gradients vanish and the number turns black. Put the gradient on the counter element itself (`background-clip: text`; see the "341" in the example).
- **A plain space between letter spans collapses.** The engine uses a non-breaking space; keep it.
- **Don't put a text stroke on glow letters.** Each span's outline draws over its neighbour and shows seams.
- **Multi-part markup strings:** when a scene's markup is built from several pieces, every piece that contains `{...}` must be an f-string, or the code prints on screen.
- **`npx hyperframes check` or `lint` can occasionally crash with "out of memory" in Node.** It's transient: run it again.

## 9. Sound
Voice on its own track at volume 1 (−16 LUFS works well). Music bed at 0.22, with drop-outs before each cut. SFX: `glitch-3` on the first frame and world cuts, `whoosh-short` on scene changes, `pop` on cards and boxes, `typing` under selection boxes, `impact-bass-1` on big hero hits, `click` on a cursor click.
