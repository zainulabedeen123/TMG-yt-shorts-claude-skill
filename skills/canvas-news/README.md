# Canvas News

[![Canvas News preview](preview/poster.jpg)](preview/preview.mp4)

![strip](preview/strip.jpg)

**[Watch the 9:16 example (55.7 s)](preview/preview.mp4)**

A talking-head Reel/Short **(9:16)** for **day-to-day AI news updates**. The whole video lives inside a design tool: a pale drafting canvas with a grid, ruler numbers and compass arcs. Every visual is a "layer" that a cursor drags onto the canvas, with a blue selection frame and handles around it.

**The face**
- **Canvas card:** the presenter sits in a blue-selected card at the bottom of the canvas. The head breaks out above the card's top edge (a cut-out laid over the clipped video).
- **Dark room:** the background turns into a blurred, darkened copy of the room, with a tall panel above and white captions below.
- **Close-up:** the face full-frame for the sign-off, with white captions over the chest.

**Panels (the news beats):** each panel grows from a corner while the cursor drags it into place (0.6 s). The ready-made types are:
- a Safari browser with a page that scrolls, plus a tab strip;
- an event page;
- an app card whose results light up one by one;
- a plan or checklist;
- media with a slow Ken Burns drift and a chip;
- a prize/number card that counts up and ticks "Applied ✓";
- screenshot stacks.

Panels can zoom in on a detail and back out.

**Title:** the hook's title is selected like text in an editor: a blue highlight sweeps across it with carets at both ends.

**Captions:** Inter Tight 800 at 88 px, up to three words at a time. Each word turns from a grey blur to ink as it's spoken. Key words get a blue gradient, and one script word per line can be set in Caveat Brush italic.

**End card:** a navy world with a node graph, an orange bar and a product card. The cursor clicks the button and confetti bursts.

**Sound:** no music under the voice, only soft UI clicks, ticks, typing and count-ups on the actions. A short 120 BPM groove comes in on the end card only. The mix is finished at −14 LUFS.

## What it needs
- A talking-head recording, roughly centred, any length that suits a Short. Landscape or portrait both work; it's reframed per scene.
- The script or transcript.
- The real material for each story: screenshots or page URLs, product logos, clips, numbers. Panels use your real material wherever you give it.

## Use
> Make today's AI news in the canvas news style. Footage: `C:\Videos\news\2026-12-14.mp4`. Stories: ... (links / screenshots)

Other ways to call it: "the AI news style", "the daily news style", "the design canvas style", "style 10".

The worked example (the Bluehost / Plexal event reel) is in [`example/`](example/), with the commands to rebuild it.

## Placeholders and limits
- **Fonts:** Inter Tight and Caveat Brush (SIL Open Font License, included) are the closest free matches to the reference's fonts.
- **Sound:** the clicks, ticks, typing and confetti sounds and the end-card groove are synthesised by `tools/sfx_make.py` and `tools/music.py`. No samples are copied from the reference.
- **Drawn icons:** the mascot and tile icons are original drawings.
- **Panels:** they're built in HTML. Swap in real screenshots or screen recordings when you have them.
- **Cut-out:** the head's break-out needs a background-removal pass (`prep.py`, about 1–2 frames per second on CPU). Without it, the card simply clips at its top edge.
