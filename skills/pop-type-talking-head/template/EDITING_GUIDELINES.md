# Pop Type: editing guidelines

Read this before every build. The reference reel is analysed in `STYLE_NOTES_reference.md`. Use it for timings, sizes and colours.

## 1. What the style is
A voiceover drives **100% motion graphics**: there is no footage and no presenter on screen.

**One sentence = one world = one idea.**
- Each sentence gets its own background (white, sky, mist, skylite, amber, navy, black) and its own interface idea.
- Every spoken word animates on its own: it pops out of blur, overshoots and settles.
- The look is Apple-clean: big Semibold type, frosted squircles, iOS controls, 3D emoji and soft glows.

## 2. Formats
Everything is laid out on a **1080 × 1080 stage** centred in the frame. The world fills the whole frame. The format is picked at build time:

| `--fmt` | Frame | Use |
|---|---|---|
| `short` | 1080×1920 | Reels / Shorts / TikTok (default) |
| `square` | 1080×1080 | The reference's own format; feed posts |
| `long` | 1920×1080 | YouTube long form: build in 45–90 s chapters and join them, or render single beats as inserts over a talking head |

One build script renders all three. Coordinates in `build.py` are always stage coordinates: (540, 540) is the centre.

## 3. Pipeline
1. **New project:** `python "<skill>/scripts/new_project.py" "<folder>"`.
2. **Prep:** from the project folder, run `python tools/prep.py "<voiceover>"`.
   - It writes `assets/voice/voice.wav` and `assets/words.json`, and prints every word with its index.
   - The voice is used as given: no denoise, no gate.
3. **Plan:** split the script into sentences. Give each one a world and a recipe (§5), then write a short beat table. Show it to the user first if this is their first video in this style.
4. **Build:** rewrite the SCENES section of `tools/build.py`, then run `python tools/build.py . --fmt short`.
5. **Music:** run `python tools/music.py assets/music/bed.wav <DUR> --cuts <printed cuts> --swell <big moments> --end <last-line start>`.
6. **Check:** run `npx hyperframes check --json`. It must report zero errors.
7. **Look:**
   - Snapshot the middle of every scene, 0.15 s after every whip, and the end of every line.
   - Build a contact sheet and read it yourself (§8).
8. **Render:** `npx hyperframes render --fps 60 --quality delivery -o ../render.mp4`.
9. **Finish:**
   - Run `python tools/finish.py ../render.mp4 "../<name>.mp4"`. It brings the mix to −14 LUFS with one linear gain.
   - Make a 2 fps contact sheet of the final file and review it.

**Never edit project files while a render is running.** The renderer reads them live.

## 4. Words: the heart of the style
- `say("exact script words", after_index)` returns words with their spoken times, 0.08 s early.
  - When the transcript misspells a name, use `seq(index, "Script Words")` instead. It maps one-to-one.
  - **Always use the user's script wording.** Never use the transcript's spelling.
- `P.line(scene, words, y, fs, col, style, out=...)`:
  - **2–5 words per line, never more than 2 lines on screen.**
  - The line re-centres as it grows, and shrinks to fit 900 px.
  - If a sentence is longer, either stack two lines (y ≈ 478 and 590 for `fs` 84) or blur the first line out and build the next.
  - `follow=True` is for one long line on a dark world: the camera pans with the newest word ("and that's what makes it exciting").
- **Size:** `FS = 84` for main lines; slams 104–120; UI headings 56–62.
- **Styles:**

| style | Use it for | Reference |
|---|---|---|
| `pop` (default) | Openers, statements on white/black | "Hey I'm a motion designer." |
| `rise` | Calm or identity lines, white on sky | "my name is krish" |
| `letters` | A line that should feel made or handwritten | "I'll keep making" |
| `slam` | One word | — |
| `type` | Letters appear without motion | — |

- **Colour:**
  - A word can `flash` an accent while it enters and settle to the base colour (`motion designer` flashes magenta, then goes black).
  - Keywords can keep their accent (`col=`).
  - Use **one accent per line**, two at most.
  - Accents: PINK `#e8177a`, PURPLE, GREEN (lime), CORAL, BLUE, CYAN, RED, INDIGO. White on sky. White plus one accent on black.
- **Emoji:** use 2–4 around an opener, never over the words.
  - Keep them about 120–200 px from the line, in the corners of an imaginary box around it.
  - Their pop-ins should fall on words.
  - Names are the files in `assets/emoji/` (82 Fluent 3D emoji).
- **Sparkles:** only on sky or dark worlds, 3–4 per scene, sized 30–60.

## 5. Beat catalogue (`beats.py`)

