# Days 1-10: The Web Layer and JavaScript

Read `SYLLABUS_00_README_DESIGN.md` first for the method, tiers and daily template.

---

## Day 1 - How the web works + semantic HTML
**Fri 27 Nov 2026 | 2 h | Phase 1 - The Web Layer**

**Time plan:** Learn 74 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 1 min
**Why today:** Everything later (CORS, streaming, proxies, accessibility) rests on one accurate picture of browser, HTTP and the DOM.
**Needs first:** none (you know basic HTML)

**You will be able to:**
- Trace a page load from URL to pixels
- Read any request/response in the Network tab
- Write accessible, semantic HTML for a form-driven page

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 1.1 | C | Navigation pipeline: DNS, TCP/TLS, HTTP request/response, HTML parse, render |
| 1.2 | C | HTTP vocabulary: methods, status classes (2xx/3xx/4xx/5xx), headers, body |
| 1.3 | C | Origin = scheme + host + port; client vs server vs BFF vs API |
| 1.4 | C | DevTools: Elements, Network (waterfall, headers, payload, timing), Console, Sources breakpoints |
| 1.5 | C | Document skeleton: doctype, head (charset, viewport, title), body |
| 1.6 | C | Semantic landmarks: header, nav, main, aside, section, article, footer; heading outline |
| 1.7 | W | Text, lists, links (rel), images (alt), button vs div vs a |
| 1.8 | C | Forms: form, label+for, input types, textarea, name/value, required, submit behaviour, Enter-to-submit |
| 1.9 | C | Accessibility core: accessible name, roles, tab order, focus, alt text, landmarks |
| 1.10 | W | ARIA: aria-label, aria-live, aria-expanded (native first, ARIA second) |
| 1.11 | A | data-* attributes; meta tags; favicon |
| 1.12 | A | tables, details/summary, dialog element |

**Lab:** Build AgentDesk/index.html: header, history sidebar, message list, composer form.
**Deliverable / done-when:** index.html passes the W3C validator and Lighthouse accessibility audit with no critical issues.

**Self-test (answer without notes):**
1. What requests happen between typing a URL and first paint?
2. Why is <div onclick> worse than <button>?
3. What makes two URLs the same origin?

**Classic mistakes:**
- Using placeholder as a label
- Skipping heading levels for visual size

---

## Day 2 - CSS core + Flexbox
**Sat 28 Nov 2026 (weekend) | 4 h | Phase 1 - The Web Layer**

**Time plan:** Learn 89 min (of 155 available) | Lab 70 min | Self-test and retrieval 15 min | Slack 66 min
**Why today:** Flexbox is the tool for every row/column in a chat UI; the scrolling-container rules here are the #1 layout bug source.
**Needs first:** Day 1

**You will be able to:**
- Predict which rule wins in the cascade
- Build any one-dimensional layout in Flexbox
- Make a flex child scroll correctly

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 2.1 | C | Selectors: type, class, id, attribute, descendant, child, sibling |
| 2.2 | C | Pseudo-classes (:hover :focus :focus-visible :disabled :not :is) and pseudo-elements (::before ::after) |
| 2.3 | C | Cascade: origin, importance, specificity arithmetic, source order; inheritance |
| 2.4 | C | Box model: content/padding/border/margin; box-sizing: border-box; margin collapse; display values |
| 2.5 | C | Units: px, rem, em, %, vw/vh/dvh, ch; when to use which |
| 2.6 | C | Typography: font stacks, size scale, weight, line-height, text-overflow, line-clamp |
| 2.7 | C | Colour (hex/rgb/hsl), opacity, contrast; custom properties (--x, var(), fallback, scoping) |
| 2.8 | C | Flexbox model: main/cross axis, direction, justify-content, align-items, align-self, gap, wrap |
| 2.9 | C | flex-grow/shrink/basis, flex:1, min-width:0 trap, centring anything |
| 2.10 | C | Overflow and scroll containers; height chain; min-height:0 so a flex child can scroll |
| 2.11 | W | position: relative/absolute/fixed/sticky; z-index and stacking contexts |
| 2.12 | W | Borders, radius, shadows; never remove outline without a replacement |
| 2.13 | A | CSS reset vs normalize; logical properties |

