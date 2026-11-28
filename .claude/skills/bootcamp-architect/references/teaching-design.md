# Teaching design (Phase 3)

**Contents:** 1 The essence · 2 Principles · 3 Layers (peeling the onion) · 4 The design method · 5 Explanation spines · 6 Topic archetypes · 7 Contrasting blueprints · 8 Proof, code and judgment · 9 The assignment standard · 10 What one day's design must contain · 11 Tests for a day design

---

## 1. The essence
**The structure of a lesson comes from the nature of the topic, found by a method; it is never a fixed template.** The journey of a network request, a CSS layout, a Rust borrow, a statistical test and a deployment pipeline are different kinds of knowledge and need different explanation shapes. What stays constant is the *method*, the *quality bar* and the *assignment standard*.

Two ideas carry everything:
- **Peel the onion.** Start at the outer shell (what it does for you, what you can observe), and go one layer deeper only when the previous layer has a crack the learner can feel.
- **Prove by coverage, not by memorising.** Assignments are real scenarios that together exercise everything an interviewer or examiner could probe, so readiness is a by-product of doing.

## 2. Principles
1. **Need before answer.** A concept appears after the learner has met the problem it solves.
2. **The first layer is a working mental model in minutes**; depth comes later, usefulness first.
3. **The topic chooses the shape** (sections 5 and 6).
4. **Order is a design decision, written down** and reviewable.
5. **Proof inside every layer**: something the learner can run, trace, see, solve or break. Code (or a worked example) never arrives before its question.
6. **Failure is a teacher**; place a break where it teaches most and name the classic mistake before it happens.
7. **Judgment travels with knowledge**: where it is used, why, pros and cons, and when NOT to use it, wherever a tool or technique appears; a full comparison card for the big choices.
8. **Real scenarios**: hooks and assignments are situations a practitioner meets.
9. **Honest evidence**: label V (executed by you), S (source-checked), O (the learner runs it).
10. **Simple language, short paragraphs**: show, do, then explain.
11. **Bridge from what they know** only where the analogy is genuinely helpful, never as decoration.

## 3. Layers: peeling the onion
A **layer** is one step of understanding with three parts:

| Part | Meaning | Test |
|---|---|---|
| **Question** | What this layer answers, in the learner's words | Could the learner have asked it at this point? |
| **Payoff** | What they can now do or explain | Checkable in five minutes |
| **Cracks** | What this layer cannot yet explain, which makes the next question necessary | Does it make the next layer feel needed? |

The last layer has no cracks; it **returns to the surface** with a decision: when to use this, and when not.

**Ordering rules**
1. **Need chain**: layer N+1's question must arise from layer N's cracks. If a layer could move anywhere unnoticed, the order is wrong.
2. **Observable before internal**: what they can see or measure first, machinery after.
3. **Concrete before abstract**, unless the abstraction is the concrete experience (types, protocols, proofs); then start with the smallest rule they can break.
4. **One new idea per layer.**
5. **Reveal complexity late**: edge cases, performance, security and scale enter when a crack demands them.
6. **Each layer ends with a doing**: a prediction checked, a bug fixed, a trace read, a problem solved, a design critiqued.
7. **Four to six layers per day**; more means two days.
8. **Items are placed, not listed**: every syllabus item belongs to exactly one layer. The syllabus table is a *coverage checklist* listed in **teaching order** with a layer tag on each row. A layer may have no checklist item when it is taught through the lab and assignments (the validator allows at most two per day).

## 4. The design method (seven steps, per day)
| Step | Decide | Output |
|---|---|---|
| 1 | The **core insight**: the one sentence the learner owns afterwards | Core insight |
| 2 | The **archetype**: what kind of knowledge is this? | Archetype id |
| 3 | The **spine** and the **hook**: which explanation move carries the day, and which real scenario opens it | Spine(s), hook |
| 4 | The **layer map**: questions in need-chain order | 4 to 6 layers |
| 5 | **Place** every item in a layer; decide proof, Apply content and decision cards | Item placement |
| 6 | **Assignments and the interview surface**: five scenario seeds and four or more probes | Seeds, probes |
| 7 | **Review the order** by reading only the layer questions top to bottom | Pass or redesign |

