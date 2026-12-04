"""Build a VibezCut project for a finished Lime Studio short: the rendered graphics on V1 and the
voice, music and SFX stems on A1-A3 (each a separate, adjustable track), section markers, saved as .fcproj.

  python vibezcut_project.py OUT.fcproj VIDEO.mp4 VOICE.wav MUSIC.wav SFX.wav [--markers markers.json]
markers.json: [{"t": seconds, "name": "..."}]. Then open it: open -a VibezCut OUT.fcproj
"""
import argparse, json, os
from vc_mcp import VC
TPS = 254016000000  # VibezCut ticks per second
ap = argparse.ArgumentParser()
ap.add_argument("out"); ap.add_argument("video"); ap.add_argument("voice"); ap.add_argument("music"); ap.add_argument("sfx")
ap.add_argument("--markers"); ap.add_argument("--name", default="Short 9x16 - Lime Studio")
a = ap.parse_args()
v = VC(); run = lambda i, p={}: v.call("command_run", {"id": i, "params": p})
run("file.newProject", {"name": os.path.splitext(os.path.basename(a.out))[0]})
ids = v.call("media_import", {"paths": [os.path.abspath(p) for p in (a.video, a.voice, a.music, a.sfx)]})["items"]
run("file.newSequence", {"name": a.name, "width": 1080, "height": 1920, "fps": 30, "sampleRate": 48000, "video": 1, "audio": 3, "mix": "Stereo", "trackType": "Standard"})
run("timeline.place", {"item": ids[0], "track": "V1", "seconds": 0, "insert": False, "audio": False})
for k, nm in ((1, "Voice"), (2, "Music"), (3, "SFX")):
    run("timeline.place", {"item": ids[k], "track": f"A{k}", "seconds": 0, "insert": False, "video": False})
    run("timeline.setTrack", {"track": f"A{k}", "name": nm})
run("timeline.setTrack", {"track": "V1", "name": "Graphics"})
for m in json.load(open(a.markers)) if a.markers else []:
    run("markers.add", {"target": "program", "time": int(m["t"] * TPS), "name": m["name"]})
run("file.saveAs", {"path": os.path.abspath(a.out)})
print("saved", a.out)
