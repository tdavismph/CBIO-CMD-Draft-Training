#!/usr/bin/env python3
"""Builds REVIEW-NEEDED.md from the 'unverified:' lines of every lesson and unit test, the default decisions in DECISIONS.md,
and the lists of cross-cutting points and source gaps kept in this file. Run: python3 tools/build_review.py"""
import os, re, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from course_def import LESSONS, MODULES, UNIT_TESTS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FIVE = [
 "**Clinical content.** Every threshold and rule in the lessons, job aids, checklists and role-play kits is the CMD Register's working rule of December 2026: what counts as a raised reading, what follows each reading, the warning signs, the blood sugar values, the limits for a referral \"seen in time\" (1, 7 and 14 days) and the times for asking about a medicine out of stock. Clinical staff in Ghana have not reviewed them. A clinician must check each one before any of this is used with real people.",
 "**Accuracy of lessons that no second reader has checked.** One writer produced all 79 lessons in one pass, with no independent check against the sources. When five lessons of the first course were checked in that way, errors were found in every one: a figure misread, a remark attributed to the wrong speaker, a rule stated more firmly than its source. The same kinds of error are likely here. Facts about Ghana and the Register were taken from `sources/cmd-facts.md`; a reviewer who knows the project should read that file first, since an error there is repeated wherever the fact is used.",
 "**New content that is the course's own proposal.** Module 8 (the baseline as a care cascade, and what a project of this size can and cannot show), Module 13 lesson 3 and role-play kit 4 (a review conversation with the family after a stroke or a death, adapted from the verbal autopsy; Ghana has no such tool and the Register no form for it), Module 16 (respectful care for long-term conditions, assessing a clinic, the monthly hour with the clinic), Module 12 (a Positive Deviance Inquiry for households with these conditions, which has not been tested anywhere we could find) and the values lesson (Tom Davis's essay on children and mothers, applied to this work). Each needs a decision by Tom Davis and Ira Stollak: accept, change or remove.",
 "**Answer keys.** The wrong answers in every lesson and test were rewritten on 25 December 2026 so that length does not point to the correct answer. The correct answer is now the longest option in one item in five (195 of 997), which is close to chance, and is never longer than the others by a quarter or more (`qa/check_keys.py`). The helpers reworded no correct answer. Three correct answers were then corrected because they said more than their lessons teach (decision 41). Nine helper passes wrote the new wrong answers, and nobody with clinical or field knowledge has read them: some may be partly true, and a few now state unsafe advice on purpose (for example, an extra tablet). `qa/keys-rewrite-notes.md` lists the items to read first.",
 "**Nothing has been tried with learners, and there is no sound or picture.** No narration is recorded (the device's own voice reads each slide), there are no photographs or site-visit clips, and the short lessons for Leader Neighbor Trainers and Leader Neighbors have not been tried with people who do not read easily. The role-play kits, practice checklists, job aids and study guides are untested. The job aids are assembled from the lessons by a script and run to several pages.",
]

