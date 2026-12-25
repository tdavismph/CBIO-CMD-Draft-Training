#!/usr/bin/env python3
"""Writes the team study guides (content-src/print/study-mNN.md) from tools/study_guides_1.py and study_guides_2.py."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(__file__))
from course_def import MODULES
import study_guides_1, study_guides_2
G = dict(study_guides_1.G); G.update(study_guides_2.G)
mods = {m[0]: m for m in MODULES}
for n, g in sorted(G.items()):
    md = ["# Team study guide, Module %d: %s" % (n, mods[n][2]), "",
          "For %s. Plan about %s. One person leads. One person writes. This guide produces %s." % (g["who"], g["time"], g["makes"]), "",
          "Ghana's project is the example in the lessons. Wherever your own project differs, write your own answer.", "",
          "## Before you meet", ""] + ["- " + b for b in g["before"]] + [""]
    for i, p in enumerate(g["parts"]):
        title, mins, qs, head = p[0], p[1], p[2], p[3]
        md += ["## Part %d. %s (%d minutes)" % (i + 1, title, mins), ""]
        if head:
            rows = p[4]
            md += ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join([r] + [""] * (len(head) - 1)) + " |" for r in rows] + [""]
        md += ["%d. %s" % (j + 1, q) for j, q in enumerate(qs)] + [""]
    md += ["## What the team takes away", ""] + ["- " + a for a in g["away"]] + ["",
          "Draft for review. See the lessons' source notes for sources and points not yet verified.", ""]
    open(os.path.join(ROOT, "content-src", "print", "study-m%02d.md" % n), "w", encoding="utf8").write("\n".join(md))
print("%d study guides written" % len(G))
