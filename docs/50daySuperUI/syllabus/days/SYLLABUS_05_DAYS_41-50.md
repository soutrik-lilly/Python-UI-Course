# Days 41-50: Agentic and automation UIs, architecture, Vue, capstone

Read `SYLLABUS_00_README_DESIGN.md` first (decisions, budget, coverage, rubric). Lesson rules: `TEACHING_CHARTER.md`. Decision cards: `DECISION_PLAYBOOK.md`.

---

## Day 41 - Agentic UI I: a streaming chat against any agent API
**Thu 07 Jan 2027 | 3 h | Phase 8 - Agentic and automation UIs, architecture | Project: Agent Console**

**Time plan:** Learn 81 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 29 min
**Why today:** The agent is yours and lives behind FastAPI; the UI's job is to stream, render and persist reliably. This pattern also drops into Desk and Pulse.
**Needs first:** Days 15, 17-18, 22-27

**You will be able to:**
- Stream an agent's answer into a robust chat UI
- Adapt a FastAPI SSE stream to a UI message model
- Render markdown and tool calls safely

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 41.1 | C | The UI message model: parts (text, reasoning, tool, data, file, source); status states; stop and regenerate |
| 41.2 | C | Vercel AI SDK UI (useChat) and its transports; or your own hook; trade-offs and lock-in |
| 41.3 | C | Adapting your FastAPI SSE events to the UI stream (a pure, testable translation function in the BFF or Next route) |
| 41.4 | C | Sending only the new message when the agent keeps its own history; request shape and IDs |
| 41.5 | C | Streaming markdown rendering safely: sanitisation, code blocks, tables, link rel; never inject model HTML |
| 41.6 | C | Tool-call UI: input/output parts, progress rows, collapsible reasoning |
| 41.7 | C | Persisting messages and re-hydrating history; resume after a dropped connection with a cursor |
| 41.8 | C | Long transcripts: message virtualisation and scroll anchoring |
| 41.9 | W | Attachments, citations and sources; feedback thumbs; edit-and-resend |
| 41.10 | W | Token streaming performance in React: batching and flush intervals |
| 41.11 | A | AG-UI and other agent-UI protocols; voice interfaces |

**Lab:** Agent Console v0 (web): a chat against a stub FastAPI /chat/stream that I provide, streaming tokens and tool events, with stop and resume.
**Deliverable / done-when:** A dropped connection mid-answer resumes without duplicating text.

**Self-test (closed book):**
1. Why send only the new message to a stateful agent?
2. What does each chat status mean?
3. Why must model output never reach innerHTML?

**Classic mistakes:**
- Resending full history to a stateful agent
- Rendering model HTML unsanitised

---

## Day 42 - Agentic UI II: patterns for serious agent products
**Fri 08 Jan 2027 | 3 h | Phase 8 - Agentic and automation UIs, architecture | Project: Agent Console**

**Time plan:** Learn 76 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 34 min
**Why today:** Production agent UIs are mostly about control, trust and long-running work, not just chat bubbles.
**Needs first:** Days 28, 41

**You will be able to:**
- Design approval and interruption flows
- Render structured outputs safely
- Handle long-running and failed work gracefully

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 42.1 | C | Human-in-the-loop: approval cards, interrupt and resume, confirmation before side effects |
| 42.2 | C | Slot-filling: forms for missing parameters instead of free-text back-and-forth |
| 42.3 | C | Structured outputs: validate a JSON spec with Zod, then render tables, charts or cards through a component registry |
| 42.4 | C | Long-running tasks: progress, cancel, background completion, notifications, reconnect |
| 42.5 | C | Agent and scope selection; showing routing decisions; permission-gated features enforced on the server |
| 42.6 | C | Failure UX: rate limits, timeouts, partial results, retries, honest error messages |
| 42.7 | C | State placement in chat apps and performance with very long transcripts |
| 42.8 | W | Telemetry, feedback loops and evaluation hooks |
| 42.9 | W | Voice and audio basics: MediaRecorder, speech synthesis |
| 42.10 | W | Attachments: image and file previews, size limits, validation |
| 42.11 | A | Multi-agent visualisation; voice and multimodal input |

