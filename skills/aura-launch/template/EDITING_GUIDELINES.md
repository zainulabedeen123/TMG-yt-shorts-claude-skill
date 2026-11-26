# Aura Launch: editing guidelines

Read this before every build. The reference reel is analysed in `STYLE_NOTES_reference.md`; use it for every timing, size and colour.

## 1. What the style is
A **SaaS / product launch video** driven by a calm voiceover. It is 100% motion graphics on a **white world**.

- **The aura:** a soft gradient made from orange, red-pink, magenta, violet and periwinkle melting into white. It appears as giant gradient words, a cloud behind white text, a pill, full-frame backgrounds, a glow frame around product screens, a sphere and bar charts.
- **Reeded glass:** vertical fluted strips over every aura cloud and aura background.
- **Type:** one geometric sans (Urbanist), Semibold 600, tracking −0.05 em, black `#1f1c20` on white, white on aura. Letters arrive one by one out of a tinted blur.
- **Motion:** soft and expensive. Out of blur, `expo.out`, no bounce, no shake, a constant slow push-in. Scenes end by **morphing** into the next thing (word → cloud → pill → dash, "o" → sphere, cards spiral in, zoom-out to a URL bar) more often than by cutting.
- **Sound:** an airy pad intro; a half-time beat drops on the product name; the beat stops under some lines. Soft air whooshes, ticks while typing, a toggle click, a glass chime on the logo and a shimmer on the stat.

## 2. Formats
The design is native **16:9** (the reference is 1920 × 1080). Every recipe lays itself out from the frame size, so one build script renders all formats:

| `--fmt` | Frame | Use |
|---|---|---|
| `long` | 1920×1080 | Default. Website hero, YouTube, X, LinkedIn, Product Hunt |
| `short` | 1080×1920 | Reels / Shorts / TikTok. Lists stack on top of cards, clouds go tall |
| `square` | 1080×1080 | Feed posts. Works, but it was not checked frame by frame |

Coordinates are frame pixels. `A.W`, `A.H` and `A.tall()` tell a recipe where it is.

## 3. Pipeline
1. **New project:** `python "<skill>/scripts/new_project.py" "<folder>"`.
2. **Brand:** fill `brand.json` (`name`, `domain`, `logo` = path to an SVG/PNG in the project, or empty for the generic mark). Drop optional real media in:
   - `assets/img/screens/`: `phone.png` for the hero phone, and `<feature>.png` (e.g. `tickets.png`) for the feature card;
   - `assets/img/creatives/`: any number of images for the card ring, the wall, the grid and "Generating";
   - `assets/img/photos/`: `desk.jpg` for day/night, `phone_desk.jpg` for the desk shot.
   
   Anything missing gets a drawn placeholder.
3. **Prep:** from the project folder, run `python tools/prep.py "<voiceover>"`.
   - It writes `assets/voice/voice.wav`, levelled to −18 LUFS with one plain gain. There is no denoise, gate or EQ.
   - It writes `assets/words.json` and prints every word with its index.
4. **Plan:** split the script into phrases and give each one a recipe (§5). Show the user a short beat table first if this is their first video in this style.
5. **Build:** rewrite the SCENES section of `tools/build.py`, then run `python tools/build.py . --fmt long` (or `short`).
6. **Music:** `python tools/music.py assets/music/bed.wav <DUR> --drop <product-name time> --stops <a,b> --break <start-end> --end <URL time>`.
7. **Check:** `npx hyperframes check --json` must report **zero errors**. These warnings are expected:
   - `line_unread` on the creatives' small captions;
   - `text_below_floor` on placeholder UI text;
   - one contrast warning on white text over the aura;
   - `first_frame_empty`, because the giant word rises from nothing at 0 s, as in the reference.
   - in 9:16 only, `outside_safe_zone` on cards that bleed off the frame on purpose (ring, wall, autopilot); keep words and the URL inside the safe zone.
