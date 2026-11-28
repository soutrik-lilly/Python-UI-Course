# Teaching Charter - The Rules Every Lesson Obeys
**Written 28 Nov 2026. Read this once, approve or change it, and then every lesson is built to it.**
Companion files: `lesson_lint.py` (the checker that enforces these rules) and the syllabus files `SYLLABUS_00..03`.

---

## 1. What I understood (correct me if any line is wrong)
- You build products. **The agent and the API are solved**: LangGraph, deep agents, MCP, FastAPI, RAG. I will not teach them.
- **The gap is everything between your agent and a person using it**: HTML/CSS/JavaScript, TypeScript, Node and Express, React, integration with an agent API, packaging, deployment, and any other modern tool that is actually worth knowing.
- **Laptops and computers only**: web apps, websites, and desktop apps that people install. Phones are out.
- **Success is not "I finished a course".** Success is the **Quarterly Launch Test**: *a new agent idea becomes a web app or an installable desktop app that real users can use, within a weekend, repeatedly, every quarter.*
- **Learning only counts if you build.** So every layer you learn ends in something you made, and each one is a *different* kind of thing, so you consolidate instead of repeating.
- **Mentor-style, textbook-style documents**, with little prose, many relatable examples, code and exercises.

## 2. Eleven rules (non-negotiable)
| # | Rule | What it looks like in a lesson |
|---|---|---|
| 1 | **Build first, theory just in time** | Every concept is used in a build in the same lesson. No concept appears "for later". |
| 2 | **Smallest runnable thing first** | A 5-20 line working example comes *before* more than one paragraph of explanation. |
| 3 | **Seven beats per concept** | Show, Predict, Explain, **Apply**, Break, Build, Recall (section 4). |
| 4 | **Less prose, more evidence** | Prose is at most 40% of a lesson; paragraphs have at most 4 sentences. Tables, code, diagrams, exercises carry the rest. |
| 5 | **Python bridge** | Every new idea is mapped to something you already know (asyncio, decorators, Pydantic, FastAPI dependencies, LangGraph state). |
| 6 | **Rotate the examples** | The same example is never reused within a layer (domain list in section 5.4). |
| 7 | **Everything runs** | Every code block has a file name, a command and its expected output. |
| 8 | **Honest evidence labels** | Every claim is tagged V, S or O (section 7). Nothing is called "verified" unless I executed it. |
| 9 | **Current facts only** | Versions are pinned, dated, and checked against primary sources that day (section 6). |
| 10 | **Mentor voice** | Simple English. Why before how. I name the mistake *before* you make it. |
| 11 | **Decide, don't just learn** | Every concept has an **Apply** card: *where it is used, why, pros and cons, when NOT to use it, what to choose instead.* The biggest decisions get a full comparison card from `DECISION_PLAYBOOK.md` (Flexbox vs Grid, Tailwind vs CSS, Next.js vs React, Node vs Express...). |

## 3. The anatomy of a daily lesson
Every day is a small folder. The headings of `LESSON.md` are fixed (the checker looks for these exact titles, in this order):

```text
DayNN/
  LESSON.md          the textbook chapter (sections 0-10 below)
  EXERCISES.md       the problems with 3-level hints (no answers)
  SOLUTIONS.md       explained solutions, including alternative approaches
  CHEATSHEET.md      one page you can pin next to your screen
  starter/           the files you begin from
  check/             one command that tells you whether your build works, with expected output
  mock-backend/      when the lesson needs an agent API: a stand-in with the same contract as yours
  VERIFICATION.md    what was executed, what was source-checked, what you must run
```

