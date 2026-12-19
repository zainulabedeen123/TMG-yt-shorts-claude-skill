# Reference analysis: talking-head UI-card explainer (the Pixel Deck source reel)

Source: 720×1280, 30 fps, 31.85 s, AAC 48 kHz, −14.1 LUFS integrated. A talking-head AI-tool explainer about a consulting-deck tool, ending on a "Comment <keyword>" CTA. Two layouts alternate with hard cuts:
- **Split:** a near-black world with UI motion-graphic cards in the top half, a caption pill in the middle and the presenter in a rounded card at the bottom.
- **Full:** a full-frame close-up of the presenter with the caption lower down.

## Global look
- **Background (split):** `#141414` near-black, a faint square grid (~28 px at 720 ≈ 42 px at 1080, lines ~4% white), and a very faint, blurred, dark-orange spark/rays shape (~8% opacity) behind the title area that slowly turns. In the reference it is the Claude logo; the style uses an original burst.
- **Presenter card:** x 10%–90% (108–972 at 1080), top at 68% (y ≈ 1306), running off the bottom edge; corner radius ≈ 54 px; a 2 px light rim (white ~35%) on the top edge. Chest-up framing: head ≈ ⅓ of the card width, eyes ≈ 230 px below the card's top. The grey studio backdrop of the footage shows inside it.
- **Full close-up:** face ≈ 45% of the frame width, eyes at ≈ 33% of the height; the caption sits at ≈ 69% (y ≈ 1325).
- **No grade or grain;** clean digital look.

## Type
- **Section title:** bold grotesk (SF Pro / Inter Display-like), white, tight tracking (−0.02 em), ≈ 84–96 px at 1080, centred at y ≈ 190–200. Either a word ("Strategy Deck", "Competition", "New Markets", "Board Presentations", "Works with Both") or an app lockup (logo + name: "✳ Claude", " GitHub").
- **App pill** under a title: white rounded pill (radius 18), app icon + black bold name ("PowerPoint", "Excel"), ≈ 34 px.
- **Caption:** geometric sans SemiBold (Plus Jakarta Sans-like), white, ≈ 56 px, on a dark grey rounded box (`rgba(38,38,38,.9)`, radius 14, padding 6×22). 1–3 words, swapped as a hard cut on each new chunk (no per-word animation). y ≈ 1000 (split), 1325 (full).
- **Card UI text:** Plus Jakarta Sans bold navy (`#16233f`) titles, grey (`#6b7280`) sub-labels, 20–34 px.
- **Script sticker:** "Totally Free" / "Comment": a brush italic script (Kaushan-like). On a yellow (`#f7d64a`) box it is black; on the close-up it is white with a soft shadow. The script types in letter by letter.
- **CTA keyword:** "“DECK”" heavy sans black on a yellow box (radius 10), pops with overshoot under the white script word "Comment".

## The character
A small **pixel-art mascot** (≈ 90 px wide at 1080, chunky pixels, 2-tone with dark outline). It perches on a card's top corner. It **hops** between corners (an arc jump of 0.25–0.35 s with squash on landing), **bobs** while idle (2 px, ~2 Hz), and **changes props** for each beat: reading glasses + badge on the ID card, a hard hat when "building", a marker pen when highlighting, sunglasses on "Totally Free", a hammer on the deck, a magnifier on the sources, a phone/banner on the maps. The reference uses Anthropic's Claude mascot; the style draws an original pixel character.

