# Whole-course checks (Step 8)

Run on 2026-12-25 at commit 01b8548. Script: `qa/check_all.sh`.

| Check | Result |
|---|---|
| Build | built 79 lessons, 7 tests, 47 print pages; course version 6aa55b1bd2 |
| Lessons completed start to finish in headless Chrome (each in its own role path) | 79 pass, 0 fail |
| The same run as a Promoter (nurse supervisor) where a lesson allows it, and the short lessons as a Leader Neighbor | 60 pass, 0 fail |
| Unit tests and final assessment, right answers | 18 pass, 0 fail |
| Unit tests and final assessment, wrong answers (a fail must be recorded) | 18 pass, 0 fail |
| Reading level, money, em dash, source notes (`qa/text-check.md`) | 79 lessons checked; 0 files with a problem |
| Keyed answer and competency on every item; every competency has an item (`qa/item-check.md`) | 1474 items; 0 problems; 142 of 142 competencies covered; uncovered in built modules: none |
| Files and internal links (`qa/link-check.md`) | 317 references checked; 0 missing |
| No question wording repeated among the items one role can be given in the final assessment (`qa/check_dupes.py`) | 0 repeated question texts |
| Fill-in-the-blank items: accepted answers, answers given away, answers accepted by mistake (`qa/blank-check.md`) | 87 blanks; 0 problems (one item whose answer appeared in its own question was reworded after this run, and the blank check was run again) |
| Recorded narration, pictures and site-visit clips | None in this draft. The device's own voice reads each slide |

## Length of the correct answer (`qa/check_keys.py`)

A learner should not be able to find the correct answer by its length. This table is a measure, not a pass or fail.

| Where | Multiple-choice items | Correct answer is the longest option | Longest by a quarter or more |
|---|---|---|---|
| unit tests and final cases | 136 | 124 (91%) | 110 (81%) |
| CHW lessons | 118 | 84 (71%) | 75 (64%) |
| manager and nurse lessons | 743 | 601 (81%) | 380 (51%) |
| All | 997 | 809 (81%) | 565 (57%) |

## Failures

None.

## Lesson runs

```
PASS m01-l1 (15 slides, 13 activities, check 100%) 
PASS m01-l2 (13 slides, 11 activities, check 100%) 
PASS m01-l3 (13 slides, 16 activities, check 100%) 
PASS m01-c1 (13 slides, 11 activities, check 100%) 
PASS m02-l1 (14 slides, 13 activities, check 100%) 
PASS m02-l2 (16 slides, 20 activities, check 100%) 
PASS m03-l1 (13 slides, 15 activities, check 100%) 
PASS m03-l2 (13 slides, 15 activities, check 100%) 
PASS m03-l3 (12 slides, 14 activities, check 100%) 
PASS m04-l1 (17 slides, 15 activities, check 100%) 
PASS m04-l2 (18 slides, 18 activities, check 100%) 
PASS m04-c1 (15 slides, 13 activities, check 100%) 
PASS m05-l1 (14 slides, 17 activities, check 100%) 
PASS m05-l2 (13 slides, 21 activities, check 100%) 
PASS m05-l3 (14 slides, 17 activities, check 100%) 
PASS m06-l1 (14 slides, 16 activities, check 100%) 
PASS m06-l2 (13 slides, 14 activities, check 100%) 
PASS m06-l3 (14 slides, 16 activities, check 100%) 
PASS m06-l4 (15 slides, 18 activities, check 100%) 
PASS m06-c1 (14 slides, 13 activities, check 100%) 
PASS m07-l1 (14 slides, 14 activities, check 100%) 
PASS m07-l2 (14 slides, 17 activities, check 100%) 
PASS m07-l3 (15 slides, 16 activities, check 100%) 
PASS m07-l4 (15 slides, 19 activities, check 100%) 
PASS m07-c1 (14 slides, 11 activities, check 100%) 
PASS m07-c2 (13 slides, 12 activities, check 100%) 
PASS m07-c3 (14 slides, 12 activities, check 100%) 
PASS m08-l1 (15 slides, 16 activities, check 100%) 
PASS m08-l2 (14 slides, 18 activities, check 100%) 
PASS m08-l3 (15 slides, 18 activities, check 100%) 
PASS m09-l1 (14 slides, 17 activities, check 100%) 
PASS m09-l2 (12 slides, 18 activities, check 100%) 
PASS m09-l3 (14 slides, 17 activities, check 100%) 
PASS m10-l1 (12 slides, 16 activities, check 100%) 
PASS m10-l2 (14 slides, 21 activities, check 100%) 
PASS m10-l3 (13 slides, 18 activities, check 100%) 
PASS m10-l4 (13 slides, 21 activities, check 100%) 
PASS m11-l1 (12 slides, 17 activities, check 100%) 
PASS m11-l2 (12 slides, 21 activities, check 100%) 
PASS m11-l3 (11 slides, 19 activities, check 100%) 
PASS m11-l4 (12 slides, 22 activities, check 100%) 
PASS m12-l1 (13 slides, 23 activities, check 100%) 
PASS m13-l1 (12 slides, 16 activities, check 100%) 
PASS m13-l2 (13 slides, 20 activities, check 100%) 
PASS m13-l3 (14 slides, 19 activities, check 100%) 
PASS m13-c1 (13 slides, 12 activities, check 100%) 
PASS m13-c2 (13 slides, 12 activities, check 100%) 
PASS m14-l1 (14 slides, 20 activities, check 100%) 
PASS m14-l2 (16 slides, 20 activities, check 100%) 
PASS m14-c1 (14 slides, 12 activities, check 100%) 
PASS m14-c2 (13 slides, 12 activities, check 100%) 
PASS m14-c3 (13 slides, 12 activities, check 100%) 
PASS m15-l1 (13 slides, 16 activities, check 100%) 
PASS m15-l2 (12 slides, 20 activities, check 100%) 
PASS m15-l3 (12 slides, 18 activities, check 100%) 
PASS m15-l4 (12 slides, 18 activities, check 100%) 
PASS m15-l5 (12 slides, 19 activities, check 100%) 
PASS m15-l6 (12 slides, 19 activities, check 100%) 
PASS m15-l7 (13 slides, 21 activities, check 100%) 
PASS m15-l8 (13 slides, 19 activities, check 100%) 
PASS m15-c1 (14 slides, 13 activities, check 100%) 
PASS m15-c2 (14 slides, 14 activities, check 100%) 
PASS m15-c3 (16 slides, 15 activities, check 100%) 
PASS m16-l1 (14 slides, 19 activities, check 100%) 
PASS m16-l2 (13 slides, 19 activities, check 100%) 
PASS m16-l3 (13 slides, 21 activities, check 100%) 
PASS m16-l4 (13 slides, 20 activities, check 100%) 
PASS m16-l5 (12 slides, 22 activities, check 100%) 
PASS m16-c1 (13 slides, 17 activities, check 100%) 
PASS m17-l1 (13 slides, 19 activities, check 100%) 
PASS m17-l2 (14 slides, 23 activities, check 100%) 
PASS m18-l1 (15 slides, 23 activities, check 100%) 
PASS m18-l2 (14 slides, 23 activities, check 100%) 
PASS m18-c1 (13 slides, 15 activities, check 100%) 
PASS m19-l1 (13 slides, 20 activities, check 100%) 
PASS m19-l2 (14 slides, 21 activities, check 100%) 
PASS m20-l1 (6 slides, 0 activities, check -%) 
PASS m20-c1 (5 slides, 0 activities, check -%) 
PASS values (11 slides, 0 activities, check -%) 
```

