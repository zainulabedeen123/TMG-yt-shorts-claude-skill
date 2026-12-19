# Clean Split: worked example

"Small Business AI Builder Tour": an event announcement Short. It reuses the Canvas News example's footage, voice and word timings, so the two styles can be compared on the same script.

## Rebuild it
From any folder:

```
python "<skill>/scripts/new_project.py" "<new folder>" --example
cd "<new folder>"
python tools/music.py assets/music/bed.wav 55.6
python tools/build.py .
npx hyperframes check --json
npx hyperframes render --fps 30 --quality delivery -o ../render.mp4
python tools/finish.py ../render.mp4 ../clean-split-example.mp4
```

The result should match `preview/preview.mp4`.

## Facts
- **Format:** 1080 × 1920, 30 fps, 55.6 s, 13 scenes, 12 hard cuts (one every 4.3 s on average), 46 caption phrases, 38 sound effects.
- **Mix:** music bed 124 BPM at 18 dB under the voice; the finished file is −14 LUFS, −1 dBTP.
- **Material:**
  - presenter: the Pop Type Talking Head example's footage, 1920 × 1080;
  - photos and logos: the event's own;
  - B-roll: Pexels stock.
- **Mock-ups (built in HTML, no real source):** the 20-tabs phone list, the problem tiles, the chat card and the time bars, the plan cards.

## Beat table
| t (s) | Words | World | Beat |
|---|---|---|---|
| 0.00 | If you have built an AI tool | face | hook |
| 1.04 | that works in a demo but still feels nowhere near ready to launch | split | wordmark "my-ai-tool.app" types in on a cream card |
| 4.26 | there is an event in London designed exactly for that stage | split | header + venue photo card |
| 7.34 | On 1 December 2026 … Queen Elizabeth Olympic Park | panel | "Save the date": checklist of four facts on their words, venue photo card at "Plexal" |
| 13.58 | Because building with AI can feel strangely lonely | broll | night coding clip, big white words, "strangely lonely" tinted |
| 16.70 | You can have a promising idea, a half-working prototype | face | — |
| 19.28 | and 20 browser tabs open but still not know whether | panel | phone mockup "20 tabs open", rows pop in |
| 23.00 | the problem is your code, your offer, your hosting setup or … tested | split | four tiles on a violet card, each on its word |
| 29.44 | And that's exactly where speaking to the other builders can be really helpful | split | "Talk to builders" + audience clip card |
| 33.72 | It might mean discovering … a 10-minute conversation | panel | "Stuck → fixed": chat card + "Time to fix" bars |
| 39.40 | If you build something with AI … win £7,500 | split | two plan cards, the prize counts to £7,500, Apply pressed |
| 45.22 | You can find the registration link below. I'll be attending… | face | sign-off |
| 49.35 | — | panel (no captions) | end card: "See you there", photo, three facts, button clicked |
