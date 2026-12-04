# Lime Studio

[![Lime Studio preview](preview/poster.jpg)](preview/preview.mp4)

![strip](preview/strip.jpg)

**[Watch the 9:16 example (55 s)](preview/preview.mp4)**: a cyber-security explainer built from three 4-5 s talking-head clips and a voiceover, with the real news sources on screen.

A talking-head Short that cuts between a **clean grey studio** and **full-screen dark app worlds**.

**Studio**
- The presenter sits full body on a seamless light-grey background.
- Above the head runs a two-font caption: small *serif italic* lead-in words appear as they are spoken, then one huge **heavy keyword** per phrase slams in from blur on the stressed syllable.
- Small dark product cards sit beside the presenter: a phone with stacking notifications, a fit-score card, a profile card.

**Worlds**
- When the sentence names something concrete (clients, time, money, risk), the presenter disappears and a dark world acts it out with a believable interface: an inbox you click "YES" through, a kanban board, a capacity gauge at 140 %, a time ring overrunning the quote, a chat with red flags, an invoice that counts down to $12.
- There are two worlds: **green "live inbox"** for growth and yes, and **blurred crimson** for pain and danger.
- **Lime** always means good and **crimson** always means bad.

**Transitions:** rack-focus blur, pixel-block wipes, white overexposure flashes and hard cuts. There is no end card: it stops on the last action.

**Sound:** a dry, bright voice at −14 LUFS and a soft minor-key bed about 20 dB under it. There is a sub thump on every keyword, plus whooshes, UI blips and counter ticks.

## What it needs
- A talking-head recording (plain background preferred, so it can be cut out) or a voiceover only, plus the script.
- Optional: logos, screenshots, a photo or clip for the crimson world's background.

## Files
- `SKILL.md`: instructions for Claude.
- `template/EDITING_GUIDELINES.md`: the rulebook.
- `template/STYLE_NOTES_reference.md`: the measured reference, beat by beat.
- `template/tools/`: the engine (Python + Playwright + Chrome, no Node), caption builder, renderer, music + SFX synth and mastering, VibezCut project builder.
- `template/assets/fonts/`: Inter + Instrument Serif Italic (OFL).
- `example/`: the first build's scene file, caption phrases and source list.
- `preview/`: poster, strip, GIF, MP4, contact sheet.
