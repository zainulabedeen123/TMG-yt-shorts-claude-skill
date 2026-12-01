# Checkpoint checklists

Go through the list yourself first (look at frames with `ffmpeg -ss <t> -i <file> -frames:v 1 <out>.jpg`, and contact sheets), fix what you can, then hand the list to the user.

## Rough cut (Stage 2a)
- [ ] Sentences flow; nothing cut mid-word or mid-thought.
- [ ] No context lost (a cut retake did not take the only full version of a point).
- [ ] Pauses feel natural; the ones that help the delivery are kept.
- [ ] No audio clicks or jumps at joins.
- [ ] The face stays in frame and the jump cuts are not jarring (note any that need a punch-in later).
- [ ] Names and technical terms in the transcript are corrected.

## Stills (Stage 3), judged at phone size
- [ ] Font family, weight and size match the references.
- [ ] Spacing, margins and safe areas (nothing under platform UI).
- [ ] Colours and brand colour; background and texture.
- [ ] Crop and framing of the speaker.
- [ ] Every word readable in one glance.

## Animation sample (Stage 4), watched with sound
- [ ] Captions match the words and appear on time.
- [ ] Visuals arrive at the right moment (on the word they illustrate).
- [ ] The animation is easy to follow.
- [ ] Text stays up long enough to read (about 0.3 s per word, at least 1 s).
- [ ] Transitions fit the tone.
- [ ] The speaker is framed the same way throughout.

## Review copy (Stage 6)
- [ ] Matches the scene plan; every scene present.
- [ ] No missing files, placeholders or overflowing text.
- [ ] Captions in sync from start to end (check the last minute too: drift shows there).
- [ ] Audio in sync with the picture.

## Final export (Stage 6)
- [ ] Captions, framing and readability checked once more.
- [ ] No missing assets or placeholders.
- [ ] Loudness about −14 LUFS integrated, peaks under −1 dBTP:
      `ffmpeg -i exports/<final>.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12`
- [ ] Right size and frame rate for the platform (9:16 1080×1920 for Shorts/Reels, 16:9 1920×1080 for YouTube).
