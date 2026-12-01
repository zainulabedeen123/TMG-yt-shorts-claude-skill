# Style guide: example ("clean white split", a vertical AI-news Short)

A filled-in example, written from a reference described in words (no reference video is included in this repo). Use it to see how concrete each section should be.

## Format
- 1080×1920, 30 fps (reference was 60 fps; 30 is fine for this look).
- 60–65 s. Average shot length about 3 s; about 20 cuts per minute. Nothing stays still longer than 5 s.

## Speaker framing
- Medium shot, seated at a desk with a laptop, head in the upper third, eyes about 38% from the top.
- Set: a warm red wall on one side and white sheer curtains on the other, soft frontal key light.
- Jump cuts get a 6–8% punch-in on every second cut.

## Typography
- Captions: Inter Semibold (guess: close to SF Pro), 3.0% of frame height, sentence case, tracking 0.
- Full-screen headings: Inter Medium, 4.2% of frame height, left-aligned at 6% from the left edge.
- Keyword emphasis: one word per caption in a coloured tint (#7B5CFF purple) — only the key verb or noun.

## Colour
- Graphic background: pure white #FFFFFF.
- Text: #141414.
- Accent: Claude orange #D97757 (small asterisk icon before every product heading).
- Footage grade: neutral, slightly warm, no heavy contrast.

## Captions
- One short phrase at a time (2–5 words, one line), black text on a white rounded pill (radius 10 px, padding 10×18 px, soft shadow).
- In full-frame speaker shots: centred at 55% from the top (over the chest). In split screens: on the seam between the two halves.
- Enter: hard cut in (no animation), change on every phrase. Occasionally a scale pop (from 92% to 100% in 0.12 s) on punchlines.

## Graphics and layouts
- Three layouts, alternating:
  1. Full-frame speaker (hook, reactions, opinions, ending).
  2. Split screen: product clip in a rounded card on top (white margin 4%), speaker bottom half.
  3. Full-screen white panel: small heading row (orange asterisk + product name, 2.2% height) above a title ("Join the call", "Build together"), then a rounded card holding the product clip or screenshot.
- Cards: corner radius 18 px, soft shadow (0 8 px 24 px rgba(0,0,0,0.08)), no border.
- Logos of other products appear as app icons popping into a grid (one every 0.15 s).
- Lists animate in item by item; checklists tick on the spoken word.

## Motion (locked from the sample)
- Cards and icons: scale 0.9 → 1.0 with opacity 0 → 1, 0.25 s, ease-out (power3.out), stagger 0.15 s.
- Captions: hard in on the first word of the phrase, hard out.
- Scene changes: hard cuts on the spoken beat; no wipes.
- Screenshots: slow push-in 100% → 104% over the scene.
- Something new appears at least every 1.5 s on graphic scenes.

## Rules for this creator
- Speaker on screen for personal points and reactions; graphics for features, comparisons, history and numbers.
- Never change the words to fit a design.
- Always show the real product footage when it exists; never mock up a product UI that is available as real footage.

## Sound
- Light electronic music bed, about 120–126 BPM, 18 dB under the voice.
- A soft pop on every icon/card entrance; nothing on captions.
- Loudness: −14 LUFS, peaks under −1 dBTP.

## Approved files
- Stills: `work/stills/speaker_caption.png`, `fullscreen_text.png`, `diagram.png`
- Animation sample (the standard): `exports/sample_v3.mp4`
