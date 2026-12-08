# Decision Playbook - Where, Why and How, With Pros, Cons and When NOT
**Purpose.** Knowing a tool is not enough; a builder needs to know **when to reach for it and when not to**. Each card answers the same eight questions, so you can compare options quickly and defend a decision in a design review.

**How every card is built:** Question | Where each is used (real life) | Why you would choose it | How (smallest example) | Pros and cons | When NOT to use it | Rule of thumb | Where it is taught.

**Evidence labels:** **V** = the example was executed (here: in real Chromium). **S** = checked against primary sources or stated as a well-established concept; version- or support-sensitive details are re-verified on the day each lesson is written. Survey figures are from State of JS 2025 (published March 2026), via 2025.stateofjs.com and its summaries (InfoQ, Strapi); verify exact numbers on the survey site.

**What happens to these cards.** Each is taught inside the lesson for the day shown. The 26 biggest decisions have a full card here; **every** other concept gets the short version (a *Where it is used* line and a *When NOT to use it* line) inside the lesson itself, enforced by `lesson_lint.py`. The day numbers come straight from the 50-day schedule, so they cannot drift from the syllabus.

**Index:** 1. Flexbox vs Grid; 2. Plain CSS vs CSS Modules vs Tailwind vs CSS-in-JS; 3. shadcn/ui vs MUI or Mantine vs your own components; 4. React vs Vue (and where Svelte fits); 5. React SPA (Vite) vs Next.js vs Astro; 6. CSR vs SSR vs SSG vs ISR vs islands; 7. Node.js vs Express vs Fastify vs Hono vs NestJS; 8. BFF (Backend for Frontend) vs calling FastAPI directly; 9. REST vs GraphQL vs tRPC vs a generated OpenAPI client; 10. SSE vs WebSocket vs polling; 11. State: useState vs Context vs Zustand vs server-state (SWR/TanStack Query) vs the URL; 12. localStorage vs IndexedDB vs cookies vs SQLite (desktop); 13. Auth: cookie sessions vs tokens in localStorage vs OIDC with PKCE; 14. Electron vs Tauri vs PWA vs native; 15. Animation: CSS vs Motion (React) vs GSAP vs View Transitions; 16. Testing: unit vs component vs end-to-end, Vitest vs Jest, Playwright vs Cypress; 17. Forms: native HTML vs React Hook Form vs server actions; 18. Charts: Recharts vs ECharts vs D3 vs raw SVG or canvas; 19. Where to deploy: static host vs Vercel vs containers vs Kubernetes; 20. Icons: SVG icon libraries vs inline SVG vs sprites vs icon fonts vs emoji; 21. Image formats and delivery: JPEG vs PNG vs WebP vs AVIF vs SVG; 22. Fonts: system stack vs self-hosted web fonts vs variable fonts vs a font CDN; 23. Error monitoring: hosted service vs self-hosted vs logs only; 24. Feature flags: configuration vs a flag service vs build-time switches; 25. Performance: what to try first; 26. Routing: React Router vs TanStack Router

---

## Card 1: Flexbox vs Grid
**Question:** Which layout tool do I use for this region of the screen?
*Evidence: V (example run in Chromium)*

**Where each is used (real life):**
- **Flexbox** - navigation bars, toolbars, button groups, the inside of a card (icon + text + action), a chat composer (input + send), centring a login box, tag lists that wrap.
- **Grid** - whole-page shells (header, sidebar, content, footer), dashboards of tiles, photo galleries, pricing tables whose rows must line up, forms where labels and fields align in columns.

**Why you would choose it:**
- Flexbox lays items out along **one axis** and lets them negotiate space (grow, shrink, wrap). It is *content-driven*.
- Grid defines **rows and columns** and places items into them. It is *layout-driven*: you decide the structure first.

**How (the smallest example):**
```html
<!-- file: layout-demo.html -->
<style>
  * { box-sizing: border-box; margin: 0; }
  .dashboard { display: grid; grid-template-columns: 240px 1fr; grid-template-rows: auto 1fr; min-height: 100vh; min-height: 100dvh; }
  .toolbar { grid-column: 1 / -1; display: flex; align-items: center; gap: .75rem; padding: .75rem; border-bottom: 1px solid #ccc; }
  .toolbar .spacer { flex: 1; }
  .sidebar { padding: 1rem; }
  .content { padding: 1rem; }
</style>
<div class="dashboard">
  <header class="toolbar"><strong>AgentDesk</strong><span class="spacer"></span><button id="help">Help</button></header>
  <nav class="sidebar">History</nav>
  <main class="content">Chat</main>
</div>
```
A Grid page shell with a Flexbox toolbar inside it. The spacer pushes Help to the right edge; the sidebar is a fixed 240 px track and the content takes the rest. All five claims were measured in a real browser. Note the two height lines: on phones `100vh` is taller than the visible area while the address bar is showing, so `100dvh` (dynamic viewport height) is the real value, and `100vh` stays only as a fallback for browsers without `dvh` (Day 2).

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Flexbox | Easy alignment and distribution; sizes follow content; perfect for components | Items in different rows do not line up; wrapping can surprise you |
| Grid | True two-dimensional control; named areas; `auto-fit` and `minmax` make responsive grids without media queries | More planning up front; overkill for a simple row |

**When NOT to use it:**
- Do not use Grid for a single row of buttons.
- Do not fake a grid with wrapping Flexbox when columns must align across rows.

**Rule of thumb:** One axis -> Flexbox. Rows **and** columns must align -> Grid. They nest: **Grid for the page, Flexbox inside components.**
**Taught in this course:** Day 2 (CSS)

---

## Card 2: Plain CSS vs CSS Modules vs Tailwind vs CSS-in-JS
**Question:** How should I write styles for this project?
*Evidence: S (concepts; Tailwind v4 specifics verified on Day 5)*

**Where each is used (real life):**
- **Plain CSS** - small sites, content and documentation pages, design tokens and resets, overriding third-party widgets, hand-crafted design systems.
- **CSS Modules** - React apps that want scoped class names but normal CSS files.
- **Tailwind** - application UIs, dashboards, prototypes, teams that want consistent spacing and colour from a token set.
- **CSS-in-JS (runtime libraries)** - mostly older React codebases; newer 'zero-runtime' options exist.

