# Reference analysis: "Not every client is worth saying yes to" (Instagram reel, a video editor's freelancing tip)

The reel itself is not stored in the skill. This file describes it in words and numbers, measured frame by frame (15 fps strips around every transition) and from separated audio stems (HTDemucs).

## The file
- 1080 × 1920 (9:16), 30 fps, 27.1 s, H.264 + AAC 44.1 kHz stereo.
- Mastered to −14.2 LUFS integrated, LRA 3.1 LU, true peak −0.8 dBFS.
- One continuous talking-head performance (≈ 170 wpm, no pauses longer than 0.5 s), with 7 real scene changes (cuts/min 15.5). Most of the rhythm comes from captions and UI, not from cuts.

## What it is
- A **talking-head explainer** that alternates between two kinds of scene:
  1. **Studio:** the presenter, full body, seated on a bar stool against a seamless light-grey studio. Kinetic captions sit above or beside his head, and small UI cards float next to him.
  2. **UI worlds:** the presenter is gone and a full-screen dark world shows a product-style interface that acts out the sentence (an inbox, a kanban board, a capacity gauge, a time tracker, a chat, an invoice). The captions continue at the top-left in the same type system.
- The voice never stops. The picture swaps between studio and world on the sentence's key idea, then swaps back for the next personal point.
- The presenter looks like a clean cut-out (a white silhouette flash on frame 0 exposes the matte), placed on a synthetic grey gradient. Framing changes are digital: scale and x-position jump between phrases.

## Look

### Studio
- **Background:** a soft vertical gradient, `#EEEDF2` at the top to `#E4E4E6` at the floor, with a faint soft contact shadow under the stool. No texture, no vignette.
- **Presenter scale:**
  - wide: the full body is about 62 % of the frame height, with the head near y ≈ 25–30 %;
  - medium: the body is about 75 %.
- **Presenter position:** centred, or pushed to x ≈ 35 % / 60 % to make room for a card on the other side.

