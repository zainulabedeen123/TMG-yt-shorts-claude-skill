# Doc Story (style 11)

Faceless documentary Shorts (9:16) in the "rise and fall" story format: a narrator over photoreal worlds. Each world has a camera that never stops, real people cut out of real photos with red head glows, black-and-white worlds with the hero object in red, heavy italic gradient titles, years that rise and roll, torn-paper charts, documents with a red highlighter, stop-motion products, a red flash on the failure, an earth that burns away into a retro-TV call to action, and a halftone film finish.

[![Doc Story](preview/poster.jpg)](preview/preview.mp4)

**[Watch the example](preview/preview.mp4)** ("The fall of Nokia", 43.2 s).

## Use it
In Claude Code, say for example:

> Make a doc story about how Blockbuster lost to Netflix. Here's my script: …

or give a voiceover file. Claude does the following:
- checks the computer;
- voices the script if needed;
- finds the images (Google, then Wikimedia Commons, then Seedream 5.5 for places and props; real people are never generated);
- cuts out the people;
- plans one world per sentence;
- builds, checks, renders and finishes the video;
- reports every image source and placeholder.

## What it needs
- Python 3.10+ (numpy, pillow, scipy; faster-whisper optional), ffmpeg and Node.js 20+.
- The HyperFrames skill (`npx skills add heygen-com/hyperframes`).
- An OpenRouter key for Seedream 5.5 (`~/.openrouter/api_key`), about $0.02 per image.
- Optional: a Google image search key (`SERPAPI_KEY`, or `GOOGLE_API_KEY` + `GOOGLE_CSE_ID`). Without it, Claude searches Google Images with its own tools.

`scripts/check_setup.py` checks all of this.

## Notes
- The sound kit and the music are synthesised by `tools/sfx_make.py` and `tools/music.py`. No third-party audio is included.
- The fonts are Anton, Bebas Neue and Manrope (SIL Open Font License), close matches to the reference's type.
- The example's photos are Wikimedia Commons files with their licences in `example/assets/img/SOURCES.md`. Credit the CC BY / CC BY-SA ones in the video description.
