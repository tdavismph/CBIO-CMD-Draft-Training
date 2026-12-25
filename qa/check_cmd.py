#!/usr/bin/env python3
"""CMD checks on lesson sources: words left over from the MCH course, role names, dashes and money.
Usage: python3 qa/check_cmd.py [lesson id ...]. Prints one line for each finding; ends with a count."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIRS = [("lessons", os.path.join(ROOT, "content-src", "lessons")), ("tests", os.path.join(ROOT, "content-src", "tests")), ("print", os.path.join(ROOT, "content-src", "print"))]
# words that should not appear outside the evidence lessons (Module 2) and source lines
LEFT = r"\b(CHWs?|CGVs?|MCH|CBIO-MCH-Register|Home Visit Register|mothers?|bab(?:y|ies)|newborns?|infants?|breast\w*|immuniz\w+|vaccin\w+|under-five|birthing|casa materna|verbal autops\w+|traditional birth attendant|comadrona|diarrh\w+|pneumonia|malnutrition|undernourish\w+|antenatal|family planning|Care Group Volunteers?|promoters?|Neighbour\w*)\b"
ALLOW = {"m02-l1", "m02-l2", "m12-l1"}  # lessons that report published MCH evidence or an MCH case
OKCTX = [r"\(Care Group Volunteers?\)", r"\(Care Group Promoters?\)", r"Care Group Volunteers? \(", r"maternal and child health", r"mothers and children", r"children and mothers", r"mothers? and bab", r"grandmother"]
n = 0
ids = set(sys.argv[1:])
for kind, d in DIRS:
    if not os.path.isdir(d):
        continue
    for f in sorted(os.listdir(d)):
        lid = os.path.splitext(f)[0]
        if ids and lid not in ids:
            continue
        for i, line in enumerate(open(os.path.join(d, f), encoding="utf8"), 1):
            if line.startswith(("source:", "unverified:", "//")):
                continue
            if "\u2014" in line or "\u2013" in line:
                n += 1; print("%s:%d dash: %s" % (lid, i, line.strip()[:90]))
            if re.search(r"[$€£]\s?\d|US\$|\bdollars?\b|\bGHS\b|\bcedis?\b", line) and "BUDGET" not in line and lid[:3] != "m05":
                n += 1; print("%s:%d money: %s" % (lid, i, line.strip()[:90]))
            if lid in ALLOW:
                continue
            t = line
            for o in OKCTX:
                t = re.sub(o, "", t, flags=re.I)
            for m in re.finditer(LEFT, t, flags=re.I):
                w = m.group(1)
                if w.lower().startswith("promoter") and w[0] == "P":
                    continue  # the Ghana role
                n += 1; print("%s:%d left-over '%s': %s" % (lid, i, w, line.strip()[:100]))
print("%d findings" % n)
