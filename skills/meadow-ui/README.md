# Meadow UI

[![Meadow UI preview](preview/poster.jpg)](preview/preview.mp4)

![strip](preview/strip.jpg)

**[Watch the 9:16 example (57 s)](preview/preview.mp4)** · **[Watch the 16:9 long-form version](preview/preview_long.mp4)**

A voiceover-driven, 100% motion-graphics style: the story is told by **macOS and iOS interface** floating on a **sky-and-meadow wallpaper**. Every sentence is *shown* as a computer doing it. It works for **Shorts/Reels (9:16)** and **long-form YouTube (16:9)** from the same build script.

**Type**
- One clean caption at the top builds word by word with the voice.
- Each word blurs in from the right and the line re-centres as it grows.
- Key words are in blue.

**The hook**
- A dark spotlight stage: a white dot drops in and grows into your avatar.
- A three-tier headline builds (small lead, huge bold hero words with a blue shimmer, small line with an icon).
- Then the dark stage lifts like a curtain to reveal the meadow.

**Interface beats**
- A Dynamic-Island status pill.
- A mouse cursor with blue halftone click ripples.
- Dark Settings windows where Connect turns green.
- A chat composer that files get dragged into.
- Real screenshots in browser windows, with a source pill.
- A Dock where an app is right-click removed and dissolves.
- Frosted feature tiles: a counter, a letter colour wave, the gooey Apple morph, 3D phones.
- Phone grids with pixel-block reveals, a look picker, an editor with your clip.
- Word chips, a real waveform and a playhead.
- A 3D layer explode, settings toggles, Finder menus.
- An Instagram comment CTA.

**Pacing**
- Horizontal motion-blur whips between scenes, with the wallpaper re-framing on each one.
- Soft UI sound on every action, a quiet 126 BPM bed, and a black end card with your handle.

**Best for:** AI tools and workflows, tutorials, "how it works" explainers, security and product stories, launch videos, comment CTAs.

## What to give Claude
- **The voiceover** (any format), ideally already cleaned. The style is driven by the voice: no footage needed.
- **The script** (so captions use your exact wording).
- **A square photo** for the avatar (hook + end card), and optionally a short talking-head clip for the editor beat.
- **Real material:** links or screenshots of everything the script mentions, plus logos. Claude can capture public pages itself.

Then ask: *"Make this in the meadow UI style"* (add *"16:9 long form"* for YouTube).

## Where it came from
It was copied from a third-party reel ("I didn't set a single keyframe in this video"), analysed frame by frame in `template/STYLE_NOTES_reference.md`. The reel itself is not in this repo.
- The wallpaper is original procedural art; drop in your own sky/meadow photo for a photographic look.
- The icons are original drawings; real brand logos come from your own `assets/img/logos/`.

## Worked example
"Did you know your AI can be hacked?" (56.8 s, 60 fps, −14 LUFS, both formats). Rebuild it with `example/README.md` to test a new computer.
