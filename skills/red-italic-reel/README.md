# Red Italic reel

**Skill name:** `red-italic-reel` · **Format:** vertical 1080×1920, 60 fps · **Best for:** personal stories, milestones, channel intros, "how I got here" videos, 10–60 s

![Red Italic preview](preview/preview.gif)

**Watch the full example with sound:** [preview/preview.mp4](preview/preview.mp4) (43.5 s)

![Frames from the example](preview/strip.jpg)

## The look

- The presenter sits full-body on a light studio backdrop and is cut out, so graphics can sit behind and in front of them.
- Huge glossy red italic words build letter by letter behind the head.
- Red-framed cards, pills and counters pop around the presenter, showing real clips, thumbnails and badges.
- An orbit of video cards circles the head.
- "Sky world" poster moments with bold capitals, clouds and 3D icons.
- Every transition is a zoom-through, light ribbon, halftone burst, white-out or glitch, with the music dropping out just before it.

More frames: [preview/frames/](preview/frames/)

## What to give Claude

1. **Footage:** one continuous vertical take, 1080×1920. Presenter seated, full body, centred, plain light background, camera locked off, head steady. HeyGen avatar footage works. The speech in the footage is the voiceover.
2. **Script:** the words spoken.
3. **Optional, but it makes the video much better:** real thumbnails, clips, screenshots, logos or badges to show in the cards. Without them the cards are mock-ups.
4. **Optional:** a music track. Without one, a synthesised placeholder bed is used.

Then say: **"Make this in the red italic style"** and give the footage and script.

## What you get back

The finished video, a table of the beats, and a list of anything that is a placeholder. Watch it with sound before posting.

## What's in this folder

| Path | What it is |
|---|---|
| `SKILL.md` | The instructions Claude follows |
| `template/EDITING_GUIDELINES.md` | The full rulebook: beat types, timing, camera framings, layout numbers, transitions, checks |
| `template/STYLE_NOTES_reference.md` | Frame-by-frame analysis of the reel the style came from |
| `template/tools/` | The engine and tools: build, footage prep, music bed, transition effects |
| `template/assets/sfx/` | The ten sound effects the style uses |
| `example/` | The complete "My Intro" example: its media and the commands that rebuild it |
| `preview/` | The finished example video, GIF and frames |
| `scripts/` | Setup check and project starter |

## Known limits

- The layout numbers assume the framing above. Standing, off-centre or busy-background footage needs the numbers reworked; Claude will say so before building.
- Each new video needs its beats written for its script, so a build is guided work, not one click.
- The music bed is a synthesised placeholder until you supply a track.
- Fonts (Inter, Montserrat, Oswald, JetBrains Mono) and the animation library load from the internet at build time, so the computer must be online.
