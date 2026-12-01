# Teach My Style

**A workflow, not a fixed look.** Show Claude one of your edited videos (or screenshots of a style you like), give it new raw footage, and it edits the new video the same way. Then it saves that style as its own skill, so the next video only needs the footage.

It is built on Claude Code with **Remotion** (the default: the finished project stays editable in Remotion Studio) or **HyperFrames**.

## How it works
Six stages, each ending in a small thing you approve before Claude moves on. Small tests are cheap; redoing a full edit is not.

| Stage | Claude makes | You check |
|---|---|---|
| 1 Setup | project folders, transcript with a time on every word, a 3 s test render | footage, audio and test render all play |
| 2 Rough cut + style | a cut list (retakes, fillers, long pauses) → rough cut; a written style guide from your references | names and terms in the transcript, the cut, the style guide |
| 3 Style test | three stills from your real lines: you with captions, a full-screen text scene, a diagram | font, colour, spacing, crop, readability, on your phone |
| 4 Animation test | a 5–10 s sample with synced captions and one animation | timing, readability, transitions; then it becomes the standard |
| 5 Storyboard | a plan for every scene: words, you or a graphic, design, animation, assets, sound | the plan |
| 6 Final edit | full build → review copy → your timestamped notes → sound design → final checks → export | the review copy, then the final |
| Save as a skill | your style as a reusable skill | — |

Two rules it follows unless your style guide says otherwise: **you stay on screen for personal points, graphics take over for ideas, comparisons, processes and numbers**, and **it never changes what you say to fit a design**.

Claude does not permanently learn your style: it is written into `STYLE_GUIDE.md` and `CLAUDE.md` in the project folder, which every session reads first, and finally into a skill.

## What you give it
- `footage/`: your raw talking-head clip. For the first run, one 30–60 s clip.
- `references/`: 5–10 screenshots and/or videos that share one style (your own past videos are best).
- `assets/`: logo, photos, music, sound effects (optional).

## Use

> Teach Claude my style. New project in `C:\Videos\ep12`. Footage: `C:\Videos\ep12\raw.mp4`. References: my last three Shorts in `C:\Videos\refs\`.

Later, once the style is saved as a skill (say `zain-clean-white`):

> Edit `C:\Videos\ep13\raw.mp4` with zain-clean-white.

## What's inside
- `SKILL.md`: instructions for Claude.
- `references/`: the stages, the prompts for each stage, checkpoint checklists, engine notes.
- `template/`: the project files (`CLAUDE.md`, `STYLE_GUIDE.md`, `SCENE_PLAN.md`, `PROGRESS.md`, `REVIEW_NOTES.md`) and the skeleton for saving a style as a skill.
- `example/`: a filled-in style guide and scene plan, to show the level of detail.
- `scripts/`: `check_setup.py`, `new_project.py`, `transcribe.py` (word timings, unsure words flagged), `ref_frames.py` (cuts, shot lengths, key frames, contact sheets and colours of your references), `cutlist.py` (proposes the cut list, renders the approved rough cut and re-times every word).

## Needs
Python 3.10+ with `numpy`, `pillow` and `faster-whisper`; ffmpeg; Node.js 20+; the Remotion skill for Claude (Claude desktop app: Customize → Plugins → Remotion) or the HyperFrames skills. `python scripts/check_setup.py` checks all of it.
