# The 15-week calendar (generated from `days/` on 10 Dec 2026)

**Changed 13 Dec 2026 (Charter R19, the textbook standard):** the dates below were computed time-first and are **no longer binding**. Each week is now recomputed from the topic maps of its days, one week at a time, before that week starts: a topic gets the time it needs to be covered completely. **Honest estimate:** about 100 days of content; at 15 hours a week that is roughly six months, ending around June 2027, not 28 March. Week 1 is being re-planned first, starting with Flexbox as the pilot of the new standard.

**Authority:** this file sets the real dates. The day files keep their original 50-day dates in their headers; **ignore those dates**, use these. The *content* of each day (its items, lab, self-test) is unchanged and is always read from `days/`.

**Every week:** Monday to Friday, 1 hour each (the learning items, taught with the loop in `method/RUNBOOK.md`); Saturday and Sunday, 5 hours each (the labs and self-tests, the weekly rebuild, code reading, the AI review, and any learning that did not fit in the weekdays). **2 hours of every week are the method**; the rest is the day files' content.

**Mix and match** is the week's comparison thread: you build the same thing in two or three combinations and write a short decision record (`method/STACK_ATLAS.md`).

**Depth (Charter R17):** the hours below are a plan, not a cap. Each week's design pack marks every section of every day **heavy** or **light** (heavy: used daily on both the front end and the back end, a frequent cause of bugs, a frequent interview topic, or genuinely hard; light: recognition only). Heavy sections get many more examples, more theory, more problems and more real scenarios, with no shortcuts. If that needs more time than a week has, **the calendar moves; a heavy topic is never shrunk to fit.** The change is shown in the week's pack, and recorded here, before the learner approves it. Light items (working and aware) are the first to be read later instead.

| Week | Dates | Days | Content (learn + labs) | Buffer left of 15 h |
|---|---|---|---|---|
| 1 | Mon 14 Dec to Sun 20 Dec | 2 to 5 | 12.4 h | 33 min (tight) |
| 2 | Mon 21 Dec to Sun 27 Dec | 6 to 8 | 8.9 h | 243 min |
| 3 | Mon 28 Dec to Sun 03 Jan | 9 to 12 | 10.7 h | 138 min |
| 4 | Mon 04 Jan to Sun 10 Jan | 13 to 15 | 9.3 h | 221 min |
| 5 | Mon 11 Jan to Sun 17 Jan | 16 to 19 | 11.5 h | 92 min |
| 6 | Mon 18 Jan to Sun 24 Jan | 20 to 22 | 9.8 h | 191 min |
| 7 | Mon 25 Jan to Sun 31 Jan | 23 to 26 | 12.6 h | 24 min (tight) |
| 8 | Mon 01 Feb to Sun 07 Feb | 27 to 29 | 10.1 h | 174 min |
| 9 | Mon 08 Feb to Sun 14 Feb | 30 to 33 | 12.4 h | 33 min (tight) |
| 10 | Mon 15 Feb to Sun 21 Feb | 34 to 36 | 9.8 h | 195 min |
| 11 | Mon 22 Feb to Sun 28 Feb | 37 to 40 | 11.0 h | 120 min |
| 12 | Mon 01 Mar to Sun 07 Mar | 41 to 43 | 8.5 h | 271 min |
| 13 | Mon 08 Mar to Sun 14 Mar | 44 to 47 | 11.8 h | 75 min |
| 14 | Mon 15 Mar to Sun 21 Mar | 48 to 50 | 6.5 h | 387 min |
| 15 | Mon 22 Mar to Sun 28 Mar | graduation | 15 h | the exams |

## Week 1 - CSS, responsive design, HTML and CSS in depth, Tailwind
**Mon 14 Dec 2026 to Sun 20 Dec 2026.** Learning 402 min, labs and self-tests 345 min. **102 min of learning do not fit in the five weekday hours and move to Saturday.** **Tight week:** about 30 minutes of buffer.

