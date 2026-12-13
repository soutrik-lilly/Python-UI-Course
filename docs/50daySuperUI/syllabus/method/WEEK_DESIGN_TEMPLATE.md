# Week design pack - template

**Rule (Charter R14):** no `LESSON.md`, `EXERCISES.md`, `ASSIGNMENT.md` or `SOLUTIONS.md` is written for a day until the week design pack for its week exists, passes `tools/week_check.py`, and carries the learner's approval line. Copy this file to `days/WEEK_NN_DESIGN.md` and fill every section. Keep the section headings exactly as written: the checker looks for them.

---

# Week NN design pack - <the week's title from WEEKS.md>
**Days:** <first>-<last>
**Built days:** <the days whose lesson files already exist, with their folder, e.g. "2 (cc-course/d2)"; or "none">

## A. Goal and gate
- **What the learner can build alone at the end of the week:** <one or two sentences>
- **The week's gate** (from `WEEKS.md`): <the gate task>
- **AgentDesk and Apopax links** (from `WEEKS.md`): <one line each>

## B. Reference survey
At least **6 real products of different kinds**. Fixed slots: the learner's own code (AgentDesk, Apopax), a marketing site, a web app or dashboard, a data-heavy or government site, a content or news site, and a docs or developer site. **Inspect, do not guess:** load each in Chromium where the network allows, measure it (the components on the page and the layout techniques behind them), and look at a screenshot. For a site that cannot be loaded, use published analyses and label them unofficial. Say plainly which measurements are invalid (for example, a page whose stylesheets did not load).

| # | Kind | Product | How it was inspected | Valid? | Components and techniques found |
|---|---|---|---|---|---|

## C. Component and concept inventory
Every component and concept from B, each with **exactly one home**: a day of this week, or "later: Day NN" with a reason. Nothing is dropped silently.

| Component or concept | Seen in | Home | Exercise or example |
|---|---|---|---|

## D. Day designs
One subsection per day, each with all eight labelled lines.

### Day N - <title>
- **Depth plan:** <the heavy sections (many more examples, theory, problems, scenarios) and why: what the learner will use daily, on both the front and the back end; the light sections (recognise and move on); the extra hours this costs, if any (Charter R17: depth wins on a heavy topic, and the calendar moves)>
- **Examples:** <the real-world examples shown, each tied to a product in B>
- **Explanation angles:** <how a senior thinks first; the alternatives; when not to use it; the Python link>
- **Exercises:** <ids, e.g. E0, E1, M1, H1, C1>
- **Assignment:** <the project step on Corner Cup>
- **Theory questions:** <the closed-book self-test>
- **Interview questions:** <what an interviewer probes>
- **Mix and match:** <the comparison drill, from `WEEKS.md`>

## E. Coverage check
Every syllabus item of the week, with where it is taught.

| Item | Tier | Topic | Where |
|---|---|---|---|

## F. Time check
| Day | Learn | Labs and tests | Additions from this pack | Fits? |
|---|---|---|---|---|

**If a day overflows:** <what is cut first>

## G. Approval
Approved: <the learner's name and the date, or "not yet">
