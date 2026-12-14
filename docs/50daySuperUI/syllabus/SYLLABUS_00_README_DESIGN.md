# Full-Stack UI Engineer - 50-Day Plan to 16 January 2027 (v5, Option C)
> **Read first (10 Dec 2026):** the course now runs as the **mentor edition** over 15 weeks, **Mon 14 Dec 2026 to Sun 28 Mar 2027**, at 15 hours a week. The dates in this file and in the day files are the original 50-day plan and are **superseded by `WEEKS.md`**. The content of every day is unchanged. Start with `BOOTCAMP_V2_MENTOR_EDITION.md`.
>
> **Changed 13 Dec 2026 (Charter R19, the textbook standard):** the time model in this file ("core item 9 min including the Apply line", sections 3 and 14) is **retired**. It was the root cause of shallow lessons: it gave a topic such as Flexbox nine minutes. From now on every topic gets a topic map of all its subtopics, the lesson covers 100% of it, and the calendar is computed from the topic maps (`WEEKS.md`). The **list of days and items stays** as the syllabus's content; the **minutes and hours do not**.

**Decision recorded:** you chose Option C (judgment layer + the 70% gaps + UI craft + motion + reliability and performance). This version implements it, and it **corrects my earlier cost estimate** (section 3).

## 1. What this version does, and what it corrects
| Item | Result |
|---|---|
| Length | **50 days: Sat 28 Nov 2026 to Sat 16 Jan 2027**, 180 hours (3 h weekdays, 5 h weekends - my assumption) |
| Judgment layer | **26 decision cards** taught on named days (section 6) and an **Apply line on every core item** (where it is used, why, when NOT). Checked by `lesson_lint.py` for "Where it is used" in every concept section (the "When NOT" line is required by the Charter, rule R9, but is not machine-checked) |
| 70% rule | Re-audited with **exact documentation links** per item: every counted technology is at or above 70% depth-adjusted (section 4) |
| New modules | UI craft (Day 6), Motion (Day 33), Reliability and performance (Day 30) and six deep-dive days (JavaScript, Node/Express, Vitest, Next.js, Vue, plus a React/UI consolidation build) |
| Corrections | (1) **My Option C estimate was too low**: the Apply lines and cards cost more than I priced. (2) **React is 19.3**, not 19.2 (released 9 Sep 2026). (3) **Next.js is 16.4** and recommends Cache Components. (4) **Vue's stable line is 3.5.x**; Vapor Mode (3.6) is still in release-candidate. (5) Two sources claiming Vapor is stable were rejected in favour of dated primary sources |

## 2. Verified baseline (checked 28 Nov 2026)
| Item | Status |
|---|---|
| Node.js | **26 is LTS** (since 28 Oct 2026); 20 is end-of-life |
| React | **19.3** (9 Sep 2026): `<ViewTransition>` and Fragment Refs stable, no breaking changes; React Compiler 1.0 stable |
| TypeScript | **7.0** (8 Jul 2026, native compiler); the language you learn is unchanged |
| Next.js | **16.4** (6 Oct 2026): Cache Components recommended for every app and the default from Next.js 17; Turbopack stable and default; `proxy.ts` replaces middleware |
| Vue | **3.5.x stable** (3.5.45 in Nov 2026); **3.6 with opt-in Vapor Mode is release-candidate**; Pinia is v4 |
| Vite | **8.x** (8.3.x in Nov 2026) |
| Electron | **45.x** stable; since Electron 42, macOS notifications need a code-signed app |
| Not re-verified today | Tailwind v4 and Vitest minor versions: each lesson pins and states the exact version on the day it is written |

## 3. The honest budget (and the correction)
*Updated 8 Dec 2026: 12 items were added for the AgentDesk target (`platform/AGENTDESK_TARGET_AND_GAPS.md`), adding 63 learning minutes on Days 21, 22, 26, 28 and 31. The figures below include them.*

**Time available:** 180 h. **Model effort for everything:** 149.9 h (core item 9 min including the Apply line, decision card 10, working 4, aware 1, plus labs and tests). **Every one of the 50 days individually fits its slot** (re-checked on 8 Dec 2026). The question is pace:

