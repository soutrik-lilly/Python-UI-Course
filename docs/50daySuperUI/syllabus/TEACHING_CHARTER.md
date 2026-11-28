# Teaching Charter v3 - How Every Lesson Is Designed
**28 Nov 2026.** This version replaces the fixed lesson skeleton of v2. Companion files: `LESSON_DESIGN_MAP.md` (the design for all 50 days), `SYLLABUS_00..05` (each day page now opens with its design), `lesson_lint.py` (the checker), `DECISION_PLAYBOOK.md`, and `samples/assignment_pricing_cards/` (a worked, machine-checked assignment).

## 0. What changed, and why
v2 gave every topic the same skeleton: the same headings, the same beats, and a C/W/A table as the structure. That tells you *what is covered*. It does not tell you *how to explain it, in what order, and in what form*, and that is what decides whether you understand. A request's journey across the internet, a CSS layout, a JavaScript closure, Express middleware and React rendering are different kinds of knowledge, so they cannot be taught with one shape.

**v3 rule: the structure of a lesson is derived from the nature of the topic, using a method.** There is no fixed template. What stays fixed is the *method*, the *quality bar*, and the *assignment standard*.

## 1. Your goal (unchanged)
Build and ship web apps, websites and desktop apps that real users use, every quarter, with agents and FastAPI as given. Understanding is proven only by building. Phones are out of scope. You need to be **interview-ready as a by-product of building**, not by memorising lists.

## 2. Eleven principles
1. **Peel the onion.** Start at the outer shell (what it does for you and what you can observe), then go one layer deeper only when the previous layer has a crack you can feel.
2. **Need before answer.** A concept appears *after* the learner has met the problem it solves. Never introduce a term before the pain that motivates it.
3. **The first layer is a working mental model in minutes.** Depth comes later; usefulness comes first.
4. **The topic chooses the shape.** Pick the explanation strategy that fits the kind of knowledge (section 5), not the one that is convenient to write.
5. **Order is a design decision, written down.** Every lesson declares its layer order and why each layer needs the previous one.
6. **Proof inside every layer.** Each layer contains something you can run, trace, see or break. Code never arrives before its question.
7. **Failure is a teacher.** Break things at the layer where the break teaches the most. Name the mistake before the learner makes it.
8. **Judgment travels with knowledge.** Where it is used, why, pros and cons, and **when NOT to use it** appear wherever a tool or technique is introduced (the Apply content), with a full comparison card for the big decisions.
9. **Real scenarios, always.** Hooks and assignments are situations a working engineer meets: a bug report, a client brief, an outage, a review.
10. **Honest evidence.** Every claim is labelled V (I ran it), S (checked against a primary source), or O (you run it).
11. **Simple language, short paragraphs.** Show, do, then explain; prose is the glue, not the lesson.

## 3. Peeling the onion: how a topic is ordered
### 3.1 What a layer is
A **layer** is one step of understanding. Every layer is defined by three things:

| Part | Meaning | Test |
|---|---|---|
| **Question** | The one question this layer answers, in the learner's words | Could the learner have asked it at this point? |
| **Payoff** | What you can now *do* or *explain* that you could not before | Can it be checked in under five minutes? |
| **Cracks** | What this layer cannot yet explain or handle, which creates the next question | Does it make the next layer feel necessary? |

The last layer has no cracks; it ends by **returning to the surface**: a decision (when to use it, when not).

### 3.2 Rules for ordering layers
1. **Need chain.** Layer N+1's question must arise from layer N's cracks. If a layer could be moved anywhere without anyone noticing, the order is wrong.
2. **Observable before internal.** Start with what the learner can see, measure or touch; open the machinery only after.
3. **Concrete before abstract**, unless the abstraction *is* the concrete experience (types, protocols). In that case start with the smallest rule you can break.
4. **One new idea per layer.** If a layer needs two, split it.
5. **Reveal complexity late.** Edge cases, performance and security enter when a crack demands them, not in layer 1.
6. **Each layer ends with a doing.** A prediction checked, a bug fixed, a trace read, a design critiqued.
7. **Three to six layers.** More means the topic should be two lessons.
8. **Items are placed, not listed.** Every C, D, W and A item of the day belongs to exactly one layer. In the syllabus, each checklist row carries its layer tag (`[L#]`) and the rows are listed in **teaching order** (layer by layer), not in tier order. A layer may have no checklist item when it is taught through the lab and assignments; the day page says so.

