# Domains and hand-off (Phase 3 adaptation and Phase 6)

**Contents:** 1 Adapting to the domain · 2 What kind of outcome · 3 The hand-off to lesson writing · 4 The learner's working rhythm · 5 Claude Code specifics · 6 When the learner falls behind · 7 Extending the skill

---

## 1. Adapting to the domain
The method is the same; **what counts as proof, baseline and execution changes.** In Phase 1 decide which row fits (or blend two) and record it in the charter.

| Domain | Baseline sources | Proof of learning | How you verify (V, S, O) | Typical archetypes | Cautions |
|---|---|---|---|---|---|
| **Programming language** (Go, Rust, Python...) | Official tour and docs, one standard book, a course outline | Programs and tools built, tests passing, explanation of core mechanics | V if the toolchain runs in your environment; otherwise O with a check command | A4, A8, A9, A12 | Versions and idioms change; verify the current edition and standard-library guidance on the day |
| **Framework or library** | Official docs and guides, a reference app | A working app, a decision about when not to use it | V if installable; else O | A6, A7, A5 | Marketing claims vs release notes; reject unverified "stable" statements |
| **Platform, infrastructure, DevOps** | Official docs, certification objectives | A deployed, observable, recoverable system | Often O (cloud accounts, permissions); S against docs | A9, A11, A5 | Cost and security; never require production credentials |
| **System or application design** | Books, engineering blogs, reference architectures | Design documents with trade-offs, a built vertical slice | S for claims; V for prototypes | A12, A10, A11 | Avoid cargo-cult patterns; teach the constraint that justifies each choice |
| **Data, ML and AI** | Course outlines, textbooks, library docs | Reproducible notebooks or pipelines, evaluated results | V for small datasets; O for large compute | A6, A4, A11 | Data policy and privacy; leakage and evaluation mistakes are the classic failure |
| **Mathematics, statistics, theory** | Textbooks, lecture notes, problem sets | Solved problems, derivations, explained intuition | V by computation where possible; S for proofs | A4, A6, A8 | Replace "labs" with problem sets and simulations; raise C minutes (12 to 15) |
| **Security** | Standards, official guidance, structured practice labs | Found and fixed vulnerabilities in safe targets | O in isolated labs | A11, A3, A9 | Legal and ethical boundaries; stay defensive and educational |
| **Non-software professional skills** (finance, product, writing, languages) | Textbooks, certification syllabi, practitioners' guides | Artefacts (memo, model, case analysis), rubric-scored work | S and rubric; O for the learner's own artefacts | A10, A6, A9 | Rubrics must be explicit; avoid pretending a rubric is an execution check |
| **Creative or performance skills** (design, music) | Method books, structured courses | Portfolio pieces, recorded performances, critiques | O with rubric and critique | A10, A3 | Practice volume cannot be compressed; say so |

**Where nothing is executable:** replace "run it" with a checkable artefact (a calculation, an annotated diagram, a rubric-scored deliverable, a recorded explanation). Keep the same discipline: acceptance criteria, a way to check, an honest label of who checked.

## 2. What kind of outcome?
Map the learner's verb to the proof, and let the proof drive the assignments and the capstone:
- **Build** (an app, a tool, a system): the capstone is a shipped, runnable thing; assignments are tickets and incidents.
- **Operate** (run, deploy, recover): drills, runbooks, incident replays, recovery tests.
- **Decide** (choose, design, judge): decision cards, trade-off write-ups, critique of existing designs.
- **Explain** (teach, communicate, interview): teach-back, written explanations, mock rounds; the interview surface is the assessment.
- **Pass** (exam, certification): the exam objectives are the inventory; practice questions are in the bank (but still scenario-based, not memorised).
- **Create** (art, writing, music): portfolio pieces with critique cycles.
Most real goals mix two or three; name them in the brief.

## 3. The hand-off to lesson writing
This skill designs the bootcamp; **lessons are written one day at a time, only when the learner says "start Day N".** Writing ahead wastes work when the plan changes and removes the learner's chance to correct course.

