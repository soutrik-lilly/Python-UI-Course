# Days 11-20: Realtime, TypeScript, Node

Read `SYLLABUS_00_README_DESIGN.md` first (decisions, budget, coverage, rubric). Lesson rules: `TEACHING_CHARTER.md`. Decision cards: `DECISION_PLAYBOOK.md`.

---

## Day 11 - JavaScript in depth: prototypes, classes, built-ins, memory
**Tue 08 Dec 2026 | 3 h | Phase 2 - JavaScript, browser, tooling and realtime | Project: P1 SiteKit**

**Time plan:** Learn 85 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 25 min
**Why today:** Days 7-8 gave you the daily-use language; this fills in how objects really work, so frameworks and libraries stop feeling magical.
**Needs first:** Days 7-8

**You will be able to:**
- Explain the prototype chain
- Use classes, descriptors and built-ins with confidence
- Reason about memory and code quality

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 11.1 | C | Prototypes: prototype inheritance, the prototype chain, F.prototype, native prototypes, Object.create and prototype methods |
| 11.2 | C | Classes in depth: static properties and methods, private and protected members, extending built-ins (Array, Error), instanceof |
| 11.3 | C | Property flags and descriptors; accessors (getters and setters); Object.defineProperty, freezing and sealing |
| 11.4 | C | Methods of primitives and the built-ins: Number (toFixed, parsing, precision), string methods, Date, JSON (reviver, toJSON) |
| 11.5 | C | Memory: garbage collection, reachability, and common leaks |
| 11.6 | C | globalThis and the global object; function objects; call, apply, bind and decorators; scheduling with setTimeout and setInterval |
| 11.7 | C | Object methods and constructors with new; Symbols; Map, Set, WeakMap and WeakSet and when each fits; keys, values and entries |
| 11.8 | C | Async completeness: promisify (callbacks to promises), the Promise API, and dynamic imports with import() |
| 11.9 | C | Code quality: coding style, writing useful comments, polyfills and transpilers (what and why), debugging in DevTools |
| 11.10 | W | alert/prompt/confirm and strict mode; recursion basics; BigInt and Proxy awareness |

**Lab:** Build a small class library (an event emitter, a LRU cache, a validated model with descriptors) with tests, then trace one object's prototype chain in DevTools.
**Deliverable / done-when:** All tests pass; you can draw the prototype chain of an instance of a class that extends Array.

**Self-test (closed book):**
1. What does Object.create(null) give you?
2. Why can a closure keep memory alive?
3. What is the difference between a getter and a data property in a descriptor?

**Classic mistakes:**
- Extending built-ins without calling super
- Leaking listeners and timers

---

## Day 12 - JavaScript deep dive: the remaining language pages
**Wed 09 Dec 2026 | 3 h | Phase 2 - JavaScript, browser, tooling and realtime | Project: P1 SiteKit**

**Time plan:** Learn 49 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 61 min
**Why today:** Days 7, 8, 11 covered the daily-use language; this day closes the pages of the official JavaScript path that would otherwise stay as one-line mentions.
**Needs first:** Days 7-9, 10, 11

**You will be able to:**
- Explain the remaining language mechanisms in your own words
- Decide when each is the right tool
- Read the specification-level documentation without fear

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 12.1 | C | JavaScript: Strict mode ('use strict') and why modules are strict by default - read the official page, build one small example, and write its Apply card [docs: first-steps/03-strict-mode] |
| 12.2 | C | JavaScript: Symbols and well-known symbols - read the official page, build one small example, and write its Apply card [docs: object-basics/08-symbol] |
| 12.3 | C | JavaScript: Recursion and the call stack - read the official page, build one small example, and write its Apply card [docs: advanced-functions/01-recursion] |
| 12.4 | C | JavaScript: Proxy and Reflect - read the official page, build one small example, and write its Apply card [docs: js-misc/01-proxy] |
| 12.5 | C | JavaScript: BigInt for integers beyond 2^53 - read the official page, build one small example, and write its Apply card [docs: js-misc/05-bigint] |
| 12.6 | W | Retrieval: redo the closure, immutability and async exercises from memory |

**Lab:** Write a one-page decision journal for the pages above (where used, why, pros and cons, when NOT) and rebuild one earlier tool using at least two of them.
**Deliverable / done-when:** Five Apply cards written in your own words and one rebuilt tool with tests.

**Self-test (closed book):**
1. Which of today's pages changes how you would write a class or module?
2. When would you reach for each?
3. Which one will you probably never need, and why?

**Classic mistakes:**
- Memorising syntax without the 'when NOT'
- Skipping the retrieval exercise

---

