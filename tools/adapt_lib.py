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


MCHWORDS = r"(?i)\b(CHWs?|CGVs?|MCH|mothers?|bab(?:y|ies)|newborns?|infants?|child(?:ren)?|breast\w*|immuniz\w+|vaccin\w+|under-five|birth\w*|born|pregnan\w+|deaths?|die[sd]?|dying|mortality|casa|autops\w+|midwi\w+|diarrh\w+|pneumonia|malaria|nutrition|malnutrition|undernourish\w+|stunt\w+|antenatal|family planning|Care Group Volunteers?|volunteers?|promoters?|supervisors?|Ministry of Health|MOH|village\w*|rural|register\w*|women|woman|nurses?|vital events?)\b"


def brief(lid, folder="lessons", n=260):
    """Head, then for each section: number, title, visual, bullets, the start of the narration and the kinds of activity."""
    head, secs = split(lid, folder)
    print("[HEAD]\n" + head.rstrip())
    for i, x in enumerate(secs):
        lines = x.rstrip().split("\n")
        nar = " ".join(l[2:].strip() if l.startswith("N:") else l for l in lines if l.startswith("N:") or (l and not re.match(r"^(==|V:|\*|C:|W:|[A-Z]{3,6}(\[|:)|[+\-!?#>@=|]|\d+\.|draw:|LINK:|[A-Z]: )", l)))
        acts = [re.match(r"^([A-Z]{3,6})(\[[^\]]*\])?:", l).group(0) for l in lines if re.match(r"^[A-Z]{3,6}(\[[^\]]*\])?:", l)]
        w = len(x.split())
        print("[%d] %s (%d words)" % (i, lines[0], w))
        for l in lines[1:]:
            if l.startswith(("V:", "*")):
                print("   " + l)
        if nar:
            print("   N> " + nar[:n] + ("..." if len(nar) > n else ""))
        if acts:
            print("   acts: " + " ".join(acts))
        for l in lines:
            if l.startswith("W:"):
                print("   " + l[:110])


def scan(lid, only=None, folder="lessons"):
    """Print, for the numbered sections, each line that holds a word tied to maternal and child health or to MCH role names."""
    head, secs = split(lid, folder)
    for i, x in enumerate(secs):
        if only is not None and i not in only:
            continue
        for l in x.split("\n"):
            m = sorted(set(w.lower() if isinstance(w, str) else w[0].lower() for w in re.findall(MCHWORDS, l)))
            if m:
                print("[%d] {%s} %s" % (i, ",".join(m), l))
