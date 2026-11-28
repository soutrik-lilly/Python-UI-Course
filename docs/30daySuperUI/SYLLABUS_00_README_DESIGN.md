# 30-Day Full-Stack UI Bootcamp - Design and Method
**Outcome:** from basic HTML/CSS to building, from an empty folder and without an assistant writing your code, a full-stack UI for a Python/FastAPI agent: streaming chat with resume, history in Postgres, per-user authorisation, typed end to end, tested, containerised - and good enough to be better than a typical existing one.

**Files, in reading order:** this README, then `SYLLABUS_01_DAYS_01-10.md`, `SYLLABUS_02_DAYS_11-20.md`, `SYLLABUS_03_DAYS_21-30.md`.
**Size:** 30 days, **313 syllabus items** (209 core, 80 working, 24 aware), 30 labs, 90 self-test questions, 3 checkpoints, 1 exam.

---

## 1. The honest budget (computed, not guessed)
Assumption (mine - correct it): Fri 27 Nov to Sat 26 Dec; 2 h on weekdays, 4 h on weekend days = **78 h**.

| Lane | Hours needed | Fits in 78 h? |
|---|---|---|
| Everything (core + working + aware + labs + tests) | 62.1 h | Yes, with 15.9 h slack |
| Core only (skip working/aware reading) | 56.4 h | Yes, with 21.6 h slack |

Time model: a **core** item = 8 min (explain, one example, one practice), **working** = 4 min (guided read + one example), **aware** = 1 min (know it exists and what it is for). Lab = 35 min on weekdays, 70 on weekends. Self-test = 10 / 15 min.
**Every one of the 30 days individually fits its own slot** - checked by the generator that built these files. The 16 h of slack is deliberate: first-time learners are slower than any model, and you will lose time to debugging. **Use the slack; do not give it away.** If you fall behind, do the core lane and keep the labs.

**Tags are personalised for a Python developer.** Control flow, dict/list/set equivalents, JSON, HTTP and asyncio-style async transfer from what you know, so they are marked *working* rather than *core*. Everything that is genuinely new (closures, event loop, streams, types, React rendering) is *core*.

## 2. Verified baseline (so you do not learn stale tooling)
| Item | Status (checked Nov 2026) |
|---|---|
| Node.js | **26 is LTS** (since 28 Oct 2026). 24 is in maintenance, 22 maintenance until Apr 2027, **20 is end-of-life**. From Node 27 on, one major release a year |
| React | **19.2.x** (19.2.7, June 2026). React Compiler **1.0 is stable** - it automates most `memo`/`useCallback`, so we teach them for understanding, not as a daily habit |
| TypeScript | **7.0 released 8 Jul 2026** (native compiler, about 10x faster); 7.1 beta 20 Oct 2026. The language you learn is the same; `moduleResolution: node10` is deprecated |
| Versions from your colleagues' manifests (not independently checked as "latest") | React 18.2, React Router 6.30, Express 5.1, Tailwind 4.1, Vercel AI SDK 6.x, Zod 4, TypeScript 5.9, Drizzle 0.45 |

You will learn **React 19** and be told where it differs from the **18** in the existing app.

## 3. Design principles (why the syllabus looks like this)
1. **One growing project.** `AgentDesk` gets a piece added every day; nothing is thrown away. Concepts are always applied the day they are learned.
2. **Mechanism before pattern.** You learn *why* (event loop, closure, cascade, reconciliation) before the recipe, so you can debug what you did not memorise.
3. **Dependency order, enforced.** A validator rejects any day whose prerequisites point forward. Order: web layer, JavaScript, TypeScript, backend, React, system, ship.
4. **Backend before React - on purpose.** You are strongest on the backend half; the BFF also *solves* the CORS wall you hit on Day 10, so React arrives with a real reason for its data layer.
5. **Immutability early.** Day 6 (non-mutating updates) is the single biggest React prerequisite, so it comes 13 days before React.
6. **Streaming is first-class.** The agent UI's defining feature gets Day 9 (parsing), Day 15 (server passthrough), Day 17 (resume primitives), Day 24 (SDK).
7. **Three tiers (core / working / aware)** make the scope honest: nothing is hidden, but you are told what to master versus what to look up.
8. **Retrieval, not rereading.** Every day starts with the previous day's *done-when* from memory and ends with 3 closed-book questions.
9. **Planted bugs and predictions.** Labs predict-before-run, and several contain a deliberate bug (missing `min-height:0`, missing owner filter, infinite effect loop).
10. **Security, accessibility and tests are not a phase at the end** - they appear on Days 1, 4, 16-18, 26, 27.
11. **You write the first draft.** An assistant may explain or review; it never produces code you then paste in.

