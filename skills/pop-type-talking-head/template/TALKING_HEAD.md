# Pop Type Talking Head: rulebook

This style is Pop Type (read `EDITING_GUIDELINES.md` for the word rules, recipes and transitions) with the presenter's real face woven through it. The face keeps changing shape to make room for the graphics:
- a framed card;
- a split card;
- a small circle;
- hidden.

B-roll cards appear whenever the voice talks about a place, an event or people.

## 1. Pipeline

| Step | Command (from the project folder) | Output |
|---|---|---|
| Cut | write `cut.json`, then `python tools/cut_face.py cut.json` | `assets/face/th_reel.mp4` (60 fps), `voice_raw.wav`, `edl.json`. Prints VLEN. |
| Voice | `python tools/measure_voice.py assets/face/voice_raw.wav` → tell the user what's wrong → `python tools/voice.py assets/face/voice_raw.wav [--eq ...]` | `assets/voice/voice_proc.wav` (about −17 LUFS) |
| Words | `python tools/prep.py assets/voice/voice_proc.wav` | `assets/voice/voice.wav`, `assets/words.json`, sound kit |
| Build | rewrite `tools/build.py`, then `python tools/build.py .` | `index.html` + `compositions/` |
| Music | `python tools/music.py assets/music/bed.wav <DUR> --cuts <printed> --swell <big moments> --end <last line>` | the bed |
| Check | `npx hyperframes check --json` (zero errors); snapshots of every layout change | |
| Render | `npx hyperframes render --fps 60 --quality delivery -o ../render.mp4` (background; don't touch the project) | |
| Finish | `python tools/finish.py ../render.mp4 "../<name>.mp4"` | −14 LUFS, −1 dBTP |

The footage is a 1920×1080 landscape talking head, ideally 60 fps. The output is 9:16 only.

## 2. Face layouts (`FC.F(t, mode, d)`)

| Mode | What it is | Use it for |
|---|---|---|
| `full` | Framed card 1000×1400 at 1.3×. Head, shoulders and mic are visible, with a thin white edge, on a blurred, darkened copy of the face (`FC.bg`). | The hook, direct-to-camera lines and the call to action. Words sit over the chest via `FC.overlay(...)` (`LOW_TOP` with a scrim). |
| `full2` | The end point of the slow push-in (`FC.push(0, 2.2)`). | The opening seconds. |
| `punch` | A hard 1.6× punch-in inside the same frame. Use `d=0`, or `d=0.22` with `expo.out`. | A short emotional hit ("for two weeks", "nowhere near ready"). |
| `split` | The bottom card, 1000×810 at y 940. | Any Pop Type interface beat on top. Re-anchor the scene with `FC.top(scene, FC.SPLIT_TOP + n)`. |
| `circle` | A 420 px circle low in the frame with a glowing white ring. | Under a B-roll card or a light graphic. |
| `hide_c` / `hide_s` | The circle shrinks to a point, or the card slides out the bottom. | Full-screen B-roll, or the end card. |

**Rules**
- Change the layout once per sentence or beat. Morphs take 0.4–0.5 s with `power3.inOut` and a swish.
- Show the matching ring once the morph has landed (`FC.ring("full"|"card"|"circ", t0, t1)`), and hide it 0.1 s before the next change.
- **Never go edge-to-edge full screen.** A crop of a landscape shot at 1.85–2.25× is too zoomed in: the user rejected it. Use the framed card at about 1.3×, with the blurred background (`FC.bg(a, b)`) fading in 0.15 s before the morph and out after.
- If the face isn't centred in the source, pass `FC.setup(VLEN, face_x=..., face_y=...)`: the position of the point between the eyes in the 1920×1080 frame.
- Layers (z-index), bottom to top:
  - opaque scenes: 10+
  - B-roll: 60
  - face: 100
  - rings: 101
  - overlays: 200+
  - POV box: 260

  A scene with a world (white, navy…) hides everything under it except the face, which always sits above the scenes. To put a graphic on top of the face, use `FC.overlay` (transparent world `none` or `low`).

## 3. B-roll (`FC.broll(id, src, t0, t1, ...)`)
- Use B-roll whenever the voice names a place, an event, people or a scene: London, the venue, an audience, a workshop, a late-night coder. Use real footage of the place when it exists, otherwise good stock.
- The default card is 1000×940 at y 170, above a face circle. Words go over the card's dark bottom gradient with `FC.overlay(..., y=FC.CARD_TOP, world="none")`, and an opaque `FC.base(...)` world goes behind them.
- Ken Burns `kb=(1.0, 1.1)`. It enters with a blur-zoom and a whoosh, and leaves with a blur.
- Use `leave=0` when the next card or scene covers it at once (chained cards).
- Low-res photos (under about 1000 px wide) get a smaller box so they stay sharp. Keep logos on a white pill.
- To hide the face for a whole sentence, use `hide_c` with B-roll only. This is also where you can splice a better take (see §5).

## 4. POV box (`FC.pov(html)`)
- An Instagram "Classic" white box with black Inter text, on the top edge of the opening framed card, from 0.12 s to about 3.9 s, with a bubble pop.
- Keep it to two short lines that **set up** the story, written by you. Never repeat what the voice is saying (the captions already do that).
- It must use the reel's font (`InterV`). Without it the box falls back to a serif. `face.py` already sets this.

## 5. The cut (`cut.json`, `tools/cut_face.py`)
- **Items:**
  - `say` pieces: source seconds.
  - `gap`: the recording's own pause if it's quiet, otherwise a held frame + room tone.
  - `gap` + `"hold": "next"`: the picture holds the next take's first frame.
  - `freeze`.
- **Cut points:** in silence. Check the 10 ms envelope (−55 dBFS or lower), never inside a word.
- **No slivers:** never leave a sliver of a different pose between two cuts. In the example, a 0.35 s pause from the old take, followed by the new take, flashed mid-morph. The fix is `"hold": "next"`: one cut, hidden in the morph, and the motion restarts with the voice.
- **Better takes:** if a word is swallowed in the chosen take, look for another take of it.
  - Search the transcript chunks and compare the word's confidence and duration. In the example, "lonely" was 0.34 s with confidence 0.96 in the chosen take, and 0.70 s with confidence 1.0 in an earlier one.
  - Splice from the last silence before the phrase, but only where the face is hidden or moving.
  - Keep the total length: take the extra time from the pause before it. Then update `assets/words.json` for the moved words.
- **Sync:** the reel's audio and the face video come from the same EDL, so lip-sync is exact. Don't re-time one without the other.

## 6. Voice (`tools/voice.py`)
- **Measure first.** Report loudness, noise floor, rumble, body, mud, presence, sibilance and air, and say what's wrong before processing.
- **No denoise and no gate** unless the user asks: they make the voice robotic. A clean mic sits about 28 dB above its floor.
- **Chain:**
  - pre-gain (speech to about −19 dBFS);
  - low cut at 70 Hz;
  - warmth +1.2 at 130 Hz;
  - mud cut −3.5 at 300 Hz;
  - wide presence lift +3.5 at 2.6 kHz;
  - sparkle +0.8 at 5 kHz;
  - air shelf +2.5 above 10 kHz;
  - compression 2.5:1, 15 ms attack;
  - a light de-esser;
  - a limiter at 0.89.

  Set the amounts from the measurement (`--eq mud=-4.5,presence=4`).
- **Mix:** `P.build(music_vol=0.08)` puts the bed about 15–16 dB under the voice. The user asked for "voice louder than music", and 0.22 was far too loud.
- **Final level:** −14 LUFS via `finish.py`.

## 7. Checks before render
- `npx hyperframes check --json`: zero errors.
  - The only expected warning is the POV box touching the YouTube Shorts top margin.
  - Never set a CSS `transform` on `#facebg` or the rings, because GSAP owns their transform.
- **Snapshots:**
  - the middle of each scene;
  - 0.15 s after every layout morph;
  - each B-roll entry;
  - the POV box;
  - the end card.
- **Splices and holds:** look at every one at 60 fps (`ffmpeg -ss <t-0.3> -t 0.8 ... -vf "scale=150:-1,tile=12x4"`). No pose may appear for fewer than about 6 frames.
- **Captions:** words must stay inside the frame (`maxw 800`). Over the chest they sit at stage y 478/590, with `LOW_TOP` 740 to clear the bottom safe zone.