### Dark worlds
- **Green "Live inbox" world:** near-black `#050A04` with a soft olive radial glow (`#1B2514` → `#0E1509`) behind the panel. Used for "yes to every client / project / type of work" (growth, hustle).
- **Crimson world:** a heavily blurred, darkened photo of a work scene (editor's desk, a monitor showing text) under a crimson-maroon grade (`#291111`/`#40151F` mid-tones, black corners). Used for the pain points: time, unrealistic expectations, working so hard, no profit.

### Accent colours
- **Lime** `#C7FF36`: positive states, progress, checkmarks, "YES" pills, a wavy underline, active steps.
- **Crimson** `#DF2056`: warnings, "LATE", "REVISION", over capacity, negative money, the DECLINED stamp.
- **Paper** `#FBFDF2`: receipts and light cards on dark.
- **Text:** black `#0E0C0D` on studio, white on dark.
- **Card surfaces:** near-black `#141414`–`#1D1D1D`, 1 px `#2A2A2A` border, radius 24–32 px; light cards white with a soft shadow.

### Type (the signature)
- **Lead-in serif:**
  - a high-contrast condensed **serif italic** (Instrument Serif / Editorial New Italic class), lowercase sentence case, 44–52 px;
  - it carries the connecting words ("So, I used to think saying", "not every client is", "and which ones to");
  - colour: `#3A3A3A` on studio, `#D9D9D9` on dark.
- **Keyword slam:**
  - a heavy grotesk (Inter Display Black / Helvetica Now Display Black / Neue Haas Black class), **Title Case**, 150–190 px, tracking about −0.03 em, black on studio and white on dark;
  - each phrase has exactly one: Yes, Client, Project, Every, Grow, Beginning, Experience, Realize, Worth, Time, Unrealistic, So Hard, Profit, Skills, Freelancer, Yes, Walk Away.
- **Trailing serif:** after the keyword, the rest of the phrase continues in the small serif italic **under** the keyword, indented (e.g. "type of work", "taking", "expectations", "is learning", "you develop").
- **Layout of a caption block:**
  - the lead-in line sits about 10 px above the keyword's cap height, left-aligned to the same x;
  - the block is anchored top-left (x ≈ 75–110 px, y ≈ 230–330 px on dark worlds; on studio it sits just above the head, y ≈ 300–550 px);
  - it is either left-aligned at x ≈ 110 or centred over the presenter;
  - the keyword can overlap the top of the head slightly (behind the hair: the text sits behind the presenter layer).
- **UI type:** a clean grotesk (Inter/SF Pro) at Semibold–Bold, with the same serif italic for meta lines ("$1,200 · 2 weeks", "logged this week", "rev 3", "this project · quoted 6:00:00").

## Beat table (reference timing)
| Time (s) | Scene | Voice | What happens |
|---|---|---|---|
| 0.00 | studio wide | "So," | Frame 0 is a white silhouette flash, then the presenter appears. The serif types word by word. |
| 0.7–1.9 | studio, presenter right | "I used to think saying **Yes**" | A phone (lock screen "9:41", olive wallpaper) swings in from the left with a slight 3D tilt. Notifications stack in, and a black pill counter "23 → 27 requests" ticks up under it. "Yes" slams in from blur. At 1.6 the presenter starts to defocus. |
| 1.93–2.0 | → green world | "to every **Client**" | The presenter blurs fully (rack focus, 3 frames), then a **hard cut** to the green world. Four white request cards (avatar, title, price in serif, lime "YES" chip) fly in, stacked and rotated ±4°, under heavy motion blur. A cursor clicks YES on each. "Accepted all ✓" lights up, and the avatar row counts "+8". |
| 2.73 | green | "every **Project**" | The old cards smash-blur out. A step header (Inbox ✓ → Board 2 → Capacity 3) advances, and the kanban "To do 4 / Editing 5 / Review 3" fills with cards: thumbnails with play icons and YES / LATE / REVISION tags (rev 3, rev 5 in the serif). Pills: "Active projects 12", red "⚠ 0 free days". |
| 3.5–4.9 | green | "and **Every** type of work" | Step 3 Capacity. Service tags (Captions, Ads, Podcasts, Thumbnails, Reels, Logos, 3D…) drop into a glass jar that fills olive, then turns crimson. A gauge needle swings 87 % → 140 %, a red ⚠ appears, and the pill reads "Over capacity". |
| 4.97–5.4 | → studio medium | "was the best way to **Grow**" | Cut to the studio with the presenter fully blurred, then a de-blur in about 0.25 s (focus pull). The serif types in. "Grow" slams. At 6.0 "Grow" turns grey (dimmed) as the next line starts. |
| 6.3–8.0 | studio, presenter left | "And honestly, in the **Beginning**" | A dotted S-curve path draws on the right: "First client" → "First invoice" → an avatar ring "You are here" → "LVL 1" → "Pro". A lime trail fills along the path. |
| 8.0–9.4 | studio | "it does help you gain **Experience**" | The old block fades and blurs out. An XP bar "LVL 1 Beginner 242 XP" fills lime, then becomes "LVL 4" with icons (play, $). |
| 9.5–10.0 | studio wide | "But" | The presenter sits smaller and centred. The **colour drains to B&W** over about 0.15 s on "eventually" (a mood shift), and the frame pushes in slowly. |
| 10.4–10.9 | studio B&W | "you **Realize**" | The slam. Colour returns at 10.9. |
| 11.0–12.7 | studio, presenter left | "not every client is **Worth** taking" | Three dark request rows (Brand film, "Quick logo", Unpaid trial) sit on the right. Two get crimson tags and collapse to "3 → 1". A **lime hand-drawn wavy underline** draws under "Worth". |
| 12.5–12.9 | → crimson | "Some projects" | The presenter blurs out (rack focus, 0.25 s), then a **pixel-block wipe** (blocky mosaic dissolving top to bottom, about 3 frames) reveals the crimson world. |
| 12.9–14.6 | crimson | "consume way too much **Time**" | A ring counter "4 h → 37 h logged this week": the lime arc is "quoted 6h", and the crimson arc overruns it. "Coffee ×1 → ×6", a battery drains 60 % → 8 %, the week strip M–S fills crimson, and "Last seen 3:12 am". The numbers tick every frame. |
| 15.0–17.0 | crimson | "some clients have **Unrealistic** expectations" | A chat card "New client · online" with bubbles: "Can it look like a Marvel trailer?", "Budget is $20", then a crimson "Need it by tomorrow 9am". Red flags pin around it. Bars: Expectation (lime, full) vs Budget (crimson sliver). "Revision #1 → #9" counts. |
| 17.2–18.9 | crimson | "and sometimes you're working **So Hard**" | The chat collapses into a timer card "● Working… 31:01:48" counting fast ("this project · quoted 6:00:00"). Crimson "Revision #10…#13" tags and a white "Small change" tag pile in, rotated. |
| 19.0–20.3 | crimson | "barely making any **Profit**" | An invoice receipt (paper, zig-zag bottom edge) "Project fee $500, Revisions ×9 −$210, Extra hours 31h −$278", where "Profit $500" counts down to **$12**. A tag stamps "$0.30 / hour". A line chart "Your hourly rate ▼94 %" drops from "$25/h quoted" to "$0.30/h real". Crimson coins with $ float and spin. |
| 20.33–20.6 | → studio | "I think one of the most" | A **white overexposure flash** (the studio blown out to near-white and blurred), which resolves to the sharp studio in about 0.2 s. |
| 20.6–22.4 | studio | "one of the most important **Skills** you develop" | "Skills" overlaps the top of the head. |
| 22.5–23.6 | studio | "as a **Freelancer** is learning" | A dark profile card "Freelancer · Pro, 4.9 rating · selective" with a lime outline pops in on the right (scale overshoot). |
| 23.6–25.5 | studio, presenter left | "which projects to say **Yes** to" | A dark "Brand film $1,200 · 2 weeks" card with a lime border: the fit ring counts 16 % → 92 % and three checks tick (Fair budget, Realistic deadline, Clear scope). A "signed" squiggle and a lime pill appear. |
| 25.5–27.1 | studio, presenter right | "and which ones to **Walk Away** from" | A "Quick logo · $20 · Marvel trailer" card gets a crimson "12 % fit, × budget × deadline × scope" tag and a DECLINED stamp, then **tears in half** (jagged rip) and the halves fall and rotate apart. A lime "EXIT →" pill appears. The end is a hard stop. |

## Motion rules measured
- **Serif words:**
  - each word appears **on its spoken onset**, fading from 0 → 100 % opacity with a 6–8 px blur → 0 over 0.12–0.18 s;
  - a light-grey ghost of the next word shows for 1–2 frames before it sharpens.
  - There is no position move: words simply resolve in place.
- **Keyword slam:**
  - it enters from **heavy Gaussian blur (≈ 25–35 px) at 45–60 % grey**, resolving to sharp and full colour in 3–5 frames (0.10–0.17 s), with a very slight scale 1.04 → 1.0;
  - it lands exactly on the stressed syllable;
  - no bounce and no rotation.
- **Caption reset:**
  - on a new phrase, the whole previous block clears **at once** (hard cut or a 2-frame blur-out);
  - occasionally the old keyword dims to 40 % grey while the next serif starts ("Grow" at 6.0, "Yes" at 25.5) before clearing.
- **Studio to world:** the presenter **rack-defocuses** (blur 0 → 40 px over 0.15–0.25 s, a slight brightness lift), then either a hard cut or a pixel-block mosaic wipe (3 frames) to the dark world.
- **World to studio:** either a hard cut to an already-blurred presenter that **focus-pulls** sharp in 0.25 s, or a **white overexposure flash** that resolves in 0.2 s.
- **UI entrances:**
  - cards fly in with strong **directional motion blur** (velocity blur ≈ 40–60 px) and a slight rotation (±3–6°), landing slightly crooked and stacked;
  - groups stagger 2–3 frames;
  - exits are a fast blur-scatter (smash-out) in 3–4 frames.
- **Counters:** numbers tick on every frame (hours, %, money, timers, revision #), and rings and bars fill with ease-out.
- **Cursor:** a macOS arrow glides and clicks the lime "YES" chips (each click squashes the chip to 0.92).
- **Phone:** it swings in from off-left with a 3D Y-rotation of about 15° that settles to about 5°, then floats.
- **Presenter reframes:** at phrase changes the presenter layer jumps in scale (0.85 ↔ 1.15) and x-position (35 % ↔ 60 %), which reads as a camera punch. Inside a phrase there is a very slow push-in of about 2 %/s.
- **Colour drain:** desaturate to 0 % over 4 frames for a "but…" turn, held for one phrase.
- **Tear:** the card splits along a jagged vertical seam and the two halves fall and rotate apart (±12°) in about 0.4 s.

## Sound
- **Stems:**
  - voice −14.2 LUFS (it *is* the programme level);
  - music bed and SFX together about −34 LUFS, so they sit **≈ 20 dB under the voice**, felt rather than heard.
- **Music:**
  - a soft, warm, tonal bed: pads around 300–600 Hz with sparse plucked or keys notes around 1 kHz, in **G minor** (strongest chroma G, B♭, D), at **~86 BPM**;
  - there is no strong drum groove, and its sub-bass content comes mostly from the SFX hits;
  - the bed is steady with no build, and it simply stops with the hard end.
- **SFX, almost one per caption beat:**
  - **Sub thump on every keyword slam:** a pitch-dropping sine sub (≈ 120 → 40 Hz, 250–450 ms) with a soft transient. Measured at 0.05, 2.0, 3.3, 5.4, 6.4, 7.0, 7.8, 8.7, 9.5, 10.4, 11.9, 13.8, 15.5, 18.3, 19.2, 21.4, 22.8, 24.6, 25.9 s.
  - **Big impact + white-noise burst** on the two light-flash transitions (0.0 and 20.3 s: broadband up to 16 kHz, ~0.5 s).
  - **Up-sweeping whooshes / swishes** (diagonal 5 → 16 kHz chirps, 0.2–0.4 s) on UI fly-ins and blur transitions: 2.4, 3.1, 6.8, 9.0, 19.8, 24.5 s.
  - **Digital ticks** (steady 10–12 kHz tonal blips) under running counters: the ring counter at 13.4–14.1 s, the timer at 15.9–16.3 and 17.3–17.9 s.
  - **Soft UI blips** (pitched 600–900 Hz marimba/pluck pops, 60–120 ms) on chips, tags, checkmarks and stamps: 14.3, 15.9, 17.9, 19.9, 24.4–24.6, 26–27 s.
  - **Shimmer / sparkle tail** (dense 3–12 kHz) on the final tear and exit (26.0–27.1 s).
- **Mix:**
  - voice centred, dry, close and bright (a presence lift about 3–5 kHz), lightly compressed and very even (LRA 3.1);
  - SFX peak about 15–20 dB under the voice, so they punctuate without masking words.
