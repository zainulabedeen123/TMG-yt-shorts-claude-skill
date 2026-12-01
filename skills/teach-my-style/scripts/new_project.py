"""Make a new teach-my-style project folder.

  python scripts/new_project.py "<project folder>" [--name my-video] [--engine remotion|hyperframes]

Creates footage/, references/, assets/{logo,photos,music,sfx,fonts}/, exports/, work/, edit/
and copies CLAUDE.md, STYLE_GUIDE.md, SCENE_PLAN.md, PROGRESS.md and REVIEW_NOTES.md.
Never overwrites a file that already exists.
"""
import argparse, os, pathlib

here = pathlib.Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser()
ap.add_argument("folder")
ap.add_argument("--name")
ap.add_argument("--engine", choices=["remotion", "hyperframes"], default="remotion")
a = ap.parse_args()

root = pathlib.Path(a.folder).expanduser().resolve()
name = a.name or root.name
for d in ["footage", "references", "assets/logo", "assets/photos", "assets/music", "assets/sfx", "assets/fonts",
          "exports", "work/stills", "work/refs", "edit"]:
    (root / d).mkdir(parents=True, exist_ok=True)

for f in ["CLAUDE.md", "STYLE_GUIDE.md", "SCENE_PLAN.md", "PROGRESS.md", "REVIEW_NOTES.md"]:
    dst = root / f
    if dst.exists():
        print("kept     " + str(dst))
        continue
    text = (here / "template" / f).read_text(encoding="utf-8")
    text = text.replace("{{NAME}}", name).replace("{{ENGINE}}", a.engine.capitalize() if a.engine == "remotion" else "HyperFrames")
    dst.write_text(text, encoding="utf-8")
    print("created  " + str(dst))

print(f"\nProject ready: {root}")
print("Next: put raw footage in footage/, 5-10 style references in references/, logo/music/sfx in assets/,")
print("then follow references/stages.md from Stage 1.")