A layer is typically 10 to 35 minutes of learning plus its proof. A day has three to six layers and ends with assignments.

## 4. The Lesson Design Method (seven steps)
| Step | You decide | Output |
|---|---|---|
| 1 | **The core insight**: the single sentence the learner should own afterwards | `Core insight:` |
| 2 | **The archetype**: what kind of knowledge is this? (section 6) | `Archetype:` |
| 3 | **The spine and the hook**: which explanation move carries the lesson (section 5) and which real scenario opens it | `Spine:`, `Hook:` |
| 4 | **The layer map**: the questions, in need-chain order, with payoff and cracks | `Layers` |
| 5 | **Proof placement**: what is run, traced, seen or broken in each layer, and where the Apply content and decision cards go | inside each layer |
| 6 | **The assignment set and the interview surface**: what an interviewer could probe, and which assignment exercises each atom | `Assignments`, `Coverage map` |
| 7 | **Review the order**: read only the layer questions top to bottom; does it flow? | pass or redesign |

**A worked derivation (an illustration, not a template).** Topic: *CORS*. (1) Core insight: **CORS is the browser protecting a user from a server they did not mean to talk to; it does not protect your server.** (2) Archetype: protocol plus security. (3) Spine: failure-driven; hook: a red console error on a call that works in curl. (4) Layers: *Who blocked what?* (the request reached the server; the browser withheld the response) -> *Why does that rule exist?* (cookies and ambient authority; the threat model) -> *What is the handshake?* (simple vs preflighted requests, the headers) -> *How do I fix it on the server properly?* (allowed origins, credentials, why `*` is refused with credentials) -> *What are the alternatives, and what does CORS not do?* (a proxy or BFF; authorisation is still yours). The same method gives a completely different shape for CSS layout.

## 5. The explanation moves (the spines)
A lesson usually has one primary spine and sometimes a second. Choose by the topic, not by habit.

| Move | Use when | Opening | Trap |
|---|---|---|---|
| **S1 Journey trace** | Something travels through a system (requests, tokens, events) | Follow one concrete item from start to end | Skipping hops that later cause bugs |
| **S2 Reinvent from pain** | A paradigm exists to remove a pain (React, reducers, typed contracts) | Build the naive version, hit the wall, then add the abstraction | Starting with the abstraction's vocabulary |
| **S3 Failure-driven** | The topic is mostly about what goes wrong (CORS, effects, flakiness) | Show the error first | Fixing it before the learner understands it |
| **S4 Case file** | A real brief with requirements and constraints | A stakeholder message | A case so large the concept hides |
| **S5 Predict, run, explain** | Execution models (scope, event loop, narrowing) | A snippet; the learner predicts the output | Telling the answer before the prediction |
| **S6 Constraint playground** | Spatial or visual systems (layout, motion) | A page with one adjustable variable | Changing many variables at once |
| **S7 Compare and decide** | Two or more tools solve the same problem | One scenario, two solutions, trade-offs | Declaring a winner without a scenario |
| **S8 Open the black box** | A thing the learner already uses but does not understand | Take a real artefact apart layer by layer | Opening it before they care |
| **S9 Before and after critique** | Taste, craft, accessibility | Two versions of the same thing | Vague 'looks better' |
| **S10 Pipeline assembly** | Composition (middleware, build steps, streams) | Add one stage at a time and watch the output change | Explaining all the stages first |
| **S11 Incident replay** | Reliability, security, operations | A real postmortem timeline | Blaming a person instead of the system |
| **S12 Teach-back** | Consolidation, or a set of small topics | The learner explains it to a junior | Accepting a vague explanation |

## 6. Topic archetypes
The archetype tells you the *shape of the onion*. A day may blend two.

