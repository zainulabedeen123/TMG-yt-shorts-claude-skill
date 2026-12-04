# Lime Studio: editing guidelines

The rulebook. The measured reference (timings, colours, sound) is in `STYLE_NOTES_reference.md`. Read both before planning.

## 1. What the style is
A talking-head Short that **swaps between a clean grey studio and full-screen dark UI worlds**.
- **Studio:** the presenter sits full body on a light-grey seamless background, with a two-font kinetic caption above him and small product cards beside him.
- **Worlds:** when the sentence names a concrete idea (clients, time, money, risk), the presenter disappears and a dark world acts it out with a believable app interface whose numbers move with the voice.
- **Accents:** two accent colours do all the storytelling. **Lime** means good, growth or yes. **Crimson** means pain, danger or no.

## 2. Format
- 1080 × 1920, 30 fps, 20–60 s. The sweet spot is 25–45 s, one idea per phrase.
- Safe areas: keep captions inside x 70–1010 and y 180–1450, because the bottom 470 px belongs to platform UI. Cards may go lower in the studio, but never under y 1600.

## 3. Pipeline
1. **Cut:** transcribe the recording with word timings, splice the best take of each line, and remove retakes and fillers. Leave no pause longer than 0.35 s: the reference never breathes.
2. **Phrases:** split the script into phrases of 2–7 words. Each phrase gets **one keyword**: the word you would underline (a noun, verb or number, the stressed word). Everything before it is the lead-in serif, and anything after it is the trailing serif.
3. **Scenes:** label each phrase **STUDIO** (personal, opinion, "I/you" lines, setup, conclusion) or **WORLD** (a concrete thing that can be shown as an interface: a number, a list, a process, a danger). Group consecutive WORLD phrases into one world: the reference uses 2–4 phrases per world.
4. **World colour:** choose **green** for the "growth/hustle/yes" side of the story and **crimson** for the "pain/threat/loss" side. One video normally has one of each, in that order (setup → pain → back to studio for the lesson).
5. **Build** the timeline, run the SFX pass, the music bed and the mix (§7), then export.

## 4. Captions: the heart of the style
- **Fonts:**
  - **Serif italic** (Instrument Serif Italic, OFL) for lead-in and trailing words: 46 px studio, 50 px world, sentence case.
  - **Heavy grotesk** (Inter Black / Inter Display Black, OFL) for the keyword: 160–190 px, Title Case, tracking −0.03 em, line height 0.9. Shrink to fit a single line, with a minimum of 120 px. Two words are fine ("Walk Away", "So Hard").
- **Block layout:**
  - the lead-in sits on one line directly above the keyword (gap ≈ 8 px), left-aligned with it;
  - the trailing words sit under the keyword, indented 0–60 px;
  - the block is anchored top-left at x 90–110: y ≈ 240 in worlds, or just above the head in the studio (or centred over the presenter when he is centred).
- **Layering:** in the studio, the keyword sits **behind** the presenter layer and may tuck under the hair.
- **Timing:**
  - every serif word appears on its own spoken onset: opacity 0 → 1 and blur 8 → 0 px over 0.15 s;
  - the keyword lands **on its stressed syllable**: blur 30 → 0 px, grey 50 % → full colour, scale 1.04 → 1.0, in 0.13 s;
  - no bounce and no rotation on captions (bounce lives in the UI, not the type).
- **Reset:** a new phrase clears the whole previous block at once (hard cut, or a 2-frame blur-out). To link two phrases, dim the old keyword to 40 % grey for up to 0.5 s while the next serif starts.
- **Decoration:** at most one per video, under the most important keyword: a hand-drawn **lime wavy underline** that draws on in 0.3 s.
- **Colours:** black `#0E0C0D` / serif `#3A3A3A` on studio; white / serif `#D9D9D9` on worlds.

## 5. Scenes and layouts
### Studio
- Background: a gradient `#EEEDF2` → `#E4E4E6`, plus a soft elliptical contact shadow under the presenter.
- Presenter: a cut-out (matte) layer. Three framings, which change only at phrase boundaries:
  - **wide centred:** scale 0.85, body ≈ 60 % of the height, for "but…" turns and quiet lines;
  - **medium left:** x 35 %, with a card on the right;
  - **medium right:** x 62 %, with a phone or card on the left.
