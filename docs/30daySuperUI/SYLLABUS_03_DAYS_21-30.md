# Days 21-30: Data Layer, Chat UI, Design System, Ship

Read `SYLLABUS_00_README_DESIGN.md` first for the method, tiers and daily template.

---

## Day 21 - Effects, refs and data fetching
**Thu 17 Dec 2026 | 2 h | Phase 5 - React and the UI System**

**Time plan:** Learn 65 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 10 min
**Why today:** Effects are where React meets the outside world (network, timers, observers); misuse here causes the most subtle production bugs.
**Needs first:** Days 8, 19-20

**You will be able to:**
- Decide when an effect is and is not needed
- Write effects with correct cleanup
- Fetch data without race conditions

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 21.1 | C | Effects synchronise with external systems; they are not for derived state or event handling |
| 21.2 | C | useEffect: dependency array semantics, cleanup, run order, StrictMode double-run |
| 21.3 | C | Stale closures and exhaustive-deps; useEffectEvent (stable in React 19.2) for reading latest values |
| 21.4 | C | useRef: DOM refs and mutable boxes; the refs-vs-state decision rule |
| 21.5 | C | useLayoutEffect vs useEffect (positioning before paint) |
| 21.6 | C | Fetching in effects: loading/error/data, race conditions, abort on unmount |
| 21.7 | C | Subscriptions and observers (ResizeObserver, IntersectionObserver) with cleanup |
| 21.8 | W | window listeners and timers: cleanup patterns |
| 21.9 | W | Why libraries (SWR/React Query) replace hand-written fetch effects |
| 21.10 | A | use() and Suspense data fetching |

**Lab:** Load chat history on mount; auto-scroll only when at bottom (ref); abort an in-flight stream on unmount.
**Deliverable / done-when:** Two planted bugs fixed: an infinite effect loop and a leaked listener.

**Self-test (answer without notes):**
1. When is an effect the wrong tool?
2. What does the cleanup function run before?
3. Ref or state for 'is the user at the bottom'?

**Classic mistakes:**
- Missing dependencies hidden with a lint-disable
- Setting state inside an effect that depends on that state

---

## Day 22 - Custom hooks, context, performance
**Fri 18 Dec 2026 | 2 h | Phase 5 - React and the UI System**

**Time plan:** Learn 65 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 10 min
**Why today:** Hooks are how React code is reused; context is how app-wide state is shared; performance work must be measured.
**Needs first:** Days 19-21

**You will be able to:**
- Extract reusable hooks
- Share state with context without re-render storms
- Profile before optimising

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 22.1 | C | Custom hooks: extraction, naming, rules of hooks and why (call order) |
| 22.2 | C | Context: createContext/Provider/useContext; typed context; split contexts; stable provider values |
| 22.3 | C | App shell: session, theme and config providers |
| 22.4 | C | memo, useMemo, useCallback: referential equality, and why the React Compiler (stable 1.0) now automates most of it |
| 22.5 | C | Profiling with the React Profiler; measure before optimising |
| 22.6 | C | Streaming performance: do not set state per chunk without need; throttle updates |
| 22.7 | C | Long lists: keys, avoiding per-token work, windowing concept |
| 22.8 | W | Error boundaries; Suspense boundary concept |
| 22.9 | W | Code splitting with lazy() and dynamic import |
| 22.10 | A | Imperative handles; forwarding refs |

**Lab:** useAutoScroll, useLocalStorage, useMediaQuery; session and theme contexts; profile a 500-message list.
**Deliverable / done-when:** A measured before/after render count for the long-list fix.

**Self-test (answer without notes):**
1. Why does changing a context value re-render every consumer?
2. When is memo actually useful?
3. What do the rules of hooks protect?

**Classic mistakes:**
- Optimising without measuring
- One giant context holding everything

---

