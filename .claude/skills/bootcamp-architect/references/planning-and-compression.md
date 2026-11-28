# Planning and compression (Phase 2)

**Contents:** 1 From capability map to plan · 2 What "a third of the time, 70% of the content" really means · 3 The compression levers · 4 The time model · 5 Cuts and the parking lot · 6 Project ladder and checkpoints · 7 Ordering rules · 8 Valves · 9 Calibrating after week 1 · 10 Outputs

---

## 1. From capability map to plan
1. Start from the capability map (Phase 1, B4) and the confirmed outcome. Every plan topic must trace to a capability, and every required capability must land in a day.
2. Group capabilities into **modules** (coherent clusters that a learner can finish and use). Name each module by what the learner can do after it.
3. Draw the **dependency graph** between modules and between days. Each day will declare `needs`; a day may only depend on earlier days. The tool enforces this.
4. Attach a **project** to each module (section 6). Learning that is not used within a day or two decays.
5. Fit the modules to the calendar (section 4) and run the feasibility maths (section 2) *before* you design the days in detail. Detailed design on an infeasible plan is wasted work.

## 2. What "a third of the time, 70% of the content" really means
Let **B** be the baseline hours (books, videos, courses; Phase 1, B2) for 100% of the mainstream material. The plan has **T = B / compression** hours and must cover **coverage** (default 70%) of that material.

> Required speed-up over the baseline's pace: **S = coverage x compression.** Seventy percent in a third of the time is 0.7 x 3 = **2.1x**; in half the time it is 1.4x; in a fifth it is 3.5x.

Run `scripts/feasibility.py --baseline-hours B --compression 3 --coverage 0.7`. It prints the required speed-up and a verdict against three **assumed** bands for what a guided, project-led, retrieval-based bootcamp achieves over passive study: conservative 1.5x, plausible 2.0x, stretch 2.5x. These bands are **assumptions, not measurements**; say so to the learner. Replace them with a measured number after week 1 (section 9).

| Verdict | Meaning | What you do |
|---|---|---|
| COMFORTABLE | Required speed-up within the conservative band | Spend slack on practice and assignments |
| PLAUSIBLE | Within the plausible band | Use all the levers; calibrate early |
| STRETCH | Needs strong prior knowledge, tight scope, no slippage | Pick a valve now (section 8) and tell the learner |
| NOT CREDIBLE | Beyond the stretch band | Do not promise it; change the target, the time or the scope |

The rule behind this: **time is not compressed by wishing; it is compressed by doing less, doing it in a better order, and wasting less.** The levers below are how.

## 3. The compression levers (and why each works)
| Lever | What it means in practice | Why it saves time |
|---|---|---|
| **Outcome-first pruning** | Keep only what the outcome and the assessment surface need; park the rest | Self-study paths cover everything because they must serve everyone |
| **Project spine** | Every module ends in a build that uses its items | Use is the fastest consolidation; removes "learn then forget then relearn" |
| **Tiering** (C core, D decision, W working, A aware) | Deep time only for core items; working items are used with docs open; aware items get a minute | Most material needs recognition, not mastery |
| **Scaffolds** | Starter files, ready backends, checkers, one-command setup | Setup and yak-shaving eat a large share of self-study time |
| **Dependency ordering** | No forward references; each topic arrives when needed | Removes the confusion tax of unexplained prerequisites |
| **Layered explanation** | Each topic taught outer shell to core, in need order, with proof in each layer | Cuts time lost to wrong-level material and re-reading |
| **Retrieval practice** | Three closed-book questions a day, a weekly review, spaced return to old items | Retention without re-study |
| **Immediate feedback** | Checkers and acceptance criteria on every assignment | Errors are corrected in minutes instead of hours |
| **Targeted primary reading** | Name the exact documentation pages for working items instead of "read the docs" | Removes search time and over-reading |
| **Decision cards** | One-page comparisons for the big choices (which tool, when not) | Compresses judgment, which otherwise comes from years of mistakes |
| **Tutor in the loop** | Explanations, reviews and hints on demand, with a "do it without help" mode for key skills | Removes waiting; guard against dependence |

**What cannot be compressed (be honest about it):** practice repetitions, debugging experience, consolidation across days, and the thinking needed to design. A plan that removes these is not faster; it is hollow. Skipping practice, cramming, and "watching at 2x" look like savings and are not.

## 4. The time model
Use the same model the validator uses, then calibrate it to the domain.

**Per-day structure** (hours H available that day): `learn = H*60 - lab - test`. Defaults: lab 60 min on weekdays and 120 on weekends; self-test and retrieval 10 and 15 min. The remainder is the learning budget for new items.

