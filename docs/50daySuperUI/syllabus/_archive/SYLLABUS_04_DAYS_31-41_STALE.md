# Days 31-41: Electron, agentic UIs, review, Vue, capstone

Read `SYLLABUS_00_README_DESIGN.md` first (decisions, budget, coverage, rubric). Rules for every lesson are in `TEACHING_CHARTER.md`.

---

## Day 31 - Electron III: packaging, signing, auto-update and cross-platform behaviour
**Mon 28 Dec 2026 | 3 h | Phase 7 - Desktop (Electron) | Project: Desk**

**Time plan:** Learn 53 min (of 110 available) | Lab 60 min | Self-test and retrieval 10 min | Slack 57 min
**Why today:** A desktop app is only real once someone else can install it; signing and updates are where most first attempts fail.
**Needs first:** Days 20, 29-30

**You will be able to:**
- Produce installers for macOS and Windows
- Understand signing and notarisation
- Ship updates safely

**Syllabus** (C = master it, W = working knowledge with docs open, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 31.1 | C | Packaging with electron-builder or Electron Forge: config, asar, per-platform targets (dmg/zip, nsis/msix), universal macOS arm64 + x64 |
| 31.2 | C | macOS: Developer ID signing, hardened runtime, entitlements, notarisation with notarytool, stapling; Windows signing options |
| 31.3 | C | Auto-update: electron-updater feeds, update channels, staged rollout, rollback; update security |
| 31.4 | C | Release pipeline: CI matrix for macOS/Windows/Linux, secrets handling, artifacts to GitHub Releases; versioning |
| 31.5 | C | Cross-platform differences: menu bar vs window menu, shortcuts, title bars, file paths, fonts, high-DPI |
| 31.6 | W | Logging and crash diagnostics (electron-log); opt-in telemetry |
| 31.7 | W | End-to-end testing of Electron with Playwright |
| 31.8 | W | Electron performance: start-up time, memory, bundle size, lazy windows |
| 31.9 | A | Mac App Store and MSIX distribution |

**Lab:** Build Desk installers (ad-hoc signed if you have no Apple Developer account) and write a release checklist documenting every signing step you cannot yet perform.
**Deliverable / done-when:** Installable artifact for your OS, plus a precise checklist of what notarisation and Windows signing still need.

**Self-test (closed book):**
1. What does notarisation prove, and what does it not?
2. Why must updates be signed?
3. What breaks on Windows that works on macOS?

**Classic mistakes:**
- Publishing unsigned installers 'for now'
- Putting signing certificates in the repository

---

## Day 32 - Electron deepening: windows, hardening, processes and testing
**Tue 29 Dec 2026 | 3 h | Phase 7 - Desktop (Electron) | Project: Desk**

**Time plan:** Learn 57 min (of 110 available) | Lab 60 min | Self-test and retrieval 10 min | Slack 53 min
**Why today:** Days 29-31 built a shippable app; this finishes the official Electron guides so you can customise, harden and test it.
**Needs first:** Days 29-31

**You will be able to:**
- Customise windows and title bars
- Harden an Electron app and use utility processes
- Debug, test and measure it

**Syllabus** (C = master it, W = working knowledge with docs open, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 32.1 | C | Window customization: frameless windows, custom title bars, custom window styles, custom window interactions and drag regions |
| 32.2 | C | Accessibility in Electron; DevTools extensions; debugging the main process and debugging in VS Code |
| 32.3 | C | ES modules in Electron; message ports and utility processes for multithreading |
| 32.4 | C | Electron Fuses and ASAR hardening; Electron versioning and the support timeline; Forge vs electron-builder overview |
| 32.5 | C | Online and offline events; progress bars; web embeds (webview vs iframe vs WebContentsView) |
| 32.6 | C | Native Node modules; macOS dock and Windows taskbar integration; crash reporting; performance |
| 32.7 | C | Automated testing for Electron with Playwright; the tutorial's adding-features recap |
| 32.8 | A | Mac App Store and Windows Store distribution |

**Lab:** Add to Desk: a custom title bar with drag regions, a utility process doing background work with message ports, fuses configured, an offline banner, and a Playwright-for-Electron test that launches the app.
**Deliverable / done-when:** The app is frameless, hardened and tested; startup time measured before and after.

**Self-test (closed book):**
1. What do Fuses protect against?
2. Why use a utility process instead of the main process for heavy work?
3. How do you keep a custom title bar accessible?

**Classic mistakes:**
- Doing heavy work in the main process
- Frameless windows with no draggable region

---

## Day 33 - Agentic UI I: a streaming chat against any agent API
**Wed 30 Dec 2026 | 3 h | Phase 8 - Agentic and automation UIs, architecture | Project: Agent Console**

**Time plan:** Learn 73 min (of 110 available) | Lab 60 min | Self-test and retrieval 10 min | Slack 37 min
**Why today:** The agent is yours and lives behind FastAPI; the UI's job is to stream, render and persist reliably. This pattern also drops into Desk and Pulse.
**Needs first:** Days 13, 15-16, 21-25

**You will be able to:**
- Stream an agent's answer into a robust chat UI
- Adapt a FastAPI SSE stream to a UI message model
- Render markdown and tool calls safely

**Syllabus** (C = master it, W = working knowledge with docs open, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 33.1 | C | The UI message model: parts (text, reasoning, tool, data, file, source); status states; stop and regenerate |
| 33.2 | C | Vercel AI SDK UI (useChat) and its transports; or your own hook; trade-offs and lock-in |
| 33.3 | C | Adapting your FastAPI SSE events to the UI stream (a pure, testable translation function in the BFF or Next route) |
| 33.4 | C | Sending only the new message when the agent keeps its own history; request shape and IDs |
| 33.5 | C | Streaming markdown rendering safely: sanitisation, code blocks, tables, link rel; never inject model HTML |
| 33.6 | C | Tool-call UI: input/output parts, progress rows, collapsible reasoning |
| 33.7 | C | Persisting messages and re-hydrating history; resume after a dropped connection with a cursor |
| 33.8 | C | Long transcripts: message virtualisation and scroll anchoring |
| 33.9 | W | Attachments, citations and sources; feedback thumbs; edit-and-resend |
| 33.10 | W | Token streaming performance in React: batching and flush intervals |
| 33.11 | A | AG-UI and other agent-UI protocols; voice interfaces |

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

## Day 34 - Agentic UI II: patterns for serious agent products
**Thu 31 Dec 2026 | 3 h | Phase 8 - Agentic and automation UIs, architecture | Project: Agent Console**

**Time plan:** Learn 69 min (of 110 available) | Lab 60 min | Self-test and retrieval 10 min | Slack 41 min
**Why today:** Production agent UIs are mostly about control, trust and long-running work, not just chat bubbles.
**Needs first:** Days 26, 33

**You will be able to:**
- Design approval and interruption flows
- Render structured outputs safely
- Handle long-running and failed work gracefully

**Syllabus** (C = master it, W = working knowledge with docs open, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 34.1 | C | Human-in-the-loop: approval cards, interrupt and resume, confirmation before side effects |
| 34.2 | C | Slot-filling: forms for missing parameters instead of free-text back-and-forth |
| 34.3 | C | Structured outputs: validate a JSON spec with Zod, then render tables, charts or cards through a component registry |
| 34.4 | C | Long-running tasks: progress, cancel, background completion, notifications, reconnect |
| 34.5 | C | Agent and scope selection; showing routing decisions; permission-gated features enforced on the server |
| 34.6 | C | Failure UX: rate limits, timeouts, partial results, retries, honest error messages |
| 34.7 | C | State placement in chat apps and performance with very long transcripts |
| 34.8 | W | Telemetry, feedback loops and evaluation hooks |
| 34.9 | W | Voice and audio basics: MediaRecorder, speech synthesis |
| 34.10 | W | Attachments: image and file previews, size limits, validation |
| 34.11 | A | Multi-agent visualisation; voice and multimodal input |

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

## Day 35 - Automation and internal-tool UIs
**Fri 01 Jan 2027 | 3 h | Phase 8 - Agentic and automation UIs, architecture | Project: Pulse**

**Time plan:** Learn 69 min (of 110 available) | Lab 60 min | Self-test and retrieval 10 min | Slack 41 min
**Why today:** A large portion of valuable software is job runners, admin consoles and dashboards; this day extends Pulse into those generic patterns.
**Needs first:** Days 20, 24-26

**You will be able to:**
- Build admin and automation interfaces
- Handle files and heavy work in the browser
- Design realtime dashboards

**Syllabus** (C = master it, W = working knowledge with docs open, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 35.1 | C | Job runner UI: start, monitor, cancel, retry; status models; history and audit trail |
| 35.2 | C | Scheduling UI: cron expressions, time zones, next-run preview; backend scheduling stays in FastAPI |
| 35.3 | C | CRUD at scale: tables, filters, bulk actions, optimistic updates, role-based UI |
| 35.4 | C | Realtime dashboards: charts fed by SSE/WebSocket; throttling updates; backpressure |
| 35.5 | C | File workflows: upload, download, CSV export, drag and drop, large files with progress |
| 35.6 | C | Web Workers for heavy parsing so the UI stays responsive |
| 35.7 | C | Installable web apps: PWA manifest and service-worker caching strategies |
| 35.8 | C | Browser extension (Manifest V3) that calls your localhost FastAPI: permissions, service worker, content scripts, messaging |
| 35.9 | W | Local-first and offline basics: IndexedDB, sync concepts, service workers / PWA |
| 35.10 | A | Embedding spreadsheets and rich editors |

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

## Day 36 - Architecture, performance, security review and working with AI assistants
**Sat 02 Jan 2027 (weekend) | 5 h | Phase 8 - Agentic and automation UIs, architecture | Project: Portfolio**

**Time plan:** Learn 85 min (of 165 available) | Lab 120 min | Self-test and retrieval 15 min | Slack 80 min
**Why today:** This is where you become the person who can own a codebase: structure it, measure it, secure it, and review what an assistant produces.
**Needs first:** Days 1-35

**You will be able to:**
- Structure a multi-app repository
- Measure and fix performance
- Review code, including AI-generated code, critically

**Syllabus** (C = master it, W = working knowledge with docs open, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 36.1 | C | Monorepo layout: apps, packages/ui, packages/api (generated client), shared config; dependency direction and layering |
| 36.2 | C | State placement table: local, lifted, context, server-state cache, URL, server, localStorage, OS storage |
| 36.3 | C | Performance: Core Web Vitals, bundle analysis, code splitting, virtualisation, image and font strategy; Electron start-up time |
| 36.4 | C | Security review: CSP, XSS sinks, token storage, CORS, dependency audit, secrets, Electron-specific checks |
| 36.5 | C | Observability: structured logs, request IDs, error reporting, metrics and traces at concept level |
| 36.6 | C | Reviewing AI-generated code: types and any, error paths, authorisation on every route, secrets and logging, effect dependencies, keys, unbounded streams, XSS sinks, missing tests, duplication |
| 36.7 | C | Working with assistants: you draft the structure, they explain, review and test; verify claims; smallest diff; run it |
| 36.8 | C | Reading an unfamiliar codebase fast: entry points, data flow, tests as documentation, git log and blame |
| 36.9 | C | Dependency and licence hygiene: audits, automated update bots, lockfile review |
| 36.10 | W | Architecture decision records, READMEs, runbooks |
| 36.11 | W | Refactoring safely: characterisation tests, small diffs, strangler pattern |
| 36.12 | W | Accessibility standards: WCAG 2.2 AA at a glance |
| 36.13 | A | Micro-frontends; module federation |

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

## Day 37 - Vue 3 I: reactivity, templates and components basics
**Sun 03 Jan 2027 (weekend) | 5 h | Phase 9 - Vue (second framework) | Project: Vue**

**Time plan:** Learn 76 min (of 165 available) | Lab 120 min | Self-test and retrieval 15 min | Slack 89 min
**Why today:** A second framework makes your React knowledge sharper: you will see which ideas are universal and which are React-specific.
**Needs first:** Days 21-24

**You will be able to:**
- Build a Vue 3 app with the Composition API
- Use reactivity, computed values, watchers and refs
- Map Vue concepts to React ones

**Syllabus** (C = master it, W = working knowledge with docs open, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 37.1 | C | Vue introduction: a progressive framework; quick start with create-vue; single-file components; Vue tooling (Vite, Vue DevTools) |
| 37.2 | C | Template syntax: interpolation, directives, attribute binding; creating an application |
| 37.3 | C | Reactivity fundamentals: ref and reactive, deep reactivity, unwrapping and caveats |
| 37.4 | C | Computed properties: caching vs methods, writable computed |
| 37.5 | C | Class and style bindings |
| 37.6 | C | Conditional rendering with v-if and v-show; list rendering with v-for and keys |
| 37.7 | C | Event handling and modifiers; form input bindings and v-model modifiers |
| 37.8 | C | Lifecycle hooks; watchers (watch, watchEffect, flush timing); template refs |
| 37.9 | C | Components basics: defining components, passing props, emitting events, slots introduction |
| 37.10 | W | Vue for React developers: a side-by-side mapping of state, effects, memo, context and keys |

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

## Day 38 - Vue 3 II: components in depth, composables, routing, Pinia, testing
**Mon 04 Jan 2027 | 3 h | Phase 9 - Vue (second framework) | Project: Vue**

**Time plan:** Learn 61 min (of 110 available) | Lab 60 min | Self-test and retrieval 10 min | Slack 49 min
**Why today:** This finishes the official Vue guide: reusable components and the ecosystem pieces every Vue app uses.
**Needs first:** Day 37

**You will be able to:**
- Design reusable Vue components
- Use composables, Vue Router and Pinia
- Test and ship a Vue app

**Syllabus** (C = master it, W = working knowledge with docs open, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 38.1 | C | Component registration; props in depth (validation, boolean casting); component events and emits validation; component v-model; fallthrough attributes ($attrs) |
| 38.2 | C | Slots in depth (named and scoped); provide and inject |
| 38.3 | C | Composables: reusing stateful logic; the difference from mixins and React hooks |
| 38.4 | C | Vue Router: routes, nested routes, navigation guards; state management with Pinia (and the simple reactive store pattern) |
| 38.5 | C | Single-file components in depth; Vue tooling; testing Vue with Vitest and Vue Test Utils |
| 38.6 | C | TypeScript with Vue: script setup, typed props and emits, composition API typing |
| 38.7 | C | Vue best practices: production deployment, performance, accessibility, security |
| 38.8 | W | Built-ins: Transition, TransitionGroup, KeepAlive, Teleport, Suspense |
| 38.9 | A | Server-side rendering and Nuxt; custom directives and plugins; render functions |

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

## Day 39 - Capstone I: scope, build and integrate
**Tue 05 Jan 2027 | 3 h | Phase 10 - Capstone | Project: Capstone**

**Time plan:** Learn 53 min (of 110 available) | Lab 60 min | Self-test and retrieval 10 min | Slack 57 min
**Why today:** Choose one product shape and build it from an empty repository, applying everything; no coding assistant writing your code.
**Needs first:** Days 1-36

**You will be able to:**
- Scope a product to a time budget
- Integrate UI, BFF and FastAPI from scratch
- Make deliberate trade-off decisions

**Syllabus** (C = master it, W = working knowledge with docs open, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 39.1 | C | Capstone workflow: write a one-page spec and a rubric; cut scope to what fits ten hours |
| 39.2 | C | Choose ONE: (A) Desktop assistant: Electron + FastAPI sidecar + agent chat + notification + packaged build |
| 39.3 | C | (B) Web ops console: auth + jobs + realtime logs + table + chart + Docker compose + tests |
| 39.4 | C | (C) Agent workspace website: Next.js shell + streaming chat + structured results + SEO + deployment |
| 39.5 | C | Build order: data and contract first, then static UI, then interactivity, then realtime, then polish |
| 39.6 | C | Commit discipline: small commits, a README that gets a stranger to a running app in one command |
| 39.7 | W | Capture a screen recording demo and write a short architecture note |
| 39.8 | A | Stretch goals: offline mode, theming, keyboard shortcuts, accessibility pass |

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

## Day 40 - Capstone II: complete the features, tests and security
**Wed 06 Jan 2027 | 3 h | Phase 10 - Capstone | Project: Capstone**

**Time plan:** Learn 16 min (of 110 available) | Lab 60 min | Self-test and retrieval 10 min | Slack 94 min
**Why today:** Proof you can build it yourself, plus the plan that keeps you improving after the month ends.
**Needs first:** Day 39

**You will be able to:**
- Finish and demo a complete product
- Review it against the rubric
- Plan the next 90 days

**Syllabus** (C = master it, W = working knowledge with docs open, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 40.1 | C | Finish the capstone: remaining features, empty/error/loading states, accessibility pass, tests (1 unit + 1 end-to-end minimum), security checklist |
| 40.2 | C | Self-review with the rubric and the Day 36 checklist; list 10 improvements |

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

## Day 41 - Capstone III: ship it, demo it, and plan the next 90 days
**Thu 07 Jan 2027 | 3 h | Phase 10 - Capstone | Project: Capstone**

**Time plan:** Learn 37 min (of 110 available) | Lab 60 min | Self-test and retrieval 10 min | Slack 73 min
**Why today:** A product is only real when someone else can run it; this day also turns the month into a plan you can keep following.
**Needs first:** Days 1-40

**You will be able to:**
- Ship the capstone as a web deployment or an installer
- Present and score your own work against the rubric
- Plan the next 90 days

**Syllabus** (C = master it, W = working knowledge with docs open, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 41.1 | C | Ship: deploy the web app (static host, Vercel or Docker) or produce the desktop installer, with a README that gets a stranger running in one command |
| 41.2 | C | Record a short demo and write an honest 'known limitations' section |
| 41.3 | C | Score yourself with the rubric in the README and list the 10 improvements you would make |
| 41.4 | C | Reflect: which of your skills is weakest and what practice fixes it |
| 41.5 | W | Roadmap for the next 90 days: Tauri (after learning Rust), advanced TypeScript, system design, performance, accessibility depth, design systems, React Native only if phones become relevant |
| 41.6 | A | Open-source contribution workflow; building a public portfolio |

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
