"""Course structure for the CMD (cardiometabolic disease) version: the single list of modules and lessons.

Used by build_lessons.py (to write docs/content/en/course.json) and by
progress.py (to write PROGRESS.md). Paths: M coordinator or manager, N Promoter
(the nurse who supervises), T Leader Neighbor Trainer, L Leader Neighbor.
kind: std (standard), data (data lesson), chw (short listen-and-tap lesson for T and L).
"""

LEVELS = {
    1: "Introduction to CBIO+",
    2: "Implementing CBIO+ for cardiometabolic disease",
    3: "Add-on modules",
}

# (number, title, short title, level, optional key or None, paths, unit test id after module or None)
MODULES = [
    (0, "Start here: choose your role and add-on modules", "Start here", 1, None, "MNTL", None),
    (1, "What CBIO+ is and how it differs from other community health approaches", "What CBIO+ is", 1, None, "MNTL", None),
    (2, "The evidence for CBIO+, and for community work on high blood pressure and diabetes", "The evidence", 1, None, "MN", None),
    (3, "Deciding whether CBIO+ fits your setting, what you need to start, and how to phase it", "Fit, needs and phasing", 1, None, "M", None),
    (4, "Staffing configurations: Promoters, Leader Neighbor Trainers and Leader Neighbors", "Staffing", 1, None, "MNTL", "ut1"),
    (5, "Budgeting with the CBIO+ Budget Calculator", "Budgeting", 2, None, "M", None),
    (6, "Community entry: trust, first meetings, partnerships, agreements and health committees", "Community entry", 2, None, "MNTL", None),
    (7, "Mapping, household numbering and the census in the CMD Register", "Mapping and census", 2, None, "MNTL", "ut2"),
    (8, "The baseline from the census: the care cascade for high blood pressure and diabetes", "Baseline", 2, None, "M", None),
    (9, "Choosing the first interventions, setting indicators and writing the implementation plan", "Interventions and plan", 2, None, "MN", None),
    (10, "The KPC survey on the priority behaviors and coverage", "KPC survey", 2, None, "M", "ut3"),
    (11, "Barrier Analysis on key behaviors", "Barrier Analysis", 3, "ba", "MN", None),
    (12, "Positive Deviance Inquiry", "Positive Deviance Inquiry", 3, "pdi", "M", None),
    (13, "The events register and the review of deaths and serious events", "Events", 2, None, "MNTL", None),
    (14, "Routine home visitation: monthly visits, screening visits and priority contact", "Home visits", 2, None, "MNTL", "ut4"),
    (15, "Setting up and using Care Groups and Neighbor Groups", "Care Groups", 2, None, "MNTL", "ut6"),
    (16, "Working with the clinic: referral, blood sugar screening and medicines", "Working with the clinic", 2, None, "MNTL", "ut7"),
    (17, "Supervision and quality assurance", "Supervision", 2, None, "MN", None),
    (18, "Reviewing events and coverage data and changing the approach", "Data review", 2, None, "MNTL", None),
    (19, "Sustainability, handover, data protection and the final evaluation", "Sustainability", 2, None, "M", "ut5"),
    (20, "Final assessment and certificate", "Final assessment", 2, None, "MNTL", None),
]

