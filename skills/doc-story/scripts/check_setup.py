"""Check that this computer has everything the Doc Story skill needs. Changes nothing.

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
for mod, pip in (("numpy", "numpy"), ("PIL", "pillow"), ("scipy", "scipy")):
    try: __import__(mod); line(True, "Python package " + pip, "")
    except Exception: line(False, "Python package " + pip, "", "python -m pip install " + pip)
try: __import__("faster_whisper"); line(True, "Python package faster-whisper", "(word timings)")
except Exception: print("OPTIONAL faster-whisper not installed: prep.py falls back to `npx hyperframes transcribe` (fine)")
hf = ver("npx --yes hyperframes --version")
line(bool(hf), "HyperFrames CLI (npx hyperframes)", hf, "needs Node.js and an internet connection on first run")
home = os.path.expanduser("~")
has = any(os.path.exists(os.path.join(home, d, "skills", "hyperframes", "SKILL.md")) for d in (".claude", ".agents"))
line(has, "HyperFrames skill for Claude", "", "npx skills add heygen-com/hyperframes")
key = os.environ.get("OPENROUTER_API_KEY") or os.path.exists(os.path.join(home, ".openrouter", "api_key"))
line(bool(key), "OpenRouter key (Seedream 5.5 image fallback)", "", "put the key in ~/.openrouter/api_key or set OPENROUTER_API_KEY")
g = os.environ.get("SERPAPI_KEY") or (os.environ.get("GOOGLE_API_KEY") and os.environ.get("GOOGLE_CSE_ID"))
print(("OK      " if g else "OPTIONAL") + " Google image search key" + ("" if g else
      ": none set. images.py google needs SERPAPI_KEY, or GOOGLE_API_KEY + GOOGLE_CSE_ID. Without it Claude searches Google Images with its own web/browser tools and downloads with images.py get."))
print("\nAll set." if ok else "\nFix the MISSING lines above, then run this again.")
sys.exit(0 if ok else 1)