## 4. Phases and flow
| Phase | Days | Contents |
|---|---|---|
| Phase 1 - The Web Layer | 1-4 | D1 How the web works + semantic HTML; D2 CSS core + Flexbox; D3 CSS Grid, responsive design, theming; D4 Checkpoint: the finished static UI |
| Phase 2 - JavaScript | 5-10 | D5 JavaScript core: values, scope, functions, closures; D6 Objects, arrays, immutability, modules; D7 DOM and events; D8 Async JavaScript, fetch, CORS; D9 Streaming: generators, Web Streams, SSE; D10 Tooling, JS wrap-up, vanilla-JS checkpoint |
| Phase 3 - TypeScript | 11-13 | D11 TypeScript fundamentals; D12 Types that model real systems: unions, generics, Zod; D13 TypeScript tooling and converting the project |
| Phase 4 - Node, Express, Database | 14-18 | D14 Node.js runtime and Express 5; D15 The BFF: proxying your agent and streaming through; D16 PostgreSQL and Drizzle ORM; D17 Making the server production-shaped; D18 Server testing and Docker |
| Phase 5 - React and the UI System | 19-26 | D19 React mental model; D20 State, events and forms in React; D21 Effects, refs and data fetching; D22 Custom hooks, context, performance; D23 Routing and the data layer: React Router + SWR; D24 Streaming chat UI with the Vercel AI SDK; D25 Tailwind v4, Radix and shadcn/ui; D26 Real UX: states, accessibility, motion |
| Phase 6 - Ship It | 27-30 | D27 Frontend testing; D28 Capstone I: architecture and integration; D29 Capstone II: a second agent UI + production readiness; D30 From-scratch exam and reviewing AI-written code |

```
HTML/CSS (1-4) --> JavaScript (5-10: closures, immutability, DOM, async, STREAMS)
                          |                         |
                          v                         v
                 TypeScript (11-13)         [CORS wall, Day 10]
                          |                         |
                          v                         v
          Node + Express (14) --> BFF (15) <--------+
                          |
                          v
               Postgres/Drizzle (16) --> Hardening (17) --> Tests + Docker (18)
                          |
                          v
   React core (19-22) --> Router + SWR (23) --> AI SDK chat (24) --> Tailwind/shadcn (25) --> UX (26)
                          |
                          v
         Frontend tests (27) --> Architecture (28) --> Second agent UI (29) --> Exam (30)
```

## 5. The daily template (identical every day)
| Block | Weekday (2 h) | Weekend (4 h) | What |
|---|---|---|---|
| Retrieve | first 5 min of self-test block | first 8 min | Yesterday's done-when from memory, no notes |
| Learn | per day (see each page) | per day | Work the syllabus table top to bottom: core first, then working, then aware |
| Lab | 35 min | 70 min | Build the day's piece of AgentDesk. Predict before you run |
| Self-test | 10 min total with retrieve | 15 min | 3 closed-book questions; if you miss one, redo that item tomorrow |
| Commit | in lab | in lab | One commit per day, tagged at checkpoints |

## 6. The running project: AgentDesk
| Tag | After day | State |
|---|---|---|
| v0.1-static | 4 | Responsive, accessible static chat UI |
| v0.2-vanilla | 10 | Vanilla JS app streaming from your real FastAPI agent |
| v0.3-typed | 13 | Strict TypeScript, shared types package |
| v0.4-bff | 18 | Typed, tested, containerised Express BFF with Postgres and per-user authorisation |
| v0.5-react | 23 | React app with routing and cached server data |
| v0.6-chat | 26 | AI-SDK streaming chat, resume, design system, full UX states |
| v1.0 | 29 | Monorepo, shared contracts, two agent UIs, Docker image |

**Requirements for "better than an existing production agent UI"** (derived from the structure and manifests of the current UI, not from you having to read its code): streaming with **resume** after a dropped connection; per-user **chat history** with search-free sidebar pagination; **agent/scope selection**; progress cards for agent steps; structured result cards and **charts** with validated specs; **feedback** (thumbs and reasons); theme and dark mode; **role-gated** features enforced server-side; scheduled/recurring prompts (design level); request IDs and tracing hooks; accessibility and every edge state. Days 24-29 cover each of these.

## 7. Assessment
**Per day:** the *done-when* line. **Checkpoints:** Day 10 (stream real tokens into your own vanilla page - if not, stay on JavaScript), Day 18 (typed, tested, containerised BFF - if not, stay on server days), Day 26 (explain `useChat` states and resume - if not, repeat Days 21 and 24).

**Exam (Day 30, 4 hours, empty folder, no assistant generating code) - 100 points, pass at 80:**
| Area | Points |
|---|---|
| Streaming correct (split chunks, stop, resume path stubbed) | 15 |
| Persistence and per-user authorisation | 15 |
| Types and runtime validation (no `any`, Zod at the boundary) | 15 |
| React structure and state placement | 15 |
| UX states and accessibility | 10 |
| Tests (1 unit + 1 e2e minimum, one is red-then-green) | 15 |
| Security and logging (no secrets or prompts logged) | 10 |
| It runs from a README in one command (Docker or npm) | 5 |