# (lesson id, module, title, paths, kind)
LESSONS = [
    ("m01-l1", 1, "What CBIO is", "MN", "std"),
    ("m01-l2", 1, "What CBIO+ adds: Care Groups and a strong link to the clinic", "MN", "std"),
    ("m01-l3", 1, "How CBIO+ differs from other approaches", "MN", "std"),
    ("m01-c1", 1, "What CBIO+ is", "TL", "chw"),
    ("m02-l1", 2, "What CBIO and CBIO+ projects have achieved", "MN", "std"),
    ("m02-l2", 2, "Evidence on high blood pressure and diabetes, and how to judge evidence", "MN", "std"),
    ("m03-l1", 3, "Does CBIO+ fit your setting?", "M", "std"),
    ("m03-l2", 3, "What you need to start", "M", "std"),
    ("m03-l3", 3, "How to phase a CBIO+ project", "M", "std"),
    ("m04-l1", 4, "Who does what: the roles in a CBIO+ project", "MN", "std"),
    ("m04-l2", 4, "Building a staffing structure for a population", "MN", "std"),
    ("m04-c1", 4, "Your team: who supports you and whom you support", "TL", "chw"),
    ("m05-l1", 5, "What drives the cost of a CBIO+ project", "M", "data"),
    ("m05-l2", 5, "Three scenarios in the Budget Calculator", "M", "data"),
    ("m05-l3", 5, "From the calculator to a line-item budget", "M", "data"),
    ("m06-l1", 6, "Building trust before the work begins", "MN", "std"),
    ("m06-l2", 6, "First meetings with community leaders and members", "MN", "std"),
    ("m06-l3", 6, "Working with the health service, partnerships and cost-sharing", "MN", "std"),
    ("m06-l4", 6, "Written agreements and health committees", "MN", "std"),
    ("m06-c1", 6, "Entering a community with respect", "TL", "chw"),
    ("m07-l1", 7, "Mapping the project area", "MN", "std"),
    ("m07-l2", 7, "Numbering households", "MN", "std"),
    ("m07-l3", 7, "The census: scope, measurements and the interview", "MN", "std"),
    ("m07-l4", 7, "The census in the CMD Register, checks and updates", "MN", "std"),
    ("m07-c1", 7, "The census and your list of households", "TL", "chw"),
    ("m07-c2", 7, "Your Neighbor Group on the map, and a new household", "L", "chw"),
    ("m07-c3", 7, "Your Care Group area, and confirming new households", "T", "chw"),
    ("m08-l1", 8, "Why measure at the start: the baseline and the care cascade", "M", "data"),
    ("m08-l2", 8, "Calculating the baseline measures by hand", "M", "data"),
    ("m08-l3", 8, "Using the baseline: expected numbers, clinic load and what it can show", "M", "data"),
    ("m09-l1", 9, "Choosing the first interventions", "MN", "std"),
    ("m09-l2", 9, "Setting indicators", "MN", "std"),
    ("m09-l3", 9, "Writing the implementation plan", "MN", "std"),
    ("m10-l1", 10, "What a KPC survey is and when to do it", "M", "data"),
    ("m10-l2", 10, "Sampling and the questionnaire", "M", "data"),
    ("m10-l3", 10, "Planning and budgeting a KPC survey", "M", "data"),
    ("m10-l4", 10, "Reading KPC results and using them", "M", "data"),
    ("m11-l1", 11, "What Barrier Analysis is and when to use it", "MN", "std"),
    ("m11-l2", 11, "The behavior statement and the questionnaire", "MN", "std"),
    ("m11-l3", 11, "Interviewing and coding responses", "MN", "std"),
    ("m11-l4", 11, "Finding significant determinants and using the results", "MN", "std"),
    ("m12-l1", 12, "Positive Deviance Inquiry", "M", "std"),
    ("m13-l1", 13, "The events register: deaths, strokes, heart attacks, moves and pregnancies", "MN", "std"),
    ("m13-l2", 13, "Finding and reporting every event", "MN", "std"),
    ("m13-l3", 13, "Learning from each death or serious event: the review interview", "MN", "std"),
    ("m13-c1", 13, "Reporting an event, a death or a move", "TL", "chw"),
    ("m13-c2", 13, "When a family has lost someone", "TL", "chw"),
    ("m14-l1", 14, "The routine home visit system: monthly visits and screening visits", "MN", "std"),
    ("m14-l2", 14, "Priority contact: raised readings, referrals and missed medicine", "MN", "std"),
    ("m14-c1", 14, "The steps of a home visit", "TL", "chw"),
    ("m14-c2", 14, "Warning signs and referral", "TL", "chw"),
    ("m14-c3", 14, "Your Today list in the Register", "L", "chw"),
    ("m15-l1", 15, "What a Care Group is, and the Care Group criteria", "MN", "std"),
    ("m15-l2", 15, "Forming Neighbor Groups and Care Groups", "MN", "std"),
    ("m15-l3", 15, "Roles, and what keeps volunteers motivated", "MN", "std"),
    ("m15-l4", 15, "Lesson design, Care Group meetings and Neighbor Group meetings", "MN", "std"),
    ("m15-l5", 15, "Home visits by Leader Neighbors", "MN", "std"),
    ("m15-l6", 15, "Supervision and quality checklists", "MN", "std"),
    ("m15-l7", 15, "Registers and reports", "MN", "std"),
    ("m15-l8", 15, "Sustaining Care Groups", "MN", "std"),
    ("m15-c1", 15, "What a Care Group is and your part in it", "TL", "chw"),
    ("m15-c2", 15, "Leading the Neighbor Group lesson", "L", "chw"),
    ("m15-c3", 15, "Leading the Care Group meeting and coaching your Leader Neighbors", "T", "chw"),
    ("m15-c4", 15, "Preparing new Leader Neighbors: Lessons A and B", "T", "chw"),
    ("m16-l1", 16, "High blood pressure and diabetes: the harm they do and where people are lost from care", "MN", "std"),
    ("m16-l2", 16, "Respectful care for people with long-term conditions", "MN", "std"),
    ("m16-l3", 16, "Assessing the local clinic and what care costs a family", "MN", "std"),
    ("m16-l4", 16, "The referral pathway: emergency, prompt and routine referrals", "MN", "std"),
    ("m16-l5", 16, "Blood sugar screening at group meetings, medicine supply and a plan with the clinic", "MN", "std"),
    ("m16-c1", 16, "Helping each person reach the clinic and stay in care", "TL", "chw"),
    ("m17-l1", 17, "Supportive supervision", "MN", "std"),
    ("m17-l2", 17, "Quality checklists: scoring and feedback", "MN", "std"),
    ("m18-l1", 18, "Reviewing deaths and serious events: the review meeting", "MN", "data"),
    ("m18-l2", 18, "Reading the care cascade and coverage data and deciding what to change", "MN", "data"),
    ("m18-c1", 18, "Using your own numbers", "TL", "chw"),
    ("m19-l1", 19, "Sustainability and handover", "M", "std"),
    ("m19-l2", 19, "Data protection and the final evaluation", "M", "std"),
    ("m20-l1", 20, "Final assessment for coordinators, managers and Promoters", "MN", "std"),
    ("m20-c1", 20, "Final check for Leader Neighbor Trainers and Leader Neighbors", "TL", "chw"),
]