| Recipe | World | Use it when the sentence… | Notes |
|---|---|---|---|
| `P.line` + `P.emoji` | white | introduces someone or something | Opener. Emoji pop on the words. |
| `P.line(style="rise")` + `P.sparkle` | sky | names something, or states identity or calm truth | White type. |
| `orbit` | mist | names a challenge, project or tool: "challenging myself", "AI agent" | The pill types the phrase. `retype=` swaps it on later words. Use 8–12 icons; `ICONS` names, `emo:<emoji>`, or logo paths. Spin-out `out=`. |
| `stepper` | white | has a number or goal: money, followers, count | Counts `frm` → `to` on the number word. The label types in. Glow plus push on the next beat. Exit `zoom`. |
| `caret_type` | amber | sets up time or story: "For the last few years…" | Typed on the voice behind a glowing caret. The camera follows. `erase=` backspaces. Exit `glitch`. |
| `composer` | navy | is about doing, thinking or asking: "I've been doing…", "Make it ask before…" | Words light blue as spoken. `menu=` items step on the voice (the next words of the sentence go in the menu). |
| `segmented` | navy | is a list of 2–3 short options: "No audience / No agency / behind me" | The thumb slides per item. `zoom_t` whips onto the last. Pair with an `iris` exit. |
| `imessage` | white | is personal, a message, or what someone or something said or did | Bubbles grow from the iris blob and words land as spoken. Exit `push`. |
| `carousel` | skylite | lists platforms or apps: "Instagram, X and YouTube" | A heading line above. The cursor clicks next on each name. |
| `slam` | white | ends on 3–5 punch words: "land / my / first / client" | `box_t` plus `dot_t` hands a dot to `calendar`, or to a dot-start scene. |
| `calendar` | white | is about time: "how long this is going to take" | Dot → date circle → week bar → rows → "?". |
| `flash` | black/white | hits a beat in a fast line | 1–3 frame world flips on words. |
| `burst` | black | is the final word of the video | A radial zoom burst. Then the `endcard`. |
| `endcard` | black | — | The handle, glowing, letter by letter. |

Real logos can replace the built-in glyphs: pass a file path in `assets/img/logos/` to `orbit` or `carousel`. The built-in `instagram`, `x`, `youtube` and `tiktok` are simple original drawings, not the brands' artwork.

## 6. Transitions

| Exit (`Scene(exit=...)`) | Next scene starts | Use |
|---|---|---|
| `whip` | `WHIP` (0.32 s) before this one ends, with `enter="whip"` | The default between worlds. Use about every second join. |
| `fade` | 0.3 s before, `enter="fade"` | Calm worlds: sky → mist, composer → segmented. |
| `zoom` | exactly at the end, hard (`enter=None`) | A card shrinks to a point, then a dark world (stepper → amber). |
| `push` | at the end, hard | Zoom-through blur out of a light UI (iMessage → next). |
| `glitch` (`next_world=`) | at the end, hard | Blocks of the next world eat the frame (amber → navy). |
| `iris` (`next_world=`) | at the end, hard; the next scene starts with a blob (`imessage`) | Dark → white. |
| `spin` | at the end | Camera spin-out. |
| `None` | at the end | Hard cut. Used for dot hand-offs and black flips. |

- Never use the same exit three times in a row.
- Never put two scenes in a row in the same world. The only exceptions are a deliberate flicker, or a dot hand-off on white.

## 7. Sound
Most of the sound is automatic:
- a pop on every word, rotating through 3 pitches;
- a whoosh on whips;
- typing under typed text;
- pings on icons;
- thumps on slams;
- clicks on cursor clicks;
- a riser plus boom on the burst;
- shimmer on the end card.

**Mix:**
- The music bed (`music.py`) sits at `music_vol` 0.2–0.24.
- Sound effects are 10–20 dB under the voice.
- Let the last line play over a near-silent bed (`--end` at the last line).

`music.py` makes a beatless ambient pad (Cmaj9 – Abmaj7 – Fmaj9 – G6sus) with sparse bells. It is a placeholder: swap in a licensed track if the user has one, at about −24 dB under the voice.

## 8. Look checks (read the contact sheet yourself)
- **Lines:**
  - No line wider than the stage. With `follow=True`, the newest word is always fully in frame.
  - No two lines overlap.
  - The first word of a new line must not land before the old line has gone. Stack two lines instead (see the sky scene in the example).
- **Words land on their spoken word:** check 0.1 s after a key word that it is there.
- **Every word settles:** jitter is fine while words enter, but 0.4 s after the last word the line must be straight.
- **Colour:** dark text on dark worlds, or white on white, is a bug (often a colour flash that was not restored).
- **Emoji** never cover the words, and stay inside the stage.
- **Whip frames** (0.15 s in) show motion blur, not a hard edge.
- **Long UI text** (composer, caret) keeps the caret in frame.
- **The end card** holds at least 1.5 s.

## 9. Traps already hit
- `fromTo(..., immediateRender: true)` with a visible *from* state (opacity > 0) shows the element from the start of the scene. Use `immediateRender: false` plus `opacity:0` in the markup for anything that starts later (burst copies, glows).
- `clearProps: "color"` on a kinetic word drops it to the root colour (near-black). `flash()` restores the colour saved in `P.COLS` instead.
- **Two `line()`s in the same scene whose times overlap will overlap on screen.** "with one sentence" and "that you will…" are only 0.4 s apart, so stack them.
- **Per-letter `filter` tweens inside a parent with `text-shadow` render the letters dark or invisible once they settle.** Glows are a blurred copy of the text behind it, as `endcard()` does. Never use `text-shadow` together with animated letters.
- Do not tween `left`, `top`, `width` or `height`: HyperFrames flags it, and it stutters. Use scale (see how `slam` hands off its dot).
- **Transcript misspellings** ("clawweb", "Hackerstock met his"): use `seq()` with the script words.
- **Small UI text** (labels, receipts) triggers `text_below_floor` warnings. That is expected in interface beats; keep anything the viewer must *read* at 28 px or more.
