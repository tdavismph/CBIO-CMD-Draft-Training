#!/usr/bin/env python3
"""Writes the job aid of each module (content-src/print/jobaid-mNN.md) from the lessons themselves.

A job aid repeats nothing that is not in a lesson: for each section named in SPEC it copies the section's list
(steps, cascade, cycle, compare or formula), its tables and its short points. The short lessons for Leader Neighbor
Trainers and Leader Neighbors add their captions at the end. So when a lesson changes, run this script again and
then tools/build_lessons.py. Flags after a section title: nv = leave out the list, nt = leave out the tables,
nb = leave out the points, blank = empty the number cells of the tables (a table to fill in), ex = mark the tables
as an example with invented figures.
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(__file__))
from course_def import MODULES, LESSONS
L = os.path.join(ROOT, "content-src", "lessons")
OUT = os.path.join(ROOT, "content-src", "print")

SPEC = {
 1: [("m01-l1", "Two halves of one name"), ("m01-l1", "Two kinds of priorities"), ("m01-l1", "The CBIO cycle"),
     ("m01-l2", "Three parts, one system"), ("m01-l2", "The Care Group cascade"), ("m01-l2", "Two contacts a month, and screening for the rest"),
     ("m01-l3", "Three kinds of public health work"), ("m01-l3", "Where does responsibility begin?"), ("m01-l3", "Coverage and impact")],
 2: [("m02-l1", "The starting point: ten programs"), ("m02-l1", "Three levels of result"),
     ("m02-l2", "Community programs on high blood pressure: three trials"), ("m02-l2", "Four ways to make a claim believable"),
     ("m02-l2", "Check the count before you compare"), ("m02-l2", "What should a small project report?")],
 3: [("m03-l1", "Four conditions"), ("m03-l1", "Where it fits well"), ("m03-l1", "Where it fits badly"),
     ("m03-l1", "Objection: it is too expensive and too complex"), ("m03-l1", "Objection: it cannot be scaled, and visits intrude"),
     ("m03-l2", "People: the largest need"), ("m03-l2", "Warning signs"), ("m03-l3", "Three sequences"), ("m03-l3", "Choosing for your setting")],
 4: [("m04-l1", "The levels at a glance"), ("m04-l1", "The Leader Neighbor", "nv"), ("m04-l1", "The Leader Neighbor Trainer", "nv"), ("m04-l1", "The Promoter", "nv"),
     ("m04-l1", "The coordinator, and the Administrator of the Register", "nv"), ("m04-l1", "How information moves"), ("m04-l2", "The planning ratios"),
     ("m04-l2", "Steps 1 and 2: households and adults"), ("m04-l2", "Step 3: Leader Neighbors"), ("m04-l2", "Step 4: how many households need a monthly visit"),
     ("m04-l2", "Step 5: Trainers and Care Groups"), ("m04-l2", "Step 6: Promoters and the coordinator"),
     ("m04-l2", "Check the workload of each Leader Neighbor"), ("m04-l2", "Five tests of a structure")],
 5: [("m05-l1", "The inputs, in four groups"), ("m05-l1", "Costs that come once, and costs that come every month"), ("m05-l1", "What first budgets leave out"),
     ("m05-l2", "Open the calculator"), ("m05-l2", "Quality limits come before savings"), ("m05-l2", "Savings that are real, and savings that are false"),
     ("m05-l3", "The Budget sheet: inputs at the top"), ("m05-l3", "Adapt the budget in six steps"), ("m05-l3", "Add a line")],
 6: [("m06-l1", "What builds trust"), ("m06-l1", "Whom to meet: make a list"), ("m06-l1", "In what order"),
     ("m06-l2", "Prepare the meeting with the leaders"), ("m06-l2", "Five minutes: what to say"), ("m06-l2", "Concerns, and honest answers"), ("m06-l2", "At the door of a household"),
     ("m06-l3", "What to agree at the start"), ("m06-l3", "Six tests of a fair arrangement"),
     ("m06-l4", "What an agreement contains"), ("m06-l4", "Who signs, and how"), ("m06-l4", "What the committee does")],
 7: [("m07-l1", "What the map must show"), ("m07-l1", "How to draw it: five steps"), ("m07-l2", "The order of the numbers"),
     ("m07-l2", "One house, one household?"), ("m07-l2", "Hard cases to settle beforehand"), ("m07-l3", "Setting the scope"),
     ("m07-l3", "The interview, step by step"), ("m07-l3", "What is measured"), ("m07-l3", "When things do not go to plan"),
     ("m07-l4", "At the door, on the tablet"), ("m07-l4", "Plan the census"), ("m07-l4", "Check the work every day"),
     ("m07-l4", "From the census to the groups"), ("m07-l4", "Keep the census up to date")],
 8: [("m08-l1", "The care cascade for high blood pressure"), ("m08-l1", "Who is counted as having high blood pressure"), ("m08-l1", "Three sources, kept apart"),
     ("m08-l1", "Before you publish a baseline"), ("m08-l2", "The six figures and their denominators"), ("m08-l2", "A worked example, step by step", "ex"),
     ("m08-l2", "Add the counts, never average the percentages", "ex"), ("m08-l3", "Step one: the work for volunteers and nurses"),
     ("m08-l3", "Step two: the load on the clinic"), ("m08-l3", "Targets as numbers of people", "ex"), ("m08-l3", "Three traps in comparing readings"),
     ("m08-l3", "When later figures are compared with the baseline")],
 9: [("m09-l1", "The first list: what the data show"), ("m09-l1", "The second list: what the community says"), ("m09-l1", "Giving the findings back"),
     ("m09-l1", "Three tests for a possible intervention"), ("m09-l1", "The planning meeting and its chart"), ("m09-l2", "Three kinds of indicator"),
     ("m09-l2", "The parts of a well-written indicator"), ("m09-l2", "Five common faults"), ("m09-l3", "The parts of an implementation plan"),
     ("m09-l3", "Writing an objective"), ("m09-l3", "The community's own plan"), ("m09-l3", "The schedule: the manual's first eighteen months")],
 10: [("m10-l1", "Three tools, three questions"), ("m10-l1", "When to do it"), ("m10-l1", "Who asks, and what the survey cannot do"),
      ("m10-l2", "The indicator decides who answers"), ("m10-l2", "Drawing a simple random sample from a list"), ("m10-l2", "Building the questionnaire"),
      ("m10-l3", "Step one: interviews in a day"), ("m10-l3", "Step two: pair-days, and days in the field"), ("m10-l3", "Step five: the list of what the survey needs"),
      ("m10-l4", "Four numbers in every row", "ex"), ("m10-l4", "Comparing two results"), ("m10-l4", "Which results call for action")],
 13: [("m13-l1", "Five serious events"), ("m13-l1", "A death"), ("m13-l1", "A move"), ("m13-l1", "Pregnancy"),
      ("m13-l2", "Five ways events are found"), ("m13-l2", "From the family to the Register"), ("m13-l2", "Whose events are counted"), ("m13-l2", "Three checks for the supervisor"),
      ("m13-l3", "Before the visit: read the record"), ("m13-l3", "When, who asks, and who answers"), ("m13-l3", "The family's account"),
      ("m13-l3", "The delays on the day"), ("m13-l3", "From one story to a change in the work")],
 14: [("m14-l1", "Who visits, and when"), ("m14-l1", "Before the first visit: permission"), ("m14-l1", "The five steps of a visit"),
      ("m14-l1", "Counselling: one small action, agreed together"), ("m14-l1", "Setting up the visit system"), ("m14-l2", "Who comes first"),
      ("m14-l2", "Warning signs"), ("m14-l2", "What follows each reading"), ("m14-l2", "When a warning sign is found"),
      ("m14-l2", "Following a referral to its end"), ("m14-l2", "Working through the Today list")],
 15: [("m15-l1", "The criteria: people and size"), ("m15-l1", "The criteria: contact and content"), ("m15-l2", "The calculation"),
      ("m15-l2", "Forming the Neighbor Groups"), ("m15-l2", "Keeping the structure up to date"), ("m15-l3", "Pay: the manual, and Ghana"),
      ("m15-l3", "Recognition that can be kept up"), ("m15-l4", "Twelve lessons, one a month"), ("m15-l4", "The eight steps: opening"),
      ("m15-l4", "The eight steps: the lesson"), ("m15-l4", "The eight steps: practice and commitment"), ("m15-l4", "The month, and what makes a lesson work"),
      ("m15-l5", "The lesson and the visit"), ("m15-l5", "Planning the month"), ("m15-l6", "Who observes whom"), ("m15-l6", "The two checklists"),
      ("m15-l6", "Scoring", "ex"), ("m15-l6", "Planning the feedback"), ("m15-l7", "Four things to know each month"), ("m15-l7", "The Trainer's table", "ex"),
      ("m15-l7", "Working out the figures", "ex"), ("m15-l8", "Seven conditions that help"), ("m15-l8", "Preparing from the first day")],
 16: [("m16-l1", "Six places where people are lost"), ("m16-l1", "Why people are lost"), ("m16-l1", "When minutes matter"),
      ("m16-l2", "Six components of respectful care"), ("m16-l2", "The rights behind them"), ("m16-l2", "Finding out whether care is respectful"),
      ("m16-l3", "What to look at, in five groups"), ("m16-l3", "What a visit costs a family", "ex"), ("m16-l3", "How many will come, and when"),
      ("m16-l4", "Three kinds of referral"), ("m16-l4", "From the home to the clinic"), ("m16-l4", "From the clinic back to the home"),
      ("m16-l4", "When the person has not gone"), ("m16-l4", "Emergencies need a plan made beforehand"), ("m16-l5", "What each result leads to"),
      ("m16-l5", "Testing safely, and counting supplies"), ("m16-l5", "When the clinic has no medicine"), ("m16-l5", "A monthly hour with the clinic")],
 17: [("m17-l1", "What supportive supervision is"), ("m17-l1", "Supervision and inspection"), ("m17-l1", "Who supervises whom, and how often"),
      ("m17-l1", "What a supervisor looks at"), ("m17-l1", "More support where it is needed", "nv"), ("m17-l1", "Planning a month of supervision", "ex"),
      ("m17-l2", "How to observe"), ("m17-l2", "Working out the score", "ex"), ("m17-l2", "Giving feedback"), ("m17-l2", "Using scores across a Care Group", "nt")],
 18: [("m18-l1", "The review meeting"), ("m18-l1", "Five steps"), ("m18-l1", "Reading a table of events", "blank"), ("m18-l1", "From a finding to a change"),
      ("m18-l1", "Real change, or chance?", "nv"), ("m18-l1", "How the meeting is held", "nv"), ("m18-l2", "What the reports show", "nv"),
      ("m18-l2", "Four questions for any indicator", "nt"), ("m18-l2", "From a figure to an action"), ("m18-l2", "A rhythm of review", "nv"),
      ("m18-l2", "Sharing results with the community", "nv"), ("m18-l2", "Sharing results with the health service", "nv")],
 19: [("m19-l1", "Begin with the end"), ("m19-l1", "What should go on, and who can carry it", "nv"), ("m19-l1", "What a district can take over"),
      ("m19-l1", "A handover plan"), ("m19-l2", "Rule one: consent"), ("m19-l2", "Rule two: who may see what"), ("m19-l2", "Rule three: storage", "nv"),
      ("m19-l2", "Rule four: what is shared"), ("m19-l2", "The final evaluation: what is compared"), ("m19-l2", "Reading the change, and the limits")],
 20: [("m20-l1", "What the final assessment covers"), ("m20-l1", "How it works"), ("m20-l1", "The certificates"), ("m20-l1", "Supervised practice", "nv"), ("m20-l1", "After the course")],
 11: [("m11-l1", "Doers and Non-Doers"), ("m11-l1", "What the questions look for"), ("m11-l1", "Seven steps"), ("m11-l1", "When to use it, and when not"),
      ("m11-l2", "The behavior statement"), ("m11-l2", "Doers, Non-Doers and screening"), ("m11-l2", "The four determinants that are always asked", "nv"),
      ("m11-l2", "The other eight determinants", "nv"), ("m11-l2", "Building and testing the questionnaire"), ("m11-l3", "Who is interviewed, and where"),
      ("m11-l3", "The interview", "nv"), ("m11-l3", "What coding is", "ex"), ("m11-l3", "Counting the codes", "ex"), ("m11-l4", "From counts to percentages", "ex"),
      ("m11-l4", "Which differences matter", "nv"), ("m11-l4", "Reading the spreadsheet"), ("m11-l4", "From a finding to a bridge", "ex"), ("m11-l4", "From a bridge to an activity", "ex")],
 12: [("m12-l1", "The idea"), ("m12-l1", "The same question for this work"), ("m12-l1", "When an inquiry is worth doing"), ("m12-l1", "Finding the households"),
      ("m12-l1", "The inquiry", "nv"), ("m12-l1", "From findings to action")],
}


def sections(lid):
    t = open(os.path.join(L, lid + ".txt"), encoding="utf8").read()
    out, cur = {}, None
    for line in t.split("\n"):
        m = re.match(r"^== (\w+) \| (.*)$", line)
        if m:
            cur = {"kind": m.group(1), "title": m.group(2).strip(), "v": [], "rows": [], "pts": [], "cap": ""}
            out.setdefault(cur["title"], cur)
            cur = out[cur["title"]] if out[cur["title"]] is cur else cur
            continue
        if cur is None:
            continue
        if line.startswith("V: "):
            cur["v"].append(line[3:])
        elif line.startswith("|"):
            cur["rows"].append([c.strip() for c in line.strip().strip("|").split("|")])
        elif line.startswith("* "):
            cur["pts"].append(line[2:].strip())
        elif line.startswith("C: "):
            cur["cap"] = line[3:].strip()
    return out


def visual(v):
    kind, _, rest = v.partition("|")
    kind, rest = kind.strip(), rest.strip()
    if kind in ("steps", "cascade", "cycle"):
        items = [x.strip() for x in rest.split(";") if x.strip()]
        num = kind != "cascade"
        out = []
        for i, x in enumerate(items):
            if re.match(r"^\d+\.", x):
                out.append(x)
            else:
                out.append(("%d. " % (i + 1) if num else "- ") + x)
        return out
    if kind == "formula":
        return ["**" + rest.replace("|", ". ") + "**"]
    if kind == "compare":
        out = []
        for col in rest.split("||"):
            i = col.find(":")
            head, items = col[:i].strip(), [x.strip() for x in col[i + 1:].split(";" if ";" in col else ",") if x.strip()]
            out.append("**%s:** %s." % (head, "; ".join(items)))
            out.append("")
        return out
    return []


def write(n):
    mods = {m[0]: m for m in MODULES}
    md = ["# Job aid, Module %d: %s" % (n, mods[n][1]), "",
          "A summary of the lists and tables in the lessons of this module, for printing. Ghana's design is the example. Where your project differs, write your own figures beside it.", ""]
    cache, last = {}, None
    titles = {l[0]: l[2] for l in LESSONS}
    for item in SPEC[n]:
        lid, title, flags = item[0], item[1], set(item[2].split()) if len(item) > 2 else set()
        s = cache.setdefault(lid, sections(lid)).get(title)
        if s is None:
            print("MISSING section in %s: %s" % (lid, title)); continue
        if lid != last:
            md += ["## " + titles.get(lid, lid), ""]; last = lid
        md += ["### " + title, ""]
        if "nv" not in flags:
            for v in s["v"]:
                vl = visual(v)
                if vl:
                    md += vl + [""]
        if "nt" not in flags and s["rows"]:
            rows = s["rows"]
            if "blank" in flags:
                rows = [rows[0]] + [[c if (j == 0 or not re.match(r"^[\d.,]+$", c)) else "" for j, c in enumerate(r)] for r in rows[1:]]
            w = max(len(r) for r in rows)
            rows = [r + [""] * (w - len(r)) for r in rows]
            md += ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * w] + ["| " + " | ".join(r) + " |" for r in rows[1:]] + [""]
            if "ex" in flags:
                md += ["An example, with invented or planning figures.", ""]
            if "blank" in flags:
                md += ["Fill in the table by hand from the review summaries.", ""]
        if "nb" not in flags and s["pts"]:
            md += ["- " + p for p in s["pts"]] + [""]
    shorts = [l for l in LESSONS if l[1] == n and "-c" in l[0] and os.path.exists(os.path.join(L, l[0] + ".txt"))]
    if shorts and n != 20:
        md += ["## For Leader Neighbor Trainers and Leader Neighbors", "", "The points to remember from the short lessons of this module.", ""]
        for l in shorts:
            caps = [s["cap"] for s in sections(l[0]).values() if s["kind"] == "teach" and s["cap"]]
            md += ["**%s**" % l[2], ""] + ["- " + c for c in caps] + [""]
    md += ["Our own decisions and figures: _______________________________________", "", "_______________________________________", "",
           "Drawn from the lessons of Module %d. The source notes of each lesson give the sources and the points that have not yet been verified. Clinical thresholds are the CMD Register's working rules of December 2026 and have not had clinical review. Draft for review." % n, ""]
    open(os.path.join(OUT, "jobaid-m%02d.md" % n), "w", encoding="utf8").write("\n".join(md))
    return len(md)


if __name__ == "__main__":
    for n in sorted(SPEC):
        print("jobaid-m%02d.md: %d lines" % (n, write(n)))
