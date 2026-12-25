#!/usr/bin/env python3
"""Finds question texts that occur more than once among the items one role can be given in the final assessment
(the lesson banks, and for coordinators and Promoters the unit tests too). Two items with the same wording can be
drawn together, and the test runner matches items by their wording. Run after tools/build_lessons.py."""
import json, glob, collections, sys
bank = []
for f in sorted(glob.glob('docs/content/en/bank/m*.json')):
    for a in json.load(open(f, encoding='utf8')):
        if a.get('type') in ('mcq', 'order', 'sort', 'calc'): bank.append((a, 'bank ' + str(a.get('lesson'))))
tests = []
for f in sorted(glob.glob('docs/content/en/tests/ut*.json')):
    for a in json.load(open(f, encoding='utf8'))['items']: tests.append((a, 'test ' + f[-8:-5]))
bad = 0
for role in 'MNTL':
    c = collections.defaultdict(list)
    for a, w in bank + (tests if role in 'MN' else []):
        p = a.get('paths')
        if p is None or role in p: c[a['q'].strip()].append(w)
    for q, v in sorted(c.items()):
        if len(v) > 1: bad += 1; print(f'{role}: "{q[:90]}" in {", ".join(v)}')
print(f'{bad} repeated question texts')
sys.exit(1 if bad else 0)
