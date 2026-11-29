# AIA UI — Verified Code Map
> **Handling note (added 30 Nov 2026):** this describes an internal company repository. Keep it out of anything published or shared outside the company.

**Repo:** `.../workspace/AIA/services/ui` (package name `cats-aia-chat-ui`)
**Written:** 26 Nov 2026, from files actually opened — every claim below cites one.

---

## 0. Coverage — read this first

**Read in full (≈15 of roughly 200 source files — the spine):**
`package.json` (root, client, server, packages/core, packages/db) · `.env.example` · `.gitignore` · `client/vite.config.ts` · `server/src/index.ts` · `server/src/routes/chat.ts` (56 KB) · `server/src/middleware/auth.ts` · `packages/db/src/schema.ts` · `packages/core/src/types.ts` · `client/src/main.tsx` · `App.tsx` · `lib/ChatTransport.ts` · `layouts/RootLayout.tsx`, `ChatLayout.tsx` · `components/chat.tsx` · `components/messages.tsx`

**NOT yet read (do not treat anything below as covering these):**
- Server `lib/*` (19 files: `supervisor`, `ner`, `lkif`, `smc`, `query-consolidation*`, `obo`, `turn-cache`, `redis-stream-cache`, `agent-registry`, `feedback`, `refetch`, `agent-output`…)
- The other 12 routes (esp. `recurring-prompts*.ts` ≈ 37 KB, `telemetry`, `scheduler`)
- `packages/db/src/queries.ts`, `packages/core/src/{chat-acl,stream-cache,request-context}.ts`
- Client `components/message.tsx` (28 KB), `multimodal-input`, `sidebar-*`, `elements/*`, `hooks/*`, `contexts/*`, `lib/*`, `pages/*`
- All tests, `Docker/`, `k8s/`, `migration/*.py`, `CLAUDE.md`, `AGENTS.md`, and the whole `docs/` tree
- **`.env` exists in the folder. I did not open it** (secrets). Only `.env.example`.

