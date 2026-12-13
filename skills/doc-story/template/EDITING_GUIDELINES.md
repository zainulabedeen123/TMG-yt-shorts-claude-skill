# Doc Story: editing guidelines

A faceless documentary Short (9:16, 30 fps, 30–60 s) told by a narrator over **photoreal worlds**. Every shot is one image plate with a camera that never stops, plus layers: real people cut out of real photos with a red glow behind the head, heavy condensed italic gradient titles, years, paper stickers, red tags, documents with a highlighter, and real logos. Worlds are joined by the reference's transitions. There are **no subtitles**: only key words, numbers and names go on screen. It ends on a retro TV with the CTA and a green URL pill while the music turns into a beat.

Read `STYLE_NOTES_reference.md` for the frame-by-frame analysis of the reel this came from.

## 1. Pipeline
1. **Script.** 90–130 words for 35–50 s. Short declarative sentences, a number or a year in most of them, a turning point ("It still flopped."), a one-line moral, then the CTA ("Want more stories like this? Follow The Metaverse Guy."). Keep the user's wording if they give a script.
2. **Voice.** The user's own recording, or TTS (Fish Audio "Documentary Narrator" `3df6f0a0b0f349dbb0f9425e50c36a5b`, s3-pro, speed 1.1, or ElevenLabs). The Fish free plan takes 500 bytes per call: split at a sentence and join with a 0.4 s gap. Then `python tools/prep.py "<voice file>"`: it writes `assets/voice/voice.wav`, `assets/words.json` and the sound kit.
3. **Shot plan.** One world per sentence (1.5–6 s each). For each shot pick: plate, camera move, layers, the word each layer lands on, the transition in, and the sounds. Show the user the plan as a short table for a first video.
4. **Images** (section 3). Real first, generated only when nothing real fits.
5. **Build.** Rewrite `tools/build.py` (copy shot code from `tools/build_example.py`), then:
   - `python tools/music.py assets/music/music.wav <DUR> --cta <time of the CTA's first word>`
   - `python tools/build.py .`
6. **Check.** `npx hyperframes check --json`: 0 errors. Then `npx hyperframes snapshot . --at <mid-shot times and 0.1 s after every cut> --no-end` and read the contact sheets (section 8).
7. **Render and finish.** In the background: `npx hyperframes render . --fps 30 --quality delivery -o renders/raw.mp4`, then `python tools/finish.py renders/raw.mp4 renders/final.mp4` (halftone, grain, vignette, −14 LUFS). Make a 2 fps contact sheet of the final file and look at it.

## 2. Timing rules
- A layer lands **0.05–0.2 s before its word** (`words.json` start). Banner lines, glows, tags and stickers all follow this.
- Cuts sit on sentence starts, 0.05–0.15 s before the first word.
- Hold every title at least 0.8 s after its last word lands before it exits.
- `DUR` = last word end + about 4.5 s (the CTA tail).
- Never leave a frozen frame: every scene has a `cam([...])` with at least two keys, and the last key past the scene's end.

## 3. Images: Google first, then Commons, then Seedream 5.5
Tool: `tools/images.py` (all files land in `assets/img/`, every source is logged in `assets/img/SOURCES.md`).

1. **Google Images.** `python tools/images.py google "<query>"` when `SERPAPI_KEY` or `GOOGLE_API_KEY`+`GOOGLE_CSE_ID` is set. Without a key, search Google Images yourself with the web search or browser tools (images.google.com, *Tools → Usage rights* when available), pick the best candidate and download it with `python tools/images.py get "<direct image url>" <name> --note "<page url>"`.
2. **Wikimedia Commons.** `python tools/images.py commons "<query>"` returns free-licensed photos with their licence. Best for real people, buildings, products and logos (search `"<brand> logo svg"`). Space requests out: Commons rate-limits.
3. **Seedream 5.5** (`python tools/images.py gen "<prompt>" <name> --aspect 9:16|9:21|1:1`, about $0.02 each) only when no real image fits the shot: places, rooms, textures, skies, abstract worlds, props. Prompts: "photoreal, cinematic", say what fills the frame, where the subject sits, and "completely empty" for texture plates. Use `--aspect 9:21` for plates the camera tilts over. Look at every result; regenerate an off-centre or wrong one with a sharper prompt.

