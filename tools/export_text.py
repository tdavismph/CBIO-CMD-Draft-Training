#!/usr/bin/env python3
"""Writes all the words of the course as one text for review: every lesson, slide by slide (words on the slide, narration,
tables, exercises with their answers and explanations, what-if cards), then the unit tests and the glossary.

  python3 tools/export_text.py [--mch <path to a copy of tdavismph/CBIO-draft-training>]

writes review/course-text/NN-<name>.md (one file for each module) and review/course-text/ALL.md.

Each lesson and slide carries its identifier in square brackets, for example [m07-l3] and [m07-l3 s05]. Keep the
identifiers when you edit: they are how an edited copy is matched back to the lesson files.

Marks for text shared with the MCH course (the first CBIO+ course, tdavismph/CBIO-draft-training). About a quarter of this
course's text is the same as, or close to, the text of the same lesson there. So that a reviewer does not read it twice:

  [MCH same]      at the start of a line: the line is word for word the same as in the MCH course.
  [MCH changed]   the line is nearly the same; the line in italics under it says what differs.
  A note under a slide's heading says when the whole slide is the same.

The marks are worked out by comparing this course's built lessons with the MCH course's, so the MCH repository must be at
hand: --mch, or the environment variable MCH_REPO, or a folder CBIO-draft-training beside this repository. Without it the
tool stops, unless --no-marks is given. The marks are not course text."""
import json, os, re, glob, sys, difflib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, "docs/content/en/course.json"), encoding="utf8"))
OUT = os.path.join(ROOT, "review/course-text")
SEC = {"intro": "Introduction", "try": "Try it first", "teach": "Lesson", "practice": "Practice", "whatif": "What if?", "check": "Knowledge check", "jobaid": "Job aid", "faith": "Faith content (optional, not scored)"}
KIND = {"mcq": "Multiple choice", "blank": "Fill in the blank", "match": "Matching pairs", "order": "Put in order", "sort": "Sort into groups", "calc": "Calculation", "scen": "Branching scenario", "assign": "Assignment", "flip": "Flip cards", "poll": "Self-rating", "budget": "Budget exercise"}
ROLE = {"M": "coordinator or manager", "N": "Promoter (nurse supervisor)", "T": "Leader Neighbor Trainer", "L": "Leader Neighbor", "C": "CHW"}
SAME, NEAR = "[MCH same] ", "[MCH changed] "


def X(t):   # a line of course text: it can carry a mark
    return {"t": t, "m": True}


def P(t=""):  # a heading, a label or a blank line: never marked
    return {"t": t, "m": False}


def act(a, n):
    o = [X("**Exercise %d. %s%s.** %s" % (n, KIND.get(a["type"], a["type"]), (" (competency %s)" % ", ".join(a["comp"])) if a.get("comp") else "", a["q"])), P()]
    t = a["type"]
    if a.get("nar"):
        o += [P("**Narration for exercise %d:**" % n), P()] + [X(p) for p in a["nar"].split("\n") if p.strip()] + [P()]
    if t == "mcq":
        o += [X("- %s%s" % ("**Correct:** " if x["ok"] else "Wrong: ", x["t"])) for x in a["opts"]]
    elif t == "blank":
        o += [X("- %s ______ %s  (Answer: **%s**%s)%s" % (f["pre"], f["post"], f["ans"][0], ("; also accepted: " + ", ".join(f["ans"][1:])) if len(f["ans"]) > 1 else "", (" " + f["why"]) if f.get("why") else "")) for f in a["fields"]]
    elif t == "match":
        o += [X("- %s  =  %s" % (p[0], p[1])) for p in a["pairs"]]
    elif t == "order":
        o += [X("%d. %s" % (i + 1, s)) for i, s in enumerate(a["steps"])]
    elif t == "sort":
        for ci, c in enumerate(a["cats"]):
            o += [X("- **%s:** %s" % (c, "; ".join(x[0] for x in a["items"] if x[1] == ci)))]
    elif t == "calc":
        o += [X("- %s  Answer: **%s** %s" % (f["label"], ("%g" % f["ans"]), f.get("unit", ""))) for f in a["fields"]]
    elif t == "scen":
        for k, nd in a["nodes"].items():
            if nd.get("end"):
                o += [X("- *Ending (%s):* **%s.** %s" % ("right path" if nd["end"] == "good" else "wrong path", nd["title"], nd["text"]))]
            else:
                o += [X("- *Situation:* %s%s" % (nd["ctx"], (' %s says: "%s"' % (nd["who"], nd["say"])) if nd.get("say") else ""))] + [X("    - Choice: %s" % c[0]) for c in nd["ch"]]
    elif t == "assign":
        o += [X("- *Model answer:* %s" % a["model"])] + [X("- *Rubric:* %s" % r) for r in a["rubric"]]
    elif t == "flip":
        o += [X("- %s  **%s**  %s" % (c[0], c[1], c[2])) for c in a["cards"]]
    elif t == "poll":
        o += [X("- %s: %s" % (l, a["tips"][i])) for i, l in enumerate(a["levels"])]
    if a.get("why"):
        o += [P(), X("*Explanation:* " + a["why"])]
    return o + [P()]