## Day 13 - Tooling: Node, npm, Vite, linting, debugging, shipping a static site
**Thu 10 Dec 2026 | 3 h | Phase 2 - JavaScript, browser, tooling and realtime | Project: P1 SiteKit**

**Time plan:** Learn 85 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 25 min
**Why today:** The toolchain is the gateway to everything modern; this day also gets your first project on the public internet.
**Needs first:** Days 1-9

**You will be able to:**
- Set up and run a Vite project
- Manage dependencies safely
- Deploy a static site

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 13.1 | C | Node via a version manager; Node 26 is the current LTS (verified Nov 2026), Node 20 is end-of-life |
| 13.2 | C | npm: package.json, dependencies vs devDependencies, semver, lockfile, scripts, npx |
| 13.3 | C | Your company registry: install through Lilly Artifactory (.npmrc); never public npm for company work |
| 13.4 | C | Supply-chain hygiene: pin, audit, distrust postinstall scripts |
| 13.5 | C | Vite: dev server and HMR, build, env vars (VITE_ prefix means public), preview, proxy |
| 13.6 | C | Lint and format (Biome or ESLint + Prettier); pre-commit hooks |
| 13.7 | C | Debugging: DevTools breakpoints, source maps, network throttling |
| 13.8 | C | Shipping static sites: build output, hosts (GitHub Pages, Netlify, Vercel, S3 + CDN), cache headers, HTTPS. Use personal, non-company content only |
| 13.9 | W | Environment config and secrets; .env files |
| 13.10 | W | Shell fluency for developers: pipes, grep, jq, curl scripting, environment variables, make or just |
| 13.11 | W | VS Code debugging: launch configs, attach to Node, breakpoints in TypeScript |
| 13.12 | A | Workspaces and monorepos (introduction) |

**Lab:** Move SiteKit onto Vite and deploy it to a static host (personal project, no company data).
**Deliverable / done-when:** SiteKit v1.0 live at a public URL. Checkpoint 1.

**Self-test (closed book):**
1. Why can anything prefixed VITE_ be read by any visitor?
2. What does a lockfile guarantee?
3. What does a CDN change about a deployment?

**Classic mistakes:**
- Committing .env
- Deploying company content to a public host

---

## Day 14 - Async JavaScript, fetch, REST, CORS - and your FastAPI Backend Kit
**Fri 11 Dec 2026 | 3 h | Phase 2 - JavaScript, browser, tooling and realtime | Project: Backend Kit**

**Time plan:** Learn 90 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 20 min
**Why today:** Every real UI is a network client. This day also creates the one FastAPI service every later project reuses, so the backend stays constant while the front ends change.
**Needs first:** Days 1, 7-13

**You will be able to:**
- Predict async execution order
- Call an API with proper error handling and cancellation
- Explain and fix a CORS error from both sides

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 14.1 | C | The event loop traced: call stack, task queue, microtask queue |
| 14.2 | C | Promises, then/catch/finally, chaining, unhandled rejections |
| 14.3 | C | async/await; try/catch; sequential vs parallel; the await-in-forEach trap |
| 14.4 | C | fetch: methods, headers, JSON, response.ok vs network failure, credentials |
| 14.5 | C | REST conventions: status codes, idempotency, pagination, error envelopes |
| 14.6 | C | CORS in depth: preflight, who sets which header, credentials; fix it in FastAPI (CORSMiddleware) and understand the proxy alternative |
| 14.7 | C | Cancellation and timeouts: AbortController, AbortSignal.timeout |
| 14.8 | C | UI async states: idle/loading/success/error; stale-response races; preventing double submit |
| 14.9 | C | Backend Kit v0 (a ready-made FastAPI fixture I provide; you read and run it, no Python teaching): /health, /items CRUD, /jobs start+status, /auth/login stub, CORS, auto-generated OpenAPI |
| 14.10 | W | Promise.all/allSettled/race/any (like asyncio.gather) |
| 14.11 | W | Retry with backoff; polling a job until done |
| 14.12 | A | WebSockets vs SSE vs long polling (tomorrow) |

**Lab:** Run the provided Backend Kit v0; build a vanilla-JS client with loading, error and cancel; trigger a CORS error on purpose and fix the one CORS setting on the server.
**Deliverable / done-when:** Client creates and lists items; pulling the network cable gives a clear error; CORS fixed correctly.

**Self-test (closed book):**
1. Order of: sync log, setTimeout 0, Promise.then?
2. What does fetch resolve with on a 500?
3. Who sends CORS headers, the browser or the server?

**Classic mistakes:**
- Assuming fetch rejects on HTTP errors
- Fixing CORS by disabling it instead of configuring it