8. **Look:** snapshot the middle of every scene and 0.2 s after every morph (`npx hyperframes snapshot . --at ...`), tile them into a contact sheet, and read it yourself (§7).
9. **Render** (in the background; never edit the project while it renders): `npx hyperframes render --fps 30 --quality delivery -o ../render.mp4`. The reference is 30 fps; use `--fps 60` if the user asks for it.
10. **Finish:** `python tools/finish.py ../render.mp4 "../<name>.mp4"` brings the mix to −14 LUFS with one linear gain. Make a 2 fps contact sheet of the final file and review it.

## 4. Timing rules
- Get times from the voice: `A.wi(i)` is word *i*'s start minus 0.06 s; `A.wt("word", after)` finds a word by text.
- The reference lets the visuals trail the voice a little on the opening (the giant word needs ~0.5 s on screen). Everywhere else, things land on their word.
- Scenes **butt-join** (the next `t0` = the previous `t1`). Most beats are 1.5–3.5 s. The hook (`hero_cloud`) needs at least 2.2 s.
- **The beat drop goes on the product name** (`meet_logo`). Hard-cut into that scene.
- If the voiceover is wall-to-wall, add 0.4–0.9 s of silence between sentences (the reference breathes). Cut only at silences, and never cut inside a word.

## 5. Beat catalogue (`tools/beats.py`)
| Recipe | Reference beat | Use it for | Notes |
|---|---|---|---|
| `hero_cloud(s, word, t, line1, t1, line2, t2, t_gone)` | 0–2.6 "You built something" | The hook | The giant aura word rises from the baseline, collapses into a reeded cloud with white type, squeezes into a pill, then a dash. `word` is 1 word of ≤ 5 letters. |
| `hero_device(s, title, t, icons, screen, t_out)` | 2.6–4.9 "a business" | Introducing the product or the user's world | Dots rise, the aura wipes down, a phone (`screens/phone.png` or a placeholder) rises, and glass emoji tiles float around it. Keep it 1.3–2.5 s. |
| `card_ring(s, lines, tags)` | 4.9–7.1 "an idea worth knowing about" | Audiences, use cases, "for everyone" | 12 creatives + 5 tag pills drift around the centre line. Pair it with `exit="collapse"`. |
| `hero_globe(s, word, t, t_globe, cities)` | 7.1–10.4 "Now… the world" | Reach, scale, global, "everyone" | The giant word's "o" becomes the aura sphere; city pills orbit it. The word needs an "o" (else the middle letter is used). |
| `meet_logo(s, t_meet, t_logo)` | 10.4–12.2 "Meet Holo" | The product reveal | **Beat drop here.** It uses `brand.json` for the logo. |
| `launch(s, typed, t_type, t_out, url, flyer)` | 12.2–15.3 "drop in your website" | Onboarding: "paste your link / connect / upload" | A huge frosted pill types, zooms out to a URL bar, a flyer emoji jets past and the bar fills. Keep `typed` ≤ 10 characters in 16:9 and ≤ 8 in 9:16. |
| `feature_list(s, items, kinds)` | 15.3–21.3 "Ads, socials, emails, SEO" | 3–5 features | Each spoken item turns black, the dot slides to it, and the card scrolls to its screen. Placeholder kinds: tickets, chat, inbox, reviews, dashboard, search. |
| `autopilot(s, label, t_on)` | 21.3–23.7 "on autopilot" | "Automatic", "always on", "hands-free" | The big grey toggle flips green beside the label; a wall of creatives rushes in. |
| `day_night(s, lines)` | 23.7–26.2 "all day, all night" | 24/7, "while you sleep" | A monitor on a desk; the room grades to night on line 2. Pair it with `exit="shrink"`. |
| `wheel(s, items, steps)` | 26.2–28.6 "testing, learning, optimizing" | Lists of tasks the product does | An iOS picker. Use 6–9 items and one step per spoken verb. |
| `grid_build(s, t_three, t_grid)` | 28.6–30.7 (pause) | Output, volume, "it makes things" | 1 → 3 → a 3 × 2 mosaic. A good filler over a pause. |
| `generating(s, word, t, flips)` | 30.7–31.7 "it finds what works" | "-ing" verbs of the product | A word plus a flipping thumbnail, 3–4 flips. |
| `creative_wall(s)` | 31.7–35.2 "does more of it" | Scale, abundance | The camera pans diagonally through a wall of creatives. |
| `desk_phone(s, title, rows)` | 35.2–37.7 "while you focus on building" | "You do X, we do Y" | A top-down phone on grid paper with a task list (or `photos/phone_desk.jpg`). |
| `title_icons(s, words)` | 37.7–39.7 "chief marketing officer" | The positioning line | Words build and re-centre, with 3D icons slotted between them. Keep to 3–4 words. |
| `counter_bars(s, start, end, t, suffix)` | 39.7–41.1 "grows it" | The proof number | A Bold rolling counter over rising aura bars. Keep the count short (1–2 s). |
| `end_url(s, url, t, logo=False)` | 41.1–44.6 "Try Holo now" | The CTA | The URL types itself with grey ghost letters. Hold for ≥ 2 s. |

