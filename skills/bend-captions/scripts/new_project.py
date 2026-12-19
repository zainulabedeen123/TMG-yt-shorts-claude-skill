"""Start a new Bend Captions project from the skill's template.

  python scripts/new_project.py "<project folder>"              # empty project for a new video
  python scripts/new_project.py "<project folder>" --example    # the worked example (footage, cut-out, checked words)

The project folder must not exist yet (or be empty). Nothing in the skill folder is changed.
"""
import sys, os, shutil, argparse
ap = argparse.ArgumentParser()
ap.add_argument("dest"); ap.add_argument("--example", action="store_true")
a = ap.parse_args()
skill = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dest = os.path.abspath(a.dest)
if os.path.isdir(dest) and os.listdir(dest): sys.exit(f"stop: {dest} already has files in it. Pick a new folder.")
shutil.copytree(os.path.join(skill, "template"), dest, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", ".gitkeep", "*.md"))
for d in ("assets/face", "assets/music", "assets/sfx", "assets/voice", "compositions"): os.makedirs(os.path.join(dest, d), exist_ok=True)
if a.example:
    ex = os.path.join(skill, "example", "assets")
    shutil.copyfile(os.path.join(ex, "example_talk.mp4"), os.path.join(dest, "example_talk.mp4"))
    shutil.copyfile(os.path.join(ex, "cutout.webm"), os.path.join(dest, "assets", "face", "cutout.webm"))   # saves the slow cut-out
    shutil.copyfile(os.path.join(ex, "words.json"), os.path.join(dest, "example_words.json"))
    shutil.copyfile(os.path.join(dest, "tools", "build_example.py"), os.path.join(dest, "tools", "build.py"))
    print("example project ready:", dest)
    print('next, from that folder:  python tools/prep.py example_talk.mp4 --cuts 9.68,16.12 --words example_words.json')
    print("then:                     python tools/build.py   (see example/README.md)")
else:
    print("project ready:", dest)
    print('next, from that folder:  python tools/prep.py "<talking head.mp4>"')
