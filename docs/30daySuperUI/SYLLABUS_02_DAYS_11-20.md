# Days 11-20: TypeScript, Node, Database, React Core

Read `SYLLABUS_00_README_DESIGN.md` first for the method, tiers and daily template.

---

## Day 11 - TypeScript fundamentals
**Mon 07 Dec 2026 | 2 h | Phase 3 - TypeScript**

**Time plan:** Learn 73 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 2 min
**Why today:** Types are how a codebase stays understandable when you (or an AI) change it; strict mode from day one prevents the habits that make UI code fragile.
**Needs first:** Days 5-10

**You will be able to:**
- Annotate and infer types correctly
- Narrow unions safely
- Read compiler errors without panic

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 11.1 | C | Why TS: static types, erasure, structural typing; compile-time vs runtime; TS 7.0 (native compiler, Jul 2026) keeps the same language |
| 11.2 | C | Core types: primitives, arrays, tuples, object types; any vs unknown vs never; strictNullChecks |
| 11.3 | C | Inference vs annotation: annotate function boundaries and exports, infer the rest |
| 11.4 | C | interface vs type alias; optional, readonly, index signatures; extending and intersections |
| 11.5 | C | Unions and literal types; unions of literals instead of enums |
| 11.6 | C | Narrowing: typeof, in, instanceof, equality, truthiness, user-defined guards |
| 11.7 | C | Functions: param/return types, optional/default/rest, callback and function types |
| 11.8 | C | Assertions (as) and non-null (!): when they lie to the compiler |
| 11.9 | W | JSON from the network is unknown until validated |
| 11.10 | W | Reading compiler errors top-down; common error codes |
| 11.11 | A | Overloads; satisfies preview |

**Lab:** Type AgentDesk's message model and helpers with strict mode on; eliminate every any.
**Deliverable / done-when:** tsc --noEmit is clean; grep for any returns nothing.

**Self-test (answer without notes):**
1. unknown vs any: why does the difference matter?
2. How does narrowing work after if (typeof x === 'string')?
3. Why is as dangerous?

**Classic mistakes:**
- Silencing errors with any or as
- Annotating everything instead of letting inference work

---

## Day 12 - Types that model real systems: unions, generics, Zod
**Tue 08 Dec 2026 | 2 h | Phase 3 - TypeScript**

**Time plan:** Learn 65 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 10 min
**Why today:** Stream events, API responses and UI message parts are all unions; this day gives you the tools to make impossible states unrepresentable.
**Needs first:** Day 11

**You will be able to:**
- Model events as discriminated unions
- Write and constrain generics
- Validate untrusted data at runtime with Zod

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 12.1 | C | Discriminated unions; exhaustiveness checking with never |
| 12.2 | C | Generics: functions, interfaces, constraints (extends), defaults |
| 12.3 | C | Utility types: Partial, Required, Pick, Omit, Record, Readonly, ReturnType, Parameters, Awaited, NonNullable |
| 12.4 | C | keyof, typeof in type position, indexed access types, mapped types |
| 12.5 | C | as const and literal inference; satisfies |
| 12.6 | C | Zod: schemas, parse vs safeParse, z.infer, discriminatedUnion, error handling; one schema = runtime check + static type |
| 12.7 | C | Typing async: Promise<T>, AsyncGenerator<T> |
| 12.8 | W | Conditional types and infer |
| 12.9 | W | Template literal types; declare module; .d.ts for untyped libraries |
| 12.10 | A | Branded and opaque types |

**Lab:** Model stream events (text-delta, tool-call, error, done) as a union; validate parsed SSE with Zod; exhaustive switch.
**Deliverable / done-when:** Removing one case from the switch becomes a compile error.

**Self-test (answer without notes):**
1. What makes a union 'discriminated'?
2. Why validate with Zod when TypeScript already types it?
3. What does a generic constraint buy you?

**Classic mistakes:**
- Trusting JSON.parse output because the type says so
- Writing types and schemas separately so they drift

---

## Day 13 - TypeScript tooling and converting the project
**Wed 09 Dec 2026 | 2 h | Phase 3 - TypeScript**

**Time plan:** Learn 52 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 23 min
**Why today:** tsconfig and module settings are where most 'it works locally' build failures originate; the monorepo layout starts here.
**Needs first:** Days 11-12

**You will be able to:**
- Configure tsconfig deliberately
- Understand ESM vs CommonJS in Node and TS
- Set up a workspace with a shared package

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 13.1 | C | tsconfig: target, module, moduleResolution (bundler vs nodenext), strict flags, lib, jsx, paths, include/exclude, noEmit, skipLibCheck |
| 13.2 | C | ESM vs CommonJS: type:module, file extensions, package exports |
| 13.3 | C | npm workspaces and a shared types package |
| 13.4 | C | @types packages, library typings, declaration files |
| 13.5 | C | Type-checking in CI: tsc --noEmit vs bundler transpile-only |
| 13.6 | W | Typing the DOM: HTMLInputElement, event types, null handling from querySelector |
| 13.7 | W | Strategy for debugging type errors |
| 13.8 | W | TS 6 to 7 notes: deprecated node10 resolution; use bundler or nodenext |