**Lab:** Style AgentDesk: pinned header, scrolling message list, composer pinned to bottom (the classic flex-column + min-height:0 layout).
**Deliverable / done-when:** Chat page layout works at any height; the list scrolls, the composer never moves.

**Self-test (answer without notes):**
1. Compute the specificity of #a .b:hover and of div p.
2. Why does a flex child refuse to scroll until min-height:0?
3. When does margin collapse happen?

**Classic mistakes:**
- Using px everywhere (breaks user font-size settings)
- height:100vh on mobile (use dvh)

---

## Day 3 - CSS Grid, responsive design, theming
**Sun 29 Nov 2026 (weekend) | 4 h | Phase 1 - The Web Layer**

**Time plan:** Learn 65 min (of 155 available) | Lab 70 min | Self-test and retrieval 15 min | Slack 90 min
**Why today:** Grid handles the 2-D app shell; responsive and theme tokens are decided once here and reused by every later component.
**Needs first:** Day 2

**You will be able to:**
- Choose Flexbox vs Grid correctly
- Make a layout work from 360 px to 1440 px
- Ship light/dark themes without a flash

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 3.1 | C | Grid: tracks, fr, repeat(), minmax(), auto-fit/auto-fill, gap |
| 3.2 | C | Placement: grid-template-areas, line numbers, span, implicit grid |
| 3.3 | C | Decision rule: Flexbox for one axis, Grid for two |
| 3.4 | C | Responsive foundations: viewport meta, mobile-first, min-width media queries, breakpoints |
| 3.5 | C | Fluid sizing: clamp(), min(), max() |
| 3.6 | C | Theming: color-scheme, prefers-color-scheme, [data-theme] with custom properties, avoiding a flash on load |
| 3.7 | W | Responsive media: max-width:100%, object-fit, aspect-ratio |
| 3.8 | W | Transitions, transforms, keyframes; prefers-reduced-motion |
| 3.9 | W | Scroll: scroll-behavior, overscroll-behavior, sticky |
| 3.10 | W | Container queries |
| 3.11 | A | @layer, native nesting, :has(), subgrid |

**Lab:** Responsive shell: sidebar + chat on desktop, off-canvas drawer on mobile; light/dark toggle.
**Deliverable / done-when:** No horizontal scroll at 360 px; theme persists across reload.

**Self-test (answer without notes):**
1. When would you pick Grid over Flexbox?
2. What does clamp(1rem, 2vw, 1.5rem) do?
3. Why define colours as custom properties?

**Classic mistakes:**
- Desktop-first media queries (max-width cascades)
- Hard-coded colours that make dark mode a rewrite

---

## Day 4 - Checkpoint: the finished static UI
**Mon 30 Nov 2026 | 2 h | Phase 1 - The Web Layer**

**Time plan:** Learn 44 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 31 min
**Why today:** A polished static UI is the contract every later day builds behaviour onto; this day also fixes your Git and accessibility habits.
**Needs first:** Days 1-3

**You will be able to:**
- Finish a production-quality static screen
- Pass a keyboard-only and contrast audit
- Work in small Git commits

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 4.1 | C | Component thinking in plain CSS: naming, shallow selectors, one responsibility per class |
| 4.2 | C | Chat visuals: user/assistant bubbles, avatars, timestamps, code block, typing indicator (CSS animation) |
| 4.3 | C | Interaction states: hover, focus-visible, active, disabled; empty, loading, error visuals |
| 4.4 | C | Accessibility pass: keyboard path, visible focus, WCAG AA contrast (4.5:1), reduced motion |
| 4.5 | W | Git workflow: init, branch, small commits, review your own diff, .gitignore |
| 4.6 | W | Browser support research: MDN compat tables, Can I use |
| 4.7 | W | Lighthouse and axe basics |

**Lab:** Finish every static state of AgentDesk (empty chat, long message, error banner, mobile).
**Deliverable / done-when:** Tag v0.1-static; Lighthouse accessibility 95+; fully keyboard-operable.

**Self-test (answer without notes):**
1. How do you check text contrast?
2. Which states must every button have?
3. Why commit small and often?

**Classic mistakes:**
- Removing focus outlines
- One giant commit at the end

---

## Day 5 - JavaScript core: values, scope, functions, closures
**Tue 01 Dec 2026 | 2 h | Phase 2 - JavaScript**

