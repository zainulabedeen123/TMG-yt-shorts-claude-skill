# Aura Launch: reference style notes (the Holo launch reel)

Reference: a third-party SaaS launch ad (Holo, "tag your brand in the comments"), from Instagram. The video and its frames are not in this repo: this file describes it in words and numbers only.
All times are seconds into the reference. All pixel sizes are at the reference's own size (1916 × 1078, treat as 1920 × 1080).

## 1. File facts
| | |
|---|---|
| Size | 1916 × 1078 (16:9, not square), 30 fps, 1335 frames |
| Length | 44.60 s |
| Loudness | −14.2 LUFS integrated, −0.8 dBTP, LRA 6.2 LU |
| Audio | AAC 44.1 kHz stereo: female voiceover + music bed + SFX |
| Stems (HDemucs) | vocals −17.8 LUFS, bass −15.5, drums −20.8, other −19.8 |
| Hard cuts (scene > 0.2) | 4.90, 10.43, 12.23, 13.00, 15.30, 29.07, 31.77, 35.23, 37.70 (most changes are morphs, not cuts) |

## 2. Voiceover (faster-whisper small)
```
 0.00– 6.66  You built something, a business, an idea worth knowing about.
 7.24– 9.76  Now, you need the world to see it.
10.48–11.10  Meet Holo.
12.14–14.96  Drop in your website and watch it get to work.
15.44–20.14  Ads, socials, emails, SEO.
20.96–25.60  Bringing new customers on autopilot, all day, all night.
26.60–29.24  Testing, learning, optimizing.
30.46–34.06  Then, it finds what works and does more of it.
34.62–37.18  So while you focus on building your business,
37.92–40.14  your chief marketing officer grows it.
41.20–42.06  Try Holo now.
```
Calm, warm, unhurried female narrator, ~2.4 words/s, with 0.5–1.0 s of air between sentences. Every visual change lands on the first word of a phrase. On-screen text is a subset of the VO (key words only), never full captions.

