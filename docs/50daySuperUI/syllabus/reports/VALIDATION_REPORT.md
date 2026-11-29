# Validation Report (v5)
Run on the **written files only** (no generator state). **80 of 80 checks pass.**

| Check | Result | Detail |
|---|---|---|
| V1.1 day headings are 1..50 in order | PASS | 50 headings |
| V1.2 every day has **Time plan:** | PASS | 50/50 |
| V1.2 every day has **Why today:** | PASS | 50/50 |
| V1.2 every day has **Needs first:** | PASS | 50/50 |
| V1.2 every day has **You will be able to:** | PASS | 50/50 |
| V1.2 every day has **Decision cards today:** | PASS | 50/50 |
| V1.2 every day has **Lab:** | PASS | 50/50 |
| V1.2 every day has **Deliverable / done-when:** | PASS | 50/50 |
| V1.2 every day has **Self-test | PASS | 50/50 |
| V1.2 every day has **Classic mistakes:** | PASS | 50/50 |
| V1.3 150 self-test questions (3 per day, counted inside the self-test sections) | PASS |  |
| V1.4 item numbering contiguous 1..k inside every day | PASS |  |
| V1.5 every item carries a layer tag and the checklist is in teaching (layer) order on every day | PASS |  |
| V1.6 item counts match the README claim | PASS | {'C': 408, 'D': 25, 'W': 122, 'A': 41} |
| V1.7 every day has at least 3 outcomes and 2 classic mistakes | PASS |  |
| V2.1 all 50 dates, weekdays, weekend flags and slot hours are right | PASS | 50/50 |
| V2.2 starts Sat 28 Nov 2026 and ends Sat 16 Jan 2027, total 180 h | PASS | 180 h |
| V3.1 stated learn minutes equal the minutes recomputed from the item rows, on all 50 days | PASS | [] |
| V3.2 every day fits its slot (no negative slack) | PASS |  |
| V3.3 total model hours recomputed equals the README figure | PASS | 148.8 h |
| V3.4 README pace-sensitivity table matches recomputation | PASS | [(1.0, 149, '83%'), (1.1, 164, '91%'), (1.2, 179, '99%'), (1.3, 193, '107%')] |
| V4.1 no day lists a prerequisite that comes at or after it | PASS | [] |
| V4.2 prerequisite references of the new days point at the topics intended (semantic check) | PASS | [] |
| V4.3 no internal day keys (N3, K5, E1, C3 ...) leak into learner-facing text | PASS | [] |
| V4.4 every 'Needs first' line contains only numbers (no leftover keys) | PASS | [] |
| V5.1 all 25 decision cards are taught exactly once | PASS | 25 rows |
| V5.2 the playbook's 'taught on' day equals the syllabus day for every card | PASS | [] |
| V5.3 every one of the 25 cards has all 8 required sections | PASS |  |
| V5.4 playbook code fences are balanced | PASS |  |
| V6.1 every [docs: ...] link names a real official documentation page | PASS | 44 links; unknown: [] |
| V6.2 no documentation page is linked twice | PASS |  |
| V7.1 README coverage table equals an independent recomputation | PASS | [] |
| V7.2 every technology is at or above 70% depth-adjusted | PASS | Tailwind 71%, DOM/Browser 71%, HTML+CSS+a11y+forms 72%, Electron 72% (lowest four) |
| V7.3 capability probe counts match the README | PASS | {'Covered': 36, 'Thin': 4, 'Missing': 11} |
| V8.1 no stale React or Next.js version statements remain | PASS | [] |
| V8.2 day pages state: React 19.3 is current | PASS |  |
| V8.2 day pages state: Next.js 16.4 (Oct 2026) recommends Cache Components | PASS |  |
| V8.2 day pages state: Vue 3.5 is the stable line | PASS |  |
| V8.2 day pages state: Pinia (v4) | PASS |  |
| V8.2 day pages state: Vite 8.x | PASS |  |
| V8.3 README baseline states: **19.3** (9 Sep 2026) | PASS |  |
| V8.3 README baseline states: **16.4** (6 Oct 2026) | PASS |  |
| V8.3 README baseline states: **3.5.x stable** | PASS |  |
| V8.3 README baseline states: **26 is LTS** | PASS |  |
| V8.3 README baseline states: **7.0** | PASS |  |
| V8.3 README baseline states: **45.x** | PASS |  |
| V8.3 README baseline states: **8.x** | PASS |  |
| V9.1 every file named in the README exists | PASS | [] |
| V9.2 the Build Ladder's first day for each build is the right topic | PASS | [] |
| V9.3 README day index lists all 50 days with matching titles | PASS |  |
| V10.1 lesson_lint.py (v3) passes the good fixture | PASS |  |
| V10.2 lesson_lint.py (v3) rejects every one of the broken fixtures | PASS | 10/10 rejected |
| V11.1 every day page has **How this day is taught** | PASS | 50/50 |
| V11.1 every day page has **Archetype:** | PASS | 50/50 |
| V11.1 every day page has **Spine:** | PASS | 50/50 |
| V11.1 every day page has **Hook:** | PASS | 50/50 |
| V11.1 every day page has **Layers (outer shell to core | PASS | 50/50 |
| V11.1 every day page has **Assignment bank** | PASS | 50/50 |
| V11.1 every day page has **Core pick for the lab block:** | PASS | 50/50 |
| V11.1 every day page has **Interview surface | PASS | 50/50 |
| V11.1 every day page has **Coverage checklist, in teaching order** | PASS | 50/50 |
| V11.2 archetype and spine ids are valid on every day | PASS |  |
| V11.3 every day has 4 to 6 layers, all questions distinct | PASS | {} |
| V11.4 every day has exactly the five seeds E1, E2, M1, M2, H1 | PASS |  |
| V11.5 every day has at least four interview probes and a real hook | PASS |  |
| V11.6 hooks are all different | PASS |  |
| V11.7 all 12 archetypes and all 12 spines are used across the 50 days | PASS |  |
| V11.8 the core pick of every day fits its lab block (30 min weekday, 70 min weekend) | PASS |  |
| V11.9 the design map lists all 50 days and matches the day pages | PASS |  |
| V11.10 README explains the teaching design, 250 seeds and the honest limits | PASS |  |
| V14.1 every layer tag is within the day's declared layers and the 'items per layer' line is accurate | PASS | [] |
| V14.2 no day leaves more than two layers without a checklist item | PASS | 8 layer(s) taught only through lab and assignments; days over two: [] |
| V14.3 all 596 items are placed (one tag per item) | PASS |  |
| V12.1 sample assignment: the reference solution passes all 11 checks | PASS | 11 PASS lines |
| V12.2 sample assignment: the naive solution is rejected with specific failures | PASS | 4 FAIL lines |
| V13.1 charter v3 has the method, the onion rules and the assignment standard | PASS |  |
| V13.2 charter archetype and spine tables match the design data | PASS |  |
| V13.3 every file the charter names exists | PASS | [] |
| V13.4 the charter no longer prescribes a fixed lesson skeleton | PASS |  |
| V13.5 the charter states that checklist rows carry their layer and are listed in teaching order | PASS |  |

## What these checks do not cover
- They do not judge teaching quality, only structure, arithmetic, consistency, links and sources.
- Time estimates are models (core item 9 min, working 4, aware 1, decision card 10; pace factor is an assumption).
- Card code: card 1 (Chromium layout), 20 (accessible name), 23 (error hooks) and 24 (rollout function) were executed; the other cards are source-checked, not executed.
- The coverage figures use my judgements for pages already counted in v3, and the depth adjustment is a heuristic.
- React, Next.js, Vue and the other framework code in future lessons cannot be executed in my sandbox (public package registries are prohibited by your organisation); each lesson will ship a `check/` command for you to run.

## Re-verification on 30 Nov 2026 (after the folder review)
The report above is a snapshot from 28 Nov 2026, produced with a generator that is not in this project. On 30 Nov 2026 I re-ran its core checks directly on the live files, with an independent script:

| Re-run check | Result |
|---|---|
| Days 1 to 50 each appear exactly once in the five current day files (V1.1) | PASS |
| C/D/W/A item counts per day equal the README day index; totals 408 / 25 / 122 / 41 = 596 (V1.6) | PASS |
| All 50 dates, weekdays and slot hours; README hours total 180 (V2.1, V2.2) | PASS |
| 'Learn X min' equals 9C + 10D + 4W + 1A on every day; no negative slack (V3.1, V3.2) | PASS |
| README day-index titles equal the day-file titles (V9.3) | PASS |
| Project tags and phase names agree between the README and every day header | PASS (new check) |
| The design map lists all 50 days with the README's titles (V11.9) | PASS |
| The playbook has 25 cards, and each 'taught on' day equals the README table (V5.1, V5.2) | PASS |

**Rows above that no longer describe the project:**
- **V10.1 and V10.2** tested `lesson_lint.py` version 3. The current checker is version 5; version 3 is in `_archive/`.
- **V12.1 and V12.2** tested `samples/assignment_pricing_cards/`, which is no longer in the project.
- **V13.1 to V13.5** described the Charter as "v3". The Charter has since gained the reader rules, the effort rules and templates (section 0A, 0B, Appendix A).
- **V9.1** (every file the README names exists) was true then; the README now also names folders created on 30 Nov 2026 (see `INDEX.md`).

**Found by the re-verification:** the README's checkpoint list (Days 13, 24, 31, 39) disagreed with the day pages, which label Day 13 "Checkpoint 1" and Day 28 "Checkpoint 2". The README was corrected; the day pages were not changed.