**Time plan:** Learn 73 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 2 min
**Why today:** Every framework concept later (hooks, effects, stale state) is a scope-and-closure concept in disguise.
**Needs first:** none

**You will be able to:**
- Predict type coercion and equality results
- Explain scope, hoisting and closures with examples
- Write small pure functions

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 5.1 | W | Running JS: browser console, <script type=module>, Node REPL; what an engine does |
| 5.2 | C | const/let (var avoided); naming; reassignment vs mutation |
| 5.3 | C | Primitive types, typeof, NaN, floating point (0.1+0.2) |
| 5.4 | C | Coercion and equality: ===, truthy/falsy list, == pitfalls, explicit Number()/String()/Boolean() |
| 5.5 | C | Operators: arithmetic, %, **, logical, ??, ?., ternary, compound assignment |
| 5.6 | W | Control flow: if/else, switch, for, for...of, while, break/continue (same ideas as Python) |
| 5.7 | C | Functions: declarations, expressions, arrows, defaults, rest; functions as values |
| 5.8 | C | Scope: block/function/global, shadowing, hoisting and the temporal dead zone |
| 5.9 | C | Closures: what a function remembers; counter and factory examples |
| 5.10 | W | Strings and template literals; common string methods |
| 5.11 | W | Dates and Intl.DateTimeFormat for display |
| 5.12 | A | strict mode, IIFE, labels |

**Lab:** utils module: formatTime (Intl), truncate, clamp, slugify, plus a closure-based counter.
**Deliverable / done-when:** Helpers pass a console test file you wrote; you can explain each closure aloud.

**Self-test (answer without notes):**
1. What does a for-loop with var and setTimeout print, and why?
2. What is the difference between null and undefined?
3. Why is const not immutability?

**Classic mistakes:**
- Loop-variable closure bug (var)
- Comparing with == and trusting the result

---

## Day 6 - Objects, arrays, immutability, modules
**Wed 02 Dec 2026 | 2 h | Phase 2 - JavaScript**

**Time plan:** Learn 65 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 10 min
**Why today:** React state is immutable updates over objects and arrays; this day is the single biggest prerequisite for React.
**Needs first:** Day 5

**You will be able to:**
- Transform data with map/filter/reduce
- Update objects and arrays without mutating
- Split code into ES modules

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 6.1 | W | Objects: literals, shorthand, computed keys, dot vs bracket, methods (like dicts) |
| 6.2 | C | Value vs reference; mutation; shallow vs deep copy; structuredClone; Object.freeze |
| 6.3 | C | Destructuring (nested, defaults, rename), rest and spread |
| 6.4 | C | Arrays: mutating (push/splice/sort) vs non-mutating (map/filter/slice/toSorted) |
| 6.5 | C | Array methods: map, filter, find, findIndex, some, every, reduce (trace it by hand), flat, flatMap, includes, join |
| 6.6 | W | Object utilities: keys/values/entries/fromEntries; for...in vs for...of |
| 6.7 | C | Immutable update patterns: add, update by id, remove |
| 6.8 | W | Map and Set: when they beat objects/arrays |
| 6.9 | W | JSON: stringify/parse, what does not serialise, safe parsing |
| 6.10 | C | ES modules: named/default exports, import paths, live bindings |
| 6.11 | A | Recursion, Symbol, prototypes |

**Lab:** AgentDesk message model in modules: addMessage, editMessage, removeMessage, groupByDay - all non-mutating.
**Deliverable / done-when:** Functions never mutate their input (proved with Object.freeze in tests).

**Self-test (answer without notes):**
1. Why does [...arr] not protect nested objects?
2. Trace reduce on [1,2,3] with initial value 10.
3. Why does sort() surprise people?

**Classic mistakes:**
- Mutating state then wondering why the UI did not update
- Treating JSON.parse output as trusted

---

## Day 7 - DOM and events
**Thu 03 Dec 2026 | 2 h | Phase 2 - JavaScript**

**Time plan:** Learn 73 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 2 min
**Why today:** Even though React will hide the DOM, event flow, delegation and observers explain how frameworks and chat scrolling really work.
**Needs first:** Days 5-6

