"""Helpers used while adapting lessons from the MCH draft (tdavismph/CBIO-draft-training).

show(lid)   prints the MCH source lesson with a number on each section.
adapt(lid, head=..., repl={n: text or None}, after={n: text}, subs=[(old, new)], out=None)
            copies the MCH lesson, replaces the header, replaces or deletes numbered sections,
            inserts sections after a numbered one, applies exact substitutions, and writes
            content-src/lessons/<out or lid>.txt. A substitution that matches nothing is an error.
The MCH draft is expected at ../src/CBIO-draft-training or in the folder named by MCH_SRC.
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MCH = os.environ.get("MCH_SRC", "/home/claude/src/CBIO-draft-training")


def split(lid, folder="lessons"):
    s = open(os.path.join(MCH, "content-src", folder, lid + ".txt"), encoding="utf8").read()
    parts = re.split(r"(?m)^(?=== )", s)
    return parts[0], parts[1:]


def show(lid, folder="lessons", only=None):
    head, secs = split(lid, folder)
    print("[HEAD]\n" + head.rstrip())
    for i, x in enumerate(secs):
        if only is None or i in only:
            print("[%d] %s" % (i, x.rstrip()))


def adapt(lid, head=None, repl=None, after=None, subs=None, out=None, folder="lessons", before_all=None):
    h, secs = split(lid, folder)
    repl, after, subs = repl or {}, after or {}, subs or []
    res = []
    for i, x in enumerate(secs):
        if i in repl:
            if repl[i] is not None:
                res.append(repl[i].strip("\n") + "\n\n")
        else:
            res.append(x.rstrip("\n") + "\n\n")
        if i in after:
            res.append(after[i].strip("\n") + "\n\n")
    body = "".join(res)
    text = ((head.strip("\n") + "\n\n") if head is not None else h) + body
    for old, new in subs:
        if old not in text:
            raise SystemExit("%s: substitution matched nothing: %r" % (lid, old[:80]))
        text = text.replace(old, new)
    p = os.path.join(ROOT, "content-src", folder, (out or lid) + ".txt")
    open(p, "w", encoding="utf8").write(text.rstrip("\n") + "\n")
    print("wrote", p, len(text.split()), "words")