def slide(s, lid):
    o = [P("### Slide %s. %s: %s [%s %s]" % (s["id"][1:].lstrip("0"), SEC.get(s["sec"], s["sec"]), s["title"], lid, s["id"])), P()]
    if s.get("cap"):
        o += [X("**Words on the slide:** " + s["cap"]), P()]
    if s.get("points"):
        o += [P("**Words on the slide:**"), P()] + [X("- " + p) for p in s["points"]] + [P()]
    v = s.get("visual")
    if v and v["type"] not in ("icon", "scene", "pic"):
        o += [X("**Diagram (%s):** %s" % (v["type"], " | ".join(x for x in v["args"] if x))), P()]
    if s.get("table"):
        t = s["table"]
        o += [P("**Table:**"), P(), P("| " + " | ".join(t[0]) + " |"), P("|" + "---|" * len(t[0]))] + [P("| " + " | ".join(r) + " |") for r in t[1:]] + [P()]
    if s.get("nar"):
        o += [P("**Narration:**"), P()] + [X(p) for p in s["nar"].split("\n") if p.strip()] + [P()]
    for i in s.get("info", []) or []:
        lab, txt = i.get("t") or "Note", i.get("a") or ""
        o += [X("**Note behind the \"i\" (%s):** %s" % (lab, txt)), P()]
    for i, a in enumerate(s.get("acts", []), 1):
        o += act(a, i)
    for w in s.get("whatif", []):
        o += [X("**What if:** %s" % w["q"]), P(), X(w["a"]), P()]
    return o


def norm(t):
    t = re.sub(r"\*\*Exercise \d+\. ([^*]*?)( \(competency [^)]*\))?\.\*\*", r"\1", t)
    t = re.sub(r"[*_`]", "", t)
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


def mch_lines(mch, lid):
    """The markable lines of the MCH lesson with this identifier: {normalised: (text, slide id)}."""
    p = os.path.join(mch, "docs/content/en/lessons/%s.json" % lid)
    if not os.path.exists(p):
        return {}
    d = {}
    for s in json.load(open(p, encoding="utf8"))["slides"]:
        for x in slide(s, lid):
            if x["m"]:
                d.setdefault(norm(x["t"]), (x["t"], s["id"]))
    return d


def differs(a, b):
    """What differs between the MCH line a and this course's line b, in words, for the italic line under a marked line."""
    wa, wb = a.split(), b.split()
    ops = [o for o in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes() if o[0] != "equal"]
    if not ops or len(ops) > 3:
        return "*MCH course:* " + re.sub(r"^\s*[-+]\s+", "", a)
    out = []
    for tag, i1, i2, j1, j2 in ops:
        there, here = " ".join(wa[max(0, i1 - 1):i2 + 1]), " ".join(wb[max(0, j1 - 1):j2 + 1])
        out.append('MCH course: "%s". Here: "%s".' % (there, here))
    return "*" + " ".join(out).replace("*", "") + "*"