| ID | Archetype | What it is | Best spines | Shape of the onion | Typical trap | Examples here |
|---|---|---|---|---|---|---|
| A1 | Journey and protocol | Things that travel and are negotiated | S1, S3 | hops in order, then what each hop exposes, then what can go wrong | Memorising the hops | Networking, streaming |
| A2 | Declarative markup and meaning | Describing what a thing *is*, not how it looks | S9, S3 | meaning, then structure, then who consumes it | Treating tags as styling | Semantic HTML |
| A3 | Visual and spatial system | Behaviour you judge by looking | S6, S7, S9 | the one variable you can change, then the rules behind it, then the decision rule | Recipes without a model | CSS, Tailwind, responsive |
| A4 | Execution model and language mechanics | How the machine runs your code | S5, S8 | predict, trace, name the rule, then the edge cases | Rules without traces | Scope, closures, async |
| A5 | Runtime and platform architecture | The environment your code lives in | S8, S11 | processes and boundaries, then communication, then limits and security | A diagram nobody uses | Node, Electron, browser APIs |
| A6 | Paradigm and library mental model | A way of thinking that tools implement | S2, S7 | the pain, the minimal version, the rules, the sharp edges | API tours | React, Vue, Next.js |
| A7 | Pipeline and composition | Stages that combine | S10 | one stage, then order, then failure, then testing | Explaining all stages at once | Express middleware |
| A8 | Type and contract system | Rules that make illegal states impossible | S5, S2 | the smallest rule you can break, then models, then escape hatches | Type gymnastics | TypeScript, OpenAPI, Zod |
| A9 | Tooling, workflow and operations | Getting work done and shipped repeatedly | S4, S11 | a day-in-the-life scenario, then the mechanism, then the failure | Command lists | Git, npm, Docker, packaging |
| A10 | Craft and judgment | Taste, critique and trade-offs | S9, S6 | what a trained eye sees, then the levers, then the checklist | 'It is subjective' | UI craft, motion, architecture |
| A11 | Reliability, security and quality | Keeping it correct and safe | S11, S3 | the incident, the mechanism, the defence, the proof | Fear without mechanism | Security, testing, performance |
| A12 | Integration and product assembly | Joining parts into a product | S4, S1 | requirements, contract, vertical slice, hardening | Building before the contract | Agent UIs, automation, capstone |

## 7. Five contrasting blueprints (illustrations of the method, not templates)
**DNS and the request journey (A1, journey trace).** *Hook:* a teammate says 'the site is down'. Layers: **What happens between Enter and a page?** (the six hops) -> **How do I look at each hop?** (`dig`, `curl -v`, the waterfall) -> **What does each hop tell me when it fails?** (status codes, headers, certificates) -> **Where do proxies and origins change the story?** Proof: a real trace you read yourself.

**Flexbox and Grid (A3, constraint playground).** *Hook:* a page that breaks on a phone. Layers: **Which rule won?** (cascade) -> **How big is anything?** (box model) -> **What happens when I change one Flexbox property?** (a playground with a single control) -> **What if I need rows and columns?** (Grid) -> **Which do I choose?** (decision rule). Proof: you change one value and watch the layout.

**Closures (A4, predict-run-explain).** *Hook:* a loop that prints 3, 3, 3. Layers: **Predict it** -> **Where does a name live?** (scope) -> **What does a function carry with it?** (closure) -> **What is the engine actually doing?** (the stack and the environment) -> **Where does this save you, and where does it leak?** Proof: three predictions you get wrong first.

**Express middleware (A7, pipeline assembly).** *Hook:* add logging to an API without touching the routes. Layers: **One handler** -> **Add a second stage and watch the order** -> **A stage that ends the response** -> **A stage that fails (error middleware)** -> **Testing the pipeline.** Proof: the log output changes as you add each stage.

**React rendering (A6, reinvent from pain).** *Hook:* keep a list on screen in sync by hand. Layers: **The by-hand version and where it breaks** -> **A component as a function of state** -> **What does React redraw and why?** (keys) -> **State that must not be mutated** -> **When to put state elsewhere.** Proof: you feel the bug that React then removes.

## 8. Where proof, code and judgment live
- **Code, traces and visuals sit inside layers**, never as a trailing appendix. A code block must follow the question it answers.
- **Break moments** are placed at the layer where the failure teaches the most.
- **Apply content** (*where it is used, why, pros and cons, when NOT to use it*) appears wherever a tool or technique is introduced, in at least half the layers. The biggest decisions get a full card from `DECISION_PLAYBOOK.md`.
- **Python bridge** notes appear only where a Python analogy genuinely helps (asyncio, Pydantic, FastAPI dependencies, LangGraph state); never as decoration.
- **Examples rotate domains** so no layer reuses one (recipes, tickets, invoices, flashcards, jobs, logs, notes).
- **Every code block** has a file name, a command and the expected output.

