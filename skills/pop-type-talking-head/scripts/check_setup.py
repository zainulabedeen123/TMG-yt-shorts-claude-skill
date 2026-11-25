"""Check that this computer has everything the Pop Type Talking Head skill needs. Changes nothing.

  python scripts/check_setup.py
"""
import shutil, subprocess, sys, os
ok = True
def line(good, name, detail, fix=""):
    global ok
    ok = ok and good
    print(("OK      " if good else "MISSING ") + name + ("  " + detail if detail else "") + ("" if good or not fix else "\n          fix: " + fix))
def ver(cmd):
    try: return subprocess.run(cmd, capture_output=True, text=True, shell=isinstance(cmd, str), timeout=180).stdout.strip().splitlines()[0]
    except Exception: return ""
line(sys.version_info >= (3, 10), "Python 3.10+", sys.version.split()[0], "install Python 3.12 from python.org")
line(bool(shutil.which("ffmpeg") and shutil.which("ffprobe")), "ffmpeg + ffprobe", ver(["ffmpeg", "-version"])[:40], "Windows: winget install ffmpeg   Mac: brew install ffmpeg")
node = ver("node --version")
line(bool(node) and int(node.lstrip("v").split(".")[0] or 0) >= 20, "Node.js 20+", node, "install Node.js LTS from nodejs.org")
for mod, pip in (("numpy", "numpy"), ("PIL", "pillow")):
    try: __import__(mod); line(True, "Python package " + pip, "")
    except Exception: line(False, "Python package " + pip, "", "python -m pip install " + pip)
try: __import__("faster_whisper"); line(True, "Python package faster-whisper", "(word timings)")
except Exception: print("OPTIONAL faster-whisper not installed: prep.py falls back to `npx hyperframes transcribe` (fine)")
hf = ver("npx --yes hyperframes --version")
line(bool(hf), "HyperFrames CLI (npx hyperframes)", hf, "needs Node.js and an internet connection on first run")
home = os.path.expanduser("~")
has = any(os.path.exists(os.path.join(home, d, "skills", "hyperframes", "SKILL.md")) for d in (".claude", ".agents"))
line(has, "HyperFrames skill for Claude", "", "npx skills add heygen-com/hyperframes")
print("\nAll set." if ok else "\nFix the MISSING lines above, then run this again.")
sys.exit(0 if ok else 1)