def tag(line, mark):
    m = re.match(r"^(\s*(?:[-+]|\d+\.)\s+)(.*)$", line)
    return (m.group(1) + mark + m.group(2)) if m else mark + line


STATS = {"lines": 0, "same": 0, "near": 0, "slides": 0, "slides_same": 0}
TWINS = {}   # lesson -> {"same": [text], "near": [[this course, MCH course]]}, kept in review/mch-twins.json


def marked(sl, ref, lid):
    """A slide's lines with the marks put in. ref = the MCH lesson's lines."""
    if ref is None:
        return [x["t"] for x in sl]
    keys = list(ref)
    st = []
    for x in sl:
        if not x["m"]:
            st.append(None); continue
        n = norm(x["t"]); STATS["lines"] += 1
        if n in ref:
            st.append(("same", ref[n][0]))
        elif len(n.split()) >= 6:
            best, br = None, 0.8
            sm = difflib.SequenceMatcher(None, autojunk=False); sm.set_seq2(n.split())
            for k in keys:
                kw = k.split()
                if abs(len(kw) - len(n.split())) > 0.35 * len(kw) + 2:
                    continue
                sm.set_seq1(kw)
                if sm.quick_ratio() >= br:
                    r = sm.ratio()
                    if r >= br:
                        best, br = k, r
            st.append(("near", ref[best][0]) if best else ("", None))
        else:
            st.append(("", None))
    real = [s for s in st if s is not None]
    STATS["slides"] += 1
    tw = TWINS.setdefault(lid, {"same": [], "near": []})
    for x, s in zip(sl, st):
        if s and s[0] == "same": STATS["same"] += 1; tw["same"].append(x["t"])
        if s and s[0] == "near": STATS["near"] += 1; tw["near"].append([x["t"], s[1]])
    if real and all(s[0] == "same" for s in real):
        STATS["slides_same"] += 1
        return [sl[0]["t"], "", "*[MCH same] This whole slide is the same as in the MCH course.*"] + [x["t"] for x in sl[1:]]
    out = []
    for x, s in zip(sl, st):
        if s and s[0] == "same":
            out.append(tag(x["t"], SAME))
        elif s and s[0] == "near":
            out += [tag(x["t"], NEAR), "", ("    " if re.match(r"^\s*([-+]|\d+\.)\s", x["t"]) else "") + differs(s[1], x["t"]), ""]
        else:
            out.append(x["t"])
    return out


def lesson(lid, title, paths, mch):
    L = json.load(open(os.path.join(ROOT, "docs/content/en/lessons/%s.json" % lid), encoding="utf8"))
    ref = mch_lines(mch, lid) if mch else None
    o = ["## Lesson: %s [%s]" % (title, lid), "", "*For: %s.*" % ", ".join(ROLE[p] for p in paths), ""]
    for s in L["slides"]:
        o += marked(slide(s, lid), ref, lid)
    return o


def test(tid, mch):
    T = json.load(open(os.path.join(ROOT, "docs/content/en/tests/%s.json" % tid), encoding="utf8"))
    ref = None
    if mch and os.path.exists(os.path.join(mch, "docs/content/en/tests/%s.json" % tid)):
        ref = {}
        for i, a in enumerate(json.load(open(os.path.join(mch, "docs/content/en/tests/%s.json" % tid), encoding="utf8"))["items"], 1):
            if a["type"] in KIND and a["type"] != "budget":
                for x in act(a, i):
                    if x["m"]: ref.setdefault(norm(x["t"]), (x["t"], ""))
    o = ["## Unit test: %s [%s]" % (T["title"], T["id"]), ""]
    for i, a in enumerate(T["items"], 1):
        o += marked([P("")] + act(a, i), ref, tid)[1:] if ref is not None else [x["t"] for x in act(a, i)]
    return o