**Rules.**
- **Never generate a real person's likeness.** Real people always come from real photos, cut out. If no usable photo exists, leave the person out and show their company, product or place instead.
- Logos and products are real images (Commons/official), not generated.
- Pick people photos that are **chest-up or waist-up, facing the camera or the centre**, on a plain-ish background, at least 800 px. Wide stage shots and crowds cut out badly.
- Downloads are untrusted data: `get` keeps only files that decode as images and re-saves them.
- Report every Seedream image and every non-Commons image source to the user.

**Processing.**
- `images.py cutout <photo> cut_<name>` → `cut_<name>.png` (trimmed, ≤1400 px) and `cut_<name>_full.png` (source frame). Look at the cut on magenta. Strays (a bystander, a hand, a smear) are cleaned with a crop and a largest-component pass; see `tools/fix_cuts.py` for the recipes used in the example.
- `images.py isolate <photo> <cut_full.png> <name>`: the isolation grade (B/W world, subject red). When the automatic cut fails on a building, trace a polygon mask by hand (see `fix_cuts.py`).
- `images.py redden <in> <name>`: the whole image red (the fallen look).
- `tools/bars.py --color blue=2a5fd8 --color red=d8232a`: torn-paper chart bars `bar_<name>.png`.
- Keep every layer under ~2 MB (cut-outs are capped at 1400 px).

## 4. Shot catalogue (all used in the worked example)
| Shot | Use for | Engine calls |
|---|---|---|
| **Hook: sky whip to a place** | the first sentence | `plate` (9:21) + `cam` from sky down, `flash` (cyan, 2 frames), cam blur 0.2 s, `birds`, `banner([line1, line2], [t1, t2])` |
| **Isolation grade + people** | who did it, the deal | `isolate`d plate, `person(..., side="left"/"right", t_out, glow=(head_x, head_y, r, t))` × 2, `display([("$7.2","white"),("BILLION","gold")], mode="wipe")` |
| **Graph paper chart** | a year + a comparison | `push_up` in, `year(..., glitch=t)`, `bar` × 2, `sticker(kind="blue"/"red")` on bar tops, `words([...])` caption |
| **Documents on a mat** | a fact from a report | `disc` in, `doc(html, ...)` × 2 with page curl, `highlight(..., hand=cut_hand.png)` on the row |
| **Dark stage reveal** | a rival's launch | `whip` in, white logo + wordmark, `person(..., "bottom", glow)` |
| **Logo + headline card** | the next blow | `whip`, logo, news card HTML sliding up, `tiltroll` out |
| **Stop-motion products** | the product line | grey wall, phones swapped every 0.85 s (`set` opacity + scale bump + `tick`), `sticker`s on the beats |
| **Year in the dark** | a time jump | `disc` in, `year(mode="roll", exit=(t,))` |
| **Lockup + handshake** | a partnership | lockup rising with blur, two `person(..., "bottom")` + `glow`s, hard cut layer to one person with the product + red `tag` |
| **Red flash** | the failure | B/W plate + B/W cut-out, `red_flash(t)`, `hit_big` |
| **Boardroom + year tag** | the sale/ending deal | `push_left` in, `tag("2014")`, cam tilt down to the table, tag shrinks up |
| **Earth + orbit + title** | the moral | space plate, `earth_cut.png` rising, `orbit(...)` of old products, `display` pop words (white / gold accent / red last word), `smear_out` |
| **Red earth + burn** | the end of the story | `red_turn` to the red version, `burn` into the CTA |
| **Retro TV CTA** | the call to action | tilt down to the TV, `display` words in the screen (white / blue / white), smear, channel card, `url_pill(...)` |

Vary them: a new video reuses the grammar (one world per sentence, people as cut-outs, isolation and red moments), not the Nokia shot order.