| Heading in LESSON.md | Purpose | Must contain |
|---|---|---|
| `## 0. Before you start` | Remove surprises | 3-line prerequisite self-test; the `Pinned versions:` line; the exact commands to prepare |
| `## 1. What you will ship today` | Motivation by outcome | What the finished thing looks like, how a user would use it, a screenshot or output sample |
| `## 2. Concepts` | The teaching | 2-5 sections `### Concept N`, each with the seven beats (including the **Apply** card) and a **Python bridge** box |
| `## 3. Guided build` | Learning by doing | Numbered steps, each runnable, each with expected output; a checkpoint after every 3 steps |
| `## 4. Break it on purpose` | Debugging literacy | At least one planted bug, and a `**Read this error**` item explaining a real error message |
| `## 5. How a senior thinks` | Judgement | The decision rule, the trade-offs, and "when NOT to use this" |
| `## 6. Exercises` | Practice | At least 8 `### Exercise N [Predict\|Fix\|Modify\|Build\|Explain]` items, easy to hard |
| `## 7. Mini-project` | Consolidation | A spec with acceptance criteria, in a *new* domain, that reuses the day's ideas |
| `## 8. Recap card` | Retention | 10 lines, plus 5 or more `Q:` flashcards for next-day retrieval |
| `## 9. Where the world uses this` | Relevance | Named real products or open-source projects and what they show |
| `## 10. Sources and verification ledger` | Trust | The V/S/O table, primary-source links, the evidence key |

**Size guide:** a 3-hour weekday lesson is about 5,000-7,000 words *including code*, but fewer than 40% of those are prose. Every syllabus item of the day maps to either a concept section or an exercise, and the Validator pass checks that map.

## 4. How one concept is taught: the seven beats (a worked example)
This is the feel I will aim for every time. Topic: *event delegation*. Domain: a support-ticket list. (Both versions below were run in a real browser while writing this document.)

**Show** - the smallest working version. One listener on the parent handles every button, including ones added later.
```html
<!-- file: tickets.html -->
<ul id="tickets">
  <li data-id="1">Printer jams <button>Close</button></li>
</ul>
<button id="add">Add ticket</button>
<script>
  const list = document.querySelector('#tickets');
  let nextId = 2;
  list.addEventListener('click', (event) => {          // ONE listener on the parent
    const button = event.target.closest('button');
    if (!button) return;
    button.closest('li').remove();
  });
  document.querySelector('#add').addEventListener('click', () => {
    list.insertAdjacentHTML('beforeend', `<li data-id="${nextId}">Ticket ${nextId++} <button>Close</button></li>`);
  });
</script>
```
**Predict** - before you run it: *if you click "Add ticket" twice and then press "Close" on the newest ticket, what happens?* Write your answer down.

**Explain** - a click on a button also travels up through its parents (this is called bubbling). The parent's single listener sees it, and `event.target.closest('button')` finds which button was clicked. New tickets work for free, because the listener never belonged to the buttons.

**Python bridge** - think of one FastAPI router handling many paths, instead of one function per URL.

**Apply** - the judgment card. Every concept gets one.
**Where it is used:** any list that changes while the page is open: chat messages, ticket queues, table rows, menus, notification lists.
**Why:** one listener instead of hundreds, it keeps working for items added later, and it uses less memory.
**Pros and cons:** + fewer listeners and automatic support for new items; - you must work out which element was clicked (`closest`), and events that do not bubble (`focus`, `blur`, `mouseenter`) need `focusin`/`focusout` or direct listeners.
**When NOT to use it:** when each item is its own component with its own state (let the component own its handler), or for events that do not bubble.
**What to choose instead:** in React, write a handler on the element; React already delegates events at the root for you.

**Break** - now the common beginner version. It attaches a listener to each button *at load time*.
```html
<!-- file: tickets-broken.html -->
<ul id="tickets">
  <li data-id="1">Printer jams <button>Close</button></li>
</ul>
<button id="add">Add ticket</button>
<script>
  let nextId = 2;
  document.querySelectorAll('#tickets button').forEach((b) => {   // one listener PER button, at load time
    b.addEventListener('click', () => b.closest('li').remove());
  });
  document.querySelector('#add').addEventListener('click', () => {
    document.querySelector('#tickets').insertAdjacentHTML('beforeend', `<li>Ticket ${nextId++} <button>Close</button></li>`);
  });
</script>
```
Run it, add two tickets, and close the newest one. **Nothing happens**, because the new buttons never got a listener. **Read this error**: there is no error message at all. Silent failures are the hardest bugs, so you learn to ask "which listener was attached, and when?"

