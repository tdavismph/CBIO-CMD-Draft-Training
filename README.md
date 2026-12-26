# CBIO+ course for cardiometabolic disease (CMD): draft training

A version of the CBIO+ asynchronous online course for projects on cardiometabolic disease, above all high blood pressure and diabetes. It is adapted from the maternal and child health draft (tdavismph/CBIO-draft-training). The example project is the CMD demonstration planned in Accra, Ghana; the course says where another project may do things differently. Everything here is a draft for review. It is not for distribution.

**Status, 26 December 2026.** All 80 lessons (79 written by 25 December, and `m15-c4` added on 26 December), the seven unit tests, the final assessment, the job aids, study guides, practice checklists, role-play kits, glossary and competency framework are written. Every lesson and test was completed from start to finish in a headless browser (`qa/whole-course-check.md`). No person has reviewed the text, no narration is recorded, and there are no pictures or site-visit clips. Start with `REVIEW-NEEDED.md`, which lists the five things most in need of review, every statement the build could not confirm, and every decision taken. `PROGRESS.md` lists every lesson. `DECISIONS.md` gives the decisions with their reasons.

## Test link

https://tdavismph.github.io/CBIO-CMD-Draft-Training/docs/ once GitHub Pages is switched on (Settings, Pages, Deploy from a branch, branch `main`, folder `/ (root)`). The address without `/docs/` forwards to it.

## How the course is put together

- Lessons are plain text in `content-src/lessons/` (format in `content-src/TEMPLATE.txt`, rules in `STYLE.md`) and are compiled by `python3 tools/build_lessons.py` into JSON under `docs/content/en/`.
- The player is `docs/index.html`, `docs/app.js` and `docs/app.css`. It needs no server-side code and sends no learner data anywhere.
- Role paths: coordinator or manager, Promoter (nurse supervisor), Leader Neighbor Trainer (Care Group Promoter), Leader Neighbor (Care Group Volunteer).
- The course links to the CBIO+ CMD Register Training (https://tdavismph.github.io/CMD-Register-Training/) and the CMD Register (https://tdavismph.github.io/cmd-register/). The map is in `content-src/register.json`.
- Facts about the Ghana project and the Register's rules: `sources/cmd-facts.md`.
- Printed materials are in `content-src/print/`. Job aids are assembled from the lessons by `python3 tools/build_jobaids.py`, study guides by `python3 tools/build_study.py` (from `tools/study_guides_1.py` and `tools/study_guides_2.py`), and the competency framework by `python3 tools/build_framework.py` (from `tools/framework_src.py`). Run these, then `python3 tools/build_lessons.py`, after a lesson changes.
- `python3 tools/build_review.py` writes `REVIEW-NEEDED.md`. `bash qa/check_all.sh` runs every check and writes `qa/whole-course-check.md`; it needs Chrome and a Playwright install linked as `node_modules`.
- The repository is public. The Ghana project's own documents, amounts of money and the names of project staff are not in it.