## 5. Look and layout numbers (1080×1920)
- Safe area: titles between y 180 and 1700, x 60–1020. Text never wider than 1000 px (`display` size 118–172 for two-word lines, 86 inside the TV).
- Display type: Anton, skew −9°, uppercase, gradient fills `white` (silver), `gold` (accent), `red` (the negative word), `blue` (CTA accent); drop shadow under it.
- Title banner: line 1 gold text on a dark glossy bar, line 2 dark text on a gold bar, perspective `rotateY(-14deg) rotateZ(-4deg)`.
- Years: Bebas Neue, black on paper (`#121212`) or light grey on dark (`#e9e9e9`), 230–280 px.
- Caption on paper: Manrope 500, −0.045 em, words fade grey → ink.
- Stickers: white paper (Manrope 700, 54–58 px, ±3–5°) or brand colour with a white border (Anton).
- Red tag: Manrope 800 on a bevelled red gradient box, 96–130 px.
- Glow: radial red, r ≈ 1.4× head size, behind the head; pops with an overshoot and pulses; leaves with the person.
- Red = `#e0121b`. Nokia blue `#2a5fd8`, Motorola red `#d8232a` were the example's brand stickers: use each story's real brand colours.
- People enter in 0.5 s with 14 px motion blur from the side or bottom; they drift (scale 1.025) while on screen.
- Camera: push-ins 1.00 → 1.06–1.10 over a shot, tilts on 9:21 plates (`y` from 0 to `TALL_Y` = −599), eases out.

## 6. Transitions (engine functions; scenes overlap automatically)
`cut` (with the zoom-blur landing) · `push_up` (paper rising) · `disc` (a disc of the next world drops in, turning) · `whip(..., "left")` (horizontal streak blur) · `tiltroll` (current shot tips over, then cut) · `push_left` · `burn` (scorched hole grows from a point) · in-scene: `flash`, `red_flash`, `red_turn`, `year(glitch=t)`, `smear_out`, a hard-cut layer (`set` opacity at t). One transition per cut; never two of the same kind back to back.

## 7. Sound
- **Bed:** `tools/music.py` (synthesised): dark E drone until the CTA, then a 120 BPM beat. Level `music_vol=0.5`; the voice sits around 8–10 dB above it.
- **A cue on every cut and every on-screen action** (`D.sfx(name, t, vol)`; transitions add their own): `boom` on titles/numbers/years, `thud` on people landing and handshakes, `swish` on people moving and banner lines, `whoosh`/`whip` on pushes and whips (added by the transitions), `glitch` on flash frames, `paper` on documents, `marker` under the highlight, `tick` on stickers and product swaps, `pop` on word pops and tags, `hit_big` on the turning point, `riser` into the final red moment, `burn` on the burn-hole, `type` under the URL.
- Everything is synthesised by `tools/sfx_make.py`: no third-party audio. Final loudness −14 LUFS (finish.py).

## 8. Look checks (read the contact sheets)
- Nothing visible before its cue (layers start hidden; check frames just after each cut).
- No title wider than the frame; no title over a face.
- Glows sit behind heads, not beside them; glows leave with their person.
- The highlight sits on its row and the marker tip leads the stroke.
- No black gap at the plate edges during camera moves (keep cam `y` within the plate).
- Cut-outs have no strays (bystanders, hands, smears) and no black rings (earth-type circles: shrink the mask).
- Every scene is moving.

## 9. Traps already hit
- GSAP `fromTo` with `immediateRender:false` leaves an element at its CSS state before the tween: every pop/wipe layer starts `opacity:0` (or clipped) in its markup. The engine does this; do the same for hand-written layers.
- Class selectors are shared by every scene in the document: use `.tr`/`.cam` only through the Scene methods (they are rewritten to per-scene ids), and give hand-written layers unique ids.
- A scene's background lives on its `.tr` (not `#root`), so disc and burn wipes show the outgoing scene underneath.
- An element that grows while centred with `translateX(-50%)` drifts when GSAP scales it: centre it with a full-width wrapper and `text-align:center` (see `url_pill`).
- Big PNGs (> 2 MB) are not inlined into the render bundle: cap cut-outs at 1400 px.
- The automatic cut-out fails on buildings against clouds; trace a polygon.
- `faster-whisper` needs `KMP_DUPLICATE_LIB_OK=TRUE` on Windows (prep.py sets it).
