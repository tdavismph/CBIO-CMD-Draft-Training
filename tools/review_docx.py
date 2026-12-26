#!/usr/bin/env python3
"""Makes a Word file of each review text in review/course-text/, for bringing into the shared review document.

  python3 tools/review_docx.py <output folder>

Each line of course text becomes its own paragraph (in the .md files the paragraphs of one narration sit on
consecutive lines, which Word would run together). Needs pandoc."""
import os, re, sys, glob, subprocess, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for f in sorted(glob.glob(os.path.join(ROOT, "review/course-text/*.md"))):
    name = os.path.basename(f)[:-3]
    if name == "ALL":
        continue
    lines, o = open(f, encoding="utf8").read().split("\n"), []
    for i, l in enumerate(lines):
        o.append(l)
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        special = lambda x: bool(re.match(r"^(\s*([-+]|\d+\.)\s|\||#)", x))
        if l.strip() and nxt.strip() and not (special(l) and special(nxt)):
            o.append("")
    tmp = tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf8"); tmp.write("\n".join(o)); tmp.close()
    subprocess.run(["pandoc", "-f", "markdown-smart-auto_identifiers+pipe_tables", "-t", "docx", "-o", os.path.join(out, name + ".docx"), tmp.name], check=True)
    os.unlink(tmp.name)
    print(name + ".docx", os.path.getsize(os.path.join(out, name + ".docx")))
