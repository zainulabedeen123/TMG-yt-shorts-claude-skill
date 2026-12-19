"""Bend Captions build for the worked example (GPT-6.2 launch, 20.4 s, 9:16). Run from the project folder:
    python tools/build.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bc as B

B.setup(".")
# shots: prep found the cuts (or they were given with --cuts); push-ins alternate so jump cuts read as new angles
B.push(0, 1.00, 1.05)
if len(B.SHOTS) > 1: B.push(1, 1.10, 1.15)
if len(B.SHOTS) > 2: B.push(2, 1.00, 1.06)

# phrases planned by hand where the default would not match the reference's rhythm
B.group(0, 2, layout="scatter", hero=0)                 # OpenAI just dropped        (opener: scattered, hero tilted)
B.group(3, 6, layout="top", hero=6)                     # a new AI model!            (hero over the head)
B.group(7, 9, layout="stack", hero=9)                   # Here's the receipt.
B.group(10, 11, layout="stack", hero=11, blue=False)    # Two models.
B.group(12, 16, layout="arch", hero=12)                 # Astra for your hardest work.  (arch around the head)
B.group(17, 20, layout="stack", hero=17)                # Sol for everything else.
B.auto(keys=["chatgpt", "api", "lamp", "racing", "worth"])
B.card("prompt", 9.74, 13.9, text="build a playable racing game", title="Claude")
B.card("comments", 18.9, 20.3, items=[("ana.edit", "Astra or Sol??"), ("tom.reels", "worth it for coding"), ("mia.edits", "the receipt bit lol")])
B.build()