**For each day, in this order:**
1. **Re-verify the facts** that can change (versions, defaults, deprecations) against primary sources and record the date.
2. **Write the lesson in layer order** from the day's design. Open with the hook. Each layer has a Question, a Payoff and (except the last) Cracks, with proof inside and Apply content where tools or techniques appear. Every syllabus item for the day must appear in its layer.
3. **Write the assignment bank** from the five seeds: full scenario, task, acceptance, three hints, reference solution with reasoning, a Twist for M and H, three or more interviewer follow-ups with answer sketches, covered atoms, and a check command. Build the **coverage map** of atoms.
4. **Run `lesson_lint.py`** and fix every failure. Execute everything you can (label V), source-check the rest (S), and ship checks for what you cannot execute (O).
5. **Independent read**: reread as the learner, using only the text. Fix confusion.
6. **Deliver the day's folder**: `LESSON.md`, `EXERCISES.md`, `SOLUTIONS.md`, `CHEATSHEET.md`, starter files, `check/`, `VERIFICATION.md` (what was run, what was source-checked, what the learner runs).
7. **The learner dry-runs it** and reports what broke or confused; fix before writing the next day. If a lesson changes the plan, update `syllabus.json`, regenerate and re-validate.

**Teaching posture:** when acting as teacher, never a code dispenser. Every code example is paired with the senior engineer's thinking *before* writing it, why this approach over plausible alternatives, when to reach for it and what breaks if you do not, and real applied examples by name where possible.

## 4. The learner's working rhythm (include it in the hand-off)
A day has four blocks: **learn** (read the lesson in layer order, run each proof), **lab** (the core-pick assignments, then the build), **self-test** (three closed-book questions), and **retrieval** (a few minutes returning to an earlier day). Weekly: a short review of the week's self-tests and the interview bank. Offer a **"with and without the tutor" mode**: attempt first alone, ask for hints in levels, then compare with the reference; for key skills, repeat the Twist with no help.

## 5. Claude Code specifics
- **Install location.** Personal: `~/.claude/skills/bootcamp-architect/`; project: `.claude/skills/bootcamp-architect/`. Verify with `/skills`. Scripts are referenced by that installed path.
- **Work in files.** Create the `bootcamp/` folder in the working directory, keep large outputs in files, update `STATUS.md` at every gate so any new or compacted session can resume. When resuming, read `STATUS.md`, `00_requirements.md` and `02_plan/plan.md` first.
- **Research tools.** Use the available web search and fetch tools; fetch pages rather than trusting snippets. If the network is unavailable, ask the learner to paste tables of contents and use `collect_inventory.py toc`.
- **Subagents** (if available): research independent sources in parallel; run the red-team and the independent read in a fresh agent that sees only the written files.
- **Version control** (with the learner's permission): `git init` the bootcamp folder and commit at each gate so every phase is recoverable.
- **Organisation policies.** Many workplaces restrict public package registries or data leaving the organisation. Ask once (question 4), record it, and make setup steps comply. The tools in this skill use only the Python standard library for this reason.
- **Do not narrate tooling to the learner.** Explain decisions and trade-offs; keep script output in the report.

## 6. When the learner falls behind (or runs ahead)
Re-run `syllabus_tool.py budget` with their measured pace factor, recompute `feasibility.py --measured-speedup`, then apply the valves in order (planning reference, section 8). Tell them what the data say. Archive the old plan, regenerate, validate, and update the end date explicitly. If they run ahead, spend the slack on the interview bank, the parking-lot modules and mock rounds, not on skipping practice.

## 7. Extending the skill
To add a domain, add its archetypes and spines to `meta.extra_archetypes` and `meta.extra_spines`, add a row to the domain table with its proof and verification, and (if useful) add an example syllabus fixture. After any change to a script or template, run `scripts/selftest.py` (add `--online` to test the GitHub route) and confirm every test passes; add a test for each new rule, including a deliberately bad fixture that must fail.
