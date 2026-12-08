# Target: build an AgentDesk-class console yourself

> **Handling note:** this document describes an internal company project (AgentDesk Validation, in the EAIP Platform repository). Keep it out of anything published or shared outside the company.

**Status:** **applied on 8 Dec 2026**, with the learner's approval. The learner chose to **teach both routers in depth**. Every addition in section 5 is now in the day files, the README (counts, budget, card table), the design map, the decision playbook (new **Card 26**) and the platform files. Where each one landed: 21.8 (X4), 21.9 (X5), 21.10 (X6), 22.17 (X3), 26.13 and 26.14 (X1), 26.2 (X2), 28.11 (X9), 28.12 (X10), 31.8 (X8), 31.9 (X7), 48.3 (X11).

## 1. Why this document exists
In the AgentDesk build, code is written by a coding assistant and pasted in under deadline pressure. The AgentDesk mentor plan even describes its steps as "small, complete, copy and paste". That gets a product delivered, but it does not make a developer.

**The bootcamp's end goal:** after Day 50, you can build an AgentDesk-class console (React, TypeScript, TanStack, Tailwind, an Express BFF in TypeScript, Docker) **from an empty folder, without a coding assistant**, and explain every part. It does not have to be the same dashboard, or even similar. It has to be the same skills.

**Sources read on 8 Dec 2026** (all in `EAIP-Platform/docs/references/agentdesk-validation/main/`): `README.md`, `AGENT_DESK_LEARN_AND_BUILD_PLAN.md`, `AGENT_DESK_VALIDATION_BUILD_PLAN.md`, `AGENT_DESK_FOLDER_GUIDE.md`, `AGENT_DESK_MENTOR_PLAN.md`, `AGENT_DESK_DECISIONS_AND_OPEN_POINTS.md`, `AGENT_DESK_VALIDATION_SCREENS.md`, `AGENT_DESK_LKIF_API_REVIEW.md` and `AGENT_DESK_VALIDATION_WIREFRAMES.html`.
**Not read:** the LKIF-MAIN chat (it is in another project, outside what this assistant can search); and `AGENT_DESK_PATTERN_PLAYBOOK.md`, `lessons/`, `plan/` and `d1/`, which the README lists but which are **not in that folder**.

## 2. What AgentDesk is, in one page
- **One website, two apps.** `/onboarding` belongs to another team. **`/validation` is ours**: 14 screens where people decide which AI-cache entries go live and keep the system healthy. The screens are four validation screens (Semantic Cache, Journey Themes, Suggested Questions, Negative Feedback), Mission Control for Super admins, and the Engine Room for Operators.
- **Four roles** (Owner, Steward, Operator, Super admin). The left pane follows the role.
- **Three layers:**

```
   Browser (React page)  --asks-->  BFF (Express, TypeScript)  --asks, passing YOUR token-->  LKIF (Python, unchanged)
   draws the screens                works out who you are,                                    the data and the rules
                                    replaces domain ids with names,          \--asks-->  Supervisor (no login; only after LKIF says Super admin)
                                    caps and caches its calls
```

- **The BFF never verifies the token.** It forwards the caller's own Entra token to LKIF, and LKIF verifies it. The BFF learns the roles from LKIF's `GET /admin/me` and caches them for 30 seconds per person.
- **One container** serves the built UI at `/validation/` and the API at `/api/validation/`, which keeps everything same-origin with no CORS.
- **The stack:**

| Layer | Technology |
|---|---|
| UI | React 19, Vite 8, TypeScript strict (`noUncheckedIndexedAccess`, no `any`), Tailwind v4 (`@theme`, no config file), TanStack Router (file-based), Query, Table v9 and Form; clsx, tailwind-merge, class-variance-authority; oxlint |
| BFF | Node 22, Express 5, TypeScript, zod (settings and response checks), pino (logs), tsx (dev), tsdown (build), `node --test`, Biome |
| Running | Docker (`node:22-bookworm-slim`, non-root, three stages), Docker Compose, packages from Artifactory, the Zscaler certificate in the image |

