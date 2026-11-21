# Worked example: "My Intro" (43.5 s)

This is the video in `../preview/preview.mp4`, with everything needed to rebuild it. Rebuild it once on a new computer: if your result matches the preview, the setup is right.

`assets/` holds the example's own media: the talking-head footage, the presenter cutout, the real clips and thumbnails used in the cards, and the music bed. The build script is `../template/tools/build_example.py`.

## Rebuild it

Ask Claude: **"Rebuild the red italic worked example"**. Claude runs these, first from the skill folder and then from the project folder:

```
python scripts/new_project.py "<some folder>/my-intro-example" --example
cd "<some folder>/my-intro-example"
python tools/build.py .
npx hyperframes check --json
npx hyperframes render --fps 60 --quality delivery --skill hyperframes -o ../render_60.mp4
python tools/post_fx.py ../render_60.mp4 "../My Intro - example.mp4" --zoom 3.6,17.85,32.8 --glitch 11.2667,27.0
```

Expected from the build step: `scenes: 20 sfx: 98 clusters: 143`.
Expected from the check step: 3 `content_overlap` errors inside the small rotated cards, plus `outside_safe_zone`, `text_occluded`, `line_unread` and `panel_out_of_canvas` notes. These are the known false positives listed in section 8 of the guidelines.
The final file should be 43.5 s, 1080×1920, 60 fps, about −14 LUFS.

## Facts about this example

- Footage: HeyGen avatar, seated, centred, light studio backdrop, 1080×1920, 25 fps. `footage.mp4` here is a smaller re-encode of the original; the timing is identical.
- `cutout.webm` was made by `tools/prep.py` (`npx hyperframes remove-background`). It is included so you can skip that slow step.
- `music/bed.wav` is the synthesised placeholder bed (120 BPM, bass drop-outs before each transition). `tools/music.py` makes a bed of the same kind for a new video.
- Placeholders in this example: the product icons are letter tiles, and the music is synthesised.
- Zoom-through cuts at 3.6, 17.85 and 32.8 s; glitch cuts at 11.2667 and 27.0 s.

| Time (s) | Beat type | Big words |
|---|---|---|
| 0–1.45 | Hero push | Years |
| 1.0–3.6 | Orbit of early videos | First / Tutorial |
| 3.6–7.75 | Reframed right + cards | No idea / Anyone |
| 7.75–11.26 | Sky world | REAL APPS / AI / ON CAMERA |
| 11.27–17.85 | Typewriter + cards pop | Mobile App / 230K |
| 17.85–20.2 | Reframed right | Changed / Everything |
| 20.2–27.0 | Sky world | 1,000+ VIDEOS / 450 BRAND COLLABS / PRODUCTS OF MY OWN |
| 27.0–30.9 | Card above head (vidIQ badge) | Leading / Platform |
| 30.9–32.8 | Hero push | Alone |
| 32.8–38.25 | Reframed right + counters | 300K+ / 30M+ |
| 38.2–41.36 | Hero push | Thank you |
| 41.35–43.5 | Comment card | Build next? |