The `docs/` folder is large and looks agent-generated. Treat it as *claims to verify*, not truth. (I did verify one: `chat.ts`'s header comment matches its code.)

---

## 1. The stack (from the manifests)

| Layer | Technology (version in repo) |
|---|---|
| Monorepo | npm workspaces: `client`, `server`, `packages/{core,db,utils}` |
| Client build | Vite via `rolldown-vite@latest` (⚠ unpinned tag), React **18.2**, TypeScript 5.9 |
| Client routing/data | `react-router-dom` **6.30**, `swr` 2.2 |
| Chat engine | Vercel AI SDK: `ai` **6.x**, `@ai-sdk/react` 3.x (`useChat`) |
| UI | Tailwind **4**, Radix primitives (shadcn-style `components/ui/*`), `framer-motion`, `sonner`, `next-themes`, `streamdown`, `recharts`, `lucide-react` |
| Server | Node ≥18, **Express 5**, `zod` 4, `jose`, `pino`, `ioredis`, `cron-parser` |
| Data | Drizzle ORM + `postgres`; **PGlite** (in-process Postgres) for local dev |
| Observability | OpenTelemetry (browser + server) |
| Quality | Biome (lint/format), `node:test` unit tests, Playwright e2e, MSW mocks, `tsdown` server build |

## 2. Architecture

```
Browser (React SPA, Vite :3000 in dev)
   │  /api/*  (Vite proxy; "does NOT buffer SSE")
   ▼
Express BFF :3001  ──►  Postgres/PGlite (Chat, Message, User, RecurringPrompt)
   │                ──►  Redis (stream-resume cache; in-memory if REDIS_URL unset)
   │  per chat turn, in order (chat.ts):
   │   auth → ownership check → save user msg → QCS (rewrite follow-up)
   │   → Supervisor (pick agent+domain) → NER (LKIF) → SMC cache lookup (LKIF)
   │   → [cache hit: replay]  or  [POST agent /api/v1/stream]
   ▼
CATS-AIA FastAPI agent (SSE, "Responses API" events)
```
Every integration (QCS, supervisor, NER, SMC, suggestions, registry) is **fail-open**: if it's off or down, the turn continues. This is stated in `.env.example` and visible in `chat.ts`.

## 3. One chat turn, traced (`server/src/routes/chat.ts`, `POST /api/chat`)

1. Parse body; sanitise `chatId` with the same rule as the Python agent (`[^a-zA-Z0-9\-_]`, 64 chars) → reject non-UUID.
2. `checkChatOwner` (403 unless owner; "not found" = new chat, allowed).
3. Upsert user, create chat if new (title = first 80 chars), save user message **before** calling the agent. On agent failure, delete only that message.
4. Send the agent **only the new message** — the agent's LangGraph checkpoint (keyed by `thread_id`) already holds history; resending would duplicate it. (Documented in a comment; this is correct reasoning, not guesswork.)
5. QCS rewrites the question → Supervisor routes (or reuse/user-selected scope) → NER → SMC.
6. Fetch agent with `AbortSignal.timeout(AGENT_STREAM_TIMEOUT_MS)`; map 429/503/other to client errors.
7. Set SSE headers (`X-Accel-Buffering: no`, `Content-Encoding: identity` — the latter to stop Traefik's gzip from batching tokens).
8. `createUIMessageStream`: first emit BFF-only data parts (`data-turn-id`, `data-routed-to`, `data-ner`), then loop over `parseAgentSSE(agentRes.body)` and `switch` on agent event type, writing AI-SDK chunks (`text-start/delta/end`, `tool-input-available`, `data-reasoning-step`, `data-chart`, `data-error`…).
9. `onFinish`: save assistant message (own UUID — the SDK's nanoid isn't a valid uuid column value), record turn for feedback/cache, async title update.
10. `pipeUIMessageStreamToResponse`, with `consumeSseStream` feeding the resume cache.

**`parseAgentSSE` here is the same buffer-accumulation async generator as Session S11** (`buffer += decode(stream:true)`, `split('\n')`, `lines.pop()`, `[DONE]` sentinel, `releaseLock()` in `finally`).

## 4. Client map

- `main.tsx` → `BrowserRouter` → `App.tsx`: **7 nested providers** (Theme, Session, AppConfig, Permissions, DataStream, ActiveTheme, SelectedAgent) → routes: `/` (new chat), `chat/:id`, `recurring-prompts`, `release-notes`, `agent-registry`, `access-denied`.
- `ChatLayout` → `AppSidebar` + `<Outlet/>`. Sidebar open state read from `localStorage`.
- `components/chat.tsx` is the client brain: `useChat` + custom `ChatTransport` (a subclass that taps every stream chunk via a `TransformStream`), stream **resume** (counts chunks as a cursor, sends `X-Resume-Stream-Cursor`, up to 3 retries), per-turn tracing, error→toast mapping.
- `components/messages.tsx`: renders messages plus "live cards" (routing, NER, reasoning steps) read from a `dataStream` context, with saved parts re-read via `extractTurnCards` after reload.
- `RootLayout` keeps the browser's theme-color `<meta>` in sync via a `MutationObserver` on `<html class>` (Session S09 pattern).

## 5. Data model (`packages/db/src/schema.ts`)
`User(id, email)` · `Chat(id uuid, title, userId, visibility, lastContext jsonb, recurringPromptId→)` · `Message(id uuid, chatId→, role, parts json, attachments json, createdAt)` · `RecurringPrompt(cron, timezone, jobId, nextRunAt, isActive, lastRun*)`.
Message content is stored as the AI SDK's `parts` JSON — so the UI cards (routed-to, NER, reasoning) are persisted *inside* messages and re-derived on reload.

## 6. Auth (`middleware/auth.ts`)
Production: Bouncer injects `X-EMAIL`; user id = Entra `oid` from the `cats-app-auth` JWT if present, else SHA-256(email). Local: `DEV_USER_EMAIL`, hard-disabled when `KUBERNETES_SERVICE_HOST` is set. Note: the JWT is **decoded, not verified** here (`decodeJwtClaims`) — acceptable only because Bouncer sits in front; worth confirming that assumption with whoever owns the ingress.

---

## 7. Honest assessment

**This is not mindless agent output at its core.** Evidence: the comments explain *why* (the agent-checkpoint duplication reasoning; the Traefik gzip batching; the ref-vs-closure transport capture in `chat.tsx`; a benchmarked `React.memo` bug in `messages.tsx` — 1 render step vs 165), bugs are individually numbered and fixed, ownership checks exist on every chat route, and `sanitiseError` exists specifically to avoid logging prompt text. Someone understood this system.

**The real debt (all verified in files I read):**

| # | Finding | Where | Severity |
|---|---|---|---|
| 1 | `POST /` handler is one ~600-line function with ~12 responsibilities | `chat.ts` | High — the main refactor target |
| 2 | `as any` on essentially every `writer.write(...)` | `chat.ts` | Medium — hides stream-shape bugs |
| 3 | **Raw user prompt text logged**: `console.log('[trace] … USER_INPUT=…')` — contradicts the file's own `sanitiseError` rationale | `chat.ts` | **High (privacy/compliance)** — confirm with security before changing |
| 4 | Same "join text parts" one-liner repeated 5+ times; title-truncation duplicated | `chat.ts` | Low, easy win |
| 5 | State mirrored into refs; `setStreamCursor`/`setLastPart` fire on *every stream chunk* → likely a re-render per token | `chat.tsx` | Medium — **hypothesis; needs React Profiler to confirm** |
| 6 | ~6 copy-pasted `motion.div` wrappers + deep nested conditionals for routing cards | `messages.tsx` | Medium |
| 7 | Timer-based refetch (`setTimeout` 800/2500 ms) to paper over a title-write race | `chat.tsx` | Medium — fix: server emits the title as a data part |
| 8 | JWT decoded without verification | `auth.ts` | Depends on ingress guarantee |
| 9 | `vite` pinned to `rolldown-vite@latest` | `client/package.json` | Low–Med (lockfile may pin; check) |
| 10 | 7-deep provider pyramid | `App.tsx` | Low |

I have **not** found, in the files read, the "blind agent slop" pattern you described. Files not yet read may differ; I won't claim otherwise.

## 8. Where this repo meets what you must learn

| Repo feature | Where | Needed depth | Existing material |
|---|---|---|---|
| async generators, streams | `parseAgentSSE`, `ChatTransport` | **Deep** | Session S11 |
| async/await, `AbortSignal`, error handling | `chat.ts` throughout | **Deep** | Session S10 |
| destructuring, spread, `?.`/`??`, array methods | everywhere | **Deep** | Session S06 |
| TS discriminated unions, type guards, generics | `types.ts` (`routed-to`), `(p): p is {…}`, `ChatTransport<T>` | **Deep** | Bible S13 (not yet written) |
| React hooks, memo, context | `chat.tsx`, `messages.tsx`, `contexts/*` | **Deep** | Bible S15–S17 (not yet written) |
| `useChat` (AI SDK) | `chat.tsx` | **Deep, official docs** | Bible S25–S29 (not yet written) |
| SWR | sidebar history | Medium | Bible S19 |
| Express 5, Drizzle, Redis, zod | server | Medium (you're strong at the backend half) | — |
| Tailwind v4 / Radix / shadcn | `components/ui/*` | Medium | Bible S18, S20 |
| classes, recursion, DOM manipulation | barely appear in files read | **Light** | S07/S08/S09 — defer |

**Deltas from the bible you've been studying:** this repo is on React Router **v6** (bible teaches v7), React **18**, `node:test` rather than Vitest, Biome rather than ESLint. Concepts transfer; APIs differ slightly.