**The six patterns that build all 14 screens** (from the learn-and-build plan):

| | Pattern | The three pieces |
|---|---|---|
| P1 | Ask who I am | upstream `/me` -> BFF `/session` -> user card and role-based left pane |
| P2 | Count things | upstream summary -> BFF translates ids to names -> statistics strip and bar |
| P3 | List with controls | upstream list -> BFF passes filters on -> filter bar, table, pager (state in the URL) |
| P4 | Open one thing | upstream entry and history -> BFF -> drawer with tabs |
| P5 | Do something, with a reason | dialog -> BFF POST -> upstream decides -> the UI refreshes |
| P6 | Combine several answers | the BFF asks several times at once, under a cap -> one answer -> cards |

## 3. What the bootcamp already teaches (checked against every syllabus item)
I searched all 646 items and labs of the five day files, then read every match, because a keyword hit is not proof of teaching.

| AgentDesk technique | Where the bootcamp teaches it | Verdict |
|---|---|---|
| React components, JSX, props, state, events, reducers, keys | 22.1 to 22.12 (core) | **covered** |
| React rules: derive, don't store; no effects that set state | 22.6, 22.4, 23.x | **covered** |
| React 19 (ref as a prop, `use()`, Actions) | 22.15 (working) | **covered** at working level |
| TanStack Query (keys, cache, mutations, revalidation) | 26.2 (core; TanStack Query is the one taught deeply, decided 30 Nov) | **covered**; polling details to make explicit (X2) |
| URL as state (filters and pages in the query string) | 26.3 (core), Day 26 lab | **covered** |
| TanStack Table (sorting, filtering, paging) | 27.5 (core) | **covered** |
| Tailwind v4 `@theme` tokens, variants, dark mode | 5.7, 27.1 (core) | **covered** |
| `cn()` = clsx + tailwind-merge; cva variants | 27.2 (core) | **covered** |
| Radix primitives (Dialog, sheet), shadcn model, skeleton | 27.3, 27.4 (core) | **covered** |
| Forms with validation | 22.9 React Hook Form with Zod (core) | **covered**, but AgentDesk uses **TanStack Form** (X3) |
| TypeScript: strict, unions, narrowing, generics, Zod | Days 16 to 18 (core) | **covered** |
| Node, npm, Artifactory `.npmrc` | 13.3, Days 19 to 20 | **covered** |
| Express 5: routing, middleware order, error middleware, static files, behind proxies | 19.5, 20.11, 21.4 (core) | **covered** |
| pino structured logging; never log secrets | 19.6 (core) | **covered** |
| `tsx`, `tsdown`, native type stripping; `node:test` with mocking | 19.9, 20.7, 20.8 | **covered** |
| Biome (lint and format) | 13.6 (core) | **covered**; oxlint is not (X10) |
| BFF: same origin, secret hiding, shaping data, SSE passthrough, error mapping | 24.1 (core) | **covered** |
| JWT, OIDC, "trusting proxy-injected identity headers vs verifying tokens" | 24.2 to 24.4 (core); Entra with MSAL 24.12 (working) | **theory covered**; the Day 24 **lab** builds a cookie-session BFF, not AgentDesk's pass-through (X4) |
| Authorisation on every route; ownership checks | 24.7 (core) | **covered** |
| Docker: multi-stage, non-root, health checks, Compose | 25.1 (core), Day 25 lab | **covered**; enterprise build secrets are not (X7) |
| Corporate proxy and extra CA certificates | 20.10 (core) | **covered** |
| Timeouts, retries with backoff, circuit breakers | 30.7 (core) | **covered** on the client; not inside a BFF (X5) |
| Promise.all and allSettled | 14.10 (working) | partly; fan-out under a cap is missing (X5) |
| Testing: Vitest, Testing Library, MSW, Playwright | Day 28 (core) | **covered** |
| Accessibility: focus, dialogs, labels, contrast | 1.13, 4.6, 27.x, Day 28 audit | **covered** |
| An ops console built from an empty folder, no coding assistant | Capstone 48.3, option (B) | **covered**: this *is* the target (X12) |