CROSS = [
 "Ghana's project is the example throughout, and each lesson says where another project may differ. The Ghana facts come from the work plan of 14 December 2026, the project narrative (version 8), the skills list by cadre, the CMD Register (builds 0.64 and 0.65) and its training, and the answers of the project lead on 25 December 2026. The four Ghana documents are not in this public repository, and the lessons give no amounts of money and no names of project staff.",
 "Role names follow the project lead's instruction: the Ghana name first, with the generic name in brackets at the first mention in each lesson. The narrative (version 8) calls the nurses \"CHO / Care Group Promoters\" and the Leader Neighbor Trainers \"Trainers\"; the course gives \"Care Group Promoter\" as the generic name for the Trainer. A reader of the narrative could take it to mean the nurse.",
 "The Leader Neighbor stipend is described as paid by the grant for the 12 months of field work. An earlier plan to continue it for 3 months at a lower rate was left out on the project lead's instruction (decision 29). The narrative still describes it.",
 "Modules 15 and 16 are core in this course and come before Modules 17 to 19. Cross-references between them were corrected once. A reviewer who finds \"as you learned in Module 17\" inside Module 15 or 16 has found one that was missed.",
 "The Budget Calculator copy in the course is the file from cbio-igh/CBIOtools main of 25 December 2026. Its prices are placeholders. Every figure in Module 5 and unit test 2 was read from the calculator by `qa/_bc.mjs` and must be read again if the calculator changes. The calculator was not compared line by line with the Ghana budget workbook.",
 "The lessons name screens, tabs and buttons of the CMD Register as they were in builds 0.64 and 0.65. They may change. The Register's own notes say to use test data only until hosting, data protection requirements and a security review are settled.",
 "World figures were checked by web search on 25 December 2026 and read in summary: the WHO fact sheets on hypertension (25 September 2025) and diabetes (14 November 2024), WHO HEARTS, the WHO Service Availability and Readiness Assessment, and Ettehad and others, Lancet 2016 (the source of the Register's modelled events averted). The trials of community programs on high blood pressure in Module 2 were read in abstract only.",
 "The Care Groups manual (2014), the Barrier Analysis guide (Kittle 2017) and the Positive Deviance/Hearth guide (CORE Group 2003) were read through a reading tool, in paraphrase, as in the first course. Page references and figures should be checked against the originals.",
 "The pass standard of 80 percent, the two-level certificate and the supervised practice checklists are defaults carried over from the first course, awaiting IGHA's agreement. In this draft there is no practice checklist for coordinators and managers, so they cannot earn the level-two certificate.",
 "Every case, household, neighborhood, district and table of figures in exercises, unit tests and role-play kits is invented, unless a lesson says otherwise.",
 "Lessons state no amounts of money. Budget exercises use quantities and percentages.",
 "The lessons do not say what Ghana's Data Protection Act, 2012 (Act 843) requires. Someone who knows that law should review Module 19 lesson 2 and the advice on finding people for a Barrier Analysis or a Positive Deviance Inquiry through the Register.",
 "The competency framework keeps the numbering of the first course. Its statements were reworded for this course by the writer and have not been reviewed. The Alliance's fidelity criteria had not arrived.",
 "Reading level is measured by formula (Flesch-Kincaid) on the narration, with targets of grade 9 for coordinator and Promoter lessons and grade 5.5 for the short lessons; every lesson is within its target (`qa/text-check.md`). A formula does not replace testing with learners whose first language is not English.",
 "Faith content appears in one short lesson (m13-c2) and in the optional values lesson, in sections that a learner may skip. The verse from Isaiah is given in paraphrase; a reviewer should choose the translation and wording.",
]

GAPS = {
 1: "As in the first course: Lecture 02 is missing from the transcripts; Perry and Davis 2015 and the working paper (Paper 6) were read in part. The lesson on what CBIO+ adds for cardiometabolic disease rests on the Ghana plan.",
 2: "Results for mothers and children are as reported in lectures and reports. The three trials of community programs on high blood pressure and the 2016 review of blood pressure lowering were read in abstract only. CBIO+ itself has not been tested on these conditions, and the lesson says so.",
 3: "No source for the lesson on sequences: the three sequences and their trade-offs were written for the course. Ghana runs 18 months; the trainer's guide asks for five to ten years.",
 4: "Planning ratios are Ghana's planning figures and the Care Groups manual's limits. They do not fully agree, and the lesson explains the difference.",
 5: "The Budget Calculator was read by running it. The slider exercises of the first course were left out.",
 6: "Sources are the 2005 manual (chapter 4), the 2004 guide and lectures. The Ghana documents describe neither a written community agreement nor a health committee; the lessons teach both from the manual and say a city project may work through existing bodies.",
 7: "Ghana paints no numbers on houses (a location and a description identify each household). The census pace is the project lead's decision of 25 December 2026.",
 8: "New content with no review by an epidemiologist: the counting rule, the limits of a before-and-after comparison, and the statement that a project of this size cannot show a counted fall in strokes or deaths.",
 9: "No English source describes a community-level plan. The Spanish \"Documento popular\" in the project shows one and should be used to revise m09-l3.",
 10: "The Ghana baseline survey has not been done, so the results table in m10-l4 is invented. The indicators are those in the Register's survey module.",
 11: "No Barrier Analysis study of medicine-taking, salt or clinic visits was read. Every such example was written for the course.",
 12: "The method was developed for child malnutrition. One published use of a positive deviance approach for blood pressure control across health systems was found (J Gen Intern Med 2021) and read in summary only. No inquiry in households for these conditions was found.",
 13: "The events are those the Register records. The review conversation is the course's own adaptation of the verbal autopsy. WHO's verbal autopsy questionnaires for adult deaths were not read.",
 14: "Visit schedules, warning signs and what follows each reading come from the Register and its training.",
 15: "Care Groups manual (2014) read in paraphrase. No follow-up study of Care Groups for long-term conditions was found. The comparison of Ghana's design with the criteria, the two views on pay and the seven conditions are the course's own.",
 16: "Written new for this course. The six components of respectful care are adapted from care at birth. WHO SARA and HEARTS were read in summary. The monthly hour with the clinic is the course's proposal.",
 17: "Care Groups manual, Lessons 11 to 13, read in paraphrase. The Register's two checklists were read in its source code.",
 18: "Every table of events and of indicators is invented. The Register does not produce the table of events by place lost.",
 19: "No source sets out the handover of a project of this kind, or data protection rules beyond the Register's functions and a reference to Act 843.",
 20: "No sources needed. Rests on the assessment plan of the first course.",
}