| Your pace vs the model | Hours needed | Share of your 180 h | Result |
|---|---|---|---|
| 1.0x | 150 h | 83% | fits |
| 1.1x | 165 h | 92% | fits |
| 1.2x | 180 h | 100% | fits, with no margin |
| 1.3x | 195 h | 108% | **over by 15 h** |

**I said Option C would end on 16 Jan and fit. That was optimistic.** My pricing missed part of the Apply-line cost. The plan fits if you run **up to about 20% slower than the model**; at the 30% I assumed in earlier versions you would be about 15 h short. You have three valves, in this order:
1. **Skip working and aware reading** (126 working + 42 aware items): gives back about 12 h at a 1.3x pace, which brings the 1.3x case to 183 h (102%).
2. **The capstone days absorb overruns:** Days 48-50 are mostly open building time; they have about 4.5 h of unused slot.
3. **Extend by up to four days** (to about Wed 20 Jan) if you want the full 1.3x safety margin. Say so and I will rebuild.
**Two holidays:** 25 Dec and 1 Jan are counted as working days; if you take them off, valve 3 becomes necessary.
**Never cut:** Days 14, 15, 19, 22, 23, 37, 38, 41, 50.

## 4. Coverage, re-audited on this syllabus
Method: for 13 technologies, the official learning-path pages (collected live from the documentation repositories) are matched to the **written syllabus text**. A page is covered by an item through an **exact link** (`[docs: ...]` on the item, used by the deep-dive days) or a marker phrase. Each page then gets only its share of the item's minutes (an item covering four pages counts each at 25%). Tailwind is judged by 11 concepts plus 16 utility families. Hyper-advanced pages are excluded (your 30% allowance). Tauri is parked.

| Technology | v3 | Breadth | **Depth-adjusted** | Units | Pages with an exact link | >= 70% |
|---|---|---|---|---|---|---|
| Tailwind (concepts + families) | 57% | 100% | **71%** | 27 | 0 | yes |
| DOM/Browser (javascript.info Part 2) | 53% | 100% | **71%** | 31 | 0 | yes |
| HTML+CSS+a11y+forms (MDN learn core) | 62% | 99% | **72%** | 54 | 0 | yes |
| Electron (tutorial/guides) | 65% | 100% | **72%** | 50 | 1 | yes |
| Vitest (guide) | 13% | 100% | **72%** | 27 | 11 | yes |
| Next.js (getting-started + guides) | 47% | 100% | **74%** | 58 | 11 | yes |
| Vue (vuejs.org/guide) | 0% | 100% | **74%** | 33 | 11 | yes |
| JavaScript (javascript.info Part 1) | 62% | 99% | **75%** | 79 | 5 | yes |
| Node.js (official learn) | 57% | 99% | **75%** | 46 | 3 | yes |
| Express (5x docs) | 50% | 100% | **80%** | 11 | 3 | yes |
| Vite (guide) | 38% | 100% | **83%** | 12 | 2 | yes |
| React (react.dev/learn) | 82% | 97% | **85%** | 38 | 0 | yes |
| TypeScript (handbook) | 74% | 100% | **85%** | 17 | 0 | yes |

**Overall: 53% (v3) -> 99% breadth -> 75% depth-adjusted.** All technologies are at or above 70%.
**What this proves and does not prove.** It proves each topic has a named, weighted place in the plan. It does **not** measure learning, and pages already counted in v3 keep their v3 judgements.

## 5. Capability probe (51 capabilities a builder of polished, scalable, robust apps needs)
**Result now: 36 covered, 4 thin, 11 missing** (before this version: 24, 5, 22). The probe checks whether an item names the capability, not teaching quality.
**Missing, on purpose (they are the Quarter-1 modules E3, E6, E7, not part of Option C):**
- [Hyper-functional] Comboboxes, date pickers, multi-select, tag inputs
- [Hyper-functional] Undo/redo and command history
- [Hyper-functional] Search: fuzzy client-side and full-text server-side
- [Hyper-functional] Maps and geospatial UI
- [Hyper-functional] Autosave, drafts, conflict handling
- [Product] Payments and billing (Stripe-style)
- [Product] Transactional email and notifications
- [Product] Product analytics and event tracking
- [Product] Privacy, consent and legal basics (cookies, GDPR)
- [Product] Content management and docs sites (MDX/CMS)
- [Architecture] State machines for complex flows (wizards, multi-step)
**Thin:**
- [Visual craft] Design handoff and reading Figma designs
- [Hyper-functional] Rich text and markdown editors
- [Agentic UX] Trust UX: citations, confidence, traces, feedback
- [Architecture] Component library architecture, tokens, Storybook

