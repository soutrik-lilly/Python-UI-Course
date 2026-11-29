# North star - the Corner Cup Platform

**What we are building, in one sentence:** a complete online coffee shop for a small multi-location business: customers order and track drinks, baristas run a live queue, managers run the back office, the owner asks an AI assistant about the business, and the whole thing runs as one deployable system that many people use at the same time.

**Why this document exists:** every lesson, assignment and exercise in the 50-day course is a step towards this. Nothing is a throwaway toy. When a day's lab is finished, the platform can do something it could not do the day before.

*Status: a proposal for the learner to approve. Numbers marked "design target" are assumptions to confirm.*

## 1. Who uses it (the people the platform serves)

| Person | Who they are in the story | What they need |
|---|---|---|
| **Guest** | someone browsing | the menu, opening hours, the recipe stories; no sign-up |
| **Customer** | **Meera** | an account, a fast order, live tracking, favourites, loyalty points, order history, a way to complain |
| **Barista** | **Dev** | a live queue of orders, one tap to change status, an "out of stock" switch, no surprises when two people grab the same order |
| **Manager** | shift lead | edit the menu and prices, schedule specials, see today's sales, approve refunds, export reports |
| **Owner** | **Priya** | users and roles, all locations, analytics, an assistant that answers questions, an audit trail of who changed what |
| **Keyboard and screen-reader user** | **Rahul** | every screen fully usable without a mouse, with visible focus and real contrast |

Design target: **3 shops**, about **80 orders an hour per shop at the morning peak**, **10,000 registered customers**, **a few hundred live order-tracking connections at once**. These are deliberately small enough to run on one machine and large enough to force real design decisions.

## 2. The journeys it must support end to end

1. **Order:** browse the menu, customise a drink (size, milk, extras), add to cart, pay (a mock provider), get a pickup code, watch the order move *queued, brewing, ready*, collect it, earn points.
2. **Fulfil:** an order appears on the barista's board with a sound; a barista claims it (two people cannot claim the same one); status changes stream live to the customer; an item runs out and disappears from the menu for everyone at once.
3. **Run the shop:** the manager changes a price (with an audit entry), schedules a daily special, approves a refund, exports yesterday's sales.
4. **Ask the business:** the owner types "which drink dropped this week?" and an assistant writes a read-only query, asks for approval, runs it and shows a chart. A customer asks "is the oat latte nut-free?" and gets an answer with a citation to the menu.
5. **Recover:** the network drops at the counter and the staff desktop app keeps working, then syncs. A bug ships and a feature flag turns the feature off without a deploy.

## 3. The capabilities (what has to exist)

| # | Capability | What it contains |
|---|---|---|
| C1 | **Catalogue** | items, categories, modifiers, allergens, images, availability, prices (stored in **integer cents**, never floats) |
| C2 | **Ordering** | cart, server-side price calculation, tax and tips, pickup slots, **idempotent order creation** (a double tap creates one order) |
| C3 | **Payments** | a mock provider, webhooks with signature checks, refunds; **no card data ever stored** |
| C4 | **Order lifecycle and realtime** | a state machine (`queued, accepted, brewing, ready, collected, cancelled, failed`), live updates by server-sent events and WebSockets, an event log, **optimistic locking** so two claims cannot both win |
| C5 | **Identity and access** | sign-up, sign-in, cookie sessions through a back-end-for-front-end, roles, **per-user and per-shop isolation**, CSRF protection, rate limiting |
| C6 | **Customer account** | profile, favourites, order history, loyalty ledger (append-only), notification preferences, delete-my-data |
| C7 | **Staff operations** | the order board, the out-of-stock list, shift notes, quick order entry at the counter |
| C8 | **Back office** | menu management, stock, suppliers, schedules, reports, CSV import and export, **audit log** |
| C9 | **Support** | a ticket console for complaints, wrong orders and refund requests |
| C10 | **Notifications** | in-app, desktop (native), email (mock), later web push |
| C11 | **Public website and growth** | server-rendered marketing site, recipe blog with structured data, SEO, locales, contact form, newsletter |
| C12 | **AI assistants** | streaming chat with tools and **approval cards**, retrieval over recipes and FAQs with citations, natural language to read-only SQL, invoice OCR validation, an automation runner |
| C13 | **Platform and delivery** | one `docker compose up` (API, BFF, Postgres, Redis, nginx), CI, error capture, Web Vitals, feature flags, health checks, backups |
| C14 | **Quality** | the test pyramid, accessibility audits, performance budgets, a security checklist |

## 4. The shape of the system

