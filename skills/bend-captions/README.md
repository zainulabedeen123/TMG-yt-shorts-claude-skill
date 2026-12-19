# Bend Captions

[![Bend Captions preview](preview/poster.jpg)](preview/preview.mp4)

![strip](preview/strip.jpg)

**[Watch the 9:16 example (20.5 s)](preview/preview.mp4)**

A **caption style** for any talking-head video: **Shorts/Reels (9:16)** or **long-form YouTube (16:9)**. The words wrap around your head and sit **behind** you. Each phrase has one big glossy-blue or bevelled-white hero word and small white lowercase lead-ins. Each word slides in on its spoken word out of a sideways motion-blur smear.

**Look**
- Heavy Inter Tight, tightly tracked and lowercase, except the first word of a sentence.
- Heroes are either **glass blue** (a #6AB0DE gradient with a 3D extruded edge) or big white with a soft bevel, about two blue to one white.
- One phrase on screen at a time: small lead words plus one hero, sometimes two.

**Layouts, chosen per phrase and placed with a mask so they keep off your face**
- **stack:** lines beside the head, the lead left-aligned and the tail right-aligned.
- **top:** the hero over the top of the head, behind the hair.
- **scatter:** the opener, with a vertical word, a tilted hero and rotated tails.
- **bend:** a slanted baseline sloping up or down.
- **arch:** the phrase curved letter by letter around the head.
- **lines:** calm mid-size white lines.

**Motion:**
- Each word arrives on its spoken word: heroes slide in about 0.24 s out of a horizontal blur, and small words blur in.
- Each phrase leaves with a 0.14 s blur-fade.
- Cuts are hard, with a slow push-in on every shot, and captions clear just before each cut.

**Cards (optional, in front):**
- a frosted "me:" note;
- a stack of dark comment bubbles;
- a white "✳ Claude" prompt card with an orange input.

**Sound:** your voice as recorded, a soft click under every word, a sub hit on every cut, a pop per card and a quiet synthesised pad 20 dB under the voice. It is finished at −14 LUFS.

## What it needs
- A talking-head recording: one take, or an edit with hard cuts.
- The words you want as blue heroes (product names, numbers). The rest is planned automatically.

## How Claude uses it
Say *"caption this in the bend captions style"* (or "glass blue captions", "text behind me captions", "style 15") and give the video. Claude:
1. preps it: fits the frame, gets word timings, finds cuts, cuts you out and finds your head per shot;
2. plans the phrases and shows the plan;
3. builds, checks and snapshots;
4. renders and finishes at −14 LUFS.

The full rulebook is [template/EDITING_GUIDELINES.md](template/EDITING_GUIDELINES.md), and the analysis of the reference is in [template/STYLE_NOTES_reference.md](template/STYLE_NOTES_reference.md).

## Credits
- Font: Inter Tight (SIL Open Font License, `template/assets/fonts/OFL_intertight.txt`).
- Music bed and sound kit: synthesised by `music.py` / `sfx_make.py`, with no samples.
- The person cut-out uses `npx hyperframes remove-background`.
- The reference reel that inspired the style is not included.
