# Prompts for each stage

These are written so the user can paste them into Claude Code themselves, and so Claude can follow them. Words in `<angle brackets>` are filled in. All prompts assume Claude reads `CLAUDE.md` and `STYLE_GUIDE.md` first.

## Stage 1: Setup
> Set up this folder as a video editing project. Check which files I've put in footage/, references/ and assets/ and tell me what's missing. Make a `<Remotion | HyperFrames>` project in edit/, install anything that's missing, and transcribe my footage with a timestamp on every word, flagging any word you're not sure about. Then render a 3-second test with my footage, its audio and one line of text, so I know everything works.

## Stage 2a: Rough cut
> Transcribe the footage and flag any word you're not sure about. Find retakes, mistakes, filler words and long pauses. Show me a cut list (time, what goes, why) before you change anything.

After the user reviews it:
> Here are my changes to the cut list: `<keep the pause at 0:42, "Remotion" is spelled like this, keep the second take at 1:10>`. Apply the approved cuts, render a rough cut, and track where every word lands after the cuts so captions and animations stay in sync later.

## Stage 2b: Style guide
> Study everything in references/. For the videos, pull out frames to study the movement and timing. Write a style guide covering fonts, colours, backgrounds, textures, how I'm framed, where captions sit and how they look, how things move (transitions, text entrances, timing) and the pacing. Save it as STYLE_GUIDE.md and make sure CLAUDE.md tells every future session to read it first. Also record these standing instructions: `<…>`.

## Stage 3: Style test
> Before animating anything, make three still images using real lines from my video: one of me with captions, one full-screen text scene and one diagram. Save them at full size and at phone size.

Feedback (be specific, the way you'd brief a human editor):
> Feedback on the stills: `<the font should be heavier / the brand colour is #… / the crop cuts off my head / captions are too low>`. Only change what I mention, then show me the three frames again.

Checkpoint:
> I like all three. Update STYLE_GUIDE.md with everything we decided.

## Stage 4: Animation test
> Make a 5–10 second sample from my rough cut with captions synced to my words and one animation in my style. Build text and graphics as separate pieces so they can be changed later. Render it.

Feedback:
> Feedback on the sample: `<captions appear too early / the text doesn't stay up long enough / the transition is too fast for the tone / I'm framed differently than in the stills>`.

Lock-in:
> This sample is the standard for the whole video. Write its exact timings, easings, caption behaviour and transitions into STYLE_GUIDE.md.

## Stage 5: Storyboard
> Make a scene plan for the whole video. For every scene give the time range, the words being said, whether it's me or a full-screen visual, the design, the animation, the assets it needs and any sound cues. Keep me on screen when I'm saying something personal, use graphics when I'm explaining an idea, a comparison, a process or a number, and never change what I'm saying to fit a design.

## Stage 6: Final edit
> Build the full video from the scene plan, using the approved style and the animation sample. Add captions from the corrected transcript. Check for missing files, text overflow, timing and audio sync problems, then render a full review copy.

Review round:
> Here are my notes on the review copy: `<0:14 the diagram comes in too late; 0:52 use my logo instead of the placeholder; 1:30 keep me on screen here>`. Apply them and render the next review copy.

Sound design:
> The visuals are locked. The emotion of this video is `<calm and confident / high energy>`. Use music from `<assets/music / the YouTube Audio Library>` that fits it, add sound effects on the main visual hits, keep the music well under my voice and finish at about −14 LUFS.

Final export:
> Do a final check on captions, framing, readability, missing assets, placeholders and audio, then export the final video into exports/.

## Save as a skill
> Turn this workflow and my approved style into a skill called `<name>`, so next time I can drop in footage and say "edit this with `<name>`".