## 6. The 26 decision cards (full text in `DECISION_PLAYBOOK.md`)
| # | Decision | Taught on |
|---|---|---|
| 1 | Flexbox vs Grid | Day 2 |
| 2 | Plain CSS vs CSS Modules vs Tailwind vs CSS-in-JS | Day 5 |
| 3 | shadcn/ui vs MUI or Mantine vs your own components | Day 27 |
| 4 | React vs Vue (and where Svelte fits) | Day 45 |
| 5 | React SPA (Vite) vs Next.js vs Astro | Day 35 |
| 6 | CSR vs SSR vs SSG vs ISR vs islands | Day 34 |
| 7 | Node.js vs Express vs Fastify vs Hono vs NestJS | Day 19 |
| 8 | BFF (Backend for Frontend) vs calling FastAPI directly | Day 24 |
| 9 | REST vs GraphQL vs tRPC vs a generated OpenAPI client | Day 18 |
| 10 | SSE vs WebSocket vs polling | Day 15 |
| 11 | State: useState vs Context vs Zustand vs server-state (SWR/TanStack Query) vs the URL | Day 26 |
| 12 | localStorage vs IndexedDB vs cookies vs SQLite (desktop) | Day 9 |
| 13 | Auth: cookie sessions vs tokens in localStorage vs OIDC with PKCE | Day 24 |
| 14 | Electron vs Tauri vs PWA vs native | Day 37 |
| 15 | Animation: CSS vs Motion (React) vs GSAP vs View Transitions | Day 33 |
| 16 | Testing: unit vs component vs end-to-end, Vitest vs Jest, Playwright vs Cypress | Day 32 |
| 17 | Forms: native HTML vs React Hook Form vs server actions | Day 22 |
| 18 | Charts: Recharts vs ECharts vs D3 vs raw SVG or canvas | Day 27 |
| 19 | Where to deploy: static host vs Vercel vs containers vs Kubernetes | Day 25 |
| 20 | Icons: SVG icon libraries vs inline SVG vs sprites vs icon fonts vs emoji | Day 6 |
| 21 | Image formats and delivery: JPEG vs PNG vs WebP vs AVIF vs SVG | Day 30 |
| 22 | Fonts: system stack vs self-hosted web fonts vs variable fonts vs a font CDN | Day 6 |
| 23 | Error monitoring: hosted service vs self-hosted vs logs only | Day 30 |
| 24 | Feature flags: configuration vs a flag service vs build-time switches | Day 30 |
| 25 | Performance: what to try first | Day 30 |
| 26 | Routing: React Router vs TanStack Router | Day 26 |