## 9. The assignment standard
### 9.1 What the assignments are for
They make you **interview-ready by coverage**. Every topic has an **interview surface**: everything an interviewer could reasonably probe. The assignment set must exercise that surface. You never memorise a list of questions; you meet each probe *as a consequence of solving a problem*, and you finish each assignment able to explain it.

### 9.2 Three levels
| Level | Meaning | Typical time | What it tests |
|---|---|---|---|
| **E (Easy)** | One concept in a guided, realistic situation | 10 min | Can you apply the idea at all? |
| **M (Medium)** | Two or three concepts, edge cases, a trade-off | 20 min | Can you combine them and handle what goes wrong? |
| **H (Hard)** | Open-ended, production-shaped, ambiguous | 40 min or an extended build | Can you design, debug or optimise without a script? |

### 9.3 Scenario rules
Every assignment is a situation, not an exercise: a bug report, a client brief, a failing deploy, a code review, a performance complaint, a migration, a teammate's question. It has a stakeholder, constraints and a definition of done. No `foo` and `bar`.

### 9.4 The interview surface and the coverage map
Each lesson lists its **atoms**: the individually probeable ideas, grouped as:

| Group | Example probes |
|---|---|
| **Mental model** | 'Explain X to a junior.' |
| **Mechanics** | 'What happens when...?' |
| **Edge cases and failure modes** | 'What breaks if...?' |
| **Debugging** | 'Here is the symptom. What do you check first?' |
| **Trade-offs and decisions** | 'When would you not use X? What else could you use?' |
| **Performance and security** | 'What happens at 10,000 items? How could this be abused?' |
| **Tooling and testing** | 'How would you test or observe this?' |

A **coverage map** lists each atom with its tier (core or working) and which assignments exercise it. **Rule: every core atom is covered by at least one assignment, and at least 80% of working atoms are.** Each assignment states which atoms it covers.

### 9.5 Anatomy of an assignment
| Part | Purpose |
|---|---|
| **Scenario** | The realistic situation and stakeholder |
| **Task** | What you must produce |
| **Acceptance** | Observable criteria, checkable by a script where possible |
| **Hints** | Three levels: nudge, direction, near-answer |
| **Reference solution** | Reasoning first, code second, with one alternative approach |
| **Twist** (M and H) | A changed version that proves you can do it **unaided** after seeing the solution |
| **Interviewer follow-ups** (three or more) | The questions an interviewer would naturally ask next, each with an answer sketch that shows reasoning |
| **Covers** | The atom IDs this assignment exercises |
| **Check** | A command that reports pass or fail (V-labelled when I have run it) |

### 9.6 The attempt loop
**Attempt -> hints (only as needed) -> compare with the reference solution -> do the Twist -> explain it aloud in 60 seconds.** Whether you solve it alone or with help, the Twist and the explanation are what make it yours.

### 9.7 Time, honestly
Assignments live **inside the lab block** (60 minutes on weekdays, 120 on weekends), together with the day's build. Every day has a **bank** of five assignments (two E, two M, one H) and a **core pick** that fits the lab:

| Slot | Core pick | Planned minutes | Rest of the lab |
|---|---|---|---|
| Weekday (lab 60) | 1 E + 1 M | 30 | 30 for the build |
| Weekend (lab 120) | 1 E + 1 M + 1 H | 70 | 50 for the build |

The remaining assignments are your **interview bank**, used for spaced practice, for the final days, and after 16 January. Each day page shows its core pick and its bank. **I will not claim you are 'interview-ready' after 50 days; the claim is that the coverage maps make readiness measurable.**

### 9.8 A worked sample (machine-checked)
`samples/assignment_pricing_cards/` holds a full Medium assignment from Day 2, with a checker.

