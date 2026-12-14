# Teaching Charter - How Every Lesson Is Designed (method v3, with reader rules, effort rules and templates added 29 and 30 Nov 2026)
**28 Nov 2026.** The method (v3) replaced the fixed lesson skeleton of v2. Sections 0A and 0B and Appendix A were added on 29 and 30 Nov 2026 and take priority over everything below them. Companion files: `LESSON_DESIGN_MAP.md` (the design for all 50 days), `SYLLABUS_00..05` (each day page now opens with its design), `lesson_lint.py` (the checker), `DECISION_PLAYBOOK.md`, and Day 2's `EXERCISES.md` and `SOLUTIONS.md` (a worked assignment whose answers were checked in a real browser). `INDEX.md` in this folder lists where every file lives.

## 0A. The reader rules (added 29 Nov 2026; these come first and override everything below)

**Why this section exists.** Day 1 was rejected twice by its reader. The failures were measured, not just felt: of 38 acronyms used, **31 were never expanded**; there were about **7 example phrases in 8,000 words** (none at all in two parts); the running story was mentioned **3 times** after the introduction and **no part connected to the next**. Separately, my own design words (archetype, spine, hook, cracks, payoff) leaked into the lesson, because section 4 below told the lesson to carry them. The rules below fix each cause. `lesson_lint.py` (v5) checks them automatically, and a lesson that fails it is not delivered.

**R1. Plain English. The author's design vocabulary never appears in the learner's files.** The words *archetype, spine, hook, blueprint, layer map, cracks, payoff, core insight, coverage map, interview surface, evidence labels (V, S, O)* and phrases like 'I ran it' are the author's tools. They live in `DESIGN_NOTES.md` and `VERIFICATION.md`, never in `LESSON.md`, `EXERCISES.md` or `SOLUTIONS.md`. When an idea matters to the learner, say it in plain words ('What we know now', 'Next question').

**R2. Every term is defined where it first appears, with its full form.**
- The **first** time any acronym or technical term appears, write the full form, what it means in plain words, and an everyday comparison, in that sentence or the next.
  *Example:* 'DNS (Domain Name System) is the internet's phone book: it turns a name like `corner-cup.example.com` into the number a computer connects to.'
- This includes headings, tables and the opening summary. A diagram that uses a term needs a one-line key under it.
- Plurals and variants count (APIs, CAs).
- Every lesson ends with a **Glossary** (`# Glossary`): every term it introduced, as `**TERM** (Full Form): one-line meaning. First met in 1.2.` The course-wide `GLOSSARY.md` collects them; a term met on an earlier day is still expanded once in each new lesson.
- `EXERCISES.md` and `SOLUTIONS.md` may use terms the same day's lesson defined, but each must say so at the top and point to the lesson's Glossary.
- **Real output beats imagined output.** When the learner pastes their own output (as in `cc-course/d1/refs/mywork.md`), compare it with the lesson. Where the learner's machine prints something different (for example a Mac's `LibreSSL` message versus Linux's `OpenSSL`), put the learner's real output into the lesson and say that the wording differs while the exit code or the step stays the same.

**R3. Every concept gets a real-life scenario, not only a definition.** Each numbered concept section has an `**In real life:**` paragraph: a concrete situation with who, what and, where possible, a number, showing **what goes wrong without this idea**. Draw examples from the learner's world: a FastAPI service behind nginx, a React dev server calling an API, a Docker port mapping, a company intranet, a shop checkout. Two to four sentences each. A bullet saying 'where you will meet it' is not an example.

**R4. One story runs through the whole day.** One scenario, one site, named people, introduced on the first screen (`**Characters:**` line), and used by every part.
- Every Part opens with **`**Where we are:**`** (one to three sentences: what the story has found so far).
- Every Part closes with **`**What we know now:**`** and **`**Next question:**`** (what we still cannot explain, which is exactly what the next part answers). The last Part closes with **`**The whole story:**`** instead.
- The story's people and site appear inside each part's examples.
- **The test:** read only the openers and closers of the parts; they must tell the whole story on their own.

