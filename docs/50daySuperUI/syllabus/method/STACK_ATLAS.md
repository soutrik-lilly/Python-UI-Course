# Stack Atlas: which combination, for which job

**Why this file exists.** Knowing each tool is half of the skill. The other half is judgement: which *combination* fits which application, and why. React with TanStack Router and Tailwind is right for an internal console like AgentDesk and wrong for a marketing site. A senior engineer is defined less by knowing React than by knowing when not to use it. Every week of the bootcamp has a **mix-and-match drill** (`WEEKS.md`): build the same thing in two or three combinations, then write a decision record (section 6).

## 1. Before choosing: the questions a senior engineer asks
1. **Who uses it, and where?** The public on phones (first load matters), staff on laptops (density matters), or the user's own computer (desktop, offline).
2. **Is it content or an application?** Content is read (a menu, a blog, docs). An application is used (forms, tables, live state). Content wants HTML from the server; applications want a client framework.
3. **Does a search engine need to read it?** Yes means server rendering or static pages. No (behind a login) means a single-page app is fine.
4. **How live is the data?** Static, refreshed every few seconds (polling), pushed one way (SSE), or two-way (WebSocket).
5. **What must it touch on the machine?** Files, the system tray, notifications, a local Python process: then the browser is not enough (Electron or Tauri).
6. **What already exists?** An existing codebase, a team's skills, the company's platform. **The best stack is often the one already in use.**
7. **How long will it live, and who maintains it?** A prototype for a demo, or a product for years. Types, tests and structure pay off over time.

## 2. The layers, and the realistic options for each

