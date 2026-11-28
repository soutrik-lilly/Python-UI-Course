# Syllabus spec, validation and honesty (Phases 3 to 6)

**Contents:** 1 The `syllabus.json` spec · 2 What the validator checks · 3 Evidence labels and gates · 4 The red-team protocol · 5 Anti-patterns learned (and how to catch each) · 6 Rectify, regenerate, archive · 7 The final report

---

## 1. The `syllabus.json` spec
One file is the single source of truth. Markdown is rendered from it (`syllabus_tool.py render`), never hand-edited. Working example: `assets/examples/syllabus.example.json`.

```json
{
  "meta": {
    "title": "…", "start_date": "2027-02-01", "weekday_hours": 3, "weekend_hours": 5,
    "pace_factor": 1.3, "days_off": ["2027-02-14"], "hours_overrides": {"2027-03-01": 2},
    "tier_minutes": {"C": 9, "D": 10, "W": 4, "A": 1},
    "lab_minutes": {"weekday": 60, "weekend": 120}, "test_minutes": {"weekday": 10, "weekend": 15},
    "min_seed_chars": 40, "min_layers": 4, "max_layers": 6, "max_empty_layers": 2,
    "extra_archetypes": {}, "extra_spines": {}
  },
  "days": [ {
    "id": "d1", "title": "…", "phase": "…", "project": "…",
    "why": "why this day is here", "needs": [],
    "outcomes": ["…", "…", "…"],
    "design": {"archetype": "A4", "spines": ["S5","S3"], "hook": "a real scenario", "layers": ["question 1", "…"]},
    "items": [ {"tier": "C", "text": "…", "layer": 1, "docs": ["Source name:unit-id"]} ],
    "assignments": {"E": ["seed","seed"], "M": ["seed","seed"], "H": "seed"},
    "probes": ["…", "…", "…", "…"],
    "lab": "…", "deliverable": "…",
    "tests": ["q1", "q2", "q3"], "pitfalls": ["…", "…"]
  } ]
}
```
- **Tiers:** C master it (core), D decision card, W working knowledge with docs open, A aware it exists. Only C items count as deep learning; keep the C list honest.
- **`docs`** links an item to inventory units (`"Source name:unit-id"`, or the bare unit id when unambiguous). An item that lists many units shares its minutes across them (see the coverage audit). Only add a reference when the item genuinely teaches the unit; padding references is a form of cheating the audit detects as thin coverage.
- **`layer`** is the 1-based index of the layer that teaches the item. The rendered checklist is ordered by layer.
- **Days run in list order** and take calendar slots from `start_date`, skipping `days_off`.

## 2. What the validator checks (`syllabus_tool.py validate`)
| Check | Rule |
|---|---|
| S1 to S4 | Metadata present; unique day ids; all required fields present; 3 or more outcomes, exactly 3 self-test questions, 2 or more pitfalls |
| D1, D2 | Valid archetype and spine ids; a real hook (25+ characters); 4 to 6 distinct layer questions; all hooks different |
| I1, I2 | Every item has a valid tier, text and an in-range layer; no day leaves more than two layers without an item |
| A1 | 2 E, 2 M and 1 H seed of 40+ characters each; 4 or more interview probes |
| O1 | No day depends on an unknown day or one that comes later |
| B1 | The day's learning minutes (sum of tier minutes) fit its calendar slot |
| B2 | The core assignment pick (E+M weekday, E+M+H weekend) fits the lab block |
| B3 (advisory) | The whole plan fits the available hours at the pace factor; reported as a WARN, because it is a decision for the learner, not a defect |

**What it cannot check:** whether the order truly flows, whether a hook is good, whether an explanation is clear, whether the facts are current, or whether the scenario seeds are realistic. Those are the red-team's job.

## 3. Evidence labels and gates
- **V** executed by you (state the command and result). **S** checked against a primary source (state the source and date). **O** the learner runs it (ship a command that reports pass or fail). Never label something V that you did not run. Where you cannot execute a technology in your environment, say so and ship a check for the learner.
- **Design gates** (before handing over): G1 requirements confirmed; G2 sources dated, two or more independent; G3 feasibility computed and the learner accepted the valves; G4 `validate` passes; G5 `coverage_audit` at target with no unresolved references; G6 red-team findings all triaged; G7 an independent cold read of the written files.

## 4. The red-team protocol (Phase 4)
Switch roles: you are now trying to prove the plan will fail. Do these in order and write every finding in `05_validation/red-team.md` as: number, finding, severity (Critical, High, Medium, Low), evidence, disposition (fixed, accepted with reason, parked).