- At each framing change, jump directly (a digital punch) with no tween. Inside a phrase, push in slowly (+2 % over the phrase).
- Side cards (max 1–2 at a time) are dark `#141414` cards with radius 28 and a 2 px lime or crimson border when they carry a verdict. They pop in with scale 0.85 → 1.03 → 1.0 (0.25 s) and live beside the torso, never over the face.
- **Mood drain:** on a "but / however / the truth is" turn, desaturate the presenter to B&W over 4 frames, then restore it on the next keyword.

### Worlds
- **Green:** a `#050A04` base with an olive radial glow (`#1B2514` centre, radius ≈ 70 % of the width) behind the main panel, and a small lime-outlined "● LIVE · LABEL" pill top-left above the caption.
- **Crimson:** a full-frame photo or video of the topic (desk, screen, city, device), blurred about 30 px, darkened to about 25 % and graded maroon (`#40151F` mid-tones, black corners).
- **The main panel:**
  - one large dark card (`#141414`, a 1 px `#2A2A2A` border, radius 32, ≈ 800 px wide) centred under the caption;
  - an optional step header (① ② ③ with lime progress) along its top;
  - two small status pills at the bottom: the left one neutral (white with black text), the right one lime or crimson with the verdict.
- **The interface must be believable and specific:**
  - real-looking names, prices, times and counts;
  - a serif italic for meta text;
  - YES / LATE / REVISION / DECLINED chips;
  - at least one **moving number** per world (counter, timer, %, $ countdown, a ring that overruns).
- **Inside a world:** each new phrase **transforms** the panel (the old content smash-blurs out in 3 frames, and new content flies in with motion blur), rather than cutting to a new layout.

## 6. Transitions (use only these)
| From → To | Recipe | Length |
|---|---|---|
| studio → world | Rack-focus the presenter (blur 0 → 40 px, +5 % brightness), then a **hard cut**, with world elements flying in with motion blur. | 0.2 s + entry |
| studio → crimson (first pain beat) | Rack focus, then a **pixel-block mosaic wipe** (blocks of 40–60 px dissolve top to bottom over 3 frames). | 0.3 s |
| world → studio | A hard cut to the presenter at 40 px blur, which **focus-pulls** sharp. | 0.25 s |
| world → studio (big turn) | A **white overexposure flash**: the studio is blown to near-white and blurred, then resolves. | 0.2 s |
| opening | Frame 0 is a white silhouette of the presenter (matte flash), with the full picture on frame 1. | 1 frame |
| ending | A **hard stop** on the last word's action (tear, stamp, exit pill). No end card and no fade. | 0 |

## 7. Sound
- **Voice:** the whole programme sits at −14 LUFS: dry, close and bright (presence +3 dB at 4 kHz), a 2:1 compressor and a limiter at −1 dBTP. No reverb and no music ducking tricks: the bed is simply low.
- **Music:** a soft, warm, minor-key bed (pads + sparse plucks or keys), 80–95 BPM, with no busy drums, mixed ≈ **20 dB under the voice** (≈ −34 LUFS on its own). It stops dead at the hard end.
- **SFX map:** one per beat, mixed 15–20 dB under the voice.

| Event | Sound | Spec |
|---|---|---|
| every keyword slam | **sub thump** | sine 120 → 40 Hz, 300 ms, soft click transient |
| world entry / exit, UI fly-in | **whoosh / swish** | filtered noise sweeping up 2 → 12 kHz, 0.25 s |
| white flash, opening frame | **impact** | sub thump + a white-noise burst, 0.5 s |
| chip, tag, check, stamp, card pop | **UI blip** | pitched pluck 600–900 Hz (in key: G, B♭, D), 80 ms |
| running counter / timer | **digital ticks** | 10–12 kHz blips, one per value change, very quiet |
| cursor click | **click** | short, dry |
| tear / final action | **rip + shimmer tail** | 0.5 s |

## 8. Look checks (read the contact sheet yourself)
- Every phrase has exactly one heavy keyword, and it is the stressed word.
- The serif words appear one at a time, in sync. Nothing appears before it is said.
- No caption sits in the bottom 470 px. In the studio the keyword never covers the eyes.
- Worlds alternate: no more than 4 phrases in one world, and no more than 3 studio phrases in a row without a card.
- Lime and crimson are used only for meaning, never as decoration.
- At least one moving number per world, and every number on screen is plausible.
- The last frame is an action, not a fade.
