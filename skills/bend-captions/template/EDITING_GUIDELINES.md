# Bend Captions: editing guidelines

**Read this every time before you caption a video in this style.** STYLE_NOTES_reference.md has the numbers measured from the reference. This file covers how to make a new video with them.

## 1. What the style is
A caption style for talking-head videos, either **Shorts (9:16)** or **long-form (16:9)**; other sizes work with `--size`.
- One phrase is on screen at a time, built word by word on the voice.
- Each phrase has small white lead words and **one big hero word**. About two heroes in three are glossy "glass blue" with a 3D edge; the rest are big white words with a bevel.
- Phrases wrap around the head and sit **behind** the person, with the presenter cut out and laid over them.
- Words slide in out of a sideways motion-blur smear and leave with a quick blur-fade.
- Cuts are hard. Every shot pushes in slowly, and captions clear just before each cut.
- Optional cards ("me:" note, comment bubbles, a Claude prompt card) sit in front.
- Sound is a soft click per word, a sub hit per cut, a pop per card and a quiet pad bed.

It is a captions layer. It does not add B-roll or motion-graphics beats. When the user wants a full edit in another style with these captions, use this engine for the captions layer only.

## 2. Pipeline
Run every command yourself, from the project folder.
1. `python <skill>/scripts/check_setup.py`
2. `python <skill>/scripts/new_project.py "<project>"`, adding `--example` for the worked example.
3. `python tools/prep.py "<video.mp4>"` with these options as needed:
   - `--fmt short|long` forces 9:16 or 16:9. By default it follows the source.
   - `--size WxH` sets a custom size (for example 1080x1350 for 4:5).
   - `--focus-x 0..1` moves the crop when the person is off-centre.
   - `--cuts 9.68,16.1` adds known cuts. Scene detection finds the rest, and cuts within 0.3 s of a given cut are dropped.
   - `--no-cutout` skips the matte, so every word is drawn in front. Use it only for a quick draft.

   prep prints **every word with its index**. Read the list and fix transcription mistakes in `assets/words.json`, in the `w` field only, never the times. Product names are the usual misses (e.g. "Claude", "GPT-6.2").
   Open each `assets/face/shot_N.jpg` and check that the head box is on the head. If it is wrong, set it in build.py: `B.head(i, cx, top, w)`.
4. Write `tools/build.py` (see §4), then run `python tools/build.py`. It prints the plan table, with one row per phrase.
5. Run `npx hyperframes check`. It must report 0 errors.
6. Snapshot and read the frames yourself (§7): `npx hyperframes snapshot --at <times> --no-end -o snaps`.
7. Render in the background: `npx hyperframes render --fps 30 --quality delivery -o ../render.mp4`.
8. Finish: `python tools/finish.py ../render.mp4 "../<name>.mp4"`, which brings the file to −14 LUFS with a −1 dBTP true peak.

prep makes the music bed and the sound kit if they are missing. For a video longer than 2 minutes, run `python tools/music.py assets/music/bed.wav <seconds>` again with the real length.

## 3. The engine (tools/bc.py)
```python
B.setup(".")                                  # reads assets/project.json + assets/words.json
B.head(i, cx, top, w)                         # fix the head box of shot i (frame px)
B.push(i, 1.00, 1.05)                         # push-in of shot i (start -> end scale)
B.group(i0, i1, layout=, hero=, blue=, side=, at=, size=, rot=, layer=, fix=, caps=, hero2=, hero2_blue=)
B.auto(keys=[...], blue_every=(1,1,0), max_words=4, layouts=None)
B.card("me" | "comments" | "prompt", t0, t1, text=, title=, x=, y=, items=[(name, text)], scale=)
B.sfx("whoosh", t, vol)                       # any extra sound from assets/sfx
B.build(music="assets/music/bed.wav", music_db=-20, clicks=True, click_vol=0.22, sub_vol=0.75, card_vol=0.35)
```
- `group()` takes word indices, inclusive at both ends. A hand-planned phrase replaces whatever `auto()` planned for the same words, so call `group()` first and `auto()` after it for the rest.
- The `group()` options:
  - `hero`: the index of the big word.
  - `hero2`: a second big word, in stack layouts only ("after / **effects**", "**frame** by **frame.**").
  - `blue`: whether the hero is glass blue. `hero2_blue` sets the same for hero2.
  - `side`: "left" or "right", for stack, bend and lines.
  - `at=(x, y)`: forces the phrase centre, in frame pixels.
  - `size`: scales the whole phrase, for example 0.85 to fit or 1.15 to shout.
  - `rot`: the bend angle in degrees. Negative slopes up to the right and positive slopes down (the reference uses −24 to −28 and +22).
  - `layer`: "behind" or "front". It is chosen automatically unless you set it.
  - `fix`: replacement text for the hero. `caps=True` makes it a capitalised mega word ("TEXT").