**Worked derivation 1 (a language feature): Rust ownership.** Core insight: *ownership makes memory safety a compile-time property, so the compiler's complaints are teaching you the rules.* Archetype: execution model. Spine: predict-run-explain plus failure-driven; hook: code that looks fine and will not compile, and a teammate saying "the borrow checker is just being difficult". Layers: *What happens to a value when I assign or pass it?* (move vs copy) -> *Why does the compiler refuse my second use?* (single owner) -> *How do I let someone look without taking it?* (borrowing, shared vs exclusive) -> *How long may a reference live?* (lifetimes, the cracks of borrowing) -> *When do I stop fighting it and choose another design?* (clone, Rc, restructure; when NOT to use each).

**Worked derivation 2 (a theory topic): statistical significance.** Core insight: *a p-value measures how surprising the data are if nothing is going on; it does not measure how likely your idea is.* Archetype: paradigm and mental model. Spine: reinvent from pain plus failure-driven; hook: a result that "proves" a coin is rigged after one lucky run. Layers: *How do I tell luck from signal?* (simulate coin flips) -> *What is a null model?* -> *What does the p-value compute?* -> *Why do multiple looks inflate false positives?* -> *When is significance the wrong question?* (effect size, intervals, decisions).

## 5. Explanation spines (the moves)
A day has one primary spine and sometimes a second. Choose by the topic.

| ID | Move | Use when | Opening | Trap |
|---|---|---|---|---|
| S1 | **Journey trace** | Something travels through a system (requests, data, signals, money) | Follow one concrete item end to end | Skipping hops that later cause bugs |
| S2 | **Reinvent from pain** | A paradigm exists to remove a pain | Build the naive version, hit the wall, add the abstraction | Starting with the abstraction's vocabulary |
| S3 | **Failure-driven** | The topic is mostly about what goes wrong | Show the error first | Fixing before the learner understands |
| S4 | **Case file** | A real brief with requirements and constraints | A stakeholder message | A case so big the concept hides |
| S5 | **Predict, run, explain** | Execution or reasoning models | A snippet or problem; learner predicts | Telling the answer first |
| S6 | **Constraint playground** | Spatial, visual or parametric systems | One adjustable variable | Changing many variables at once |
| S7 | **Compare and decide** | Several tools or methods solve the same problem | One scenario, two solutions | Declaring a winner without a scenario |
| S8 | **Open the black box** | Something used but not understood | Take a real artefact apart layer by layer | Opening it before they care |
| S9 | **Before and after critique** | Craft, taste, quality | Two versions of the same thing | Vague "looks better" |
| S10 | **Pipeline assembly** | Composition of stages | Add one stage at a time, watch the output change | Explaining all stages first |
| S11 | **Incident replay** | Reliability, safety, operations | A real post-mortem timeline | Blaming people, not systems |
| S12 | **Teach-back** | Consolidation, many small topics | Learner explains it to a junior | Accepting a vague answer |