**Revised 11 Dec 2026, after Day 2 was rebuilt as five sessions:** Day 2 takes **all five weekday hours** (Mon to Fri, one session each) and its lab on Saturday, because it is the foundation of every later day. The learning of Days 3 to 5 therefore moves to the weekend, and about **2.5 hours spill into Week 2**, whose buffer (243 minutes) absorbs it. Week 2 then has about 1.5 hours of buffer left. **Added 11 Dec 2026:** exercise C1 (the staff UI kit, 30 minutes) takes another half hour of Week 2's buffer, which leaves about **1 hour**.

**Component targets for Week 1, from the Week 1 survey (`days/WEEK_01_DESIGN.md`):**
- **Day 2 (built):** the layout primitives, plus **C1, the staff UI kit**: buttons (4 variants, 2 sizes, an icon button; hover, pressed, focus, disabled, loading), status pills, underline tabs that scroll on a phone, notices, a corner ribbon, a loading skeleton, a side drawer opened with `:target`.
- **Day 3 (to build):** **dark mode for the whole C1 kit** and the site, the AgentDesk way (the same custom properties redefined under a `.dark` class and under `prefers-color-scheme`, every pair re-checked at 4.5 : 1); the **responsive header** that collapses to a menu button on a phone (FDA and Zepbound both do); a **cinematic hero on the home page in plain CSS** in the Tesla and SpaceX style (from published analyses, marked unofficial): a full-bleed image with `object-fit: cover` and a dark layer so the text passes contrast, a filled and an outlined pill ("ghost") call to action. Optional extensions: a dismissible **announcement bar** (Zepbound's) and a **fixed side tab** with rotated text (FDA's "Feedback"). Day 3 has 39 minutes of slack, which this uses.
- **Day 4 (to build):** the lab's data-table page becomes an **AgentDesk-style data table**: a tinted header row whose cells never wrap, row lines with none under the last row, a row highlight on hover, right-aligned numbers with `font-variant-numeric: tabular-nums`, status pills in cells, a sticky header inside a scrolling box (Day 2's height chain), a sideways-scrolling wrapper on a phone, `<caption>` and `scope`, and (stretch) a visual sort arrow driven by `aria-sort` (the reference: Yahoo Finance's 12-column table and GitHub's file table). Plus a **disclosure box** with `<details>` (FDA's "In this section"). This **replaces** the lab's generic table, so it adds no time (Day 4 has 2 minutes of slack).
- **Day 5 (to build):** the lab rebuilds **Day 3's cinematic landing page in Tailwind** and compares it with the plain-CSS version line by line: that is Week 1's plain-CSS-versus-Tailwind drill, and the same scope as the original lab (Day 5 has no slack). It adds product tiles and, if time allows, full-page sections that snap with `scroll-snap-type`. **Stretch:** the C1 kit rebuilt in Tailwind.

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 2 | CSS: the cascade, Flexbox and Grid | P1 SiteKit | 15 (10 / 1 / 3 / 1) | Card 1: Flexbox vs Grid |
| 3 | Responsive design, theming, accessibility and Git | P1 SiteKit | 11 (6 / 0 / 4 / 1) | - |
| 4 | HTML and CSS in depth: media, SVG, tables, text, selectors, debugging, accessibility | P1 SiteKit | 14 (11 / 0 / 2 / 1) | - |
| 5 | Tailwind CSS v4: concepts, theme and the utility families | P1 SiteKit | 16 (8 / 1 / 7 / 0) | Card 2: Plain CSS vs CSS Modules vs Tailwind vs CSS-in-JS |

**Labs:**
- Day 2: Rebuild four layouts from scratch: an app shell (Grid), a nav bar (Flexbox), an auto-fit card gallery (Grid), a centred modal. One lab contains a planted bug (a list that will not scroll).
- Day 3: Finish SiteKit v0.1: a 3-page responsive site with dark mode. Push to GitHub and open a pull request to yourself.
- Day 4: Build a documentation page and a data table page: an article with figure, video with captions, inline SVG chart, an accessible table, custom fonts, and a cascade-layered stylesheet. Validate and audit both.
- Day 5: Build B3: rebuild your coffee-shop landing page in Tailwind, then add a pricing page and a dark theme driven by @theme tokens. Compare file size, readability and time with the hand-written CSS version.

**Mix and match:** Plain CSS vs Tailwind: style the same Corner Cup card both ways, then decide when utility classes win (component-based apps) and when semantic classes win (content pages, emails, a CMS).

**AgentDesk:** AgentDesk's `index.css` theme tokens and `cva` badges are this week's CSS.

**Apopax:** Apopax's window layout is Flexbox and Grid.

**The gate (do it alone, then explain it):** Style a page from an empty file with Flexbox and Grid; predict which rule wins; explain the box model.

## Week 2 - UI craft; JavaScript I and II
**Mon 21 Dec 2026 to Sun 27 Dec 2026.** Learning 262 min, labs and self-tests 275 min. The learning fits in the five weekday hours.

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 6 | UI craft for developers: hierarchy, colour, type, depth, icons, patterns | P1 SiteKit | 16 (8 / 2 / 4 / 2) | Card 20: Icons: SVG icon libraries vs inline SVG vs sprites vs icon fonts vs emoji; Card 22: Fonts: system stack vs self-hosted web fonts vs variable fonts vs a font CDN |
| 7 | JavaScript core: values, scope, functions, closures | P1 SiteKit | 12 (8 / 0 / 3 / 1) | - |
| 8 | JavaScript core II: objects, arrays, immutability, modules, errors | P1 SiteKit | 10 (6 / 0 / 3 / 1) | - |

**Labs:**
- Day 6: Build B-craft: redesign your coffee-shop landing page and the Support-ticket console mockup with the checklist: a token file (colour, spacing, type, shadow), an icon set, one empty state and one onboarding screen. Keep before and after screenshots.
- Day 7: Write a utils module: clamp, slugify, memoize, once, formatTime (Intl); test each with assertions you write.
- Day 8: Build an inventory module (add, update, remove, group, search) of pure functions with tests; prove with Object.freeze that nothing mutates.

**Mix and match:** A page with no JavaScript vs a sprinkle of JavaScript vs a framework: when does a page need JavaScript at all? (Progressive enhancement; htmx and Alpine, from the 3-day course, as the lightest option.)

**AgentDesk:** Every TypeScript file in AgentDesk is this JavaScript underneath.

**Apopax:** Apopax's stream parser is plain JavaScript (strings, arrays, JSON).

**The gate (do it alone, then explain it):** Write functions, objects and array methods from memory; explain closures and `this`.

## Week 3 - The DOM, events, storage; JavaScript depth; a decision journal
**Mon 28 Dec 2026 to Sun 03 Jan 2027.** Learning 297 min, labs and self-tests 345 min. The learning fits in the five weekday hours.

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 9 | The DOM, events and browser storage | P1 SiteKit | 11 (6 / 1 / 3 / 1) | Card 12: localStorage vs IndexedDB vs cookies vs SQLite (desktop) |
| 10 | Browser APIs and events in depth | P1 SiteKit | 11 (9 / 0 / 1 / 1) | - |
| 11 | JavaScript in depth: prototypes, classes, built-ins, memory | P1 SiteKit | 10 (9 / 0 / 1 / 0) | - |
| 12 | JavaScript deep dive: the remaining language pages | P1 SiteKit | 6 (5 / 0 / 1 / 0) | - |

**Labs:**
- Day 9: Make SiteKit interactive: persisted theme toggle, accessible mobile menu, debounced search over a list, validated contact form.
- Day 10: Build B4b: a kanban board with drag and drop between columns, keyboard-accessible alternatives, custom events for 'card moved', and an infinite-scroll column using IntersectionObserver.
- Day 11: Build a small class library (an event emitter, a LRU cache, a validated model with descriptors) with tests, then trace one object's prototype chain in DevTools.
- Day 12: Write a one-page decision journal for the pages above (where used, why, pros and cons, when NOT) and rebuild one earlier tool using at least two of them.

**Mix and match:** Vanilla DOM vs a framework: build a small interactive list in plain JavaScript first, so you know exactly what React saves you and what it costs.

**AgentDesk:** AgentDesk's `cache.ts` is a closure; its error classes are this week's classes.

**Apopax:** Apopax's nudge display is an event handler updating the page.

**The gate (do it alone, then explain it):** Build an interactive widget with no framework; explain the event loop and closures.

## Week 4 - Tooling (npm, Vite); fetch, async, REST; live updates (SSE, WebSocket)
**Mon 04 Jan 2027 to Sun 10 Jan 2027.** Learning 284 min, labs and self-tests 275 min. The learning fits in the five weekday hours.

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 13 | Tooling: Node, npm, Vite, linting, debugging, shipping a static site | P1 SiteKit | 12 (8 / 0 / 3 / 1) | - |
| 14 | Async JavaScript, fetch, REST, CORS - and your FastAPI Backend Kit | Backend Kit | 12 (9 / 0 / 2 / 1) | - |
| 15 | Streaming and realtime: generators, Streams, SSE, WebSockets | Backend Kit | 14 (10 / 1 / 2 / 1) | Card 10: SSE vs WebSocket vs polling |

**Labs:**
- Day 13: Move SiteKit onto Vite and deploy it to a static host (personal project, no company data).
- Day 14: Run the provided Backend Kit v0; build a vanilla-JS client with loading, error and cancel; trigger a CORS error on purpose and fix the one CORS setting on the server.
- Day 15: Use Backend Kit's /jobs/{id}/events (SSE) and /ws endpoints; render a live log stream in a plain page; write parser tests for split chunks.

**Mix and match:** Polling vs SSE vs WebSocket: one live counter built three ways; when each fits (dashboards, one-way streams, two-way chat). Also `.js` vs `.mjs` vs `.ts` for a script.

**AgentDesk:** AgentDesk polls every 15 seconds and talks REST through `lkif.ts`.

**Apopax:** **Apopax streams with SSE:** this week builds the browser side of it.

**The gate (do it alone, then explain it):** Fetch with a timeout and an error message; read an SSE stream from a POST by hand. Write your authorship-ledger script.

## Week 5 - TypeScript I to III; Node.js
**Mon 11 Jan 2027 to Sun 17 Jan 2027.** Learning 343 min, labs and self-tests 345 min. **43 min of learning do not fit in the five weekday hours and move to Saturday.**

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 16 | TypeScript I: the type system you will use every day | Backend Kit | 11 (8 / 0 / 2 / 1) | - |
| 17 | TypeScript II: modelling real systems | Backend Kit | 11 (8 / 0 / 2 / 1) | - |
| 18 | TypeScript III: tooling, monorepos and typed clients generated from FastAPI | Backend Kit | 15 (9 / 1 / 4 / 1) | Card 9: REST vs GraphQL vs tRPC vs a generated OpenAPI client |
| 19 | Node.js runtime and server-side JavaScript - including supervising a child process | Desk | 10 (6 / 1 / 2 / 1) | Card 7: Node.js vs Express vs Fastify vs Hono vs NestJS |

**Labs:**
- Day 16: Convert your inventory module and SiteKit scripts to strict TypeScript with zero any.
- Day 17: Model Backend Kit's job events (queued, running, log, done, failed) as a union; validate every parsed SSE event with Zod; exhaustive switch.
- Day 18: Create a workspace with client and packages/api; generate types from Backend Kit; rename a field on the server and watch the client fail to compile.
- Day 19: Write a Node supervisor that launches Backend Kit, waits for /health, restarts it on crash with backoff, and shuts it down cleanly on Ctrl-C.

**Mix and match:** JavaScript vs TypeScript; `.ts` vs `.tsx`; `type` vs `interface`; TypeScript (compile time) vs Zod (run time), and why a real app needs both.

**AgentDesk:** AgentDesk's `settings.ts` (Zod) and `lkif<T>()` (generics).

**Apopax:** Apopax's stream events as a discriminated union.

**The gate (do it alone, then explain it):** Model a domain with unions and generics; validate input with Zod; explain what TypeScript cannot check.

## Week 6 - Node and Express (the BFF core, identity pass-through, the upstream client); React I
**Mon 18 Jan 2027 to Sun 24 Jan 2027.** Learning 314 min, labs and self-tests 275 min. **14 min of learning do not fit in the five weekday hours and move to Saturday.**

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 20 | Node.js and Express in depth | B6-B7 | 12 (11 / 0 / 1 / 0) | - |
| 21 | Node.js and Express deep dive: the remaining official pages | B6-B7 | 10 (8 / 0 / 2 / 0) | - |
| 22 | React I: the rendering model, components, state and forms | Pulse | 17 (12 / 1 / 3 / 1) | Card 17: Forms: native HTML vs React Hook Form vs server actions |

**Labs:**
- Day 20: Build B6: a downloads-folder organiser CLI (watches a folder, sorts files, prints a summary, accepts interactive confirmation), tested with node:test; then B7: an Express notes API with static files and validation.
- Day 21: Extend B7 (the Notes API): add static file serving, a template-rendered status page, correct proxy settings, debug logging, and a test using Node's runner. Then put the identity middleware (21.8) and the upstream client (21.9) in front of a fake upstream, and test both with no network (21.10). Write the Apply cards.
- Day 22: Pulse (the Ops Console) skeleton: job list, job form, status badges; reducer-driven; two planted bugs (index keys, state mutation).

**Mix and match:** Express vs FastAPI (the Python bridge); a BFF vs calling the service directly; cookie sessions vs token pass-through.

**AgentDesk:** **AgentDesk's whole backend** (`app.ts`, `identity.ts`, `lkif.ts`, `cache.ts`).

**Apopax:** Apopax's BFF passes a stream through untouched.

**The gate (do it alone, then explain it):** Build an Express BFF with middleware in the right order, an upstream client and a test against a fake upstream.

## Week 7 - React II (hooks, state); auth and security; Docker; React III (both routers, TanStack Query)
**Mon 25 Jan 2027 to Sun 31 Jan 2027.** Learning 411 min, labs and self-tests 345 min. **111 min of learning do not fit in the five weekday hours and move to Saturday.** **Tight week:** about 30 minutes of buffer.

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 23 | React II: effects, refs, custom hooks, context and performance | Pulse | 15 (11 / 0 / 3 / 1) | - |
| 24 | BFF, authentication and web security | Backend Kit | 14 (7 / 2 / 4 / 1) | Card 8: BFF (Backend for Frontend) vs calling FastAPI directly; Card 13: Auth: cookie sessions vs tokens in localStorage vs OIDC with PKCE |
| 25 | Docker, compose, reverse proxies and the deployment landscape | Pulse | 16 (7 / 1 / 6 / 2) | Card 19: Where to deploy: static host vs Vercel vs containers vs Kubernetes |
| 26 | React III: routing, server-state data layer, uploads and client auth | Pulse | 14 (7 / 2 / 4 / 1) | Card 11: State: useState vs Context vs Zustand vs server-state (SWR/TanStack Query) vs the URL; Card 26: Routing: React Router vs TanStack Router |

**Labs:**
- Day 23: Write useEventSource, useInterval, useLocalStorage; build a live log viewer with auto-scroll only when at the bottom; profile it with 5,000 lines.
- Day 24: Put an Express BFF in front of Backend Kit with a cookie session login, proxying and SSE passthrough; run the security checklist against it.
- Day 25: Run Backend Kit + BFF + Postgres + Redis behind nginx with docker compose; add a GitHub Action that builds the images.
- Day 26: Pulse routes /jobs, /jobs/:id, /settings; filterable table with URL state; create-job form; file upload with progress; optimistic cancel. (These routes use React Router; on Day 31 the same kind of routes are built with TanStack Router.)

**Mix and match:** `useEffect` + `fetch` vs TanStack Query vs SWR; React Router vs TanStack Router (Decision card 26); state placement: component vs Context vs Zustand vs the URL vs the server cache.

**AgentDesk:** AgentDesk's `routes/`, `search.ts` and `queries.ts`.

**Apopax:** **Apopax's Zustand store and its Docker Compose file.**

**The gate (do it alone, then explain it):** Build one list screen with filters in the URL, data from TanStack Query, and a mutation that invalidates.

## Week 8 - The UI system (Tailwind tokens, cva, Radix, shadcn, TanStack Table); testing; Vite and Vitest
**Mon 01 Feb 2027 to Sun 07 Feb 2027.** Learning 331 min, labs and self-tests 275 min. **31 min of learning do not fit in the five weekday hours and move to Saturday.**

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 27 | The UI system: Tailwind v4, Radix/shadcn, data tables and charts | Pulse | 14 (7 / 2 / 3 / 2) | Card 3: shadcn/ui vs MUI or Mantine vs your own components; Card 18: Charts: Recharts vs ECharts vs D3 vs raw SVG or canvas |
| 28 | Quality: testing, UX states and accessibility | Pulse | 12 (6 / 0 / 4 / 2) | - |
| 29 | Vite and Vitest in depth | Pulse | 23 (14 / 0 / 9 / 0) | - |

**Labs:**
- Day 27: Restyle Pulse with Tailwind and shadcn; add a sortable jobs table, a job-duration chart and a command palette.
- Day 28: Pulse: 6 component tests, 1 MSW stream test, 1 Playwright flow, and a written accessibility audit.
- Day 29: Take one app through Vite's features (alias, proxy to your FastAPI, tiny plugin, bundle analysis) and then give it a real Vitest suite: unit tests, a mocked network, fake timers for a reconnect, one snapshot, a coverage threshold in CI.

**Mix and match:** Tailwind vs CSS Modules vs styled components; shadcn or Radix vs building your own; TanStack Table vs a hand-made table; Vitest vs Playwright: which test catches which bug.

**AgentDesk:** AgentDesk's `DataTable.tsx` and `StatusBadge.tsx`.

**Apopax:** Apopax's chat bubbles as `cva` variants.

**The gate (do it alone, then explain it):** Build a typed, sortable table and a badge with variants; write a component test and an end-to-end test.

## Week 9 - Reliability; ship the console (six patterns, one image, TanStack Router); Vitest; motion
**Mon 08 Feb 2027 to Sun 14 Feb 2027.** Learning 402 min, labs and self-tests 345 min. **102 min of learning do not fit in the five weekday hours and move to Saturday.** **Tight week:** about 30 minutes of buffer.

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 30 | Reliability, performance and safe releases | Pulse | 16 (10 / 4 / 1 / 1) | Card 21: Image formats and delivery: JPEG vs PNG vs WebP vs AVIF vs SVG; Card 23: Error monitoring: hosted service vs self-hosted vs logs only; Card 24: Feature flags: configuration vs a flag service vs build-time switches; Card 25: Performance: what to try first |
| 31 | React and UI consolidation: ship the Support-ticket console | Pulse | 9 (7 / 0 / 2 / 0) | - |
| 32 | Vitest deep dive: the remaining guide pages | Pulse | 12 (11 / 1 / 0 / 0) | Card 16: Testing: unit vs component vs end-to-end, Vitest vs Jest, Playwright vs Cypress |
| 33 | Motion and micro-interactions | Pulse | 11 (8 / 1 / 1 / 1) | Card 15: Animation: CSS vs Motion (React) vs GSAP vs View Transitions |

**Labs:**
- Day 30: Instrument Pulse: client error capture with release and source maps, Web Vitals reporting, a measured LCP/INP fix, a retry-with-backoff wrapper with a circuit breaker, and a feature flag with a kill switch. Write a one-page runbook.
- Day 31: Finish B10 (Support-ticket console) with its routes in TanStack Router (file-based routes, typed search params, a `beforeLoad` guard) and its screens built from the patterns of 31.8; ship it as the image of 31.9; self-review it against the checklist; record a three-minute demo.
- Day 32: Raise your SSE parser and job board to a full suite using every item above; add a coverage threshold and a failing-on-purpose test to confirm the reporter output.
- Day 33: Build B-motion: add to the Support-ticket console a list that animates add/remove/reorder, a drag-to-reorder column, a ViewTransition between list and detail, skeleton loading, and a reduced-motion mode. Measure frame drops in DevTools.

**Mix and match:** One container vs several; polling vs push; when an animation helps and when it gets in the way.

**AgentDesk:** **The six patterns and the hardened image: AgentDesk's architecture.**

**Apopax:** Apopax's health checks and retries.

**The gate (do it alone, then explain it):** Ship a console from the six patterns as one Docker image; explain each pattern.

## Week 10 - Next.js (server rendering)
**Mon 15 Feb 2027 to Sun 21 Feb 2027.** Learning 310 min, labs and self-tests 275 min. **10 min of learning do not fit in the five weekday hours and move to Saturday.**

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 34 | Next.js: websites with server rendering, SEO and a FastAPI back end | Atlas | 14 (8 / 1 / 4 / 1) | Card 6: CSR vs SSR vs SSG vs ISR vs islands |
| 35 | Next.js in depth: caching, auth, SEO, deployment | Atlas | 13 (10 / 1 / 2 / 0) | Card 5: React SPA (Vite) vs Next.js vs Astro |
| 36 | Next.js deep dive II: the remaining guides | Atlas | 12 (11 / 0 / 1 / 0) | - |

**Labs:**
- Day 34: Build Atlas: a 4-page marketing site with a markdown blog, a contact form (server action posting to FastAPI), full metadata, deployed (personal content only).
- Day 35: Extend Atlas into a real site: a blog from MDX with structured data, locale routing, an authenticated dashboard page, error and not-found pages, and a Docker standalone build; test two routes with Playwright.
- Day 36: Extend Atlas with each guide above where it fits (environment variables, redirects, caching choices, streaming, a production checklist) and write the Apply cards.

**Mix and match:** Vite single-page app vs Next.js server rendering vs static generation: SEO, first load, where the data is fetched, and what each costs to run.

**AgentDesk:** AgentDesk is a single-page app on purpose: this week shows why.

**Apopax:** Apopax needs no server rendering (it is a desktop app).

**The gate (do it alone, then explain it):** Explain when a page should be server-rendered; build one page each way.

## Week 11 - Desktop: Electron (**the Apopax shell**)
**Mon 22 Feb 2027 to Sun 28 Feb 2027.** Learning 315 min, labs and self-tests 345 min. **15 min of learning do not fit in the five weekday hours and move to Saturday.**

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 37 | Electron I: architecture, IPC, security and windows | Desk | 14 (9 / 1 / 3 / 1) | Card 14: Electron vs Tauri vs PWA vs native |
| 38 | Electron II: native features, a FastAPI sidecar and local data | Desk | 13 (8 / 0 / 4 / 1) | - |
| 39 | Electron III: packaging, signing, auto-update and cross-platform behaviour | Desk | 9 (5 / 0 / 3 / 1) | - |
| 40 | Electron deepening: windows, hardening, processes and testing | Desk | 8 (7 / 0 / 0 / 1) | - |

**Labs:**
- Day 37: Desk v0: an Electron + React + TypeScript app with typed IPC (read/write settings), a tray icon, an application menu and persisted window size.
- Day 38: Desk v1: spawns your FastAPI sidecar, stores notes locally, a global shortcut opens a quick-capture window, a native notification confirms saves.
- Day 39: Build Desk installers (ad-hoc signed if you have no Apple Developer account) and write a release checklist documenting every signing step you cannot yet perform.
- Day 40: Add to Desk: a custom title bar with drag regions, a utility process doing background work with message ports, fuses configured, an offline banner, and a Playwright-for-Electron test that launches the app.

**Mix and match:** Web app vs PWA vs Electron vs Tauri: install size, operating-system access, security model, effort.

**AgentDesk:** (none)

**Apopax:** **The Apopax desktop shell:** main, preload, a supervised Python sidecar, packaging.

**The gate (do it alone, then explain it):** Package a desktop app that starts a sidecar, waits for its health check and cleans up on quit.

## Week 12 - Agent and chat interfaces (**Apopax's streaming chat**); internal tools
**Mon 01 Mar 2027 to Sun 07 Mar 2027.** Learning 234 min, labs and self-tests 275 min. The learning fits in the five weekday hours.

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 41 | Agentic UI I: a streaming chat against any agent API | Agent Console | 11 (8 / 0 / 2 / 1) | - |
| 42 | Agentic UI II: patterns for serious agent products | Agent Console | 11 (7 / 0 / 3 / 1) | - |
| 43 | Automation and internal-tool UIs | Pulse | 10 (8 / 0 / 1 / 1) | - |

**Labs:**
- Day 41: Agent Console v0 (web): a chat against a stub FastAPI /chat/stream that I provide, streaming tokens and tool events, with stop and resume.
- Day 42: Add approval cards, a structured result renderer and a progress panel to Agent Console, then reuse the same components inside Desk as a desktop assistant window.
- Day 43: Extend Pulse: a schedule editor, an audit log, CSV export, drag-and-drop upload with progress, a worker that parses a large CSV off the main thread, a PWA install, and a tiny Manifest V3 extension that posts the current page URL to your local FastAPI.

**Mix and match:** SSE vs WebSocket for chat; streaming through a BFF vs direct; where per-message state lives.

**AgentDesk:** AgentDesk's approval and reason dialogs.

**Apopax:** **Apopax's Sage-lite chat and the unsolicited nudge.**

**The gate (do it alone, then explain it):** Build a streaming chat that can be cancelled and shows a server-initiated message.

## Week 13 - Architecture audit; Vue (the transfer); **the AI pair phase begins**
**Mon 08 Mar 2027 to Sun 14 Mar 2027.** Learning 360 min, labs and self-tests 345 min. **60 min of learning do not fit in the five weekday hours and move to Saturday.**

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 44 | Architecture, performance, security review and working with AI assistants | Portfolio | 13 (9 / 0 / 3 / 1) | - |
| 45 | Vue 3 I: reactivity, templates and components basics | Vue | 11 (9 / 1 / 1 / 0) | Card 4: React vs Vue (and where Svelte fits) |
| 46 | Vue 3 II: components in depth, composables, routing, Pinia, testing | Vue | 9 (7 / 0 / 1 / 1) | - |
| 47 | Vue deep dive: the remaining guide pages | Vue | 12 (11 / 0 / 1 / 0) | - |

**Labs:**
- Day 44: Audit Pulse, Desk and Agent Console against the checklists; write the top 10 fixes; apply 3 of them with tests.
- Day 45: Build B-vue1: a flashcards trainer and a habit tracker in Vue 3 (script setup), the same two apps you built in plain JavaScript and React, so you can compare line counts and mental load.
- Day 46: Port one view of Pulse (the jobs table with filters and live logs) to Vue 3 with Pinia and Vue Router, talking to the same Backend Kit, with two Vitest tests.
- Day 47: Port one more view from Pulse to Vue using every item above, and write a one-page comparison with the React version: lines of code, concepts and pitfalls.

**Mix and match:** React vs Vue; Zustand vs Pinia: compare your React and Vue versions of the same screen line by line.

**AgentDesk:** Audit your own console against AgentDesk's.

**Apopax:** **Day 47's second port is one Apopax screen (the plan runner) instead of a second Pulse view**: the same purpose (a second port, alone), aimed at your target.

**The gate (do it alone, then explain it):** Port a screen to a framework you have not used, with only its docs.

## Week 14 - Capstone: **Apopax-lite**
**Mon 15 Mar 2027 to Sun 21 Mar 2027.** Learning 118 min, labs and self-tests 275 min. The learning fits in the five weekday hours.

| Day | Title | Project | Items (core / decision / working / aware) | Decision cards |
|---|---|---|---|---|
| 48 | Capstone I: scope, build and integrate | Capstone | 8 (6 / 0 / 1 / 1) | - |
| 49 | Capstone II: complete the features, tests and security | Capstone | 2 (2 / 0 / 0 / 0) | - |
| 50 | Capstone III: ship it, demo it, and plan the next 90 days | Capstone | 6 (4 / 0 / 1 / 1) | - |

**Labs:**
- Day 48: Build the first 70 percent of your chosen capstone from an empty folder, testing as you go.
- Day 49: Finish the remaining features of your capstone: all empty, loading and error states, tests, the security checklist, and the accessibility pass.
- Day 50: Ship, demo and score the capstone.

**Mix and match:** Write the stack decision record for Apopax-lite: every layer, the choice, the rejected options, the reason.

**AgentDesk:** (the graduation exam is the AgentDesk-class console)

**Apopax:** **Build Apopax-lite** (syllabus option A, in React).

**The gate (do it alone, then explain it):** Apopax-lite runs, is packaged, and you can explain every file.

## Week 15 - Graduation
**Mon 22 Mar 2027 to Sun 28 Mar 2027.** No AI. The three exams in `BOOTCAMP_V2_MENTOR_EDITION.md`, section 8: the AgentDesk-class console (10 h), the transfer test (3 h), the explain-back (1 h).