**Why you would choose it:**
- Plain CSS is the platform: no tooling, and it now has nesting, `@layer`, container queries and custom properties.
- Tailwind trades 'naming things' for composing small utility classes directly in the markup, so styles live next to the element and unused classes are not shipped.
- The real question is *where the design decisions live*: in a stylesheet, in components, or in tokens.

**How (the smallest example):**
```html
<!-- file: button-three-ways.html (sketch) -->
<!-- plain CSS -->  <style>.btn{padding:.5rem 1rem;border-radius:.5rem;background:var(--accent);color:#fff}</style> <button class="btn">Save</button>
<!-- Tailwind -->   <button class="rounded-lg bg-accent px-4 py-2 text-white">Save</button>
<!-- CSS Modules --> import styles from './Button.module.css';  <button className={styles.btn}>Save</button>
```
The same button three ways. Tailwind's `bg-accent` needs a theme token defined once with `@theme` (Day 5).

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Plain CSS | No build step; fully standard; best for tokens and base styles | Needs conventions at scale (specificity fights, naming) |
| CSS Modules | Scoped by default; normal CSS | Context switching between files; dynamic styles need extra work |
| Tailwind | Fast, consistent, small output, no naming; great with component frameworks | Long class lists; learning the vocabulary; discipline needed to avoid chaos |
| CSS-in-JS (runtime) | Styles tied to props and components | Runtime cost and server-rendering complexity; falling out of favour in new projects |

**When NOT to use it:**
- Tailwind: when you cannot add classes to the HTML (third-party widgets, markdown output) - use plain CSS for those.
- Plain CSS: on a large team with no naming or layering convention.
- Runtime CSS-in-JS: in performance-sensitive server-rendered apps.

**Rule of thumb:** **Tailwind for application UI, plain CSS for tokens, base styles and prose, and they combine well** (Tailwind v4 is itself CSS-first).
**Taught in this course:** Day 5 (Tailwind CSS v4)

---

## Card 3: shadcn/ui vs MUI or Mantine vs your own components
**Question:** Where do my buttons, dialogs and menus come from?
*Evidence: S*

**Where each is used (real life):**
- **shadcn/ui** - products that need a custom look and full ownership of component code (dashboards, SaaS apps).
- **MUI or Mantine** - internal tools and admin apps that need a complete, opinionated kit fast.
- **Your own** - brand-heavy marketing sites or very distinctive products.

**Why you would choose it:**
- shadcn/ui **copies component source into your repo**, built on accessible primitives such as Radix, so you can edit anything and there is no big runtime dependency.
- MUI and Mantine are installed libraries with theming systems: fastest to a consistent result, less freedom.

**How (the smallest example):**
```text
npx shadcn@latest add dialog     # copies dialog.tsx into your project; you now own it
```
Conceptually: you add the component, then edit the copied file like any of your own code.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| shadcn/ui + Radix | Full control, accessible behaviour, looks like your product | You maintain the copied code; more setup |
| MUI / Mantine | Huge component set, quick delivery, strong docs | Harder to make look unique; larger dependency; upgrades follow the library |
| Your own from scratch | Perfect fit and brand | Accessibility (focus traps, keyboard, ARIA) is hard to get right alone |

**When NOT to use it:**
- shadcn: if nobody on the team will maintain components.
- MUI/Mantine: when a highly custom visual identity matters more than speed.
- From scratch: for dialogs, menus and comboboxes - use accessible primitives.

**Rule of thumb:** **Build the look, borrow the behaviour:** own your styling, but never hand-write focus traps and keyboard handling.
**Taught in this course:** Day 27 (The UI system)

---

## Card 4: React vs Vue (and where Svelte fits)
**Question:** Which UI framework should this project, or this team, use?
*Evidence: S + survey (State of JS 2025)*

**Where each is used (real life):**
- **React** - the largest ecosystem and job market (83.6% of State of JS 2025 respondents use it); the base of Next.js and React Native; most enterprise front ends.
- **Vue** - teams that like HTML-like templates and a batteries-included official toolkit (Vue Router, Pinia, DevTools); common for dashboards and content-heavy apps.
- **Svelte** - compile-time framework with small bundles; excellent satisfaction, smaller ecosystem (awareness).

**Why you would choose it:**
- React models UI as **functions of state** and keeps templates inside JavaScript (JSX); you compose behaviour with hooks.
- Vue keeps template, script and style together in a **single-file component** with fine-grained reactivity (`ref`, `reactive`), so updates are tracked automatically.

**How (the smallest example):**
```text
// React                                   <!-- Vue (script setup) -->
const [n, setN] = useState(0);              const n = ref(0);
<button onClick={() => setN(n + 1)}>{n}</button>   <button @click="n++">{{ n }}</button>
```
The same counter. React: explicit setter and re-render. Vue: mutate the `ref`; dependencies are tracked for you.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| React | Biggest ecosystem and hiring pool; Next.js; flexible | More decisions (routing, state, data); hooks have sharp edges |
| Vue | Gentle learning curve; official router and store; clear conventions | Smaller ecosystem and job market; reactivity caveats (destructuring) |
| Svelte | Small output; very pleasant syntax | Smaller ecosystem; fewer people to hire |

**When NOT to use it:**
- Do not mix React and Vue inside one app.
- Do not pick a framework because it is fashionable; pick it for the team, the ecosystem and the product.

**Rule of thumb:** **Learn React deeply** (jobs and ecosystem); **learn Vue** to see the other design and to be useful where it is used. Depth in one beats shallow tours of five.
**Taught in this course:** Day 45 (Vue 3 I)

---

## Card 5: React SPA (Vite) vs Next.js vs Astro
**Question:** Is my project a client-only app, a server-rendered app, or a content site?
*Evidence: S + survey*

**Where each is used (real life):**
- **SPA on Vite** - apps behind a login (dashboards, internal tools) and the **renderer of an Electron app**, where there is no server and SEO does not matter.
- **Next.js** - public sites that also need app features (marketing + dashboard), SEO, streaming and server logic in one project.
- **Astro** - content-first sites (docs, blogs, marketing) that should ship almost no JavaScript, using 'islands' for the interactive parts.

**Why you would choose it:**
- The deciding questions are: **must search engines read it? how fast must the first screen appear? how interactive is it?**
- State of JS 2025: Next.js is the most-used meta-framework (about 59%) but divisive; Astro leads satisfaction by about 39 points, driven by content sites.