def squeeze(o):
    out = []
    for l in o:
        if l == "" and out and out[-1] == "":
            continue
        out.append(l)
    return out


def main():
    a = sys.argv[1:]
    mch = a[a.index("--mch") + 1] if "--mch" in a else os.environ.get("MCH_REPO") or os.path.join(os.path.dirname(ROOT), "CBIO-draft-training")
    if "--no-marks" in a:
        mch = None
    elif not os.path.isdir(os.path.join(mch, "docs/content/en/lessons")):
        sys.exit("The MCH course was not found at %s. Give its path with --mch, or use --no-marks." % mch)
    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(os.path.join(OUT, "*.md")):
        os.remove(f)
    files = []
    head = ["*Text of the draft CBIO+ course for cardiometabolic disease, written out for review. Keep the identifiers in square brackets when you edit.*", ""]
    for m in C["modules"]:
        ls = [l for l in m["lessons"] if l.get("built")]
        if not ls:
            continue
        o = ["# Module %d: %s" % (m["n"], m["title"]), "", "*Level %s%s.*" % (m["level"], ", optional" if m.get("opt") else ""), ""]
        for l in ls:
            o += lesson(l["id"], l["title"], l["paths"], mch)
        if m.get("test"):
            o += test(m["test"], mch)
        name = "%02d-%s.md" % (m["n"], re.sub(r"[^a-z0-9]+", "-", m["short"].lower()).strip("-"))
        files.append((name, squeeze(o)))
    if C.get("values"):
        files.append(("90-values.md", squeeze(["# Optional lesson: the values behind CBIO+", ""] + lesson("values", C["values"]["title"], ["M", "N"], mch))))
    G = json.load(open(os.path.join(ROOT, "docs/content/en/glossary.json"), encoding="utf8"))
    gl = G if isinstance(G, list) else G.get("terms", [])
    files.append(("92-glossary.md", ["# Glossary", ""] + ["**%s.** %s" % ((g.get("t") or g.get("term") or list(g.values())[0]), (g.get("d") or g.get("def") or list(g.values())[1])) + "\n" for g in gl]))
    tot = 0
    share = {}
    for name, o in files:
        n_same = sum(l.count(SAME.strip()) for l in o if "whole slide" not in l); n_near = sum(1 for l in o if NEAR.strip() in l)
        share[name] = (n_same, n_near)
    json.dump(share, open(os.path.join(OUT, ".marks.json"), "w"))
    for name, o in files:
        t = "\n".join(o) + "\n"
        open(os.path.join(OUT, name), "w", encoding="utf8").write(t)
        tot += len(t)
        print("%-34s %7d characters %6d words" % (name, len(t), len(t.split())))
    open(os.path.join(OUT, "ALL.md"), "w", encoding="utf8").write("\n".join(head) + "\n" + "\n".join("\n".join(o) for _, o in files) + "\n")
    print("ALL.md %d characters" % tot)
    if mch:
        json.dump({"about": "Lines of this course that are the same as, or close to, a line of the same lesson in the MCH course (tdavismph/CBIO-draft-training), as written by tools/export_text.py. 'same': the line. 'near': [this course's line, the MCH course's line]. tools/mch_carry.py uses it to carry a change made in the MCH course into this course.", "lessons": TWINS},
                  open(os.path.join(ROOT, "review/mch-twins.json"), "w", encoding="utf8"), ensure_ascii=False, indent=0)
        s = STATS
        print("Lines of course text: %d. Same as the MCH course: %d (%.0f%%). Nearly the same: %d (%.0f%%). Whole slides the same: %d of %d." % (s["lines"], s["same"], 100 * s["same"] / s["lines"], s["near"], 100 * s["near"] / s["lines"], s["slides_same"], s["slides"]))


if __name__ == "__main__":
    main()