## 7. The Build Ladder
| Build | Stack added | You build | Where |
|---|---|---|---|
| **B1** | HTML | Recipe card and menu page | Day 1 |
| **B2** | + CSS | Coffee-shop landing page, responsive, dark mode | Days 2-3; ships on Day 13 |
| **B3** | + Tailwind | The same page rebuilt, then a pricing page | Day 5 |
| **B-craft** | + UI craft | Redesign with a token file, icons, empty state, onboarding | Day 6 |
| **B4** | + JavaScript | Flashcards trainer; kanban with drag and drop | Days 9, 10 |
| **B5** | + fetch, SSE | Live job board against a mock backend | Days 14-15 |
| **B6** | + Node | Downloads-folder organiser CLI | Day 20 |
| **B7** | + Express | Notes API with static front end and validation | Days 20, 21 |
| **B8** | + TypeScript | Flashcards ported to TypeScript, types generated from OpenAPI | Days 17-18 |
| **B9** | + React | Habit board, then live log viewer | Days 22-23 |
| **B10** | + Router, data layer, UI kit | Support-ticket console with tests | Days 26-28, finished on Day 31 |
| **B-motion** | + Motion | Animated list, drag-to-reorder, ViewTransition | Day 33 |
| **B-reliability** | + monitoring | Error capture, Web Vitals, retries, a feature flag | Day 30 |
| **B11** | + agent API | RAG Q&A with citation chips | Day 41 |
| **B12** | + agent API | NL-to-SQL explorer with approval | Day 42 |
| **B13** | + agent API | Document OCR validator (capstone menu) | Days 48-50 |
| **B14** | + agent API | Automation runner: jobs, schedules, logs, audit | Day 43 |
| **B15** | + Next.js | Product website with docs and waitlist | Days 34, 35, 36 |
| **B16** | + Electron | Quick-capture desktop assistant with FastAPI sidecar | Days 37-39, 40 |
| **B17** | everything | The Launch Kit template repo | Day 44 |
| **B18** | + Vue | Flashcards and habit tracker in Vue; one Pulse view ported | Days 45-46, 47 |

## 8. Parked / deferred (on purpose)
| Item | Why | When |
|---|---|---|
| **Tauri** | Requires Rust (verified in its docs) | After this plan, once you have time for Rust |
| **E3 Hyper-functional components** (comboboxes, rich text, undo/redo, search, maps, collaboration, state machines) | Not in Option C | Quarter-1 module, written on demand |
| **E6 Product readiness** (payments, email, analytics, privacy, CMS) | Not in Option C | Quarter-1 module |
| **E7 Stack decision workshop** | Not in Option C; the 26 cards carry the core of it | Quarter-1 module |
| Vue Vapor Mode as a stable feature | Release-candidate only | After Vue 3.6 is stable |
| Node-API, native addons, Next.js and Vitest advanced pages, Electron native code, store submission, GraphQL, Svelte, React Native, WebGL | Hyper-advanced or out of scope | Later |

## 9. Phases
| Phase | Days | Contents |
|---|---|---|
| Phase 1 - Web foundations, networking, CSS, Tailwind and UI craft | 1-6 | D1 Networking, the web platform and semantic HTML; D2 CSS; D3 Responsive design, theming, accessibility and Git; D4 HTML and CSS in depth; D5 Tailwind CSS v4; D6 UI craft for developers |
| Phase 2 - JavaScript, browser, tooling and realtime | 7-15 | D7 JavaScript core; D8 JavaScript core II; D9 The DOM, events and browser storage; D10 Browser APIs and events in depth; D11 JavaScript in depth; D12 JavaScript deep dive; D13 Tooling; D14 Async JavaScript, fetch, REST, CORS - and your FastAPI Backend Kit; D15 Streaming and realtime |
| Phase 3 - TypeScript and typed contracts | 16-18 | D16 TypeScript I; D17 TypeScript II; D18 TypeScript III |
| Phase 4 - Node, security and deployment | 19-21, 24-25 | D19 Node.js runtime and server-side JavaScript - including supervising a child process; D20 Node.js and Express in depth; D21 Node.js and Express deep dive; D24 BFF, authentication and web security; D25 Docker, compose, reverse proxies and the deployment landscape |
| Phase 5 - React, UI system, motion, testing and reliability | 22-23, 26-33 | D22 React I; D23 React II; D26 React III; D27 The UI system; D28 Quality; D29 Vite and Vitest in depth; D30 Reliability, performance and safe releases; D31 React and UI consolidation; D32 Vitest deep dive; D33 Motion and micro-interactions |
| Phase 6 - Websites (Next.js) | 34-36 | D34 Next.js; D35 Next.js in depth; D36 Next.js deep dive II |
| Phase 7 - Desktop (Electron) | 37-40 | D37 Electron I; D38 Electron II; D39 Electron III; D40 Electron deepening |
| Phase 8 - Agentic and automation UIs, architecture | 41-44 | D41 Agentic UI I; D42 Agentic UI II; D43 Automation and internal-tool UIs; D44 Architecture, performance, security review and working with AI assistants |
| Phase 9 - Vue (second framework) | 45-47 | D45 Vue 3 I; D46 Vue 3 II; D47 Vue deep dive |
| Phase 10 - Capstone | 48-50 | D48 Capstone I; D49 Capstone II; D50 Capstone III |

