# Intake, requirement translation and research

**Contents:** Part A (Phase 0: intake and translation) · Part B (Phase 1: research protocol) · Output checks

---

## Part A - Intake and requirement translation

### A1. Who you are talking to
The learner knows their **goal**, **timeline** and a few facts about themselves. They do not know the topic, so they cannot say what is needed, what order is right, what the standard stack is, or whether their plan is realistic. Your job is to turn a few honest sentences into a complete, testable requirement. Never make them choose between technical options they cannot evaluate; decide with reasons and show your reasoning.

### A2. The five questions (ask at most these, each with a default)
If the environment offers a tappable-choice or question tool, use it; otherwise ask in plain text. Always say what you will assume if they simply reply "go".

| # | Ask | Why only they know it | Default if they say "go" |
|---|---|---|---|
| 1 | **What do you want to be able to do or build at the end?** (a sentence is fine) | The outcome drives what is in and out | Ship one real project in the topic and explain its design and trade-offs aloud |
| 2 | **When do you start, when must you finish, and how many hours on weekdays and weekends?** | Time is the hard constraint | 3 h weekdays, 5 h weekends, no days off |
| 3 | **What do you already know well (so I will not re-teach it), and what have you tried before?** | Prevents wasted days and tells you which bridges to build | Assume the background mentioned in conversation; otherwise a working professional new to the topic |
| 4 | **Any constraints: computer and OS, workplace rules (software installs, package sources, data handling, hosting), budget?** | Violating a rule makes the plan unusable | Free resources only; ask the learner to confirm any workplace rule you suspect applies |
| 5 | **What matters most: building and shipping, interview or exam readiness, a certificate, or deep understanding? Any preference for reading, videos or doing?** | Sets the assessment and the teaching mix | Build projects, and cover what an interviewer or examiner would probe |

Ask a sixth question only if an answer would change the whole plan (for example, two plausible interpretations of the goal that lead to different curricula). Do not ask about versions, frameworks, prerequisites, "which topics", or anything you can research.

### A3. Translation moves (turn their words into requirements)
1. **Outcome to observable deliverables.** "Learn Rust" becomes "build and ship X and Y, and be able to explain ownership, lifetimes and error handling to an interviewer". Write the **done test**: what could a stranger run or ask to confirm it?
2. **Topic words to capability statements.** Each named topic becomes "can do Z with it", not "has read about it".
3. **Stack mentions to decisions.** If they name a stack, classify each part as **given** (they must use it) or **open** (you decide with reasons). Open choices later become decision cards.
4. **Hidden requirements they did not say.** Tooling and environment setup, debugging skill, reading official documentation, testing, version control, deployment, security basics, how to find answers, and the assessment surface (interview or exam). Add what the outcome implies.
5. **Timeline to a calendar.** Convert hours into the day list and pace margin (see the planning reference).
6. **Starting point to bridges.** If they know another technology, use it as the analogy bank ("this is like X in what you know"), and exclude what they already know.
7. **Constraints to design rules.** Every constraint becomes a rule the plan must satisfy (for example, "install only from the company package source" becomes a setup step and a lint rule).
8. **Baseline and compression.** If they say "it would take me six months", record it as the baseline B. If they did not say, estimate B from the research (Part B) and tell them. Record the compression ratio and the coverage target (default: a third of the time, 70% of the mainstream baseline, depth-adjusted).
9. **Risks.** What is likely to go wrong for this learner (time, prior gaps, motivation, tooling), and what the plan will do about each.

### A4. The assumptions register
Every guess goes in the register with an ID, why it was assumed, what changes if it is wrong, and a status (`unconfirmed` until the learner says otherwise). The brief you show at checkpoint 1 puts the assumptions first. A wrong assumption found on day 1 is cheap; found on day 20 it is expensive.

### A5. Output of Phase 0
`00_requirements.md` filled from the template, `STATUS.md` updated, and a short message to the learner: the outcome in one sentence, the five most important assumptions, and the single question you still need (if any).

---

## Part B - Research protocol