## 3. Look
- **World:** almost always pure white (#ffffff / #fdfdfd). No dark scenes except the two "photo" beats.
- **The aura** (the signature): a soft gradient made by mapping blur depth to colour. Densest point = orange, then red-pink, magenta, violet, periwinkle blue, then white. Sampled:
  - orange `#f2763e` / `#f58a3a`, red-pink `#ee4273` / `#f14e55`, magenta `#e93f9b`, violet `#a963d1` / `#c15cce`, periwinkle `#7f82ea` / `#89a2f3`, pale blue edge `#b4c2f4`.
  - It is used for: giant gradient words ("You", "Now"), the cloud behind white words, the pill, full-frame backgrounds (orange at the top melting to white at the bottom), the glow frame around UI cards, the sphere, the bar chart and the 2 px dot bullet.
  - The colours inside it **flow** slowly (the fill drifts), so it never looks static.
- **Reeded glass:** over every aura cloud/background there are vertical fluted-glass strips: 5 strips of 248 px across the cloud (each strip shows a horizontally squeezed, slightly offset slice, with a hard seam at each edge). The white text on top is NOT reeded.
- **Type** (one family throughout): geometric grotesk with a single-storey `a`, single-storey `g`, flat-topped `t`, round `o`, open `4`. Looks like **Sofia Pro / Circular-type** (commercial). Weights: Medium (500) for most words, Semibold (600) for the logo-ish lines, Bold (700) for the counter. Tracking tight (about −0.03 em). Free stand-in: **Urbanist** (Google Fonts, OFL), Semibold with −0.05 em tracking (chosen by the user from a 13-font comparison; Outfit was the first pick and looked too basic).
  - Black text `#1f1c20` (reads as near-black), inactive grey `#aeabaf`, wheel grey `#cccccc`, white `#ffffff` on aura.
  - Sizes (font-size at 1920 wide, measured from cap/ascender heights on full-resolution frames): giant gradient word "You"/"Now" ≈ 850–900 px (fills ~80 % of the width); white words on the cloud 175 px; "A business" title 200 px; "Worth knowing about" 120 px (short lines such as "An idea" ≈ 190 px); feature list 185 px; "Meet" and the logo ≈ 150 px; "Autopilot" ≈ 150 px; wheel item ≈ 115 px (active); "Generating" ≈ 150 px; "Chief Marketing Officer" ≈ 135 px; counter ≈ 420 px Bold; end URL ≈ 115 px (600); city pills ≈ 22 px; tag pills 34 px.
  - The reference face is wider than Urbanist (e.g. "Ads" is 472 px wide at a 131 px cap height), so Urbanist is sized by cap height and reads slightly narrower.
- **Cards:** radius 28–36 px on photo cards (≈ 10% of the side), no border, a faint soft shadow. Tag pills: light grey `#d4d3d6` with white 34 px text, radius 999.
- **UI frame:** a white rounded card (radius 44) sitting inside a thicker aura glow frame (radius 64) that bleeds outward with blur.
- **Toggle:** iOS style, 690 × 330 px off (grey `#b4b4b4`, white knob), shrinking to 240 × 112 green `#8fe88b` beside "Autopilot".
- No captions, no emoji, no hard drop shadows, no black backgrounds, no outlines.

## 4. Motion language
- **Easing:** everything is soft and expensive: `expo.out` / `power3.out` arrivals (0.5–0.8 s), `power2.inOut` morphs (0.6–1.0 s). No bounce, no overshoot, no shake.
- **Blur-in:** every element arrives out of 10–20 px blur and slight scale (1.04→1); exits blur out.
- **Morph over cut:** a scene usually ends by turning its main object into the next one (giant word → cloud → pill → dot; "o" → sphere; cards → collapse to centre; URL bar zoom-out). Real hard cuts are only at 4.9, 10.43, 15.3, 29.07, 31.77, 35.23, 37.7.
- **Camera:** constant slow push-in (≈ 3–5 % per scene). Big zoom-outs for reveals (typing pill → small URL bar, 12.9–13.2). Slow diagonal pan across the creative wall (31.8–35.2).
- **Letter typing:** words appear letter by letter, each letter out of a tinted blur (≈ 0.06 s/letter), white on aura, black on white. URL at the end types at ≈ 0.08 s/letter with the not-yet-typed letters showing light grey.

## 5. Beat by beat
| # | Time | VO | What happens | Engine recipe |
|---|---|---|---|---|
| 1 | 0.00–0.75 | "You" | Giant aura word "You" (fills width, ~680 px) rises out of a bottom wipe (letters revealed from the baseline up, with blur), fill colours flowing. | `hero_word` |
| 2 | 0.75–1.45 | "built" | The giant word collapses (scale ~0.45, blur 60) into a reeded aura **cloud** ~1300 × 800; white "You built" (100 px, 500) types in on it. | `cloud_words` |
| 3 | 1.45–2.65 | "something" | "something" replaces the line; the cloud squeezes into a reeded aura **pill** (~560 × 150, radius 999), then shrinks to a 80 × 22 orange dash and vanishes. | `cloud_words(pill=True)` |
| 4 | 2.65–4.90 | "a business" | A dot-matrix (halftone dots, pink/violet/orange, 14 px pitch) rises from the bottom while a reeded full-frame aura wipes down from the top (orange top → pink → blue → white bottom). White "A business" 120 px at the top. A phone (product UI) rises into frame centre; 3D glass app icons float around it. Slow push. Exit: icons and title fly up, red squares scatter. | `hero_device` |
| 5 | 4.90–7.10 | "an idea worth knowing about" | White world. Black centre text ("An" → "An idea" → "Worth knowing about", 120 px). A loose ring of ~12 photo cards (220–300 px, radius 28) and 5 grey tag pills drifts slowly clockwise around it. Exit: everything spirals into the centre and shrinks. | `card_ring` |
| 6 | 7.10–8.25 | "Now" | Giant aura word "Now" builds left to right (blur → sharp), the "o" first appearing as a white glass ball. | `hero_word` |
| 7 | 8.25–10.40 | "you need the world to see it" | The "o" grows into an aura **sphere** (~560 px, white-blue glass with orange/pink swirls drifting); N and w blur out sideways. Small city pills (flag dot + city, 22 px) orbit it in 3D (front ones bigger). Slow push-in to 1.15. | `globe` |
| 8 | 10.40–12.20 | "Meet Holo" | **Beat drop.** White. Black "Meet" (90 px), last letters tinted aura, then swaps to the logo (icon + wordmark) at 10.9. Hold. | `meet_logo` |
| 9 | 12.20–13.00 | "drop in your website" | Full-frame aura background; a huge frosted glass input pill (white 18% fill, 1 px white 35% stroke, radius 999), white text typing "domain" at ~200 px. Camera very close. | `type_pill` |
| 10 | 13.00–15.30 | "and watch it get to work" | Zoom out: the pill becomes a small URL bar (520 × 64, "domain.com" + blue round submit button) on a reeded aura cloud. A mascot jets past trailing smoke; the URL bar fills with an orange progress gradient. | `launch_bar` |
| 11 | 15.30–21.30 | "Ads, socials, emails, SEO" | Left: vertical list (150 px, 4 items, grey `#aeabaf`), the spoken item turns black and a 76 px aura dot bullet slides next to it. Right: a tall white card (radius 44) inside an aura glow frame; its content (ad preview, profile grid, inbox, search results) scrolls up to the next screen on each item. Exit: list slides left + card frosts (blur 20) out. | `feature_list` |
| 12 | 21.30–23.70 | "on autopilot" | A big grey iOS toggle (off) centred; on "autopilot" it flips to a small green toggle next to black "Autopilot" (92 px) and a wall of ~20 creative cards rushes in from the edges and drifts. | `autopilot` |
| 13 | 23.70–26.20 | "all day, all night" | Photo of a desk with a monitor; the monitor screen shows "All Day" (+ small sun) then "All Night" while the room grades from day to night; the frame then shrinks into a rounded card (radius 40) and leaves. | `day_night` |
| 14 | 26.20–28.60 | "testing, learning, optimizing" | An iOS wheel picker of task names (62 px), rotating upward; the item in the centre is black with the aura dot, the rest grey and receding in 3D. | `wheel` |
| 15 | 28.60–30.70 | (pause) "Then" | Creative grid builds: one square → three side by side → a 2 × 3 mosaic of 6 images (tight 6 px gutters, no radius). | `grid_build` |
| 16 | 30.70–31.70 | "it finds what works" | Black "Generating" (82 px) with a small thumbnail after it that flips through 4 images. | `generating` |
| 17 | 31.70–35.20 | "and does more of it" | A sparse wall of creatives (240–400 px cards, radius 24) on white, the camera panning slowly diagonally through it (parallax). | `creative_wall` |
| 18 | 35.20–37.70 | "while you focus on building" | Top-down photo of a phone on a desk (grid paper, scissors) showing a task list; slow push. | `desk_phone` |
| 19 | 37.70–39.70 | "your chief marketing officer" | Black words appear one by one (72 px), each arriving aura-tinted then settling black; small 3D icons slot in between words. | `title_icons` |
| 20 | 39.70–41.10 | "grows it" | Huge Bold counter "45 693$" rolls up to "45 708$" (digits roll with an aura tint on the moving digits); an aura bar chart (7 bars, blue rims, orange cores) rises behind from the bottom. | `counter_bars` |
| 21 | 41.10–44.60 | "Try Holo now" | White. Small black URL (52 px, 600) types letter by letter, untyped letters light grey. Hold to end. | `end_url` |

## 6. Transitions
- Giant word → cloud (collapse + blur, 0.6 s), cloud → pill → dash → nothing (1.2 s).
- Halftone dot rise + aura wipe-down (0.5 s) to open a full-aura scene.
- Spiral collapse of a card ring into the centre (0.4 s).
- Letter ↔ object morph ("o" ↔ sphere).
- Zoom-out reveal (close typing pill → small URL bar, 0.35 s, expo.out).
- List slide-out left + frosted-glass blur on the card (0.4 s).
- Shrink-to-card (full photo shrinks to a rounded card and leaves, 0.5 s).
- Straight cuts on the beat drop and between photo beats.

## 7. Sound
- **Music** (stems: bass + drums + other): starts as an airy ambient pad (warm detuned synth chord ~200–400 Hz, glassy bell/pluck arpeggio 1–3 kHz) with soft swells; tempo 86 BPM (librosa reports 172, the double-time pulse); key **G minor** (chroma peaks G, C, A#). At 10.43 ("Meet Holo") a half-time beat drops: long 808 sub hits (40–90 Hz, 0.5–1 s), a soft kick, a snappy clap, ticking closed hats. The beat **stops for 0.5–1 s** under several VO phrases (14.9, 17.9, 22.3, 26.4–31.2 breakdown, 35.4) and comes back on the next beat. A pitch-glide riser leads back in at 30.8. Outro 41.6–44.6: sub tail and a high shimmer.
- **SFX** (from the drums/other stems; hard to separate from the music, so these are approximate):
  - airy rising whooshes on morphs (7.3, 10.2), a long pitched whoosh for the jet-past (14.6–15.2);
  - soft keyboard ticks while typing (12.3–12.9, 41.3–41.9);
  - a toggle click (22.2);
  - a short swoosh on each feature-list switch (16.5, 17.6, 18.9, 19.5) and on the wall entrances;
  - a coin/glass shimmer on the counter landing (40.5–41.5).
- **Mix:** VO clearly on top (vocals ~ −18 LUFS stem), music under it but present (bass is the loudest stem: the subs are big), master −14 LUFS.

## 8. What to replicate vs replace
- Replicate: white world, aura gradient map + reeded glass, geometric sans (Urbanist), blur-in/expo-out motion, morph transitions, every beat above, the sound structure (pad intro → drop on the product name → stops under lines → shimmer end).
- Replace (not ours): Holo's logo, mascot, product UI, all photos and ad creatives, the music and SFX, the font (commercial).
