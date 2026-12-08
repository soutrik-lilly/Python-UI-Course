# Days 31-40: Motion, Next.js, Electron

Read `SYLLABUS_00_README_DESIGN.md` first (decisions, budget, coverage, rubric). Lesson rules: `TEACHING_CHARTER.md`. Decision cards: `DECISION_PLAYBOOK.md`.

---

## Day 31 - React and UI consolidation: ship the Support-ticket console
**Mon 28 Dec 2026 | 3 h | Phase 5 - React, UI system, motion, testing and reliability | Project: Pulse**

**Time plan:** Learn 71 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 39 min
**Why today:** A phase review: you have learned React, routing, server state, the UI system and testing in separate days; this day assembles them into one finished, reviewed app (Build B10).
**Needs first:** Days 22-23, 26-27, 29

**You will be able to:**
- Integrate React, routing, server-state, forms and the UI kit into one app
- Place every piece of state deliberately
- Review your own code before anyone else does

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 31.1 | C | Assemble B10: routes, server-state cache, forms, upload, UI kit and tests in one coherent app |
| 31.2 | C | Refactor for state placement: move each piece of state to its right home (Playbook card 11) |
| 31.3 | C | Accessibility and keyboard pass over the whole app |
| 31.4 | C | Write the README, the run script and a one-page architecture note |
| 31.5 | C | Self-review with a checklist: types, error paths, authorisation, effects, keys, tests, duplication |
| 31.6 | C | Quick performance check: React Profiler on the busiest screen, one fix, one measurement |
| 31.7 | W | Decision journal review: reread your Apply cards for Days 22-23, 26-27 and fix any you cannot defend |
| 31.8 | C | Many screens from few patterns: a pattern catalogue (who am I, count things, list with controls, open one, act with a reason, combine several answers), config-driven screens, vertical slices with matching folders on the BFF and the UI, and an id-to-name translation layer in the BFF |
| 31.9 | W | Ship the console as one hardened image: three stages (UI build, BFF build, runtime); a BuildKit secret that writes `.npmrc` only for `npm ci`; the corporate CA certificate in every stage; non-root; a health check on a ping route; Express serving the UI under a sub-path with an `index.html` fallback (Vite `base`, the router's `basepath`) |

**Lab:** Finish B10 (Support-ticket console) with its routes in TanStack Router (file-based routes, typed search params, a `beforeLoad` guard) and its screens built from the patterns of 31.8; ship it as the image of 31.9; self-review it against the checklist; record a three-minute demo.
**Deliverable / done-when:** B10 runs from the README in one command, passes its tests, and has a written self-review.

**Self-test (closed book):**
1. Where does each piece of state in your app live, and why?
2. Which two review findings would you fix first?
3. What would break if the API changed a field name?

**Classic mistakes:**
- Polishing before the app is complete
- Reviewing only the happy path

---

## Day 32 - Vitest deep dive: the remaining guide pages
**Tue 29 Dec 2026 | 3 h | Phase 5 - React, UI system, motion, testing and reliability | Project: Pulse**

**Time plan:** Learn 109 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 1 min
**Why today:** Day 29 introduced Vitest; this day gives each remaining guide page its own item, because testing skill comes from using every tool in the box.
**Needs first:** Days 22, 29

**You will be able to:**
- Use Vitest's features beyond the basics
- Mock every kind of dependency correctly
- Run, debug and report tests in CI

**Decision cards today:** Card 16: Testing: unit vs component vs end-to-end, Vitest vs Jest, Playwright vs Cypress

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 32.1 | C | Vitest: The command-line interface (CLI) - read the official page, build one small example, and write its Apply card [docs: cli] |
| 32.2 | C | Vitest: Feature overview - read the official page, build one small example, and write its Apply card [docs: features] |
| 32.3 | C | Vitest: Filtering tests - read the official page, build one small example, and write its Apply card [docs: filtering] |
| 32.4 | C | Vitest: Mocking classes - read the official page, build one small example, and write its Apply card [docs: mocking/classes] |
| 32.5 | C | Vitest: Mocking dates - read the official page, build one small example, and write its Apply card [docs: mocking/dates] |
| 32.6 | C | Vitest: Mocking globals - read the official page, build one small example, and write its Apply card [docs: mocking/globals] |
| 32.7 | C | Vitest: Mocking modules - read the official page, build one small example, and write its Apply card [docs: mocking/modules] |
| 32.8 | C | Vitest: Mocking timers - read the official page, build one small example, and write its Apply card [docs: mocking/timers] |
| 32.9 | C | Vitest: Debugging tests in the IDE and CLI - read the official page, build one small example, and write its Apply card [docs: debugging] |
| 32.10 | C | Vitest: Testing async code - read the official page, build one small example, and write its Apply card [docs: learn/async] |
| 32.11 | C | Vitest: Debugging a failing test - read the official page, build one small example, and write its Apply card [docs: learn/debugging-tests] |
| 32.12 | D | Decision card 16: Testing: unit vs component vs end-to-end, Vitest vs Jest, Playwright vs Cypress (full card in DECISION_PLAYBOOK.md) |

**Lab:** Raise your SSE parser and job board to a full suite using every item above; add a coverage threshold and a failing-on-purpose test to confirm the reporter output.
**Deliverable / done-when:** Coverage threshold enforced in CI; each Vitest feature above used at least once.

**Self-test (closed book):**
1. When is a snapshot the wrong tool?
2. How do you test code that uses timers, dates and the network together?
3. What does the test context give you that globals do not?

**Classic mistakes:**
- Mocking implementation details
- Ignoring failing-test output until CI

---

## Day 33 - Motion and micro-interactions
**Wed 30 Dec 2026 | 3 h | Phase 5 - React, UI system, motion, testing and reliability | Project: Pulse**

**Time plan:** Learn 87 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 23 min
**Why today:** Motion is what makes an interface feel alive and explain itself; used badly it slows people down. This day teaches the tools and the restraint.
**Needs first:** Days 6, 22-23, 26-27

**You will be able to:**
- Choose the right animation tool for each job
- Build transitions, gestures and page transitions that respect reduced motion
- Know when NOT to animate

**Decision cards today:** Card 15: Animation: CSS vs Motion (React) vs GSAP vs View Transitions

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 33.1 | C | Motion principles: purpose, duration, easing, choreography, restraint |
| 33.2 | C | CSS transitions and keyframes done well; animate transform and opacity only (compositor) |
| 33.3 | C | Motion for React (formerly Framer Motion): initial/animate/exit, variants, layout animations, AnimatePresence |
| 33.4 | C | Gestures: hover, tap, drag; spring physics; drag-to-reorder |
| 33.5 | C | Scroll-linked and scroll-triggered animation (scroll-driven animations, IntersectionObserver) |
| 33.6 | C | Page and element transitions: React 19.3's ViewTransition component (stable since 9 Sep 2026) and the browser View Transitions API (check support on the day) |
| 33.7 | C | Skeletons, loading choreography and optimistic motion |
| 33.8 | C | Reduced motion, performance budget, and when NOT to animate |
| 33.9 | D | Decision card 15: Animation: CSS vs Motion (React) vs GSAP vs View Transitions (full card in DECISION_PLAYBOOK.md) |
| 33.10 | W | GSAP and Lottie: when timelines or After Effects exports are worth it |
| 33.11 | A | WebGL and three.js |

**Lab:** Build B-motion: add to the Support-ticket console a list that animates add/remove/reorder, a drag-to-reorder column, a ViewTransition between list and detail, skeleton loading, and a reduced-motion mode. Measure frame drops in DevTools.
**Deliverable / done-when:** Every animation honours prefers-reduced-motion and animates only transform and opacity; one performance trace shows no long frames.

**Self-test (closed book):**
1. Which two CSS properties are cheap to animate, and why?
2. When would you pick Motion over plain CSS?
3. What does prefers-reduced-motion ask of your UI?

**Classic mistakes:**
- Animating width, height or top on long lists
- Animating everything, so nothing stands out

---

## Day 34 - Next.js: websites with server rendering, SEO and a FastAPI back end
**Thu 31 Dec 2026 | 3 h | Phase 6 - Websites (Next.js) | Project: Atlas**

**Time plan:** Learn 99 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 11 min
**Why today:** A large share of what companies ship is content and marketing sites; Next.js adds server rendering, routing, SEO and deployment on top of the React you now know.
**Needs first:** Days 24-27

**You will be able to:**
- Choose between a SPA and a server-rendered site
- Build an SEO-ready multi-page site
- Connect Next.js to FastAPI safely

**Decision cards today:** Card 6: CSR vs SSR vs SSG vs ISR vs islands

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 34.1 | C | App Router: file-based routing, layouts, nested routes, loading and error files |
| 34.2 | C | Server vs client components; the 'use client' boundary; what can run where |
| 34.3 | C | Rendering modes: static, dynamic, revalidation (ISR) at concept level; Next.js 16.4 (Oct 2026) recommends Cache Components ('use cache') and makes them the default in Next.js 17; proxy.ts replaces middleware |
| 34.4 | C | Data fetching on the server; calling FastAPI from server code; keeping secrets server-side |
| 34.5 | C | Server Actions and route handlers for forms; validating with Zod; the proxy file (middleware's Next 16 name) for auth redirects |
| 34.6 | C | SEO and metadata: titles, Open Graph, sitemap, robots, structured data; Core Web Vitals basics |
| 34.7 | C | Images and fonts optimisation; build output and deployment: Vercel vs a Docker 'standalone' container |
| 34.8 | C | Caching layers end to end: browser, CDN, framework cache, and invalidation reasoning |
| 34.9 | D | Decision card 6: CSR vs SSR vs SSG vs ISR vs islands (full card in DECISION_PLAYBOOK.md) |
| 34.10 | W | Authentication in Next.js with a session cookie; protecting routes on the server |
| 34.11 | W | Internationalised routing; MDX content |
| 34.12 | W | Astro and other static-first options; when Next.js is overkill |
| 34.13 | W | Streaming server rendering with Suspense in Next.js |
| 34.14 | A | Edge runtime; partial prerendering; React Server Components internals |

**Lab:** Build Atlas: a 4-page marketing site with a markdown blog, a contact form (server action posting to FastAPI), full metadata, deployed (personal content only).
**Deliverable / done-when:** Lighthouse performance and SEO 90+; the contact form works without client JavaScript.

**Self-test (closed book):**
1. When would you choose Next.js over a Vite SPA?
2. Why must a secret never be read in a client component?
3. What does revalidation do?

**Classic mistakes:**
- Marking everything 'use client' and losing the benefits
- Leaking an API key into the browser bundle

---

## Day 35 - Next.js in depth: caching, auth, SEO, deployment
**Fri 01 Jan 2027 | 3 h | Phase 6 - Websites (Next.js) | Project: Atlas**

**Time plan:** Learn 108 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 2 min
**Why today:** Day 34 introduced Next.js; this covers the rest of the official getting-started and guides that real sites depend on.
**Needs first:** Day 34

**You will be able to:**
- Reason about Next.js caching and revalidation
- Handle auth, errors, styling, i18n and content
- Test and deploy a Next.js app

**Decision cards today:** Card 5: React SPA (Vite) vs Next.js vs Astro

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 35.1 | C | Installation and project structure in depth; linking and navigating (Link, prefetching, useRouter) |
| 35.2 | C | Caching and revalidation: the caching model, revalidatePath and revalidateTag, time-based revalidation, how revalidation works, ISR, CDN caching, keeping pages static |
| 35.3 | C | Error handling: error.tsx, not-found, global errors, expected vs unexpected errors |
| 35.4 | C | CSS in Next.js: CSS Modules, Tailwind, Sass, global styles; environment variables |
| 35.5 | C | Client-side data fetching with SWR and TanStack Query inside Next.js |
| 35.6 | C | Authentication patterns: sessions, proxy checks, data security (a data access layer), content security policy, redirecting |
| 35.7 | C | Internationalised routing; MDX content; JSON-LD structured data |
| 35.8 | C | Streaming and Suspense; lazy loading; scripts and third-party libraries; analytics; videos |
| 35.9 | C | Testing Next.js with Playwright and Vitest; debugging and local development; the production checklist |
| 35.10 | C | Deployment: deploying to platforms, self-hosting (Docker standalone output), static exports, single-page apps |
| 35.11 | D | Decision card 5: React SPA (Vite) vs Next.js vs Astro (full card in DECISION_PLAYBOOK.md) |
| 35.12 | W | PWAs and offline support; view transitions |
| 35.13 | W | Rendering philosophy: server vs client, interactive apps, preventing a flash before hydration, public static pages |

**Lab:** Extend Atlas into a real site: a blog from MDX with structured data, locale routing, an authenticated dashboard page, error and not-found pages, and a Docker standalone build; test two routes with Playwright.
**Deliverable / done-when:** Lighthouse 90+, tests green, and the Docker image serves the site.

**Self-test (closed book):**
1. Which Next.js cache would you invalidate after a CMS edit, and how?
2. Why must authorisation checks live next to the data, not only in layouts?
3. When is a static export enough?

**Classic mistakes:**
- Relying on layout-level auth alone
- Caching personalised data in a shared cache

---

## Day 36 - Next.js deep dive II: the remaining guides
**Sat 02 Jan 2027 (weekend) | 5 h | Phase 6 - Websites (Next.js) | Project: Atlas**

**Time plan:** Learn 103 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 62 min
**Why today:** Days 34, 35 covered Next.js in two passes; this day dedicates an item to each remaining high-value official guide, because Next.js is where most real-world surprises hide.
**Needs first:** Days 34, 35

**You will be able to:**
- Use the remaining Next.js guides deliberately
- Reason about caching and rendering trade-offs
- Prepare a Next.js app for production

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 36.1 | C | Next.js: Analytics - read the official page, build one small example, and write its Apply card [docs: guides/analytics] |
| 36.2 | C | Next.js: Debugging Next.js - read the official page, build one small example, and write its Apply card [docs: guides/debugging] |
| 36.3 | C | Next.js: Local development - read the official page, build one small example, and write its Apply card [docs: guides/local-development] |
| 36.4 | C | Next.js: The production checklist - read the official page, build one small example, and write its Apply card [docs: guides/production-checklist] |
| 36.5 | C | Next.js: Loading third-party scripts - read the official page, build one small example, and write its Apply card [docs: guides/scripts] |
| 36.6 | C | Next.js: Third-party libraries - read the official page, build one small example, and write its Apply card [docs: guides/third-party-libraries] |
| 36.7 | C | Next.js: Videos - read the official page, build one small example, and write its Apply card [docs: guides/videos] |
| 36.8 | C | Next.js: Building interactive apps - read the official page, build one small example, and write its Apply card [docs: guides/interactive-apps] |
| 36.9 | C | Next.js: Lazy loading - read the official page, build one small example, and write its Apply card [docs: guides/lazy-loading] |
| 36.10 | C | Next.js: Preventing a flash before hydration - read the official page, build one small example, and write its Apply card [docs: guides/preventing-flash-before-hydration] |
| 36.11 | C | Next.js: Public static pages - read the official page, build one small example, and write its Apply card [docs: guides/public-static-pages] |
| 36.12 | W | Retrieval: explain Cache Components and the proxy file from memory |

**Lab:** Extend Atlas with each guide above where it fits (environment variables, redirects, caching choices, streaming, a production checklist) and write the Apply cards.
**Deliverable / done-when:** Atlas passes the production checklist you wrote and every guide above is used once.

**Self-test (closed book):**
1. Which Next.js cache would you invalidate after a content edit?
2. When would you choose a static export over a server?
3. What belongs in a production checklist?

**Classic mistakes:**
- Enabling every feature because the docs list it
- Caching personalised data in a shared cache

---

## Day 37 - Electron I: architecture, IPC, security and windows
**Sun 03 Jan 2027 (weekend) | 5 h | Phase 7 - Desktop (Electron) | Project: Desk**

**Time plan:** Learn 104 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 61 min
**Why today:** You chose desktop as the priority: this is the foundation. Electron is Chromium plus Node, so everything you learned in 21 days is now the renderer.
**Needs first:** Days 16-24, 22-27

**You will be able to:**
- Explain Electron's process model
- Write secure, typed IPC
- Build windows, menus and a tray

**Decision cards today:** Card 14: Electron vs Tauri vs PWA vs native

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 37.1 | C | Process model: main (Node), renderer (Chromium), preload; why the split exists |
| 37.2 | C | Security defaults: contextIsolation, sandbox, nodeIntegration off; never expose raw ipcRenderer |
| 37.3 | C | contextBridge and IPC: ipcMain.handle / ipcRenderer.invoke; validating the sender; typed IPC contracts with TypeScript and Zod |
| 37.4 | C | BrowserWindow: options, lifecycle, multiple windows, saving and restoring window state |
| 37.5 | C | Application menu, context menus, tray icon and menu, native theme (light/dark) |
| 37.6 | C | Dev loop with Vite HMR for the renderer and restarts for main; debugging both processes |
| 37.7 | C | Security checklist: CSP, navigation and new-window guards, no remote code, safe protocol handling |
| 37.8 | C | Electron project structure: main, preload and renderer as separate TypeScript targets; electron-vite; shared types |
| 37.9 | C | The tray popover / quick-window pattern: frameless, always on top, hide on blur |
| 37.10 | D | Decision card 14: Electron vs Tauri vs PWA vs native (full card in DECISION_PLAYBOOK.md) |
| 37.11 | W | Electron 45 is the current stable line (45.3.3, Nov 2026); how the support schedule works |
| 37.12 | W | Custom protocols and loading local files; app.getPath('userData') |
| 37.13 | W | Streaming data from main to renderer: MessagePort vs IPC events |
| 37.14 | A | Tauri and other desktop runtimes: trade-offs |

**Lab:** Desk v0: an Electron + React + TypeScript app with typed IPC (read/write settings), a tray icon, an application menu and persisted window size.
**Deliverable / done-when:** The renderer has no Node access and the app still reads and writes settings through typed IPC.

**Self-test (closed book):**
1. Why is nodeIntegration dangerous?
2. What does contextBridge actually expose?
3. How do you validate that an IPC message came from your own window?

**Classic mistakes:**
- Exposing ipcRenderer wholesale through the bridge
- Loading remote URLs in a privileged window

---

## Day 38 - Electron II: native features, a FastAPI sidecar and local data
**Mon 04 Jan 2027 | 3 h | Phase 7 - Desktop (Electron) | Project: Desk**

**Time plan:** Learn 89 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 21 min
**Why today:** Desktop apps earn their keep through OS integration and local-first data; this is also where your Python agent code lives next to the UI.
**Needs first:** Days 19, 37

**You will be able to:**
- Use OS features properly
- Run and supervise a FastAPI sidecar from Electron
- Persist data locally and safely

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 38.1 | C | Notifications: since Electron 42 macOS uses UNNotification and the app must be code-signed or notifications fail; test accordingly |
| 38.2 | C | Global shortcuts, open/save dialogs, drag and drop of files, clipboard, login-item autostart |
| 38.3 | C | The sidecar: spawn FastAPI from main (Day 19), choose a free port, wait for /health before showing the window, restart with backoff, shut down in the right order |
| 38.4 | C | Packaging Python for users: PyInstaller (or similar) bundle vs requiring system Python; trade-offs and size |
| 38.5 | C | Local persistence: SQLite (better-sqlite3) in main vs via FastAPI; userData paths; schema migrations; backups; encryption at rest concept |
| 38.6 | C | Background behaviour: close-to-tray, single-instance lock, deep links (custom protocol) |
| 38.7 | C | Secrets: use safeStorage / OS keychain, never plain files |
| 38.8 | C | Local-first sync design: conflict resolution and CRDT concepts |
| 38.9 | W | Permission prompts and entitlements (macOS) and denial UX; power and idle events |
| 38.10 | W | Native modules and rebuilding for Electron's Node version |
| 38.11 | W | Per-platform integration: macOS dock and menu bar vs Windows taskbar and jump lists |
| 38.12 | W | Audio, microphone and screen-capture permissions (desktopCapturer) |
| 38.13 | A | Accessibility APIs; screen capture permissions |

**Lab:** Desk v1: spawns your FastAPI sidecar, stores notes locally, a global shortcut opens a quick-capture window, a native notification confirms saves.
**Deliverable / done-when:** Killing the sidecar mid-use is detected and recovered; data survives restarts.

**Self-test (closed book):**
1. Why wait for the sidecar's health check before loading the UI?
2. Where should an API key be stored in a desktop app?
3. What happens to notifications on an unsigned macOS build?

**Classic mistakes:**
- Hard-coding a port
- Leaving orphaned sidecar processes after quit

---

## Day 39 - Electron III: packaging, signing, auto-update and cross-platform behaviour
**Tue 05 Jan 2027 | 3 h | Phase 7 - Desktop (Electron) | Project: Desk**

**Time plan:** Learn 58 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 52 min
**Why today:** A desktop app is only real once someone else can install it; signing and updates are where most first attempts fail.
**Needs first:** Days 25, 37-38

**You will be able to:**
- Produce installers for macOS and Windows
- Understand signing and notarisation
- Ship updates safely

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 39.1 | C | Packaging with electron-builder or Electron Forge: config, asar, per-platform targets (dmg/zip, nsis/msix), universal macOS arm64 + x64 |
| 39.2 | C | macOS: Developer ID signing, hardened runtime, entitlements, notarisation with notarytool, stapling; Windows signing options |
| 39.3 | C | Auto-update: electron-updater feeds, update channels, staged rollout, rollback; update security |
| 39.4 | C | Release pipeline: CI matrix for macOS/Windows/Linux, secrets handling, artifacts to GitHub Releases; versioning |
| 39.5 | C | Cross-platform differences: menu bar vs window menu, shortcuts, title bars, file paths, fonts, high-DPI |
| 39.6 | W | Logging and crash diagnostics (electron-log); opt-in telemetry |
| 39.7 | W | End-to-end testing of Electron with Playwright |
| 39.8 | W | Electron performance: start-up time, memory, bundle size, lazy windows |
| 39.9 | A | Mac App Store and MSIX distribution |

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

## Day 40 - Electron deepening: windows, hardening, processes and testing
**Wed 06 Jan 2027 | 3 h | Phase 7 - Desktop (Electron) | Project: Desk**

**Time plan:** Learn 64 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 46 min
**Why today:** Days 37-39 built a shippable app; this finishes the official Electron guides so you can customise, harden and test it.
**Needs first:** Days 37-39

**You will be able to:**
- Customise windows and title bars
- Harden an Electron app and use utility processes
- Debug, test and measure it

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 40.1 | C | Window customization: frameless windows, custom title bars, custom window styles, custom window interactions and drag regions |
| 40.2 | C | Accessibility in Electron; DevTools extensions; debugging the main process and debugging in VS Code |
| 40.3 | C | ES modules in Electron; message ports and utility processes for multithreading |
| 40.4 | C | Electron Fuses and ASAR hardening; Electron versioning and the support timeline; Forge vs electron-builder overview |
| 40.5 | C | Online and offline events; progress bars; web embeds (webview vs iframe vs WebContentsView) |
| 40.6 | C | Native Node modules; macOS dock and Windows taskbar integration; crash reporting; performance |
| 40.7 | C | Automated testing for Electron with Playwright; the tutorial's adding-features recap |
| 40.8 | A | Mac App Store and Windows Store distribution |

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