## Day 23 - Routing and the data layer: React Router + SWR
**Sat 19 Dec 2026 (weekend) | 4 h | Phase 5 - React and the UI System**

**Time plan:** Learn 72 min (of 155 available) | Lab 70 min | Self-test and retrieval 15 min | Slack 83 min
**Why today:** A real app has URLs and cached server data; getting these two right removes most hand-written loading and sync code.
**Needs first:** Days 20-22

**You will be able to:**
- Build nested routes and layouts
- Cache and revalidate server data with SWR
- Implement optimistic mutations

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 23.1 | C | SPA routing: client-side navigation and the History API |
| 23.2 | C | React Router: routes, nested layouts and Outlet, params, Link/NavLink/useNavigate, search params, 404 and redirects; v6 vs v7 differences |
| 23.3 | C | App shell as a layout route; client-side guards are UX, not security |
| 23.4 | C | Deep links and server fallback to index.html |
| 23.5 | C | SWR: useSWR(key, fetcher), array keys, dedupe, revalidate on focus/reconnect, retries, loading/error flags |
| 23.6 | C | Mutations: bound and global mutate, optimistic update with rollback, revalidate after mutate |
| 23.7 | C | Pagination: useSWRInfinite with an IntersectionObserver 'load more' |
| 23.8 | C | Typed fetchers; error shapes; handling 401 and 403 |
| 23.9 | W | SWR vs React Query: how to choose |
| 23.10 | W | Prefetch and preload |

**Lab:** Routes / (new chat) and /chat/:id; sidebar history with infinite scroll; delete with optimistic update and undo.
**Deliverable / done-when:** Deleting a chat updates instantly and rolls back if the server fails.

**Self-test (answer without notes):**
1. Why is a client-side route guard not security?
2. What is an SWR key and why does it matter?
3. How does an optimistic update roll back?

**Classic mistakes:**
- Putting server data into useState and syncing it by hand
- Forgetting to revalidate after a mutation

---

## Day 24 - Streaming chat UI with the Vercel AI SDK
**Sun 20 Dec 2026 (weekend) | 4 h | Phase 5 - React and the UI System**

**Time plan:** Learn 85 min (of 155 available) | Lab 70 min | Self-test and retrieval 15 min | Slack 70 min
**Why today:** This is the core of the product: the message-parts model, useChat, resume, and rendering streamed markdown safely.
**Needs first:** Days 9, 15, 21-23

**You will be able to:**
- Adapt a non-SDK backend to the UI message stream
- Use useChat end to end
- Render parts, tools and custom data safely

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 24.1 | C | AI SDK architecture: UI message stream protocol; parts model (text, reasoning, tool, data-*, file, source); message IDs |
| 24.2 | C | Server: createUIMessageStream, pipeUIMessageStreamToResponse, writer.write, onFinish persistence; translating your FastAPI events |
| 24.3 | C | Client: useChat: messages, sendMessage, status (submitted/streaming/ready/error), stop, regenerate, setMessages, onData/onFinish/onError |
| 24.4 | C | Transport: api, prepareSendMessagesRequest (send only the new message vs full history), headers, custom fetch |
| 24.5 | C | Custom data parts: typing them in TS; rendering by part type; transient vs persisted |
| 24.6 | C | Resume: reconnect to an in-flight stream with a cursor; server buffer (Redis or memory); retry limits |
| 24.7 | C | Rendering streamed markdown safely: sanitisation, code highlighting, tables, link rel; never dangerouslySetInnerHTML with model output |
| 24.8 | C | Tool-call UI: input/output parts, progress cards, collapsible reasoning |
| 24.9 | C | Persisting UIMessage parts in JSONB and re-hydrating history into useChat |
| 24.10 | W | Attachments and citations |
| 24.11 | W | Feedback (thumbs) and edit-and-resend |
| 24.12 | W | Charts from structured data (validate the spec before rendering) |
| 24.13 | A | Roll-your-own (Day 9) vs SDK: trade-offs and lock-in |