```
   CLIENTS                                            SERVER SIDE
   +--------------------------+
   | Storefront (static, then |--+
   | Next.js: Atlas)          |  |
   | Customer app (React)     |  |       +-------+      +-----------+      +-----------------+
   | Staff console (Pulse)    |--+-----> | nginx |----> |    BFF    |----> |    Core API     |
   | Staff Desk (Electron)    |  |       +-------+      | (Express) |      |    (FastAPI)    |
   | Vue ports (2nd framework)|  |                      | sessions, |      | menu, orders,   |
   | Agent Console (chat)     |--+                      | CSRF, SSE |      | payments, jobs, |
   +--------------------------+                         +-----------+      | loyalty, reports|
                                                                           +--------+--------+
        events flow back to every client by SSE / WebSocket                         |
                                                                +-------------------+---------+
                                                                |                             |
                                                          +-----+-----+                 +-----+-----+
                                                          | Postgres  |                 |   Redis   |
                                                          | (truth)   |                 | pub/sub,  |
                                                          +-----------+                 | rate limit|
                                                                                        +-----------+
   Workers: scheduled jobs (daily report, specials), CSV import, invoice OCR
   AI service: chat stream, tools (menu search, draft order, read-only SQL), approvals
```

*How the course's names map onto it:* **SiteKit** is the first storefront; **Backend Kit** is the Core API (its `items` become menu items and its `jobs` and job events become orders and order events: **to be verified when Day 14 provides Backend Kit v0**); **Pulse** is the staff and back-office console; **Atlas** is the public website; **Desk** is the staff desktop app; **Agent Console** is the assistant; **Portfolio** is the audit; the **Vue** days port two views; the **Capstone** launches the whole thing.

## 5. Qualities the platform must have (what "full scale" means)

| Quality | The concrete requirement |
|---|---|
| **Many users at once** | a test shows 50 simulated customers ordering while 3 baristas work the queue, with no lost or doubled orders |
| **Correctness under concurrency** | two baristas claiming one order: exactly one wins. Pressing Pay twice: one payment. Retrying a request: same result |
| **Security** | user A can never read user B's orders (a test proves it); sessions in httpOnly cookies; CSRF protection; rate limits; no secrets in the repository |
| **Accessibility** | every screen works by keyboard and passes an automated audit plus a manual one |
| **Performance** | a performance budget per page; the storefront meets an LCP target on a mid-range phone (design target: 2.5 s) |
| **Reliability** | health checks, retries with backoff and a circuit breaker, a feature flag with a kill switch, a one-page runbook |
| **Observability** | structured logs, captured client errors with release and source maps, Web Vitals reporting |
| **Maintainability** | typed contracts generated from the API, tests in CI, small commits, architecture decision records |

## 6. Releases (the roadmap, aligned with the course's own checkpoints)

| Release | Days | What exists at the end | Course checkpoint |
|---|---|---|---|
| **R0 Static storefront** | 1-3 | four linked pages, styled, responsive, dark mode, in Git | SiteKit v0.1 |
| **R1 Interactive storefront, live** | 4-13 | polished UI, cart logic, order board prototype, shipped to a public URL | **Day 13: SiteKit live** |
| **R2 Connected and typed** | 14-18 | the storefront talks to an API; live order status; typed contracts | |
| **R3 Secure and deployable** | 19-25 | a supervisor, the BFF with sessions, per-user isolation, one-command stack | **Day 24: BFF with auth** |
| **R4 Staff and back office** | 22-33 | the React console: orders, detail routes, table, charts, tests, reliability, support console, motion | **Day 28: Pulse v1; Day 31: support console shipped** |
| **R5 Public website** | 34-36 | server-rendered site with blog, SEO, locales, a customer dashboard | |
| **R6 Staff desktop** | 37-40 | the Desk app: tray, quick order entry, sidecar, installer, offline banner | **Day 39: Desk installable** |
| **R7 Assistants and automation** | 41-44 | customer assistant, owner assistant, schedules, audit log, platform audit | |
| **R8 Second framework** | 45-47 | the orders view and a trainer app ported to Vue | |
| **R9 Launch** | 48-50 | the vertical slice shipped, demoed and scored | **Day 50: rubric 80+** |

## 7. What is deliberately out of scope
Real card payments (a mock provider only), real email and SMS delivery, native mobile apps, delivery logistics, and multi-currency. Each can be added later without changing the design.

## 8. The gap the syllabus does not fill (the back-end work)
The course is a front-end course: Backend Kit is provided on Day 14. A platform like this also needs back-end work that no day teaches. You are a strong Python and FastAPI engineer, so these are **short side-quests, written as a brief with acceptance tests, not full lessons**. See `PROJECT_SPINE.md`, section 3, for where each one lands. Each is optional on the day it appears, and some become required before the Capstone.

## 9. How we keep the north star alive (the working agreement)
1. **Every day ends with a "Corner Cup increment":** one paragraph, "the platform can now ...", appended to `PLATFORM_LEDGER.md`.
2. **Every day's assignment is a step on the product**, never a separate toy. If a lab genuinely cannot fit (a CLI, for instance), it is reskinned to a supporting tool, and the mapping table says so.
3. **Before writing a day, read this file and the ledger**, so the day starts from what really exists.
4. **At each release, review the north star:** is the design still right, and what did we learn?
5. **Changes to this document are explicit:** a dated note at the bottom, never a silent edit.