## Test runs

```
PASS ut1 role M (10 items, score 100%) 
PASS ut1 role N (9 items, score 100%) 
PASS ut2 role M (10 items, score 100%) 
PASS ut2 role N (10 items, score 100%) 
PASS ut3 role M (10 items, score 100%) 
PASS ut3 role N (10 items, score 100%) 
PASS ut4 role M (10 items, score 100%) 
PASS ut4 role N (10 items, score 100%) 
PASS ut5 role M (10 items, score 100%) 
PASS ut5 role N (10 items, score 100%) 
PASS ut6 role M (10 items, score 100%) 
PASS ut6 role N (10 items, score 100%) 
PASS ut7 role M (10 items, score 100%) 
PASS ut7 role N (10 items, score 100%) 
PASS final role M (20 items, score 100%) 
PASS final role N (20 items, score 100%) 
PASS final role T (10 items, score 100%) 
PASS final role L (10 items, score 100%) 
PASS ut1 role M (10 items, score 53%, wrong answers given) 
PASS ut1 role N (9 items, score 65%, wrong answers given) 
PASS ut2 role M (10 items, score 38%, wrong answers given) 
PASS ut2 role N (10 items, score 0%, wrong answers given) 
PASS ut3 role M (10 items, score 46%, wrong answers given) 
PASS ut3 role N (10 items, score 43%, wrong answers given) 
PASS ut4 role M (10 items, score 23%, wrong answers given) 
PASS ut4 role N (10 items, score 20%, wrong answers given) 
PASS ut5 role M (10 items, score 20%, wrong answers given) 
PASS ut5 role N (10 items, score 30%, wrong answers given) 
PASS ut6 role M (10 items, score 30%, wrong answers given) 
PASS ut6 role N (10 items, score 20%, wrong answers given) 
PASS ut7 role M (10 items, score 50%, wrong answers given) 
PASS ut7 role N (10 items, score 43%, wrong answers given) 
PASS final role M (20 items, score 19%, wrong answers given) 
PASS final role N (20 items, score 33%, wrong answers given) 
PASS final role T (10 items, score 0%, wrong answers given) 
PASS final role L (10 items, score 0%, wrong answers given) 
```
