# Expansion Plan - What a Builder of Polished, Scalable, Robust Apps Still Needs
**28 Nov 2026.** Written after you asked me to widen my thinking beyond the examples you gave. Method: (1) scan what working teams really use, (2) write down every capability the dream goal needs, (3) test the current syllabus text against each one, (4) price the fixes honestly.

## 1. The reframing
You are not asking for *more technologies*. You are asking for two things my plan under-delivers:
1. **A judgment layer.** For every component: *where it is used, why, how, pros and cons, when NOT to use it, and what to choose instead.* Flexbox vs Grid, plain CSS vs Tailwind, Next.js vs React, Vue vs React, Node vs Express are your examples; the pattern applies to **every** component in the course. This is what separates someone who follows tutorials from someone who ships. It is now a **mandatory part of every lesson** (section 4, and `DECISION_PLAYBOOK.md`).
2. **The craft that makes an app feel premium and survive reality:** visual design, motion, rich interactions, monitoring, performance, resilience, and the product plumbing (payments, email, analytics, privacy) real launches need.

## 2. What working teams use (researched, State of JS 2025, published March 2026)
| Finding | Implication for this course |
|---|---|
| React is still the most used front-end framework (83.6% usage) | The core stack stays React + TypeScript |
| Next.js is the dominant meta-framework (about 59% usage) but divisive; **Astro leads satisfaction by about 39 points**, driven by content sites and its islands architecture | Teach Next.js **and** the decision of when Astro or a plain SPA is better |
| Vite is close to overtaking webpack in usage with a very large satisfaction lead | Vite is the right default (already in the plan) |
| Vitest's rise and Jest's declining satisfaction were highlighted; Playwright is widely liked | Vitest + Playwright (already in the plan) |
| Express is the usage leader but its satisfaction reflects its age; newer frameworks (for example Hono) are growing | Teach Node vs Express vs Fastify vs Hono as a decision, with FastAPI staying your backend |
| The most-reported front-end pain points are architecture, state management, dependency management, build tools and performance (2024 survey) | The decision layer, a state-placement playbook and a performance day target exactly these |
| The average developer uses a small number of frameworks over a career; the 'framework wars' are over | Depth in one stack beats a tour of five |

Sources: 2025.stateofjs.com (libraries pages), InfoQ (March 2026), Strapi and codercops summaries of the same survey, InfoWorld (2024 survey). Numbers are quoted from those summaries; check the survey site for exact figures.

## 3. The capability probe (51 capabilities, tested against the actual v4 syllabus text)
**Result: 24 covered, 5 thin, 22 missing.** I tightened the first-pass patterns after they gave false positives (for example 'source maps' counted as maps, and desktop crash reporting counted as web error monitoring). The probes are my keyword tests: a miss means no item names it; a hit does not prove depth.

**Visual craft** - 2 covered, 1 thin, 4 missing

| Capability | Why it matters | Status | Where (v4 days) |
|---|---|---|---|
| Visual hierarchy, spacing scale, type scale, colour systems | what makes UI look professional rather than 'developer-made' | **Covered** | 3, 5 |
| Colour theory: palettes, contrast, semantic colour roles, OKLCH/HSL | consistent, accessible, themeable colour | **Covered** | 25 |
| Elevation, depth, shadows, borders as a system | polish and hierarchy | **Missing** | - |
| Icons, imagery, illustration, brand assets | completeness of a product's look | **Missing** | - |
| UI pattern library (navigation, settings, onboarding, empty states, dashboards) | knowing which pattern solves which problem | **Missing** | - |
| Design handoff and reading Figma designs | working from a designer's spec or mockups | **Thin** | 20 |
| Design critique and reference-driven design practice | how to improve your own screens | **Missing** | - |

**Motion** - 1 covered, 1 thin, 1 missing

| Capability | Why it matters | Status | Where (v4 days) |
|---|---|---|---|
| Transitions, animation, micro-interactions | feels alive and responsive | **Thin** | 25, 26 |
| Page and layout transitions (View Transitions API) | smooth navigation | **Covered** | 3, 25, 28 |
| Gesture, drag and scroll-linked animation | hyper-functional feel | **Missing** | - |

**Hyper-functional** - 5 covered, 1 thin, 6 missing

