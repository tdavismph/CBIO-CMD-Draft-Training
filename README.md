# CBIO+ course for cardiometabolic disease (CMD): draft training

A version of the CBIO+ asynchronous online course for projects on cardiometabolic disease, above all high blood pressure and diabetes. It is adapted from the maternal and child health draft (tdavismph/CBIO-draft-training). The example project is the CMD demonstration planned in Accra, Ghana; the course says where another project may do things differently. Everything here is a draft for review. It is not for distribution.

**This build is in progress.** `PROGRESS.md` lists every lesson and its status. `DECISIONS.md` lists the decisions taken.

## Test link

https://tdavismph.github.io/CBIO-CMD-Draft-Training/docs/ once GitHub Pages is switched on (Settings, Pages, Deploy from a branch, branch `main`, folder `/ (root)`). The address without `/docs/` forwards to it.

## How the course is put together

- Lessons are plain text in `content-src/lessons/` (format in `content-src/TEMPLATE.txt`, rules in `STYLE.md`) and are compiled by `python3 tools/build_lessons.py` into JSON under `docs/content/en/`.
- The player is `docs/index.html`, `docs/app.js` and `docs/app.css`. It needs no server-side code and sends no learner data anywhere.
- Role paths: coordinator or manager, Promoter (nurse supervisor), Leader Neighbor Trainer (Care Group Promoter), Leader Neighbor (Care Group Volunteer).
- The course links to the CBIO+ CMD Register Training (https://tdavismph.github.io/CMD-Register-Training/) and the CMD Register (https://tdavismph.github.io/cmd-register/). The map is in `content-src/register.json`.
- Facts about the Ghana project and the Register's rules: `sources/cmd-facts.md`.
