# DP Economics Practice (IB DP Economics HL-SL G2)

An offline practice app that follows the class timeline. Each syllabus section opens on the date the class
reaches it (content/course.json → `opens`) and stays open for re-practice. SL students never see HL-only content.

What students get per section: notes with diagrams and key terms, auto-marked practice (multiple choice, sorting,
matching, calculations with new numbers each attempt, "shift or movement" diagrams, click-the-area diagrams),
and exam-style questions in the style of Papers 1, 2 and 3 with an offline feedback generator, model answers
and redrafting. Plus: mixed practice, spaced key-term review, preparation pages for class assessments, and an IA area.

All questions and models are teacher-constructed practice material, not IB publications. Textbook references
give section and page only.

## Working on it
| Task | Command |
|---|---|
| Build into `site/` | `python3 scripts/build.py` |
| Serve locally | `python3 scripts/serve.py 8000`, then open http://127.0.0.1:8000/ |
| Smoke test (Chrome) | `python3 tests/smoke.py "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"` |

- Delay a section: change its `opens` date in `content/course.json`.
- Next class assessment on the home screen: `content/assessments.json`.
- Online feedback (optional): `apps_script/` plus `feedbackEndpoint` in `app/config.json`. Empty = off.
- Feedback calibration: `content/markbands.json` holds the paraphrased markbands, examiner rules (caps such as
  "one of two points", "no example", mislabelled diagram) and the command terms. Both the offline checks
  (`app/js/feedback.js`) and the online prompt (`apps_script/Code.gs`) read it, so edit it there. After changing
  `Code.gs`, paste it into the Apps Script project again and redeploy.
