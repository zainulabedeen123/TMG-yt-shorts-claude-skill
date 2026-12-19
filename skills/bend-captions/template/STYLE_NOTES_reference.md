# Bend Captions: notes on the reference reel

The source is a 20.3 s screen recording of a caption tool, played back in an editor's PROGRAM monitor. The monitor shows a 4:3 talking-head edit (456x342 px in the recording, at 25 fps) with the captions burned in. The code panel beside it names the recipe:

```
BendText(glass=True, lowercase=True, track=-0.06)
Arch("to put the text behind you", hug="hair", R=150)
GlassBlue("#6AB0DE", heroes=[...])
Cards("me:", "comments", "prompt")
MatAnyone2(person)            # matte -> the text sits behind the person
Clicks(per_word=True) + Sub(cuts)   lufs = -14   render 25 fps
```

The editor window around the monitor is a showcase wrapper and is **not** part of the style. Only what is inside the monitor is replicated. The reel itself is third-party and is never shipped with this skill.

All sizes below are in **U** = pixels of the 456 px-wide monitor. bc.py scales them: 1 U = min(W, H·4/3)/456, plus 18% for vertical frames.

## 1. Type
- **Font:** a heavy grotesk. Inter Tight 800 (small and mid words) and 900 (heroes) is the open-source match, with tight tracking (−0.05 em; the code says −0.06).
- **Case:** lowercase everywhere except the first word of a sentence ("This", "In", "You", "To", "Comment"). Proper nouns are lowercase too ("claude", "reels", "after effects"). One exception: the all-caps hero "TEXT" in "Comment TEXT and".
- **Sizes (U):** small/lead words ≈ 21, mid ≈ 30, hero ≈ 60, the caps mega word ≈ 84.
- **White words:** pure white with a soft dark drop shadow and a faint light-grey bevel under the bottom edge. Big white heroes ("designer", "fact,", "frame") carry the same bevel, deeper.
- **Glass-blue heroes:** the face is a vertical gradient (#B9DEF6 → #8CC6EC → #6AB0DE → #4C95CF → #3F86C4) with a 3D extrusion of the same letters in #2C6AA0, stepped down and right about 0.06 em, plus a soft blue glow. About two heroes in three are blue; the rest are white.

## 2. Layout
One phrase is on screen at a time. A phrase is 2 to 7 words: small white lead words plus **one** hero, sometimes a second (hero2: "after / effects", "frame / by / frame."). The phrase is laid out around the head and kept off the face.

| Layout | In the reel | What it does |
|---|---|---|
| scatter | 0.00 "This text effect is" | The opener. "This" stands vertical (−90°), the hero is tilted in 3D, the tail words are rotated −20° to −30°. |
| top | 1.30 "all over reels,"; 8.48 "now you can use claude"; 13.90 "the right skill." | The hero sits over the top of the head, partly **behind the hair**, with the lead words small above or beside it. |
| stack | 2.46, 3.82, 5.38, 7.68, 11.76, 14.94, 17.16, 19.18 | Lines stacked beside the head. The lead line is left-aligned, the hero is big under it and the tail is right-aligned under the hero. |
| arch | 9.58 "to put the text behind you," | The phrase curves round the head, letter by letter, reading clockwise from left shoulder height over the crown to the right side. The hero sits at the crown. R ≈ 150 U in the reel's code. |
| bend | 16.02 "we already built it." (slopes down to the right); 18.68 "we will share" (slopes up) | Words on a slanted baseline at ±20° to 30°, the hero at the end. |
| lines | 12.82 "You just / need to / give it" | 2 to 3 mid-size white lines, left-aligned and centred on each other. No big hero. |

Text is **behind** the person (a matte of the presenter is laid over it), except where it would vanish under the body. Then it moves in front. In the reel only 2 words are in front.

## 3. Motion
- **Word in:** each word appears on its own spoken word, about 0.03 s early, and slides in sideways from the side of the head it sits on. Heroes travel about half their own width plus 14 U and come out of a horizontal-only motion-blur smear (≈ 22 U → 0) over ≈ 0.24 s, expo.out. Small and mid words travel a quarter of their width plus 6 U, with ≈ 10 U blur, over ≈ 0.18 s. Arched letters fade in from 125% scale with a round blur over 0.20 s, 0.012 s apart.
- **Hold:** the phrase builds and stays until the next phrase starts, at most 1.4 s after its last word in a pause.
- **Out:** a 0.14 s blur-fade (blur up to ≈ 10 px, opacity to 0), all words together.
- **Cuts:** 4 hard cuts (3.64, 7.64, 12.84, 14.98). Captions are gone ≈ 0.1 s **before** each cut, so a cut never shows a half-built phrase. There are no transitions: they are straight cuts. Each shot slowly pushes in (≈ 100 → 105%) around the head.

## 4. Cards (in front of everything)
- **"me:" note** (0.96–2.40): frosted glass (white 55%, blur, a 1 px white border), radius ≈ 10 U, a bold "me:" title, an avatar dot, and one line, "editor: how do you put text BEHIND people?". It pops in out of a blur (86% → 100%, back.out, ≈ 0.26 s) and leaves with a 0.16 s blur-fade.
- **Comments** (2.46–3.62): 4 dark bubbles (#1C1C1E at 92%, radius 8 U, a coloured initial avatar, a bold username, a blue verified dot, "1h Reply"). They stack in a staggered column on the left and drop in 0.09 s apart (back.out, out of a blur).
- **Prompt card** (9.2–12.8): a white card at the top right with "✳ Claude", an input box with an orange border, orange prompt text ("put the text behind me, frame by frame") and a round orange send button. A second card shows faintly behind it.

## 5. Sound
- **Voice:** clean and dry.
- **Bed:** a soft synth pad over a 55 Hz drone (energy at ≈ 194 Hz G3, ≈ 339 Hz E4 and a sustained ≈ 570 Hz band), far under the voice (≈ −20 dB).
- **Sub hits:** low thumps on every cut (3.68, 7.68, 12.88, 15.03), 90 → 40 Hz.
- **Clicks:** faint broadband ticks on the words (most of the bright transients are the voice's own S sounds).
- **Loudness:** the recording measures −17.2 LUFS (the code asks for −14). This skill finishes at −14 LUFS, −1 dBTP.

## 6. Rhythm
16 phrases in 20.3 s is one new phrase every 1.27 s, with a mean of 4.2 words per phrase. There are 5 shots, averaging 4 s each. Cards cover the first 3.6 s (the hook) and the "how" moment (9.2–12.8).