**How (the smallest example):**
```text
SPA:      browser downloads JS -> renders -> calls API
Next.js:  server renders HTML (and streams it) -> browser hydrates the interactive parts
Astro:    server/build renders HTML -> only marked 'islands' ship JavaScript
```
Three ways to get pixels on screen; the cost and benefit differ for each.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Vite SPA | Simplest mental model; cheap hosting; perfect for desktop renderers | Weak SEO and slower first paint on public pages |
| Next.js | SSR, static generation, server actions, huge ecosystem, deploys anywhere | Complexity (caching rules, server/client boundary); frequent change |
| Astro | Fast content sites, minimal JS, can embed React or Vue components | Not built for highly interactive app UIs |

**When NOT to use it:**
- Next.js: for a static brochure site (Astro or plain HTML is simpler).
- SPA: for public pages that must rank in search.
- Astro: for a complex, stateful dashboard.

**Rule of thumb:** **Public and content -> Astro (or Next.js). Private and interactive -> SPA. Public and interactive -> Next.js.**
**Taught in this course:** Day 35 (Next.js in depth)

---

## Card 6: CSR vs SSR vs SSG vs ISR vs islands
**Question:** When is the HTML produced, and by whom?
*Evidence: S*

**Where each is used (real life):**
- **CSR** (client-side rendering) - logged-in apps.
- **SSR** (server-side rendering) - personalised pages that still need SEO or fast first paint.
- **SSG** (static generation at build) - docs, blogs, marketing pages that rarely change.
- **ISR** (regenerate static pages on a schedule or on demand) - large catalogues and content that changes occasionally.
- **Islands** - mostly static pages with a few interactive widgets.

**Why you would choose it:**
- Each moves work between **build time, server time and the user's device**. Moving work earlier makes it cheaper and faster; it also makes data staler.

**How (the smallest example):**
```text
build time   -> SSG, ISR   (cheapest, fastest, stalest)
request time -> SSR        (fresh, per-user, costs server time)
device time  -> CSR        (flexible, slowest first paint)
```
A single line of thinking that decides most rendering questions.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| CSR | Simple; rich interactivity | Slow first paint; SEO risk |
| SSR | Fresh data, good SEO | Server cost; caching complexity |
| SSG / ISR | Fastest and cheapest; CDN-friendly | Stale until rebuilt or revalidated |
| Islands | Minimal JavaScript | Awkward for app-like interactivity |

**When NOT to use it:**
- Do not SSR personalised data into a shared cache.
- Do not statically generate pages whose content changes every minute.

**Rule of thumb:** **Render as early as the data allows.** Static if it can be, server if it must be fresh or personal, client if it is an app.
**Taught in this course:** Day 34 (Next.js)

---

## Card 7: Node.js vs Express vs Fastify vs Hono vs NestJS
**Question:** What is the difference, and which do I use for the server side of my UI?
*Evidence: S + survey*