**Item minutes by tier** (defaults, written in `meta.tier_minutes`): **C 9**, **D 10**, **W 4**, **A 1**. A core item includes its "where it is used / when not" line. These are *planning assumptions*; raise C for dense domains (mathematical, heavily conceptual: 12 to 15) and lower it for light syntax (6 to 7). State the numbers you chose and why.

**Realistic pace factor** (`meta.pace_factor`, default 1.3): real learners take longer than the model. The validator reports the plan's effort at 1.0x, 1.1x, 1.2x, 1.3x and 1.5x. Report the table, say plainly what share of the available hours the plan needs at each, and name which valve you will use if the learner runs at 1.3x.

**Calendar** (`meta.start_date`, `weekday_hours`, `weekend_hours`, `days_off`, `hours_overrides`): the tool skips days off (the day moves, it does not vanish). Treat holidays as working days unless the learner says otherwise. Keep 5 to 8 percent slack overall and slack inside every day.

**Daily limits:** new material on a weekday should stay within about 110 minutes; never schedule two hard new paradigms on the same weekday; put the hardest conceptual days on weekends.

**Never-cut days:** list the days that carry the outcome (the first working end-to-end build, the hardest conceptual day, the assessment days). When the valves are used, these are protected.

## 5. Cuts and the parking lot
- **Cut list:** material in the baseline that the plan omits, with a one-line reason. Order of cutting: A items, duplicated coverage, rarely used features, advanced units, then W items. Foundations the outcome rests on and the capstone are never cut.
- **Parking lot:** valuable material for a later quarter, written as named modules with their prerequisites (for example, "Quarter-2: advanced X"). A parking lot turns "we cut it" into "we deferred it", which is both true and motivating.
- Record both lists in `plan.md`. The coverage audit later checks that the numbers match what you claimed.

## 6. Project ladder, checkpoints and assessment
- **Ladder:** a sequence of builds from small to large (for example B1 to B8 plus the capstone), each introduced by a module and each reusing earlier work. Every module has a project; no module is "theory only" unless the domain is theoretical, in which case its projects are problem sets, derivations or case analyses (see `domains-and-handoff.md`).
- **First visible win in week 1.** Something runs, ships or is demonstrated within the first few days. Early evidence of progress protects motivation.
- **Checkpoints:** three to four dated checkpoints at module boundaries, each with a done-test the learner can run or show.
- **Capstone:** one integrative build with a rubric (suggest 100 points, pass at 80), a README run-through from a clean clone, and a short demo. Give it roughly 8 to 10 percent of the total hours across the last days.
- **Assessment surface:** for interview, exam or certification goals, build the probe list in Phase 3 (see the teaching-design reference) and map assignments to it.

## 7. Ordering rules
1. **Dependency first.** A day never uses something introduced later. Run the validator after every move; moving one item can silently break the order for others.
2. **Foundations with visible progress.** Begin with what makes everything else run (environment, the smallest end-to-end result), then widen.
3. **Interleave and return.** Revisit earlier topics in later days through projects and retrieval questions rather than a single pass.
4. **Consolidation days.** Insert a build-and-review day after every few new-concept days.
5. **Cap cognitive load.** One new paradigm per day; if a day needs two, split it.
6. **Deep dives are scheduled, not hoped for.** If working-level items require reading specific documentation pages, give those pages a named slot.

## 8. Valves (when the verdict is STRETCH or worse, or when the learner runs slow)
Use in this order and tell the learner which you chose and why:
1. **Narrow the outcome** to what is truly required.
2. **Defer advanced units** to the parking lot.
3. **Skip working and aware reading** (the W and A items) on the slow days; keep the core, the labs and the checks.
4. **Add days** (compute the new end date; do not silently stretch).
5. **Lower the coverage target** (for example 70% to 60%), restating what is lost.
6. **Lower the compression ratio** (for example a third to half the time).
Never hide a valve, and never present a lowered target as if it were the original.

## 9. Calibrating after week 1
After three days of real use, ask the learner for actual minutes per block (learning, lab, tests). Compute their pace factor and the measured speed-up, re-run `feasibility.py --measured-speedup` and `syllabus_tool.py budget`, and adjust the plan or the valves. Say what the first week showed, even if it is unwelcome.

## 10. Outputs of Phase 2
- `02_plan/plan.md` filled (modules, project ladder, compression decisions, cut list, parking lot, feasibility result, calendar and budget, risks and valves, decisions needing the learner).
- `syllabus.json` `meta` filled with dates, hours, pace factor and tier minutes.
- Checkpoint 2 message: the verdict, what was cut and parked, the budget table, and the valve you recommend.