**You will be able to:**
- Build interactivity with plain DOM APIs
- Use event delegation correctly
- Prevent XSS in rendering code

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 7.1 | C | DOM tree; nodes vs elements; document and window |
| 7.2 | C | Selecting: querySelector(All), closest, matches; NodeList vs array |
| 7.3 | C | Creating and updating: createElement, append/remove, textContent vs innerHTML (how XSS works) |
| 7.4 | W | Attributes, classList, dataset, style, ARIA toggles |
| 7.5 | C | Events: addEventListener, event object, target vs currentTarget, bubbling vs capture, preventDefault |
| 7.6 | C | Event delegation and why it works |
| 7.7 | C | Key events: click, input, change, submit, keydown (Enter vs Shift+Enter), focus/blur, scroll; passive listeners |
| 7.8 | W | Forms in JS: FormData, validity, disabling during submit |
| 7.9 | W | Web storage: localStorage/sessionStorage with JSON; cookies at concept level |
| 7.10 | W | IntersectionObserver, ResizeObserver, MutationObserver |
| 7.11 | W | Timers; requestAnimationFrame; debounce and throttle |
| 7.12 | W | Clipboard API; scrollIntoView; scroll-to-bottom only when the user is already at the bottom |
| 7.13 | A | Custom events; Shadow DOM and web components |

**Lab:** Make AgentDesk interactive without a network: send, render, edit, delete, auto-scroll, draft persistence.
**Deliverable / done-when:** Draft survives reload; scrolling up is never hijacked by new messages.

**Self-test (answer without notes):**
1. Why does a listener on the list catch clicks on items added later?
2. textContent vs innerHTML: which is safe for user text and why?
3. What is the difference between target and currentTarget?

**Classic mistakes:**
- Using innerHTML with model or user text
- Attaching a listener per list item

---

## Day 8 - Async JavaScript, fetch, CORS
**Fri 04 Dec 2026 | 2 h | Phase 2 - JavaScript**

**Time plan:** Learn 73 min (of 75 available) | Lab 35 min | Self-test and retrieval 10 min | Slack 2 min
**Why today:** Every real feature is a network call; this day makes async order, errors and CORS predictable instead of mysterious.
**Needs first:** Days 5-7

**You will be able to:**
- Predict async execution order
- Call an API with correct error handling and cancellation
- Explain and resolve a CORS error

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 8.1 | C | Sync vs async; call stack, Web APIs, task queue, microtask queue; the event loop traced |
| 8.2 | W | Callbacks and callback hell (why promises exist) |
| 8.3 | C | Promises: states, then/catch/finally, chaining, error propagation, unhandled rejection |
| 8.4 | C | async/await as sugar over promises; try/catch; sequential vs parallel; the await-in-forEach trap |
| 8.5 | W | Promise.all, allSettled, race, any (like asyncio.gather) |
| 8.6 | C | fetch: method, headers, body, JSON in/out, response.ok vs network failure, status handling, credentials |
| 8.7 | W | REST conventions and status codes; idempotency |
| 8.8 | C | CORS: same-origin policy, preflight, why the browser blocks, who fixes it, proxy as the alternative |
| 8.9 | C | Cancellation and timeouts: AbortController, AbortSignal.timeout |
| 8.10 | C | UI states for async: idle/loading/success/error; preventing double submit; stale-response races |
| 8.11 | W | Retry with backoff; request deduping; polling vs push |
| 8.12 | A | WebSockets vs SSE vs long-poll; XHR |

**Lab:** Wire AgentDesk to a stub /echo endpoint with loading, error and cancel.
**Deliverable / done-when:** Pulling the network cable produces a clear error UI, not a frozen spinner.

**Self-test (answer without notes):**
1. Order of: sync log, setTimeout 0, Promise.then?
2. What does fetch resolve with on a 500?
3. Who sends the CORS headers, browser or server?

**Classic mistakes:**
- Assuming fetch rejects on HTTP errors
- Awaiting independent calls one after another

---

## Day 9 - Streaming: generators, Web Streams, SSE
**Sat 05 Dec 2026 (weekend) | 4 h | Phase 2 - JavaScript**

**Time plan:** Learn 97 min (of 155 available) | Lab 70 min | Self-test and retrieval 15 min | Slack 58 min
**Why today:** Streaming tokens is the defining feature of an agent UI; getting buffering and cancellation right is what separates a demo from a product.
**Needs first:** Days 5-8