**Lab:** Replace your hand-rolled streaming with useChat plus a server translation layer; add stop and resume; reload persisted history.
**Deliverable / done-when:** Dropping the connection mid-answer resumes without duplicating text.

**Self-test (answer without notes):**
1. What does each useChat status mean?
2. Why send only the new message when the agent keeps history?
3. Why must model output never go through innerHTML?

**Classic mistakes:**
- Resending full history to a stateful agent (duplicated context)
- Rendering model HTML unsanitised

---

## Day 25 - Tailwind v4, Radix and shadcn/ui
**Mon 21 Dec 2026 | 2 h | Phase 5 - React and the UI System**

**Time plan:** Learn 65 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 10 min
**Why today:** A design system is how you build good-looking, accessible UI quickly without being a designer; this is the toolbox the production app uses.
**Needs first:** Days 3-4, 19-22

**You will be able to:**
- Style with utilities and tokens
- Compose accessible primitives
- Own and extend shadcn components

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 25.1 | C | Utility-first rationale; Tailwind v4 CSS-first config: @import and @theme tokens; Vite plugin |
| 25.2 | C | Core utilities: layout (flex/grid), spacing scale, sizing, typography, colour, borders, shadows |
| 25.3 | C | Variants: hover, focus-visible, disabled, responsive (sm/md/lg), dark:, group/peer, data-[state=open], aria-* |
| 25.4 | C | Design tokens: colour roles (background, foreground, muted, accent, destructive), radius, spacing, theme via CSS variables |
| 25.5 | C | cn() = clsx + tailwind-merge; cva for variants |
| 25.6 | C | Radix primitives: Dialog, DropdownMenu, Tooltip, Collapsible, AlertDialog; what you get free (focus trap, ARIA, keyboard); asChild/Slot |
| 25.7 | C | shadcn/ui model: components copied into your repo, you own them; button, input, textarea, sheet, sidebar, skeleton |
| 25.8 | W | Icons (lucide), toasts (sonner), theme provider |
| 25.9 | W | Typography plugin for prose/markdown |
| 25.10 | A | Avoiding class soup: extract components instead of @apply |

**Lab:** Restyle AgentDesk with Tailwind v4; add sidebar (sheet on mobile), dropdown menu, alert-dialog for delete, toast.
**Deliverable / done-when:** No custom CSS file except tokens; every interactive element is keyboard-accessible.

**Self-test (answer without notes):**
1. Why own the shadcn code instead of installing a library?
2. What does cn() solve?
3. What accessibility does Radix give you for free, and what is still on you?

**Classic mistakes:**
- Long unreadable class strings repeated everywhere
- Using a div where a Radix primitive handles focus for you

---

## Day 26 - Real UX: states, accessibility, motion
**Tue 22 Dec 2026 | 2 h | Phase 5 - React and the UI System**

**Time plan:** Learn 61 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 14 min
**Why today:** Products feel professional through their edge states and accessibility, not their happy path.
**Needs first:** Days 4, 22-25

**You will be able to:**
- Design every state of every view
- Make streaming text accessible
- Add purposeful motion

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 26.1 | C | State inventory per view: empty, loading, streaming, error, offline, partial, permission-denied |
| 26.2 | C | Skeletons vs spinners; optimistic feedback; perceived performance; progress rows for agent steps |
| 26.3 | C | Error UX: actionable messages, retry, error boundary, reference IDs for support |
| 26.4 | C | Chat accessibility: aria-live polite for streamed answers without spam, focus management after send/stop, labelled controls, shortcuts, skip link, contrast |
| 26.5 | C | Form UX: disabled while sending, Enter vs Shift+Enter, length limits, draft recovery |
| 26.6 | C | Motion with framer-motion: initial/animate/exit, AnimatePresence, layout; purposeful motion; reduced-motion |
| 26.7 | W | Mobile chat details: dvh and keyboard, safe-area insets, 44px touch targets |
| 26.8 | W | i18n awareness: Intl, text expansion, time zones |
| 26.9 | W | Design critique habit: rhythm, hierarchy, alignment, consistency |
| 26.10 | A | Figma handoff; visual design principles |

