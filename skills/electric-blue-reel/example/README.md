# Worked example: "Did you know your AI can be hacked?" (55.2 s)

This is the video in `../preview/preview.mp4`, with everything needed to rebuild it. Rebuild it once on a new computer: if your result matches the preview, the setup is right.

`assets/` holds the example's own media. Prep and stage are already done, so the slow steps are skipped:
- `stage.mp4`: the room graded to the black stage.
- `cutout.webm`: the presenter cutout.
- `voice/voice.wav`: the cleaned, studio-processed voice at −16 LUFS.
- `music/bed.wav`: the synthesised bed.
- `img/`: real screenshots and logos.

The build script is `../template/tools/build_example.py`.

## Rebuild it

Ask Claude: **"Rebuild the electric blue worked example"**. Claude runs these, first from the skill folder and then from the project folder:

```
python scripts/new_project.py "<some folder>/ai-hacked-example" --example
cd "<some folder>/ai-hacked-example"
python tools/build.py .
npx hyperframes check --json
npx hyperframes render --fps 60 --quality delivery --skill hyperframes -o ../render_60.mp4
python tools/post_fx.py ../render_60.mp4 ../fx.mp4 --zoom 11.77,22.67,29.59,52.36
python tools/finish.py ../fx.mp4 "../AI hacked - example.mp4"
```

**What to expect from each step:**
- **Build:** prints `scenes: 21 sfx: 54`.
- **Check:** `ok: true`, with `outside_safe_zone`, `text_occluded` and `line_unread` notes. These are expected: text sits behind the head by design, and the closing words are short.
- **Final file:** 55.2 s, 1080×1920, 60 fps, −14.0 LUFS.

## Facts about this example
- **Footage:** a HeyGen avatar seated on a white cube in a red room, 1080×1920, 25 fps, graded to the black stage by `tools/stage.py` with default settings.
- **Real material:**
  - Brave's blog post on the Comet prompt injection (Aug 20, 2025), and the Reddit frame from Brave's demo.
  - The Hacker News article on 341 malicious ClawHub skills (Feb 2, 2026), plus ClawHub and OpenClaw site screenshots.
  - The Guardian's report on the Meta AI support bot (Jun 1, 2026), and the @obamawhitehouse Instagram profile.
  - The Gmail and Reddit logos.
- **Recreations, labelled on screen:** the "Summarise this page" and "the page" cards, the Gmail / login code / posted cards (the code "739 204" is illustrative), and the "ignore the user…" line.
- **Placeholder:** the synthesised music bed.
- **Cuts:** world cuts (flash + zoom blur) at 11.77, 22.67 and 29.59 s, and end-card cuts at 37.0 and 52.36 s.

| Time (s) | Beat | Hero words |
|---|---|---|
| 0–5.3 | Panel hook, cyan open | Hacked / Sentence, outline NEVER SEE |
| 5.3–11.77 | Stage line, two cards | Instructions / Hide it, outline INSIDE A PAGE |
| 11.77–14.45 | World: Brave post + Reddit phone | REDDIT |
| 14.45–22.67 | Stage line, cursor, three cards | Gmail / Code / Back |
| 22.67–25.9 | World: The Hacker News | 341 (counter) |
| 25.9–29.59 | Stage line, ClawHub + OpenClaw phones | Passwords, outline API KEYS |
| 29.59–34.9 | World: The Guardian | INSTAGRAM |
| 34.9–37.0 | Stage line, Instagram phone | White House |
| 37.0–38.75 | End card | Not evil |
| 38.75–41.29 | Stage line | Obedient, outline WHATEVER IT READS |
| 41.29–49.62 | Panel hook, three rules | Access / Ask first / Read it |
| 49.62–52.36 | Stage line | Access to? |
| 52.36–55.2 | End card, options | EMAIL / BROWSER / Everything |
