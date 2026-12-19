# Clean Split: notes on the source reel

The style was learnt from a third-party 63 s vertical reel. It was a presenter announcing a new AI meeting product. The reel itself is **not** in this repo; this file describes it in words and numbers.

## Facts
- **Format:** 1080 × 1920, 60 fps, 63.4 s.
- **Shots:** 25 shots, about 20 cuts a minute, average shot about 3 s (the shortest 0.3 s, the longest about 12 s).
- **Make-up by screen time:**
  - code/template render: 77 %;
  - live action (the presenter): 19 %;
  - one generated B-roll clip: 3 %.
- **Cut times (s):** 0.27, 0.77, 3.10, 5.03, 7.00, 12.03, 14.10, 17.33, 17.93, 19.50, 31.53, 32.13, 36.10, 38.20, 44.10, 46.00, 48.47, 50.93, 55.47, 58.83.

## The look
**The presenter:** seated at a desk with a laptop, in a bright, high-key room, shot straight on and framed from mid-chest up. The colour is natural and warm, with no grade tricks. There are no punch-ins: the framing is the same every time the face comes back.

**Three layouts alternate:**
1. **Full frame:** the presenter fills the frame. The caption pill sits over the chest at about 46 % of the height.
2. **Split:**
   - **Top half:** white. It holds a rounded card with the product (a screenshot or a screen recording) with white margins all round. Sometimes there is a small logo + name header above the card.
   - **Bottom half:** the presenter, cropped to 1080 × 960 with the face in the upper third of that half.
   - **The caption pill sits exactly on the seam** at y ≈ 925.
3. **Full white page:**
   - a header row: a small orange starburst icon + the product name, about 40 px, at y ≈ 360;
   - a big black title under it, about 78 px semibold, one or two words: "Join the call", "Build together", "Sort by difficulty", "Vote together", "Meeting notes";
   - a rounded card (radius about 22 px, 1–2 px light border, soft shadow 0 8 24 at 8 %) holding the product clip;
   - the caption pill under the card at y ≈ 1420–1460.

**Type:** a clean grotesque (Inter-like), black on white. There is no outline or shadow on the text, and no all-caps.

**Captions:**
- one short phrase at a time (2–5 words), black medium weight about 50 px, on a white rounded rectangle (radius 6–8 px, 2 px light-grey border, padding about 8 × 20 px);
- they **hard-cut** from phrase to phrase; there is no word-by-word build;
- a key word is tinted in a colour (purple "summarized");
- the odd phrase pops in with a tiny scale.

**Colours:**
- white #FFFFFF everywhere;
- ink #111;
- accent orange #D97757 (icon, dots);
- keyword violet #7B5CFF;
- cream #F7F5EF (the wordmark card);
- a lavender-to-violet-to-pink gradient behind app tiles.

## The beats, in order
| t (s) | Layout | Beat |
|---|---|---|
| 0.0–0.3 | full | presenter, "Anthropic just" |
| 0.3–0.8 | white | cream card, a wordmark typing letter by letter with a caret |
| 0.8–3.1 | white | app tiles (six meeting-tool logos) pop into a 3 × 2 grid on a violet gradient card, staggered |
| 3.1–5.0 | white | header + a dark product card with a logo animation |
| 5.0–7.0 | full | presenter |
| 7.0–11.8 | split | a competitor's transcript page scrolls in the top card |
| 11.8–17.3 | split | a pixel logo zooms, then a product card |
| 17.3–17.9 | full | "Let me explain." |
| 17.9–19.5 | white | "Join the call": a video-call grid in the card |
| 19.5–24.4 | white | "Build together": a sticky-note whiteboard; then a checklist with a vertical connector ticks in: Organize ideas / Create a whiteboard / Build a project plan |
| 24.4–31.5 | white | document template scrolls; a to-do list card with rows highlighting |
| 31.5–36.1 | white | "launch plan": a dark chat card (request + "On it.") over a Gantt card |
| 36.1–38.2 | full bleed | generated neuron B-roll, big white bold centred words "All at the speed of thought." |
| 38.2–44.1 | white | an iPhone mockup: "AI notetakers" list rows pop in |
| 44.1–50.9 | full / split | presenter; then a circular 2021–2026 timeline wheel rotating through product logos |
| 50.9–55.5 | white | "Sort by difficulty", "Vote together": whiteboard clips |
| 55.5–58.8 | split | pricing cards (Team / Enterprise) on top |
| 58.8–63.4 | full | sign-off, a joke question to end |

## Motion
- **Cards and tiles:** scale 0.9 → 1 + fade, about 0.25 s, power3.out; tiles stagger 0.15 s.
- **Screenshots and clips:** push in slowly, 100 → 104 % over the shot.
- **Cuts:** hard cuts on the beat. There are no whips, no zoom transitions and no light leaks.
- **Captions:** hard cut; a small scale pop on some phrases.

## Sound
- the voice, close and dry;
- a light stock-style music bed: about 126 BPM, A minor, a bright plucked loop, well under the voice (about 18 dB);
- about 10 soft pops/clicks, landing on card and icon entrances;
- no whooshes, no risers, no bass hits.

(These were measured from the signal: nobody listened to the reel's audio.)

## What the TMG version keeps and changes
- **Kept:**
  - the three layouts plus a full-bleed B-roll world;
  - pill captions on the seam;
  - the header + title white pages;
  - the card entrance and push;
  - the beat types;
  - the music under the voice with pops.
- **Changed:**
  - the brand mark is a generic 12-spoke "spark" in the accent colour, or the user's own logo; never the source product's logo;
  - every product beat uses the user's real material;
  - the timeline wheel and the whiteboard are not built-in beats (use a screen recording of the real thing with `B.media`).
