# Pop Type

[![Pop Type preview](preview/poster.jpg)](preview/preview.mp4)

![strip](preview/strip.jpg)

**[Watch the 9:16 example (56 s)](preview/preview.mp4)** · **[1:1 square](preview/preview_square.mp4)** · **[16:9 long-form](preview/preview_long.mp4)**

A voiceover-driven, 100% motion-graphics style built on **kinetic words**: every spoken word pops in out of blur, overshoots, sits a little crooked, then the whole line snaps straight. Each sentence gets its own world and its own Apple-clean interface idea.

The same build script makes **Reels/Shorts (9:16)**, **square feed posts (1:1)** and **long-form YouTube (16:9)**.

**Type**
- Big Semibold lines of 2–5 words that re-centre as they grow.
- One accent colour per line: magenta, purple, lime, coral, blue, cyan or red. A word flashes its accent while it enters, and keywords keep it.
- Letter cascades, one-word slams, and lines that run past the frame with the camera following.

**Worlds**
- Clean white.
- Sky blue with clouds of light.
- Misty white-blue.
- An amber spotlight.
- Deep navy.
- Black.

**Interface beats**
- An app-icon orbit around a typing pill.
- A `− 985 $ +` stepper that counts, fills and glows.
- A huge typewriter line behind a glowing amber caret.
- A dark AI composer whose words light up as you say them, with a dropdown.
- An iOS segmented control.
- iMessage bubbles.
- An app carousel clicked by a hand cursor.
- Words that box up and shrink into a dot.
- A calendar strip.

**Decorations:** 3D emoji and spinning sparkles.

**Transitions:** motion-blur whips, an iris that becomes a message bubble, glitch blocks, zoom-throughs, black/white flash cuts, and a zoom burst into a glowing handle end card.

**Sound:** a soft pop on every word, whooshes, typing, pings, clicks and thumps, over a beatless ambient bed mixed to −14 LUFS.

**Best for:** creator intros and challenges, "here's my story" reels, product or tool explainers, launch teasers, tips and warnings, and any script that is all voice with no footage.

## What to give Claude
- **The voiceover** (any format), ideally already cleaned.
- **The script**, so the words on screen use your exact wording.
- **Your handle** for the end card.
- **Optional:** real logos (`assets/img/logos/`) for the icon orbit or the app carousel.

Then ask: *"Make this in the pop type style"*. Add *"square"* or *"16:9 long form"* if you want those formats.

## Where it came from
It was copied from a third-party Instagram reel ("Building From Zero… The $1K Challenge"), analysed frame by frame in `template/STYLE_NOTES_reference.md`. The reel itself is not in this repo.
- **Emoji:** the reference uses Apple's 3D emoji. This skill uses Microsoft's Fluent 3D emoji (MIT licence, included).
- **Font:** the reference uses SF Pro. This skill uses Inter (SIL Open Font License, included), which is very close at these sizes.
- **App icons and platform glyphs** are original drawings.
- **Music and sound effects** are synthesised by the skill's own tools. No samples are used.

## Worked example
"Did you know your AI can be hacked?" (56 s, 60 fps, −14 LUFS). It uses the same voiceover as the Meadow UI example, so the two styles can be compared. Rebuild it with `example/README.md` to test a new computer.