### B0. Principles
- **Research before planning.** Your memory of a fast-moving topic is out of date by default: versions, defaults, deprecations, recommended practices and even which tools are standard change.
- **Two or more independent sources** for anything that shapes the plan. One source is a lead, not evidence.
- **Primary first.** Official documentation, specifications, release notes and source code beat blog summaries. Treat search-result summaries as leads and fetch the page.
- **Date everything.** Every source in the log has a retrieval date; every volatile fact is re-verified on the day it is used in a lesson.
- **Conflicts are findings.** When sources disagree, prefer the higher tier, record the disagreement, and say how you resolved it. Reject claims you cannot support (a blog saying a feature is "stable" while the official release notes say release candidate is a rejected claim).
- **Parallelise if you can.** If subagents are available, research independent sources in parallel and keep each report in a file.

### B1. Landscape scan
What the topic is, its current stable version and release date, how it is used and by whom, the main alternatives and when each is chosen, the state of the ecosystem, and what changed recently. This feeds the "why" lines and the decision cards.

### B2. Baseline path (the six-month comparison)
Identify two to four canonical resources a diligent self-learner would use: the official tutorial or documentation, one widely used book, one respected video or online course outline, and (if relevant) an exam or certification objective list or a university syllabus. For each, record hours (reading, watching, exercises), what it covers, and what it skips. Sum to the baseline B. This is the yardstick for "70% in a third of the time".

### B3. Inventory (the denominator)
Build `inventory.json`: every unit a thorough self-study path would cover, from at least two independent sources.
- Documentation held in a GitHub folder: `collect_inventory.py github --repo OWNER/REPO --branch BRANCH --path DIR --recursive --name "..." --out inventory.json --append`.
- Books, courses and exam objectives: paste the table of contents into a text file and run `collect_inventory.py toc --in toc.txt --name "..." --out inventory.json --append`.
- Classify with `collect_inventory.py status --advanced REGEX --excluded REGEX`. Classification follows the **learner's outcome**, not your taste: a unit is *advanced* if the outcome can be reached without it and it needs prior depth; *excluded* if it is meta-material (release notes, contribution guides) or irrelevant. Write the reason for every exclusion in the dossier.
- Only *mainstream* units count toward coverage. Report counts per source.

### B4. Capability map
List what a person who achieves the outcome can **do** and the evidence that shows it. For career goals, read five to ten current job postings and note the recurring requirements; for build goals, study three to five representative projects or open-source repositories and note the techniques they rely on. Mark each capability required or optional for the stated outcome and note its prerequisite capabilities. The capability map, not the inventory, decides *what the learner needs*; the inventory decides *what the baseline would have covered*.

### B5. Currency check
Verify and record, with source and date: current versions of every tool in the stack, minimum supported versions, deprecations and removed features, changed defaults, security advisories relevant to teaching, and any breaking change in the last year. Re-check on the day of each lesson later.

### B6. Practitioner signals
Developer surveys, community consensus, common beginner mistakes, "things I wish I had known" write-ups, and migration stories. These feed the classic-mistakes lists and the decision cards. Treat forum posts as tier 4: usable only after you reproduce or confirm them.

### B7. Environment and executability
What can the learner install under their constraints? What can you (Claude) execute yourself in this environment and what can only the learner run? Record it; it decides which claims are labelled V and which O, and which lessons need a `check/` command the learner runs.

### B8. Write the dossier
Fill `research-dossier.md`: landscape, sources log, baseline path, inventory summary, capability map, currency table, conflicts, rejected claims. Keep it factual; opinions belong in the plan.

### Search and fetch tactics
- Short, specific queries; start broad, then narrow; include the current year only when recency matters.
- Fetch the page, not only the snippet. When a tool refuses a URL you constructed, find it through a search result instead.
- Use official sites first (documentation, release notes, specification, repository). For package versions check the official registry page or release page, not a blog.
- Record what you could not verify; unverifiable items stay out of the plan or are labelled as such.

### Output checks for Phase 1
- At least two independent sources behind the inventory; every source has tier, URL and date.
- Inventory counts are recorded per source with the reason for every exclusion.
- The baseline path hours add up and the sum B is written down.
- The capability map traces every plan topic back to the outcome (or marks it as optional).
- The currency table covers every tool the plan will teach.
- Unknowns and conflicts are listed, not smoothed over.
