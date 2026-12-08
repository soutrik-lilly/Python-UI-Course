# Days 21-30: React, UI system, Vite and Vitest, reliability

Read `SYLLABUS_00_README_DESIGN.md` first (decisions, budget, coverage, rubric). Lesson rules: `TEACHING_CHARTER.md`. Decision cards: `DECISION_PLAYBOOK.md`.

---

## Day 21 - Node.js and Express deep dive: the remaining official pages
**Fri 18 Dec 2026 | 3 h | Phase 4 - Node, security and deployment | Project: B6-B7**

**Time plan:** Learn 80 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 30 min
**Why today:** Day 20 gave you the runtime and Express in depth; this day dedicates a focused item to each remaining official page of both.
**Needs first:** Days 19, 20

**You will be able to:**
- Use the remaining Node and Express features deliberately
- Decide between built-in and third-party options
- Debug Express applications properly

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 21.1 | C | Node.js: Publishing a TypeScript package - read the official page, build one small example, and write its Apply card [docs: typescript/publishing-a-ts-package] |
| 21.2 | C | Node.js: Running TypeScript natively (type stripping) - read the official page, build one small example, and write its Apply card [docs: typescript/run-natively] |
| 21.3 | C | Node.js: Transpiling TypeScript - read the official page, build one small example, and write its Apply card [docs: typescript/transpile] |
| 21.4 | C | Express: Running Express behind proxies (trust proxy) - read the official page, build one small example, and write its Apply card [docs: guide/behind-proxies] |
| 21.5 | C | Express: Debugging Express - read the official page, build one small example, and write its Apply card [docs: guide/debugging] |
| 21.6 | C | Express: Using template engines with Express - read the official page, build one small example, and write its Apply card [docs: guide/using-template-engines] |
| 21.7 | W | Retrieval: rebuild the notes API from memory in 30 minutes |
| 21.8 | C | BFF identity pass-through: read the identity headers an authenticating proxy injects; forward the caller's own token upstream unchanged; a development fallback from `.env` that is ignored in production and in Kubernetes; no token gives 401; roles from the upstream's "who am I" route, cached per person. The BFF does not verify the token: the upstream does |
| 21.9 | C | An upstream client for a BFF: timeouts with AbortController; one retry on 429 or 503 honouring Retry-After; a semaphore that caps concurrent upstream calls; fan-out with Promise.all under the cap; a per-person TTL cache; upstream failures mapped to one plain sentence with a trace id |
| 21.10 | W | Testing a BFF with no network: a fake upstream HTTP server started inside node:test, contract tests against captured responses, and a route-inventory test |

**Lab:** Extend B7 (the Notes API): add static file serving, a template-rendered status page, correct proxy settings, debug logging, and a test using Node's runner. Then put the identity middleware (21.8) and the upstream client (21.9) in front of a fake upstream, and test both with no network (21.10). Write the Apply cards.
**Deliverable / done-when:** The API passes its tests behind a local reverse proxy and your decision journal has one card per page.

**Self-test (closed book):**
1. When would you use a template engine in a BFF?
2. What does 'trust proxy' protect you from?
3. When is Node's built-in test runner enough?

**Classic mistakes:**
- Adding libraries Node already provides
- Forgetting to configure trust proxy behind a reverse proxy

---

## Day 22 - React I: the rendering model, components, state and forms
**Sat 19 Dec 2026 (weekend) | 5 h | Phase 5 - React, UI system, motion, testing and reliability | Project: Pulse**

**Time plan:** Learn 131 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 34 min
**Why today:** React is a way of thinking (UI as a function of state); getting the model right prevents most bugs.
**Needs first:** Days 7-9, 16-18

**You will be able to:**
- Explain rendering and re-rendering
- Slice a UI into components
- Manage state and forms correctly

