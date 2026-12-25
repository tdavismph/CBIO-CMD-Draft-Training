# How the CMD course is being built (read this first when resuming)

1. Read `PROGRESS.md` (status of every lesson), `DECISIONS.md`, `STYLE.md` and `sources/cmd-facts.md` (every Ghana and Register fact the lessons may use).
2. The MCH draft is the starting point for each lesson. Clone it beside this repository if it is missing:
   `git clone --depth 1 https://github.com/tdavismph/CBIO-draft-training /home/claude/src/CBIO-draft-training`
   (also useful: `tdavismph/cmd-register`, `tdavismph/CMD-Register-Training`, `tdavismph/cbio-cmd-flipcharts`).
3. For each lesson, in the order of `PROGRESS.md`:
   - Look at the MCH lesson: `python3 -c "import sys; sys.path.insert(0,'tools'); from adapt_lib import brief, scan, show; brief('m05-l1'); scan('m05-l1')"`.
     `brief` shows the outline, `scan` lists lines with MCH words or MCH role names, `show` prints sections in full.
   - Either write the CMD lesson as a new file in `content-src/lessons/`, or adapt the MCH lesson with `adapt()` from `tools/adapt_lib.py`
     (replace numbered sections, insert sections, exact substitutions). Keep generic CBIO teaching; replace every MCH example with a CMD one; say "in the Ghana project" for Ghana's numbers and rules.
   - `python3 tools/first_mention.py <id>` adds the generic role name in brackets at the first mention (decision 1).
   - `python3 qa/check_cmd.py <id>` lists MCH left-overs, dashes and money.
   - `python3 tools/build_lessons.py` then `qa/serve.sh node qa/run_lessons.mjs <id>` completes the lesson in headless Chrome (needs `node_modules` linked to a Playwright install).
   - `python3 tools/progress.py set <id> checked && python3 tools/progress.py render`, commit and push.
4. Short lessons (kind `chw`, for Leader Neighbor Trainers and Leader Neighbors): captions (`C:`), picture answers, no typing, no role tags on items, 1,100 to 1,500 words.
5. Unit tests are in `content-src/tests/`; run with `qa/serve.sh node qa/run_tests.mjs ut1` and with `--wrong`.
6. All lessons, tests and printed materials are written (25 December 2026). After changing a lesson: `python3 tools/build_jobaids.py && python3 tools/build_study.py && python3 tools/build_framework.py && python3 tools/build_lessons.py && python3 tools/build_review.py`, then `bash qa/check_all.sh`. The wrong answers were rewritten on 25 December 2026 so that the correct answer cannot be found by its length (`tools/KEYS-REWRITE.md`, `qa/keys_guard.py`, `qa/keys-rewrite-notes.md`). Still to do: review of the new wrong answers, clinical review, narration, pictures. See `REVIEW-NEEDED.md`.
