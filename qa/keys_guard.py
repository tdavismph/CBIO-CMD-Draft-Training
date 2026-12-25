#!/usr/bin/env python3
"""python3 qa/keys_guard.py <lesson or test source files>

For the rewrite of wrong answers. Compares each file with the commit tagged keys-baseline and reports:
- any changed line that is not an option line (+ or -) of a multiple-choice item (in the short lessons, -cN, narration lines N: and
  their continuation lines in the same section as a changed item may change too, because the narration reads the options aloud);
- how often the correct option is the longest, the longest by a quarter, and the shortest;
- options that are much too long, repeated options, dashes and money;
- in short lessons, options of a try or practice item that the section's narration no longer reads aloud.
Exit code 0 when every file meets the targets."""
import re, subprocess, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACT = re.compile(r"^(MCQ|SCEN|ORDER|MATCH|SORT|CALC|ASSIGN|BLANK|FLIP|POLL)\b")

def parse(text):
    """Returns (lines, kind per line, items). kind: 'opt' for an MCQ option line, 'narr' for narration, else 'other'."""
    lines = text.split("\n"); kind = ["other"] * len(lines); items = []; cur = None; sec = None; innarr = False; secno = -1
    for n, s in enumerate(lines):
        if s.startswith("=="):
            cur = None; innarr = False; secno += 1; sec = re.sub(r"^== (\w+).*", r"\1", s); continue
        if ACT.match(s):
            innarr = False
            cur = {"line": n, "q": s, "opts": [], "sec": sec, "secno": secno} if s.startswith("MCQ") else None
            if cur: items.append(cur)
            continue
        if cur is not None and re.match(r"^[+-] ", s):
            kind[n] = "opt"; cur["opts"].append((s[0] == "+", re.sub(r"^\{[a-z]+\}\s*", "", s[2:].strip()), n)); continue
        if s.startswith("! "):
            cur = None; innarr = False; continue
        if s.startswith("N: "):
            innarr = True; kind[n] = "narr"; continue
        if innarr and s and not re.match(r"^(V:|C:|\*|\||W:|I:|LINK:|draw:|\?|#|>|=|min:)", s):
            kind[n] = "narr"; continue
        innarr = False
    return lines, kind, items

def secnarr(lines, kind, items):
    """Narration text of each section, by section number."""
    out = {}; secno = -1
    for n, s in enumerate(lines):
        if s.startswith("=="): secno += 1
        elif kind[n] == "narr": out[secno] = out.get(secno, "") + " " + s
    return out

def norm(t): return re.sub(r"[^a-z0-9 ]", "", t.lower()).strip()

ok_all = True
for path in sys.argv[1:]:
    rel = os.path.relpath(os.path.abspath(path), ROOT)
    new = open(os.path.join(ROOT, rel), encoding="utf8").read()
    old = subprocess.run(["git", "-C", ROOT, "show", "keys-baseline:" + rel], capture_output=True, text=True).stdout
    short = bool(re.search(r"-c\d+\.txt$", rel))
    L0, K0, I0 = parse(old); L1, K1, I1 = parse(new)
    probs = []
    if len(L0) != len(L1): probs.append("the number of lines changed (%d to %d): do not add or remove lines" % (len(L0), len(L1)))
    else:
        for n, (a, b) in enumerate(zip(L0, L1)):
            if a == b: continue
            if K0[n] == "opt" and K1[n] == "opt" and a[:2] == b[:2] and re.match(r"^[+-] (\{[a-z]+\} )?", a).group(0) == re.match(r"^[+-] (\{[a-z]+\} )?", b).group(0): continue
            if short and K0[n] == "narr" and K1[n] == "narr": continue
            probs.append("line %d may not change: %s" % (n + 1, b[:70]))
    changed_plus = [(n + 1, a, b) for n, (a, b) in enumerate(zip(L0, L1)) if a != b and a.startswith("+ ")] if len(L0) == len(L1) else []
    N = lon = lon25 = sho = N2 = lon2 = 0; still = []
    for it in I1:
        opts = it["opts"]
        if len(opts) < 2 or sum(1 for o in opts if o[0]) != 1: continue
        Ls = [len(o[1]) for o in opts]; k = [o[0] for o in opts].index(True); others = [x for j, x in enumerate(Ls) if j != k]
        if all(Ls[k] > 1.25 * x for x in others): lon25 += 1; still.append(it["line"] + 1)
        if len(opts) == 2:
            N2 += 1; lon2 += Ls[k] > others[0]
        else:
            N += 1
            if all(Ls[k] > x for x in others): lon += 1
            if all(Ls[k] < x for x in others): sho += 1
        for o in opts:
            if not o[0] and len(o[1]) > 1.7 * Ls[k] + 12: probs.append("line %d: wrong option far longer than the correct one" % (o[2] + 1))
            if re.search(r"\u2014|\u2013| - |[$€£]", o[1]): probs.append("line %d: dash or money sign" % (o[2] + 1))
        if len(set(norm(o[1]) for o in opts)) < len(opts): probs.append("line %d: two options are the same" % (it["line"] + 1))
    if short:
        n0, n1 = secnarr(L0, K0, I0), secnarr(L1, K1, I1)
        for a, b in zip(I0, I1):
            if b["sec"] == "check": continue
            for (ok0, t0, _), (ok1, t1, ln) in zip(a["opts"], b["opts"]):
                was = norm(t0) in norm(n0.get(a["secno"], "")); now = norm(t1) in norm(n1.get(b["secno"], ""))
                if was and not now: probs.append("line %d: the narration of this section no longer reads this option aloud: %s" % (ln + 1, t1[:60]))
    pl, ps = (100 * lon / N if N else 0), (100 * sho / N if N else 0)
    if pl > 40: probs.append("correct option is the longest in %d%% of items with three or more options (target: 40%% or less)" % pl)
    if lon25: probs.append("correct option is longest by a quarter or more at lines %s (target: none)" % still)
    if ps > 40: probs.append("correct option is the shortest in %d%% of items with three or more options (target: 40%% or less)" % ps)
    if N2 and 100 * lon2 / N2 > 60: probs.append("in items with two options, the correct one is the longer in %d of %d (target: 60%% or less; make the two about equal, and vary which is longer)" % (lon2, N2))
    print("%s: %d items with 3 or more options (correct longest %d%%, shortest %d%%), %d with two options (correct longer in %d); longest by a quarter: %d; %d correct options reworded; %s" % (rel, N, pl, ps, N2, lon2, lon25, len(changed_plus), "OK" if not probs else "%d PROBLEMS" % len(probs)))
    for p in probs: print("   - " + p)
    for n, a, b in changed_plus: print("   correct option reworded, line %d:\n      was: %s\n      now: %s" % (n, a, b))
    ok_all = ok_all and not probs
sys.exit(0 if ok_all else 1)