1. **Run the tools** and read the output as an adversary: `validate`, `budget`, `coverage_audit --fail-below-target`. Anything printed as WARN is a finding.
2. **Learner simulation.** Open the *rendered* Day 1, a middle day and the last day as the learner would, with only that text. List every point where they would be confused, blocked, or bored; every term used before it is explained; every step that needs something not yet installed or taught.
3. **Pre-mortem.** Assume the bootcamp failed at the end of week two. Write the five most likely reasons, then check which the plan already guards against.
4. **Attack list** (check each, mark pass or finding):
   - Coverage inflation: breadth vs depth-adjusted; bundled items; references that do not match the item text.
   - Hidden time: installation, environment trouble, debugging, waiting, re-reading, context switching.
   - Order violations: any item used before it is taught; any day whose `needs` is satisfied only on paper.
   - Cognitive overload: days with two new paradigms; weekday days above the new-material cap.
   - Staleness: versions, defaults, deprecations not re-verified; claims resting on one non-primary source.
   - Over-claims: "interview-ready", "covers 70%", "fits in N hours" without the number behind it.
   - Unexecuted claims: any code or procedure labelled V that was not run.
   - Assessment gaps: topics with no assignment; probes with no seed; no capstone rubric; no checkpoints.
   - Practice gaps: new topics with no use inside two days; no spaced return.
   - Project ladder gaps: modules with no build; builds that depend on something not yet taught.
   - Environment and policy conflicts: steps that violate the learner's constraints.
   - Learner-facing leaks: internal keys, tool names, placeholders, or TODOs in rendered text.
   - Seeds that are task labels, not scenarios; hooks that repeat; layers that are really a table of contents.
   - Single-example fixation: the plan bends around one example the learner mentioned.
   - Dependency on one fragile source: a link, a course or a tool that could vanish.
5. **Independent pass.** If subagents are available, give a fresh agent only the written files and ask it to find problems; otherwise re-read the written files cold after a break in the work. Do not reuse your design notes.
6. **Severity rule.** Fix every Critical and High finding. Medium findings are fixed or consciously accepted with a reason. Low findings are listed.

## 5. Anti-patterns learned (and how to catch each)
| Anti-pattern | How it appears | Catch it with |
|---|---|---|
| **Over-fitting to one example** | Plan reads like "a course to understand this one codebase" | Check each day against the capability map, not the example |
| **Template lock-in** | Every day has the same shape | Count archetypes and spines used; check hooks and layers differ |
| **Estimates too low** | Days "fit" at ideal pace, plan fails at realistic pace | `budget` sensitivity table; state the share at 1.3x |
| **Keyword coverage** | "99% covered" because words match | `coverage_audit`; report breadth and depth-adjusted together |
| **Bundled items** | One item lists many units | The audit's shared minutes; split the item |
| **Stale facts** | Version or default from memory | Currency table; fetch the primary page; reject single-blog "stable" claims |
| **Leaked internals** | Keys like "N3" or tool names in learner text | Scan the rendered files for internal ids |
| **Checklist in tier order** | Table sorted C, W, A, not teaching order | Layer tags in rendered rows; validate order |
| **Order broken by an edit** | Moving one item makes another forward-reference | Re-run `validate` after every edit; check prerequisite order by eye |
| **Thin seeds** | "Add analytics safely" | `min_seed_chars`; rewrite as a situation with a stakeholder |
| **Unexecuted code claimed as working** | Snippets labelled V that were never run | Evidence labels; run or relabel |
| **Self-validation blind spot** | Validator only ever saw good input | Test each checker against a good and a deliberately bad fixture (`selftest.py` does this) |
| **Overwritten history** | Regenerating destroys the previous version | Archive to `_superseded/` before regenerating |
| **Writing ahead** | Lessons written before the learner says "start Day N" | The hand-off rule: one day at a time |
| **Asking too much** | Quizzing a zero-knowledge learner on technical choices | Five questions maximum; research the rest |

## 6. Rectify, regenerate, archive
1. Fix findings in `syllabus.json` (and the dossier or plan if the cause is upstream).
2. Move the previous rendered output to `_superseded/` with a date before regenerating.
3. Re-run `validate`, `budget`, `coverage_audit` and the learner simulation on the new render; confirm the old findings are gone and no new ones appeared.
4. Update `STATUS.md`. Loop until no Critical or High findings remain and every tool passes.

## 7. The final report (`06_report/final-report.md`)
It must contain: what was built and where; the **pasted outputs** of `validate`, `budget` and `coverage_audit` (not a summary that hides a failure); the red-team table with dispositions; the budget table with pace sensitivity and the valve to use if the learner runs slow; the honest limits (what the tools cannot judge, assumptions still unconfirmed, anything labelled O); and how to start (the first command, Day 1, the working rhythm). End by asking the learner to read two or three day designs from different parts of the plan and challenge anything that feels wrong *before any lesson is written*.
