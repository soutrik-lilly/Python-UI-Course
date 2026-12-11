# Bootcamp v2: the mentor edition (final, 10 Dec 2026)

## 1. The promise
At the end of this bootcamp you are a different developer, and the measure is checkable:

> **In anything you build after the bootcamp, at least 70% of the code is written by you. A coding agent does at most 30%: it reviews, optimises and speeds you up. It never writes the foundation.**

Today it is about 10% you and 90% a coding agent. AgentDesk Validation works, but you cannot yet explain it. The goal is **not** to rebuild AgentDesk. The goal is that you can build any application (a website, a web app, an internal console, a chat app, a desktop app) and choose the right combination of tools for it, because the foundations are yours and you know why each tool exists.

**The mentor's role:** Mr. Miyagi, not a helper. Teach the foundations until they are instinct, explain the why, give examples, assignments and solutions, review your code, and never write your course code or pretend a weak answer is good.

## 2. Decisions recorded (10 Dec 2026)
1. **Calendar:** Monday 14 December 2026 to Sunday 28 March 2027, 15 hours a week (1 hour each weekday, 5 hours each weekend day). **Day 1 is done; Week 1 starts with Day 2.**
2. **Examples, assignments and solutions** come from the mentor. **You solve them yourself**, with minimal AI. Solutions sit behind the gate in `method/RUNBOOK.md`, section 4: an honest attempt first, then the solution, then a rewrite from memory.
3. **Capstone:** Apopax-lite (Week 14). **Graduation exam:** an AgentDesk-class console (Week 15).
4. **Full Apopax** (the Bible's real product: encrypted storage, vector search, the activity monitor) is **the first project after graduation**, built with at least 70% your own code. It does not fit inside 15 weeks, and pretending it does would set you up to fail.
5. **React, not Vue,** for Apopax (Vue stays as the transfer test).

## 3. What your real codebase says you must be able to write (AgentDesk Validation)
Read on 10 Dec 2026 (backend `index.ts`, `app.ts`, `core/identity.ts`, `lkif.ts`, `http.ts`, `errors.ts`, `cache.ts`, `settings.ts`, `slices/session.ts`, `slices/entries.ts`, `tests/app.http.test.ts`; frontend `main.tsx`, `router.ts`, `vite.config.ts`, `routes/__root.tsx`, `routes/_app.tsx`, `routes/_app.semantic-cache.tsx`, `lib/api.ts`, `slices/session/useSession.ts`, `slices/entries/queries.ts`, `slices/entries/search.ts`, `components/ui/DataTable.tsx`, `components/ui/StatusBadge.tsx`). **The real code is leaner than its design documents:** the backend depends on only Express 5, Zod and dotenv.

| Skill | Where your code uses it | Week |
|---|---|---|
| ES modules, `import` and `export` | every file | 2 |
| `async`/`await`, Promises, `Promise.all` | `lkif.ts`, `queries.ts` | 4 |
| `fetch`, `URL`, `searchParams`, `AbortSignal.timeout` | `lkif.ts`, `api.ts` | 4 |
| Error classes, `try`/`catch`, `instanceof` | `LkifError`, `BffError`, `ApiError` | 3, 4 |
| A closure that hides state | `ttlCache` in `cache.ts` | 2, 3 |
| Single-flight: callers share one pending request | `cache.ts` | 6 |
| `Map`, `Set`, destructuring, spread, `flatMap` | `cache.ts`, `entries.ts` | 2, 3 |
| Regular expressions for validation | `PLAIN_ID`, `WORD` | 3 |
| TypeScript: unions, `Record`, generics, `ReturnType`, declaration merging | `lkif<T>`, `Role`, `declare global` | 5 |
| Zod: `coerce`, `default`, `transform`, `safeParse`; fail fast at start | `settings.ts` | 5 |
| Express 5: middleware order, `next()`, routers, the error handler, body limits | `app.ts` | 6 |
| Identity from proxy headers; a dev fallback production refuses | `identity.ts`, `settings.ts` | 6 |
| Request ids, `no-store`, hiding `x-powered-by` | `http.ts`, `app.ts` | 6 |
| Shaping an upstream answer (renaming, ids to names) | `session.ts`, `entries.ts` | 6 |
| Refusing to send a token outside one origin | `lkif.ts` | 6 |
| Testing over real HTTP with a fake upstream (`node:test`) | `app.http.test.ts` | 6 |
| Vite: `base`, the dev proxy, the `@` alias | `vite.config.ts` | 4, 8 |
| React: components, state, effects, `useCallback`, StrictMode | `main.tsx`, routes | 6, 7 |
| TanStack Router: file routes, pathless layouts, `validateSearch`, router context, `basepath` | `routes/`, `router.ts`, `search.ts` | 7 |
| URL as state: parse, settle, default safely | `search.ts` | 7 |
| TanStack Query: keys, `staleTime`, retry rules, `refetchInterval`, `placeholderData`, mutations, `setQueryData`, `invalidateQueries` | `main.tsx`, `queries.ts` | 7 |
| TanStack Table and a shared `DataTable` | `DataTable.tsx` | 8 |
| Tailwind v4 tokens, `cva`, `cn()` | `StatusBadge.tsx`, `index.css` | 1, 8 |
| The folder design: `core/` and `lib/`, `slices/` on both sides | the repository | 9 |

## 4. What Apopax adds (read 10 Dec 2026: *Apopax Groundwork POC v3*)
Apopax is a local-first desktop assistant: a LangGraph agent in FastAPI, an Express BFF, a React UI, all **streaming** (SSE), local models through Ollama, a SQLite checkpointer, Docker Compose, then **Electron** with the Python agent frozen by PyInstaller and packaged by electron-builder. **You write the Python agent yourself;** it counts toward your 70%.

| Skill | Week |
|---|---|
| SSE from FastAPI (`StreamingResponse`, `astream_events`), mapped through the Python bridge | 4 |
| Reading SSE frames from a POST stream in the browser; why `EventSource` cannot POST | 4, 12 |
| A discriminated union for stream events; an exhaustive `switch` | 5 |
| An Express BFF that passes a stream through untouched (native `fetch`, a reader, no compression, `X-Accel-Buffering: no`) | 6, 7 |
| A Zustand store shared by components; cancelling a stream; no overlapping runs | 7 |
| Docker Compose service names and volumes | 7 |
| Electron: main, renderer, preload, IPC; a supervised sidecar; health check first; clean-up on quit; `base: './'`; packaging; PyInstaller does not cross-compile; signing | 11 |
| A message the server sends unasked (the nudge) on an open stream | 12 |

**Two errors found in the Apopax v3 document itself** (it is AI-written): (1) **certain:** `PlanRunner.vue` declares `const reader` and `const decoder` twice in one function, a SyntaxError; (2) **likely, to verify against the `langgraph-checkpoint-sqlite` docs on the day:** the synchronous `SqliteSaver` is used with the asynchronous `astream_events`, which needs `AsyncSqliteSaver`. Both are the first "review the AI" drills.

## 5. Mix and match: choosing combinations
Knowing each tool is half of the skill; choosing the combination is the other half. `method/STACK_ATLAS.md` holds the questions to ask, every layer's options, ten recipes for real application types, the combinations that clash, and the decision-record format. **Every week has a mix-and-match drill** (`WEEKS.md`): the same small thing built two or three ways, then a decision record. At graduation you choose and defend a stack for an unseen application in ten minutes.

## 6. The method, in one paragraph
Every session runs the loop: recall (no notes), predict, the model, you build (hints only as a ladder), break it, explain back, review. The weekend adds a rebuild from memory, code reading, an AI-review drill, the mix-and-match drill and the week's gate (pass or repeat). Progress is measured by three ledgers: skills (from evidence), recall (spaced), and authorship (your lines against AI lines). **The full process is `method/RUNBOOK.md`.** The rules for writing lessons are `method/TEACHING_CHARTER.md`.

## 7. The calendar, and what to cut if it overflows
**`WEEKS.md` is the calendar** (generated from `days/`; it overrides the dates in the day files). Fourteen content weeks of 6.5 to 12.6 hours of syllabus content plus 2 hours of method, then the graduation week. **Weeks 1, 7 and 9 are tight** (about 30 minutes of buffer).
**If the weeks overflow** (writing everything yourself is slower than reading), cut in this order: (1) working and aware items (read them later); (2) Vue (Week 13) moves after graduation; (3) Next.js shrinks to its first day (Week 10). **Never cut Weeks 3 to 9:** they are the foundation and the AgentDesk stack.

## 8. Graduation: three exams, no AI (Week 15, 22 to 28 Mar 2027)
1. **The console (10 hours).** From an empty folder: an Express BFF with identity pass-through, an upstream client with a timeout and a single-flight cache, typed errors and tests against a fake upstream; a React app with TanStack Router (a validated URL search), TanStack Query (keys, polling, a mutation that invalidates) and a table with a status badge. Graded against a written rubric.
2. **The transfer test (3 hours).** A small app in a stack the course only touched (a Vue view, an Electron feature, or something new), with the official docs as the only help.
3. **The explain-back (1 hour).** You walk through your exam code while the mentor questions you as an interviewer and reviewer would, **and** you choose and defend a stack for an unseen application in ten minutes (`method/STACK_ATLAS.md`).

**Passing:** the console runs and passes its tests, the transfer app works, and you can explain every file and defend your stack choice. Your first real project after graduation (full Apopax) is measured with the authorship ledger: **70% or more by you**.

## 9. The projects along the way
- **Corner Cup** (Weeks 1 to 14): the running product (`platform/NORTH_STAR.md`).
- **Pulse and B10** (Weeks 6 to 9): the ops console, built the AgentDesk way (`platform/AGENTDESK_TARGET_AND_GAPS.md`).
- **Apopax** (Weeks 4, 6, 7, 11, 12; capstone in Week 14): section 4.

## 10. Which file does what
| Question | File |
|---|---|
| What is the promise, and what did we decide? | this file |
| What happens this week, on which dates? | `WEEKS.md` |
| How does a session, a weekend, a gate run? | `method/RUNBOOK.md` |
| Which combination for which job? | `method/STACK_ATLAS.md` |
| How is a lesson written? | `method/TEACHING_CHARTER.md` |
| What exactly is in a day? | `days/` |
| What can I do alone yet? | `method/SKILLS_LEDGER.md` |
| What must I recall today? | `method/RECALL_BANK.md` |