**You will be able to:**
- Write an SSE parser as an async generator
- Handle split chunks and multi-byte characters
- Render and cancel a live stream

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 9.1 | C | Why stream: time-to-first-token UX; chunked transfer encoding |
| 9.2 | C | SSE wire format: data lines, blank-line delimiter, event/id/retry, comments, [DONE] convention |
| 9.3 | C | Iterator and iterable protocols; for...of |
| 9.4 | C | Generators: function*, yield, next(), lazy and infinite sequences |
| 9.5 | C | Async generators and for await...of |
| 9.6 | C | Web Streams: ReadableStream, getReader().read() loop, locking, TransformStream, backpressure at concept level |
| 9.7 | C | Bytes vs text: Uint8Array; TextDecoder with {stream:true}; UTF-8 characters split across chunks |
| 9.8 | C | Buffer accumulation: chunk is not message; split on newline, keep the tail |
| 9.9 | C | Safe parsing: JSON.parse guarded, skip malformed events |
| 9.10 | C | Rendering tokens safely: text nodes, textContent, throttled updates |
| 9.11 | C | Stop generation: AbortController mid-stream; handling AbortError |
| 9.12 | W | EventSource vs fetch streaming (why chat uses POST fetch) |
| 9.13 | W | Resume concept: cursor/offset, Last-Event-ID |
| 9.14 | A | Proxy buffering and compression gotchas |

**Lab:** Write parseSSE(body) as an async generator with tests; render a mock streaming endpoint live; add Stop.
**Deliverable / done-when:** Tests pass for: event split over 3 chunks, UTF-8 split, CRLF, malformed JSON, [DONE].

**Self-test (answer without notes):**
1. Why can a chunk contain half an event?
2. What does {stream:true} protect against?
3. How do you cancel a fetch stream cleanly?

**Classic mistakes:**
- Assuming one chunk equals one message
- Forgetting to release the reader lock

---

## Day 10 - Tooling, JS wrap-up, vanilla-JS checkpoint
**Sun 06 Dec 2026 (weekend) | 4 h | Phase 2 - JavaScript**

**Time plan:** Learn 84 min (of 155 available) | Lab 70 min | Self-test and retrieval 15 min | Slack 71 min
**Why today:** Before frameworks you need the toolchain; this day also exposes the real CORS wall that motivates the backend layer.
**Needs first:** Days 1-9

**You will be able to:**
- Set up and run a Vite + npm project
- Stream a real agent answer into your own page
- Explain why direct browser-to-agent calls fail

**Syllabus** (C = master it, W = working knowledge with docs, A = aware it exists)

| # | Tier | Topic |
|---|---|---|
| 10.1 | C | Node.js: what it is; installing via a version manager; Node vs browser APIs; Node 26 is the current LTS (verified Nov 2026), Node 20 is end-of-life |
| 10.2 | C | npm: package.json, dependencies vs devDependencies, semver ranges, lockfile, scripts, npx |
| 10.3 | C | Your org's registry: npm via Lilly Artifactory (.npmrc), never the public registry |
| 10.4 | C | Supply-chain hygiene: pin, audit, be wary of postinstall scripts |
| 10.5 | C | Vite: dev server and HMR, index.html entry, env vars (VITE_ prefix means public), proxy, build, preview |
| 10.6 | C | Linting and formatting (Biome or ESLint+Prettier); pre-commit |
| 10.7 | C | Secrets: .env, .gitignore, never in the client bundle |
| 10.8 | C | Integration: point AgentDesk at your real FastAPI agent; read the CORS failure correctly |
| 10.9 | W | this (four rules plus arrows), call/apply/bind |
| 10.10 | W | Classes: constructor, extends/super, #private, getters/setters, instanceof |
| 10.11 | W | Errors: throw, try/catch/finally, custom Error subclasses |
| 10.12 | W | Debugging: breakpoints, console methods, source maps, network throttling |
| 10.13 | W | Basic performance: Lighthouse, bundle size awareness |

**Lab:** Move AgentDesk into a Vite project and stream a real answer from your FastAPI agent (temporary Vite proxy).
**Deliverable / done-when:** Real tokens from your agent appear one by one. Checkpoint 1.

**Self-test (answer without notes):**
1. Why does Vite expose only VITE_-prefixed variables?
2. What does a lockfile guarantee?
3. Why does the browser block your first direct call?

**Classic mistakes:**
- Committing .env
- Putting an API key in client code

---