**R5. A picture for every flow or structure.** Every journey, handshake, chain, tree or comparison has a plain-text diagram (it must render in any editor). Every Part has at least one.

**R6. Everything the lesson tells you to run exists, and nothing shown as real output is invented.** Any file the lesson names is printed in full in the lesson (or delivered in the learner's folder). No install steps unless the syllabus requires them and the company package rules allow them. Code is checked in proportion to its risk (section 0B): simple code is checked by reading it, and only vital or complex code is run. Output shown as real must be real (captured from a run, or pasted by the learner). If a command was not run, do not show an output for it; describe in words what the learner should expect to see.

**R7. Short and plain.** Sentences average 22 words or fewer; paragraphs are at most four sentences. Explain with an example **before** a table. Tables are for looking things up, not for first explanations.

**R8. Checked before delivery.** The lesson checker (`tools/lesson_lint.py`; the command is in `INDEX.md`, section "Commands") must pass, and the author re-reads the openers and closers as a story. The learner's feedback after each day is the final test, and any new class of complaint becomes a new rule here.

**R9. Every concept section is complete (added after the Day 2 review).** Each numbered section has the parts of template A1: a definition with an everyday comparison, an 'In real life' example, a hands-on 'Try it' the learner can do on files they have, a 'Watch out', 'Where it is used', an 'Interview angle', and at least one code example or diagram. 'When not to use it' is added for every core topic. The linter enforces this, because the first Day 2 draft passed the linter with one snippet per topic and only four hands-on steps in seventeen sections.

**R10. Foundations come first.** A day that introduces a new language or tool begins with a Part that teaches what it is, how it connects to what the learner already knows, the basic vocabulary, a catalogue of the main properties or commands, how mistakes behave, and one complete example built step by step with before and after. For CSS that meant: HTML elements, attributes, `div` and `span`, block and inline, `class` and `id`; what CSS is and how a selector connects it to the tree; a property catalogue; and a first styled page. Never assume the previous day covered it: check the previous lesson's text, not the syllabus's intentions.

**R11. Every number printed in a lesson was measured on the files the learner has.** If a Try it quotes a width or a count, it was measured on the learner's own starter files, at the sizes named. Numbers that depend on the learner's font or machine are not printed; say what to look for instead. Starter files named in the lesson exist in the learner's folder.

**R12. Every day is a step on one product (the north star).** The course builds one platform, the Corner Cup Platform, described in `NORTH_STAR.md` and mapped day by day in `PROJECT_SPINE.md`. Before writing a day: read both files and `PLATFORM_LEDGER.md`, and read the previous day's finished work. Every lesson ends with a section called 'Where this fits in the Corner Cup platform' that says what the platform can do now that it could not do yesterday, and a line is added to the ledger. The day's lab is the increment: only its scenario changes to fit the product, never the skill taught. If a lab genuinely cannot fit, say so in the spine instead of forcing it. Assignments for E, M and H exercises stay as sandbox files but each says where it lands in the platform. **The increment never exceeds that day's time guard** (`NORTH_STAR_APPENDIX_TIME_AND_CONCURRENCY.md`, section 1): on a day with a guard of zero nothing is added, and if a day runs late the platform step is dropped and the lab is kept.

**R13. The mentor edition (added 10 Dec 2026).** From Week 1 (14 Dec 2026) every lesson is taught and written under `BOOTCAMP_V2_MENTOR_EDITION.md` and `method/RUNBOOK.md`: (1) the lesson follows the session loop (recall, predict, model, build, break it, explain back), and the mentor reviews the learner's real code every session; (2) every exercise has a complete, checked solution in `SOLUTIONS.md`, reached only through the **solution gate** (RUNBOOK section 4), and the mentor never writes the learner's course code; (3) each week's **mix-and-match drill** (`method/STACK_ATLAS.md`) is part of the lesson set; (4) the **Python bridge** appears wherever a concept has a Python counterpart; (5) each lesson adds new questions to `method/RECALL_BANK.md`; (6) **dates come from `WEEKS.md`**, not from the day files' headers. Rules R1 to R12 still apply in full.

**R14. The week design pack comes first (added 11 Dec 2026).** No `LESSON.md`, `EXERCISES.md`, `SOLUTIONS.md` or `REVISION_QA.md` is written for a day until its week's design pack (`days/WEEK_NN_DESIGN.md`, from `method/WEEK_DESIGN_TEMPLATE.md`) exists, passes `tools/week_check.py`, and carries the learner's approval line. The pack surveys at least six real products of different kinds (inspected, not guessed; invalid measurements stated), gives every component and concept exactly one home (a day of the week, or a named later day with a reason), designs each day (examples, explanation angles, exercises, assignment, theory questions, interview questions, the mix-and-match drill), maps every syllabus item of the week, and checks the time against each day's real slack. A day is done only when `lesson_lint.py`, the browser checks and `week_check.py` all pass. Day 2 was built before this rule and was audited against the Week 1 pack (which added exercise C1).

**R15. Code always goes in a fenced block with its language (added 11 Dec 2026, at the learner's request).** In every markdown file the course produces (lessons, exercises, solutions, assignments, design packs, notes), any code or command the learner might type or paste (HTML, CSS, JavaScript, TypeScript, Python, shell commands, configuration) is written in a fenced block with a language tag (`css`, `html`, `js`, `ts`, `tsx`, `python`, `bash`, `json` ...), so it copies cleanly and is highlighted. Diagrams use the `text` tag. Free text is for explanation only: inline code is allowed only for a single name inside a sentence (a property such as `gap`, a selector such as `.card`, a file such as `style.css`), never for a whole rule, declarations, an element with attributes, or a command. Code in a table cell is moved into a block below the table. **Exercise specifications describe the elements in words** ("an `article` with the class `special`"), so the block does not hand over the answer. Checked by `tools/lesson_lint.py` (rule R10 for a lesson; `--format-only` for any other markdown file).

**R16. Every day ends with a revision document, `REVISION_QA.md` (added 11 Dec 2026, at the learner's request).** One document per day, delivered with the lesson, for revision, memorisation and interview preparation. It has ten sections, always in this order: **1 Definitions, 2 Short questions, 3 Conceptual questions** (why things work), **4 Long questions** (a few paragraphs, explained as to a colleague), **5 Application questions** (a real situation, with the code), **6 Predict the result** (code shown, result asked), **7 Debugging questions**, **8 Interview questions** (model answers with the trade-off), **9 Compare and choose**, **10 Memorise this** (one screen of facts). Every question has a **full answer behind a click-to-reveal block** (`<details>`), so the learner answers from memory before reading it. **Only facts already verified for the day** (measured, computed, or from the official docs the lesson cites) may appear: a wrong fact memorised is worse than one never learned. Code follows R15. Missed questions go into `method/RECALL_BANK.md`. `tools/week_check.py` fails a built day without it, with a missing section, or with an answer block missing or unclosed.

**R17. Depth goes where the topic needs it; no shortcuts (added 11 Dec 2026, at the learner's request).** Before any day is built, its week design pack gives the day a **depth plan**: which sections are **heavy** (they get many more examples, more theory, more problem solving, more scenarios and applications) and which are **light** (recognise it, know where it is used, move on). The weighting follows what a full-stack developer actually uses: a topic the learner will use on both the front end and the back end, or every day in his target stack, is heavy; a topic seen rarely is light. A topic is also heavy when it causes real bugs often, is asked in interviews often, or is genuinely hard. The syllabus tiers (core, working, aware) are the starting point, not the whole answer: the plan says, for each section, heavy or light and why. (The learner's illustration: JavaScript is learned properly, with the weight on what both the browser and Node use; TypeScript gets many more scenarios and applications; React and Express are weighted the same way. This is a principle, not a fixed table: the real weighting is decided for each day from the research, and written down.) Four commitments follow:
1. **No shortcuts on a heavy section.** The author does not trim examples, exercises or explanation to save writing time, length or tokens. Research is done in full for every day (section 0B, B5: official docs, several good articles, open-source projects, real incidents), online, before writing, with the sources cited. A heavy section also gets more interview questions and more questions in `REVISION_QA.md` (R16).
2. **Depth is never dense prose.** Easy English and short sentences (R7) still hold: depth means more examples, problems, scenarios and explanation, not longer sentences.
3. **Light stays light, on purpose.** Spreading effort evenly is what produces thin coverage of the topics that matter.
4. **When depth and the calendar collide on a heavy topic, depth wins and the calendar moves.** The week pack's time check shows the extra hours, and the learner sees the cost before approving. Light items are cut first (working and aware items), never the heavy ones.
`tools/week_check.py` fails a week design pack whose day designs lack a "Depth plan" line.

**R18. Every section starts with the problem and ends with questions and full answers; every section is reviewed (added 11 Dec 2026, at the learner's request).** Each numbered section of a lesson follows this order:
1. **The problem:** what goes wrong, or what we cannot do, without this idea; concrete, from the story or a real product.
2. **Objective:** what the learner can do at the end of the section.
3. **How we solve it:** the idea in a few sentences.
4. **How it works:** the theory underneath, step by step, with a diagram; why it was designed that way; the alternatives.
5. **Examples:** worked examples with code, from real products (the learner's AgentDesk and Apopax code, the week's surveyed sites, Corner Cup). A heavy section (R17) has at least three, a light one at least one.
6. **In real life**, **Try it** (hands-on, on the learner's files), **Watch out** (the classic mistakes), **When not to use it**, **From Python** (where a counterpart exists), **Where it is used**, **Interview angle**.
7. **Check your understanding:** conceptual, important and interview questions, each with a **full answer** behind a click-to-reveal block. At least five for a heavy section, three for a light one. Only verified facts (R16's standard).

**After writing each section, the author reviews it honestly** and records the review in `design_notes/DAY_NN_SECTION_REVIEW.md`: is the problem real and stated first; is every step of the theory there (how, why it was designed so, the alternatives, when not); are there enough examples for its weight; is every fact measured, computed or cited; **which shortcuts were found and fixed**; **what could still be explained better**; **which examples should be added**. A section is not done until its review is written. `tools/lesson_lint.py` (v7) checks the structure of every section; the review and the learner's feedback judge the quality. **Status, 13 Dec 2026:** v7 is not built yet (the linter in `tools/` is v6), so until it is, the written review is the structural check. Day 2 was retrofitted with "The problem:" and answered questions; that retrofit is superseded by R19.

**R19. The textbook standard: topic first, complete coverage, content decides the calendar (added 13 Dec 2026, after the learner's review found the course shallow).** *Root cause it fixes:* the plan was designed time-first ("core item 9 min" in the master plan; a 15-minute explanation slot in each session) and checked on form only (sections present, parts present), so nothing ever asked whether a topic was complete; Flexbox received 374 words while MDN gives it eight full guides. The rules from now on:
1. **Every topic gets a topic map before any writing** (`method/TOPIC_MAP_TEMPLATE.md`, saved as `cc-course/dN/design_notes/topics/<topic>_MAP.md`, author-only): the complete list of its subtopics, built from at least three authoritative sources (the specification or official documentation first, the official guide set, then respected in-depth guides and courses), plus the practical knowledge from real products and real incidents those sources miss. Every source is cited.
2. **Every subtopic in the map is covered in the lesson** with: a plain explanation of how it works and why; a minimal example; an applied example from a real product or Corner Cup; its pitfalls; and answered questions. **A topic is done only when 100% of its map is covered**, checked by `tools/topic_check.py`.
3. **The lesson is a textbook chapter, not a session script.** `LESSON.md` is as long as the topic needs and is read at the learner's own pace; the weekday hour is for practice and discussion of chapters already read. No word or time limit applies to an explanation; easy English and short sentences (R7) still do.
4. **Content decides the calendar.** The time a day needs is estimated from its topic maps, and `WEEKS.md` is recomputed from them, week by week. The "minutes per item" model in the master plan is retired. The learner accepted a longer course (about 100 days of content).
5. **One topic at a time.** A day is never written in one pass: research notes, topic map, draft, coverage check against the map, comparison with the best source on the topic (does the chapter cover everything that source covers, plus what practice adds?), section review (R18), then the next topic.
6. **Checks measure coverage, not only form.** `topic_check.py` fails a lesson when any subtopic of its map has no section, no example or no answered question; the form checks (`lesson_lint.py`) still apply.

## 0B. Where the effort goes (added 29 Nov 2026: quality of the material first, testing second)

**Why this section exists.** On Day 1 the author spent a large share of the time building test harnesses, a practice lab and validators for code that was simple enough to check by reading, and a smaller share on research, examples and applications. The learner's value comes from the material, not from how much of it was machine-tested. So the effort is now spent deliberately.

**B1. The split.** Aim for roughly **70% on research and the material itself** (research, explanations, definitions, real examples, applications, exercises, solutions), **20% on reviewing the writing against the reader rules** (section 0A) and re-reading it as the learner would, and **no more than 10% on running code**.

**B2. Run code only when it is vital or complex.** Run it when:
- it is on the learner's critical path **and** is not trivial (roughly more than 30 lines, or anything with networking, concurrency, security, cryptography, build tooling, databases or a browser behaving in a way the author is not sure of);
- a claim in the lesson depends on real behaviour the author cannot be confident about from reading or knowledge;
- the output will be shown as real, so it has to be captured (see R6);
- it could be destructive or unsafe.

**B3. Check everything else by reading.** One-line commands, standard commands the author knows well, short HTML, CSS or JavaScript snippets, ordinary library calls and configuration files are checked by reading them carefully: right flags, right paths, right order, no typos, matches what the text says. Do not build a lab, a mock server, a test harness or a validator for material like this. When in doubt on a small snippet, a quick one-off run is fine; building infrastructure around it is not.

**B4. Honest labelling still applies.** Not running something is allowed; presenting it as if it had been run is not. Unrun code is shown without invented output, and anything unverified is said plainly.

**B5. Research is the main activity, and it is recorded.** Before writing a day, the author researches widely and writes a `RESEARCH_NOTES.md` (author-only, kept beside `DESIGN_NOTES.md`):
1. **Primary sources first:** official docs, specifications and release notes, fetched on the day, with version and date.
2. **At least three good articles or write-ups** from credible engineering blogs, documentation sites, conference talks and well-regarded articles (including Medium or dev.to when the author is credible), used for explanations, analogies and common mistakes. They are Tier 3: never the only source for a fact.
3. **At least two real open-source projects or repositories** that use the topic in practice, studied to see how professionals actually apply it. Note the project, the file and what it shows. Summarise or write fresh code in the lesson's own style; copy no code beyond what its licence allows, and use no company code.
4. **Real incidents or post-mortems** (public ones) that show the topic failing in the real world, used to build the story and the 'In real life' examples.
5. **What was taken, what was rejected, and why**, per source. Note any disagreement between sources.

**B6. Curate, arrange, templatize.** The research is not pasted in. It is curated (keep what is true, useful and clear), arranged (put it in the order that tells the story), and templatized: every concept section, exercise and example follows the templates in Appendix A, so quality is consistent from day to day. Reusable good examples go into the course's example bank (`EXAMPLE_BANK.md`) so later days can build on them.

**B7. The applied part gets the most care.** For every concept the lesson answers: where is this used in real systems (name real products, frameworks or projects where possible), why was it designed this way, what breaks without it, what a professional does differently from a beginner, and what an interviewer might ask. Exercises are realistic situations, not drills (see section 9).

**B8. Free the time on purpose.** Time saved by not testing small code is **spent on** more research, more and better examples, more realistic exercises and solutions, and a deeper applied section, not on more checking.

**B9. Re-read the live file before editing it.** A file on the learner's drive can change while the author works (another session, the learner, a sync). Before any edit batch, copy the file again and compare it with the last copy. During Day 2 the lesson grew from 11,402 to 19,817 words under the author, and the edits that followed created duplicates in 14 sections that had to be merged by hand. Edit from the current text, never from a remembered one.

**B10. Reading drills against real code (optional, added 8 Dec 2026).** The bootcamp's work target is to build an AgentDesk-class console without a coding assistant (`platform/AGENTDESK_TARGET_AND_GAPS.md`). After a day teaches a technique that the learner's real codebase uses (for example the identity middleware on Day 21, routing on Day 26, the data table on Day 27, the screen patterns on Day 31), the lesson may end with a **reading drill**: open the matching file in the real project **on the learner's own machine**, read it, and explain in the journal what each part does and why. Three limits: **read, never copy** (the bootcamp code is always written from scratch); **the company code never leaves the machine** (it is not pasted into a lesson, a chat or any outside service); and the drill comes out of the day's guard, so it is skipped on a day with no guard. If company rules do not allow even local reading for training, skip every drill; nothing else depends on them.

## 0C. What changed, and why (v2 to v3)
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

**Where these notes go (rule R1).** The 'Output' column is the author's design record. It is written to `DESIGN_NOTES.md`, which the learner does not read. In the learner's lesson, the same ideas appear as the running story, plain part titles, and the '**Where we are** / **What we know now** / **Next question**' links of rule R4. The word 'Cracks' means 'what we still cannot explain', and it appears to the learner only as the **Next question**.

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

### 9.8 A worked sample (illustrative)
The live example is Day 2's exercise M1 (equal-height menu cards with aligned buttons), with its solution, in `cc-course/d2/EXERCISES.md` and `SOLUTIONS.md`. The standalone sample below (`samples/assignment_pricing_cards/` with a `check.py`) is **no longer in the project**; it is kept only to show the anatomy of an assignment.

**Scenario.** Marketing says the pricing page looks messy: the three plan cards have different heights, the buttons do not line up, and on phones it scrolls sideways.
**Task.** Write only CSS so that on desktop the three cards sit side by side with equal height and their buttons share a bottom edge, and on a 400 px phone they stack with no sideways scroll, even with a very long word.
**Acceptance.** Eleven checks in `check.py` (layout at two widths, overflow, accessible names).
**Hints.** (1) What decides the height of items in one row? (2) Which layout system lets an item be pushed to the end of its own column? (3) Make the card a column that fills its row and push the button with an auto margin.
**Twist.** The product team adds a fourth plan with a very long title. Nothing may overflow and the layout may not break at 900 px.
**Interviewer follow-ups.** *Why does Grid give equal heights without extra code?* (items stretch by default). *Flexbox or Grid for this, and why?* (rows and columns must align, so Grid for the set, Flexbox inside each card). *What does `margin-top: auto` do in a flex column?* *What if the number of plans is dynamic?* (`auto-fit` and `minmax`). *Why can a long word overflow a flex child?* (the default `min-width: auto`; `overflow-wrap`). *How would you make the CTAs accessible?*
**Covers.** Flexbox vs Grid choice; equal-height rows; pushing an element to the end; responsive without media queries; overflow and long words; accessible names; box sizing.
**Evidence: V.** I ran the checker against a reference solution (all eleven checks pass) and against a deliberately naive inline-block solution (four checks fail, with messages that show why). (The checker is not in the project.)

### 9.9 Interview rounds
At the end of each phase, mixed assignments from the bank form a **mock round** (timed, no notes, then a review). The plan has no spare slot for them, so they are **optional in the main run** and are the first thing to do after 16 January. This is a limit you should know about.

## 10. Evidence, sourcing and validation
**Evidence labels:** V (executed by me), S (checked against a primary source), O (you run it). **I can run:** HTML, CSS, JavaScript and the DOM in real Chromium, Node core, the TypeScript compiler and the Python standard library. **I cannot run:** React, Vite, Tailwind, Next.js, Express, Electron, Vue, FastAPI and LangGraph (public package registries are prohibited by your organisation), so those lessons ship a `check/` command you run (O).
**Sources:** Tier 1 (official docs, specifications, release notes, source code) for every API fact, fetched on the day with version and date; Tier 2 (maintainer posts) for reasons; Tier 3 (teaching sites) for explanations only; Tier 4 (forums) only after I reproduce the problem.
**Gates before a lesson reaches you:** G1 facts traced to sources; G2 every output shown as real was captured or pasted by the learner, and vital or complex code was run (section 0B; simple code is checked by reading); **G3 the linter passes (`lesson_lint.py`)**; G4 an independent cold read; G5 every syllabus item placed in a layer and every core atom covered; **G6 the layer order reviewed by reading the layer questions alone**; G7 your dry run; **G8 `RESEARCH_NOTES.md` exists and meets section 0B, B5**. The builder and validator are both me, so G3, G7 and G8 carry the weight.

## 11. How lessons are produced
1. The author reads the day's syllabus block, this Charter (especially section 0A) and the design map, and writes `DESIGN_NOTES.md` (the design record, never shown to the learner).
2. The author picks **one story** for the day and decides which part of it each topic advances.
3. The author does the research (section 0B, B5: official docs, at least three good articles, at least two open-source projects, real incidents), records it in `RESEARCH_NOTES.md`, then writes `LESSON.md` as the story, with every term defined at first use, a real-life example in every concept section, a diagram in every part and a glossary at the end. Then `EXERCISES.md` and `SOLUTIONS.md`.
4. Code is checked in proportion to its risk (section 0B): read the simple code, run only the vital or complex code. The lesson checker must pass (the command is in `INDEX.md`, section "Commands"). The author re-reads the openers and closers as a story.
5. Delivery goes straight into the learner's folder, with nothing the learner cannot run. **Where files live (the learner's rule, 13 Dec 2026): the learner reads four files per day, no more:** `LESSON.md` (the textbook chapter), `EXERCISES.md` (the exercises, with the day's project at the end), `SOLUTIONS.md` and `REVISION_QA.md`, all in `cc-course/dN/`, plus `start/`, the code he types into. Everything the author needs to produce them (research notes, topic maps, plans, section reviews) goes in `cc-course/dN/design_notes/` and is never part of the learner's reading. (Day 1's notes were moved to `cc-course/d1/refs/`.)
6. The learner reads and reports. Each new kind of complaint becomes a new rule in section 0A, and the linter is extended to check it. The author never writes ahead of the learner.

## 12. What the linter enforces, and what it cannot
**Since 30 Nov 2026 `lesson_lint.py` is version 5. It checks the reader rules (section 0A) and, since v5, the template parts of every concept section (R9): R1 no design words; R2 every term expanded at first use and listed in the Glossary; R3 a real-life example in every concept section; R4 the story (characters, 'Where we are', 'What we know now', 'Next question', 'The whole story'); R5 a diagram in every part; R6 nothing to install and every named .py file printed in full; R7 short sentences; R9 a hands-on step, 'Watch out', 'Where it is used', 'Interview angle' and a code example or diagram in every concept section.** The old version-3 rules about blueprints, layers and coverage maps checked the author's design record, not what a learner needs; that linter is kept as `_archive/lesson_lint_v3_archived.py` and is no longer used on lessons. The paragraph below describes version 3 and is kept for the design record only.

**Enforced by `lesson_lint.py` (v3, archived):** a blueprint (archetype, spine, core insight, hook, layer map); three to six layers each with a Question, a Payoff and (except the last) Cracks; Apply content in at least half the layers; an assignment bank with at least two E, two M and one H, each with scenario, task, acceptance, three hints, three or more interviewer follow-ups and covered atoms (and a twist for M and H); a coverage map where every core atom is covered and 80% of working atoms; pinned versions, sources and an evidence ledger; no TODOs; short paragraphs and a ceiling on prose.
**Not enforceable by a tool:** whether the order truly flows, whether the hook is good, whether an explanation is clear. That is gate G6 and your reading.

## 13. Approval checklist
- [ ] **The reader rules (section 0A) cover what you need from a lesson**, or tell me which rule is missing
- [ ] The method (sections 3 to 5) matches how you want topics explained
- [ ] The twelve archetypes and spines are the right toolbox, or tell me what is missing
- [ ] The assignment standard (section 9), including the honest time model, is what you want
- [ ] The 50-day design in `LESSON_DESIGN_MAP.md` is the right plan for each day, or tell me which days to redesign

## Appendix A. Reusable templates (section 0B, B6)
Use these so every day has the same quality. They are shapes to fill with researched content, not text to copy.

### A1. A concept section
```
## N.M Plain title (Full Form, if it is a term)
What it is in 1 to 3 short sentences, with an everyday comparison.
[diagram, if it is a flow or a structure, with a one-line key under it]
**In real life:** who, what, a number; what goes wrong without this idea. Use the day's story and the learner's world.
**Try it.** the command or snippet, and in words what to expect (show output only if it is real).
**Watch out:** the classic mistake, named before the learner makes it.
**Where it is used:** named real systems, frameworks or projects.  **Trade-off:** ...  **When not to use it:** ...
**Interview angle:** one question an interviewer asks, and a one-line way to think about it.
```

### A2. An exercise (a realistic situation, not a drill)
```
## E1 - Short plain title (time)
The situation: who, what is wrong, the constraint, the deadline.
What to do: numbered steps.
How you know you are right: things the learner can observe, not 'it works'.
Hints: three, one at a time, each gives a little more.
Questions an interviewer might ask next: at least three.
Extra challenge: one harder twist.
--- in SOLUTIONS.md ---
How to think -> the answer -> one different way to do it -> answers to the interview questions -> common wrong answers.
```

### A3. The day's story
```
Characters: three or four named people with a role each.
The trigger: one concrete event on the first screen (a message, an alert, a complaint).
The mystery thread: planted early, parked in the middle, solved in the last part.
Each part: advances one beat of the story and ends by handing the next question to the next part.
```

### A4. A part
```
# Part N - Plain title
**Where we are:** 1 to 3 sentences.
## N.1 ... (concept sections from A1)
**What we know now:** what the story found.
**Next question:** what we cannot explain yet, which the next part answers.
```

### A5. `RESEARCH_NOTES.md` (author only)
```
Day N research notes - date
Primary sources:      source | version/date | what it settles
Articles (3 or more): title | author | URL | what I took | what I rejected and why
Open-source projects (2 or more): repo | file | what it shows | licence note
Real incidents:       what happened | source | how it became an example
Disagreements between sources and how I resolved them
Candidate real-life examples, and candidate interview questions
```

### A6. An entry in `EXAMPLE_BANK.md`
```
Concept | scenario in one or two sentences | the learner's-world setting | the numbers | what breaks without it | days it was used
```