**Decision cards today:** Card 17: Forms: native HTML vs React Hook Form vs server actions

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 22.1 | C | Why React: declarative UI, UI = f(state), component tree, reconciliation at concept level |
| 22.2 | C | Setup with Vite react-ts; StrictMode double render in dev; React 19.3 is current (stable 9 Sep 2026: ViewTransition and Fragment Refs; no breaking changes) |
| 22.3 | C | JSX rules; props; children; composition; conditional rendering; lists and keys |
| 22.4 | C | Rendering rules: pure render, no side effects, what triggers re-render, why index keys bite |
| 22.5 | C | useState: functional updates, batching, the stale-value trap; immutable updates in state |
| 22.6 | C | Events and controlled inputs; lifting state up; derived state (compute, do not store) |
| 22.7 | C | useReducer with discriminated-union actions |
| 22.8 | C | Optimistic UI: show first, roll back on failure |
| 22.9 | C | Forms: React Hook Form with a Zod resolver; validation UX |
| 22.10 | C | Where to draw component boundaries; data down, events up |
| 22.11 | C | Render and commit: what React does on each update; state as a snapshot |
| 22.12 | C | Choosing the state structure; reacting to input with state (describing UI states) |
| 22.13 | D | Decision card 17: Forms: native HTML vs React Hook Form vs server actions (full card in DECISION_PLAYBOOK.md) |
| 22.14 | W | Typed props and event handlers; useId |
| 22.15 | W | React 19 notes: ref as a prop, use(), Actions; React Compiler 1.0 stable |
| 22.16 | A | Server Components (preview for Day 34) |
| 22.17 | W | TanStack Form: fields, validation with a Zod schema, submit and error state; how it differs from React Hook Form (a real React project may use either) |

**Lab:** Pulse (the Ops Console) skeleton: job list, job form, status badges; reducer-driven; two planted bugs (index keys, state mutation).
**Deliverable / done-when:** Pulse UI renders from state; no document.querySelector anywhere.

**Self-test (closed book):**
1. What can cause a component to re-render?
2. Why is derived state an anti-pattern?
3. When does useReducer beat useState?

**Classic mistakes:**
- Mutating state
- Side effects directly in render

---

## Day 23 - React II: effects, refs, custom hooks, context and performance
**Sun 20 Dec 2026 (weekend) | 5 h | Phase 5 - React, UI system, motion, testing and reliability | Project: Pulse**

**Time plan:** Learn 112 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 53 min
**Why today:** Effects are where React meets the outside world (network, timers, observers); this is where most subtle bugs live.
**Needs first:** Day 22

**You will be able to:**
- Decide when an effect is and is not needed
- Write effects with correct cleanup
- Reuse logic with custom hooks and measure performance

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 23.1 | C | Effects synchronise with external systems; they are not for derived state or events |
| 23.2 | C | useEffect: dependency semantics, cleanup, order, StrictMode double run |
| 23.3 | C | Stale closures; useEffectEvent (stable in React 19.2) for reading latest values |
| 23.4 | C | useRef (DOM and mutable boxes) and the refs-vs-state rule; useLayoutEffect |
| 23.5 | C | Custom hooks and the rules of hooks (call order) |
| 23.6 | C | Context: Provider/useContext, typed context, re-render cost, splitting contexts |
| 23.7 | C | memo/useMemo/useCallback: referential equality; what the React Compiler now automates |
| 23.8 | C | Profiling with React Profiler; measure before optimising; throttling streamed updates |
| 23.9 | C | Client state with Zustand (or Jotai): when a server-state library is not enough |
| 23.10 | C | Preserving and resetting state: position in the tree and the key trick |
| 23.11 | C | Removing effect dependencies; React Developer Tools and debugging; using TypeScript with React (props, hooks, events) |
| 23.12 | W | Error boundaries; Suspense and lazy() for code splitting |
| 23.13 | W | Component API patterns: compound components, slots, render props, controlled vs uncontrolled |
| 23.14 | W | Scaling up with reducer and context: the combined pattern |
| 23.15 | A | Imperative handles; Activity component |

**Lab:** Write useEventSource, useInterval, useLocalStorage; build a live log viewer with auto-scroll only when at the bottom; profile it with 5,000 lines.
**Deliverable / done-when:** A measured before/after render count; two planted bugs fixed (infinite effect loop, leaked listener).

**Self-test (closed book):**
1. When is an effect the wrong tool?
2. Ref or state for 'user is at the bottom'?
3. Why does a context change re-render all consumers?

**Classic mistakes:**
- Optimising without measuring
- Hiding missing dependencies with a lint-disable

