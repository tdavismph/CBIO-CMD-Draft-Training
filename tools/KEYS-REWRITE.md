# Rewriting wrong answers so that length does not give the answer away

The course is a public health training (CBIO+ for high blood pressure and diabetes, with a project in Ghana as the example).
In most multiple-choice items the correct option is the longest, so a learner could pass by picking the longest answer.
Your job is to rewrite the WRONG options of the multiple-choice items in the files you were given, so that length is no clue.

## The source format

Lesson and test sources are plain text. A multiple-choice item looks like this:

    MCQ[16.8]: A person has no medicine because the clinic had none. What does the Register make of this?
    + A report to the Promoter, and no referral
    - A routine referral back to the clinic
    - A note that the person is not following treatment
    - An emergency referral
    ! The person did everything right. The supply is the health service's to put right.

`+` is the correct option, `-` a wrong option, `!` the feedback shown afterward. In the short lessons (file names ending -c1, -c2, -c3)
each option begins with a picture code such as `{clinic}`, which you must keep unchanged.

Other things also begin with "- " and are NOT yours to touch: the options of a POLL, the rubric lines of an ASSIGN, lines in tables.
Only "- " and "+ " lines directly under an `MCQ[...]` line, before its `!` line, are options.

## Rules

1. Edit only the files you were given, and in them only option lines of MCQ items. Never add, remove or reorder lines. Never change a question, a feedback line, a competency tag or anything else.
2. Read each lesson through before you edit it. A wrong option must be clearly wrong by what that lesson teaches, and it must be a mistake a real learner could plausibly make. Never write a wrong option that is arguably right or partly right. Never write a silly one. For unit tests (content-src/tests/utN.txt), read the lessons of the modules it covers when you are unsure what is taught.
3. Add no new facts: no new figures, names, places, sources or amounts of money. Use only ideas the lesson already contains or everyday wrong ideas.
4. Length. Make each wrong option about as long as the correct one (within about a fifth). In each file the correct option should be the longest in no more than 40 percent of items, never longer than every wrong option by a quarter or more, and not the shortest in more than 40 percent. Let a wrong option be the longest in a good share of items. Do not pad with empty words: make the wrong option a fuller, specific wrong idea.
5. Prefer rewriting the wrong options. You may shorten the correct option only when it carries an explanation that the feedback line already gives, and only if its meaning stays exactly the same. Do this rarely. The guard lists every correct option you reworded, and each will be reviewed.
6. If the feedback line refers to a particular wrong option (for example "Scolding closes the door"), keep that option's meaning.
7. Style: plain words and short sentences, for readers whose first language may not be English. No em dash, no en dash, no " - ". No "should have" lectures. Keep the options of one item parallel in form, and fitting the question grammatically. Keep the role names exactly as the lesson uses them (Leader Neighbor, Leader Neighbor Trainer or Trainer, Promoter, coordinator, clinic). Do not add generic names in brackets. A Leader Neighbor is a volunteer and never diagnoses or advises on medicine; do not write a CORRECT-sounding wrong option that blurs that.
8. Short lessons (-cN files) are for people who read little. Options there stay very short and very simple (about the words a ten-year-old knows). Keep the picture code. In the "try" and "practice" sections the narration (the N: line and the lines that follow it) reads the options aloud ("The first answer is: ..."). When you change an option there, change the narration so that it reads the new option word for word. In "check" sections no narration reads the options. Items with two options: make the two about equal in length, and vary which one is a little longer.
9. Do not make every wrong option share a tell (all starting with "Only", all containing "always" or "never", all negative). Vary them.

## Checking your work

Run, from /home/claude/cbio-cmd-draft-training:

    python3 qa/keys_guard.py <your files>

It compares each file with the starting version (git tag keys-baseline) and prints OK or a list of problems: a line that may not change, an item still too long, an option the narration no longer reads. Work until every file prints OK.
To see what you changed: `git diff keys-baseline -- <file>`. To see the starting version: `git show keys-baseline:<file>`.

Other helpers are editing other files in this same folder at the same time. So do NOT run tools/build_lessons.py, qa/serve.sh, qa/check_all.sh, or any git command that changes anything (add, commit, checkout, restore, stash, reset). Do not touch files outside your list.

## Your report

End with a short report: the guard's summary line for each file; every item whose correct option you reworded (file, line, before, after); and any item where the keyed answer looked wrong or arguable, two options meant the same, or the feedback did not fit. Do not fix those last ones; list them with the file and line.