**Lab:** Convert AgentDesk to strict TypeScript; extract a packages/shared workspace with the message and event types.
**Deliverable / done-when:** Both the app and shared package build; a change in shared surfaces errors in the app.

**Self-test (answer without notes):**
1. bundler vs nodenext: when each?
2. Why does Vite not type-check?
3. What does the exports field control?

**Classic mistakes:**
- Mixing CommonJS and ESM imports blindly
- Disabling strict to make errors go away

---

## Day 14 - Node.js runtime and Express 5
**Thu 10 Dec 2026 | 2 h | Phase 4 - Node, Express, Database**

**Time plan:** Learn 61 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 14 min
**Why today:** You know Python backends; this maps that knowledge onto Node's single-threaded event-loop model and Express middleware.
**Needs first:** Days 8, 10, 13

**You will be able to:**
- Explain Node's execution model
- Build a typed Express 5 API
- Reason about middleware order

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 14.1 | C | Node architecture: V8, event loop phases, libuv, one thread plus a thread pool; what blocks the loop |
| 14.2 | C | Core modules: fs/promises, path, url, http, process (env, argv, signals), events, streams, Buffer |
| 14.3 | C | HTTP in depth: methods, status classes, Content-Type, Cache-Control, Authorization, keep-alive |
| 14.4 | C | Express 5: app, routers, params/query, req/res, JSON body, static files |
| 14.5 | C | Middleware chain, next(), ordering, error middleware; Express 5 forwards rejected promises |
| 14.6 | C | Response design: consistent JSON shapes; 4xx vs 5xx; error envelope |
| 14.7 | W | cors, helmet, compression (and why compression breaks SSE) |
| 14.8 | W | Running TS: tsx for dev, tsdown or tsc for build |
| 14.9 | W | Project layering: routes, services, lib; keep handlers thin |
| 14.10 | A | worker_threads; cluster |

**Lab:** Express server with /api/health and /api/echo, typed handlers, central error middleware.
**Deliverable / done-when:** A thrown error in an async handler returns your JSON error envelope.

**Self-test (answer without notes):**
1. What blocks the Node event loop?
2. Why does middleware order change behaviour?
3. How does this compare to a FastAPI dependency?

**Classic mistakes:**
- CPU-heavy work in a request handler
- Registering error middleware before routes

---

## Day 15 - The BFF: proxying your agent and streaming through
**Fri 11 Dec 2026 | 2 h | Phase 4 - Node, Express, Database**

**Time plan:** Learn 65 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 10 min
**Why today:** The Backend-for-Frontend is what makes the browser, your FastAPI agent and auth fit together safely; it is also the fix for Day 10's CORS wall.
**Needs first:** Days 9, 14

**You will be able to:**
- Explain when and why to use a BFF
- Stream an upstream SSE response through Node
- Map errors from upstream to client

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 15.1 | C | BFF pattern: same-origin, secret hiding, data shaping, aggregation, auth; trade-offs vs calling the agent directly |
| 15.2 | C | Calling upstream from Node: fetch, timeouts, AbortSignal, mapping to 502/503/504, honouring 429 Retry-After |
| 15.3 | C | Streaming passthrough: headers (text/event-stream, Cache-Control: no-cache, Connection, X-Accel-Buffering: no, Content-Encoding: identity); no buffering |
| 15.4 | C | Client disconnect: detect (req close) and abort the upstream request |
| 15.5 | C | Translation layer: upstream events to your UI event protocol as a pure, unit-testable function |
| 15.6 | C | Identity: trusted proxy header (e.g. X-EMAIL) vs verified token; what to forward; dev fallback gated; never trust client-supplied identity |
| 15.7 | C | Dev proxy (Vite) vs production (Express serves static build or ingress routes) |
| 15.8 | W | Request IDs and forwarding trace headers |
| 15.9 | W | Rate limits, body-size limits |
| 15.10 | A | Fail-open vs fail-closed for optional integrations |

**Lab:** POST /api/chat streams your FastAPI agent's answer to the browser; Vite proxies /api; cancel propagates to the agent.
**Deliverable / done-when:** CORS error is gone, tokens still stream live, closing the tab stops the upstream call.

**Self-test (answer without notes):**
1. Why does gzip make streamed tokens arrive in one lump?
2. What do you do when the user closes the tab mid-stream?
3. Why is the BFF safer than the browser holding a token?