**Where each is used (real life):**
- **Node.js** is the **runtime**: it runs JavaScript outside the browser. It is not a web framework. (Python analogy: the interpreter, not Flask.)
- **Express** - the most-used Node web framework: routing and middleware. Typical for BFFs and simple APIs (about the role Flask plays in Python).
- **Fastify** - schema-validated, fast services; a plugin system (closest in spirit to FastAPI's schema-first approach, though not the same).
- **Hono** - tiny, built on web-standard Request/Response, runs on Node, Bun, Deno and edge platforms such as Cloudflare Workers.
- **NestJS** - large, structured backends with decorators and modules (Django- or Spring-like structure).

**Why you would choose it:**
- State of JS 2025: Express leads usage, but satisfaction 'reflects its age'; newer frameworks are growing. **In your architecture the real backend is FastAPI**, so the Node layer is deliberately thin: a BFF, Electron's main process, or Next.js server code.

**How (the smallest example):**
```js
// file: server.js  (Express 5)
import express from 'express';
const app = express();
app.use(express.json());
app.get('/api/health', (req, res) => res.json({ ok: true }));
app.listen(3000);
```
About the smallest Express server. Node runs it; Express provides `app`, routing and `req/res`.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Express | Everyone knows it; huge ecosystem; simple | Older design; you assemble validation, typing and structure yourself |
| Fastify | Fast; schema validation built in; good TypeScript story | Smaller ecosystem than Express |
| Hono | Very small; runs everywhere; modern API | Younger; fewer batteries |
| NestJS | Strong structure for big teams | Heavy and opinionated for a thin adapter |

**When NOT to use it:**
- Do not rewrite backend logic in Node that already lives in FastAPI.
- Do not choose NestJS for a thin BFF.

**Rule of thumb:** **Backend logic stays in FastAPI; Node is the UI's adapter.** Use Express (or Hono) for the adapter, and know the others exist.
**Taught in this course:** Day 19 (Node.js runtime and server-side JavaScript - including supervising a child process)

---

## Card 8: BFF (Backend for Frontend) vs calling FastAPI directly
**Question:** Should the browser talk straight to my agent API?
*Evidence: S*

**Where each is used (real life):**
- **Direct** - public APIs designed for browsers, with CORS configured, no secrets needed.
- **BFF** - when you need to hide secrets, reshape data for the UI, forward identity safely, aggregate several services, or stream through a controlled gateway.

**Why you would choose it:**
- A BFF gives the browser **one same-origin, UI-shaped API** and keeps tokens and internal URLs on the server. It also removes CORS from the picture.

**How (the smallest example):**
```text
Browser -> /api/chat (same origin)
          -> BFF (auth, validation, reshape, streaming passthrough)
               -> FastAPI agent (private network)
```
The flow. The browser never sees the agent's address or credentials.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Direct | Fewer moving parts; lower latency | CORS, secrets and identity handled in the browser |
| BFF | Security, shaping, aggregation, same-origin | An extra service to run and keep in sync |

**When NOT to use it:**
- BFF: when it would only forward requests unchanged and you control the API (then fix CORS instead).
- Direct: when the browser would need to hold a secret.

**Rule of thumb:** **If a secret, identity or reshaping is involved, use a BFF.** Otherwise keep it simple.
**Taught in this course:** Day 24 (BFF, authentication and web security)

---

## Card 9: REST vs GraphQL vs tRPC vs a generated OpenAPI client
**Question:** How does the UI know exactly what the backend returns?
*Evidence: S*

**Where each is used (real life):**
- **REST + OpenAPI** - most APIs, including **FastAPI**, which publishes an OpenAPI schema automatically.
- **GraphQL** - many different clients needing different shapes of the same data (public developer APIs).
- **tRPC** - a TypeScript monorepo with a **TypeScript** backend, sharing types end to end.

**Why you would choose it:**
- The goal is a **contract**: a change on the server should break the client at compile time, not in production. With a Python backend, the best contract is **types generated from FastAPI's OpenAPI**.

**How (the smallest example):**
```text
npx openapi-typescript http://localhost:8000/openapi.json -o src/api/schema.d.ts
# now every response and request body is typed from your Pydantic models
```
One command turns your Pydantic models into TypeScript types (Day 16).

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| REST + OpenAPI client | Simple, cacheable, works with FastAPI, generated types | Over- or under-fetching; many endpoints |
| GraphQL | Clients ask for exactly what they need | More complexity; caching and security need care |
| tRPC | End-to-end types with no codegen | **Needs TypeScript on both ends - not possible with a Python backend** |

**When NOT to use it:**
- tRPC: with FastAPI.
- GraphQL: for simple CRUD.

**Rule of thumb:** **Python backend -> REST + OpenAPI + generated types, plus SSE for streams.**
**Taught in this course:** Day 18 (TypeScript III)

---

## Card 10: SSE vs WebSocket vs polling
**Question:** How does the server push updates to the UI?
*Evidence: S*

**Where each is used (real life):**
- **SSE** - token streaming from an agent, notifications, log tails, live dashboards (server to browser only).
- **WebSocket** - chat with typing indicators, multiplayer or collaborative editing, trading screens (two-way, low latency).
- **Polling** - low-frequency status checks, simple and cache-friendly (a job status every few seconds).

**Why you would choose it:**
- SSE is plain HTTP, simple, proxy-friendly and reconnects with an id. WebSocket is a persistent two-way channel but needs heartbeats, reconnect logic and sticky or pub/sub scaling.

**How (the smallest example):**
```text
SSE:       one long HTTP response; lines like  data: {...}  blank line = end of event
WebSocket: upgrade handshake, then messages both ways
Polling:   GET /jobs/42 every 3 s until status == done
```
The wire-level difference in three lines.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| SSE | Simple, works through proxies, auto-reconnect (EventSource) | One direction; EventSource is GET-only (chat uses fetch streaming for POST) |
| WebSocket | Two-way, binary, lowest latency | More code, heartbeats, scaling and auth work |
| Polling | Trivial and cacheable | Latency and wasted requests |

**When NOT to use it:**
- WebSocket: for a one-way token stream.
- Polling: for anything that must feel instant.

**Rule of thumb:** **Server -> client only: SSE. Both directions or very low latency: WebSocket. Rare checks: polling.**
**Taught in this course:** Day 15 (Streaming and realtime)

---

## Card 11: State: useState vs Context vs Zustand vs server-state (SWR/TanStack Query) vs the URL
**Question:** Where should this piece of state live?
*Evidence: S*

**Where each is used (real life):**
- **useState** - a form field, a toggle, a local draft.
- **Context** - rarely changing app-wide values: theme, session, config.
- **Zustand (or Jotai)** - client-only state shared across distant components: sidebar open, selection, wizard progress.
- **TanStack Query** (the one this course teaches in depth; SWR is a simpler alternative you will see in existing code) - anything that lives on the server: lists, details, user profile (with caching, revalidation, optimistic updates).
- **The URL** - filters, sort, pagination, selected tab: shareable and restorable.

**Why you would choose it:**
- Surveys list **state management and architecture among the top front-end pain points**. Most of the pain comes from storing the wrong kind of state in the wrong place.

**How (the smallest example):**
```text
server data      -> useQuery({ queryKey: ['chats'], queryFn: fetchChats })   (cache + revalidate)
filters/page     -> /chats?status=open&page=2        (URL)
theme/session    -> Context
sidebar open     -> useState (local) or Zustand (shared)
form draft       -> useState + localStorage
```
A placement table you can apply to every screen.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Context | Built in; simple | Every consumer re-renders on change |
| Zustand | Tiny, minimal boilerplate | One more dependency; easy to over-use |
| Server-state libs | Caching, dedupe, retries for free | Not for client-only state |
| URL | Shareable, back-button friendly | Only for simple serialisable values |

**When NOT to use it:**
- Do not copy server data into Zustand or Redux; the cache already owns it.
- Do not use Context for fast-changing values.
- Do not store derived values; compute them.

**Rule of thumb:** **Server data -> a server-state library. Shareable view settings -> URL. Everything else -> the closest place that works.**
**Taught in this course:** Day 26 (React III)

---

## Card 12: localStorage vs IndexedDB vs cookies vs SQLite (desktop)
**Question:** Where do I keep data on the user's device?
*Evidence: S*

**Where each is used (real life):**
- **localStorage** - small preferences, drafts (synchronous, strings, small quota - about 5 MB in most browsers, varies).
- **IndexedDB** - larger structured data, offline caches, files-as-blobs (asynchronous).
- **Cookies** - small values the **server** needs on every request, such as a session id.
- **SQLite in Electron** - real local-first apps with queries, migrations and lots of data.

**Why you would choose it:**
- Match the data to the **size, shape and who needs to read it**. Anything JavaScript can read is exposed to XSS, which matters for secrets.

**How (the smallest example):**
```js
// file: draft.js
const KEY = 'draft:v1';
export const saveDraft = (text) => localStorage.setItem(KEY, JSON.stringify({ text, at: Date.now() }));
export const loadDraft = () => { try { return JSON.parse(localStorage.getItem(KEY) ?? 'null'); } catch { return null; } };
```
A draft saver. Note the `try/catch` around `JSON.parse`: storage can hold anything.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| localStorage | Trivial API | Blocking, small, strings only, readable by any script |
| IndexedDB | Large, async, structured | Clumsy API (use a wrapper) |
| Cookies | Sent automatically; HttpOnly keeps JavaScript away | Sent on every request; about 4 KB each; CSRF to manage |
| SQLite (desktop) | Real database | Desktop only; schema migrations to manage |

**When NOT to use it:**
- Never store secrets or long-lived tokens in localStorage.
- Do not put large data in cookies.

**Rule of thumb:** **Small and harmless -> localStorage. Big or structured -> IndexedDB. Server needs it -> cookie. Desktop app -> SQLite.**
**Taught in this course:** Day 9 (The DOM, events and browser storage)

---

## Card 13: Auth: cookie sessions vs tokens in localStorage vs OIDC with PKCE
**Question:** How do users sign in, and where does the proof live?
*Evidence: S*

**Where each is used (real life):**
- **HttpOnly cookie session** - server-rendered apps and BFFs: the browser holds an opaque id JavaScript cannot read.
- **OIDC authorisation-code flow with PKCE** - single-page apps signing in through an identity provider (enterprise single sign-on such as Microsoft Entra ID); tokens kept in memory.
- **Tokens in localStorage** - common in tutorials, but readable by any injected script.

**Why you would choose it:**
- Authentication proves who you are; **authorisation** decides what you may do and must be enforced on the server on every route. The storage choice decides how much an XSS bug can steal.

**How (the smallest example):**
```text
Browser --(login)--> BFF --(OIDC code + PKCE)--> Identity provider
BFF sets  Set-Cookie: sid=...; HttpOnly; Secure; SameSite=Lax
Every API call: cookie -> BFF validates session -> calls FastAPI
```
The BFF-with-cookie pattern.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Cookie session | Not readable by JavaScript; easy revocation | Needs CSRF protection; server-side session state |
| OIDC + PKCE tokens | Standard single sign-on; no passwords in your app | Token handling and refresh are subtle |
| localStorage token | Simple | Exposed to XSS; hard to revoke |

**When NOT to use it:**
- Do not trust identity headers from the public internet.
- A client-side route guard is a UX feature, not security.

**Rule of thumb:** **Prefer a BFF with an HttpOnly cookie. Use OIDC + PKCE for single sign-on. Always authorise on the server.**
**Taught in this course:** Day 24 (BFF, authentication and web security)

---

## Card 14: Electron vs Tauri vs PWA vs native
**Question:** How do I ship this as an app on laptops?
*Evidence: S (Tauri/Rust requirement verified in Tauri's docs)*

**Where each is used (real life):**
- **Electron** - bundles Chromium and Node, so your web code runs identically everywhere. VS Code, Slack and Discord are Electron apps.
- **Tauri** - uses the operating system's web view and a **Rust** backend: small installers, but you must install Rust and write Rust for commands, state and sidecars.
- **PWA** - an installable web app: no store, light OS integration, fastest to ship.
- **Native (Swift/SwiftUI, WinUI)** - deepest OS integration and best performance, but separate code per platform.

**Why you would choose it:**
- The choice trades **consistency and speed of development** (Electron) against **size** (Tauri), **reach and simplicity** (PWA) and **native feel** (native).

**How (the smallest example):**
```text
web team + need desktop + cross-platform + Python sidecar  -> Electron
tiny installer matters AND you will learn Rust             -> Tauri
just want 'installable', modest OS access                  -> PWA
Mac-only, deep OS features, willing to write Swift         -> native
```
A decision shortcut.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Electron | Same Chromium everywhere; huge ecosystem; one language | Large installers and memory use |
| Tauri | Small and light | Requires Rust; web view differences between OSes |
| PWA | No installer, auto-updates | Limited native features; browser dependent |
| Native | Best feel and performance | Most work; one code base per OS |

**When NOT to use it:**
- Tauri: if you will not learn Rust.
- Electron: for a tiny utility where size is the whole point.
- PWA: when you need deep file system or tray access.

**Rule of thumb:** **Your stack (web + Python agent) points to Electron.** Park Tauri until you have time for Rust.
**Taught in this course:** Day 37 (Electron I)

---

## Card 15: Animation: CSS vs Motion (React) vs GSAP vs View Transitions
**Question:** Which tool do I use to make this move?
*Evidence: S (browser support: verify on the day)*

**Where each is used (real life):**
- **CSS transitions and keyframes** - hover and focus effects, expanding panels, spinners.
- **Motion (formerly Framer Motion)** - elements entering and leaving, layout changes, drag and gestures in React.
- **GSAP** - complex timelines and scroll storytelling (marketing pages).
- **View Transitions** - animating between pages or states: React 19.3's `<ViewTransition>` component (stable since 9 Sep 2026) and the browser API underneath.

**Why you would choose it:**
- Good motion explains change and gives feedback; bad motion slows people down. Animate **transform and opacity** (cheap, handled by the compositor) and respect reduced-motion settings.

**How (the smallest example):**
```css
/* file: motion.css */
.panel { transition: transform 200ms ease, opacity 200ms ease; }
.panel[hidden] { transform: translateY(8px); opacity: 0; }
@media (prefers-reduced-motion: reduce) { .panel { transition: none; } }
```
A restrained transition with a reduced-motion escape.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| CSS | No dependency; fast | Hard to orchestrate or animate removal from the DOM |
| Motion | Layout animations and exits in React | Dependency and bundle size |
| GSAP | Powerful timelines | Overkill for UI feedback |
| View Transitions | Little code for page transitions; first-class in React 19.3 | Browser support and behaviour still evolving - check on the day |

**When NOT to use it:**
- Do not animate layout properties (width, top) on large lists.
- Do not animate everything.

**Rule of thumb:** **CSS first. Reach for Motion when elements enter, leave or reorder. Use the others for special cases.**
**Taught in this course:** Day 33 (Motion and micro-interactions)

---

## Card 16: Testing: unit vs component vs end-to-end, Vitest vs Jest, Playwright vs Cypress
**Question:** What should I test, and with what?
*Evidence: S + survey*

**Where each is used (real life):**
- **Unit** - pure functions, reducers, parsers (the SSE parser). **Component** - a form or a list, rendered and clicked like a user would. **End-to-end** - a few critical journeys in a real browser or in Electron.

**Why you would choose it:**
- Many fast unit and component tests, a few slow end-to-end tests. Discussions of the State of JS 2025 results highlighted Vitest's rise and Jest's declining satisfaction; Vitest shares Vite's configuration, so there is nothing extra to set up. Playwright can drive Chromium, Firefox and WebKit, and Electron.

**How (the smallest example):**
```js
// file: parse.test.ts
import { test, expect } from 'vitest';
import { parseChunk } from './parse';
test('keeps the tail of a split event', () => {
  const r = parseChunk('data: {"a"', '');
  expect(r.events).toEqual([]);
  expect(r.rest).toBe('data: {"a"');
});
```
A parser test: the kind of test that pays for itself most.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Vitest | Vite-native, fast, Jest-compatible API | Newer than Jest |
| Jest | Mature, huge ecosystem | Extra configuration with Vite projects; declining satisfaction |
| Playwright | Multi-browser, Electron support, great tracing | Slower than component tests |
| Cypress | Friendly runner | Different model; fewer browser targets |

**When NOT to use it:**
- Do not test implementation details.
- Do not write dozens of end-to-end tests for what a unit test covers.

**Rule of thumb:** **Vitest for unit and component, Playwright for the few journeys that matter.**
**Taught in this course:** Day 32 (Vitest deep dive)

---

## Card 17: Forms: native HTML vs React Hook Form vs server actions
**Question:** How do I collect and validate user input?
*Evidence: S*

**Where each is used (real life):**
- **Native HTML + a little JavaScript** - simple forms, content sites. **React Hook Form + Zod** - complex client forms with validation and dynamic fields. **Server actions (Next.js)** - forms that post to the server and should work even without client JavaScript.

**Why you would choose it:**
- Validate in two places: **the browser for helpfulness, the server for truth.** A schema (Zod) can be shared so rules do not drift.

**How (the smallest example):**
```js
// file: schema.ts
import { z } from 'zod';
export const Contact = z.object({ email: z.string().email(), message: z.string().min(10) });
export type ContactInput = z.infer<typeof Contact>;
```
One schema gives you both the runtime check and the TypeScript type.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Native | Zero dependencies; accessible by default | Manual wiring for complex rules |
| React Hook Form | Few re-renders; rich validation | Client-side only; library learning |
| Server actions | Progressive enhancement; secrets stay server-side | Next.js-specific |

**When NOT to use it:**
- Never rely on client validation alone.
- Do not build a form library for a three-field form.

**Rule of thumb:** **Start native; add React Hook Form when logic grows; always re-validate on the server.**
**Taught in this course:** Day 22 (React I)

---

## Card 18: Charts: Recharts vs ECharts vs D3 vs raw SVG or canvas
**Question:** Which tool turns data into a chart?
*Evidence: S*

**Where each is used (real life):**
- **Recharts** - standard dashboard charts in React (lines, bars, areas). **ECharts** - rich, large or interactive charts with many chart types. **D3** - fully custom visualisations. **Canvas** - very large datasets.

**Why you would choose it:**
- Chart libraries trade **speed of delivery** against **control**. Whatever you choose, validate the data first and give every chart a text alternative.

**How (the smallest example):**
```text
dashboard line chart        -> Recharts
100k points / maps / heatmaps -> ECharts or canvas
bespoke storytelling graphic  -> D3
```
A selection shortcut.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Recharts | Declarative, React-friendly | Limited for huge data or exotic charts |
| ECharts | Very capable and performant | Larger; configuration-heavy |
| D3 | Total control | Steep learning curve; you build everything |

**When NOT to use it:**
- D3 for a plain bar chart.
- Charts with no accessible description.

**Rule of thumb:** **Recharts by default; ECharts for scale or variety; D3 only for bespoke work.**
**Taught in this course:** Day 27 (The UI system)

---

## Card 19: Where to deploy: static host vs Vercel vs containers vs Kubernetes
**Question:** Where does this run, and what does it cost me to operate?
*Evidence: S*

**Where each is used (real life):**
- **Static host or CDN** - SPAs, docs, marketing pages. **Vercel** (or similar) - Next.js and frontend teams who want zero operations. **Containers (Docker) on a managed service** - a BFF and your FastAPI services. **Kubernetes** - many services and teams, when you need orchestration; GitOps keeps cluster state in Git.

**Why you would choose it:**
- Every step up adds **control and scale** and also **operational work**. Start with the simplest thing that meets the requirements.

**How (the smallest example):**
```text
SiteKit (static)     -> static host / CDN
Atlas (Next.js)      -> Vercel or a Docker container
BFF + FastAPI        -> containers (compose locally, a managed service in production)
many services/teams  -> Kubernetes + GitOps
```
The progression used in this course's projects.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Static / CDN | Cheapest, fastest, almost no operations | No server logic |
| Vercel-style | Great developer experience | Cost and vendor coupling at scale |
| Containers | Portable; same locally and in production | You run and monitor them |
| Kubernetes | Scale and resilience | Heavy operational burden |

**When NOT to use it:**
- Do not run Kubernetes for one small service.
- Do not host company data on a personal public account.

**Rule of thumb:** **Pick the simplest host that works; move up only when a real constraint forces you.**
**Taught in this course:** Day 25 (Docker, compose, reverse proxies and the deployment landscape)

---

## Card 20: Icons: SVG icon libraries vs inline SVG vs sprites vs icon fonts vs emoji
**Question:** How do I put icons in my UI?
*Evidence: V (accessible-name example run in Chromium)*

**Where each is used (real life):**
- **SVG icon component libraries (Lucide, Heroicons, Radix Icons)** - React apps and dashboards; tree-shaken so you ship only the icons you use.
- **Inline SVG** - one-off icons and logos you need to colour or animate with CSS.
- **SVG sprites** - static sites reusing many icons without a framework.
- **Icon fonts** - older sites; avoid for new work.
- **Emoji** - friendly in casual UIs but they render differently on every platform.

**Why you would choose it:**
- SVG is sharp at any size, takes its colour from `currentColor`, and can be labelled for screen readers. Icon fonts can fail to load, blur, and are hard to label.

**How (the smallest example):**
```html
<!-- file: icon-button.html -->
<button aria-label="Search">
  <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2">
    <circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>
  </svg>
</button>
```
An icon-only button: the button carries the accessible name, the decorative SVG is hidden from assistive technology, and `currentColor` makes the icon follow the text colour.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| SVG icon library | Consistent style; tree-shaken; typed components | A dependency; you must choose a style and stay with it |
| Inline SVG | Total control; animatable | Verbose; easy to duplicate |
| Sprite | No framework needed; cacheable | Awkward to style and to update |
| Icon font | Easy to drop in | Accessibility and loading problems; whole font for a few icons |

**When NOT to use it:**
- Never ship an icon-only button without an accessible name.
- Do not import a whole icon pack to use five icons.

**Rule of thumb:** **Tree-shaken SVG icon library; always name icon-only buttons; hide decorative icons from assistive technology.**
**Taught in this course:** Day 6 (UI craft for developers)

---

## Card 21: Image formats and delivery: JPEG vs PNG vs WebP vs AVIF vs SVG
**Question:** Which image format and loading strategy do I use?
*Evidence: S (browser support: verify on the day)*

**Where each is used (real life):**
- **JPEG** - photographs where wide support matters.
- **PNG** - screenshots and graphics that need exact pixels or transparency (large files).
- **WebP and AVIF** - modern formats that are typically much smaller than JPEG or PNG at similar quality; AVIF compresses best but is slower to encode.
- **SVG** - logos, icons, simple illustrations.
- **An image CDN that resizes automatically** - product sites serving many sizes.

**Why you would choose it:**
- Images are usually the heaviest part of a page and often the Largest Contentful Paint (LCP) element. The right format, the right size and the right loading strategy fix most image slowness.

**How (the smallest example):**
```html
<!-- file: hero.html -->
<picture>
  <source type="image/avif" srcset="hero-800.avif 800w, hero-1600.avif 1600w" sizes="(min-width: 900px) 50vw, 100vw">
  <source type="image/webp" srcset="hero-800.webp 800w, hero-1600.webp 1600w" sizes="(min-width: 900px) 50vw, 100vw">
  <img src="hero-800.jpg" width="800" height="450" alt="Dashboard showing agent runs" fetchpriority="high">
</picture>
```
`width` and `height` reserve space (no layout shift), `fetchpriority="high"` marks the likely LCP image, and below-the-fold images use `loading="lazy"`.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| JPEG / PNG | Universal support | Larger files |
| WebP / AVIF | Much smaller files | Needs fallbacks and a build step |
| SVG | Tiny and scalable | Only for vector art |
| Image CDN | Automatic sizes and formats | A service to depend on and pay for |

**When NOT to use it:**
- Do not lazy-load the largest above-the-fold image.
- Do not use PNG for photographs.

**Rule of thumb:** **Right format, right size, explicit dimensions, and priority only for the one image that is the LCP.**
**Taught in this course:** Day 30 (Reliability, performance and safe releases)

---

## Card 22: Fonts: system stack vs self-hosted web fonts vs variable fonts vs a font CDN
**Question:** Which fonts do I ship, and how?
*Evidence: S*

**Where each is used (real life):**
- **System font stack** - dashboards and desktop apps that should feel native and load instantly.
- **Self-hosted WOFF2 web fonts** - brand-specific sites.
- **Variable fonts** - one file covering many weights and widths.
- **A third-party font CDN** - convenient, but adds a request to another origin and privacy and performance trade-offs.

**Why you would choose it:**
- Fonts affect load speed (extra files), layout shift (text re-flowing when the font arrives) and brand feel. Choose the least you need.

**How (the smallest example):**
```css
/* file: fonts.css */
@font-face {
  font-family: "Inter";
  src: url("/fonts/Inter-Variable.woff2") format("woff2");
  font-weight: 100 900;
  font-display: swap;
}
body { font-family: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif; }
```
A self-hosted variable font with a system fallback stack. Use a font whose licence allows self-hosting.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| System stack | Zero download; native look | Less distinctive; differs per OS |
| Self-hosted WOFF2 | Full control; no third party | You manage files and licences |
| Variable font | Fewer files for many styles | Larger single file |
| Font CDN | Easiest | Privacy and performance cost |

**When NOT to use it:**
- Do not load more weights than you use.
- Do not hide text until the font loads.

**Rule of thumb:** **Start with the system stack; add one self-hosted variable font when the brand needs it, with `font-display: swap`.**
**Taught in this course:** Day 6 (UI craft for developers)

---

## Card 23: Error monitoring: hosted service vs self-hosted vs logs only
**Question:** How will I know when users hit bugs?
*Evidence: V (browser event capture run in Chromium)*

**Where each is used (real life):**
- **Hosted error monitoring (Sentry-style)** - most product teams: grouping, alerts, stack traces through source maps, release tracking.
- **Self-hosted** - when data must stay inside your boundary.
- **Logs only** - tiny internal tools; you find out when someone tells you.

**Why you would choose it:**
- Users rarely report errors. A grouped, de-duplicated view with the release, the stack (via source maps) and breadcrumbs lets you fix the bug that hurts most people first.

**How (the smallest example):**
```js
// file: report-errors.js
function report(payload) {
  navigator.sendBeacon('/api/client-errors', JSON.stringify({ ...payload, release: window.RELEASE }));
}
window.addEventListener('error', (e) => report({ type: 'error', message: e.message, line: e.lineno }));
window.addEventListener('unhandledrejection', (e) => report({ type: 'rejection', message: String(e.reason) }));
```
The two browser hooks every monitoring SDK is built on. Here they post to **your own** endpoint.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Hosted service | Fast setup, grouping, alerts, source maps | Data leaves your systems; cost at scale |
| Self-hosted | Data stays with you | You run and maintain it |
| Logs only | Simple | You learn about problems late, and without context |

**When NOT to use it:**
- **Never send prompts, tokens, personal or company data to an external service; scrub before sending, and for company work use only an approved service or your internal logging.**
- Do not alert on every single error; group and set thresholds.

**Rule of thumb:** **Capture errors with the release and source maps, scrub sensitive data, and alert on trends, not on every event.**
**Taught in this course:** Day 30 (Reliability, performance and safe releases)

---

## Card 24: Feature flags: configuration vs a flag service vs build-time switches
**Question:** How do I turn features on and off safely?
*Evidence: V (rollout function run in Node)*

**Where each is used (real life):**
- **Kill switches** - disable a risky integration (an optional agent tool) without a redeploy.
- **Gradual rollout** - 5%, then 50%, then 100% of users.
- **Internal previews and A/B tests** - show a feature to staff or a sample first.

**Why you would choose it:**
- A flag separates **deploying code** from **releasing a feature**, so a bad release is a toggle, not an emergency redeploy.

**How (the smallest example):**
```js
// file: flags.js
export function isOn(flags, name, userId) {
  const f = flags[name];
  if (!f || !f.enabled) return false;
  if (f.percent == null) return true;
  return hash(`${name}:${userId}`) % 100 < f.percent;
}
function hash(s) { let h = 0; for (const c of s) h = (h * 31 + c.charCodeAt(0)) >>> 0; return h; }
```
A deterministic percentage rollout: the same user always gets the same answer for the same flag.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Config or environment | Trivial; no service | Needs a redeploy or restart to change |
| Flag service | Instant changes, targeting, audit trail | A dependency and a cost; another place for outages |
| Build-time switch | Zero runtime cost | Cannot change without a new build |

**When NOT to use it:**
- Do not leave flags in the code forever; remove them after the rollout (flag debt).
- Do not use a flag to hide unfinished security-sensitive code.

**Rule of thumb:** **Use flags for risky or gradual changes, give each an owner and a removal date, and fail safe when the flag source is down.**
**Taught in this course:** Day 30 (Reliability, performance and safe releases)

---

## Card 25: Performance: what to try first
**Question:** The page is slow. Where do I start?
*Evidence: S (Core Web Vitals thresholds: verify on web.dev)*

**Where each is used (real life):**
- **Slow first screen (LCP)** - heavy hero images, late fonts, slow server response.
- **Sluggish interactions (INP)** - long JavaScript tasks and heavy event handlers.
- **Jumping layout (CLS)** - images, ads and fonts that load late without reserved space.

**Why you would choose it:**
- A few causes explain most slowness, so guessing wastes time. Google's published 'good' targets are LCP at most 2.5 s, INP at most 200 ms and CLS at most 0.1 (check web.dev for the current values).

**How (the smallest example):**
```text
1 Measure:   Lighthouse + DevTools Performance + real-user Web Vitals
2 Images:    right format and size, priority for the LCP image, explicit dimensions
3 JavaScript: ship less (code splitting, remove unused packages), break up long tasks
4 Network:   cache headers, compression, preload only what you need, CDN
5 Server:    cache data, stream HTML, fix slow API calls
6 Measure again; stop when it is good enough
```
A fixed order of attack: measure, fix the biggest cause, measure again.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| Code splitting | Less JavaScript up front | More requests; loading states |
| Server rendering / streaming | Faster first paint | Server cost and complexity |
| Caching and a CDN | Fast repeat views; cheaper | Stale data and invalidation |
| Virtualised lists | Handles huge lists | More code; accessibility care |
| Memoisation | Avoids repeated work | Only helps where profiling shows it matters |

**When NOT to use it:**
- Do not optimise before profiling.
- Do not trade features or accessibility for a perfect Lighthouse score.

**Rule of thumb:** **Measure, fix the single biggest cause, measure again.**
**Taught in this course:** Day 30 (Reliability, performance and safe releases)

---

## Card 26: Routing: React Router vs TanStack Router
**Question:** Which client-side router should a React single-page app use?
*Evidence: S (APIs checked against the TanStack Router documentation and quick reference, and the React Router v7 library-mode API, on 8 Dec 2026; the examples were not executed here)*

**Where each is used (real life):**
- **React Router** - the long-standing default for React apps, and the router of the Remix family (v7 merged Remix into React Router). Very likely in an existing codebase.
- **TanStack Router** - newer React apps that want type safety end to end: typed path params, typed search params and typed links. AgentDesk's validation console uses it, with file-based routes.

**Why you would choose each:**
- React Router: the largest community and the most examples; simple to start; grows into a full framework (its framework mode) when you need server rendering.
- TanStack Router: the search string becomes **typed, validated state** (`validateSearch`), so filters and pages in the URL are safe to read; links to routes that do not exist fail at compile time; guards run in `beforeLoad` before a route renders; it pairs naturally with TanStack Query.

**How (the smallest example):** the same screen, "show failed jobs", with its filter in the URL.
```tsx
// React Router v7, library mode
import { createBrowserRouter, useSearchParams } from "react-router";

function Jobs() {
  const [params, setParams] = useSearchParams();
  const status = params.get("status") ?? "all";   // always a string: you parse and check it yourself
  return <button onClick={() => setParams({ status: "failed" })}>Show failed (now: {status})</button>;
}
export const router = createBrowserRouter([{ path: "/jobs", element: <Jobs /> }]);
```
```tsx
// TanStack Router, file-based: this file is src/routes/jobs.tsx, and the plugin writes routeTree.gen.ts
import { createFileRoute, redirect, useNavigate } from "@tanstack/react-router";
import { z } from "zod";

export const Route = createFileRoute("/jobs")({
  validateSearch: z.object({ status: z.enum(["all", "failed"]).optional() }),
  beforeLoad: ({ context }) => {
    if (!context.session) throw redirect({ to: "/login" });   // context is typed by the root route
  },
  component: Jobs,
});

function Jobs() {
  const { status = "all" } = Route.useSearch();       // typed: "all" | "failed"
  const navigate = useNavigate({ from: Route.fullPath });
  return <button onClick={() => navigate({ search: { status: "failed" } })}>Show failed (now: {status})</button>;
}
```
The difference in one line: React Router hands you the search string as text; TanStack Router hands you a typed, validated object.

**Pros and cons:**

| Option | Pros | Cons |
|---|---|---|
| React Router (library mode) | Biggest community; simple start; a path to framework mode and server rendering | Search params are untyped strings; links are not checked at compile time |
| TanStack Router | Typed params, search and links; `validateSearch`; `beforeLoad` guards; works hand in hand with TanStack Query | Newer, smaller community; a build plugin and a generated file; more concepts up front |
| A framework's router (Next.js, Remix) | Routing, data loading and server rendering in one | Ties you to that framework (Days 34 to 36) |

**When NOT to use it:**
- Do not switch an existing app's router without a real reason: both are good, and a migration touches every link.
- Do not use TanStack Router's generated file as a place to edit: `routeTree.gen.ts` is rewritten by the plugin.
- Do not treat a route guard as security in either router: the server must still check every request (Day 24).

**Rule of thumb:** **Use the router the codebase already has. For a new app with a lot of state in the URL, choose TanStack Router; when you expect to grow into server rendering, choose React Router or a framework.**
**Taught in this course:** Day 26 (React III: routing, server-state data layer, uploads and client auth); built with TanStack Router on Day 31

---