| Capability | Why it matters | Status | Where (v4 days) |
|---|---|---|---|
| Data tables: sort, filter, paginate, virtualise | core of every admin app | **Covered** | 25 |
| Rich text and markdown editors | notes, comments, docs features | **Thin** | 35 |
| Comboboxes, date pickers, multi-select, tag inputs | real form inputs | **Missing** | - |
| Undo/redo and command history | editing apps feel safe | **Missing** | - |
| Keyboard shortcuts and command palette | power-user speed | **Covered** | 25, 30, 39 |
| Search: fuzzy client-side and full-text server-side | finding things fast | **Missing** | - |
| Charts and data visualisation choices | dashboards and reports | **Covered** | 25 |
| Maps and geospatial UI | location features | **Missing** | - |
| File upload, preview, drag-drop, large files | real workflows | **Covered** | 24, 35 |
| Autosave, drafts, conflict handling | no lost work | **Missing** | - |
| Real-time collaboration and presence | multi-user features | **Missing** | - |
| Internationalisation and localisation | global users | **Covered** | 27, 28 |

**Robust and scalable** - 7 covered, 0 thin, 4 missing

| Capability | Why it matters | Status | Where (v4 days) |
|---|---|---|---|
| Error monitoring and crash reporting (Sentry-style) | know when users hit bugs | **Missing** | - |
| Structured logging, metrics, tracing | debug in production | **Covered** | 17, 20, 36 |
| Web performance: Core Web Vitals (LCP, INP, CLS) and profiling | fast feels good, and ranks higher | **Covered** | 27, 36 |
| Caching layers: browser, CDN, server | speed and cost | **Covered** | 27, 28 |
| Resilience: retries, timeouts, graceful degradation, idempotency | apps that fail gently | **Missing** | - |
| Feature flags and safe rollouts | ship without fear | **Missing** | - |
| Retries, timeouts, backoff, idempotency | network failures are normal | **Covered** | 12 |
| Security: OWASP, CSP, auth, secrets | trust | **Covered** | 19 |
| Load/scale thinking: stateless services, queues, WebSocket scaling | survive growth | **Missing** | - |
| CI/CD, containers, environments | repeatable delivery | **Covered** | 20, 27, 28, 39, 41 |
| Testing pyramid: unit, component, e2e, a11y, visual | confidence to change code | **Covered** | 26, 28, 31, 32 |

**Product** - 3 covered, 0 thin, 5 missing

| Capability | Why it matters | Status | Where (v4 days) |
|---|---|---|---|
| Authentication providers and SSO | users sign in | **Covered** | 19, 20 |
| Payments and billing (Stripe-style) | charge for what you build | **Missing** | - |
| Transactional email and notifications | password resets, receipts | **Missing** | - |
| File and object storage (presigned URLs) | user files at scale | **Covered** | 11, 20 |
| Product analytics and event tracking | know what users do | **Missing** | - |
| Privacy, consent and legal basics (cookies, GDPR) | legally safe to launch | **Missing** | - |
| SEO and structured data | be found | **Covered** | 9, 27, 39 |
| Content management and docs sites (MDX/CMS) | non-developers can edit | **Missing** | - |

**Desktop** - 3 covered, 0 thin, 0 missing

| Capability | Why it matters | Status | Where (v4 days) |
|---|---|---|---|
| Native feel: menus, tray, shortcuts, dark mode | feels like a Mac/Windows app | **Covered** | 29, 30 |
| Packaging, signing, auto-update | users can install it | **Covered** | 31 |
| Local-first data and sync | works offline | **Covered** | 30, 35 |

**Agentic UX** - 1 covered, 1 thin, 0 missing

| Capability | Why it matters | Status | Where (v4 days) |
|---|---|---|---|
| Streaming, tools, approvals, structured output UI | the AI-product experience | **Covered** | 33, 34 |
| Trust UX: citations, confidence, traces, feedback | users believe it | **Thin** | 33, 34 |

**Architecture** - 2 covered, 1 thin, 2 missing

| Capability | Why it matters | Status | Where (v4 days) |
|---|---|---|---|
| State placement and data architecture | top pain point in surveys | **Covered** | 34, 36 |
| Component library architecture, tokens, Storybook | reuse across products | **Thin** | 25 |
| Monorepo and shared contracts | quarterly launches share code | **Covered** | 11, 16, 36 |
| Stack decision-making: comparing options and trade-offs | choose the right tool per project | **Missing** | - |
| State machines for complex flows (wizards, multi-step) | fewer impossible-state bugs | **Missing** | - |

## 4. The judgment layer (new, mandatory)
Every concept in every lesson now answers six questions, in a fixed **Apply** card: **Where it is used** (real examples), **Why** you would choose it, **How** (smallest working example), **Pros and cons**, **When NOT to use it**, and **What to choose instead**. About 25 of the biggest decisions get a full comparison card (Flexbox vs Grid, CSS vs Tailwind, Next.js vs React vs Astro, and so on); 19 are already written in `DECISION_PLAYBOOK.md`.
**Cost, honestly:** about 6 h for the short Apply line on all 338 core items, plus about 4 h for 25 full cards, x1.3 realistic pace = **about 13 hours**. A lean version (18 cards and a pass of the short lines only on decision-heavy items) is about 6 hours.