## 10. Assessment
**Checkpoints:** Day 13 (SiteKit live; labelled "Checkpoint 1" in its day page), Day 24 (BFF with auth), Day 28 (Pulse v1 complete; labelled "Checkpoint 2" in its day page), Day 31 (B10 shipped), Day 39 (Desk installable). *Reconciled 30 Nov 2026: this list had omitted Day 28, and Days 24, 31 and 39 are milestones named here but not labelled "Checkpoint" in their own day pages.* **Capstone (Days 48-50, about 11 h):** one archetype in a domain you choose, shipped as a web app or desktop installer, with the 100-point rubric (works end to end 20, contract and types 15, UX and accessibility 15, security and auth 15, tests 15, streaming correctness 10, delivery 10; pass at 80).

## 11. Working rules
You write the first draft; assistants explain and review. Install packages through your Artifactory registry only. Never commit `.env`. Use personal, non-company content for any public hosting. Never send company data to an external error-monitoring or analytics service unless it is an approved one. Lessons follow `TEACHING_CHARTER.md` (the reader rules, the effort rule and the method) and pass `lesson_lint.py`.

## 12. Trims I made to fit slots (nothing else was cut)
| Where | Item | Change |
|---|---|---|
| Day 4 (HTML and CSS in depth) | Multiple-column layout | core -> working |
| Day 29 (Vite and Vitest in depth) | Mocking timers, dates and globals | core -> working |
| Day 29 (Vite and Vitest in depth) | Debugging tests in VS Code | core -> working |
| Day 29 (Vite and Vitest in depth) | Reporters, the Vitest UI | core -> working |
| Day 35 (Next.js in depth) | Rendering philosophy | core -> working |
| Day 35 (Next.js in depth) | PWAs and offline support | core -> working |
Each trimmed topic still appears; its pages are either covered by a dedicated deep-dive day or are lower value.

## 13. Teaching design and assignments (new, from the Teaching Charter v3)
Every day now opens with **how it is taught**, derived from the nature of the topic: an **archetype** (12 kinds of knowledge), an explanation **spine** (12 moves), a real-scenario **hook**, and 4 to 6 **layers** ordered outer shell to core, each answering one question whose cracks lead to the next. The C/W/A table is the **coverage checklist**: every item is taught inside one layer. All 12 archetypes and all 12 spines are used; the full design is in `LESSON_DESIGN_MAP.md`.
**Assignments:** each day has a bank of **5 scenario seeds** (2 easy, 2 medium, 1 hard) = **250 seeds**, and an **interview surface** (what an interviewer could probe). A **core pick** fits the lab (weekday: 1 E + 1 M, 30 min; weekend: 1 E + 1 M + 1 H, 70 min); the rest is your interview bank for spaced practice and for after 16 January. A worked example of the standard is Day 2's exercise M1 and its solution (`cc-course/d2/EXERCISES.md` and `SOLUTIONS.md`), whose answers were checked at several widths in a real browser.
**Honest limits:** (1) the 250 are **seeds**; each is written in full (solution, twist, follow-ups, check) when its lesson is written. (2) Assignments take about half of a weekday lab, so **weekday builds get about 30 minutes**; larger builds already span several days and finish on weekends. If you prefer more build time over assignments, tell me. (3) **Mock interview rounds are optional** inside the 50 days (no spare slot) and are the first thing to do after 16 January. (4) 'Interview-ready' is made **measurable** by each lesson's coverage map; it is not promised by the schedule alone.