---

## Day 15 - Streaming and realtime: generators, Streams, SSE, WebSockets
**Sat 12 Dec 2026 (weekend) | 5 h | Phase 2 - JavaScript, browser, tooling and realtime | Project: Backend Kit**

**Time plan:** Learn 109 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 56 min
**Why today:** Agent UIs, dashboards, notifications and log viewers are all realtime; this day gives you both server-push mechanisms and the parsing skill under them.
**Needs first:** Days 7-14

**You will be able to:**
- Write an SSE parser as an async generator
- Choose between SSE and WebSocket correctly
- Stream live updates from FastAPI to the browser

**Decision cards today:** Card 10: SSE vs WebSocket vs polling

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 15.1 | C | Why stream: time-to-first-token UX; chunked transfer |
| 15.2 | C | SSE wire format: data lines, blank-line delimiter, event/id/retry, comments, [DONE] convention |
| 15.3 | C | Iterators and generators; async generators and for await...of |
| 15.4 | C | Web Streams: ReadableStream, getReader loop, locking, TransformStream, backpressure at concept level |
| 15.5 | C | Bytes vs text: TextDecoder with {stream:true}; UTF-8 characters split across chunks |
| 15.6 | C | Buffer accumulation: a chunk is not a message; split on newline, keep the tail |
| 15.7 | C | WebSocket API: connect, message, close codes, heartbeat, reconnect with backoff, authentication |
| 15.8 | C | SSE vs WebSocket decision: direction, proxies, reconnect, binary, effort |
| 15.9 | C | FastAPI side (provided in Backend Kit): StreamingResponse for SSE and a WebSocket endpoint with a broadcast manager; you read it to learn what the front end must expect |
| 15.10 | C | Cancellation and disconnect handling on both ends |
| 15.11 | D | Decision card 10: SSE vs WebSocket vs polling (full card in DECISION_PLAYBOOK.md) |
| 15.12 | W | EventSource vs fetch streaming (why POST chat uses fetch) |
| 15.13 | W | Resume with a cursor / Last-Event-ID |
| 15.14 | A | Proxy buffering and compression gotchas; Web Push; WebRTC |

**Lab:** Use Backend Kit's /jobs/{id}/events (SSE) and /ws endpoints; render a live log stream in a plain page; write parser tests for split chunks.
**Deliverable / done-when:** Tests pass for: event split over 3 chunks, UTF-8 split, CRLF, malformed JSON, [DONE]. Live logs update in the browser.

**Self-test (closed book):**
1. Why can a chunk contain half an event?
2. SSE or WebSocket for a log viewer, and why?
3. What does {stream:true} protect against?

**Classic mistakes:**
- Assuming one chunk equals one message
- No reconnect or backoff on a WebSocket

---

## Day 16 - TypeScript I: the type system you will use every day
**Sun 13 Dec 2026 (weekend) | 5 h | Phase 3 - TypeScript and typed contracts | Project: Backend Kit**

**Time plan:** Learn 81 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 84 min
**Why today:** Types are how large UIs (and AI-assisted code) stay understandable when they change.
**Needs first:** Days 7-15

**You will be able to:**
- Annotate and infer types correctly
- Narrow unions safely
- Read compiler errors calmly

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 16.1 | C | Why TypeScript: static types, erasure, structural typing; TS 7.0 (native compiler, Jul 2026) keeps the same language |
| 16.2 | C | Core types: primitives, arrays, tuples, object types; any vs unknown vs never; strictNullChecks |
| 16.3 | C | Inference vs annotation: annotate boundaries and exports, infer the rest |
| 16.4 | C | interface vs type; optional, readonly, index signatures; extending and intersections |
| 16.5 | C | Unions and literal types (instead of enums) |
| 16.6 | C | Narrowing: typeof, in, instanceof, equality, truthiness, user-defined guards |
| 16.7 | C | Function types: params, returns, optional/default/rest, callbacks |
| 16.8 | C | Assertions (as) and non-null (!): when they lie |
| 16.9 | W | JSON from the network is unknown until validated |
| 16.10 | W | Reading compiler errors top-down |
| 16.11 | A | Overloads; satisfies preview |

**Lab:** Convert your inventory module and SiteKit scripts to strict TypeScript with zero any.
**Deliverable / done-when:** tsc --noEmit is clean; grep for 'any' returns nothing.

**Self-test (closed book):**
1. unknown vs any?
2. How does narrowing work after typeof x === 'string'?
3. Why is 'as' dangerous?

**Classic mistakes:**
- Silencing errors with any or as
- Annotating everything instead of letting inference work

---