## 5. Proposed additions (modules)

### E1 - UI craft for developers (3 h; 10 core, 1 working, 1 aware)
**Where it goes:** Phase 1, right after Tailwind (so every later build looks good)

- [C] Visual hierarchy: size, weight, colour and spacing as the four levers; the squint test
- [C] A spacing system (4 or 8 pt scale), layout rhythm, and density (compact vs comfortable)
- [C] Type systems: scale, pairing, line length, line height, tabular figures for data
- [C] Colour systems: building a palette (HSL/OKLCH), semantic roles, contrast, dark-mode palettes
- [C] Elevation and depth: shadows, borders, overlays and surfaces as one system
- [C] Icons, imagery and illustration: icon sets, SVG, image treatment, empty-state art, brand assets
- [C] The UI pattern library: navigation (top, side, tabs, breadcrumbs), settings pages, forms, tables, cards, dashboards - where each is used
- [C] States and feedback designed on purpose: hover, focus, active, loading, success, error, empty
- [C] Design critique: reading a screen, five-minute fixes, studying real products and design systems and copying with understanding
- [C] Design handoff: reading a Figma file (inspect, tokens, auto layout), exporting assets, building from a mockup
- [W] Basic Figma use; colour and motion accessibility
- [A] Brand identity and logo design

### E2 - Motion and micro-interactions (3 h; 8 core, 1 working, 1 aware)
**Where it goes:** Phase 5, after the UI-system day (it uses React and Tailwind)

- [C] Motion principles: purpose, duration, easing, choreography, restraint
- [C] CSS transitions and keyframes done well; animate transform and opacity only (compositor)
- [C] Motion for React (formerly Framer Motion): initial/animate/exit, variants, layout animations, AnimatePresence
- [C] Gestures: hover, tap, drag; spring physics; drag-to-reorder
- [C] Scroll-linked and scroll-triggered animation (scroll-driven animations, IntersectionObserver)
- [C] View Transitions API for page and element transitions (verify browser support on the day)
- [C] Skeletons, loading choreography and optimistic motion
- [C] Reduced motion, performance budget, and when NOT to animate
- [W] GSAP and Lottie: when timelines or After Effects exports are worth it
- [A] WebGL and three.js

### E3 - Hyper-functional components (5 h; 11 core, 1 working, 1 aware)
**Where it goes:** Phase 5, after the data-layer and UI-system days

- [C] Comboboxes, autocomplete and multi-select: accessible patterns and async options
- [C] Date and time pickers; time zones and locale formatting
- [C] Tag inputs, masked and formatted inputs, number inputs
- [C] Rich text editing with a framework (TipTap/ProseMirror concepts); markdown editing with preview
- [C] Undo and redo: the command pattern and history stacks
- [C] Autosave and drafts: debouncing, optimistic concurrency (versions, ETags), conflict-resolution UI
- [C] Search: client-side fuzzy search, server-side full-text (concept), highlighting and keyboard navigation of results
- [C] State machines for complex flows: wizards, multi-step forms, upload flows (XState concepts)
- [C] Real-time collaboration and presence: WebSocket pub/sub, CRDT concepts (Yjs), cursors
- [C] Maps and geospatial UI with MapLibre or Leaflet: markers, clusters, tiles, attribution
- [C] Keyboard-first UX: roving tabindex, focus management, shortcut systems
- [W] Virtualised lists with TanStack Virtual
- [A] Spreadsheet-like grids

### E45 - Reliability, performance and safe releases (5 h; 10 core, 1 working, 1 aware)
**Where it goes:** Phase 5, after testing and before Next.js

- [C] Error monitoring: capturing, grouping and triaging errors (Sentry-style), source maps, release tracking, breadcrumbs, user context without personal data
- [C] Real-user monitoring: Web Vitals (LCP, INP, CLS) reporting and dashboards
- [C] Reading a performance profile: Chrome Performance panel, long tasks, flame charts; Lighthouse and WebPageTest
- [C] Fixing LCP (images, fonts, critical path), INP (long tasks, hydration, handlers) and CLS (reserved space)
- [C] Bundle and render performance in React: code splitting, virtualisation, memoisation by measurement, the Profiler
- [C] Network performance: HTTP caching, compression, preloading and prefetching, CDN behaviour
- [C] Resilience patterns: timeouts, retries with backoff and jitter, circuit breakers, graceful degradation, offline queues
- [C] Feature flags and progressive rollout: kill switches, canary releases, config vs flags
- [C] Scale thinking: stateless services, queues and background workers, horizontal scaling, sticky sessions vs pub/sub for WebSockets, load-testing basics
- [C] Incidents: logs-first debugging, runbooks, post-mortems
- [W] Electron performance profiling; performance budgets in CI
- [A] Chaos testing

