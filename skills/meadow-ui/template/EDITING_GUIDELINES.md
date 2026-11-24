# Meadow UI: editing guidelines

Read this before every video in this style. The reference analysis is in `STYLE_NOTES_reference.md`.

## 1. What the style is
- **A voiceover-driven, 100% motion-graphics video.** No cutout presenter on screen: the story is told by interface.
  - macOS windows (dark and light)
  - a Dock
  - a Dynamic-Island status pill
  - a mouse cursor with halftone-dot click ripples
  - phone screens, frosted tiles, notifications, comments
- **It all floats on a sky-and-meadow wallpaper.**
- **One caption** sits at the top and builds word by word as the words are spoken.
- **The presenter appears only as UI:**
  - the avatar circle in the hook;
  - optionally, a phone preview playing their clip in the editor beat;
  - the end-card avatar.
- **Every claim is *shown* as an interface doing it.**
  - "it opened Gmail": a Gmail window opens.
  - "copied a code": the code gets selected and a Copied pill pops.
  - "connect X": the cursor clicks Connect and it turns green.

  This is the core of the style. When planning a line, ask: *what would the computer screen look like if this sentence were happening?*

## 2. Formats
| | Short (Reels / Shorts / TikTok) | Long (YouTube 16:9) |
|---|---|---|
| Canvas | 1080×1920 | 1920×1080 |
| Caption | top y 262, 48 px, max width 972 | top y 74, 46 px, max width 1500 |
| Stage box (main UI) | x 54, y 560, 972×1140 | x 330, y 222, 1260×800 |
| Tiles / phone grids | 2 columns | 4 columns |
| Island pill | y 150, caption moves to y 290 | y 26, caption at y 128 |
| Wallpaper | 1080×2700 (pans vertically) | 2400×1700 |

- The same build script renders both: `python tools/build.py . --fmt long`. Recipes place themselves from the layout tokens `M.L`.
- When you place something by hand, write both numbers: `x = 54 if SHORT else 330`.
- **Long-form videos (3+ minutes).** Build in chapters of 45–90 s: one project folder per chapter, each with its own slice of the voice (`ffmpeg -ss/-t`) and its own `words.json` from `prep.py`.
  - Render each chapter, then join them: `ffmpeg -f concat -i list.txt -c copy`.
  - The hook runs only in chapter 1; the end card only in the last.
  - Between chapters, use a whip, or a fade on black with the chapter title as the caption.
- **As inserts in a talking-head long-form edit:** render a beat (e.g. 6–15 s) in `long` format and cut it over the A-roll. The voice still drives the captions and timing.

## 3. Pipeline (run every command for the user)
1. **Prep.** `python tools/prep.py "<voiceover>" --fmt short|long [--clip "<talking head>"] [--avatar "<photo>"]`
   - It prints every word with its index. Keep the user's voice processing: no denoise or gate.
   - It makes the wallpaper and the sound kit.
2. **Collect real material.** Screenshots of everything the script names (articles, sites, profiles, products) go in `assets/img/`, and real logos in `assets/img/logos/`.
   - Capture public pages yourself at 1200–1400 px width, hiding cookie banners locally (never accept them).
   - Anything you have to recreate (a chat, an inbox, a code) gets an "Illustration" pill on screen and goes in the hand-off.
3. **Plan.** Split the script into sentences, and give every sentence one beat from the catalogue (§5).
   - For a first video in this style, show the user a short beat table before building.
4. **Write `tools/build.py`.**
   - Start from `build_example.py`.
   - CAPTIONS: one `say()` per sentence, or per clause in long sentences, with the user's exact wording and 1–2 blue words.
   - SCENES: one `M.Scene` per beat, filled with recipes from `beats.py`.
5. **Build:** `python tools/build.py .`. It prints the scene/caption/SFX counts and the music cut list.
6. **Music:** `python tools/music.py assets/music/bed.wav <DUR> --cuts <printed cuts>`. This is a placeholder bed; swap it for a licensed track if the user has one, at volume 0.12–0.16.
7. **Check:**
   - Run `npx hyperframes check --json`. Errors must be zero.
   - The expected warnings are: overlapping tweens on cursor/scene props, safe-zone notes for the TikTok right edge, and small UI labels under 28 px (window titles and sub-labels are texture, as in the reference).
8. **Look:**
   - Run `npx hyperframes snapshot --at <middle of every beat>,<0.15 s after every whip> --no-end` and read the contact sheets.
   - Fix what §8 lists.