**Scenario.** Marketing says the pricing page looks messy: the three plan cards have different heights, the buttons do not line up, and on phones it scrolls sideways.
**Task.** Write only CSS so that on desktop the three cards sit side by side with equal height and their buttons share a bottom edge, and on a 400 px phone they stack with no sideways scroll, even with a very long word.
**Acceptance.** Eleven checks in `check.py` (layout at two widths, overflow, accessible names).
**Hints.** (1) What decides the height of items in one row? (2) Which layout system lets an item be pushed to the end of its own column? (3) Make the card a column that fills its row and push the button with an auto margin.
**Twist.** The product team adds a fourth plan with a very long title. Nothing may overflow and the layout may not break at 900 px.
**Interviewer follow-ups.** *Why does Grid give equal heights without extra code?* (items stretch by default). *Flexbox or Grid for this, and why?* (rows and columns must align, so Grid for the set, Flexbox inside each card). *What does `margin-top: auto` do in a flex column?* *What if the number of plans is dynamic?* (`auto-fit` and `minmax`). *Why can a long word overflow a flex child?* (the default `min-width: auto`; `overflow-wrap`). *How would you make the CTAs accessible?*
**Covers.** Flexbox vs Grid choice; equal-height rows; pushing an element to the end; responsive without media queries; overflow and long words; accessible names; box sizing.
**Evidence: V.** I ran the checker against a reference solution (all eleven checks pass) and against a deliberately naive inline-block solution (four checks fail, with messages that show why). Run it yourself with `python3 check.py your_file.html`.

### 9.9 Interview rounds
At the end of each phase, mixed assignments from the bank form a **mock round** (timed, no notes, then a review). The plan has no spare slot for them, so they are **optional in the main run** and are the first thing to do after 16 January. This is a limit you should know about.

## 10. Evidence, sourcing and validation
**Evidence labels:** V (executed by me), S (checked against a primary source), O (you run it). **I can run:** HTML, CSS, JavaScript and the DOM in real Chromium, Node core, the TypeScript compiler and the Python standard library. **I cannot run:** React, Vite, Tailwind, Next.js, Express, Electron, Vue, FastAPI and LangGraph (public package registries are prohibited by your organisation), so those lessons ship a `check/` command you run (O).
**Sources:** Tier 1 (official docs, specifications, release notes, source code) for every API fact, fetched on the day with version and date; Tier 2 (maintainer posts) for reasons; Tier 3 (teaching sites) for explanations only; Tier 4 (forums) only after I reproduce the problem.
**Gates before a lesson reaches you:** G1 facts traced to sources; G2 every V claim executed; **G3 the linter passes (`lesson_lint.py`)**; G4 an independent cold read; G5 every syllabus item placed in a layer and every core atom covered; **G6 the layer order reviewed by reading the layer questions alone**; G7 your dry run. The builder and validator are both me, so G2, G3 and G7 carry the weight.

## 11. How lessons are produced
1. The day's design (hook, layers, assignments, interview surface) already exists in `LESSON_DESIGN_MAP.md` and at the top of each syllabus day page. You can challenge it before I write.
2. I research, then write the lesson **in layer order**, placing every syllabus item in a layer.
3. I write the assignment bank, the solutions, the twists, the follow-ups and the checks.
4. Lint, independent read, V-execution, then delivery as a folder: lesson, assignments, solutions, starter files, `check/`, verification notes.
5. You run the checks and tell me what broke. I fix it before Day N+1. I never write ahead of you.

## 12. What the linter enforces, and what it cannot
**Enforced by `lesson_lint.py` (v3):** a blueprint (archetype, spine, core insight, hook, layer map); three to six layers each with a Question, a Payoff and (except the last) Cracks; Apply content in at least half the layers; an assignment bank with at least two E, two M and one H, each with scenario, task, acceptance, three hints, three or more interviewer follow-ups and covered atoms (and a twist for M and H); a coverage map where every core atom is covered and 80% of working atoms; pinned versions, sources and an evidence ledger; no TODOs; short paragraphs and a ceiling on prose.
**Not enforceable by a tool:** whether the order truly flows, whether the hook is good, whether an explanation is clear. That is gate G6 and your reading.

## 13. Approval checklist
- [ ] The method (sections 3 to 5) matches how you want topics explained
- [ ] The twelve archetypes and spines are the right toolbox, or tell me what is missing
- [ ] The assignment standard (section 9), including the honest time model, is what you want
- [ ] The 50-day design in `LESSON_DESIGN_MAP.md` is the right plan for each day, or tell me which days to redesign
