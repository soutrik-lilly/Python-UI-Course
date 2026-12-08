# Project spine - Days 1 to 50, mapped onto the Corner Cup Platform

**Read first:** `NORTH_STAR.md` (the product and its releases). This file puts every day of the course on that product. The running record of what really exists is `PLATFORM_LEDGER.md`.

*Status: a proposal for the learner to approve. Built by reading the Lab and Deliverable of every day (Days 1 to 50), the README's phase table, build ladder and checkpoints. I have not read each day's full block yet; I will before writing that day.*

## 1. The rules
1. **Each day starts from the previous day's finished work.** The learner copies their own finished folder forward. A clean reference copy is provided only if theirs is too broken to continue.
2. **A day's lab is the day's increment.** The lab text in the syllabus does not change; only its *scenario* does. The skill taught is identical.
3. **Exercises (E, M, H items) stay as sandbox files**, but each says where it lands in the platform.
4. **Tags:** **FIT** = the lab is the increment as written. **RESKIN** = same skills, scenario changed to fit the product. **SIDE** = back-end work that no day teaches (section 3).
5. **Every lesson ends with a "Corner Cup increment" section**, and a line is appended to `PLATFORM_LEDGER.md`.

## 2. Day by day

| Day | The syllabus's lab (short) | The Corner Cup increment | Tag |
|---|---|---|---|
| **1** | B1: linked semantic pages | Four pages: home, menu, recipe, login | FIT (done) |
| **2** | CSS layouts; planted scroll bug | One shared stylesheet; nav bar; drink cards; sign-in card; the staff-board shell | FIT (built) |
| **3** | SiteKit v0.1: responsive, dark mode, a11y, Git, PR, tag | **R0:** a responsive, dark-mode storefront in Git | FIT |
| **4** | docs page and data-table page: figure, video, SVG chart, accessible table, fonts, layers | Recipe article; accessible menu table; "busiest hours" chart; `old.css` moves into a cascade layer | FIT (the video needs a practice clip) |
| **5** | B3: rebuild in Tailwind; pricing page | Home rebuilt in Tailwind; the menu becomes the pricing page | FIT |
| **6** | B-craft: tokens, icons, empty state, onboarding | Token file; icons; "your cart is empty"; first-visit onboarding | FIT |
| **7** | utils: clamp, slugify, memoize, once, formatTime | Quantity limits (`clamp`), menu slugs, price memo, **`once` as the double-submit guard**, pickup time with `Intl` | FIT |
| **8** | inventory module of pure functions, tests, frozen input | Cart and stock functions in **integer cents**: add, update, remove, group, search | FIT |
| **9** | SiteKit v0.2: theme toggle, mobile menu, debounced search, validated form | Menu search; mobile navigation; theme toggle; a validated sign-in or contact form | FIT |
| **10** | B4b kanban: drag and drop, keyboard alternative, custom events, infinite scroll | **The barista order board** (New, Brewing, Ready) with `orderMoved` events; infinite-scroll order history | FIT |
| **11** | class library: event emitter, LRU cache, validated model | An event bus for order events; a menu cache; validated `Order` and `MenuItem` models | FIT |
| **12** | decision journal; rebuild an earlier tool | Rebuild the cart module using two new language features | FIT |
| **13** | SiteKit on Vite, deployed; **Checkpoint 1** | **R1: the storefront is live at a public URL** | FIT |
| **14** | Backend Kit v0; vanilla client with loading, error, cancel; CORS | The menu loads from an API; create and list menu items; a clear offline error. **S1, S2 begin** | FIT *(assumes Backend Kit's `items` are menu items: verify)* |
| **15** | SSE and WebSocket live logs; parser tests | **Live order status** and an event log on the board | FIT *(assumes `jobs` are orders: verify)* |
| **16** | convert inventory and SiteKit scripts to strict TypeScript | Cart, stock and storefront scripts in TypeScript | FIT |
| **17** | model job events as a union; Zod; exhaustive switch | The `OrderEvent` union: queued, brewing, note, ready, cancelled, failed | FIT |
| **18** | workspace with a generated, typed API client | A typed client: rename a field on the server and the client stops compiling | FIT |
| **19** | Node supervisor for Backend Kit | A dev supervisor for the Core API (restart with backoff): the seed of the Desk sidecar | RESKIN |
| **20** | B6 organiser CLI; B7 Express notes API | B6 = **supplier-receipts organiser** (watch a folder, sort by supplier and month). B7 = **Kitchen Notes API** (prep and recipe notes: the learner's own "Kitchen Notes" brand) | RESKIN (supporting tools) |
| **21** | extend B7: static files, status page, proxy; **identity pass-through and an upstream client in front of a fake upstream** (21.8 to 21.10) | The Kitchen Notes status page behind the proxy; **the BFF core: identity middleware and a capped, cached, retrying upstream client** (the heart of AgentDesk's BFF) | RESKIN |
| **22** | Pulse skeleton: job list, form, badges; two planted bugs | **Staff console v0:** order list, new-order form, status badges | FIT |
| **23** | hooks; live log viewer; profile 5,000 lines | A live order-event viewer with measured render counts | FIT |
| **24** | BFF with cookie sessions and SSE passthrough; **user A cannot see user B**; CSRF | **The multi-user core:** customer and staff sessions; the isolation test. **S3** | FIT (**Checkpoint, Day 24**) |
| **25** | `docker compose`: API, BFF, Postgres, Redis behind nginx; GitHub Action | **The whole platform in one command.** **S1 is required here**, S8 and S9 optional | FIT |
| **26** | routes (**React Router and TanStack Router, both in depth; Decision card 26**); URL-state table; upload with progress; optimistic cancel | Orders table with filters; order detail route; menu-image upload; optimistic cancel | FIT |
| **27** | Tailwind and shadcn restyle; sortable table; chart; command palette | A prep-time and sales chart; a command palette that jumps to an order. **S6** | FIT |
| **28** | component tests, MSW stream test, Playwright flow, a11y audit; **Checkpoint** | **Staff console v1** | FIT |
| **29** | Vite and Vitest in depth on one app | The tooling pass on the console | FIT |
| **30** | error capture, Web Vitals, backoff and circuit breaker, feature flag, runbook | A flag `online-ordering` with a kill switch; the runbook "orders are not arriving" | FIT |
| **31** | ship B10, the support-ticket console, **with TanStack Router routes, screens from the six patterns, and one hardened image** (31.8, 31.9); **Checkpoint** | **Customer support console:** complaints, wrong orders, refund requests, built the AgentDesk way | RESKIN (**Checkpoint, Day 31**) |
| **32** | Vitest deep dive on the SSE parser and job board | A full suite for the order-event parser and the board | FIT |
| **33** | B-motion: animated list, drag reorder, ViewTransition, skeletons | Queue reordering (priority); list-to-order-detail transition; skeletons | FIT |
| **34** | Atlas: 4-page site, markdown blog, contact form to FastAPI | **Public website v2** (server-rendered): home, menu, stories, contact | FIT |
| **35** | MDX blog with structured data, locales, authenticated dashboard, Docker standalone | Recipe pages with structured data; two locales; the customer dashboard (orders, points). **S5** | FIT |
| **36** | remaining guides; production checklist | The public site's production checklist | FIT |
| **37** | Desk v0: Electron, React, TypeScript, typed IPC, tray | **Staff desktop v0** | FIT |
| **38** | Desk v1: FastAPI sidecar, local store, global shortcut quick-capture, native notification | **Quick order entry at the counter**; a local queue; an "order ready" notification | RESKIN |
| **39** | installers; signing checklist; **Checkpoint** | **The Desk app is installable** | FIT (**Checkpoint, Day 39**) |
| **40** | custom title bar, utility process, hardening, offline banner, Playwright test | The offline banner and a sync queue. **S11** | FIT |
| **41** | Agent Console v0: streaming chat against a provided stub | **"Ask Corner Cup":** the customer assistant UI | RESKIN |
| **42** | approval cards, structured results, progress panel; reuse in Desk | Approval before placing an order or a refund; the owner's read-only-SQL assistant. **S6** | FIT |
| **43** | schedule editor, audit log, CSV export, drag-and-drop upload, worker, PWA, extension | Schedules (daily report, timed specials); a price-change audit log; sales CSV export; large supplier-price CSV import; an installable staff PWA. **S12** | FIT |
| **44** | audit Pulse, Desk and Agent Console; fix the top 10 | The platform audit and the architecture decision records | FIT |
| **45** | Vue: flashcards trainer and habit tracker | A **barista recipe trainer** and an **opening and closing checklist** | RESKIN |
| **46** | port the Pulse jobs table with filters and live logs to Vue | The orders table in Vue | FIT |
| **47** | port another view; write the comparison | Order detail in Vue; the React versus Vue comparison | FIT |
| **48** | Capstone I: 70 percent, a vertical slice (**option B is now an AgentDesk-class console**, 48.3) | **The launch slice:** order, pay, fulfil, report. **S4 and S13 required** | FIT |
| **49** | finish features, states, tests, security, accessibility | All empty, loading and error states; the security checklist | FIT |
| **50** | ship, demo, score; rubric 80+ | **R9: launch** | FIT |

## 3. The back-end side-quests (work no day teaches)

The course gives you Backend Kit on Day 14. A real platform needs more on the server. You are strong in Python and FastAPI, so each of these is a **short brief with acceptance tests**, not a lesson. They are optional on the day they appear, except where marked **required**.

| ID | Side-quest | Lands | Required by |
|---|---|---|---|
| **S1** | **Data model and migrations:** Postgres schema for shops, users, roles, menu items, modifiers, orders, order items, payments, loyalty ledger, stock, audit log (SQLAlchemy and Alembic) | Day 14, finished by 25 | **Day 25** |
| **S2** | **Order correctness:** server-side price calculation in cents, idempotency keys, the order state machine, optimistic locking (a `version` column) | Days 14 to 15 | **Day 24** |
| **S3** | **Auth and roles:** password hashing, sessions validated for the BFF, role checks, per-shop scoping; the "A cannot see B" test | Day 24 | **Day 24** |
| **S4** | **Payments (mock):** intent, webhook with signature check and replay protection, refunds | before Day 48 | **Day 48** |
| **S5** | **Loyalty ledger:** points as an append-only ledger, never a mutable counter | before Day 35 | Day 35 |
| **S6** | **Reporting views:** daily sales, top drinks, prep time (feeds the chart, the NL-to-SQL assistant and the CSV export) | before Day 27 | **Day 42** |
| **S7** | Inventory and the "86" list, broadcast live | before Day 26 | optional |
| **S8** | Rate limiting and abuse protection with Redis | Day 25 | optional |
| **S9** | Structured logs, `/health`, `/metrics` | Days 25 and 30 | optional |
| **S10** | Menu search with Postgres full-text search | Day 9 or 26 | optional |
| **S11** | Offline sync for Desk: a queue, reconciliation and a conflict rule | Day 40 | optional |
| **S12** | Notifications: an outbox and a mock email sender | Day 43 | optional |
| **S13** | **Load test:** 50 simulated customers ordering while 3 baristas work the queue; no lost or doubled orders | Day 48 to 50 | **Day 50** |

Days 48 to 50 have about 4.5 hours of unused slot (README), which is where S4 and S13 fit.

## 4. How the Capstone rubric maps onto the platform (README, 100 points, pass at 80)

| Rubric line | Points | How Corner Cup earns it |
|---|---|---|
| works end to end | 20 | order, pay, fulfil, report, in one running stack |
| contract and types | 15 | the generated, typed client from Day 18 |
| UX and accessibility | 15 | the audited console and storefront |
| security and auth | 15 | sessions, roles, the isolation test, CSRF, rate limits |
| tests | 15 | the Vitest, MSW and Playwright suites; the load test |
| streaming correctness | 10 | the live order-status stream |
| delivery | 10 | `docker compose up`, CI, a deployed site, a runbook |

## 5. Problems I found in the syllabus while doing this
1. **A stale file.** `SYLLABUS_04_DAYS_31-41.md` (modified 22:23 on 28 Nov) is older than `SYLLABUS_04_DAYS_31-40.md` (23:06) and describes a different Days 31 to 40. The newer file agrees with the README. I used it. It has been archived (30 Nov 2026) to `_archive/SYLLABUS_04_DAYS_31-41_STALE.md`, so nobody writes a lesson from it.
2. **The README ladder and the day files differ in detail.** The ladder says "B11 RAG Q&A on Day 41" and "B13 Document OCR as the capstone menu", while the Day 41 and Day 48 blocks describe a stub-chat Agent Console and a capstone you choose. I followed the day files and treat B11 to B13 as options inside them.
3. **Day 4 asks for a video with captions.** The learner may not have a clip. Decide on a practice clip, or swap that item.
4. **Backend Kit v0 has not been read.** Days 14 to 18 and 24 assume its `items` and `jobs`. I will check its real shape on Day 14 and adjust Days 14 to 18.
5. **Days 20 and 21** (a folder organiser CLI and a Notes API) are the weakest fit. They are reskinned as supporting tools rather than forced onto the critical path. *Update, 8 Dec 2026:* Day 21 now also carries the BFF's identity pass-through and upstream client (items 21.8 to 21.10), the core of AgentDesk's BFF, so Day 21 is on the critical path after all.
6. **The work target** (added 8 Dec 2026). The learner's real job uses the same stack as AgentDesk's validation console. `AGENTDESK_TARGET_AND_GAPS.md` lists what the bootcamp teaches for it, what was missing, and the 12 items added on Days 21, 22, 26, 28, 31 and 48 so that, by Day 50, an AgentDesk-class console can be built from an empty folder without a coding assistant.

## 6. What I have not done
- I have not read the full block of Days 3 to 50, only each day's title, project tag, lab and deliverable. I will read each block before writing that day, and this table may change.
- The side-quest briefs (S1 to S13) are named but not yet written.
- The design targets in `NORTH_STAR.md` (3 shops, 80 orders an hour, 10,000 customers) are assumptions for you to confirm.