**Build** - add an "Escalate" button next to "Close" using one `data-action` attribute and the same single listener.

**Recall** - *Q: Why do new items work with delegation but not with per-item listeners?*

## 5. Rules for examples, code, exercises and analogies
### 5.1 Code
- Every block has a language tag and a `file:` marker on its first line, so you always know where it lives.
- Every runnable block is followed by the command to run it and what you should see.
- No snippets with hidden parts ("...") unless the full file is in `starter/`.
- Names come from the domain (`ticket`, `invoice`, `chunk`), never `foo`/`bar`.
- No emoji in code. Errors are handled in the real examples, not only in the "advanced" ones.

### 5.2 Exercises (five kinds, in this order of difficulty)
| Kind | You do | Example |
|---|---|---|
| **Predict** | Say what the code prints, then run it | Order of `console.log`, a promise and a `setTimeout` |
| **Fix** | Repair a broken program | A list that will not scroll |
| **Modify** | Change a working program to meet a new rule | Make delegation handle "Escalate" |
| **Build** | Create something small from a spec | A tag filter in a new domain |
| **Explain** | Teach it back in 5 lines or a diagram | "Why does CORS exist?" |

Each exercise has 3 hints (nudge, direction, near-answer), then a solution with the *reasoning* and a second approach. Where possible, `check/` contains an automatic test so you know instantly.

### 5.3 The Python bridge (sample rows)
| You know | New idea | Why they match |
|---|---|---|
| `asyncio` and `await` | JavaScript `async/await` | Same idea; the event loop is built into the browser and Node |
| Decorators | Higher-order functions, Express middleware | Functions wrapping functions |
| Pydantic models | Zod schemas, TypeScript types | Shape plus validation at the boundary |
| FastAPI `Depends` | Express middleware, React context | Shared setup injected where it is needed |
| LangGraph state and reducers | `useReducer` | State plus an update function |
| Async generators over an LLM stream | Browser stream readers, SSE parsing | The same pattern on the receiving end |

### 5.4 Rotating domains
Examples cycle through these, so no layer repeats a domain: recipes, coffee shop, flashcards, habit tracker, expense tracker, support tickets, bookmarks, quiz, kanban board, inventory, log viewer, URL shortener, markdown notes, music playlist, invoice, calendar, weather, job board, reading list, meeting notes.

## 6. Where content comes from (and how it is vetted)
| Tier | Sources | Used for | Rule |
|---|---|---|---|
| **1 - Primary** | Official docs, specifications, release notes, changelogs, the library's source code and its own examples (MDN, react.dev, nodejs.org, typescriptlang.org, electronjs.org, tailwindcss.com, nextjs.org, vite.dev, ai-sdk.dev, W3C/WHATWG, OWASP...) | **Every API fact, signature, default and version** | Fetched live that day; version and date recorded |
| **2 - Maintainer-adjacent** | Maintainer blog posts, RFCs, conference talks by the authors | Design reasons, "why it works this way" | Cross-checked against Tier 1 |
| **3 - Reputable teaching** | Well-known engineering blogs, high-quality tutorials | Explanations, analogies, ideas for exercises | Never a source of API facts; I rewrite in my own words and examples |
| **4 - Community** | Forums, issue threads, Q&A | Real-world pitfalls | Only after I reproduce the problem myself |

**Procedure for every lesson:** (1) search and fetch the Tier-1 pages; (2) record exact versions and dates; (3) look for what changed recently (breaking changes, deprecations); (4) study one or two maintained open-source projects that really use the technique, read their code, and note the licence (we learn from them, we do not copy); (5) write; (6) run the code; (7) record everything in the ledger.

**Volatile technologies get a recency check on the day of writing:** Node, TypeScript, React, React Router, Next.js, Vite, Tailwind, Electron, the AI SDK, Zod. If a fact cannot be re-verified, it is labelled **S** with its date, or **O**.

