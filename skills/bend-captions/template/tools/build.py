"""Bend Captions build script - rewrite the PLAN part for each video. Run from the project folder:
    python tools/build.py

prep.py printed every word with its index; group() uses those indices. Start with auto() alone, look at the plan
table it prints, then override the phrases that need it (see EDITING_GUIDELINES.md, "Planning the phrases").
Patterns: build_example.py (the worked example) and build_reference.py (the reference reel's 16 phrases).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bc as B

B.setup(".")

# ---- shots: one slow push-in per shot; alternate the zoom so jump cuts read as new angles
for i in range(len(B.SHOTS)):
    B.push(i, 1.00 if i % 2 == 0 else 1.10, 1.05 if i % 2 == 0 else 1.15)

# ---- PLAN (rewrite per video)
# B.group(0, 2, layout="scatter", hero=0)          # the opener: scattered words, a tilted hero
# B.group(3, 6, layout="top", hero=6)              # hero over the top of the head, behind the hair
# B.group(12, 16, layout="arch", hero=13)          # curved around the head (one per video, on the key line)
B.auto(keys=[])                                    # keys = words that must be heroes and blue (product names, numbers)

# ---- cards (optional, in front of everything)
# B.card("me", 0.9, 2.4, text="editor: how do you put text BEHIND people?")
# B.card("comments", 2.4, 3.6, items=[("ana.edit", "how is this done??"), ("tom.reels", "teach this pls")])
# B.card("prompt", 9.2, 12.8, text="put the text behind me, frame by frame", title="Claude")

B.build()