Scene exits (`A.Scene(..., exit=...)`): `fade`, `zoom`, `left`, `shrink`, `collapse`, or `None` (hard cut). Most recipes already morph out on their own; add an exit only where the table says so.

## 6. Writing for the style
- On screen go **key words only**: the hook, the noun, the list, the stat, the URL. Never caption every word.
- Lists are 3–5 single words ("Tickets, chats, emails, reviews").
- The positioning line is 3 words ("Chief Marketing Officer" → "Your support team").
- Use the **user's own wording and product name** (fix the transcript's spelling: "BrightDesk" → "Brightdesk").

## 7. Look checks (contact sheet)
- The giant words have crisp edges, a blue rim, a pink-magenta body and orange where strokes are thick. If they look like a blur, the filter's `blur` is too big for the font size.
- The cloud and pill are clean: no slivers at the strip edges, and the white type is readable.
- Nothing touches the frame edges except cards that are meant to bleed (ring, wall).
- The list text never touches the card (`feature_list` fits the font for you; check long words).
- The colour is the aura only. No other accent colours, apart from the green toggle and the brand's logo.
- In 9:16, check `feature_list` (list on top, card below), `launch` (the typed word fits) and `title_icons` (it shrinks to fit).

## 8. Traps already hit
- **HyperFrames lint flags tweens of `left`, `top`, `width` and `height`.** Use transforms (`x`, `y`, `scale`), as the recipes do.
- **Reeded content is duplicated once per strip.** Animate what is inside the glass through a **class**, never an id. An id only reaches the first copy.
- **Morphing pills belong outside the glass.** Rounded ends inside the strips get cut into slivers.
- **The aura text filter maps blur depth to colour.** `crisp=True` keeps the letter silhouette (giant words); `crisp=False` lets the glow bleed (bars). Scale `blur` with the font size (about 0.024 × fs).
- **Letter-spacing in `em` must be declared on the element that has the font-size** (`.t` does it). Declared on `#root` it is computed at 16 px and inherited as under 1 px, so the type silently loses its tight tracking and looks plain.
- **Headless Chrome draws a variable font at its default weight** unless the axis is set. The engine adds `font-variation-settings: 'wght' N` next to every inline `font-weight` (`_wght()` in aura.py). Keep weights inline, not in new CSS classes without the axis.
- **Widths are measured without kerning** (`A.tw`), because every letter is its own `.ch` span in the browser. Measuring with kerning made icons and toggles collide with words.
- **`background-clip: text` must sit on the `.ch` spans, not on the parent.** With transformed inline-block letters, a parent-level clip draws nothing.
- **Big text sizes are big.** At 1920 wide the reference uses about 175 px for white words on the cloud, 185 px for the feature list, 150 px for "Generating"/"Autopilot"/"Meet", 115 px for the end URL, and 880 px for the giant word. Measure with cap height, not from scaled crops.
- **Installing analysis packages** (librosa) can upgrade numpy to 2.x and break torch / faster-whisper on this kind of machine. Keep numpy < 2.
- Python on downloaded reference files: `-I` (and `-E`) hide the user site-packages where torch / faster-whisper live on this setup. Use `python -P` (safe path: the script folder is not imported from), and keep the analysis scripts outside the download folder.
