# Doc 3D (style 12)

Faceless documentary Shorts (9:16) built as **real 3D layers**: a narrator tells an art or history story over photoreal rooms. Real objects sit at different depths: a framed artwork, archive photos, a cut-out person, a flag, hands that paint or steal. A perspective camera dollies, tilts and rolls through them with true parallax.

The type system:
- a serif hook stack with a red key word;
- years typed over a red bar;
- a torn name sticker;
- rounded typed titles;
- red stamps and magnifier pills;
- highlighted captions;
- words scattered in depth.

The worlds are joined by these transitions:
- a cloud roll;
- a zoom-through a glowing square;
- a tilt reveal;
- a flare dissolve;
- a pull-back into a glowing square.

The video ends on hands sliding cards in and a glass URL pill, with a halftone film finish.

[![Doc 3D](preview/poster.jpg)](preview/preview.mp4)

**[Watch the example](preview/preview.mp4)** ("Impression, Sunrise", 48.5 s).

## Use it
In Claude Code, say for example:

> Make a doc 3d about why the Mona Lisa became famous. Here's my script: …

or give it a voiceover file. Claude then:
- checks the computer;
- voices the script if needed;
- finds the images (Google, then Wikimedia Commons, then Seedream 5.5 for rooms, skies and hands; real people and artworks are never generated);
- cuts out the people;
- plans one 3D world per sentence;
- builds, checks, renders and finishes the video;
- reports every image source and placeholder.

## What it needs
- Python 3.10+ (numpy, pillow; faster-whisper optional), ffmpeg and Node.js 20+.
- The HyperFrames skill (`npx skills add heygen-com/hyperframes`).
- An OpenRouter key for Seedream 5.5 (`~/.openrouter/api_key`). It costs about $0.02 per image.
- Optional: a Google image search key (`SERPAPI_KEY`, or `GOOGLE_API_KEY` + `GOOGLE_CSE_ID`). Without one, Claude searches Google Images with its own tools.

`scripts/check_setup.py` checks all of this.

## Notes
- The sound kit and the music are synthesised by `tools/sfx_make.py` and `tools/music.py`. No third-party audio is included.
- The fonts are Playfair Display, Barlow Condensed, Lilita One and Inter, all under the SIL Open Font License. They are close matches to the reference's type, not the same fonts.
- The CTA cards are plain CSS file cards, not brand logos.
- The example's artworks and archive images are public-domain Wikimedia Commons files; the rooms, sky and hands are Seedream 5.5 images. All are listed in `example/assets/img/SOURCES.md`.