**Lab:** Add approval cards, a structured result renderer and a progress panel to Agent Console, then reuse the same components inside Desk as a desktop assistant window.
**Deliverable / done-when:** One component set serves both the web and desktop apps.

**Self-test (closed book):**
1. Why validate structured output before rendering?
2. Where must permission checks live?
3. How should a UI present an agent that is partway through a task and then fails?

**Classic mistakes:**
- Letting the model decide what is rendered with no validation
- No cancel for long-running work

---

## Day 43 - Automation and internal-tool UIs
**Sat 09 Jan 2027 (weekend) | 5 h | Phase 8 - Agentic and automation UIs, architecture | Project: Pulse**

**Time plan:** Learn 77 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 88 min
**Why today:** A large portion of valuable software is job runners, admin consoles and dashboards; this day extends Pulse into those generic patterns.
**Needs first:** Days 25, 26-28

**You will be able to:**
- Build admin and automation interfaces
- Handle files and heavy work in the browser
- Design realtime dashboards

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 43.1 | C | Job runner UI: start, monitor, cancel, retry; status models; history and audit trail |
| 43.2 | C | Scheduling UI: cron expressions, time zones, next-run preview; backend scheduling stays in FastAPI |
| 43.3 | C | CRUD at scale: tables, filters, bulk actions, optimistic updates, role-based UI |
| 43.4 | C | Realtime dashboards: charts fed by SSE/WebSocket; throttling updates; backpressure |
| 43.5 | C | File workflows: upload, download, CSV export, drag and drop, large files with progress |
| 43.6 | C | Web Workers for heavy parsing so the UI stays responsive |
| 43.7 | C | Installable web apps: PWA manifest and service-worker caching strategies |
| 43.8 | C | Browser extension (Manifest V3) that calls your localhost FastAPI: permissions, service worker, content scripts, messaging |
| 43.9 | W | Local-first and offline basics: IndexedDB, sync concepts, service workers / PWA |
| 43.10 | A | Embedding spreadsheets and rich editors |

**Lab:** Extend Pulse: a schedule editor, an audit log, CSV export, drag-and-drop upload with progress, a worker that parses a large CSV off the main thread, a PWA install, and a tiny Manifest V3 extension that posts the current page URL to your local FastAPI.
**Deliverable / done-when:** The UI stays responsive while a 100k-row file is parsed.

**Self-test (closed book):**
1. Why use a Web Worker?
2. Where do cron schedules actually run, and what does the UI do?
3. What belongs in an audit trail?

**Classic mistakes:**
- Parsing big files on the main thread
- Showing local-time cron previews with no time zone

---

## Day 44 - Architecture, performance, security review and working with AI assistants
**Sun 10 Jan 2027 (weekend) | 5 h | Phase 8 - Agentic and automation UIs, architecture | Project: Portfolio**

**Time plan:** Learn 94 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 71 min
**Why today:** This is where you become the person who can own a codebase: structure it, measure it, secure it, and review what an assistant produces.
**Needs first:** Days 1-43

**You will be able to:**
- Structure a multi-app repository
- Measure and fix performance
- Review code, including AI-generated code, critically

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 44.1 | C | Monorepo layout: apps, packages/ui, packages/api (generated client), shared config; dependency direction and layering |
| 44.2 | C | State placement table: local, lifted, context, server-state cache, URL, server, localStorage, OS storage |
| 44.3 | C | Performance: Core Web Vitals, bundle analysis, code splitting, virtualisation, image and font strategy; Electron start-up time |
| 44.4 | C | Security review: CSP, XSS sinks, token storage, CORS, dependency audit, secrets, Electron-specific checks |
| 44.5 | C | Observability: structured logs, request IDs, error reporting, metrics and traces at concept level |
| 44.6 | C | Reviewing AI-generated code: types and any, error paths, authorisation on every route, secrets and logging, effect dependencies, keys, unbounded streams, XSS sinks, missing tests, duplication |
| 44.7 | C | Working with assistants: you draft the structure, they explain, review and test; verify claims; smallest diff; run it |
| 44.8 | C | Reading an unfamiliar codebase fast: entry points, data flow, tests as documentation, git log and blame |
| 44.9 | C | Dependency and licence hygiene: audits, automated update bots, lockfile review |
| 44.10 | W | Architecture decision records, READMEs, runbooks |
| 44.11 | W | Refactoring safely: characterisation tests, small diffs, strangler pattern |
| 44.12 | W | Accessibility standards: WCAG 2.2 AA at a glance |
| 44.13 | A | Micro-frontends; module federation |