---

## Day 24 - BFF, authentication and web security
**Mon 21 Dec 2026 | 3 h | Phase 4 - Node, security and deployment | Project: Backend Kit**

**Time plan:** Learn 100 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 10 min
**Why today:** Most real incidents are auth and security mistakes; this day gives you the vocabulary and the patterns.
**Needs first:** Days 14-15, 19

**You will be able to:**
- Explain the BFF pattern and when to use it
- Choose between cookie sessions and tokens
- Review an app against the OWASP risks

**Decision cards today:** Card 8: BFF (Backend for Frontend) vs calling FastAPI directly; Card 13: Auth: cookie sessions vs tokens in localStorage vs OIDC with PKCE

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 24.1 | C | BFF: same origin, secret hiding, shaping data, SSE passthrough, error mapping, disconnect propagation |
| 24.2 | C | AuthN vs AuthZ; sessions vs JWT; cookies (HttpOnly, Secure, SameSite) vs tokens in localStorage; CSRF |
| 24.3 | C | OAuth 2.0 / OIDC concepts: authorisation code with PKCE, tokens, refresh, scopes |
| 24.4 | C | JWT anatomy; verify vs decode; trusting proxy-injected identity headers vs verifying tokens |
| 24.5 | C | OWASP risks mapped to web apps: XSS, CSRF, injection, broken access control, SSRF, secrets exposure |
| 24.6 | C | Content Security Policy basics; output encoding; sanitising untrusted HTML |
| 24.7 | C | Authorisation on every route (not just the UI); ownership checks |
| 24.8 | D | Decision card 8: BFF (Backend for Frontend) vs calling FastAPI directly (full card in DECISION_PLAYBOOK.md) |
| 24.9 | D | Decision card 13: Auth: cookie sessions vs tokens in localStorage vs OIDC with PKCE (full card in DECISION_PLAYBOOK.md) |
| 24.10 | W | FastAPI side (provided): OAuth2PasswordBearer, JWT issue and verify, dependency-based guards; you read it to know what the front end must send |
| 24.11 | W | Rate limiting, input validation with Zod, logging without personal data |
| 24.12 | W | Enterprise SSO from a single-page app: Microsoft Entra ID with MSAL (flow and pitfalls) |
| 24.13 | W | Refresh-token rotation and session-expiry UX |
| 24.14 | A | mTLS, WAFs, secrets managers |

**Lab:** Put an Express BFF in front of Backend Kit with a cookie session login, proxying and SSE passthrough; run the security checklist against it.
**Deliverable / done-when:** A test proves user A cannot access user B's data; CSRF protection demonstrated.

**Self-test (closed book):**
1. Why is a client-side route guard not security?
2. Where should a session token live in a browser app?
3. Decode vs verify a JWT: what is the risk of decoding only?

**Classic mistakes:**
- Trusting an identity header from the public internet
- Storing long-lived tokens in localStorage

---

## Day 25 - Docker, compose, reverse proxies and the deployment landscape
**Tue 22 Dec 2026 | 3 h | Phase 4 - Node, security and deployment | Project: Pulse**

**Time plan:** Learn 99 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 11 min
**Why today:** You asked where to deploy what; this day gives you the map, and makes every project reproducible on any laptop.
**Needs first:** Days 1, 14-15, 19-24

**You will be able to:**
- Containerise a full stack
- Route traffic through a reverse proxy
- Choose a deployment target deliberately

