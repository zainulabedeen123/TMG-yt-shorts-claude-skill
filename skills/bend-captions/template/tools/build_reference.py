"""Bend Captions phrase plan of the REFERENCE reel (4:3 preview, 20.3 s) - a pattern library: how each of its 16 phrases was laid out.
The reference footage is not included (third-party reel); read it, copy the group() patterns into your own build.py.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bc as B

B.setup(".")
for i in range(len(B.SHOTS)): B.push(i, 1.0, 1.0)      # the reference footage already carries its own push-ins
B.group(0, 3, layout="scatter", hero=1)                                  # This text effect is
B.group(4, 6, layout="top", hero=6)                                      # all over Reels,
B.group(7, 12, layout="stack", hero=10, side="right")                    # but no one / tells / you that
B.group(13, 17, layout="stack", hero=16, hero2=17, side="left")          # you don't need / after / effects
B.group(18, 24, layout="stack", hero=21, blue=False)                     # or a motion / designer / to make it.
B.group(25, 26, layout="stack", hero=26, blue=False)                     # In / fact,
B.group(27, 31, layout="top", hero=31)                                   # now you can use + claude over the head
B.group(32, 37, layout="arch", hero=35)                                  # to put the text behind you,
B.group(38, 40, layout="stack", hero=40, hero2=38, hero2_blue=False)     # frame / by / frame.
B.group(41, 46, layout="lines", blue=False)                              # You just / need to / give it
B.group(47, 49, layout="top", hero=49)                                   # the right skill.
B.group(50, 53, layout="stack", hero=53, side="right")                   # To save your / time,
B.group(54, 57, layout="bend", hero=56)                                  # we already built it.
B.group(58, 60, layout="stack", hero=59, fix="TEXT", caps=True)          # Comment / TEXT / and
B.group(61, 63, layout="bend", hero=63, blue=False, rot=-28)             # we will share
B.group(64, 66, layout="stack", hero=66)                                 # it with / you.
B.card("me", 0.96, 2.40, text="editor: how do you put text BEHIND people?")
B.card("comments", 2.46, 3.62, items=[("lena.cuts", "how is the text BEHIND him??"), ("ana.edit", "this has to be After Effects"),
                                      ("tom.reels", "teach this pls"), ("mia.edits", "what app is this")])
B.card("prompt", 9.2, 12.8, text="put the text behind me, frame by frame")
B.build()