## 6. Topic archetypes (the shape of the onion)
| ID | Archetype | What it is | Best spines | Onion shape | Typical trap |
|---|---|---|---|---|---|
| A1 | Journey and protocol | Things that travel and are negotiated | S1, S3 | hops, then what each exposes, then failure | Memorising the hops |
| A2 | Declarative markup and meaning | Describing what a thing *is* | S9, S3 | meaning, structure, then consumers | Treating notation as styling |
| A3 | Visual and spatial system | Behaviour judged by looking | S6, S7, S9 | one variable, the rules, the decision rule | Recipes without a model |
| A4 | Execution model and language mechanics | How the machine runs or evaluates | S5, S8 | predict, trace, name the rule, edge cases | Rules without traces |
| A5 | Runtime and platform architecture | The environment code lives in | S8, S11 | boundaries, communication, limits, security | A diagram nobody uses |
| A6 | Paradigm and library mental model | A way of thinking tools implement | S2, S7 | the pain, the minimal version, rules, sharp edges | API tours |
| A7 | Pipeline and composition | Stages that combine | S10 | one stage, order, failure, testing | Explaining all stages at once |
| A8 | Type and contract system | Rules that make illegal states impossible | S5, S2 | the smallest breakable rule, models, escape hatches | Type gymnastics |
| A9 | Tooling, workflow and operations | Getting work done and shipped repeatedly | S4, S11 | a day-in-the-life, the mechanism, the failure | Command lists |
| A10 | Craft and judgment | Taste, critique, trade-offs | S9, S6 | what a trained eye sees, levers, checklist | "It is subjective" |
| A11 | Reliability, security and quality | Keeping it correct and safe | S11, S3 | incident, mechanism, defence, proof | Fear without mechanism |
| A12 | Integration and product assembly | Joining parts into a product | S4, S1 | requirements, contract, slice, hardening | Building before the contract |

**Extending the set.** If a domain has a kind of knowledge none of these fit (for example *proof and derivation*, *memorisation and recall systems*, *physical or performance practice*, *interpretation of sources*), add archetypes and spines in `syllabus.json` `meta.extra_archetypes` and `meta.extra_spines`, document them in the charter, and say why. Do not force a topic into the wrong shape.

## 7. Contrasting blueprints (illustrations of the method, not templates)
- **The request journey (A1, journey trace).** Hook: "the site is down". Layers: the hops in order -> how to inspect each hop -> what each hop says when it fails -> where intermediaries change the story. Proof: a real trace the learner reads.
- **Layout systems (A3, constraint playground).** Hook: a page that breaks on a phone. Layers: which rule wins -> how big is anything -> change one property and watch -> two dimensions instead of one -> which to choose. Proof: one value changed, layout observed.
- **Closures or recursion (A4, predict-run-explain).** Hook: output that surprises. Layers: predict -> where a name lives -> what a function carries -> what the machine does -> where it helps and where it leaks. Proof: predictions the learner gets wrong first.
- **Middleware or build pipelines (A7, pipeline assembly).** Hook: add a behaviour without touching existing parts. Layers: one stage -> add a second and see order -> a stage that stops the flow -> a stage that fails -> test the pipeline.
- **A framework's reactivity (A6, reinvent from pain).** Hook: keep a screen in sync by hand. Layers: the manual version and where it breaks -> a function of state -> what gets redrawn and why -> state that must not be mutated -> when state belongs elsewhere.

## 8. Where proof, code and judgment live
- **Proof sits inside layers**, never as a trailing appendix. A code block, worked example or problem must follow the question it answers.
- **Break moments** sit at the layer where the failure teaches the most.
- **Apply content** (where it is used, why, pros and cons, when NOT to use it) appears wherever a tool or technique is introduced, in at least half the layers. Big decisions get a full **decision card** (what it is, when each option wins, when it loses, alternatives, a worked scenario).
- **Examples rotate domains** so no layer reuses one scenario.
- **Every runnable block** has a file name, a command and the expected output.

## 9. The assignment standard
### 9.1 Purpose
Assignments make the learner **interview- or exam-ready by coverage**. Every topic has an **interview surface**: everything a competent examiner could reasonably probe. The assignment set must exercise that surface. No lists of questions to memorise; each probe arrives *as a consequence of solving a problem*, and the learner finishes each assignment able to explain it.