def unv(path):
    out = []
    for line in open(path, encoding="utf8"):
        if line.startswith("unverified:"):
            out.append(line[len("unverified:"):].strip())
        elif line.startswith("=="):
            break
    return out


def main():
    o = ["# Review needed", "",
         "For Tom Davis, Ira Stollak and other reviewers of the CBIO+ course for cardiometabolic disease. This file lists every statement the build could not confirm, every default decision, and every source gap. It is generated by `tools/build_review.py` from the `unverified:` lines in each lesson and unit test, from DECISIONS.md, and from lists kept in that script. Each lesson shows the same notes to a reviewer under \"Sources\" on its last slide.", "",
         "## The five things most in need of review", ""]
    o += ["%d. %s" % (i + 1, t) for i, t in enumerate(FIVE)]
    o += ["", "## Points that apply across the course", ""] + ["- " + c for c in CROSS]
    o += ["", "## Default decisions", "", "Taken without asking, as the brief directs, and recorded with reasons in DECISIONS.md.", "", "| No. | Decision |", "|---|---|"]
    for line in open(os.path.join(ROOT, "DECISIONS.md"), encoding="utf8"):
        m = re.match(r"\|\s*(\d+)\s*\|[^|]*\|(.*?)\|", line)
        if m:
            o.append("| %s | %s |" % (m.group(1), m.group(2).strip()))
    o += ["", "## By module", ""]
    order = [m for m in MODULES if m[0] > 0]
    total = 0
    for m in order:
        n, title = m[0], m[1]
        o += ["### Module %d: %s" % (n, title), ""]
        if n in GAPS:
            o += ["**Source gaps.** " + GAPS[n], ""]
        for lid, mod, lt, paths, kind in LESSONS:
            if mod != n:
                continue
            p = os.path.join(ROOT, "content-src/lessons", lid + ".txt")
            u = unv(p) if os.path.exists(p) else ["Lesson not built."]
            total += len(u)
            o += ["**%s %s**" % (lid, lt), ""] + (["- " + x for x in u] or ["- No unverified statements recorded."]) + [""]
        for tid, (tt, mods) in UNIT_TESTS.items():
            if mods and mods[-1] == n:
                p = os.path.join(ROOT, "content-src/tests", tid + ".txt")
                u = unv(p) if os.path.exists(p) else []
                total += len(u)
                o += ["**%s %s**" % (tid, tt), ""] + ["- " + x for x in u] + [""]
    p = os.path.join(ROOT, "content-src/lessons/values.txt")
    if os.path.exists(p):
        u = unv(p); total += len(u)
        o += ["### Optional lesson: the values behind CBIO+", ""] + ["- " + x for x in u] + [""]
    o += ["## Count", "", "%d unverified statements are listed above, from %d lessons and %d unit tests." % (total, len(LESSONS) + 1, len(UNIT_TESTS)), ""]
    open(os.path.join(ROOT, "REVIEW-NEEDED.md"), "w", encoding="utf8").write("\n".join(o))
    print("REVIEW-NEEDED.md written: %d unverified statements" % total)


main()