9. **Render:** `npx hyperframes render --fps 60 --quality delivery -o ../render.mp4` (about 3 min for 1 min of video). Then run `python tools/finish.py ../render.mp4 "../<name>.mp4"` to reach −14 LUFS.
10. **Review the final file.** Make a 2 fps contact sheet (`ffmpeg -vf fps=2,scale=200:-1,tile=10x3`) and read it. Confirm the loudness.
11. **Hand off:**
    - the file path, length and loudness;
    - the beat table;
    - every illustration/recreation and placeholder (the synthesised music, the procedural wallpaper if used);
    - what you did not check (you cannot listen: ask the user to watch it with sound).

## 4. Captions (the spine)
- `M.caption(i0, i1, text, ...)`, or `say(text)` with a running pointer as in the example.
  - The text's word count must equal the spoken words (whisper splits/merges are rare). If they differ, the times are spread evenly.
- **Timing:** each word appears 0.06 s before it is spoken.
  - It blur-ins from the right; the line re-centres as it grows, and wraps onto new lines below.
  - It is measured with the real font file, so the layout is exact.
- **One sentence per caption.** Split sentences longer than ~14 words at a clause.
  - The caption stays until the next one starts, or until its scene whips; then it whips away with the scene.
- **Blue:** one or two key words per sentence, as indices within the caption: `blue=(3,)`. They are names, numbers and the word that carries the point.
- **Dark stage:** `theme="dark"` (white text). On the sentence that crosses the curtain lift, add `flip=<curtain end - 0.13>` so it turns dark text when the meadow appears.
- **CTA line:** `fs=60 (short) / 56 (long), weight=600`, with the keyword(s) in blue.
- **When an island pill is on screen,** captions move down to `CY_ISL` (290 short, 128 long).

## 5. Beat catalogue (beats.py) - pick per sentence
| Recipe | Use when the line... | Notes |
|---|---|---|
| `hook` | opens the video | Dark stage. A white dot drops and bounces, then grows into the avatar. Three tiers: small lead line, huge bold hero words with a blue shimmer, small line with an icon. Every line re-centres as words arrive. Avatar shrinks into the island; **curtain lift** at the scene end. Keep it ≤ 4 s |
| `island` | an app/agent is "doing something" across scenes | Status pill with a spinning sparkle; `swaps` change its text on the words ("Opening Gmail…") |
| `composer` | someone gives an AI instructions / files | Dark chat window: greeting, files dragged up from the meadow as chips (drop ripple), prompt typed, optional send click |
| `connect` | connecting, enabling, installing, approving | Dark Settings list. The cursor clicks the target row's button: coral row ring, ripple, the button turns green with `done_text`. Multiple targets allowed |
| `dock_remove` | removing, uninstalling, "without X", "only what it needs" | Dock slides up, tooltip, right-click menu, highlighted item, the icon lifts and dissolves in a halftone puff, the Dock closes the gap |
| `browser` | citing an article, site, post, report | **Real screenshot** in a browser window, optional scroll, highlight box, source pill ("Brave · Aug 20, 2025") |
| `hidden_text` | something invisible / hidden / injected | Page with white-on-white text; the cursor drag-selects and it appears highlighted |
| `chat` | a conversation, DM, support bot, prompt reply | Message bubbles popping in on their words |
| `tiles` | a list of 2–4 things, features, stats | Frosted tiles. Kinds: `stat` (counter), `image` (pixel reveal), `word` (letter colour wave), `morph` (gooey Apple morph), `list` (rows on dark, mono), `chat`, `phones3d` |
| `phone_grid` | "every X in this video", examples, looks, variations | Phone screens with pixel-block reveals, label pills, optional combo pill |
| `look_picker` | choosing, options, comparing | Light "Choose a look" window; cards build one by one, the cursor picks one: ring, check badge, the others blur |
| `editor` | anything about the voice, timing, "every word", the presenter speaking | Phone playing the presenter clip in sync with the voice, bold 2-word captions with the active word in blue, timeline with word chips, real waveform and a red playhead |
| `layers` | "every piece / layer", "it reads all of it", what's inside | The card tilts into 3D and explodes into labelled layers (custom art per layer), optional collapse |
| `toggles` | settings, permissions, rules, "make it ask first" | Light settings rows; switches flip exactly on their words |
| `file_menu` | downloading, installing, opening files | Finder window, right-click menu, picked item, optional preview window (code) |
| `comment_cta` | the comment CTA | IG-style post. The comment sheet slides up, keyword(s) typed, the cursor clicks Post, the comment lands with a heart, optional notification and reply chips |
| `endcard` | the last 2 s | Black, avatar with blue halo, handle builds letter by letter |

