# Index - the 50-day course folder

**Start here:** `SYLLABUS_00_README_DESIGN.md` (the master plan). Reorganised on 30 Nov 2026 after a file-by-file review. Files mention each other by **file name**; every name is unique, so this table tells you where each one lives. Paths such as `_archive/...` or `tools/...` are relative to this folder.

## Before writing any day, read in this order
1. `SYLLABUS_00_README_DESIGN.md` - the plan, versions, budget, checkpoints, day index
2. `days/` - the day's own block
3. `method/TEACHING_CHARTER.md` - how every lesson is written (sections 0A and 0B first)
4. `method/LESSON_DESIGN_MAP.md` - the day's design and the working rules
5. `platform/NORTH_STAR.md`, `platform/PROJECT_SPINE.md` and `platform/PLATFORM_LEDGER.md` - where the day fits in the Corner Cup product

## Every file

| Folder | File | What it is | Kept current? |
|---|---|---|---|
| (root) | `SYLLABUS_00_README_DESIGN.md` | the master plan: decisions, verified versions, time budget, coverage, decision cards, build ladder, phases, checkpoints, day index | yes |
| (root) | `INDEX.md` | this map | yes |
| `days/` | `SYLLABUS_01_DAYS_01-10.md` | Days 1 to 10 | **fixed** (change only if you revise the plan) |
| `days/` | `SYLLABUS_02_DAYS_11-20.md` | Days 11 to 20 | fixed |
| `days/` | `SYLLABUS_03_DAYS_21-30.md` | Days 21 to 30 | fixed |
| `days/` | `SYLLABUS_04_DAYS_31-40.md` | Days 31 to 40 | fixed |
| `days/` | `SYLLABUS_05_DAYS_41-50.md` | Days 41 to 50 | fixed |
| `method/` | `TEACHING_CHARTER.md` | the rules for every lesson: reader rules R1 to R12, effort rules B1 to B9, the method, the assignment standard, templates | yes |
| `method/` | `LESSON_DESIGN_MAP.md` | the teaching design for all 50 days (author-only vocabulary allowed) | yes, by hand |
| `method/` | `DECISION_PLAYBOOK.md` | the 25 decision cards (where, why, how, pros, cons, when NOT) | yes |
| `method/` | `EXAMPLE_BANK.md` | reusable real-life examples, grown day by day | yes, every day |
| `method/` | `GLOSSARY.md` | the course-wide glossary, one section per day | yes, every day |
| `platform/` | `NORTH_STAR.md` | the Corner Cup product: people, journeys, capabilities, architecture, releases | yes |
| `platform/` | `PROJECT_SPINE.md` | every day mapped onto the product, plus back-end side-quests | yes |
| `platform/` | `PLATFORM_LEDGER.md` | what the product can actually do, one line per finished day | yes, every day |
| `platform/` | `NORTH_STAR_APPENDIX_TIME_AND_CONCURRENCY.md` | the real per-day time budget, a time check of the side-quests, the concurrency patterns | supporting analysis |
| `platform/` | `AGENTDESK_TARGET_AND_GAPS.md` | the end goal: build an AgentDesk-class console without a coding assistant. What the bootcamp already teaches, the gaps, and the proposed additions with their time cost. **Internal: do not share outside the company** | proposal awaiting approval |
| `tools/` | `lesson_lint.py` | the lesson checker (version 5). Run from the course root: `python3 docs/50daySuperUI/syllabus/tools/lesson_lint.py cc-course/dN/LESSON.md` | yes |
| `reports/` | `COVERAGE_AUDIT.md` | coverage per technology and the thin pages (a 28 Nov snapshot; its generator is not in the project) | snapshot |
| `reports/` | `VALIDATION_REPORT.md` | structural checks of the plan (28 Nov), with a re-verification dated 30 Nov | snapshot plus re-check |
| `reference/` | `AIA_UI_CODE_MAP.md` | a code map of an internal company repository. **Do not publish or share outside the company** | reference |
| `_archive/` | `ARCHIVE_NOTE.md` | why each retired file was retired, and how to restore it | yes |
| `_archive/` | `SYLLABUS_04_DAYS_31-41_STALE.md` | an older, contradictory Days 31 to 41 | retired |
| `_archive/` | `lesson_lint_v3_archived.py` | lesson checker version 3 | retired |
| `_archive/` | `EXPANSION_AND_GAP_ANALYSIS_v4_history.md` | the analysis that led to Option C | retired (history) |

## Outside this folder
- The learner's lessons and work: `cc-course/dN/` (for example `cc-course/d2/LESSON.md`, `EXERCISES.md`, `SOLUTIONS.md`, `ASSIGNMENT.md`, `start/`).
- The author's per-day notes: `cc-course/dN/design_notes/` (Day 1's are in `cc-course/d1/refs/`).
- `docs/syllabus/` and `docs/python-based/` belong to other courses and are not part of this plan.