### E6 - Product readiness: money, mail, files, data, law (5 h; 9 core, 1 working, 1 aware)
**Where it goes:** Phase 8, before the architecture and review day

- [C] Payments: hosted checkout vs custom, webhooks, idempotency, subscriptions and invoices (Stripe-style); what keeps you out of PCI scope
- [C] Transactional email: providers, templates, deliverability (SPF, DKIM, DMARC), verification and reset flows
- [C] File and object storage: presigned URLs, direct-to-storage uploads, image processing, quotas
- [C] Product analytics: event design, funnels, privacy-aware tracking and consent
- [C] Privacy and legal basics: cookie consent, GDPR and CCPA at a working level, data retention, terms and privacy pages
- [C] Pricing, plans and entitlements: gating features by plan, usage limits, trials
- [C] Onboarding, empty states, in-app help and feedback
- [C] Content: headless CMS vs MDX, docs sites, changelogs, status pages
- [C] Notifications: email, in-app, web push, desktop
- [W] Support tooling; desktop store listing basics
- [A] Tax and invoicing compliance

### E7 - Stack decision workshop (3 h; 6 core, 1 working, 1 aware)
**Where it goes:** Phase 10, immediately before the capstone

- [C] The decision method: constraints, options, criteria, trade-offs; reversible vs irreversible decisions
- [C] Five product briefs (agent console, marketing site, desktop assistant, internal automation tool, consumer chat app): choose a stack, justify it, name the risks
- [C] Architecture decision records (ADRs) and peer review of decisions
- [C] Build vs buy: auth, payments, email, search, analytics; vendor lock-in and exit cost
- [C] Cost thinking: hosting, third-party APIs, LLM costs and caching, team time
- [C] Team skills and maintainability: boring technology, upgrade paths, bus factor
- [W] Presenting a technical decision to non-engineers
- [A] Technical due diligence

## 6. Options and end dates (computed from Friday 8 Jan, 3 h weekdays and 5 h weekends)
The plan is already at 100% of realistic capacity, so **everything added extends the end date**. There is no free lunch.

| Option | What you get | Extra hours after 7 Jan | Ends | Note |
|---|---|---|---|---|
| **A** | Stay at v4 as it is | 0 | Thu 7 Jan 2027 | No judgment layer; Vue 48%, Vitest 49%, Next.js 59%, Express 58% depth-adjusted |
| **B** | Judgment layer + close the 70% gaps | 20 | Wed 13 Jan 2027 | Every technology >= 70%, every concept taught with where/why/how/pros/cons/when-not |
| **C** | **B + polish and robustness (E1, E2, E4/5)** - recommended | 31 | Sat 16 Jan 2027 | Adds the 'sexy' (design and motion) and the 'robust' (monitoring, performance, resilience) |
| **C-lean** | C with a leaner judgment layer and no motion day | 22 | Wed 13 Jan 2027 | Judgment on the ~18 key decisions only; design and robustness kept |
| **D** | Everything (C + E3, E6, E7) | 44 | Tue 19 Jan 2027 | Also hyper-functional components, product readiness, decision workshop |

## 7. Recommendation
- **Do B at minimum.** It is the only way to meet your own 70% rule on every technology *and* get the judgment layer you asked for.
- **My pick is C.** Design craft, motion and robustness are what turn a working app into one people trust and enjoy; they are also hard to learn from docs alone.
- **E3 (hyper-functional components), E6 (product readiness) and E7 (decision workshop) are the right next 'Quarter 1' modules, not blockers.** You need them when a specific product needs them; the lessons can be written on demand with the same standard.
- **If the date is fixed at 7 Jan:** take A, and I will say plainly that the plan is a strong survey, not a judgment-grade course.

## 8. Still parked
Tauri (needs Rust), 3D and WebGL, game development, native mobile, Kubernetes beyond concepts, WebAssembly, GraphQL beyond awareness, Svelte, Astro beyond a small awareness build.

## 9. Limits of this analysis
The probe checks keywords, not teaching quality. Module hours assume the same 3 h / 5 h slots and the same 1.3x realistic pace as v4. The State of JS figures come from published summaries. Decision cards for the remaining concepts are written when each lesson is written, with sources and dates.