**Lab:** Polish every state in AgentDesk; run axe, keyboard-only and screen-reader passes.
**Deliverable / done-when:** No state is ever a blank screen. Checkpoint 3.

**Self-test (answer without notes):**
1. Which states does a streaming message have?
2. How do you announce streamed text to a screen reader without constant interruption?
3. When should motion be disabled?

**Classic mistakes:**
- Spinner-only loading with no error path
- Announcing every token to assistive tech

---

## Day 27 - Frontend testing
**Wed 23 Dec 2026 | 2 h | Phase 6 - Ship It**

**Time plan:** Learn 57 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 18 min
**Why today:** Tests let you refactor streaming UI without fear; this is also how you verify AI-written changes.
**Needs first:** Days 18, 20-26

**You will be able to:**
- Test behaviour, not implementation
- Mock the network, including streams
- Write an end-to-end test

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 27.1 | C | What to test in UI; the testing trophy |
| 27.2 | C | Vitest with jsdom or happy-dom; Testing Library: render, screen, queries by role/label, userEvent, findBy/waitFor |
| 27.3 | C | Mocking the network with MSW, including a streamed response |
| 27.4 | C | Testing reducers (pure) and custom hooks with renderHook |
| 27.5 | C | Testing streaming UI: fake chunks, assert incremental DOM |
| 27.6 | C | Playwright: locators, auto-waiting, fixtures, traces, isolation, running against a dev server with a mocked agent |
| 27.7 | W | Coverage as a signal not a goal; why tests flake |
| 27.8 | W | Accessibility tests with axe |
| 27.9 | A | Contract testing via shared Zod schemas |

**Lab:** Component tests for Composer and MessageList; an MSW stream test; a Playwright test: send a message and see the streamed answer.
**Deliverable / done-when:** A deliberate regression turns a test red.

**Self-test (answer without notes):**
1. Why query by role instead of test id?
2. How do you test a message that arrives in chunks?
3. What causes flaky e2e tests?

**Classic mistakes:**
- Testing component internals
- Sleeping instead of awaiting a condition

---

## Day 28 - Capstone I: architecture and integration
**Thu 24 Dec 2026 | 2 h | Phase 6 - Ship It**

**Time plan:** Learn 68 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 7 min
**Why today:** Structure is what lets the codebase survive new agents and new teammates.
**Needs first:** Days 13, 16-18, 22-27

**You will be able to:**
- Lay out a monorepo cleanly
- Share one contract between client and server
- Place state deliberately

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 28.1 | C | Monorepo layout: client, server, packages/shared (types + Zod schemas), db |
| 28.2 | C | Dependency direction: UI, hooks, API client, BFF, services, DB; no cross-layer shortcuts |
| 28.3 | C | One shared schema for server validation and client types; API versioning |
| 28.4 | C | State placement table: local, lifted, context, SWR cache, URL, server, localStorage |
| 28.5 | C | Feature folders vs type folders; naming; barrel-file pitfalls |
| 28.6 | C | Per-environment config; feature flags; the fail-open integration pattern |
| 28.7 | C | End-to-end error taxonomy and correlation IDs from browser to BFF to agent |
| 28.8 | W | Performance budget: bundle analysis, lazy routes, memoise only what you measured |
| 28.9 | W | Refactoring safely: characterisation tests, small diffs, strangler pattern |
| 28.10 | W | Documentation: README, ADRs, runbook |

**Lab:** Restructure AgentDesk into a monorepo; change a shared type and watch both sides break at compile time.
**Deliverable / done-when:** One schema drives validation, types and tests.