## 14. Day index
| Day | Date | Hours | Topic | Project | Core / Decision / Working / Aware |
|---|---|---|---|---|---|
| 1 | Sat 28 Nov | 5 h | Networking, the web platform and semantic HTML | P1 SiteKit | 13 / 0 / 3 / 2 |
| 2 | Sun 29 Nov | 5 h | CSS: the cascade, Flexbox and Grid | P1 SiteKit | 10 / 1 / 3 / 1 |
| 3 | Mon 30 Nov | 3 h | Responsive design, theming, accessibility and Git | P1 SiteKit | 6 / 0 / 4 / 1 |
| 4 | Tue 01 Dec | 3 h | HTML and CSS in depth: media, SVG, tables, text, selectors, debugging, accessibility | P1 SiteKit | 11 / 0 / 2 / 1 |
| 5 | Wed 02 Dec | 3 h | Tailwind CSS v4: concepts, theme and the utility families | P1 SiteKit | 8 / 1 / 7 / 0 |
| 6 | Thu 03 Dec | 3 h | UI craft for developers: hierarchy, colour, type, depth, icons, patterns | P1 SiteKit | 8 / 2 / 4 / 2 |
| 7 | Fri 04 Dec | 3 h | JavaScript core: values, scope, functions, closures | P1 SiteKit | 8 / 0 / 3 / 1 |
| 8 | Sat 05 Dec | 5 h | JavaScript core II: objects, arrays, immutability, modules, errors | P1 SiteKit | 6 / 0 / 3 / 1 |
| 9 | Sun 06 Dec | 5 h | The DOM, events and browser storage | P1 SiteKit | 6 / 1 / 3 / 1 |
| 10 | Mon 07 Dec | 3 h | Browser APIs and events in depth | P1 SiteKit | 9 / 0 / 1 / 1 |
| 11 | Tue 08 Dec | 3 h | JavaScript in depth: prototypes, classes, built-ins, memory | P1 SiteKit | 9 / 0 / 1 / 0 |
| 12 | Wed 09 Dec | 3 h | JavaScript deep dive: the remaining language pages | P1 SiteKit | 5 / 0 / 1 / 0 |
| 13 | Thu 10 Dec | 3 h | Tooling: Node, npm, Vite, linting, debugging, shipping a static site | P1 SiteKit | 8 / 0 / 3 / 1 |
| 14 | Fri 11 Dec | 3 h | Async JavaScript, fetch, REST, CORS - and your FastAPI Backend Kit | Backend Kit | 9 / 0 / 2 / 1 |
| 15 | Sat 12 Dec | 5 h | Streaming and realtime: generators, Streams, SSE, WebSockets | Backend Kit | 10 / 1 / 2 / 1 |
| 16 | Sun 13 Dec | 5 h | TypeScript I: the type system you will use every day | Backend Kit | 8 / 0 / 2 / 1 |
| 17 | Mon 14 Dec | 3 h | TypeScript II: modelling real systems | Backend Kit | 8 / 0 / 2 / 1 |
| 18 | Tue 15 Dec | 3 h | TypeScript III: tooling, monorepos and typed clients generated from FastAPI | Backend Kit | 9 / 1 / 4 / 1 |
| 19 | Wed 16 Dec | 3 h | Node.js runtime and server-side JavaScript - including supervising a child process | Desk | 6 / 1 / 2 / 1 |
| 20 | Thu 17 Dec | 3 h | Node.js and Express in depth | B6-B7 | 11 / 0 / 1 / 0 |
| 21 | Fri 18 Dec | 3 h | Node.js and Express deep dive: the remaining official pages | B6-B7 | 8 / 0 / 2 / 0 |
| 22 | Sat 19 Dec | 5 h | React I: the rendering model, components, state and forms | Pulse | 12 / 1 / 3 / 1 |
| 23 | Sun 20 Dec | 5 h | React II: effects, refs, custom hooks, context and performance | Pulse | 11 / 0 / 3 / 1 |
| 24 | Mon 21 Dec | 3 h | BFF, authentication and web security | Backend Kit | 7 / 2 / 4 / 1 |
| 25 | Tue 22 Dec | 3 h | Docker, compose, reverse proxies and the deployment landscape | Pulse | 7 / 1 / 6 / 2 |
| 26 | Wed 23 Dec | 3 h | React III: routing, server-state data layer, uploads and client auth | Pulse | 7 / 2 / 4 / 1 |
| 27 | Thu 24 Dec | 3 h | The UI system: Tailwind v4, Radix/shadcn, data tables and charts | Pulse | 7 / 2 / 3 / 2 |
| 28 | Fri 25 Dec | 3 h | Quality: testing, UX states and accessibility | Pulse | 6 / 0 / 4 / 2 |
| 29 | Sat 26 Dec | 5 h | Vite and Vitest in depth | Pulse | 14 / 0 / 9 / 0 |
| 30 | Sun 27 Dec | 5 h | Reliability, performance and safe releases | Pulse | 10 / 4 / 1 / 1 |
| 31 | Mon 28 Dec | 3 h | React and UI consolidation: ship the Support-ticket console | Pulse | 7 / 0 / 2 / 0 |
| 32 | Tue 29 Dec | 3 h | Vitest deep dive: the remaining guide pages | Pulse | 11 / 1 / 0 / 0 |
| 33 | Wed 30 Dec | 3 h | Motion and micro-interactions | Pulse | 8 / 1 / 1 / 1 |
| 34 | Thu 31 Dec | 3 h | Next.js: websites with server rendering, SEO and a FastAPI back end | Atlas | 8 / 1 / 4 / 1 |
| 35 | Fri 01 Jan | 3 h | Next.js in depth: caching, auth, SEO, deployment | Atlas | 10 / 1 / 2 / 0 |
| 36 | Sat 02 Jan | 5 h | Next.js deep dive II: the remaining guides | Atlas | 11 / 0 / 1 / 0 |
| 37 | Sun 03 Jan | 5 h | Electron I: architecture, IPC, security and windows | Desk | 9 / 1 / 3 / 1 |
| 38 | Mon 04 Jan | 3 h | Electron II: native features, a FastAPI sidecar and local data | Desk | 8 / 0 / 4 / 1 |
| 39 | Tue 05 Jan | 3 h | Electron III: packaging, signing, auto-update and cross-platform behaviour | Desk | 5 / 0 / 3 / 1 |
| 40 | Wed 06 Jan | 3 h | Electron deepening: windows, hardening, processes and testing | Desk | 7 / 0 / 0 / 1 |
| 41 | Thu 07 Jan | 3 h | Agentic UI I: a streaming chat against any agent API | Agent Console | 8 / 0 / 2 / 1 |
| 42 | Fri 08 Jan | 3 h | Agentic UI II: patterns for serious agent products | Agent Console | 7 / 0 / 3 / 1 |
| 43 | Sat 09 Jan | 5 h | Automation and internal-tool UIs | Pulse | 8 / 0 / 1 / 1 |
| 44 | Sun 10 Jan | 5 h | Architecture, performance, security review and working with AI assistants | Portfolio | 9 / 0 / 3 / 1 |
| 45 | Mon 11 Jan | 3 h | Vue 3 I: reactivity, templates and components basics | Vue | 9 / 1 / 1 / 0 |
| 46 | Tue 12 Jan | 3 h | Vue 3 II: components in depth, composables, routing, Pinia, testing | Vue | 7 / 0 / 1 / 1 |
| 47 | Wed 13 Jan | 3 h | Vue deep dive: the remaining guide pages | Vue | 11 / 0 / 1 / 0 |
| 48 | Thu 14 Jan | 3 h | Capstone I: scope, build and integrate | Capstone | 6 / 0 / 1 / 1 |
| 49 | Fri 15 Jan | 3 h | Capstone II: complete the features, tests and security | Capstone | 2 / 0 / 0 / 0 |
| 50 | Sat 16 Jan | 5 h | Capstone III: ship it, demo it, and plan the next 90 days | Capstone | 4 / 0 / 1 / 1 |

## 15. Where everything is
The folder is organised by purpose, and `INDEX.md` lists every file. In short: `days/` holds the five day pages (Days 1 to 50), `method/` holds how lessons are taught (Charter, design map, decision playbook, example bank, glossary), `platform/` holds the Corner Cup product plan (north star, project spine, ledger), `tools/` holds the lesson checker, `reports/` holds the audit snapshots, `reference/` holds reference analyses, and `_archive/` holds retired files with the reasons.
