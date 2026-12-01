"""Check that this computer has everything the teach-my-style workflow needs. Changes nothing.

  python scripts/check_setup.py [--engine remotion|hyperframes]
"""
import argparse, os, shutil, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("--engine", choices=["remotion", "hyperframes"], default="remotion")
engine = ap.parse_args().engine
ok = True


def line(good, name, detail="", fix=""):
    global ok
    ok = ok and good
    print(("OK      " if good else "MISSING ") + name + ("  " + detail if detail else "") + ("" if good or not fix else "\n          fix: " + fix))


def ver(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, shell=isinstance(cmd, str), timeout=180).stdout.strip().splitlines()[0]
    except Exception:
        return ""


line(sys.version_info >= (3, 10), "Python 3.10+", sys.version.split()[0], "install Python 3.12 from python.org")
line(bool(shutil.which("ffmpeg") and shutil.which("ffprobe")), "ffmpeg + ffprobe", ver(["ffmpeg", "-version"])[:40], "Windows: winget install Gyan.FFmpeg   Mac: brew install ffmpeg")
node = ver("node --version")
line(bool(node) and int(node.lstrip("v").split(".")[0] or 0) >= 20, "Node.js 20+", node, "install Node.js LTS from nodejs.org")
for mod, pip in (("numpy", "numpy"), ("PIL", "pillow"), ("faster_whisper", "faster-whisper")):
    try:
        __import__(mod)
        line(True, "Python package " + pip)
    except Exception:
        line(False, "Python package " + pip, "", "python -m pip install " + pip)

home = os.path.expanduser("~")
if engine == "remotion":
    roots = [os.path.join(home, ".claude", "skills"), os.path.join(home, ".agents", "skills"), os.path.join(home, ".claude", "plugins")]
    found = False
    for r in roots:
        for dp, dn, fn in os.walk(r):
            if "SKILL.md" in fn and "remotion" in dp.lower():
                found = True
                break
            if dp.count(os.sep) - r.count(os.sep) > 6:
                dn[:] = []
        if found:
            break
    line(found, "Remotion skill for Claude", "", "Claude desktop app: menu > Customize > Plugins > search Remotion > add the official plugin. Terminal: claude plugin marketplace add remotion-dev/claude-code-plugin")
else:
    hf = ver("npx --yes hyperframes --version")
    line(bool(hf), "HyperFrames CLI (npx hyperframes)", hf, "needs Node.js and an internet connection on first run")
    has = any(os.path.exists(os.path.join(home, d, "skills", "hyperframes", "SKILL.md")) for d in (".claude", ".agents"))
    line(has, "HyperFrames skill for Claude", "", "npx skills add heygen-com/hyperframes")

print("\nAll set." if ok else "\nFix the MISSING lines above, then run this again.")
sys.exit(0 if ok else 1)
