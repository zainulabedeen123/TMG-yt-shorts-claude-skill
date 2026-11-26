# Aura Launch

[![Aura Launch preview](preview/poster.jpg)](preview/preview.mp4)

![strip](preview/strip.jpg)

**[Watch the 16:9 example (42 s)](preview/preview.mp4)** · **[9:16 vertical](preview/preview_short.mp4)**

A voiceover-driven, 100% motion-graphics style for **SaaS and product launch videos**. It is calm, premium and white, built around one signature gradient, the **aura** (orange core → red-pink → magenta → violet → periwinkle → white), often seen through **reeded fluted-glass strips**.

One build script makes **16:9** (website hero, YouTube, X, LinkedIn, Product Hunt) and **9:16** (Reels / Shorts / TikTok).

**Type**
- One geometric sans (Urbanist), Semibold, big and tightly tracked (−0.05 em).
- Black on white, white on the aura. Letters type in one by one out of a tinted blur.
- Giant gradient words with crisp edges and colour flowing inside.

**Beats** (17 recipes, one for each design in the reference)
- A giant word collapses into a reeded aura cloud, then a pill, then a dash.
- A full-aura scene with rising halftone dots, a phone and floating glass tiles.
- A ring of creatives and tag pills drifts around a line, then spirals in.
- A giant word's "o" becomes a glowing sphere with orbiting city pills.
- The logo reveal on the beat drop.
- A frosted typing pill zooms out to a URL bar; a rocket jets past and the bar fills.
- A feature list beside a glowing product card that scrolls to each feature.
- An iOS toggle flips to "Autopilot" as a wall of creatives rushes in.
- A desk monitor goes from "All day" to "All night", then shrinks away.
- An iOS wheel of tasks.
- A creative grid builds 1 → 3 → 6.
- "Generating" with a flipping thumbnail.
- A camera pan through a wall of creatives.
- A phone on a desk.
- A title with 3D icons between the words.
- A rolling counter over aura bars.
- The URL types itself.

**Motion:** soft and expensive. Everything comes out of blur with `expo.out` and a slow push-in; scenes morph into each other instead of cutting.

**Sound:** an airy pad intro, a half-time beat that drops on the product name and stops under key lines, soft air whooshes, typing ticks, a toggle click, a glass chime and a shimmer. It is mixed to −14 LUFS.

**Best for:** product and feature launches, SaaS ads, waitlist teasers, app store and Product Hunt videos, and website hero loops.

## What to give Claude
- **The voiceover** (any format), or ask Claude to write a script in this style.
- **The script**, so the words on screen use your exact wording.
- **The product's name, domain and logo** (SVG or PNG).
- **Optional:**
  - real screenshots (the phone screen and one per feature);
  - your ad creatives or product images;
  - a desk photo and a phone-on-desk photo.

  Anything missing gets a clean drawn placeholder.

Then ask: *"Make this in the aura launch style"*. Add *"9:16"* for vertical.

## Where it came from
It was copied from a third-party SaaS launch ad on Instagram (Holo, "we'll show you what your ads could look like"), analysed frame by frame in `template/STYLE_NOTES_reference.md`. The ad itself and its frames are not in this repo.
- **Font:** the reference uses a commercial geometric sans (Sofia Pro / Circular type). This skill uses **Urbanist** (SIL Open Font License, included), set Semibold with tight tracking: the closest free match, picked from a side-by-side test of 13 free fonts. It is a little narrower than the reference.
- **Brand:** Holo's logo, mascot, product UI, photos and ad creatives are not used. They are replaced by swappable slots with drawn placeholders: a generic logo mark, HTML product screens, pastel emoji creative cards, a drawn desk and a drawn phone-on-desk.
- **Emoji:** Microsoft's Fluent 3D emoji (MIT licence, included) for the glass tiles, icons and placeholder creatives.
- **Music and sound effects** are synthesised by the skill's own tools (numpy, no samples). They match the reference's structure: G minor, 86 BPM, pad intro, a half-time beat dropping on the product name, stops and a breakdown, and a shimmer at the end.

## Worked example
"Brightdesk", a placeholder AI customer-support product (42 s, 30 fps, −14 LUFS), with a synthetic placeholder voice. Rebuild it with `example/README.md` to test a new computer.
