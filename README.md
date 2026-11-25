# TMG Shorts: Claude editing styles

Claude Code skills that turn **footage + a script** into a finished vertical Short/Reel in one of The Metaverse Guy's editing styles. Each style is one skill: it carries its own rulebook, tools, sound effects and a complete worked example.

## Styles

| Style | Skill name | Preview | Best for |
|---|---|---|---|
| **[Red Italic](skills/red-italic-reel/)** | `red-italic-reel` | [![Red Italic](skills/red-italic-reel/preview/poster.jpg)](skills/red-italic-reel/preview/preview.mp4) | Personal stories, milestones, channel intros. Light studio, huge red italic words behind the head, cards, counters, orbit of clips. [Watch the example](skills/red-italic-reel/preview/preview.mp4) |
| **[Electric Blue](skills/electric-blue-reel/)** | `electric-blue-reel` | [![Electric Blue](skills/electric-blue-reel/preview/poster.jpg)](skills/electric-blue-reel/preview/preview.mp4) | Explainers and warnings with real sources (news, research, AI tools). Black spotlight stage, glowing electric-blue words, editor selection boxes, glass panel, real screenshots as full-screen worlds. [Watch the example](skills/electric-blue-reel/preview/preview.mp4) |
| **[Meadow UI](skills/meadow-ui/)** | `meadow-ui` | [![Meadow UI](skills/meadow-ui/preview/poster.jpg)](skills/meadow-ui/preview/preview.mp4) | Voiceover-driven explainers, tutorials and AI-tool stories, **Shorts (9:16) and long-form YouTube (16:9)**. 100% motion graphics: macOS/iOS windows, Dock, cursor clicks with halftone ripples, real screenshots in browser windows, frosted tiles, 3D layers, word-by-word captions on a sky-and-meadow wallpaper. [Watch 9:16](skills/meadow-ui/preview/preview.mp4) · [Watch 16:9](skills/meadow-ui/preview/preview_long.mp4) |
| **[Pop Type](skills/pop-type/)** | `pop-type` | [![Pop Type](skills/pop-type/preview/poster.jpg)](skills/pop-type/preview/preview.mp4) | Voiceover-only intros, stories and explainers as **Reels/Shorts (9:16), square posts (1:1) or long-form YouTube (16:9)**. Kinetic words that pop in crooked and snap straight, one world per sentence (white, sky, amber spotlight, navy, black), 3D emoji, an app-icon orbit, a $ stepper, a glowing-caret typewriter, an AI composer, iMessage bubbles, an app carousel, motion-blur whips and a glowing end card. [Watch 9:16](skills/pop-type/preview/preview.mp4) · [1:1](skills/pop-type/preview/preview_square.mp4) · [16:9](skills/pop-type/preview/preview_long.mp4) |
| **[Pop Type Talking Head](skills/pop-type-talking-head/)** | `pop-type-talking-head` | [![Pop Type Talking Head](skills/pop-type-talking-head/preview/poster.jpg)](skills/pop-type-talking-head/preview/preview.mp4) | Talking-head footage turned into a Reel/Short **(9:16)** with Pop Type graphics around your real face. The face morphs between a framed card on a blurred background, a split card under interface beats, and a glowing circle under B-roll cards. It adds B-roll of the places and people you mention, an Instagram POV text box and kinetic words over the chest. It also handles the cut from the raw recording (best takes spliced, one clean cut per change) and a natural voice chain with the music well under the voice. [Watch the example](skills/pop-type-talking-head/preview/preview.mp4) |

More styles will be added here, one row each.

## Install (once per computer)

You need access to this repository, and [Claude Code](https://claude.com/claude-code) installed.

**Easiest:** open Claude Code and say:

> Clone https://github.com/zainulabedeen123/TMG-yt-shorts-claude-skill and run its install script, then check my setup for the red italic, electric blue, meadow UI, pop type and pop type talking head styles.

**By hand, Windows (PowerShell):**

```powershell
git clone https://github.com/zainulabedeen123/TMG-yt-shorts-claude-skill.git
```

```powershell
powershell -ExecutionPolicy Bypass -File TMG-yt-shorts-claude-skill\install.ps1
```

**By hand, Mac:**

```bash
git clone https://github.com/zainulabedeen123/TMG-yt-shorts-claude-skill.git && bash TMG-yt-shorts-claude-skill/install.sh
```

The install copies each folder in `skills/` into your Claude skills folder (`~/.claude/skills`). Restart Claude Code afterwards.

### What the computer needs

Claude checks this for you (`scripts/check_setup.py` in each skill) and installs what is missing:

- Python 3.10 or newer, with `numpy` and `faster-whisper`
- ffmpeg
- Node.js 20 or newer (for HyperFrames, the engine that renders the video)
- The HyperFrames skills for Claude: `npx skills add heygen-com/hyperframes`
- An internet connection while building

## Use

Give Claude your footage and script and name the style:

> Make this in the electric blue style (or: red italic style). Footage: `C:\Videos\ep12\take.mp4`. Script: ...

Meadow UI needs no footage, only the voiceover:

> Make this in the meadow UI style, 9:16 (or: 16:9 long form). Voiceover: `C:\Videos\ep12\vo.wav`. Script: ...

Pop Type Talking Head uses your talking-head recording (retakes are fine):

> Make this in the pop type talking head style. Footage: `C:\Videos\ep12\take.mp4`. It's about ... Use B-roll of ...

Pop Type is voiceover-only too:

> Make this in the pop type style, 9:16 (or: square, or 16:9 long form). Voiceover: `C:\Videos\ep12\vo.wav`. Script: ... Handle: @TheMetaverseGuy

Add real thumbnails, clips, logos or badges if you have them. Each style's page says exactly what footage it expects.

To confirm a new computer is set up correctly, ask Claude to **"rebuild the red italic worked example"** (or the electric blue one) and compare the result with the preview.

## Update

```powershell
git -C TMG-yt-shorts-claude-skill pull
```

Then run the install script again. It replaces the installed copies.

## Adding a new style

One folder per style under `skills/`, named like the skill (`lowercase-with-dashes`):

```
skills/<style-name>/
  SKILL.md        instructions for Claude (name + description at the top)
  README.md       the style's page: preview, the look, what footage it needs
  preview/        preview.mp4, preview.gif, poster.jpg, frames
  template/       rulebook, tools and assets copied into each new project
  example/        a complete worked example that can be rebuilt
  scripts/        setup check and project starter
```

Rules that keep a style shareable:

- Everything the style needs lives inside its folder. No paths to one person's computer.
- Include a worked example that rebuilds to the preview, so anyone can test their setup.
- Do not commit other creators' videos. Describe a reference in words and numbers instead.
- Add a row to the Styles table above with the poster image and a one-line "best for".

## Notes

- This repository is private: it contains Zain's footage and channel material in the worked examples.
- Sound effects in Red Italic and Electric Blue (`template/assets/sfx/`) are the ones bundled with the HyperFrames `media-use` skill. Meadow UI's and Pop Type's sound kits, music beds and wallpaper are synthesised by their own tools (no samples); their font is Inter (SIL Open Font License, included). Pop Type's 3D emoji are Microsoft's Fluent Emoji (MIT licence, included). Pop Type Talking Head reuses Pop Type's font, emoji and sound kit. Its example B-roll is Pexels stock, re-encoded.