**Decision cards today:** Card 19: Where to deploy: static host vs Vercel vs containers vs Kubernetes

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 25.1 | C | Docker: images, containers, layers, Dockerfile, multi-stage builds, .dockerignore, non-root users, healthchecks |
| 25.2 | C | docker compose: frontend + BFF + FastAPI + Postgres + Redis; networks; volumes; env; service DNS names |
| 25.3 | C | Reverse proxy with nginx or Caddy or Traefik: route /api, TLS, SSE settings (disable buffering) |
| 25.4 | C | CI basics with GitHub Actions: lint, test, build, image, cache |
| 25.5 | C | Where to deploy what: static/CDN, Vercel (SPA and Next.js), containers on a cluster (EKS/AKS), desktop builds via releases; cost and control trade-offs |
| 25.6 | C | Environment promotion: config per environment, secrets, 12-factor ideas |
| 25.7 | C | Health, readiness and graceful shutdown for containers |
| 25.8 | D | Decision card 19: Where to deploy: static host vs Vercel vs containers vs Kubernetes (full card in DECISION_PLAYBOOK.md) |
| 25.9 | W | Kubernetes objects: Pod, Deployment, Service, Ingress, ConfigMap, Secret; probes; run minikube locally |
| 25.10 | W | GitOps concept: desired state in Git, Argo CD / Flux reconciliation |
| 25.11 | W | Docker networking: bridge, host, why localhost inside a container is not your laptop |
| 25.12 | W | Local observability stack with compose: Grafana, Loki, Prometheus; reading your FastAPI and BFF logs |
| 25.13 | W | CI secrets and OIDC to cloud providers instead of long-lived keys |
| 25.14 | W | Quality gates in CI: types, lint, tests, dependency audit, SBOM concept |
| 25.15 | A | Terraform and infrastructure as code; service meshes; serverless |
| 25.16 | A | Cloud service map: S3 + CloudFront, ECS/EKS, Azure Static Web Apps and AKS |

**Lab:** Run Backend Kit + BFF + Postgres + Redis behind nginx with docker compose; add a GitHub Action that builds the images.
**Deliverable / done-when:** One command brings up the whole stack; SSE still streams through nginx.

**Self-test (closed book):**
1. Why does localhost inside a container not reach your laptop's service?
2. Which deployment target for a static site, a Next.js app, and a FastAPI service, and why?
3. What does GitOps add over 'kubectl apply'?

**Classic mistakes:**
- Leaving proxy buffering on and breaking SSE
- Baking secrets into images

---

## Day 26 - React III: routing, server-state data layer, uploads and client auth
**Wed 23 Dec 2026 | 3 h | Phase 5 - React, UI system, motion, testing and reliability | Project: Pulse**

**Time plan:** Learn 100 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 10 min
**Why today:** Real apps have URLs and cached server data; getting these right removes most hand-written loading and sync code.
**Needs first:** Days 22-23, 24

**You will be able to:**
- Build nested routes and layouts
- Cache and mutate server data
- Handle login, errors and uploads

