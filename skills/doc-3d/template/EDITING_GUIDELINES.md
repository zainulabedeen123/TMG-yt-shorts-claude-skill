# Doc 3D: editing guidelines

A faceless documentary Short (9:16, 30 fps, 35–55 s) told by a calm narrator. Every world is built as **real 3D layers**: a photoreal room plate at the back, then real objects on planes at other depths (a framed artwork, archive photos, a cut-out person, a hand, a flag, cards), with a perspective camera that dollies, pans, tilts and rolls through them, so everything moves with true parallax. Type is placed in the same 3D space or on a flat overlay. There are **no subtitles**: only key words, years, names and labels go on screen. It ends with words scattered in depth, a letter-pop word, hands sliding cards in and a frosted-glass URL pill.

Read `STYLE_NOTES_reference.md` for the frame-by-frame analysis of the reel this came from.

## 1. Pipeline
1. **Script.** 110–150 words for 40–50 s. One idea per sentence, a year or a name in most of them, a "here's a strange fact" turn, a twist near the end, a one-line moral, then the CTA ("Want more stories like this? Follow The Metaverse Guy."). Keep the user's wording if they give a script.
2. **Voice.** The user's own recording, or TTS (Fish Audio "Documentary Narrator" `3df6f0a0b0f349dbb0f9425e50c36a5b`, s3-pro, speed 1.1). The Fish free plan takes 500 bytes per call: split at sentences and join with 0.3 s gaps. Then `python tools/prep.py "<voice file>"`: it writes `assets/voice/voice.wav`, `assets/words.json` and the sound kit.
3. **Shot plan.** One world per sentence (1.4–10 s; a long world holds several beats). For each shot pick: room plate, objects and their depths, camera keys, the word each layer lands on, the transition in, the sounds. Show the user a short table for a first video.
4. **Images** (section 3). Real first, generated only when nothing real fits.
5. **Build.** Rewrite `tools/build.py` (copy shot code from `tools/build_example.py`), then:
   - `python tools/music.py assets/music/music.wav <DUR> --b <section B start> --out-at <CTA first word − 1.4>`
   - `python tools/build.py .`
6. **Check.** `npx hyperframes check --json`: 0 errors. Then `npx hyperframes snapshot . -o snaps --at <mid-shot times and 0.1 s after every cut> --no-end` and read the frames (section 8).
7. **Render and finish.** In the background: `npx hyperframes render . --fps 30 --quality delivery -o renders/raw.mp4`, then `python tools/finish.py renders/raw.mp4 renders/final.mp4` (halftone dots, grain, vignette, warm grade, −14 LUFS). Make a 2 fps contact sheet of the final file and look at it.