## 7. Validation: how I check before anything reaches you
### 7.1 Evidence labels (on every ledger row)
| Label | Meaning |
|---|---|
| **V** | **Executed by me** in my sandbox, and I show the output |
| **S** | **Source-checked** against a Tier-1 page (dated), but not executed |
| **O** | **Owner runs it**: I give you a one-command check and the expected output |

### 7.2 What I can and cannot execute (tested today, 28 Nov 2026)
| I can run (V) | I cannot run (so S or O) |
|---|---|
| Real **Chromium** through Playwright: HTML, CSS, DOM, events, `fetch`, streams, SSE, forms, accessibility checks | **React, Vite, Tailwind, Next.js, Express, Electron, shadcn**: they need public npm, which your organisation prohibits; I will not bypass that |
| **Node 22.23.5**: `node:test`, `fetch`, `node:http`, web streams, `child_process` (the lessons target Node 26 LTS; I flag any difference I know of) | **FastAPI, LangGraph** (not installed; public PyPI prohibited). Mock backends are written with Node or Python standard libraries instead |
| **TypeScript 6.0.3** compiler (TS 7.0 is current; I will state where behaviour could differ) | Electron packaging, code signing and notarisation (they need your machine and accounts) |
| **Python 3.12** standard library (mock servers, scripts) | Anything that needs your internal systems or credentials |

So HTML, CSS, JavaScript, Node-core and TypeScript-compiler content is mostly **V**. React, Express, Tailwind, Next.js and Electron content is **S + O**, and each lesson ships a `check/` command so *your* run becomes the real verification.

### 7.3 The gates every lesson passes
| Gate | Check | By whom |
|---|---|---|
| G1 Facts | Every API fact traces to a Tier-1 source with a version and date | Builder pass |
| G2 Execution | Every V-labelled block was executed; output pasted into `VERIFICATION.md` | Script |
| G3 Shape | `python3 lesson_lint.py LESSON.md` returns PASS | Script (included) |
| G4 Independent read | A separate Validator pass (the QA framework you already use: 8-component Diamond Framework, 42 KPIs, separate audit report) re-reads the lesson cold | Validator pass |
| G5 Coverage | Every syllabus item for that day maps to a concept or exercise | Script + Validator |
| G6 Your dry run | You run `check/` and tell me what broke | **You** |

**One honest limit.** The Builder and Validator passes are both me, so G4 is a fresh, adversarial re-read, not a truly independent reviewer. That is why G2, G3 and **G6 exist**: executed output and your own run are the evidence that does not depend on my judgement. A score is never written in the same pass as the content.

**What "delivered" means:** G1-G5 done and listed, every failure fixed, and the ledger stating plainly what is V, S and O.

## 8. The Build Ladder (the project spine)
Every layer you learn ends in a build, and every build is a *different kind of thing*. **The Day numbers in this table are from the earlier 30-day plan; the current 41-day numbers are in `SYLLABUS_00_README_DESIGN.md` section 5.**