**Lab:** Audit Pulse, Desk and Agent Console against the checklists; write the top 10 fixes; apply 3 of them with tests.
**Deliverable / done-when:** A written audit with evidence; three merged fixes with passing tests.

**Self-test (closed book):**
1. Where should 'which agent is selected' live, and why?
2. Name five things you check in any AI-generated diff.
3. Which three changes most reduce your slowest page's load time?

**Classic mistakes:**
- Accepting a diff you cannot explain
- Optimising without a baseline measurement

---

## Day 45 - Vue 3 I: reactivity, templates and components basics
**Mon 11 Jan 2027 | 3 h | Phase 9 - Vue (second framework) | Project: Vue**

**Time plan:** Learn 95 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 15 min
**Why today:** A second framework makes your React knowledge sharper: you will see which ideas are universal and which are React-specific.
**Needs first:** Days 22-26

**You will be able to:**
- Build a Vue 3 app with the Composition API
- Use reactivity, computed values, watchers and refs
- Map Vue concepts to React ones

**Decision cards today:** Card 4: React vs Vue (and where Svelte fits)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 45.1 | C | Vue introduction: a progressive framework (Vue 3.5 is the stable line in Nov 2026; 3.6 with opt-in Vapor Mode is in release-candidate); quick start with create-vue; single-file components; Vue tooling (Vite, Vue DevTools) |
| 45.2 | C | Template syntax: interpolation, directives, attribute binding; creating an application |
| 45.3 | C | Reactivity fundamentals: ref and reactive, deep reactivity, unwrapping and caveats |
| 45.4 | C | Computed properties: caching vs methods, writable computed |
| 45.5 | C | Class and style bindings |
| 45.6 | C | Conditional rendering with v-if and v-show; list rendering with v-for and keys |
| 45.7 | C | Event handling and modifiers; form input bindings and v-model modifiers |
| 45.8 | C | Lifecycle hooks; watchers (watch, watchEffect, flush timing); template refs |
| 45.9 | C | Components basics: defining components, passing props, emitting events, slots introduction |
| 45.10 | D | Decision card 4: React vs Vue (and where Svelte fits) (full card in DECISION_PLAYBOOK.md) |
| 45.11 | W | Vue for React developers: a side-by-side mapping of state, effects, memo, context and keys |

**Lab:** Build B-vue1: a flashcards trainer and a habit tracker in Vue 3 (script setup), the same two apps you built in plain JavaScript and React, so you can compare line counts and mental load.
**Deliverable / done-when:** Both apps work; you can explain ref vs reactive and watch vs watchEffect in your own words.

**Self-test (closed book):**
1. What is the Vue equivalent of useEffect and what is different about dependency tracking?
2. Why does destructuring a reactive object lose reactivity?
3. When would you pick computed over a method?

**Classic mistakes:**
- Destructuring reactive state and losing reactivity
- Mutating props

---

## Day 46 - Vue 3 II: components in depth, composables, routing, Pinia, testing
**Tue 12 Jan 2027 | 3 h | Phase 9 - Vue (second framework) | Project: Vue**

**Time plan:** Learn 68 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 42 min
**Why today:** This finishes the official Vue guide: reusable components and the ecosystem pieces every Vue app uses.
**Needs first:** Day 45