## 8. Operating rules
- **Falling behind:** keep every lab, drop working/aware reading first. Never cut Days 9, 21, 22, 24, 30.
- **Org rules:** install packages only through your Artifactory registry (public npm is prohibited); never commit `.env`; never paste company data or secrets into prompts to external tools.
- **Using assistants:** you draft; it explains and reviews; you verify; smallest diff; run it. Day 30 teaches the review checklist.
- **When stuck > 20 minutes:** write the symptom in one sentence, check the network tab and console, shrink the repro, then ask.

## 9. Official sources to use alongside (primary docs, verify versions there)
MDN (developer.mozilla.org), web.dev, javascript.info, typescriptlang.org/docs, nodejs.org/docs, expressjs.com, orm.drizzle.team, postgresql.org/docs, react.dev, reactrouter.com, swr.vercel.app, ai-sdk.dev, tailwindcss.com/docs, ui.shadcn.com, radix-ui.com, vitest.dev, testing-library.com, playwright.dev, docs.docker.com, zod.dev.

## 10. Deliberately out of scope (add after Day 30)
Next.js and server components, Vue, GraphQL, micro-frontends, Electron, Redux/Zustand, advanced visual design, mobile native, Kubernetes beyond concepts.

## 11. Day index
| Day | Date | Hours | Topic | Core / Working / Aware |
|---|---|---|---|---|
| 1 | Fri 27 Nov | 2 h | How the web works + semantic HTML | 8 / 2 / 2 |
| 2 | Sat 28 Nov | 4 h | CSS core + Flexbox | 10 / 2 / 1 |
| 3 | Sun 29 Nov | 4 h | CSS Grid, responsive design, theming | 6 / 4 / 1 |
| 4 | Mon 30 Nov | 2 h | Checkpoint: the finished static UI | 4 / 3 / 0 |
| 5 | Tue 01 Dec | 2 h | JavaScript core: values, scope, functions, closures | 7 / 4 / 1 |
| 6 | Wed 02 Dec | 2 h | Objects, arrays, immutability, modules | 6 / 4 / 1 |
| 7 | Thu 03 Dec | 2 h | DOM and events | 6 / 6 / 1 |
| 8 | Fri 04 Dec | 2 h | Async JavaScript, fetch, CORS | 7 / 4 / 1 |
| 9 | Sat 05 Dec | 4 h | Streaming: generators, Web Streams, SSE | 11 / 2 / 1 |
| 10 | Sun 06 Dec | 4 h | Tooling, JS wrap-up, vanilla-JS checkpoint | 8 / 5 / 0 |
| 11 | Mon 07 Dec | 2 h | TypeScript fundamentals | 8 / 2 / 1 |
| 12 | Tue 08 Dec | 2 h | Types that model real systems: unions, generics, Zod | 7 / 2 / 1 |
| 13 | Wed 09 Dec | 2 h | TypeScript tooling and converting the project | 5 / 3 / 0 |
| 14 | Thu 10 Dec | 2 h | Node.js runtime and Express 5 | 6 / 3 / 1 |
| 15 | Fri 11 Dec | 2 h | The BFF: proxying your agent and streaming through | 7 / 2 / 1 |
| 16 | Sat 12 Dec | 4 h | PostgreSQL and Drizzle ORM | 8 / 1 / 1 |
| 17 | Sun 13 Dec | 4 h | Making the server production-shaped | 7 / 3 / 1 |
| 18 | Mon 14 Dec | 2 h | Server testing and Docker | 7 / 1 / 1 |
| 19 | Tue 15 Dec | 2 h | React mental model | 6 / 3 / 1 |
| 20 | Wed 16 Dec | 2 h | State, events and forms in React | 7 / 1 / 1 |
| 21 | Thu 17 Dec | 2 h | Effects, refs and data fetching | 7 / 2 / 1 |
| 22 | Fri 18 Dec | 2 h | Custom hooks, context, performance | 7 / 2 / 1 |
| 23 | Sat 19 Dec | 4 h | Routing and the data layer: React Router + SWR | 8 / 2 / 0 |
| 24 | Sun 20 Dec | 4 h | Streaming chat UI with the Vercel AI SDK | 9 / 3 / 1 |
| 25 | Mon 21 Dec | 2 h | Tailwind v4, Radix and shadcn/ui | 7 / 2 / 1 |
| 26 | Tue 22 Dec | 2 h | Real UX: states, accessibility, motion | 6 / 3 / 1 |
| 27 | Wed 23 Dec | 2 h | Frontend testing | 6 / 2 / 1 |
| 28 | Thu 24 Dec | 2 h | Capstone I: architecture and integration | 7 / 3 / 0 |
| 29 | Fri 25 Dec | 2 h | Capstone II: a second agent UI + production readiness | 6 / 3 / 0 |
| 30 | Sat 26 Dec | 4 h | From-scratch exam and reviewing AI-written code | 5 / 1 / 0 |