## Day 17 - TypeScript II: modelling real systems
**Mon 14 Dec 2026 | 3 h | Phase 3 - TypeScript and typed contracts | Project: Backend Kit**

**Time plan:** Learn 81 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 29 min
**Why today:** Events, API responses and UI states are unions; this is how you make impossible states unrepresentable.
**Needs first:** Day 16

**You will be able to:**
- Model events as discriminated unions
- Write and constrain generics
- Validate untrusted data with Zod

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 17.1 | C | Discriminated unions; exhaustiveness checking with never |
| 17.2 | C | Generics: functions, interfaces, constraints, defaults |
| 17.3 | C | Utility types: Partial, Required, Pick, Omit, Record, Readonly, ReturnType, Parameters, Awaited |
| 17.4 | C | keyof, typeof in type position, indexed access and mapped types |
| 17.5 | C | as const, literal inference, satisfies |
| 17.6 | C | Zod: schemas, parse vs safeParse, z.infer, discriminatedUnion; one schema gives runtime check and static type |
| 17.7 | C | Typing async code: Promise<T>, AsyncGenerator<T>, typed event emitters |
| 17.8 | C | Classes in TypeScript: modifiers (public, private, protected, readonly), abstract classes, implements, parameter properties |
| 17.9 | W | Conditional types and infer |
| 17.10 | W | Template literal types; declare module; .d.ts for untyped libraries |
| 17.11 | A | Branded and opaque types |

**Lab:** Model Backend Kit's job events (queued, running, log, done, failed) as a union; validate every parsed SSE event with Zod; exhaustive switch.
**Deliverable / done-when:** Removing one case from the switch becomes a compile error.

**Self-test (closed book):**
1. What makes a union 'discriminated'?
2. Why validate with Zod when TypeScript already has types?
3. What does a generic constraint buy you?

**Classic mistakes:**
- Trusting JSON.parse because the type says so
- Writing types and schemas separately so they drift

---

## Day 18 - TypeScript III: tooling, monorepos and typed clients generated from FastAPI
**Tue 15 Dec 2026 | 3 h | Phase 3 - TypeScript and typed contracts | Project: Backend Kit**

**Time plan:** Learn 108 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 2 min
**Why today:** FastAPI publishes an OpenAPI schema; generating your TypeScript types from it makes backend changes break the frontend at compile time, which is the best safety net a solo full-stack developer has.
**Needs first:** Days 14, 16-17

**You will be able to:**
- Configure tsconfig deliberately
- Generate a typed client from FastAPI's OpenAPI
- Set up an npm workspace

**Decision cards today:** Card 9: REST vs GraphQL vs tRPC vs a generated OpenAPI client

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 18.1 | C | tsconfig: target, module, moduleResolution (bundler vs nodenext), strict flags, paths, noEmit, skipLibCheck |
| 18.2 | C | ESM vs CommonJS in Node and TypeScript; package exports |
| 18.3 | C | Generate TypeScript types and a client from FastAPI /openapi.json (openapi-typescript or Orval); regenerate in CI |
| 18.4 | C | Contract discipline: Pydantic models on the server, generated types on the client, Zod at the trust boundary |
| 18.5 | C | npm workspaces and a shared package |
| 18.6 | C | Type-checking in CI vs transpile-only bundlers |
| 18.7 | C | Creating types from types in depth: conditional types and infer, template literal types, mapped type modifiers |
| 18.8 | C | More on functions: overloads, generic functions, rest and spread parameters, this typing |
| 18.9 | C | Modules and declaration files in depth: .d.ts authoring, augmenting modules, global declarations; understanding and reading compiler errors |
| 18.10 | D | Decision card 9: REST vs GraphQL vs tRPC vs a generated OpenAPI client (full card in DECISION_PLAYBOOK.md) |
| 18.11 | W | Typing the DOM and events; null from querySelector |
| 18.12 | W | TypeScript 6 to 7 notes: node10 resolution deprecated; use bundler or nodenext |
| 18.13 | W | Monorepo tooling at concept level: Turborepo and Nx, task caching, affected builds |
| 18.14 | W | Versioning and publishing internal packages: semver, changesets |
| 18.15 | A | tRPC and GraphQL as alternatives |

**Lab:** Create a workspace with client and packages/api; generate types from Backend Kit; rename a field on the server and watch the client fail to compile.
**Deliverable / done-when:** A backend change surfaces as a TypeScript error in the client, without running anything.

**Self-test (closed book):**
1. Why generate types rather than write them?
2. bundler vs nodenext?
3. Where do you still need runtime validation, and why?

**Classic mistakes:**
- Hand-copying API types
- Disabling strict to make errors go away

