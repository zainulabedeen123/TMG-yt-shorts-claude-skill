# Worked example: "AI Code Review" (48.4 s)

The presenter's own recording, its voice and word timings, and four logos. Rebuild it:

```
python "<skill>/scripts/new_project.py" "<folder>" --example
cd "<folder>"
python tools/sfx_make.py assets/sfx          # only if assets/sfx is empty
python tools/music.py assets/music/music.wav 48.5
python tools/build.py .
npx hyperframes check --json
npx hyperframes render . --fps 30 --quality delivery -o renders/raw.mp4
python tools/finish.py renders/raw.mp4 renders/final.mp4
```

`assets/face/cutout.webm` is the presenter cut out of `face.mp4` (made by `prep.py`, compressed for the repo); it lets the
head break out above the presenter card. Compare the result with `preview/`.

## Beat table

| Time | Words | Layout | Title | Card | Mascot | Out |
|---|---|---|---|---|---|---|
| 0.0-2.5 | AI writes your code in seconds | split | AI Coding | prompt bar types, cursor clicks send, tree to 3 file chips, editor types | hard hat | slide left |
| 2.5-5.4 | so why are we not shipping any faster? | split | Shipping Speed | line chart draws flat, "Flat" | hops, question | flip away |
| 5.4-8.0 | Harvard researchers checked 718 companies | split | Harvard arms + Harvard Research | stat card counts to 718, highlighter | glasses | slide left |
| 8.0-13.5 | 30% more code but no more software shipped | split | The Result | bars: +30% check, +0% dash | marker → question | cut |
| 13.5-14.15 | Why? | full | | | | cut |
| 14.15-18.5 | review took 49% longer | split | Code Review + GitHub pill | PR card, "Review required", "49% Longer" sticker typed, cursor click | laptop | slide left |
| 18.5-23.6 | tools like CodeRabbit where AI can review the code | split | CodeRabbit logo + name | review comments tick in | magnifier | flip away |
| 23.6-26.8 | AI checking the AI's code | split | AI Checks AI | two tiles with checks, accent arrow | question | slide left |
| 26.8-30.8 | who is responsible when it breaks | split | Who's Responsible? | alert card "Production is down", rows, red dash | question → siren | cut |
| 30.8-35.5 | writing code is not the skill anymore | full | | | | cut |
| 35.5-39.9 | reading and reviewing code is in demand | split | The New Skill | bars, cursor + selection box, "In Demand" sticker | flag | cut |
| 39.9-48.4 | be honest... comment READ / MERGE | full | | "Comment" + "READ" → "MERGE" | | end |

Image sources are in `assets/img/SOURCES.md`. The cards are mock-ups drawn in HTML; the numbers come from the script.