| Layer | Options | Choose it when | Avoid it when |
|---|---|---|---|
| **Structure** | HTML; templates on the server (Jinja); JSX (React); Vue templates | always HTML underneath; templates when the server renders; JSX or Vue when the UI is a client application | - |
| **Styling** | plain CSS; CSS Modules; **Tailwind**; CSS-in-JS; a component library's own styles (MUI) | plain CSS for content pages and emails; Tailwind for component-based apps (consistent tokens, no naming); CSS Modules when a team prefers semantic classes but needs isolation | mixing two styling systems in one app (Tailwind plus MUI's own) |
| **Behaviour** | none; vanilla JavaScript; htmx or Alpine; **React**; Vue; Svelte | none for pure content; vanilla for a widget; htmx and Alpine for server-rendered pages with a little interactivity; React or Vue for real applications | a framework for a page that only needs a menu toggle |
| **Language** | JavaScript; **TypeScript** | TypeScript for anything that lives longer than a week or has more than one file; JavaScript for a quick script | turning off `strict`, or using `any` to silence errors |
| **Rendering** | client-side single page (Vite); server rendering (SSR); static generation (SSG); incremental regeneration (ISR); islands (Astro) | single page behind a login; SSR when content is personal and must be indexed; SSG for content that changes rarely; islands for content sites with a few interactive parts | SSR for an internal tool (cost with no benefit) |
| **Routing** | React Router; **TanStack Router**; the framework's own router (Next.js, Vue Router) | React Router when it is already there or you may grow into its framework mode; TanStack Router for typed URL state; the framework router inside that framework | a second router inside Next.js |
| **Server data** | `fetch` in `useEffect`; **TanStack Query**; SWR; React Server Components and server actions | Query for anything with caching, polling or mutations; SWR in codebases that use it; server components inside Next.js | hand-written `fetch` + `useEffect` for more than one simple call |
| **Client state** | `useState`; `useReducer`; Context; **Zustand**; the URL; Pinia (Vue) | local state first; the URL for filters and pages; Zustand when several distant components share client state (Apopax's stream); Context for rarely changing values (theme, user) | putting server data into Zustand or Context (it duplicates the Query cache) |
| **Forms** | native HTML forms; React Hook Form; TanStack Form; server actions; **Zod** for validation | native for simple forms; React Hook Form or TanStack Form for complex ones; Zod everywhere input crosses a boundary | validating only in the browser |
| **Tables** | a hand-made table; **TanStack Table**; a data-grid product | hand-made for under ten rows and no sorting; TanStack Table for sorting, filtering and paging with your own styling | a heavy grid product for a simple list |
| **Server between UI and services** | none (call the service directly); **an Express BFF**; Next.js route handlers or server actions; FastAPI serving the UI | a BFF when there are tokens to hide, several services to combine, or identity to forward (AgentDesk); Next's handlers inside a Next app | two BFFs in one app (Next server actions *and* an Express BFF) |
| **Live data** | polling; **SSE**; WebSocket | polling every few seconds for dashboards (AgentDesk: 15 s); SSE for a one-way stream (Apopax, logs); WebSocket for two-way, low-latency talk (chat with typing, collaboration) | WebSocket for a one-way feed |
| **Identity** | cookie sessions via a BFF; OIDC with PKCE; identity injected by a proxy (AgentDesk) | cookie sessions for your own app; PKCE for a single page talking to an identity provider; proxy identity behind a corporate gateway | tokens in `localStorage` (readable by any injected script) |
| **Delivery** | a static host; containers; Electron; Tauri; a PWA | static for SPAs and static sites; containers for anything with a server; Electron for a desktop app with a Node or Python sidecar; Tauri when install size matters and Rust is acceptable; a PWA when an installable web app is enough | Electron for something a PWA could do |
| **Testing** | Vitest; Testing Library; MSW; Playwright | Vitest for logic; Testing Library for components; MSW to fake the network; Playwright for whole flows | only end-to-end tests (slow and fragile) or only unit tests (miss integration bugs) |

**File types, which confuse everyone at first:** `.js` (JavaScript); `.mjs` (JavaScript that is always an ES module); `.ts` (TypeScript, no JSX); `.tsx` (TypeScript **with** JSX: React components); `.d.ts` (type declarations only, no code); `.vue` (a Vue single-file component). A generic arrow function in a `.tsx` file needs `<T,>` because `<T>` alone reads as a JSX tag.

## 3. Ten recipes: the application, the stack, and why

| # | Application | The stack | Why | Rejected, and why | The sign you chose wrong |
|---|---|---|---|---|---|
| 1 | **A marketing or brochure site** (Corner Cup's public pages) | HTML + CSS or Tailwind, static; Astro if it grows into many content pages | fastest first load, perfect for search engines, almost nothing to break | a React single page: slow first load, needs extra work for SEO | you are writing `useEffect` to show text |
| 2 | **A content site with a little application** (Atlas: blog, docs, a dashboard page) | Next.js (static and server rendering) + Tailwind + MDX | content is indexed; the dashboard page is still React | a plain single page (SEO), a hand-made static generator (time) | most pages need a login: it is really an app (recipe 3) |
| 3 | **An internal operations console** (AgentDesk, Pulse) | Vite + React + TypeScript + TanStack Router, Query and Table + Tailwind + shadcn or Radix + an Express BFF + Docker | many dense screens, typed URL state, caching and polling, tokens kept off the browser | Next.js (no SEO need, more server to run), plain JavaScript (too many screens) | you are fighting the router for URL state, or copying fetch logic between screens |
| 4 | **A streaming chat or agent interface** (Agent Console, Apopax's chat) | React + TypeScript + Zustand for the live conversation + TanStack Query for history + SSE through a BFF, read with a `fetch` reader | tokens arrive one by one; a store shares them; the BFF hides the service | WebSocket (more to run for a one-way stream); `EventSource` (cannot send a POST body) | the reply appears all at once (something is buffering) |
| 5 | **A desktop assistant** (Apopax) | Electron + React + TypeScript + a supervised Python sidecar, packaged with electron-builder | full OS access (tray, notifications, files) and your Python agent runs locally | Tauri (would need Rust; smaller install), a PWA (no sidecar, little OS access) | the app works in development and shows a white window when packaged (`base: './'`) |
| 6 | **A form-heavy business app** (requests, approvals) | React + React Hook Form or TanStack Form + Zod + TanStack Query; or FastAPI + Jinja + htmx for a small team with Python strength | complex validation, many fields, server round trips | hand-written state for every field | validation rules are duplicated and drift between browser and server |
| 7 | **A widget embedded in other people's pages** | vanilla TypeScript or a Web Component | small, isolated, no clash with the host page's framework | React (heavy, may conflict with the host's React version) | the host page's styles break your widget (use shadow DOM) |
| 8 | **A prototype in a few hours** | FastAPI + Jinja + htmx and Alpine (your Python strength); or Vite's React template | speed; no build complexity on the Python route | a full production stack (days of setup) | the prototype becomes the product without being rebuilt |
| 9 | **A live dashboard** (orders, monitoring) | React + TanStack Query with polling or SSE + a chart library | numbers refresh on their own; the cache avoids flicker | WebSocket unless two-way; re-fetching everything by hand | the browser tab keeps polling while hidden (use `refetchIntervalInBackground: false`) |
| 10 | **A team that already uses Vue** | Vue 3 + Pinia + Vue Router + the same TanStack Query and Zod | the same patterns as React in another framework; the existing team's skills | rewriting in React because you prefer it | you are translating React habits line by line (Vue's reactivity works differently) |

## 4. Combinations that clash, or need care
- **TanStack Router inside Next.js:** no. Next.js has its own router; use one.
- **Tailwind plus a component library with its own styling engine (MUI):** two styling systems fighting over the same elements. Choose shadcn or Radix with Tailwind, or MUI alone.
- **Server data in Zustand or Context:** a second copy of what TanStack Query already caches, and it goes stale. Keep server data in Query, client-only state in Zustand.
- **Server rendering plus `window` or `localStorage` during render:** hydration errors. Read them in an effect, after the page has loaded.
- **SSE plus compression or a buffering proxy:** the stream arrives in lumps or all at once. No compression on the stream; `X-Accel-Buffering: no`.
- **Electron loading remote content without context isolation:** a security hole. Keep `contextIsolation` on and expose only a narrow preload API.
- **Tokens in `localStorage`:** any injected script can read them. Prefer cookie sessions through a BFF (Card 13).
- **Next.js server actions plus a separate Express BFF:** two backends-for-frontends. Pick one.
- **Two data layers in one app** (SWR in some screens, Query in others): pick one per app.
- **Vite `base` and the router's `basepath` disagreeing** when the app lives under a sub-path (`/validation`): blank pages or broken links in production only.

## 5. How the combinations are practised
Every week's drill in `WEEKS.md` names the comparison. The rule is always the same: **build the same small thing in each combination, by hand, then decide.** You learn more about TanStack Query from writing the same screen with `useEffect` first than from any explanation.

## 6. The decision record (write one per drill, in your journal)
```
Decision: <what was chosen>
Context: <who uses it, where it runs, what already exists, the constraints>
Options considered: <two or three, each with one line on its cost>
Decision and reason: <the choice, in two sentences>
What it costs us: <the trade-off we accept>
When we would change it: <the signal that would make us choose differently>
```
**At graduation** (Week 15, the explain-back): you are given an application you have not seen and have ten minutes to choose and defend a stack, layer by layer, using this atlas.
