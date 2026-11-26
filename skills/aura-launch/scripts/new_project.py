"""Start a new Aura Launch project from the skill's template.

  python scripts/new_project.py "<project folder>"              # empty project for a new video
  python scripts/new_project.py "<project folder>" --example    # the worked example, ready to build

The project folder must not exist yet (or be empty). Nothing in the skill folder is changed.
The format (long 16:9 / short 9:16 / square 1:1) is chosen at build time: python tools/build.py . --fmt long
"""
import sys, os, shutil, argparse
ap = argparse.ArgumentParser()
ap.add_argument("dest"); ap.add_argument("--example", action="store_true")
a = ap.parse_args()
skill = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dest = os.path.abspath(a.dest)
if os.path.isdir(dest) and os.listdir(dest): sys.exit(f"stop: {dest} already has files in it. Pick a new folder.")
shutil.copytree(os.path.join(skill, "template"), dest, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", ".gitkeep", "*.md"))
for d in ("assets/img/creatives", "assets/img/screens", "assets/img/photos", "assets/music", "assets/voice", "compositions"): os.makedirs(os.path.join(dest, d), exist_ok=True)
if a.example:
    shutil.copytree(os.path.join(skill, "example", "assets"), os.path.join(dest, "assets"), dirs_exist_ok=True)
    shutil.copyfile(os.path.join(skill, "example", "brand.json"), os.path.join(dest, "brand.json"))
    shutil.copyfile(os.path.join(dest, "tools", "build_example.py"), os.path.join(dest, "tools", "build.py"))
    print("example project ready:", dest)
    print("next, from that folder:  python tools/build.py . --fmt long   then the music, check and render commands in example/README.md")
else:
    print("project ready:", dest)
    print('next: fill brand.json (name, domain, logo), drop screenshots/creatives in assets/img/, then from that folder:  python tools/prep.py "<voiceover>"')
