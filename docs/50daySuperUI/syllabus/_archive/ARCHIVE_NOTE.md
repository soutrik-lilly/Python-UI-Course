# Archive note

Files here are retired from the working set. **Nothing was deleted**; each can be moved back. Retired on 30 Nov 2026 after a file-by-file review of the whole syllabus folder.

| File here | What it was | Why it is retired | Where the current version is |
|---|---|---|---|
| `SYLLABUS_04_DAYS_31-41_STALE.md` | an older arrangement of Days 31 to 41 | **Redundant and contradictory.** Its 11 day blocks are 90 to 94 percent copies of the current Days 39 to 50, placed ten days earlier. **All 11 of its day numbers disagree with the README's day index** (for example it calls Day 31 "Electron III"; the README's Day 31 is "React and UI consolidation"). Its capstone ends on Day 41; the plan ends on Day 50. A lesson written from it would be the wrong day | `days/SYLLABUS_04_DAYS_31-40.md` and `days/SYLLABUS_05_DAYS_41-50.md` |
| `lesson_lint_v3_archived.py` | version 3 of the lesson checker | It checked the author's design record (blueprints, layers, coverage maps) rather than what a learner needs. The Charter already stated it "is no longer used on lessons". Superseded twice (v4 reader rules, v5 template completeness) | `tools/lesson_lint.py` (v5) |
| `EXPANSION_AND_GAP_ANALYSIS_v4_history.md` | the 28 Nov analysis that led to "Option C" | **Superseded.** It tested the "v4 syllabus" and reported 24 covered, 5 thin, 22 missing capabilities; the README's v5 reports 36, 4, 11. Its options and end dates (computed from "Friday 8 Jan") describe choices already made. It also has a heading typo (`E45` for `E4`). Kept as the record of why Option C was chosen | `SYLLABUS_00_README_DESIGN.md` sections 1, 4, 5 and 8 |

## How to restore a file
Move it back to the folder named in the last column and restore its original name (drop `_STALE` or `_v4_history`). If you restore the stale day file, also remember it will conflict with the README.