**Self-test (answer without notes):**
1. Where should 'which agent is selected' live?
2. Why does dependency direction matter?
3. What is a characterisation test?

**Classic mistakes:**
- Importing server code into the client
- Duplicating types on both sides

---

## Day 29 - Capstone II: a second agent UI + production readiness
**Fri 25 Dec 2026 | 2 h | Phase 6 - Ship It**

**Time plan:** Learn 60 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 15 min
**Why today:** The real goal is a platform: a new agent UI should cost a day. This day proves your components are reusable.
**Needs first:** Days 24-28

**You will be able to:**
- Design a reusable agent UI kit
- Gate features by role (and enforce on the server)
- Prepare for release

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 29.1 | C | Reusable kit: renderer registry keyed by part type; pluggable cards (progress, entities, routing, charts, citations) |
| 29.2 | C | Agent selector and scope picker; per-agent configuration |
| 29.3 | C | Permissions: group/role claims gating UI, always enforced server-side too |
| 29.4 | C | Structured outputs: validate a JSON spec, then render tables/charts/forms |
| 29.5 | C | Feedback loop UX: thumbs, reasons, regenerate, telemetry events |
| 29.6 | C | Scheduled or recurring prompts: cron, time zone, run-as, token expiry (design level) |
| 29.7 | W | Observability: request IDs; OpenTelemetry propagation browser to server (conceptual) |
| 29.8 | W | Release hygiene: versioning, changelog, in-app release notes, health endpoints, probes |
| 29.9 | W | Security checklist applied to your app |

**Lab:** A second agent UI reusing at least 70% of your components; a Docker image serving the built client from Express.
**Deliverable / done-when:** Container runs the whole app end to end.

**Self-test (answer without notes):**
1. Why enforce permissions on the server even if the UI hides the feature?
2. How does the renderer registry avoid per-agent forks?
3. What belongs in a changelog?

**Classic mistakes:**
- Hiding a button and calling it security
- Copy-pasting the first UI instead of extracting shared parts

---

## Day 30 - From-scratch exam and reviewing AI-written code
**Sat 26 Dec 2026 (weekend) | 4 h | Phase 6 - Ship It**

**Time plan:** Learn 44 min (of 155 available) | Lab 70 min | Self-test and retrieval 15 min | Slack 111 min
**Why today:** Proof that you can build it yourself, plus the review skills that stop assistants from making a codebase worse.
**Needs first:** Days 1-29

**You will be able to:**
- Build the stack from an empty folder in 4 hours
- Review AI-generated code critically
- Debug systematically

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 30.1 | C | AI-code review checklist: any/casts, error paths, authorisation on every route, secrets and logging, effect dependencies, keys, unbounded streams, N+1 queries, XSS sinks, missing tests, duplication |
| 30.2 | C | Working with assistants: you draft; ask it to explain, review and test; verify claims; smallest diff; run it |
| 30.3 | C | Debugging playbook: reproduce, isolate, hypothesise, verify; read stack traces; network-first debugging for streams |
| 30.4 | C | Reading an unfamiliar codebase fast: entry points, data flow, tests as documentation, git log/blame |
| 30.5 | C | EXAM (4h): from an empty folder build Express BFF streaming a mock agent + React chat UI + DB persistence + auth header + 1 unit test + 1 e2e test |
| 30.6 | W | Roadmap for the next 90 days: Next.js, advanced TypeScript, system design, performance, accessibility depth, design systems, observability |

**Lab:** Sit the exam, then review your own solution with the checklist and write the 10 fixes you would make.
**Deliverable / done-when:** Exam rubric score 80+ (see README); a written review of your own code.

**Self-test (answer without notes):**
1. Name five things you check in any AI-generated diff.
2. How do you debug a stream that arrives all at once?
3. What would you refactor first and why?

**Classic mistakes:**
- Accepting a diff you cannot explain
- Debugging by random changes

---