---

## Day 19 - Node.js runtime and server-side JavaScript - including supervising a child process
**Wed 16 Dec 2026 | 3 h | Phase 4 - Node, security and deployment | Project: Desk**

**Time plan:** Learn 73 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 37 min
**Why today:** Node is the engine inside Electron, Next.js and every BFF. Supervising a Python sidecar from Node is the single most reusable skill for desktop apps.
**Needs first:** Days 7-15, 18

**You will be able to:**
- Explain Node's execution model
- Build an Express 5 service
- Spawn, supervise and gracefully stop a child process

**Decision cards today:** Card 7: Node.js vs Express vs Fastify vs Hono vs NestJS

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 19.1 | C | Node architecture: V8, event loop phases, libuv, thread pool; what blocks the loop |
| 19.2 | C | Core modules: fs/promises, path, os, url, process (env, argv, signals), events, streams, Buffer |
| 19.3 | C | child_process: spawn vs exec vs fork; stdio; exit codes; signals; killing process trees |
| 19.4 | C | Supervising a sidecar: start your FastAPI (uvicorn), poll /health, forward logs, restart with exponential backoff, graceful shutdown order |
| 19.5 | C | HTTP server by hand, then Express 5: routing, middleware order, error middleware, JSON bodies |
| 19.6 | C | Configuration and structured logging (pino); never log secrets |
| 19.7 | D | Decision card 7: Node.js vs Express vs Fastify vs Hono vs NestJS (full card in DECISION_PLAYBOOK.md) |
| 19.8 | W | cors, helmet, compression (and why compression breaks SSE) |
| 19.9 | W | Running TypeScript: tsx for development, tsdown/tsc for builds |
| 19.10 | A | worker_threads; cluster |

**Lab:** Write a Node supervisor that launches Backend Kit, waits for /health, restarts it on crash with backoff, and shuts it down cleanly on Ctrl-C.
**Deliverable / done-when:** Killing the Python process is survived and logged; Ctrl-C leaves no orphan process.

**Self-test (closed book):**
1. What blocks the Node event loop?
2. Why must you wait for /health before showing UI?
3. What is the correct shutdown order for a child and its parent?

**Classic mistakes:**
- Orphaned child processes
- Restarting in a tight loop without backoff

---

## Day 20 - Node.js and Express in depth
**Thu 17 Dec 2026 | 3 h | Phase 4 - Node, security and deployment | Project: B6-B7**

**Time plan:** Learn 103 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 7 min
**Why today:** Day 19 gave you the runtime; this covers the rest of the official Node learning path and the parts of Express your BFF will rely on.
**Needs first:** Day 19

**You will be able to:**
- Reason about Node's event loop and streams
- Build, test and publish a Node program
- Use Express properly behind proxies

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 20.1 | C | The event loop in detail: timers, process.nextTick, setImmediate, and microtask ordering in Node |
| 20.2 | C | EventEmitter: events, once, error events, and listener leak warnings |
| 20.3 | C | Streams in Node: readable, writable and transform streams, pipeline, backpressure |
| 20.4 | C | Files in depth: file descriptors, stats, folders, paths, watching |
| 20.5 | C | Command-line programs: reading stdin and interactive input with readline, arguments, output formatting, exit codes |
| 20.6 | C | Environment: development vs production, NODE_ENV, loading .env with --env-file |
| 20.7 | C | Running TypeScript in Node: running natively (type stripping), transpiling with tsx or tsc, publishing a TypeScript package |
| 20.8 | C | Testing with Node's built-in test runner: node:test, assertions, mocking, collecting coverage |
| 20.9 | C | Publishing a package to npm: package.json fields, exports, versioning, provenance |
| 20.10 | C | Networking behind a company proxy: enterprise network configuration, proxy variables, extra CA certificates |
| 20.11 | C | Express in depth: installing and the generator, static files, template engines, writing middleware, debugging, running behind proxies (trust proxy) |
| 20.12 | W | Node security best practices; debugging with the inspector; ES2015+ features in Node |

**Lab:** Build B6: a downloads-folder organiser CLI (watches a folder, sorts files, prints a summary, accepts interactive confirmation), tested with node:test; then B7: an Express notes API with static files and validation.
**Deliverable / done-when:** The CLI and API both pass their tests; the API works correctly behind a local reverse proxy.

**Self-test (closed book):**
1. What is the order of nextTick, a promise callback and setImmediate?
2. Why does backpressure matter?
3. What does 'trust proxy' change?

**Classic mistakes:**
- Reading a huge file into memory instead of streaming
- Trusting X-Forwarded-For without configuring trust proxy

---
