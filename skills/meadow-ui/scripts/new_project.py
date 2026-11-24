"""Start a new Meadow UI project from the skill's template.

  python scripts/new_project.py "<project folder>" [--fmt short|long]            # empty project for a new video
  python scripts/new_project.py "<project folder>" --example [--fmt short|long]  # the worked example, ready to build

The project folder must not exist yet (or be empty). Nothing in the skill folder is changed.
"""
import sys, os, shutil, argparse
ap = argparse.ArgumentParser()
ap.add_argument("dest"); ap.add_argument("--example", action="store_true"); ap.add_argument("--fmt", default="short", choices=["short", "long"])
a = ap.parse_args()
skill = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dest = os.path.abspath(a.dest)
if os.path.isdir(dest) and os.listdir(dest): sys.exit(f"stop: {dest} already has files in it. Pick a new folder.")
shutil.copytree(os.path.join(skill, "template"), dest, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", ".gitkeep", "*.md"))
for d in ("assets/img/logos", "assets/music", "assets/voice", "compositions"): os.makedirs(os.path.join(dest, d), exist_ok=True)
shutil.copyfile(os.path.join(dest, "assets", f"wallpaper_{a.fmt}.jpg"), os.path.join(dest, "assets", "wallpaper.jpg"))
if a.example:
    shutil.copytree(os.path.join(skill, "example", "assets"), os.path.join(dest, "assets"), dirs_exist_ok=True)
    shutil.copyfile(os.path.join(dest, "tools", "build_example.py"), os.path.join(dest, "tools", "build.py"))
    print("example project ready:", dest)
    print(f"next, from that folder:  python tools/build.py .{' --fmt long' if a.fmt == 'long' else ''}   then the music, check and render commands in example/README.md")
else:
    print("project ready:", dest)
    print(f'next, from that folder:  python tools/prep.py "<voiceover>" --fmt {a.fmt} --avatar "<photo>"')
