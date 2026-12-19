# Pixel Deck

[![Pixel Deck preview](preview/poster.jpg)](preview/preview.mp4)

![strip](preview/strip.jpg)

**[Watch the 9:16 example (48.4 s)](preview/preview.mp4)**

A talking-head **explainer / documentary-style Short (9:16)** where you sit in an inset light-grey square card (your cut-out head breaking out above its top edge) at the bottom of a dark
grid world, and white UI cards act out every sentence above you in light 3D. A small original pixel robot, **Bit**,
hops between the cards' corners and changes props as the story moves.

**Two layouts, hard cuts**
- **Split:** a near-black world with a faint grid and a dim turning accent burst. A bold section title (with a real logo
  or a white app pill), the UI card, a caption pill, and you in the square card below, head popping out over its top.
- **Full:** a chest-up close-up of you, for the "why?" beats, opinion lines and the CTA.

**Cards and moves**
- an AI prompt bar that types, a cursor click on the send button, and an accent tree to result chips;
- a code editor typing line by line;
- a line chart drawing (flat or rising) with a value word;
- a stat card counting up under a yellow highlighter;
- comparison bars with green checks and red dashes;
- a GitHub-style PR card with a typed yellow script sticker;
- bot review comments ticking in;
- side-by-side tiles joined by an accent arrow;
- an alert card with a red band;
- a blue selection box with handles and an "In Demand" tag;
- the CTA: "Comment" in white brush script over a yellow keyword box that swaps per keyword.

Cards rise with an X-tilt, swing in on Y, slide out left while the next comes in from the right, or flip away in 3D.

**Images:** real logos and pictures come from Google first, then Wikimedia Commons. Seedream 5.5 generates only what has
no real source, never a real person, logo or artwork. Every source is logged.

**Captions:** 1-3 words at a time in Plus Jakarta Sans on a dark pill, hard-swapped.

**Sound:** a synthesised soft lo-fi bed (103 BPM) far under the voice, and soft synthesised UI sounds on every action
(clicks, pops, whooshes, flips, typing, marker, checks, mascot boings). Finished at −14 LUFS.

## What it needs
- A talking-head recording of you looking into the lens on a plain light backdrop (a closer or 4K shot stays sharpest).
- The script or transcript.
- Any real material you have: logos, screenshots, a study's name, links.

## Use it
> Make this in the pixel deck style. Footage: `C:\Videos\ep12\take.mp4`. Script: ...

## Credits and licences
- Fonts: Plus Jakarta Sans, Inter Tight, Kaushan Script (SIL Open Font License, included). Code cards use JetBrains
  Mono, which HyperFrames bundles.
- Music and sound effects are synthesised by `tools/music.py` and `tools/sfx_make.py` (no samples).
- The mascot is an original pixel character drawn in code.
- Example images: the GitHub mark (Octicons, MIT, via Wikimedia Commons), the Harvard arms (public domain, Wikimedia
  Commons), and the CodeRabbit mark from CodeRabbit's brand page. The cards (code, charts, PR, comments, rows) are mock-ups.
- Example footage and voice: the channel owner's own recording.
