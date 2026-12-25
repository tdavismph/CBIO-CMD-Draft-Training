#!/usr/bin/env python3
"""Role names: Ghana name first, generic name in brackets on the first mention in each lesson (decision 1).

For each lesson, finds the first mention of each role in the narration (N: blocks) and adds the bracket there
if the lesson does not have it yet. Run after writing or editing a lesson: python3 tools/first_mention.py [lesson id ...]
Reports lessons where the first mention is a possessive and must be reworded by hand.
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LD = os.path.join(ROOT, "content-src", "lessons")
ROLES = [
    ("Leader Neighbor Trainer", "Care Group Promoter", r"Leader Neighbor Trainers?(?! \()"),
    ("Leader Neighbor", "Care Group Volunteer", r"Leader Neighbors?(?! Trainer)(?! \()"),
    ("Promoter", "nurse supervisor", r"(?<!Care Group )Promoters?(?! \()(?!\))"),
]


def narr_spans(text):
    """Yield (start, end) of narration blocks: from a line starting 'N:' to the next line that starts a new field."""
    for m in re.finditer(r"(?m)^N:.*(?:\n(?!(?:[A-Z]{1,6}(?:\[[^\]]*\])?:|==|\*|V:|W:|C:|LINK:|draw:|\||[+\-!?#>@=]|\d+\.|$)).*)*", text):
        yield m.start(), m.end()


def fix(lid):
    p = os.path.join(LD, lid + ".txt")
    s = open(p, encoding="utf8").read()
    notes = []
    for name, generic, pat in ROLES:
        if re.search(re.escape(name) + r"s? \(" + re.escape(generic), s):
            continue
        done = False
        for a, b in narr_spans(s):
            m = re.search(pat, s[a:b])
            if not m:
                continue
            w = m.group(0)
            nxt = s[a + m.end():a + m.end() + 2]
            if nxt.startswith("'") or nxt.startswith("\u2019"):
                notes.append("%s: first mention of %s is a possessive; reword by hand" % (lid, name))
                done = True
                break
            plural = w.endswith("s")
            s = s[:a + m.end()] + " (%s%s)" % (generic, "s" if plural else "") + s[a + m.end():]
            done = True
            break
        if not done and re.search(pat, s):
            notes.append("%s: %s appears only outside the narration" % (lid, name))
    open(p, "w", encoding="utf8").write(s)
    return notes


if __name__ == "__main__":
    ids = sys.argv[1:] or sorted(f[:-4] for f in os.listdir(LD) if f.endswith(".txt"))
    for lid in ids:
        for n in fix(lid):
            print(n)
