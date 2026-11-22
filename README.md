# TMG Shorts: Claude editing styles

Claude Code skills that turn **footage + a script** into a finished vertical Short/Reel in one of The Metaverse Guy's editing styles. Each style is one skill: it carries its own rulebook, tools, sound effects and a complete worked example.

## Styles

| Style | Skill name | Preview | Best for |
|---|---|---|---|
| **[Red Italic](skills/red-italic-reel/)** | `red-italic-reel` | [![Red Italic](skills/red-italic-reel/preview/poster.jpg)](skills/red-italic-reel/preview/preview.mp4) | Personal stories, milestones, channel intros. Light studio, huge red italic words behind the head, cards, counters, orbit of clips. [Watch the example](skills/red-italic-reel/preview/preview.mp4) |
| **[Electric Blue](skills/electric-blue-reel/)** | `electric-blue-reel` | [![Electric Blue](skills/electric-blue-reel/preview/poster.jpg)](skills/electric-blue-reel/preview/preview.mp4) | Explainers and warnings with real sources (news, research, AI tools). Black spotlight stage, glowing electric-blue words, editor selection boxes, glass panel, real screenshots as full-screen worlds. [Watch the example](skills/electric-blue-reel/preview/preview.mp4) |

More styles will be added here, one row each.

## Install (once per computer)

You need access to this repository, and [Claude Code](https://claude.com/claude-code) installed.

**Easiest:** open Claude Code and say:

> Clone https://github.com/zainulabedeen123/TMG-yt-shorts-claude-skill and run its install script, then check my setup for the red italic and electric blue styles.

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
- Sound effects in `template/assets/sfx/` are the ones bundled with the HyperFrames `media-use` skill.