### 9.2 Levels
| Level | Meaning | Planned time | What it tests |
|---|---|---|---|
| **E** | One concept in a guided, realistic situation | 10 min | Can you apply the idea at all? |
| **M** | Two or three concepts, edge cases, a trade-off | 20 min | Can you combine them and handle what goes wrong? |
| **H** | Open-ended, production- or exam-shaped, ambiguous | 40 min or an extended build | Can you design, debug or optimise without a script? |

### 9.3 Scenario rules
Every assignment is a situation with a stakeholder, constraints and a definition of done: a bug report, a client brief, a failing deploy, a code review, a performance complaint, a migration, a colleague's question. Not "foo and bar". At planning stage each is a **seed** of at least 40 characters that already contains the situation; the validator rejects bare task labels.

### 9.4 The interview surface and the coverage map
Probes fall into groups: **mental model** ("explain X to a junior"), **mechanics** ("what happens when..."), **edge cases and failure modes**, **debugging** ("here is the symptom; what do you check first"), **trade-offs and decisions** ("when would you not use X"), **performance and security**, **tooling and testing**. At planning stage list four or more probes per day. When a day's lesson is written, each probe becomes an **atom** in a **coverage map** (tier core or working, and which assignments cover it). Rule: *every core atom is covered by at least one assignment, and at least 80% of working atoms are.* `lesson_lint.py` enforces this.

### 9.5 Anatomy of a full assignment (written at lesson time)
Scenario - Task - Acceptance (observable, scriptable where possible) - Hints in three levels (nudge, direction, near-answer) - Reference solution (reasoning first, code second, one alternative) - **Twist** for M and H (a changed version that proves the learner can do it unaided after seeing the solution) - **Interviewer follow-ups** (three or more, each with an answer sketch that shows reasoning) - Covers (atom ids) - Check (a command that reports pass or fail; label V when you have run it).

### 9.6 The attempt loop
Attempt -> hints only as needed -> compare with the reference -> do the Twist -> explain it aloud in 60 seconds. Whether solved alone or with help, the Twist and the explanation make it the learner's.

### 9.7 Time, honestly
Assignments live **inside the lab block** with the day's build. Each day has a **bank** of five seeds and a **core pick** that fits the lab: weekday one E and one M (30 min); weekend one E, one M and one H (70 min). The rest is the **interview bank** for spaced practice and for after the bootcamp. Tell the learner that weekday builds therefore get about half the lab, and that mock interview rounds are optional unless the plan creates a slot for them. Never claim the learner is "interview-ready"; claim that coverage maps make readiness measurable.

## 10. What one day's design must contain (the `syllabus.json` day entry)
`id`, `title`, `phase`, `project`, `why` (the reason this day is here), `needs` (earlier day ids), `outcomes` (3 or more things the learner can do), `design` {`archetype`, `spines`, `hook`, `layers` (4 to 6 distinct questions)}, `items` (each with `tier`, `text`, `layer`, optional `docs` references to the inventory), `assignments` {`E` (2), `M` (2), `H` (1)}, `probes` (4 or more), `lab`, `deliverable`, `tests` (exactly 3 closed-book questions), `pitfalls` (2 or more classic mistakes). See `syllabus-spec-and-validation.md` for the exact rules and `assets/examples/syllabus.example.json` for a working example.

## 11. Tests for a day design (do these before you call it done)
1. **Layer-only read**: read only the layer questions in order. Does a curious learner feel pulled from one to the next? If not, reorder.
2. **Movability test**: could any layer be swapped with another unnoticed? Then the need chain is broken.
3. **Hook realism**: would a practitioner recognise the situation? Is it different from every other day's hook?
4. **Item placement**: is every item in the layer that actually teaches it, and is the order inside the checklist the teaching order?
5. **Seed scenario test**: does each seed contain a situation and a stakeholder, and would solving it exercise a named probe?
6. **Probe coverage**: map each probe to at least one seed; the unmapped probes are your gap list.
7. **Load check**: does the day's learning load fit its slot, and is there only one new paradigm?