**You will be able to:**
- Design reusable Vue components
- Use composables, Vue Router and Pinia
- Test and ship a Vue app

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 46.1 | C | Component registration; props in depth (validation, boolean casting); component events and emits validation; component v-model; fallthrough attributes ($attrs) |
| 46.2 | C | Slots in depth (named and scoped); provide and inject |
| 46.3 | C | Composables: reusing stateful logic; the difference from mixins and React hooks |
| 46.4 | C | Vue Router: routes, nested routes, navigation guards; state management with Pinia (v4) and the simple reactive store pattern |
| 46.5 | C | Single-file components in depth; Vue tooling; testing Vue with Vitest and Vue Test Utils |
| 46.6 | C | TypeScript with Vue: script setup, typed props and emits, composition API typing |
| 46.7 | C | Vue best practices: production deployment, performance, accessibility, security |
| 46.8 | W | Built-ins: Transition, TransitionGroup, KeepAlive, Teleport, Suspense |
| 46.9 | A | Server-side rendering and Nuxt; custom directives and plugins; render functions |

**Lab:** Port one view of Pulse (the jobs table with filters and live logs) to Vue 3 with Pinia and Vue Router, talking to the same Backend Kit, with two Vitest tests.
**Deliverable / done-when:** The Vue view and the React view behave identically against the same API; you can list three differences.

**Self-test (closed book):**
1. Composable vs React custom hook: what is the same, what differs?
2. When is Pinia worth it over a shared reactive object?
3. How does Vue's ref unwrapping differ in templates and in script?

**Classic mistakes:**
- Mutating Pinia state outside actions with no structure
- Forgetting to type emits

---

## Day 47 - Vue deep dive: the remaining guide pages
**Wed 13 Jan 2027 | 3 h | Phase 9 - Vue (second framework) | Project: Vue**

**Time plan:** Learn 103 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 7 min
**Why today:** Days 45, 46 covered Vue in two passes; this day gives each remaining guide page its own item so the second framework is learned, not skimmed.
**Needs first:** Days 45, 46

**You will be able to:**
- Use the remaining Vue features deliberately
- Compare each with the React equivalent
- Decide when Vue is the better tool

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 47.1 | C | Vue: Fallthrough attributes ($attrs) - read the official page, build one small example, and write its Apply card [docs: components/attrs] |
| 47.2 | C | Vue: Component events and emits - read the official page, build one small example, and write its Apply card [docs: components/events] |
| 47.3 | C | Vue: Props in depth - read the official page, build one small example, and write its Apply card [docs: components/props] |
| 47.4 | C | Vue: Component registration - read the official page, build one small example, and write its Apply card [docs: components/registration] |
| 47.5 | C | Vue: Component v-model - read the official page, build one small example, and write its Apply card [docs: components/v-model] |
| 47.6 | C | Vue: Best practices: accessibility - read the official page, build one small example, and write its Apply card [docs: best-practices/accessibility] |
| 47.7 | C | Vue: Best practices: performance - read the official page, build one small example, and write its Apply card [docs: best-practices/performance] |
| 47.8 | C | Vue: Best practices: production deployment - read the official page, build one small example, and write its Apply card [docs: best-practices/production-deployment] |
| 47.9 | C | Vue: Best practices: security - read the official page, build one small example, and write its Apply card [docs: best-practices/security] |
| 47.10 | C | Vue: Introduction: what Vue is and when to use it - read the official page, build one small example, and write its Apply card [docs: introduction] |
| 47.11 | C | Vue: Quick start with create-vue - read the official page, build one small example, and write its Apply card [docs: quick-start] |
| 47.12 | W | Retrieval: rebuild the habit tracker in Vue from memory |

**Lab:** Port one more view from Pulse to Vue using every item above, and write a one-page comparison with the React version: lines of code, concepts and pitfalls.
**Deliverable / done-when:** A working Vue view and a comparison page you could defend in a design review.

**Self-test (closed book):**
1. Which Vue feature has no direct React equivalent?
2. Where did Vue need fewer lines and where more?
3. Would you choose Vue for your next product, and why or why not?

**Classic mistakes:**
- Writing React in Vue syntax
- Comparing without measuring

---

## Day 48 - Capstone I: scope, build and integrate
**Thu 14 Jan 2027 | 3 h | Phase 10 - Capstone | Project: Capstone**

**Time plan:** Learn 59 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 51 min
**Why today:** Choose one product shape and build it from an empty repository, applying everything; no coding assistant writing your code.
**Needs first:** Days 1-44

