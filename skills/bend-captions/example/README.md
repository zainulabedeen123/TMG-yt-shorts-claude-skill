# Bend Captions: worked example

This is a 20.4 s, 9:16 talking-head clip of the GPT-6.2 launch Short, made from three takes joined with two hard cuts (9.68 s and 16.12 s). The finished render is `../preview/preview.mp4`.

`assets/` holds:
- `example_talk.mp4`: the footage with its voice;
- `cutout.webm`: the presenter cut-out, so the slow cut-out step is skipped;
- `words.json`: the checked word timings.

## Rebuild it
Run these from any folder, with `<skill>` the folder of this skill:

```
python "<skill>/scripts/new_project.py" "<new folder>" --example
cd "<new folder>"
python tools/prep.py example_talk.mp4 --cuts 9.68,16.12 --words example_words.json
python tools/build.py
npx hyperframes check
npx hyperframes render --fps 30 --quality delivery -o ../render.mp4
python tools/finish.py ../render.mp4 ../example_final.mp4
```

## The plan (tools/build_example.py)
| # | Time | Phrase (hero in brackets) | Layout | Hero |
|---|---|---|---|---|
| 0 | 0.0 | [OpenAI] just dropped | scatter | blue |
| 1 | 1.3 | a new AI [model!] | top | blue |
| 2 | 3.1 | Here's the [receipt.] | stack | blue |
| 3 | 4.9 | Two [models.] | stack | white |
| 4 | 5.9 | [Astra] for your hardest work. | arch | blue |
| 5 | 8.0 | Sol for everything else. | stack | blue |
| … | 9.7–20.4 | the rest is planned by `auto(keys=["chatgpt", "api", "lamp", "racing", "worth"])` | stack / top / bend / lines | mixed |

Cards:
- a Claude prompt card ("build a playable racing game") at 9.74–13.9;
- three comment bubbles at 18.9–20.3.

The voice is used as recorded. The synthesised pad bed sits 20 dB under it, with a click on every word, a sub hit on both cuts and a pop on each card. The file is finished at −14 LUFS with a −1 dBTP true peak.
