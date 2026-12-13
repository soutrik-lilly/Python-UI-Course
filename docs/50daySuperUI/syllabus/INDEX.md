# Index - the 50-day course folder

**Start here:** `BOOTCAMP_V2_MENTOR_EDITION.md` (the promise and the decisions), then `WEEKS.md` (the calendar). Reorganised on 30 Nov 2026 after a file-by-file review; the mentor edition added on 10 Dec 2026. Files mention each other by **file name**; every name is unique, so this table tells you where each one lives. Paths such as `_archive/...` or `tools/...` are relative to this folder.

## Before writing any day, read in this order
1. `BOOTCAMP_V2_MENTOR_EDITION.md` - the promise and the decisions
2. `WEEKS.md` - which week, which days, which drill and gate
3. `method/RUNBOOK.md` - how the sessions run
4. `days/` - the day's own block (its content; ignore its header date)
5. `method/TEACHING_CHARTER.md` and `method/LESSON_DESIGN_MAP.md` - how the lesson is written
6. `method/STACK_ATLAS.md` - the week's mix-and-match drill
7. `platform/` - where the day fits in Corner Cup, AgentDesk and Apopax

(The original master plan, `SYLLABUS_00_README_DESIGN.md`, stays the reference for the syllabus's design, versions, coverage and decision cards.)

## Every file

| Folder | File | What it is | Kept current? |
|---|---|---|---|
| (root) | `SYLLABUS_00_README_DESIGN.md` | the master plan: decisions, verified versions, time budget, coverage, decision cards, build ladder, phases, checkpoints, day index | yes |
| (root) | `INDEX.md` | this map | yes |
| (root) | `BOOTCAMP_V2_MENTOR_EDITION.md` | **read first:** the promise (70% your code), the decisions of 10 Dec 2026, the skills from AgentDesk and Apopax, the mix-and-match thread, the cut order and the graduation exams | yes |
| (root) | `WEEKS.md` | **the calendar:** 15 weeks (14 Dec 2026 to 28 Mar 2027), generated from `days/`: each week's days, hours, labs, mix-and-match drill, AgentDesk and Apopax tie-ins, and gate. **It overrides the dates in the day files** | yes |
| `days/` | `SYLLABUS_01_DAYS_01-10.md` | Days 1 to 10 | **fixed** (change only if you revise the plan) |
| `days/` | `SYLLABUS_02_DAYS_11-20.md` | Days 11 to 20 | fixed |
| `days/` | `SYLLABUS_03_DAYS_21-30.md` | Days 21 to 30 | fixed |
| `days/` | `SYLLABUS_04_DAYS_31-40.md` | Days 31 to 40 | fixed |
| `days/` | `SYLLABUS_05_DAYS_41-50.md` | Days 41 to 50 | fixed |
| `days/` | `WEEK_01_DESIGN.md` | **the Week 1 design pack** (Charter R14): the survey of real products, the component inventory, the design of Days 2 to 5, all 56 syllabus items mapped, the time check, the approval line | **awaiting the learner's approval** |
| `method/` | `TEACHING_CHARTER.md` | the rules for every lesson: reader rules R1 to R16, effort rules B1 to B10, the method, the assignment standard, templates | yes |
| `method/` | `LESSON_DESIGN_MAP.md` | the teaching design for all 50 days (author-only vocabulary allowed) | yes, by hand |
| `method/` | `DECISION_PLAYBOOK.md` | the 26 decision cards (where, why, how, pros, cons, when NOT) | yes |
| `method/` | `EXAMPLE_BANK.md` | reusable real-life examples, grown day by day | yes, every day |
| `method/` | `GLOSSARY.md` | the course-wide glossary, one section per day | yes, every day |
| `method/` | `RUNBOOK.md` | **the process:** the weekday hour, Saturday, Sunday, the solution gate, pass or repeat, the ledgers, AI use by week, how lessons are designed | yes |
| `method/` | `STACK_ATLAS.md` | **mix and match:** which combination of tools for which kind of application, the clashes, the decision-record format | yes |
| `method/` | `SKILLS_LEDGER.md` | every skill: not yet, with hints, or alone, moved only on evidence | yes, every week |
| `method/` | `RECALL_BANK.md` | the spaced-recall questions, with due dates | yes, every session |
| `method/` | `WEEK_DESIGN_TEMPLATE.md` | the template every week design pack follows (sections A to G) | yes |
| `platform/` | `NORTH_STAR.md` | the Corner Cup product: people, journeys, capabilities, architecture, releases | yes |
| `platform/` | `PROJECT_SPINE.md` | every day mapped onto the product, plus back-end side-quests | yes |
| `platform/` | `PLATFORM_LEDGER.md` | what the product can actually do, one line per finished day | yes, every day |
| `platform/` | `NORTH_STAR_APPENDIX_TIME_AND_CONCURRENCY.md` | the real per-day time budget, a time check of the side-quests, the concurrency patterns | supporting analysis |
| `platform/` | `AGENTDESK_TARGET_AND_GAPS.md` | the end goal: build an AgentDesk-class console without a coding assistant. What the bootcamp already teaches, the gaps, and the additions with their time cost (applied 8 Dec 2026). **Internal: do not share outside the company** | yes |
| `tools/` | `lesson_lint.py` | the lesson checker (version 6; rule R10 checks that code is in fenced blocks with a language). How to run it: "Commands" below | yes |
| `tools/` | `week_check.py` | the week design pack checker (Charter R14). How to run it: "Commands" below | yes |
| `reports/` | `COVERAGE_AUDIT.md` | coverage per technology and the thin pages (a 28 Nov snapshot; its generator is not in the project) | snapshot |
| `reports/` | `VALIDATION_REPORT.md` | structural checks of the plan (28 Nov), with a re-verification dated 30 Nov | snapshot plus re-check |
| `reference/` | `AIA_UI_CODE_MAP.md` | a code map of an internal company repository. **Do not publish or share outside the company** | reference |
| `_archive/` | `ARCHIVE_NOTE.md` | why each retired file was retired, and how to restore it | yes |
| `_archive/` | `SYLLABUS_04_DAYS_31-41_STALE.md` | an older, contradictory Days 31 to 41 | retired |
| `_archive/` | `lesson_lint_v3_archived.py` | lesson checker version 3 | retired |
| `_archive/` | `EXPANSION_AND_GAP_ANALYSIS_v4_history.md` | the analysis that led to Option C | retired (history) |

## Commands
Run these from the course root (the `Python-UI-Course` folder).
```bash
# Check a lesson against every reader rule
python3 docs/50daySuperUI/syllabus/tools/lesson_lint.py cc-course/d2/LESSON.md

# Check that any other markdown file keeps its code in fenced blocks with a language (rule R10)
python3 docs/50daySuperUI/syllabus/tools/lesson_lint.py --format-only cc-course/d2/EXERCISES.md cc-course/d2/SOLUTIONS.md cc-course/d2/ASSIGNMENT.md

# Check a week design pack (before the learner approves it, add --allow-unapproved)
python3 docs/50daySuperUI/syllabus/tools/week_check.py docs/50daySuperUI/syllabus/days/WEEK_01_DESIGN.md --allow-unapproved
```

## Outside this folder
- The learner's lessons and work: `cc-course/dN/` (for example `cc-course/d2/LESSON.md`, `EXERCISES.md`, `SOLUTIONS.md`, `ASSIGNMENT.md`, `start/`).
- The author's per-day notes: `cc-course/dN/design_notes/` (Day 1's are in `cc-course/d1/refs/`).
- `docs/syllabus/` and `docs/python-based/` belong to other courses and are not part of this plan.
