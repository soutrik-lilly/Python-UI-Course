# Runbook: how the bootcamp actually runs

The design is `BOOTCAMP_V2_MENTOR_EDITION.md`; the calendar is `WEEKS.md`; this file is the **process**, step by step, for both the learner and the mentor. If something here and a lesson disagree, this file wins for *how*; the day file wins for *what*.

## 0. Before a week starts: the week design pack (Charter R14)
Done by the mentor **before any day of the week is written**, and approved by the learner.
1. **Survey** at least six real products of different kinds (the template's fixed slots), inspected in Chromium where the network allows, with screenshots; state plainly which measurements are invalid.
2. **Inventory** every component and concept found; give each exactly one home (a day of this week, or "later: Day NN" with a reason).
3. **Design each day, starting with its depth plan** (Charter R17): mark every section heavy or light, and why (daily use on the front end and the back end, frequent bugs, frequent interview topic, genuine difficulty). Then the examples, explanation angles, exercises, assignment, theory questions, interview questions and the mix-and-match drill, with heavy sections getting many more of each. Full online research for every day, no shortcuts, no trimming to save time or length.
4. **Map every syllabus item** of the week, and **check the time** against each day's real slack. If it does not fit, move or shorten **light** targets only; a heavy section is never shrunk: the extra time is shown in the pack and the calendar moves (`WEEKS.md`), with the learner's approval.
5. Run the week checker until it passes (the command is in `INDEX.md`, section "Commands"; before approval it runs with `--allow-unapproved`).
6. **The learner approves** by writing `Approved: <name>, <date>` in section G. Then the checker runs without `--allow-unapproved`, and the days are built.
7. **After each day is built:** `lesson_lint.py`, the browser checks, and `week_check.py` again (it confirms that every promised exercise exists). **At the week's end:** a short retrospective in the pack (what was missing), carried into the next pack.

## 1. Roles
- **The learner** types every line of course code, attempts every exercise before seeing its solution, and says exactly where he is lost.
- **The mentor (Claude)** teaches, gives examples, writes the assignments and the solutions, asks questions, reviews the learner's code, and says plainly when something is wrong or not yet learned. **The mentor does not write the learner's course code**, and does not soften a weak answer to be kind.

## 2. Where everything lives
| What | Where |
|---|---|
| **What the learner reads each day: four files, no more** | `cc-course/dN/LESSON.md` (the textbook chapter), `EXERCISES.md` (the exercises and, at the end, the project), `SOLUTIONS.md` (behind the gate), `REVISION_QA.md` (the revision questions with answers). Plus `start/`, the code he types into |
| The mentor's working files (research notes, topic maps, plans, section reviews) | `cc-course/dN/design_notes/`: author-only, never part of the learner's reading |
| The day's solutions | `cc-course/dN/SOLUTIONS.md`, **opened only through the gate (section 4)** |
| The day's revision questions and answers | `cc-course/dN/REVISION_QA.md` (Charter R16): every question type, answers behind click-to-reveal blocks |
| The mentor's design notes for a day | `cc-course/dN/design_notes/` |
| Your journal (one file per week) | `cc-course/journal/WEEK_NN.md`: session notes, decision records, the gate result |
| The skills ledger | `syllabus/method/SKILLS_LEDGER.md` |
| The recall bank | `syllabus/method/RECALL_BANK.md` |
| Your projects | Corner Cup in `cc-course/`; the console and Apopax-lite in their own folders, each its own Git repository |

## 3. The weekday hour (Monday to Friday)
**Changed 13 Dec 2026 (Charter R19):** the explanation no longer has to fit in this hour. The day's `LESSON.md` is a complete textbook chapter, **read beforehand at the learner's own pace, for as long as it takes**; the hour below is for practice and discussion of what was read. The 15-minute "model" slot is now a check that the reading was understood, not the only explanation.

| Minutes | Step | The learner | The mentor |
|---|---|---|---|
| 0 to 5 | **Recall** | answers 3 to 5 recall-bank questions, no notes | asks them; marks each right, partly, wrong; due-date for the next review |
| 5 to 10 | **Predict** | writes what he thinks will happen | gives the situation |
| 10 to 25 | **The model** | explains back what he read in the chapter, asks about whatever was unclear | fills the gaps the explain-back shows; adds an example or a deeper explanation where needed; the Python bridge where it helps |
| 25 to 50 | **Build** | types the task from scratch | helps only through the hint ladder: (1) a question, (2) a nudge, (3) the exact docs section to read, (4) a partial answer |
| 50 to 55 | **Break it** | breaks it on purpose, reads the error, explains it | asks what the error means |
| 55 to 60 | **Explain back** | teaches it back in his own words | asks follow-up questions until the edge of knowledge is found; adds 1 or 2 questions to the recall bank |

**One topic at a time, as many hours as it needs.** A topic (for example Flexbox) usually takes several hours of reading and several sessions of practice; the calendar follows the topic (R19), never the other way round.

## 4. The solution gate
Every exercise has its solution written, in `SOLUTIONS.md`. **Open it only after an honest attempt:**
1. At least **25 minutes** of real work on the exercise, including one trip to the official docs.
2. Write down, in the journal, what you tried and where you are stuck.
3. Then open the solution **for that exercise only**, and note it in the journal (`solution opened: E2, after 30 min, stuck on the specificity of :hover`).
4. Close it, and **rewrite the solution from memory** the next day. Only the rewrite counts as done.

This is the one rule that protects the 70/30: a solution read before an attempt teaches recognition, not ability.

## 5. Saturday (5 hours)
| Time | Block |
|---|---|
| 45 min | **The weekly rebuild:** rebuild one thing from the past week from memory (a component, a middleware, a fetch client), then compare and fix |
| 30 min | **Code reading:** one real file (AgentDesk, Apopax, or a known open-source project), explained in the journal |
| the rest | the week's labs and self-tests (and any learning that did not fit in the weekdays, as `WEEKS.md` states) |

## 6. Sunday (5 hours)
| Time | Block |
|---|---|
| 20 min | **Review the AI:** find the bugs in a piece of AI-written code or text (the first ones: the two in the Apopax v3 document) |
| about 3 h 45 | the labs, finished; the **mix-and-match drill** and its decision record (`method/STACK_ATLAS.md`, section 6) |
| 30 min | **The weekly review:** a full pass through the week's `REVISION_QA.md` files (answer first, then reveal; mark right, partly, wrong); update the skills ledger from evidence; list what did not stick. Missed questions go into the recall bank, so they come back in the 5-minute recall at the start of the next sessions |
| 25 min | **The gate:** do the week's gate task (`WEEKS.md`) alone; the mentor decides **pass** or **repeat** |

## 7. Passing or repeating a week
- **Pass:** the gate task is done alone, and every core item of the week can be explained when asked. The next week starts on Monday.
- **Repeat:** the weak items go into the next week's weekday hours, ahead of new material. The calendar's buffer absorbs one repeat in most weeks (`WEEKS.md` shows the buffer; Weeks 1, 7 and 9 have almost none).
- **Two repeats in a row** on the same topic means the explanation failed, not the learner: the mentor teaches it a different way.

## 8. The ledgers (how progress is measured)
- **Skills ledger** (`SKILLS_LEDGER.md`): every skill marked **not yet**, **with hints**, or **alone**, updated only from evidence (code written, an explanation given). Never from a lesson merely existing.
- **Recall bank** (`RECALL_BANK.md`): every question with the date it is next due. Due dates grow when answered right (1, 3, 7, 14, 30 days) and reset to 1 when wrong.
- **Authorship ledger** (from Week 4): a script you write yourself that counts your lines against lines marked `Assisted-by: AI` in Git commits. Shown in every weekly review.

## 9. AI use, week by week
- **Weeks 1 to 12:** an AI (the mentor included) may explain, give examples, write assignments and solutions, ask questions and review your code. **No AI writes code that goes into your course work.** If you use any other AI tool for help, note it in the journal.
- **Weeks 13 and 14 (pair phase):** you write first; an AI may suggest improvements; you decide and type them yourself; commits mark AI-suggested lines with `Assisted-by: AI`.
- **Week 15 (graduation):** no AI at all.
- **After graduation:** AI may write up to 30% of the code, and you must be able to explain every line of it.

## 10. How every lesson is designed (for the mentor)
The teaching rules are in `method/TEACHING_CHARTER.md` (reader rules, template, effort rules). On top of them, from 14 Dec 2026:
1. **The lesson follows the session loop:** recall questions, a prediction, the model, the build task, the break-it step, the explain-back questions.
2. **Foundations first** (Charter R10), and **every example is paired with** how a senior engineer thinks before writing it, why this approach over the alternatives, when to use it and what breaks without it, and a real-world use.
3. **The mix-and-match drill** for the week is part of the lesson set.
4. **The Python bridge** appears wherever a concept has a Python counterpart.
5. **Solutions are complete and correct**, kept in `SOLUTIONS.md`, and verified (the vital ones run in a real browser or runtime; the simple ones checked by reading).
6. **New recall questions** for the bank are part of the delivery.
7. **The mentor reviews the learner's actual code** every session, not a hypothetical one.
8. **Every day ends with `REVISION_QA.md`** (Charter R16): ten sections (definitions, short, conceptual, long, application, predict the result, debugging, interview, compare and choose, memorise this), a full answer to every question behind a click-to-reveal block, only verified facts, code in fenced blocks (R15).

## 11. When something goes wrong
- **Stuck for more than 25 minutes:** stop, write what you tried, and ask with the exact error or line.
- **A week overflows:** cut in the order in `BOOTCAMP_V2_MENTOR_EDITION.md` (section 7), never from Weeks 3 to 9.
- **Motivation drops:** do the weekday hour anyway, even if only the recall and the explain-back. Streaks beat intensity.
- **The mentor slips into doing the work:** call it out; the mentor stops and returns to questions.