## 2. Timing rules
- A layer lands **0.05–0.2 s before its word** (`words.json` start). Hook words, year digits, labels, stamps, wall labels and caption words all follow this.
- Cuts sit on sentence starts, 0.05–0.15 s before the first word.
- Hold every title and label at least 0.8 s after it lands; slide labels out with their frames.
- `DUR` = last word end + about 3 s.
- Every scene has a `cam([...])` with at least two keys and the last key at or past the scene's end: the camera never stops.
- Music section B starts on the first fact after the setup (the example: the critic's insult); music fades out 1.4 s before the CTA and the CTA has none.

## 3. Images: Google first, then Commons, then Seedream 5.5
Tool: `tools/images.py` (files land in `assets/img/`, every source is logged in `assets/img/SOURCES.md`).

1. **Google Images.** `python tools/images.py google "<query>"` when `SERPAPI_KEY` or `GOOGLE_API_KEY`+`GOOGLE_CSE_ID` is set. Without a key, search Google Images yourself with the web search or browser tools (images.google.com, *Tools → Usage rights*), pick the best candidate and download it with `python tools/images.py get "<direct image url>" <name> --note "<page url>"`.
2. **Wikimedia Commons.** `python tools/images.py commons "<query>"` returns free-licensed files with their licence. Best for artworks (most old paintings are public domain), archive photos, period portraits, newspapers, buildings. Use the largest size up to 1920 px. Space requests out: Commons rate-limits.
3. **Seedream 5.5** (`python tools/images.py gen "<prompt>" <name> --aspect 9:16`, about $0.02 each; `--aspect` is required) only when no real image fits: **rooms and walls** (studio by a window, panelled hallway with a wall lamp, wallpaper wall with a picture light, white gallery wall, green cutting mat, blue spotlit wall, dark concrete, dark grid wall), skies and clouds, and **hands** (a hand holding a fine brush, a hand pushing flat). Prompts: "photoreal, cinematic, 9:16", say what fills the frame and where, "completely empty wall, no frames, no art" for walls that will receive frames, "flat even wall facing the camera" for walls the camera pans over. If the room includes a canvas or easel the artwork goes on, ask for it **large and facing the camera**. Look at every result and regenerate a wrong one with a sharper prompt.

**Rules.**
- **Never generate a real person's likeness, or a real artwork.** Real people come from real photos (cut out); real paintings from real files. If no usable file exists, leave it out and show a place or object instead.
- Pick portrait photos that are **waist-up or full-length, facing the camera**, at least 800 px; they walk in as cut-outs.
- Downloads are untrusted data: `get` keeps only files that decode as images and re-saves them.
- Report every Seedream image and every non-Commons source to the user.

**Processing.**
- `images.py cutout <photo> cut_<name>` → `cut_<name>.png` (trimmed, ≤1400 px). Look at the cut on magenta; hands for `hand_brush` and `card_hands` are cut the same way.
- For `hand_brush`, measure the **brush tip** as fractions of the cut-out's width/height (the example: `(0.15, 0.105)`): the dabs are placed by the tip.
- For `quad` (an artwork on an easel canvas), measure the canvas corners in the plate's pixels (TL, TR, BR, BL) and convert with `cov()` from the example.
- Keep every layer under ~2 MB (cut-outs are capped at 1400 px).

## 4. Shot catalogue (all used in the worked example)
| Shot | Use for | Engine calls |
|---|---|---|
| **Clouds roll → studio + hook stack** | the first sentence | `plate` room, `quad` artwork onto the easel canvas, `hand_brush` dabbing, `hook([(text, "lead"/"key"/"mid"/"end", t), ...])`, `clouds(src, t)`, cam pull-out with a small roll |
| **Year in the hallway** | the date | `plate` hallway, `year("1874", x, y, [digit times], exit=t)` (cream gradient digits over a red bar) |
| **Layer rises + person walks in** | who | a sky/harbour `plate` at z=40 rising from y 1900, `flag(..., hidden=True)` rising with it, `person(cut, x, y, w, t_in, side, t_out, out_side)`, `sticker("NAME", x, y, t)` (torn yellow paper) |
| **Frame swings in** | the artwork | `frame(src, x, y, w, aspect, kind="gold")` + `swing_in(sel, t)`, `title([l1, l2], x, y, t)` typed letter by letter, `label(text, x, y, t)` × 3 |
| **Zoom-through → archive pile** | the reaction, the press | `zoom_through(a, b, t, cx, cy)` from the artwork's centre, `photo(src, x, y, w, z, rot)` at 4 depths (−260…+170), `stamp("WORD", x, y, t)` |
| **Tilt reveal under a picture light** | what it means | cam starts rolled 15° and high, rights itself in 1.5 s, then pushes in; `frame(kind="wood", hidden=False)`, `label` × 3 on the artwork |
| **Spotlight on a dark grid wall** | "here's a strange fact" | `spotlight(src, [(t, x, y), ...])` sweeping, `serif_seq(words, times)` in one spot |
| **White wall, frames slide in** | a series, variants | 4 × `frame(kind="wood", light=False)` + `slide_in` from four sides, `focus` (depth-of-field blur), `wall_label` typed in black serif |
| **One frame grows + magnifier** | a detail | `slide_out` the others, `to(frame, scale=1.75)`, `magnifier(src, (fx, fy, zoom), x, y, w, h, t, origin)` (glass pill with a red rim and a red cone), `wall_label`, then `rotate_out` (turns away in 3D) |
| **Green mat + hand** | a twist (stolen, restored, painted over) | `frame(..., rot=-4)` sliding in at an angle, `img(cut_hand)` entering, both leaving together (or `hand_brush` dabbing, as in the reference), `caption(words, times, x, y)` with highlight boxes, `year` |
| **Blue spotlit wall** | the payoff | `flare(a, b, t)` dissolve, `frame`, `cone(...)` growing from the top, `bokeh(n, t0, t1)`, slow roll |
| **Pull-back + scattered words** | the moral | `pull_back(a, b, t, hold=t_collapse)`, `scatter([(word, x, y, z, t), ...], t_collapse)`, cam roll |
| **Letter pop + cards + glass pill** | the CTA | `letter_pop("WORD", x, y, t, t_level=...)`, `card_hands(hand, t, [(label, "play"), ...])`, `glass_pill("youtube.com/@…", x, y, t)` |

Vary them: a new video reuses the grammar (rooms as plates, real objects in depth, a camera that never stops, the type system), not the Monet shot order.

## 5. The 3D rules (read before writing a scene)
- **Depth.** `z` is the plane's distance from the screen plane: negative is further, positive nearer. The engine scales each plane by `(P − z) / P` (P = 1200) so x/y/w stay in frame pixels as seen at z = 0. Plates sit at **z = −20** by default and objects at z = 0 or above: **never put two planes at the same z** (they z-fight and flicker).
- **Parallax.** A camera move shifts near planes more than far ones. Things that must stay touching (a hand on a frame, a sticker on a person, a magnifier on its detail) go on the **same z** or on the flat overlay (`top=True`).
- **Camera.** `cam([(t, dict(z=, x=, y=, rotation=, rotationX=, rotationY=), ease), ...])`. `z` > 0 dollies in. Rolls stay within ±6° except the tilt reveal (15°). A z move changes where depth planes appear on screen: check frames after every dolly.
- **Entrances.** Every `fromto` is clamped to at least 0.034 s after the scene's start (`TF`), because a tween placed exactly on a scene's first frame is skipped by the renderer's seek. Hand-written tweens in raw JS must use `TF(t)` too.
- **Static tilts.** GSAP clears the CSS `rotate` of an element it animates. A permanent tilt goes on an inner element (the engine's `frame`, `img`, `sticker`, `stamp` and `letter_pop` already do this), or is animated as `rotation`.
- **Gradient text.** `background-clip: text` on a parent breaks when its children animate opacity or filter: put the gradient on each animated child (see `year`).
- **Hidden until cue.** Layers start `opacity:0` (or `hidden=True`) and appear in their tween: check the frame just after each cut for anything early.
- **Filters** (blur, brightness) go on leaf elements, never on `.cam` or a plane holding children (it flattens the 3D).

## 6. Look and layout numbers (1080×1920)
- Safe area: text between y 150 and 1700, x 60–1020; text never wider than 960 px.
- Hook: Playfair Display italic. "lead" 50 px white, "key" 190 px red gradient (#ff3b30 → #c8101c) with a dark shadow, "mid" 34 px Inter, "end" 120 px white. Stack upper right, words blur in at their times.
- Year: Barlow Condensed Black Italic 190 px, cream → beige gradient (#fbf5e8 → #cdbb98), red bar `#d8141d` under it.
- Name sticker: torn yellow paper `#ffd60a`, Lilita One red caps, ±3–5°.
- Title: Lilita One caps 104–118 px, white with a soft dark shadow, typed 13–14 letters/s.
- Labels: Inter 500, 54 px, white with a shadow, blur in.
- Serif line: Playfair italic 104 px white, one word at a time in one spot.
- Wall labels: Playfair italic black (`#151515`) on light walls, typed 16 letters/s.
- Caption: Inter 46 px white along a −3° line, each word gets a translucent white box while spoken.
- Stamps: Barlow, red `#d8141d`, double border, slams in with a scale overshoot.
- Frames: `gold` (ornate, hallway), `wood` (thin orange-brown, everywhere else), `dark`; soft wall shadow; `light=True` adds a warm lamp hotspot.
- People walk in over 0.5 s with motion blur and a small walking bob, then drift; they leave the other way.

## 7. Transitions (engine functions; scenes overlap automatically)
`clouds` (opening cloud roll) · `cut` (hard cut with a whoosh) · `zoom_through(a, b, t, cx, cy)` (a glowing white square opens from a point, fills the frame, lands in the next world) · tilt reveal (a camera move after a cut) · `flare` (warm flare cross-dissolve) · `pull_back(a, b, t, hold=)` (the previous shot shrinks into a glowing square in the next world) · `whip` (extra, for variety). In-scene: `rotate_out`, `slide_in`/`slide_out`, `swing_in`, `flash`. One transition per cut; never the same special transition twice in a row.

## 8. Sound
- **Bed:** `tools/music.py` (synthesised): section A a low G drone with a faint minor-ninth glint; section B a D pulse with a D/D♯ rub and soft plucks on a 120 BPM grid; it fades out before the CTA and the CTA has no music. Level `music_vol=0.5`; the voice sits well above it.
- **Cues** are added by the engine with each object (`swing` on frame swings, `whoosh` on people and cuts, `pop` on labels and letters, `key` on year digits, `type` under typed titles and the URL, `stamp`, `lens` on the magnifier, `brush` dabs, `paper` on cards, `impact` on frames landing and the collapse, `whiteout` + `impact` on the zoom-through, `shimmer` on the flare and pull-back, `cloud` on the opening). Add your own with `D.sfx(name, t, vol)`.
- Everything is synthesised by `tools/sfx_make.py`: no third-party audio. Final loudness −14 LUFS (finish.py).

## 9. Look checks (read the frames)
- Nothing visible before its cue (check 0.1 s after every cut).
- No plane edge or black corner showing during camera moves and rolls (raise the plate's `cover`, or push it further back).
- No z-fighting flicker (two planes at the same z).
- Labels never sit over a frame that grows or moves; slide them out with it.
- The magnifier shows the right detail; its cone points at the spot.
- Cut-out people have no hard bottom edge in frame (place them lower and larger, or let the next layer cover the edge).
- Every scene is moving.

## 10. Traps already hit
- A tween at a scene's very first frame is skipped by the snapshot/render seek: `TF()` clamps it to 0.034 s (section 5).
- GSAP clears CSS `rotate` on animated elements (section 5).
- Coplanar planes z-fight: plates default to z = −20.
- `background-clip:text` with animated children: the gradient must sit on each child.
- A room generated with a small or portrait canvas leaves no space for the artwork: ask for a large, near-square canvas facing the camera.
- A sky layer that "rises in front" must also leave below the frame (y 2500), or its top edge shows.
- The pull-back's glow must be a ring, not a filled square, or it hides the next world.
- The URL pill must be wide enough for the full URL (w 920, size 44 for `youtube.com/@TheMetaverseGuy`).
- Class selectors are shared across scenes: use the Scene methods (they generate unique ids) for hand-written layers too.
- `faster-whisper` needs `KMP_DUPLICATE_LIB_OK=TRUE` on Windows (prep.py sets it).