| Build | Stack so far | You build (new domain each time) | Proves | Shipped by | Evidence | Day |
|---|---|---|---|---|---|---|
| **B1** | HTML | Recipe card and menu page | Semantic HTML, forms, accessibility | Open the file; inspect with curl | V | 1 |
| **B2** | + CSS | Coffee-shop landing page, responsive, dark mode | Layout, theming | Static host | V | 2-3, ships on 7 |
| **B3** | + Tailwind | The same page rebuilt, then a pricing page | Utility CSS vs hand-written CSS | Static host | O | 3 and 7 |
| **B4** | + JavaScript | Flashcards trainer (keyboard, saved progress) | DOM, events, storage | Static host | V | 6 |
| **B5** | + fetch, SSE | Live job board against a mock backend | Async, streaming, error states | Static host | V | 8-9 |
| **B6** | + Node | Downloads-folder organiser CLI with a tiny local status page | Node core, files, processes | Run locally | V | 13 |
| **B7** | + Express | Notes API with a static front end and validation | Routing, middleware, CRUD, errors | Docker | O | 13-14 |
| **B8** | + TypeScript | B4 ported to TypeScript, types generated from the mock's OpenAPI | Typed contracts | Static host | V + O | 12 |
| **B9** | + React | Habit board, then a live log viewer | State, effects, hooks | Static host | O | 16-17 |
| **B10** | + Router, data layer, UI kit | Support-ticket console with tables, filters, tests | A real multi-page app | Docker | O | 18-20 |
| **B11** | + agent API | **RAG Q&A**: streamed answers with citation chips that open the source passage | Streaming UI, citations | Web | V (parser) + O | 25 |
| **B12** | + agent API | **NL-to-SQL explorer**: show the generated SQL, approve, run, table and chart | Human approval, structured results | Web | O | 26 |
| **B13** | + agent API | **Document OCR validator**: upload, extracted fields with confidence, human correction, submit | Forms, review workflows | Web | O | capstone menu |
| **B14** | + agent API | **Automation runner**: jobs, schedules, live logs, audit trail | Realtime, admin patterns | Docker | O | 27 |
| **B15** | + Next.js | Product website with docs and a waitlist form to FastAPI | Server rendering, SEO | Vercel or Docker | O | 21 |
| **B16** | + Electron | Quick-capture desktop assistant with a FastAPI sidecar | Desktop, IPC, local data | **Installer** | O | 22-24 |
| **B17** | everything | **The Launch Kit**: template repo with web app, desktop shell, UI kit, auth, CI, Docker, release checklist | **Quarterly launches** | Template | O | 28 |

**Agent products you can mimic with your own agents** (each lesson gives the endpoint contract and a mock, you plug in your real LangGraph + FastAPI if you want): RAG with citations, NL-to-SQL, document OCR and validation, automation runner, approval workflows (human in the loop), research assistant with a live trace viewer, meeting-notes summariser, code-review assistant, ticket or email triage, compliance checker, data-cleaning agent, SOP assistant.

**Capstone (Days 29-30):** pick any one archetype above in a domain you choose and ship it as **either** a web app **or** a desktop installer, using the Launch Kit.

## 9. The Quarterly Launch Test and the Launch Kit
**The test (you run it yourself on Day 30 and then every quarter):** from an empty folder and an agent idea, in one weekend: a typed UI, an Express or Next layer, auth, streaming, tests, a Docker image or an installer, a README that gets a stranger running in one command, and a short release checklist.
**The Launch Kit** (B17) is built a little each week, so the test is mostly *copying the kit and changing the domain*: monorepo layout, shared API client, UI kit, auth, CI, Docker, desktop shell, release checklist.

## 10. How we work from here
1. You say **"start Day N"**.
2. Builder pass: research, write the folder, run everything I can.
3. Lint (G3), independent Validator pass (G4), fixes, then I deliver the folder with `VERIFICATION.md`.
4. You run `check/` (G6) and tell me what broke. I fix it before Day N+1 is written.
5. I never write ahead of you.

## 11. Changes this charter makes to the syllabus (**applied in the 41-day plan, v4**)
1. **Tailwind basics move earlier** (Day 3, and Day 7 with Vite) so the ladder goes HTML, CSS, Tailwind, JavaScript, as you described. Day 19 keeps the advanced and shadcn parts.
2. **Labs become the Build Ladder** (B1-B17) instead of the current lab lines.
3. **The capstone widens** to any archetype in a domain of your choice, web or desktop.
4. **A Launch Kit is built progressively**, with a final assembly on Day 28.
5. **Every day ships the 8-file folder** from section 3, with the evidence labels.
6. **Phones stay out of scope.**

## 12. Approval checklist
- [ ] My reading of your goal (section 1) is right
- [ ] The ten rules and the lesson anatomy (sections 2-3) are what you want
- [ ] The evidence labels and my honest limits (section 7) are acceptable
- [ ] The Build Ladder (section 8) is the right spine, or here is what to change
- [ ] Apply the syllabus changes in section 11
