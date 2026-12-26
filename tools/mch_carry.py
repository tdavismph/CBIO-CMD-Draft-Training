#!/usr/bin/env python3
"""Carries a change made in the MCH course into this course, for the lines the two courses share.

About a third of the lines of this course are the same as, or close to, a line of the same lesson in the MCH course
(tdavismph/CBIO-draft-training). The reviewers read a shared line once, in the MCH review document. When it is changed
there, the MCH check changes the MCH course. This tool then finds the change and makes it here.

  python3 tools/mch_carry.py --mch <path to the MCH repository>            list what changed there (changes nothing)
  python3 tools/mch_carry.py --mch <path to the MCH repository> --apply    make the clear changes in content-src/

How it works. review/mch-twins.json holds, for each lesson, the lines that were the same in both courses when
tools/export_text.py last ran ("same"), and the pairs that were nearly the same ("near"). A "same" line that the MCH
lesson no longer has was changed or removed there. The tool looks for the line that took its place (the closest line
of that MCH lesson that is new) and reports the pair.

--apply changes this course only where that is safe: the old words stand exactly once in the lesson file
(content-src/lessons/<lesson>.txt, or content-src/tests/), and one new MCH line is clearly the one that replaced them.
Everything else is listed "for a decision": a line of a diagram or a table, a line that was removed, a line with more
than one possible successor, and every "near" pair whose MCH side changed (this course's wording there already
differs on purpose, so a person decides).

After --apply: python3 tools/build_lessons.py, then python3 tools/export_text.py --mch <path> (which writes the new
twins file and the review text), then make the same change in the shared review document (review/SYNC.md)."""
import json, os, re, sys, difflib, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def core(line):
    """A line of the review text without the labels that tools/export_text.py puts round the course's own words."""
    t = re.sub(r"^\s*(?:[-+]|\d+\.)\s+", "", line)
    t = re.sub(r"^\*\*Exercise \d+\. [^*]*\*\*\s*", "", t)
    t = re.sub(r"^(\*\*Correct:\*\*|Wrong:|\*\*Words on the slide:\*\*|\*Explanation:\*|\*\*What if:\*\*|Choice:|\*Model answer:\*|\*Rubric:\*)\s*", "", t)
    return t.strip()


def main():
    a = sys.argv[1:]
    mch = a[a.index("--mch") + 1] if "--mch" in a else os.environ.get("MCH_REPO") or os.path.join(os.path.dirname(ROOT), "CBIO-draft-training")
    if not os.path.isdir(os.path.join(mch, "docs/content/en/lessons")):
        sys.exit("The MCH course was not found at %s. Give its path with --mch." % mch)
    spec = importlib.util.spec_from_file_location("ex", os.path.join(ROOT, "tools/export_text.py")); ex = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex)
    tw = json.load(open(os.path.join(ROOT, "review/mch-twins.json"), encoding="utf8"))["lessons"]
    done, decide = [], []
    for lid, t in sorted(tw.items()):
        isT = lid.startswith("ut")
        if isT:
            p = os.path.join(mch, "docs/content/en/tests/%s.json" % lid)
            now = {}
            if os.path.exists(p):
                for i, it in enumerate(json.load(open(p, encoding="utf8"))["items"], 1):
                    if it["type"] in ex.KIND and it["type"] != "budget":
                        for x in ex.act(it, i):
                            if x["m"]: now.setdefault(ex.norm(x["t"]), (x["t"], ""))
        else:
            now = ex.mch_lines(mch, lid)
        was = {ex.norm(x) for x in t["same"]} | {ex.norm(p[1]) for p in t["near"]}
        new = {k: v for k, v in now.items() if k not in was}          # lines the MCH lesson has now and did not share before
        src = os.path.join(ROOT, "content-src", "tests" if isT else "lessons", lid + ".txt")
        text = open(src, encoding="utf8").read() if os.path.exists(src) else ""
        for line in t["same"]:
            n = ex.norm(line)
            if n in now:
                continue
            c = sorted(((difflib.SequenceMatcher(None, n, k, autojunk=False).ratio(), k) for k in new), reverse=True)[:2]
            if not c or c[0][0] < 0.5:
                decide.append((lid, "The MCH course no longer has this line (removed, or rewritten beyond recognition).", line, "")); continue
            if len(c) > 1 and c[1][0] > c[0][0] - 0.08:
                decide.append((lid, "Two lines of the MCH lesson could have replaced this one.", line, new[c[0][1]][0])); continue
            newline, old, nw = new[c[0][1]][0], core(line), core(new[c[0][1]][0])
            if line.startswith("**Diagram") or text.count(old) != 1 or not old:
                decide.append((lid, "Changed in the MCH course. The old words are not found exactly once in the lesson file (a diagram or table line, or words used twice), so change it by hand.", line, newline)); continue
            done.append((lid, src, old, nw))
        for mine, theirs in t["near"]:
            if ex.norm(theirs) not in now:
                c = sorted(((difflib.SequenceMatcher(None, ex.norm(theirs), k, autojunk=False).ratio(), k) for k in new), reverse=True)[:1]
                decide.append((lid, "The MCH course changed a line that this course has in a slightly different form.", mine, ("MCH before: %s\n      MCH now:    %s" % (theirs, new[c[0][1]][0])) if c and c[0][0] >= 0.5 else "MCH before: %s\n      MCH now:    (removed or rewritten)" % theirs))
    print("%d shared lines changed in the MCH course can be carried across; %d for a decision." % (len(done), len(decide)))
    for lid, src, old, nw in done:
        print("\n[%s] %s\n  was: %s\n  now: %s" % (lid, os.path.relpath(src, ROOT), old, nw))
    for lid, why, mine, other in decide:
        print("\nFOR A DECISION [%s] %s\n  here: %s%s" % (lid, why, mine, ("\n  MCH:  " + other) if other and not other.startswith("MCH before") else ("\n      " + other if other else "")))
    if "--apply" in a and done:
        for lid, src, old, nw in done:
            s = open(src, encoding="utf8").read()
            if s.count(old) == 1:
                open(src, "w", encoding="utf8").write(s.replace(old, nw))
        print("\n%d changes written to content-src/. Now build, export the review text again and change the review document (review/SYNC.md)." % len(done))
    return 0


if __name__ == "__main__":
    sys.exit(main())