**You will be able to:**
- Scope a product to a time budget
- Integrate UI, BFF and FastAPI from scratch
- Make deliberate trade-off decisions

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 48.1 | C | Capstone workflow: write a one-page spec and a rubric; cut scope to what fits ten hours |
| 48.2 | C | Choose ONE: (A) Desktop assistant: Electron + FastAPI sidecar + agent chat + notification + packaged build |
| 48.3 | C | (B) Web ops console, AgentDesk-class: auth + jobs + realtime logs + table + chart + Docker compose + tests, built from the six patterns (31.8) with React, TanStack Router, Query and Table, Tailwind, and an Express BFF with identity pass-through (21.8) |
| 48.4 | C | (C) Agent workspace website: Next.js shell + streaming chat + structured results + SEO + deployment |
| 48.5 | C | Build order: data and contract first, then static UI, then interactivity, then realtime, then polish |
| 48.6 | C | Commit discipline: small commits, a README that gets a stranger to a running app in one command |
| 48.7 | W | Capture a screen recording demo and write a short architecture note |
| 48.8 | A | Stretch goals: offline mode, theming, keyboard shortcuts, accessibility pass |

**Lab:** Build the first 70 percent of your chosen capstone from an empty folder, testing as you go.
**Deliverable / done-when:** A running vertical slice (UI to FastAPI to storage) committed with a README.

**Self-test (closed book):**
1. What did you cut, and why?
2. Where is your contract between UI and API defined?
3. How does a stranger run it?

**Classic mistakes:**
- Starting with styling instead of the data contract
- Scope that cannot fit the time

---

## Day 49 - Capstone II: complete the features, tests and security
**Fri 15 Jan 2027 | 3 h | Phase 10 - Capstone | Project: Capstone**

**Time plan:** Learn 18 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 92 min
**Why today:** Proof you can build it yourself, plus the plan that keeps you improving after the month ends.
**Needs first:** Day 48

**You will be able to:**
- Finish and demo a complete product
- Review it against the rubric
- Plan the next 90 days

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 49.1 | C | Finish the capstone: remaining features, empty/error/loading states, accessibility pass, tests (1 unit + 1 end-to-end minimum), security checklist |
| 49.2 | C | Self-review with the rubric and the Day 44 checklist; list 10 improvements |

**Lab:** Finish the remaining features of your capstone: all empty, loading and error states, tests, the security checklist, and the accessibility pass.
**Deliverable / done-when:** Feature-complete capstone with tests green and the security checklist done.

**Self-test (closed book):**
1. Which requirement did you most underestimate?
2. Where is your authorisation enforced?
3. Which state in your UI is still a blank screen?

**Classic mistakes:**
- Adding features instead of fixing edge states
- Skipping the README and the demo

---

## Day 50 - Capstone III: ship it, demo it, and plan the next 90 days
**Sat 16 Jan 2027 (weekend) | 5 h | Phase 10 - Capstone | Project: Capstone**

**Time plan:** Learn 41 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 124 min
**Why today:** A product is only real when someone else can run it; this day also turns the month into a plan you can keep following.
**Needs first:** Days 1-49

**You will be able to:**
- Ship the capstone as a web deployment or an installer
- Present and score your own work against the rubric
- Plan the next 90 days

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 50.1 | C | Ship: deploy the web app (static host, Vercel or Docker) or produce the desktop installer, with a README that gets a stranger running in one command |
| 50.2 | C | Record a short demo and write an honest 'known limitations' section |
| 50.3 | C | Score yourself with the rubric in the README and list the 10 improvements you would make |
| 50.4 | C | Reflect: which of your skills is weakest and what practice fixes it |
| 50.5 | W | Roadmap for the next 90 days: Tauri (after learning Rust), advanced TypeScript, system design, performance, accessibility depth, design systems, React Native only if phones become relevant |
| 50.6 | A | Open-source contribution workflow; building a public portfolio |

**Lab:** Ship, demo and score the capstone.
**Deliverable / done-when:** Rubric score 80+ (see README).

**Self-test (closed book):**
1. What would you change if this had 1,000 users?
2. Which requirement did you most underestimate?
3. Which skill do you most want to practise next?

**Classic mistakes:**
- Adding features instead of fixing edge states
- Skipping the README and the demo

---