## Shots (reference times)
| # | Time | Layout | Graphics | Motion |
|---|---|---|---|---|
| 1 | 0.00–1.45 | split | Navy ID card ("McKinsey & Company / Consultant", wave pattern), tilted −8° in 3D, mascot with glasses on its corner | card floats; at 1.3 it **flips up and away** (rotateX ≈ 70°, y −200, fades) while the next title drops in |
| 2 | 1.45–4.25 | split | "✳ Claude" title; dark prompt bar types "Compare three markets", orange send button | the cursor moves to the send button and clicks (2.9); an orange **tree connector draws down** and two cards pop up (Strategy: PowerPoint icon + bar chart; Sources: Excel icon + checked rows); the mascot hops to the Sources card |
| 3 | 4.25–8.0 | split | " GitHub" title; browser card (github.com bar, avatar + user, Public pill, repo name, MIT License, green Code button) | the card **enters tilted in 3D** (rotateY ≈ −25°, rotateX ≈ 10°) and flattens in 0.3 s; a yellow **highlighter sweeps** the repo name (4.9–5.4); "Download ZIP" pill drops under the card (6.25); the cursor clicks Code; a yellow "Totally Free" sticker **types in** in script (7.4) with the mascot in sunglasses |
| 4 | 8.0–12.9 | split | Claude prompt bar (empty, slides in), types "Which city grew fastest?"; a "U.S. Census 2010–2020" table card | a click sends; the table card unfolds under the bar; each row's name, bar and value fill in, bars grow (10.5–11.5); green checks pop one per row (11.5–12) |
| 5 | 12.9–16.4 | split | "Strategy Deck" + PowerPoint pill; a stack of 3 slide sheets ("Phoenix Grew Fastest", bars, source line) | the stack **rises** (0.25 s); bars grow; the cursor draws a **selection box** with handles around the chart (14.3); a bar recolours to green (14.8) |
| 6 | 16.4–18.6 | split | "Source Sheet" + Excel pill; a green-header spreadsheet ("Market Sources.xlsx": City / Growth / Source) | the deck **slides out left** while the sheet **slides in from the right**; cells type in; the cursor clicks each "Census" link; the Source column is boxed in green and checks pop |
| 7 | 18.6–22.45 | full | — | hard cut to the close-up for the "and if it can't find reliable data…" sentence |
| 8 | 22.45–24.5 | split | "Competition"; a "Competitor Analysis" table (Brand A / Brand B × Delivery / Pickup) | green checks and a red dash **pop one by one** on the words |
| 9 | 24.5–25.25 | split | "New Markets"; a map card (streets, river, park) | the table slides out left, the map slides in from the right; two pins drop with name tags |
| 10 | 25.25–26.75 | split | "Board Presentations"; a navy "Board Briefing / Market Expansion" slide card | slides in from the right; a yellow "In Minutes" tag pops under it |
| 11 | 26.75–28.9 | split | "Works with Both"; app tiles "Claude" and "Claude Code" | tile 1 pops (27.0), its check (27.75); tile 2 slides in beside it (28.0), its check (28.25) |
| 12 | 28.9–31.85 | full | "Comment" (white script) over "“DECK”" (yellow box) | hard cut to the close-up; "Comment" + DECK pop at 29.9 and hold to the end |

## Transitions and motion rules
- Split ↔ full is always a **hard cut** on a sentence start.
- Between beats in the split layout: the title **swaps** (old fades/blur up 0.15 s, new drops in from −30 px with blur, 0.3 s), the card either **flips away in 3D**, **slides out left while the next slides in from the right** (0.35 s, power3), or the new card **enters tilted in 3D** and settles.
- Card entrances: scale 0.9 → 1 with y +40 → 0 and a little rotateX, power3.out 0.35–0.45 s; cards cast a soft shadow (0 20px 40px rgba(0,0,0,.45)).
- A black macOS **cursor** moves along eased paths and clicks with a squash.
- Every element lands on its word (≈ 0.05–0.15 s before).

## Sound
- **Music:** a light, soft lo-fi bed (≈ 103 BPM, warm keys and a soft kick) far under the voice (≈ −30 dB vs. voice −16), steady to the end.
- **SFX:** soft UI clicks on cursor clicks and send buttons, light pops on cards and checks, short whooshes on slides and flips, a quick typing patter under typed text, a marker squeak on the highlighter, a tiny "boing" on mascot hops, a pop on the CTA.
- Loudness −14 LUFS.

## Production notes
- Every card is drawn UI (HTML/CSS mock-ups of the apps), not screenshots; logos and app icons are the real ones.
- The script's nouns become the section titles; the captions carry every word.