EXTRAS = [
    ("values", "Optional lesson: the values behind CBIO+"),
    ("roleplay", "Six role-play kits (printable)"),
]

UNIT_TESTS = {
    "ut1": ("Level 1 unit test: introduction to CBIO+", [1, 2, 3, 4]),
    "ut2": ("Unit test: starting up (budget, community entry, mapping and census)", [5, 6, 7]),
    "ut3": ("Unit test: baseline, priorities and the KPC survey", [8, 9, 10]),
    "ut4": ("Unit test: events and home visits", [13, 14]),
    "ut5": ("Unit test: quality, data review and sustainability", [17, 18, 19]),
    "ut6": ("Unit test: Care Groups", [15]),
    "ut7": ("Unit test: working with the clinic", [16]),
}

STEPS = [
    ("step1", "Step 1. Course shell with four role paths, pushed for GitHub Pages"),
    ("step2", "Step 2. Course definition, style sheet, glossary, competency framework"),
    ("step3", "Step 3. Level 1 lessons (Modules 1 to 4)"),
    ("step4", "Step 4. Level 2 lessons"),
    ("step5", "Step 5. Level 3 lessons (Modules 11 and 12)"),
    ("step6", "Step 6. Unit tests, final assessment and printed materials"),
    ("step7", "Step 7. Checks on the whole course"),
    ("step8", "Step 8. Hand over"),
]

if __name__ == "__main__":
    mn = [l for l in LESSONS if l[4] != "chw"]
    ch = [l for l in LESSONS if l[4] == "chw"]
    print(len(mn), "coordinator, manager and Promoter lessons;", len(ch), "short lessons for Trainers and Leader Neighbors")
