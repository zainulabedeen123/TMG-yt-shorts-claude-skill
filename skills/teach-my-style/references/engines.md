# Building the edit: Remotion or HyperFrames

Both turn code into video. Claude writes the code; the user only prompts. Pick one per project (`new_project.py --engine`).

## Remotion (default)
Remotion is a React framework: each scene is a component, and Remotion Studio previews it and lets the user tweak things by hand afterwards.

- Claude needs the official Remotion skill. In the Claude desktop app: menu → Customize → Plugins → search "Remotion" → add the official plugin. In the terminal: `claude plugin marketplace add remotion-dev/claude-code-plugin` then install it. Read its best-practices skill before building.
- Make the project in `edit/`: `npx create-video@latest --yes --blank edit` (or the template the Remotion skill recommends). Put the footage and assets under `edit/public/` (copy or link `footage/`, `assets/`, `exports/rough_cut.mp4`).
- Preview: `npx remotion studio` in `edit/`. Render: `npx remotion render <CompositionId> ../exports/<name>.mp4`. Stills: `npx remotion still <CompositionId> ../work/stills/<name>.png --frame=<n>`.
- Keep captions, text and graphics as separate components that read from `work/rough.words.json` (copy it into `edit/public/`), so timing changes in one place.

## HyperFrames
HTML/CSS/GSAP compositions rendered to video. Use it when the user already works with HyperFrames (the other TMG styles do).

- Needs the HyperFrames skills: `npx skills add heygen-com/hyperframes`. Read the `hyperframes` skill first; it holds the composition contract.
- `npx hyperframes init edit`, then build scenes as sub-compositions. Check with `npx hyperframes check --json`, stills with `npx hyperframes snapshot --at <t>`, render with `npx hyperframes render -o ../exports/<name>.mp4 --fps 30 --quality delivery`.

## Either way
- Stills for Stage 3 are frames of the real composition, not mock-ups, so what the user approves is what gets built.
- The rough cut (`exports/rough_cut.mp4`) is the base video track; never re-cut inside the engine unless the user changes the cut list.
- Final loudness and the voice/music mix can be done in the engine or with ffmpeg after the render.