**Classic mistakes:**
- Buffering the whole upstream response
- Trusting an identity header from the public internet

---

## Day 16 - PostgreSQL and Drizzle ORM
**Sat 12 Dec 2026 (weekend) | 4 h | Phase 4 - Node, Express, Database**

**Time plan:** Learn 69 min (of 155 available) | Lab 70 min | Self-test and retrieval 15 min | Slack 86 min
**Why today:** Chat history, ownership and every 'my data' feature need a correctly modelled, correctly scoped database.
**Needs first:** Days 13-15

**You will be able to:**
- Model chat data relationally
- Write migrations and typed queries
- Scope every query by owner

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 16.1 | C | Relational modelling: tables, PK/FK, 1:N, constraints, UUID vs serial, timestamps |
| 16.2 | C | SQL: SELECT/JOIN/WHERE/ORDER/LIMIT/GROUP BY, INSERT/UPDATE/DELETE, RETURNING, transactions, upsert (ON CONFLICT) |
| 16.3 | C | Indexes: when and why; EXPLAIN basics; offset vs keyset (cursor) pagination |
| 16.4 | C | JSON/JSONB columns: storing message parts and the trade-offs |
| 16.5 | C | Drizzle: schema in TS, inferred types, select/insert/update/delete, joins, operators, transactions |
| 16.6 | C | Migrations: generate, review SQL, apply, forward-only; seeding; dev vs prod |
| 16.7 | C | Connections: pooling, env config, PGlite for Docker-free local dev, test isolation |
| 16.8 | C | Authorisation in queries: always scope by userId; ownership checks |
| 16.9 | W | Soft vs hard delete; cascades; retention and PII (prompts are sensitive) |
| 16.10 | A | Postgres roles and RLS; replication |

**Lab:** User/Chat/Message schema; save the user message before calling the agent, save the assistant message on finish; history endpoint with keyset pagination; delete chat.
**Deliverable / done-when:** A planted bug (a query missing the userId filter) is caught by your own test.

**Self-test (answer without notes):**
1. Offset vs keyset pagination: why does the second scale?
2. Why store parts as JSONB?
3. Where is authorisation enforced: handler or query?

**Classic mistakes:**
- Forgetting the owner filter and leaking other users' chats
- Editing an applied migration

---

## Day 17 - Making the server production-shaped
**Sun 13 Dec 2026 (weekend) | 4 h | Phase 4 - Node, Express, Database**

**Time plan:** Learn 69 min (of 155 available) | Lab 70 min | Self-test and retrieval 15 min | Slack 86 min
**Why today:** This is the day that turns a demo BFF into something you can defend in a security and reliability review.
**Needs first:** Days 14-16

**You will be able to:**
- Validate and authorise every request
- Log without leaking data
- Add caching and resume primitives

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 17.1 | C | Validation boundary: Zod on every body/params/query; reject unknown fields |
| 17.2 | C | Error strategy: error classes, mapping to HTTP codes, never leak internals, one error shape |
| 17.3 | C | Typed environment loader: fail fast at startup |
| 17.4 | C | Structured logging (pino): levels, request context, redaction; never log prompts, tokens or PII |
| 17.5 | C | AuthN vs AuthZ; JWT anatomy; verify vs decode (jose); claims (oid, exp, aud); header-trust model |
| 17.6 | C | Timeouts and cancellation everywhere; resource cleanup |
| 17.7 | C | Redis with ioredis: keys, TTL, when to cache; in-memory fallback; stream-resume buffer design |
| 17.8 | W | Rate limiting and idempotency keys |
| 17.9 | W | Graceful shutdown: SIGTERM and draining |
| 17.10 | W | OWASP Top 10 mapped to this app (broken access control, injection, SSRF, secrets, XSS) |
| 17.11 | A | OpenTelemetry concepts: traces, spans, propagation |

**Lab:** Auth middleware, ownership guard on every chat route, Zod validation, pino logger with redaction, typed env, resume cursor stub.
**Deliverable / done-when:** A test proves user A cannot read, stream or delete user B's chat.

**Self-test (answer without notes):**
1. Decoding vs verifying a JWT: what is the risk of only decoding?
2. Why fail fast on bad config?
3. What must never appear in logs here?

**Classic mistakes:**
- Logging request bodies
- Checking auth in the handler but not in the stream-resume route

---

## Day 18 - Server testing and Docker
**Mon 14 Dec 2026 | 2 h | Phase 4 - Node, Express, Database**

**Time plan:** Learn 61 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 14 min
**Why today:** Tests are the safety net that lets you (or an AI) change streaming code without fear; a container is how it ships.
**Needs first:** Days 14-17