**Decision cards today:** Card 11: State: useState vs Context vs Zustand vs server-state (SWR/TanStack Query) vs the URL; Card 26: Routing: React Router vs TanStack Router

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 26.1 | C | React Router (v7 library mode): routes, nested layouts, params, search params, navigation, 404, redirects |
| 26.2 | C | Server-state libraries: **TanStack Query in depth** - keys, cache, revalidation, mutations, optimistic updates, infinite lists. SWR at recognition level only (it does the same job more simply, and it is what the learner's work codebase uses). Includes polling with `refetchInterval` and `refetchIntervalInBackground: false`, query keys built from the URL's search params, and `invalidateQueries` after a mutation |
| 26.3 | C | URL as state: filters and pagination in the query string |
| 26.4 | C | Client auth: login flow, 401/403 handling, protected routes (UX, not security) |
| 26.5 | C | File upload to FastAPI (multipart) with progress; download and export |
| 26.6 | C | Typed fetchers using the generated client from Day 18 |
| 26.7 | D | Decision card 11: State: useState vs Context vs Zustand vs server-state (SWR/TanStack Query) vs the URL (full card in DECISION_PLAYBOOK.md) |
| 26.8 | W | Prefetching and preloading |
| 26.9 | W | Error and loading boundaries at route level |
| 26.10 | W | GraphQL concepts and when to choose it over REST |
| 26.11 | W | Pagination patterns: cursor, infinite scroll, virtualised lists |
| 26.12 | A | React Router data APIs (loaders/actions) vs query libraries |
| 26.13 | C | TanStack Router, taught as deeply as React Router: file-based routes and the generated route tree (never edit `routeTree.gen.ts`); the root layout and `Outlet`; `basepath` for an app served under a sub-path; typed search params with `validateSearch` and a Zod schema; `beforeLoad` guards that throw `redirect`; typed `Link` and params |
| 26.14 | D | Decision card 26: Routing: React Router vs TanStack Router (full card in DECISION_PLAYBOOK.md) |

**Lab:** Pulse routes /jobs, /jobs/:id, /settings; filterable table with URL state; create-job form; file upload with progress; optimistic cancel. (These routes use React Router; on Day 31 the same kind of routes are built with TanStack Router.)
**Deliverable / done-when:** Reloading any URL restores the exact view; cancelling a job updates instantly and rolls back on failure.

**Self-test (closed book):**
1. Why not put server data in useState?
2. What is a cache key and why does it matter?
3. How does an optimistic update roll back?

**Classic mistakes:**
- Syncing server data into local state by hand
- Treating a client-side guard as security

---

## Day 27 - The UI system: Tailwind v4, Radix/shadcn, data tables and charts
**Thu 24 Dec 2026 | 3 h | Phase 5 - React, UI system, motion, testing and reliability | Project: Pulse**

**Time plan:** Learn 97 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 13 min
**Why today:** A design system is how you build good-looking, accessible UI fast without being a designer.
**Needs first:** Days 2-3, 22-26

**You will be able to:**
- Style with utilities and tokens
- Compose accessible primitives
- Build data-heavy views

**Decision cards today:** Card 3: shadcn/ui vs MUI or Mantine vs your own components; Card 18: Charts: Recharts vs ECharts vs D3 vs raw SVG or canvas

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 27.1 | C | Tailwind v4: CSS-first config, @theme tokens, utilities, variants (hover, focus-visible, dark, responsive, data-*, aria-*) |
| 27.2 | C | cn() = clsx + tailwind-merge; cva variants; extracting components, not @apply |
| 27.3 | C | Radix primitives (Dialog, DropdownMenu, Tooltip, Popover); what you get free; asChild |
| 27.4 | C | shadcn/ui model: components copied into your repo; button, input, sheet, sidebar, command palette, skeleton |
| 27.5 | C | Data tables with TanStack Table: sorting, filtering, pagination; virtualisation concept |
| 27.6 | C | Charts with Recharts: line/bar/area, tooltips, responsive containers; accessible alternatives; validating data first |
| 27.7 | C | SVG and Canvas 2D basics: drawing, scaling, accessibility |
| 27.8 | D | Decision card 3: shadcn/ui vs MUI or Mantine vs your own components (full card in DECISION_PLAYBOOK.md) |
| 27.9 | D | Decision card 18: Charts: Recharts vs ECharts vs D3 vs raw SVG or canvas (full card in DECISION_PLAYBOOK.md) |
| 27.10 | W | Icons, toasts, theme provider; typography plugin for prose |
| 27.11 | W | Design tokens and consistency checks |
| 27.12 | W | Animation systems compared: CSS, framer-motion, View Transitions |
| 27.13 | A | Storybook; other component libraries (MUI, Mantine) |
| 27.14 | A | D3.js and ECharts for advanced visualisation |

**Lab:** Restyle Pulse with Tailwind and shadcn; add a sortable jobs table, a job-duration chart and a command palette.
**Deliverable / done-when:** No bespoke CSS besides tokens; every interactive element is keyboard-accessible.

**Self-test (closed book):**
1. Why own shadcn's code instead of installing a library?
2. What does cn() solve?
3. What accessibility does Radix give you, and what is still on you?

**Classic mistakes:**
- Repeating long class strings instead of extracting components
- Charts with no text alternative

---

## Day 28 - Quality: testing, UX states and accessibility
**Fri 25 Dec 2026 | 3 h | Phase 5 - React, UI system, motion, testing and reliability | Project: Pulse**

**Time plan:** Learn 72 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 38 min
**Why today:** Tests let you change streaming and desktop code without fear, and are how you verify any AI-written change.
**Needs first:** Days 14-15, 22-27

**You will be able to:**
- Test behaviour, not implementation
- Mock networks including streams
- Audit accessibility and every UI state

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 28.1 | C | What to test in UI; the testing trophy |
| 28.2 | C | Vitest with Testing Library: render, queries by role, userEvent, findBy; renderHook |
| 28.3 | C | MSW for network mocking, including a streamed response |
| 28.4 | C | Playwright end-to-end: locators, auto-waiting, traces, isolation, running against the compose stack |
| 28.5 | C | UX state inventory per view: empty, loading, streaming, error, offline, partial, permission denied; skeletons vs spinners |
| 28.6 | C | Accessibility audit: axe, keyboard-only, screen-reader pass, live regions for streaming logs |
| 28.7 | W | Motion with framer-motion and reduced-motion |
| 28.8 | W | Why tests flake; coverage as a signal not a goal |
| 28.9 | W | Performance budgets in CI: Lighthouse CI and web-vitals reporting |
| 28.10 | A | Visual regression; contract testing |
| 28.11 | W | Decision and destructive actions: typed confirmation before an irreversible action, a reason dialog, role-aware navigation, and disabled actions that say why, each covered by a test |
| 28.12 | A | oxlint: a fast Rust-based linter; how it differs from ESLint and Biome |

**Lab:** Pulse: 6 component tests, 1 MSW stream test, 1 Playwright flow, and a written accessibility audit.
**Deliverable / done-when:** A deliberate regression turns a test red. Checkpoint 2: Pulse v1 complete.

**Self-test (closed book):**
1. Why query by role instead of test id?
2. How do you test a message that arrives in chunks?
3. What causes flaky e2e tests?

**Classic mistakes:**
- Testing component internals
- Sleeping instead of awaiting a condition

---

## Day 29 - Vite and Vitest in depth
**Sat 26 Dec 2026 (weekend) | 5 h | Phase 5 - React, UI system, motion, testing and reliability | Project: Pulse**

**Time plan:** Learn 162 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 3 min
**Why today:** Vite sits under React, Vue, Vitest and Electron tooling, and Vitest is how you change streaming and desktop code safely; this covers both official guides, not just React Testing Library.
**Needs first:** Days 13-14, 16-18, 22

**You will be able to:**
- Explain Vite's dev/build split and configure it
- Write, filter, mock and debug tests
- Use coverage, snapshots and the UI sensibly

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 29.1 | C | Why Vite (the current line is Vite 8.x): native ES modules in development vs bundling for production |
| 29.2 | C | The vite CLI and config: modes, define, aliases, server options (proxy, port, https) |
| 29.3 | C | Dependency pre-bundling: what and why, optimizeDeps, clearing the cache |
| 29.4 | C | Building for production: build options, code splitting, chunking, source maps, preview |
| 29.5 | C | Performance: bundle analysis, lazy loading, common pitfalls |
| 29.6 | C | Why Vitest and its features; the CLI commands and options; watch mode; filtering tests |
| 29.7 | C | Writing tests: test and describe, expect matchers, async tests, testing-in-practice patterns |
| 29.8 | C | Setup and teardown: beforeEach, afterEach, test context and fixtures |
| 29.9 | C | Snapshots: toMatchSnapshot, inline snapshots, and when snapshots hurt |
| 29.10 | C | Mock functions: vi.fn, spies, and matchers for calls |
| 29.11 | C | Mocking modules and classes: vi.mock, hoisting, factory mocks, automocking |
| 29.12 | C | Mocking the network and the file system: MSW and request mocking, mocking fs |
| 29.13 | C | Test environments: node vs jsdom or happy-dom; environment options |
| 29.14 | C | Coverage: providers, thresholds, reading reports |
| 29.15 | W | Mocking timers, dates and globals: fake timers, system time, stubbing globals and environment |
| 29.16 | W | Debugging tests in VS Code and the CLI |
| 29.17 | W | Reporters, the Vitest UI, and running in CI |
| 29.18 | W | Vite features: TypeScript, JSX, CSS (modules, PostCSS), JSON, glob imports, WebAssembly |
| 29.19 | W | Using plugins: official plugins, plugin order, how a tiny plugin works |
| 29.20 | W | Static asset handling: the public directory, importing assets, base path, images and fonts |
| 29.21 | W | Backend integration: Vite with FastAPI or Express, proxy and manifest concepts |
| 29.22 | W | SSR concepts and how frameworks use Vite |
| 29.23 | W | Component and hook tests with Testing Library (recap) |

**Lab:** Take one app through Vite's features (alias, proxy to your FastAPI, tiny plugin, bundle analysis) and then give it a real Vitest suite: unit tests, a mocked network, fake timers for a reconnect, one snapshot, a coverage threshold in CI.
**Deliverable / done-when:** A measured before/after bundle size; npm test passes with coverage above your threshold; one deliberately broken test shows a clear failure.

**Self-test (closed book):**
1. How does Vite's proxy avoid CORS in development?
2. vi.fn vs vi.spyOn?
3. How do fake timers help test a reconnect with backoff?

**Classic mistakes:**
- Putting secrets in VITE_ variables
- Mocking so much that the test proves nothing

---

## Day 30 - Reliability, performance and safe releases
**Sun 27 Dec 2026 (weekend) | 5 h | Phase 5 - React, UI system, motion, testing and reliability | Project: Pulse**

**Time plan:** Learn 135 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 30 min
**Why today:** Polished apps still fail if they are slow, break silently or cannot be rolled back. This day covers monitoring, performance engineering, resilience and safe rollout, the habits of teams that ship every quarter without fear.
**Needs first:** Days 22-23, 26-28, 29

**You will be able to:**
- Monitor errors and real-user performance
- Diagnose and fix LCP, INP and CLS problems
- Design resilient, safely released features

**Decision cards today:** Card 21: Image formats and delivery: JPEG vs PNG vs WebP vs AVIF vs SVG; Card 23: Error monitoring: hosted service vs self-hosted vs logs only; Card 24: Feature flags: configuration vs a flag service vs build-time switches; Card 25: Performance: what to try first

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 30.1 | C | Error monitoring: capturing, grouping and triaging errors (Sentry-style), source maps, release tracking, breadcrumbs, user context without personal data |
| 30.2 | C | Real-user monitoring: Web Vitals (LCP, INP, CLS) reporting and dashboards |
| 30.3 | C | Reading a performance profile: Chrome Performance panel, long tasks, flame charts; Lighthouse and WebPageTest |
| 30.4 | C | Fixing LCP (images, fonts, critical path), INP (long tasks, hydration, handlers) and CLS (reserved space) |
| 30.5 | C | Bundle and render performance in React: code splitting, virtualisation, memoisation by measurement, the Profiler |
| 30.6 | C | Network performance: HTTP caching, compression, preloading and prefetching, CDN behaviour |
| 30.7 | C | Resilience patterns: timeouts, retries with backoff and jitter, circuit breakers, graceful degradation, offline queues |
| 30.8 | C | Feature flags and progressive rollout: kill switches, canary releases, config vs flags |
| 30.9 | C | Scale thinking: stateless services, queues and background workers, horizontal scaling, sticky sessions vs pub/sub for WebSockets, load-testing basics |
| 30.10 | C | Incidents: logs-first debugging, runbooks, post-mortems |
| 30.11 | D | Decision card 21: Image formats and delivery: JPEG vs PNG vs WebP vs AVIF vs SVG (full card in DECISION_PLAYBOOK.md) |
| 30.12 | D | Decision card 23: Error monitoring: hosted service vs self-hosted vs logs only (full card in DECISION_PLAYBOOK.md) |
| 30.13 | D | Decision card 24: Feature flags: configuration vs a flag service vs build-time switches (full card in DECISION_PLAYBOOK.md) |
| 30.14 | D | Decision card 25: Performance: what to try first (full card in DECISION_PLAYBOOK.md) |
| 30.15 | W | Electron performance profiling; performance budgets in CI |
| 30.16 | A | Chaos testing |

**Lab:** Instrument Pulse: client error capture with release and source maps, Web Vitals reporting, a measured LCP/INP fix, a retry-with-backoff wrapper with a circuit breaker, and a feature flag with a kill switch. Write a one-page runbook.
**Deliverable / done-when:** A before/after performance trace, one captured and grouped error, and a flag that disables a feature without redeploying.

**Self-test (closed book):**
1. What are the three Core Web Vitals and what does each measure?
2. Why add jitter to retries?
3. What is the difference between a feature flag and configuration?

**Classic mistakes:**
- Optimising before profiling
- Sending prompts or personal data to an external error service

---