- `auto()` chunks the text into phrases, breaking at punctuation, at pauses over 0.28 s and at cuts, with at most 4 words each. It picks the hero: a `keys` word first, otherwise the longest content word. The first phrase gets `scatter`, then layouts cycle stack, top, stack, bend, stack, arch, lines, stack, top, bend.
- Placement is mask-aware. Each phrase is tried at several positions and scales around the head, and the one that overlaps the person least and keeps off the face wins. A phrase that still overlaps the body by 35% or more moves in front.
- Safe areas: for Shorts, 10% top, 20% bottom and 5% sides; for long-form, 6%, 10% and 4%. Nothing is placed outside them.

## 4. Planning the phrases
Start with `B.auto(keys=[...])` alone, read the plan table, then override with `group()`.
- **keys** are the words that must be blue heroes: the product, the brand, the number, and the word the sentence is about. Put 4 to 8 per minute.
- **The opener is `scatter`**, with the hero on the subject word ("This **text** effect is"). Use it once.
- **`top`** places the hero over the head, behind the hair. Use it for a short phrase ending on a strong noun ("all over **reels**", "the right **skill.**"). It needs room above the head; if the head is near the top of the frame, the engine falls back to stack.
- **`arch`** is used once per video, at most twice per minute, on the line that names the trick or the promise. It reads best with 4 to 6 short words.
- **`bend`** suits a 3 to 4 word action line ("we already **built** it."). Alternate up and down slopes.
- **`lines`** is for a calm explanatory line with no single hero, in mid white.
- **`stack`** is the default: everything else.
- **Rhythm:** a new phrase every 1 to 1.5 s and 2 to 5 words per phrase. A white hero roughly every third phrase keeps the blue special.
- **Case is automatic.** Only the first word of a sentence keeps its capital, and everything else is lowercase, proper nouns included. Do not "fix" this, because it is the look. To show something in capitals, use `fix="TEXT", caps=True` for one word in the whole video.
- **Long-form (16:9):** captions sit to the side of the head, so `stack` and `top` do most of the work. Keep `arch` and `scatter` for the hook and one key line. Phrases can run longer on a wide frame: pass `max_words=5` to `auto()`.

## 5. Cards
Cards are optional and always sit in front. They work best in the hook and at the "how" moment.
- `card("me", t0, t1, text=...)` is a frosted note in the user's own voice (for example "editor: how do you …"). Hold it for 1 to 1.5 s.
- `card("comments", t0, t1, items=[(user, text), ...])` is 3 to 4 short comments. Use made-up handles, never real people's.
- `card("prompt", t0, t1, text=..., title="Claude")` is the prompt the user typed. Hold it for 3 to 4 s.

Each card plays a pop. Keep cards off the face: they default to the top corners, and you can move one with `x=`, `y=`.

## 6. Sound
- The voice is used **exactly as recorded**. Never denoise or gate it unless the user asks.
- The bed is the synthesised pad (`music.py`), 20 dB under the voice. A licensed track can replace `assets/music/bed.wav`; keep it 18 to 22 dB under the voice.
- The kit:
  - a click on every word (the hero click is louder);
  - a sub hit on every cut;
  - a pop on every card.
  
  No whooshes: the reference has none, and `whoosh.wav` is there only if the user wants it.
- Finish at −14 LUFS with a −1 dBTP true peak (`finish.py`).

## 7. Checks before hand-off
Snapshot the middle of every phrase and 0.2 s before every cut. Read the frames and check:
- no caption covers the eyes or mouth;
- the hero is fully readable, or at most its lower part is hidden by the hair in `top`;
- no text runs off the frame or into the bottom 20% (the Shorts UI);
- no text shows across a cut;
- the spelling of product names;
- one hero per phrase, and blue roughly two times in three;
- the "front" count in the build line is small (≤ 10%). If it is high, the person fills the frame: shrink phrases with `size=0.85` or move them with `side`/`at`.

Then hand off:
- the file path and length;
- the loudness;
- the plan table;
- what you changed by hand;
- what you did not check (for example, that nobody listened to the mix).

## 8. Traps
- **Sync:** word times come from the voice. If the picture was cut after prep, run prep again.
- **The cutout is slow** (about 2 frames a second on CPU). Run prep in the background for long videos.
- A wrong head box ruins top, arch and scatter. Always open `shot_N.jpg`.
- **Several people in frame:** the matte keeps everyone. The head finder takes the largest top blob, so set `B.head()` for the person who is speaking.
- **Screen recordings / B-roll inside the video:** run prep with `--cuts` at each B-roll edge, and use `layer="front"` for the phrases over the B-roll, because nobody is there to sit behind.
- Do not change the font, the blue or the motion. Those are the style. If the user wants another colour, change `BLUE`, `GRAD` and `EDGE` at the top of bc.py together.