**You will be able to:**
- Test routes and streams
- Build a minimal container
- Compose app + database + cache

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 18.1 | C | Test pyramid; what to mock (the agent) and what not to (your DB) |
| 18.2 | C | Vitest: describe/it/expect, mocks and spies, fake timers, setup/teardown |
| 18.3 | C | HTTP integration tests with Supertest or fetch against an ephemeral port |
| 18.4 | C | Testing streams: feed chunked bytes, assert events; a fake upstream SSE server |
| 18.5 | C | Test data: PGlite/ephemeral DB, rollback per test, factories |
| 18.6 | C | Docker: image vs container, Dockerfile, multi-stage builds, layer caching, non-root user, .dockerignore, healthcheck |
| 18.7 | C | docker compose: app + Postgres + Redis, volumes, networks |
| 18.8 | W | CI pipeline shape: lint, typecheck, test, build, image |
| 18.9 | A | Kubernetes concepts: Deployment, Service, Ingress, ConfigMap, probes |

**Lab:** Tests for the chat route including a streamed response; Dockerfile; compose file.
**Deliverable / done-when:** docker compose up brings the whole backend up; npm test is green. Checkpoint 2.

**Self-test (answer without notes):**
1. Why not mock your own database in integration tests?
2. What does a multi-stage build save?
3. How would you test a split SSE chunk?

**Classic mistakes:**
- Tests that assert implementation details
- Running containers as root

---

## Day 19 - React mental model
**Tue 15 Dec 2026 | 2 h | Phase 5 - React and the UI System**

**Time plan:** Learn 61 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 14 min
**Why today:** React is a way of thinking (UI as a function of state); getting the model right prevents most bugs later.
**Needs first:** Days 6, 11-13

**You will be able to:**
- Explain rendering and re-rendering
- Slice a UI into components
- Use JSX, props and keys correctly

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 19.1 | C | Why React: declarative UI; UI = f(state); component tree; reconciliation at concept level |
| 19.2 | C | Setup: Vite react-ts; StrictMode double-render in dev; React 19.2 is current (verified Nov 2026); your colleagues' app uses 18 |
| 19.3 | C | JSX: expressions, className/htmlFor, fragments, conditional rendering, lists with map and key |
| 19.4 | C | Components and props: typing props, children, composition over inheritance |
| 19.5 | C | Rendering rules: pure render, no side effects in render, what triggers a re-render, why index keys bite |
| 19.6 | C | Data flows down, events flow up; where to draw component boundaries |
| 19.7 | W | Typed event handlers and ReactNode |
| 19.8 | W | React DevTools: tree, props, profiler |
| 19.9 | W | React 19 changes: ref as a prop, use(); forwardRef becoming legacy |
| 19.10 | A | Server Components and Next.js (out of scope here, and why) |

**Lab:** Split AgentDesk into App, Sidebar, MessageList, Message, Composer.
**Deliverable / done-when:** App renders from a messages array; no document.querySelector left.

**Self-test (answer without notes):**
1. What can cause a component to re-render?
2. Why is key={index} a bug for reorderable lists?
3. What does 'pure render' mean?

**Classic mistakes:**
- Mutating props or state
- Side effects (fetch, timers) directly in render

---

## Day 20 - State, events and forms in React
**Wed 16 Dec 2026 | 2 h | Phase 5 - React and the UI System**

**Time plan:** Learn 61 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 14 min
**Why today:** All interactivity is state; the immutable-update habits from Day 6 pay off here.
**Needs first:** Days 6, 19

**You will be able to:**
- Manage state with useState and useReducer
- Build controlled forms
- Implement optimistic updates

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 20.1 | C | useState: initial value, functional updates, batching, the stale-value trap |
| 20.2 | C | Immutable updates for objects and arrays in state |
| 20.3 | C | Events in React: handlers, e.target, onChange/onSubmit, preventDefault |
| 20.4 | C | Controlled vs uncontrolled inputs; form validation UX |
| 20.5 | C | Lifting state up; single source of truth; derived state (compute it, do not store it) |
| 20.6 | C | useReducer with discriminated-union actions (TypeScript payoff) |
| 20.7 | C | Optimistic UI: show the user message at once, roll back on failure |
| 20.8 | W | State colocation; useId |
| 20.9 | A | useTransition, useDeferredValue, useOptimistic and useActionState (React 19) |

**Lab:** Composer and list driven by a messages reducer; optimistic send with a simulated failure and rollback.
**Deliverable / done-when:** Illegal states (two messages streaming at once) cannot be dispatched.

**Self-test (answer without notes):**
1. When is useReducer better than useState?
2. Why is derived state an anti-pattern?
3. What does the functional form setX(prev => ...) fix?

**Classic mistakes:**
- Storing a value you can compute from existing state
- Mutating an array in state

---
