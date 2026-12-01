---
name: teach-my-style
description: Teach Claude how you like your videos edited, then edit any new talking-head video the same way. It is a six-stage workflow with an approval checkpoint at each stage. Stage 1 sets up the project (folders, word-level transcript, Remotion or HyperFrames). Stage 2 makes the rough cut (retakes, fillers and long pauses removed from an approved cut list) and writes a style guide from your reference videos and screenshots. Stage 3 is a style test of three stills, stage 4 a 5–10 s animation test, stage 5 a scene-by-scene storyboard, and stage 6 the final edit, sound design and export. At the end it saves the learned style as a reusable skill, so the next video only needs footage. Use it when the user says "teach Claude my style", "teach my style", "edit this like my other video", "learn my editing style from these references", "build an editing workflow", "turn my style into a skill", or gives raw footage plus reference videos/screenshots and asks for an edit in that style.
---

# Teach My Style

A repeatable way to get an edit in **your** style instead of a generic AI edit. Claude does not permanently learn anything. The style is written into files in the project folder (`STYLE_GUIDE.md`, `CLAUDE.md`) that every session reads first, and at the end it becomes a skill.

Everything this workflow needs is in this skill's folder (the folder this SKILL.md is in). Use its absolute path in commands; below it is written `<skill>`.

## What's in the folder
- `references/stages.md`: **read it first, every time.** What each stage does, its inputs and outputs, and the checkpoint the user must approve before the next stage.
- `references/prompts.md`: the prompts for every stage, to show the user, to follow yourself, or both. Includes the feedback, lock-in and review prompts.
- `references/checklists.md`: what to check at each checkpoint (rough cut, stills, animation sample, review copy, final export).
- `references/engines.md`: building the edit in Remotion (default, editable afterwards in Remotion Studio) or HyperFrames.
- `template/`: files copied into each new project: `CLAUDE.md`, `STYLE_GUIDE.md`, `SCENE_PLAN.md`, `PROGRESS.md`, `REVIEW_NOTES.md`.
- `template/style-skill/SKILL.md.tmpl`: the skeleton used in the last stage to save the learned style as its own skill.
- `example/`: a filled-in style guide, scene plan and progress file for a sample project, to show what "good" looks like.
- `scripts/`:
  - `check_setup.py`: checks the computer. Changes nothing.
  - `new_project.py`: makes the project folders and copies the templates.
  - `transcribe.py`: word-level transcript with every unsure word flagged.
  - `ref_frames.py`: studies reference videos and screenshots (cuts, shot lengths, key frames, contact sheets, colours).
  - `cutlist.py`: `propose` finds retakes, fillers and long pauses; `apply` renders the approved rough cut and remaps every word's time.

## Rules that make this work
1. **Never skip a checkpoint.** Each stage ends with something small for the user to look at and approve. Ask, wait, then continue. Small tests are cheap; redoing a full edit is not.
2. **The cut comes first.** Do not add graphics until the user has approved the rough cut. Changes after graphics cost far more.
3. **Write every decision down.** Approved choices go into `STYLE_GUIDE.md` (look and motion) or `SCENE_PLAN.md` (this video). `CLAUDE.md` points to them so later sessions start from them.
4. **Never change what the speaker says to fit a design.** Captions come from the corrected transcript.
5. **On screen vs graphics:** keep the speaker on screen for personal points; use full-screen graphics for an idea, a comparison, a process or a number. The user can override this in the style guide.
6. **Feedback must be specific.** If the user says "make it better", ask what: font, colour, spacing, crop, timing, readability.
7. **Check on a phone-sized view.** Stills and samples are judged at phone size, because that is where people watch.
8. Build text and graphics as separate, editable pieces (layers / components), never baked into the footage.

## The stages (details in `references/stages.md`)
| Stage | You make | User approves |
|---|---|---|
| 1 Setup | project folders, engine project, transcript, a 3 s test render | footage plays, audio plays, test render opens |
| 2 Rough cut + style | cut list → rough cut; `STYLE_GUIDE.md` from the references | the cut list, the rough cut, the style guide |
| 3 Style test | three stills from real lines: speaker + captions, full-screen text scene, diagram | all three frames (then update the style guide) |
| 4 Animation test | a 5–10 s sample with synced captions and one animation | the sample, which becomes the standard |
| 5 Storyboard | `SCENE_PLAN.md`: time range, words, speaker or graphic, design, animation, assets, sound per scene | the plan |
| 6 Final edit | full build → review copy → changes → sound design → final checks → export | the review copy, then the final |
| Save as a skill | a skill folder with the style guide, sample and rules | the skill |

## Start
1. `python <skill>/scripts/check_setup.py`. Fix anything MISSING (it prints the fix).
2. `python <skill>/scripts/new_project.py "<project folder>" --engine remotion` (or `--engine hyperframes`).
3. Ask the user to put files in: `footage/` (raw talking head; for a first run, one 30–60 s clip), `references/` (5–10 screenshots and/or videos that share one style), `assets/` (logo, photos, music, sfx).
4. Follow `references/stages.md` from Stage 1. Keep `PROGRESS.md` ticked as you go.

If the user already has a saved style skill from an earlier run, skip Stages 2b–4: load that skill's style guide and sample, cut, storyboard and build.