## 4. What is missing (the honest gaps)
| # | Gap | Why it matters in AgentDesk |
|---|---|---|
| G1 | **TanStack Router** appears in no item. Day 26 teaches React Router v7 | AgentDesk's whole page structure: file-based routes, a generated route tree, `basepath`, typed search params (`validateSearch`), `beforeLoad` guards and redirects |
| G2 | **Identity pass-through in a BFF** (forward the caller's token; dev fallback only outside production; no token gives 401; roles from the upstream "who am I") is in theory (24.4) but in no lab | it is the BFF's first and most important job |
| G3 | **The BFF's upstream toolkit**: a concurrency cap (semaphore), a per-person TTL cache, one retry on 429 or 503 honouring `Retry-After`, fan-out under the cap, mapping upstream errors to one sentence with a trace id | AgentDesk caps itself at 12 calls, because LKIF allows 32 in flight shared by everyone |
| G4 | **Serving a single-page app under a sub-path from one container**: Vite `base`, the router's `basepath`, Express static with a fallback to `index.html`, the front door's path contract, large-header limits | the app lives at `/validation`, beside another team's `/onboarding` |
| G5 | **Enterprise Docker build**: a BuildKit secret that writes `.npmrc` only for `npm ci`, the corporate CA certificate in each stage, a health check on the ping route | the image cannot install a single package without it |
| G6 | **Many screens from a few patterns**: config-driven screens, a pattern catalogue, vertical slices with twin folders (`core/` and `lib/`, `slices/` and `slices/`), an id-to-name translation layer | how 14 screens fit in the time and stay consistent |
| G7 | **Destructive-action UX**: typed confirmation, reason dialogs, role-aware navigation and disabled actions | the Danger Zone and every decision |
| G8 | **TanStack Form** and **oxlint** are not taught | both are in the scaffold |
| G9 | **A BFF's own tests**: a fake upstream HTTP server inside `node:test`, contract tests from captured responses, a route-inventory test | the BFF is tested with no network at all |

## 5. The proposed additions, with their real time cost
Minutes per tier are the syllabus's own (core 9, working 4, aware 1). Slack figures are each day's time plan (`platform/NORTH_STAR_APPENDIX_TIME_AND_CONCURRENCY.md`, section 1). **Every addition fits in its day's slack.**

| # | Day | Tier | Proposed item | Closes | Slack before -> after |
|---|---|---|---|---|---|
| X1 | 26 | core (26.13), plus Decision card 26 (26.14); React Router (26.1) **stays core**: both are taught in depth | **TanStack Router, as deeply as React Router**: file-based routes and the generated route tree; the root layout and `<Outlet/>`; `basepath`; typed search params with `validateSearch`; `beforeLoad` guards and redirects; links and params. Learned on Day 26; built in Day 31's lab | G1 | 29 -> 10 |
| X2 | 26 | (inside 26.2, no new time) | TanStack Query, made explicit: polling with `refetchInterval` and `refetchIntervalInBackground: false`; query keys built from URL search params; `invalidateQueries` after a mutation | polling detail | 10 -> 10 |
| X3 | 22 | working | TanStack Form: fields, validation with Zod, submit state; how it differs from React Hook Form | G8 | 38 -> 34 |
| X4 | 21 | core | **Identity pass-through middleware** in Express: read proxy-injected identity headers; forward the caller's token upstream unchanged; a dev fallback from `.env` only outside production; no token gives 401; roles from an upstream "who am I", cached per person | G2 | 52 -> 43 |
| X5 | 21 | core | **An upstream client for a BFF**: timeouts with `AbortController`; one retry on 429 or 503 honouring `Retry-After`; a semaphore capping concurrent calls; fan-out with `Promise.all` under the cap; a per-person TTL cache; upstream errors mapped to one sentence with a trace id | G3 | 43 -> 34 |
| X6 | 21 | working | Testing a BFF with no network: a fake upstream HTTP server inside `node:test`, contract tests from captured responses, a route-inventory test | G9 | 34 -> 30 |
| X7 | 31 | working | **Ship the console as one hardened image**: three stages (UI build, BFF build, runtime); a BuildKit secret for `.npmrc` during `npm ci` only; the CA certificate in every stage; non-root; a health check on the ping route; Express serving the UI under a sub-path with an `index.html` fallback (Vite `base`, router `basepath`) | G4, G5 | 52 -> 48 |
| X8 | 31 | core | **Many screens from few patterns**: a pattern catalogue (who am I, count, list with controls, open one, act with a reason, combine); config-driven screens; vertical slices with twin folders on both sides; an id-to-name translation layer in the BFF | G6 | 48 -> 39 |
| X9 | 28 | working | Destructive-action UX: typed confirmation, reason dialogs, role-aware navigation and disabled actions, each with a test | G7 | 43 -> 39 |
| X10 | 28 | aware | oxlint: what it is and how it differs from ESLint and Biome | G8 | 39 -> 38 |
| X11 | 48 | (wording of 48.3) | Option (B) named an **AgentDesk-class console**: the six patterns, React 19 + TanStack Router, Query and Table + Tailwind v4, an Express BFF with identity pass-through, one Docker image; the rubric checks each pattern | target | 51 -> 51 |
| X12 | after 21, 24, 26, 27, 31 | (the platform guard) | **Reading drills**: after learning a technique, read the matching AgentDesk or AIA UI file on your own machine (for example the identity middleware, the LKIF client, the route table, `DataTable`) and explain it in your journal. **Read, never copy**; the code stays on your machine | understanding | 15 to 25 min each, from the guard |

**Total added: 63 learning minutes on five days (Days 21, 22, 26, 28 and 31); Day 48 changes wording only.** All of it fits in existing slack. Day 26 is now full (10 minutes of slack, a guard of zero), so the TanStack Router build happens in Day 31's lab, which has room. The Corner Cup platform guards on Days 21, 26, 28 and 31 shrink accordingly (see the appendix).

## 6. Where the six patterns are built in the bootcamp
The bootcamp's own ops console (**Pulse**, Days 22 to 33, also Corner Cup's staff console) already exercises each pattern:

| Pattern | Built on | In Pulse and Corner Cup |
|---|---|---|
| P1 Ask who I am | Day 24 (with X4 on Day 21) | the session, the role-based left pane |
| P2 Count things | Day 27 (chart), Day 31 (X8) | the order-count strip |
| P3 List with controls | Day 26 (URL-state table), Day 27 (TanStack Table) | the orders table with filters |
| P4 Open one thing | Day 27 (Radix sheet) | the order drawer with tabs |
| P5 Act with a reason | Day 26 (mutations, optimistic cancel), Day 28 (X9) | cancel or refund with a reason |
| P6 Combine several answers | Day 21 (X5), Day 30 (resilience) | the owner's overview |

## 7. The test at the end
On Days 48 to 50 the capstone is built **from an empty folder with no coding assistant** (that rule is already in the syllabus). With X11, option (B) asks for exactly the skills AgentDesk uses. If you can do that, you can build AgentDesk, or something better, without anyone's help.

## 8. Decisions
1. **The additions: approved and applied** (8 Dec 2026).
2. **The router: both, in depth.** React Router (26.1) and TanStack Router (26.13) are both core, with Decision card 26 to choose between them; TanStack Router is built hands-on in Day 31's lab.
3. **Reading drills (X12): still open.** They are written into the Charter (rule B10) as optional and local only: read the matching file on your own machine, explain it, never copy it, and never send it anywhere. If company rules do not allow even that, skip them; nothing else depends on them.
