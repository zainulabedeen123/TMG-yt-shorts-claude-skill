# Pop Type Talking Head

[![Pop Type Talking Head preview](preview/poster.jpg)](preview/preview.mp4)

![strip](preview/strip.jpg)

**[Watch the 9:16 example (52 s)](preview/preview.mp4)**

[Pop Type](../pop-type/)'s kinetic words and Apple-clean interface beats, woven around the **presenter's real face**. The face never sits still in one box. It morphs to make room for whatever the sentence needs, and B-roll cards bring in the places and people the voice talks about.

**The face**
- **Framed card:** about 1.3× (head, shoulders and mic), with a thin white edge, on a blurred, darkened copy of itself. Never an edge-to-edge crop.
- **Split card:** in the bottom half, under an interface beat (AI composer, segmented control, stepper, amber typewriter caret).
- **Circle:** a small circle with a glowing white ring, under a B-roll card.
- **Punch-ins:** for one-line hits.
- **Hidden:** for full B-roll moments.

**B-roll:** rounded cards that blur in, drift (Ken Burns) and blur out, with the words on the card's dark gradient. Use it for places, venues, audiences and workshops.

**Words:** every spoken word pops in out of blur, overshoots, then the line snaps straight (Pop Type). Over the face, the words sit on the chest with a soft scrim. One accent colour per line, with 3D emoji around the words.

**Opening:** an Instagram-style **POV** text box on top of the framed shot for the first 4 seconds.

**Edit and sound**
- **Cut:** cut from the raw recording into a `cut.json`. Best takes are spliced word-perfect, and each change gets one clean cut (no flash of another pose).
- **Voice:** a natural studio chain, measured first (no denoise, no gate).
- **Music:** about 15 dB under the voice.
- **Loudness:** finished at −14 LUFS.

## What it needs
- A talking-head recording, 1920×1080 landscape (60 fps is best), with the presenter roughly centred. Retakes are fine: the cut picks the best one.
- The script (or the transcript), with the points to cover.
- B-roll for places, events and people (your own clips or stock), plus logos and photos.

## Use
> Make this in the pop type talking head style. Footage: `C:\Videos\ep12\take.mp4`. It's about ... Use B-roll of ...

The worked example (the Bluehost Small Business AI Builder Tour reel) is in [`example/`](example/), with the commands to rebuild it.