**Pacing.**
- One beat per sentence; a long sentence can hold one beat with 2–3 internal steps (window cross-morphs, as in the example's "click" scene).
- New visual information every 1–2 s. The cursor or a pop should be doing something nearly all the time.
- Scenes last 3–8 s.

## 6. Scenes, transitions, wallpaper
- `M.Scene(name, t0, t1, enter=, exit=, bg=)`. All times are absolute.
  - **Whip** (the default between scenes): `exit="whip"` on scene A; scene B gets `t0 = A.t1 - 0.2`. The whip starts at `A.t1 - 0.34`, with horizontal motion blur up to 70 px, and the caption whips with it.
  - **Curtain:** `hook` exits with it. The next scene starts at `t0 = hook.t1 - 0.35` with `enter=None`.
  - **Fade** (blur in/out): use it for gentle sections and inside long-form chapters.
  - **Iris:** the last content scene (`exit="iris"`) dims to black. The end card starts 0.2 s before.
- Inside a scene, swap windows with `bout(old, t)` and `bin(new, t + 0.05)`: a window cross-morph. Never cut hard inside a scene.
- **Wallpaper:** `M.wall(t, frac)` re-frames on every whip (0 = most sky, 1 = most meadow).
  - Alternate high and low (0.3 → 0.55 → 0.35 → 0.65 …) so each scene sits on a different crop.
  - The hook sets the first key with blur, and the curtain sharpens it.

## 7. Motion and sound rules (already built into the engine; keep them when you hand-write)
- **Entrances:** blur 14–18 px → 0, scale 0.94 → 1, y +20–40 → 0, 0.45–0.55 s, `expo.out`. Pops (chips, bubbles, badges) use `back.out(2.2)`.
- **Exits:** blur out 0.25–0.3 s, `power2.in`.
- **Cursor:**
  - It always arrives (`cursor()`) 0.5–1 s before its first click and glides 0.35–0.6 s between targets.
  - A click squashes it and fires a blue halftone ripple, unless it's a right-click or a drag pickup.
  - It leaves (`curOut`) before the next window.
- **Typing:** 22–30 characters/s with a caret, plus the typing SFX trimmed to length.
- **SFX:** auto-added by the recipes.
  - click on clicks, shimmer on ripples, whip on whips, swoosh on curtain and sheet;
  - pop on entrances, tick on small changes, puff on dissolves and pixel reveals;
  - chime on success, drop on file landing, toggle on switches, count on counters;
  - notify on banners, heart on likes.

  Hand-placed actions need their own `M.sfx(name, t, vol)`. Keep it soft: volumes 0.2–0.55.
- **Mix:**
  - voice at 1.0 (the user's processed voice, −16 LUFS);
  - music 0.12–0.16, ducking briefly at each whip;
  - SFX as above;
  - final −14 LUFS with `finish.py`. The reference measures −14.1 LUFS, near mono.

## 8. Look checks (fix before rendering)
- Text over text: a caption colliding with an island or a window title. Move the caption (`y=`) or shrink the window box.
- Windows clipped by the frame edge; menus and tooltips clipped (`dock_remove` clamps the menu, so check hand-placed ones).
- A glass tile blurring the content under it before its pixel reveal. Pixel tiles must not use `backdrop-filter`; the engine handles this, so keep it that way in new kinds.
- Caption lines longer than three lines: split the sentence.
- Pixel reveals that never resolve, which means the canvas size doesn't match the element.
- Dead air: more than 2 s with nothing new on screen.
- Lingering source pills after their browser leaves: pass `t_out` to `browser()`.
- The end card's handle must stay on screen at least 2 s.

## 9. Traps already hit (don't repeat)
- **Caption glide durations must not overlap the next word's tween.** The engine clamps them to the gap; keep that if you edit `_write_captions`.
- **Hook words:**
  - re-centring animates the outer `.{id}-o` wrapper;
  - the blur-in animates the inner word span;
  - never put both on the same element.
- **A `fromTo` with `immediateRender: true` sets its start state at time 0.** Use it for things hidden until they arrive. For later changes to visible things, use `tl.to`/`tl.set`.
- **`backdrop-filter` on a transparent box still blurs what's behind it.**
- **Elements added beside a window** (like the connect list) must set their own text colour: they don't inherit the window theme.
- **Gooey morph:** circle offsets ≤ 1.3 r, or the blobs separate instead of fusing; the radius is capped by the tile width.
- **Footage in the editor phone:** `data-media-start = t_in + media_offset`. For a trimmed clip that starts at S seconds of the voice timeline, pass `media_offset=-S`.
- **Don't run a render while editing that project's files.** Renders read the compositions while capturing.

## 10. This style is its own look
- Don't mix in Red Italic, Electric Blue or other TMG styles: no glowing hero words, no cutout presenter, no black worlds.
- Colours:
  - accent blue #3a7bf2, pink #e8266e, green #34c759, coral #e0704f;
  - ink #1d1d1f on light, white on dark;
  - dark windows #262624.
- Type: Inter (shipped in `assets/fonts`, OFL) at the Display optical size, as a stand-in for SF Pro.
