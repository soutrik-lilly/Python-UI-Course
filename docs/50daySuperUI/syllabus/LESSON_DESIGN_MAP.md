# Lesson Design Map - how each of the 50 days is taught
Generated from `audit/teach_design.py` and joined to the schedule. Method and rules: `TEACHING_CHARTER.md`. Each day opens its syllabus page with the same block.

## Working rules for every day (added 29 Nov 2026; read before starting any day)
This map is the **author's** planning document, so the design words below (archetype, spine, hook) are fine here. They never appear in the learner's files (Charter rule R1). Before writing a day, follow these, which come from `TEACHING_CHARTER.md` sections 0A and 0B:

1. **Research first, and write it down.** Write `RESEARCH_NOTES.md` for the day: primary sources fetched that day, at least three good articles (engineering blogs, documentation, credible Medium or dev.to posts), at least two real open-source projects that apply the topic (note repo, file, what it shows), and real public incidents or post-mortems. Record what was taken and what was rejected, and why.
2. **Pick the story.** One scenario, named people, one mystery thread that is planted early, parked in the middle and solved in the last part. Use the research incidents to make it real.
3. **Spend the effort on the material.** Roughly 70% on research, explanations, definitions, real examples, applications and exercises; 20% on re-reading against the reader rules; **no more than 10% on running code.**
4. **Check code in proportion.** Simple code is checked by reading it. Run only code that is vital to the learner **and** complex or risky (networking, security, concurrency, databases, build tools, browser behaviour you are unsure of), or whose output will be shown as real. Never build a lab, mock server or validator for simple material. Never show an output that was not captured.
5. **Make it applied.** Every concept answers: where is it used in real systems (name real products, frameworks or projects), what breaks without it, what a professional does differently from a beginner, and what an interviewer might ask. Exercises are realistic situations, not drills.
6. **Use the templates** (`TEACHING_CHARTER.md`, Appendix A) for concept sections, exercises, the story and the research notes, and add good examples to `EXAMPLE_BANK.md` for later days to reuse.
7. **Deliver into the learner's folder**, run `lesson_lint.py`, and compare the learner's pasted output with the lesson (use their real output where it differs).

For each day below, the layers are the order of ideas to teach; in the learner's lesson they become the parts of the story.

## Archetypes
| ID | Archetype |
|---|---|
| A1 | Journey and protocol |
| A2 | Declarative markup and meaning |
| A3 | Visual and spatial system |
| A4 | Execution model and language mechanics |
| A5 | Runtime and platform architecture |
| A6 | Paradigm and library mental model |
| A7 | Pipeline and composition |
| A8 | Type and contract system |
| A9 | Tooling, workflow and operations |
| A10 | Craft and judgment |
| A11 | Reliability, security and quality |
| A12 | Integration and product assembly |

## Explanation spines
| ID | Move |
|---|---|
| S1 | Journey trace (follow one request or datum end to end) |
| S2 | Reinvent from pain (naive version, hit the wall, add the abstraction) |
| S3 | Failure-driven (break it, diagnose, fix) |
| S4 | Case file (a real scenario with requirements) |
| S5 | Predict, run, explain (trace the machine) |
| S6 | Constraint playground (change one variable, observe) |
| S7 | Compare and decide (A vs B on a scenario) |
| S8 | Open the black box (peel a real thing layer by layer) |
| S9 | Before and after critique |
| S10 | Pipeline assembly (compose stages) |
| S11 | Incident replay (postmortem) |
| S12 | Teach-back (explain it to a junior) |

---

## Day 1 - Networking, the web platform and semantic HTML
*Sat 28 Nov, 5 h*

**How this day is taught**
**Archetype:** A1 Journey and protocol | **Spine:** S1 Journey trace + S3 Failure-driven
**Hook:** A teammate messages 'the site is down'. Is it DNS, the network, TLS, the server or the app? You will find out the way professionals do.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What actually happens between pressing Enter and seeing a page? (DNS, TCP, TLS, HTTP, parse, render)
2. How do I look at each hop myself? (curl -v, dig, the DevTools waterfall)
3. What do status codes, headers and cookies say about each hop?
4. What does the browser do with the HTML it receives? (DOM, landmarks, forms)
5. Why does meaning matter to people and machines? (semantics, labels, accessibility tree)
6. Where do origins, proxies and certificates change the story?

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Use curl -I and dig to tell a teammate whether a domain resolves and which server answers
- E2: Write semantic HTML for a recipe page with landmarks and a labelled search form
- M1: A login form works with a mouse but not a screen reader: find and fix the three semantic faults
- M2: A page loads slowly: read the waterfall, name the slowest hop and propose a fix
- H1: Staging works on your laptop but phones show a certificate warning: diagnose (chain, SAN, clock, SNI) and write the fix
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** URL-to-pixels journey; DNS record types and TTL; TCP vs UDP; TLS handshake and certificates; HTTP methods, status codes, headers; caching and cookies; same-origin; forward vs reverse proxy; semantic landmarks; label and accessible name.

---

## Day 2 - CSS: the cascade, Flexbox and Grid
*Sun 29 Nov, 5 h*

**How this day is taught**
**Archetype:** A3 Visual and spatial system | **Spine:** S6 Constraint playground + S7 Compare and decide
**Hook:** Your landing page looks fine on your laptop and broken on a client's phone. You will rebuild four real layouts and learn to choose the tool.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. Why did my rule lose? (cascade, specificity, inheritance)
2. How big is anything? (box model, units, border-box)
3. How do I line things up along one direction? (Flexbox axes, grow, shrink, basis)
4. How do I lay out rows and columns together? (Grid tracks, areas, auto-fit and minmax)
5. Which one do I pick, and what scrolls? (decision rule, overflow, min-height:0, positioning)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Centre a login card both ways with Flexbox and with Grid
- E2: Fix a specificity bug where a button stays blue
- M1: Pricing cards of unequal text length must be equal height with buttons aligned at the bottom
- M2: Chat page: fixed header, scrolling message list, pinned composer (the min-height:0 trap)
- H1: Responsive app shell: the sidebar collapses to a drawer on mobile, nothing scrolls sideways, and you justify each layout tool you chose
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Specificity arithmetic; box-sizing; margin collapse; Flexbox vs Grid; what flex:1 means; the min-width:0 trap; auto-fit vs auto-fill; centring methods; stacking contexts; dvh vs vh.

---

## Day 3 - Responsive design, theming, accessibility and Git
*Mon 30 Nov, 3 h*

**How this day is taught**
**Archetype:** A3 Visual and spatial system | **Spine:** S4 Case file + S9 Before and after critique
**Hook:** A client sends a brief: it must work on phones, support dark mode and pass an accessibility review.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How do I design for the smallest screen first? (viewport, mobile-first, breakpoints, clamp)
2. How do themes work without rewriting CSS? (custom properties, prefers-color-scheme, data-theme)
3. Can everyone use it? (keyboard path, focus-visible, contrast, reduced motion)
4. How do I keep a history I can trust? (commits, branches, merge, pull requests)
5. How do I know it is good? (Lighthouse, axe, self-review)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Convert a desktop-first stylesheet to mobile-first
- E2: Add a dark theme using only custom properties
- M1: Fix focus visibility, contrast and keyboard order on a navigation bar
- M2: You committed a secret by mistake: remove it from history safely and rotate it
- H1: Deliver the client brief: a three-page site, responsive, dark mode, AA contrast, clean commits and a pull-request description
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Mobile-first; media vs container queries; clamp(); custom property scope; WCAG AA contrast; focus management; merge vs rebase; undoing commits; resolving conflicts; pull-request hygiene.

---

## Day 4 - HTML and CSS in depth: media, SVG, tables, text, selectors, debugging, accessibility
*Tue 01 Dec, 3 h*

**How this day is taught**
**Archetype:** A2 Declarative markup and meaning | **Spine:** S9 Before and after critique + S3 Failure-driven
**Hook:** An old documentation page is slow, unreadable, inaccessible and ugly. You will modernise it.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. Is the content marked up for meaning? (text semantics, tables, media, SVG, metadata)
2. Can everyone perceive it? (alt text, captions, table accessibility, ARIA basics)
3. Does it look intentional? (backgrounds, fonts, selectors in depth, link and list styling)
4. How do I keep CSS manageable? (cascade layers, organisation, debugging)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Mark up a data table with headers, caption and scopes
- E2: Embed a video with captions and a fallback
- M1: Replace a div-soup article with semantic markup and a correct heading outline
- M2: Self-host a variable web font without layout shift
- H1: Audit a 2012 documentation page with axe and DevTools: produce a prioritised fix list and fix the top five
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Semantic elements; alt-text rules; table scope and headers; the first rule of ARIA; font-display; selectors and combinators; :focus-within; @layer; debugging the cascade; SVG vs img.

---

## Day 5 - Tailwind CSS v4: concepts, theme and the utility families
*Wed 02 Dec, 3 h*

**How this day is taught**
**Archetype:** A3 Visual and spatial system | **Spine:** S2 Reinvent from pain + S7 Compare and decide
**Hook:** You keep writing the same CSS again and again. You will invent utilities yourself, then meet Tailwind.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. Why utility classes at all? (utility-first vs naming things)
2. How does Tailwind know what to generate? (v4 install, source detection, preflight)
3. How do states and breakpoints work? (variants, responsive, dark)
4. How do I make it mine? (theme tokens, custom styles, directives)
5. Which utilities answer which question? (layout, flex and grid, spacing, typography, effects)
6. When is plain CSS better? (the decision)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Rebuild a button set with utilities and variants
- E2: Add dark mode and a hover state using variants only
- M1: Refactor a 200-line stylesheet to Tailwind and compare size and readability
- M2: A dynamically built class ('bg-' + colour) is not generated: diagnose and fix
- H1: Create a design-token theme with @theme and build a pricing page that rebrands by changing five variables
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Utility-first pros and cons; source detection and the dynamic-class pitfall; variants; responsive prefixes; @theme; the @apply trade-off; preflight; Tailwind vs CSS modules vs CSS-in-JS.

---

## Day 6 - UI craft for developers: hierarchy, colour, type, depth, icons, patterns
*Thu 03 Dec, 3 h*

**How this day is taught**
**Archetype:** A10 Craft and judgment | **Spine:** S9 Before and after critique
**Hook:** Two versions of the same screen sit side by side. Why does one look professional?

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What guides the eye? (size, weight, colour and space as the four levers)
2. What makes spacing and type feel right? (scales, rhythm, pairing, line length)
3. How do colour and depth work as systems? (palette roles, contrast, elevation)
4. Which pattern solves which problem? (navigation, settings, forms, tables, empty states, onboarding)
5. How do I critique and copy with understanding? (checklist, Figma handoff)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Apply the squint test to a screen and list three hierarchy fixes
- E2: Create a spacing and type scale token file
- M1: Redesign a settings page into clear groups with proper empty and error states
- M2: Build a five-colour semantic palette with AA contrast in light and dark
- H1: Redesign the Support-ticket console mockup: before and after screenshots and a ten-item polish checklist you can defend
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Visual hierarchy; spacing systems; type scales; colour roles and contrast; elevation; empty states; design handoff; consistency; dark-mode design; giving design feedback.

---

## Day 7 - JavaScript core: values, scope, functions, closures
*Fri 04 Dec, 3 h*

**How this day is taught**
**Archetype:** A4 Execution model and language mechanics | **Spine:** S5 Predict, run, explain
**Hook:** Predict what this code prints, then find out why you were wrong.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What values exist and how do they behave? (types, coercion, equality)
2. How do functions work as values? (declarations, arrows, defaults, rest)
3. Where does a name live? (scope, hoisting, the temporal dead zone)
4. How can a function remember? (closures)
5. What is the engine doing? (the call stack)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Predict eight coercion outputs, then verify them
- E2: A search box recomputes the same expensive result on every keystroke: write once() and memoize() helpers
- M1: A loop with var and setTimeout prints 3,3,3: explain it and fix it three ways
- M2: Build a counter factory with private state and test it
- H1: Implement a small debounce and throttle with closures and explain their memory behaviour
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** == vs ===; truthy and falsy; var, let, const; hoisting and the TDZ; closures; the call stack; higher-order functions; default parameters; the scope chain.

---

## Day 8 - JavaScript core II: objects, arrays, immutability, modules, errors
*Sat 05 Dec, 5 h*

**How this day is taught**
**Archetype:** A4 Execution model and language mechanics | **Spine:** S2 Reinvent from pain + S3 Failure-driven
**Hook:** The list on screen never updates because you changed the data in place.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How do values and references differ? (mutation)
2. How do I reshape data? (destructuring, spread, array methods)
3. How do I change data without mutating it? (immutable update patterns)
4. How do I organise code? (ES modules)
5. What happens when things go wrong? (errors, try/catch, custom errors)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Group an array of orders by customer with reduce
- E2: Rewrite three mutating functions to be immutable
- M1: Fix a shopping-cart bug where editing one item changes another (shared reference)
- M2: Design a module with named exports and a custom error type
- H1: Build an inventory module (add, update, remove, group, search) tested against frozen inputs
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Value vs reference; shallow vs deep copy; map, filter, reduce; sort pitfalls; destructuring; immutability; modules; error propagation.

---

## Day 9 - The DOM, events and browser storage
*Sun 06 Dec, 5 h*

**How this day is taught**
**Archetype:** A5 Runtime and platform architecture | **Spine:** S5 Predict, run, explain + S3 Failure-driven
**Hook:** Your list updates but new items ignore clicks.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What is the page to JavaScript? (the DOM tree, selecting, updating, textContent vs innerHTML)
2. How does a click travel? (events, bubbling, delegation)
3. How do I keep what the user typed? (storage, drafts)
4. How do I keep it safe? (XSS)
5. How do I make it accessible? (focus, aria-expanded, keyboard)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Users ask for a dark mode that remembers their choice: toggle a theme and persist it across reloads
- E2: Fix: new list items do not respond to clicks (delegation)
- M1: Build an accessible dropdown menu (aria-expanded, Escape, focus)
- M2: A product list with 5,000 items freezes while typing: build a debounced search that stays smooth
- H1: Demonstrate an XSS through innerHTML and fix it three ways, comparing the trade-offs
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** DOM vs HTML; querySelector; bubbling, capturing, delegation; preventDefault; localStorage vs cookies; XSS; textContent vs innerHTML; focus management; event loop basics.

---

## Day 10 - Browser APIs and events in depth
*Mon 07 Dec, 3 h*

**How this day is taught**
**Archetype:** A5 Runtime and platform architecture | **Spine:** S6 Constraint playground
**Hook:** Build a kanban board that works with mouse, touch and keyboard.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. Where is everything? (DOM navigation, sizes, coordinates, scrolling)
2. How do pointers and gestures work? (mouse and pointer events, drag and drop)
3. How do I extend events? (custom events)
4. When is the page ready? (lifecycle, async and defer)
5. How do I watch without polling? (observers, forms in depth)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Measure an element's position with getBoundingClientRect
- E2: Two unrelated components must react when a card moves: dispatch and listen to a custom event
- M1: Infinite scroll with IntersectionObserver
- M2: A keyboard-accessible alternative to drag and drop
- H1: Kanban board: mouse, touch and keyboard moves that announce changes to assistive technology
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** DOMContentLoaded vs load; async vs defer; pointer events; the drag-and-drop API; IntersectionObserver; ResizeObserver; layout thrashing; custom events; passive listeners.

---

## Day 11 - JavaScript in depth: prototypes, classes, built-ins, memory
*Tue 08 Dec, 3 h*

**How this day is taught**
**Archetype:** A4 Execution model and language mechanics | **Spine:** S8 Open the black box
**Hook:** Why does the class keyword work at all? Open it up.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. Where do methods live? (the prototype chain)
2. What does class give me? (syntax over prototypes, static, private)
3. How are properties defined? (descriptors, accessors, freezing)
4. What are the built-ins really? (number precision, strings, Date, JSON)
5. What happens to memory? (garbage collection, leaks)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Trace the prototype chain of an array in DevTools
- E2: Convert a constructor function to a class
- M1: Find and fix a memory leak from forgotten listeners and timers
- M2: Make an object property read-only with a descriptor
- H1: Build an LRU cache class with private fields, iterator support and tests
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Prototypal inheritance; class vs constructor functions; this binding; call, apply, bind; getters and setters; Object.freeze vs const; garbage collection and leaks; floating point; Date pitfalls; JSON edge cases.

---

## Day 12 - JavaScript deep dive: the remaining language pages
*Wed 09 Dec, 3 h*

**How this day is taught**
**Archetype:** A4 Execution model and language mechanics | **Spine:** S12 Teach-back
**Hook:** You will explain five 'weird' features to a teammate in two minutes each.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What guard rails does strict mode add?
2. What is a Symbol for?
3. How does recursion use the stack, and when should I avoid it?
4. What can a Proxy intercept?
5. When do numbers overflow and what is BigInt?

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Convert a recursive factorial to iteration and compare stack depth
- E2: Two libraries both add a property named 'id' to the same object: use a Symbol so they never collide
- M1: Build a validation Proxy that rejects unknown properties
- M2: Handle IDs above 2^53 safely with BigInt and JSON
- H1: Write a tiny reactive store using Proxy and explain its limits
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Strict mode effects; Symbol uses; recursion vs iteration; stack overflow; Proxy and Reflect; BigInt vs Number.

---

## Day 13 - Tooling: Node, npm, Vite, linting, debugging, shipping a static site
*Thu 10 Dec, 3 h*

**How this day is taught**
**Archetype:** A9 Tooling, workflow and operations | **Spine:** S4 Case file + S3 Failure-driven
**Hook:** Ship your landing page to a public URL with a repeatable build.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What is Node and why do I need it?
2. How do packages work? (npm, semver, lockfile, your registry)
3. What does Vite do for me? (dev server, HMR, build, env vars)
4. How do I keep code clean? (lint, format, hooks)
5. How do I debug and ship? (DevTools, source maps, static hosting, caching)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Initialise a Vite project, add a dependency and run the build
- E2: Explain what each field in package.json does
- M1: A teammate's install breaks: diagnose the lockfile and version problem
- M2: Add lint, formatting and a pre-commit hook
- H1: Deploy a static site with correct cache headers and show a cache-busting build
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** npm vs yarn vs pnpm; semver; the purpose of a lockfile; dependencies vs devDependencies; bundlers; HMR; env-var exposure; source maps; supply-chain risk; Cache-Control.

---

## Day 14 - Async JavaScript, fetch, REST, CORS - and your FastAPI Backend Kit
*Fri 11 Dec, 3 h*

**How this day is taught**
**Archetype:** A4 Execution model and language mechanics | **Spine:** S5 Predict, run, explain + S3 Failure-driven
**Hook:** Your UI freezes and the browser shows a CORS error. You will understand both.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. Why can't JavaScript just wait? (event loop, call stack, task and microtask queues)
2. How do I express waiting? (promises, async/await)
3. How do I talk to a server? (fetch, REST, status codes, errors, cancellation)
4. Why does the browser block me? (CORS, preflight, who fixes it)
5. How do I show the truth in the UI? (loading, error, success, races)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Predict the order of a sync log, a setTimeout and a promise callback
- E2: Fetch a list and show loading and error states
- M1: Fix a race where an old response overwrites a newer one
- M2: Configure FastAPI CORS correctly (not '*' with credentials)
- H1: Backend Kit client: create, list and cancel with retry and backoff and AbortController
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** The event loop; microtasks vs macrotasks; promises vs async/await; Promise.all and allSettled; fetch error semantics; CORS preflight; idempotency; AbortController; race conditions.

---

## Day 15 - Streaming and realtime: generators, Streams, SSE, WebSockets
*Sat 12 Dec, 5 h*

**How this day is taught**
**Archetype:** A1 Journey and protocol | **Spine:** S1 Journey trace + S2 Reinvent from pain
**Hook:** The agent answers token by token. How does one chunk reach the screen?

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. Why stream at all? (time to first token, chunked transfer)
2. What does the wire look like? (SSE format, bytes)
3. How do I read it? (iterators, generators, ReadableStream, decoding, buffering)
4. When do I need two-way? (WebSocket, heartbeat, reconnect)
5. How do I stop or recover? (abort, resume, backpressure)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: A teammate pastes raw SSE output and asks what it means: parse a three-line payload by hand
- E2: Stop a streaming fetch with AbortController
- M1: Handle an event split across chunks and a multibyte character split across chunks
- M2: Choose SSE or WebSocket for four scenarios and justify each
- H1: A live log viewer with reconnect, backoff and Last-Event-ID resume against your FastAPI
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** SSE vs WebSocket vs polling; chunked encoding; backpressure; streaming TextDecoder; reconnection strategies; proxy buffering; scaling WebSockets; heartbeats.

---

## Day 16 - TypeScript I: the type system you will use every day
*Sun 13 Dec, 5 h*

**How this day is taught**
**Archetype:** A8 Type and contract system | **Spine:** S5 Predict, run, explain + S3 Failure-driven
**Hook:** A one-character typo reaches production. Let the compiler catch it.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What do types buy me? (static vs runtime, erasure)
2. How do I describe shapes? (primitives, objects, interface vs type)
3. How do I model 'one of several'? (unions, literals, narrowing)
4. How do I type functions and boundaries?
5. What are the escape hatches and why avoid them? (any, unknown, as, !)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Fix six compiler errors in a typed helper file
- E2: Convert a JavaScript utility to TypeScript using inference
- M1: A function receives 'string | string[]' and crashes on one case: narrow the union safely without casting
- M2: Type an API response as unknown and validate it
- H1: Port your Flashcards trainer to strict TypeScript with zero any
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** any vs unknown vs never; interface vs type; structural typing; narrowing; type assertions; strictNullChecks; inference vs annotation; declaration files.

---

## Day 17 - TypeScript II: modelling real systems
*Mon 14 Dec, 3 h*

**How this day is taught**
**Archetype:** A8 Type and contract system | **Spine:** S2 Reinvent from pain
**Hook:** Make illegal states unrepresentable.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How do I model events? (discriminated unions, exhaustiveness)
2. How do I write reusable typed code? (generics, constraints)
3. How do I transform types? (utility types, keyof, mapped, indexed)
4. How do I trust data from outside? (Zod parse, safeParse, infer)
5. How do async types work? (Promise, AsyncGenerator)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Model a loading, success or error state as a discriminated union
- E2: Three utilities each return the first item of different array types: replace them with one generic first<T>
- M1: Use Pick, Omit and Partial to derive form types from a model
- M2: Validate SSE events with Zod and infer their types
- H1: A typed event emitter with exhaustive handlers, where adding an event breaks the build
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Discriminated unions; generics with constraints; utility types; mapped and conditional types; runtime validation vs static types; inference pitfalls; never and exhaustiveness.

---

## Day 18 - TypeScript III: tooling, monorepos and typed clients generated from FastAPI
*Tue 15 Dec, 3 h*

**How this day is taught**
**Archetype:** A8 Type and contract system | **Spine:** S4 Case file
**Hook:** Rename a field in FastAPI and watch the frontend fail to compile.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How does tsc decide things? (tsconfig, module resolution, ESM and CJS)
2. How do I share code? (workspaces, a shared package)
3. How do I get types from my backend? (OpenAPI to types and client)
4. Where do I still need runtime checks? (Zod at the boundary)
5. How do I keep it safe in CI? (typecheck, declaration files)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Explain moduleResolution bundler vs nodenext
- E2: Generate types from a FastAPI openapi.json
- M1: Fix a 'cannot find module' error caused by an ESM and CJS mismatch
- M2: Create a workspace with a client and a shared types package
- H1: A backend change breaks the client at compile time; add contract tests in CI
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** tsconfig options; ESM vs CJS; workspaces and project references; generated vs hand-written clients; contract drift; declaration files; build vs typecheck.

---

## Day 19 - Node.js runtime and server-side JavaScript - including supervising a child process
*Wed 16 Dec, 3 h*

**How this day is taught**
**Archetype:** A5 Runtime and platform architecture | **Spine:** S8 Open the black box + S3 Failure-driven
**Hook:** Your desktop app must start and supervise a Python service.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What is Node? (V8, the event loop, libuv)
2. What can Node touch that browsers cannot? (fs, path, process, streams, Buffer)
3. How do I run other programs? (child_process, stdio, signals)
4. How do I supervise one? (health check, restart with backoff, shutdown order)
5. What blocks the loop? (CPU work, synchronous APIs)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Read a file with fs/promises and handle errors
- E2: Spawn python --version and capture its output
- M1: A supervisor restarts a crashing child with backoff
- M2: The supervisor freezes when parsing a 200 MB log: find the event-loop-blocking code and fix it
- H1: Supervise uvicorn: wait on /health, forward logs and shut down cleanly with no orphans
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Event-loop phases; blocking vs non-blocking; streams and backpressure; child_process variants; signals and graceful shutdown; worker_threads vs child processes; process.env handling.

---

## Day 20 - Node.js and Express in depth
*Thu 17 Dec, 3 h*

**How this day is taught**
**Archetype:** A7 Pipeline and composition | **Spine:** S10 Pipeline assembly
**Hook:** Build a tiny API gateway for notes.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How does a request flow through Express? (routing, req and res)
2. What is middleware and why does order matter?
3. How do I handle errors and validation?
4. How do I serve files, run behind proxies and test? (static, trust proxy, node:test)
5. How does Node handle I/O under load? (event loop detail, streams, backpressure, EventEmitter)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Add logging middleware and explain the order of execution
- E2: The front end needs a health endpoint and static assets: serve static files and a JSON endpoint
- M1: Centralised error handling for async routes
- M2: Rate-limiting middleware tested with node:test
- H1: A Notes API behind a local reverse proxy: correct client IP, validation and tests
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Node vs Express; middleware order; error middleware; trust proxy; streaming responses; nextTick vs setImmediate; backpressure; testing HTTP servers.

---

## Day 21 - Node.js and Express deep dive: the remaining official pages
*Fri 18 Dec, 3 h*

**How this day is taught**
**Archetype:** A7 Pipeline and composition | **Spine:** S12 Teach-back + S3 Failure-driven
**Hook:** Extend your Notes API with the production details you skipped.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How does TypeScript meet Node? (type stripping, transpiling, publishing)
2. How do I render pages on the server? (template engines)
3. How do I run safely behind proxies?
4. How do I debug it?

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Run a .ts file natively and with tsx and compare
- E2: Support wants a plain status page from the API: render it with a server-side template
- M1: Rate limiting blocks everyone because the API sees the proxy's IP: fix the client IP behind nginx
- M2: Prepare a publish-ready package.json for a TypeScript library
- H1: Production-harden the Notes API: debug logging, proxy settings, a template page and tests
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** tsx vs native type stripping; template engines; proxy headers; debugging with the inspector.

---

## Day 22 - React I: the rendering model, components, state and forms
*Sat 19 Dec, 5 h*

**How this day is taught**
**Archetype:** A6 Paradigm and library mental model | **Spine:** S2 Reinvent from pain
**Hook:** Keep a list in sync with the screen by hand, feel the pain, then meet React.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. Why does building UI by hand break? (state and DOM drifting apart)
2. What is a component and what is JSX?
3. How does React decide what to redraw? (render, re-render, keys)
4. How do I hold and change data? (state, events, immutability, reducers)
5. How do forms and derived data work? (controlled inputs, React Hook Form with Zod)
6. Where do I draw boundaries? (lifting state, composition)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Turn a static card into a component with props
- E2: A counter with state and a functional update
- M1: Fix a list bug caused by key={index} and mutation
- M2: A controlled form with validation and an optimistic submit
- H1: A job-board skeleton with a reducer, a form and rollback on failure
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Rendering and reconciliation; keys; state vs props; controlled vs uncontrolled; immutability; derived state; lifting state; useReducer vs useState; what the React Compiler changes.

---

## Day 23 - React II: effects, refs, custom hooks, context and performance
*Sun 20 Dec, 5 h*

**How this day is taught**
**Archetype:** A6 Paradigm and library mental model | **Spine:** S3 Failure-driven + S8 Open the black box
**Hook:** An effect runs twice, a timer leaks and the screen lags. Find out why.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What are effects for? (synchronising with the outside, not deriving state)
2. How do dependencies and cleanup work? (StrictMode, stale closures, useEffectEvent)
3. How do I reach the DOM and hold values? (refs, layout effects)
4. How do I reuse logic and share state? (custom hooks, context, Zustand)
5. How do I know what is slow? (Profiler, memoisation vs the Compiler, preserving state)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: A teammate's component re-renders forever after adding a useEffect: find the cause and fix it
- E2: Clean up an interval and a listener properly
- M1: Auto-scroll only when the user is at the bottom (ref and effect)
- M2: A custom hook, useEventSource, with cleanup
- H1: A live log viewer handling 5,000 lines: profile it, fix it, measure it
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** useEffect semantics; the dependency array; stale closures; refs vs state; custom-hook rules; context re-render cost; memo, useMemo, useCallback; using key to reset state.

---

## Day 24 - BFF, authentication and web security
*Mon 21 Dec, 3 h*

**How this day is taught**
**Archetype:** A11 Reliability, security and quality | **Spine:** S11 Incident replay + S4 Case file
**Hook:** An attacker steals a token from localStorage. Replay the incident, then design it properly.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. Why a BFF? (same origin, secrets, shaping, stream passthrough)
2. Who are you and what may you do? (authentication vs authorisation, cookies vs tokens, sessions, OIDC and PKCE)
3. How do attackers get in? (XSS, CSRF, injection, broken access control, SSRF)
4. How do I defend? (CSP, validation, SameSite and HttpOnly, ownership checks)
5. How do I prove it works? (tests of access control)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Set a cookie with HttpOnly, Secure and SameSite and explain each flag
- E2: A teammate says 'we decode the JWT, so it is verified': show with a forged token why decoding is not verifying
- M1: Fix an insecure direct object reference: user A can read user B's chat
- M2: Add CSRF protection to a cookie-session BFF
- H1: A BFF with a cookie session and streaming passthrough, and a security checklist run against it
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Cookies vs localStorage tokens; CSRF vs XSS; JWT pitfalls; OAuth2 and OIDC with PKCE; authentication vs authorisation; CORS vs CSRF; CSP; secrets management; SSRF.

---

## Day 25 - Docker, compose, reverse proxies and the deployment landscape
*Tue 22 Dec, 3 h*

**How this day is taught**
**Archetype:** A9 Tooling, workflow and operations | **Spine:** S4 Case file + S11 Incident replay
**Hook:** 'It works on my machine.' Make it work on every machine.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What is a container vs an image?
2. How do I build a good image? (Dockerfile, layers, multi-stage, non-root)
3. How do services find each other? (compose, networks, DNS names, ports, volumes)
4. How does traffic get in? (reverse proxy, TLS, SSE settings)
5. How does it ship? (CI, registries, where to deploy what, Kubernetes concepts, GitOps)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Containerise a Node app and shrink the image
- E2: Explain why localhost inside a container is not your laptop
- M1: compose: app, Postgres and Redis with health checks and a volume
- M2: An nginx configuration that keeps SSE streaming
- H1: A one-command stack behind nginx plus a CI workflow that builds the image
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Image vs container; layers and caching; multi-stage builds; volumes vs bind mounts; container networking; health checks; twelve-factor; Kubernetes objects; rolling deploys; secrets in CI.

---

## Day 26 - React III: routing, server-state data layer, uploads and client auth
*Wed 23 Dec, 3 h*

**How this day is taught**
**Archetype:** A6 Paradigm and library mental model | **Spine:** S4 Case file
**Hook:** Reload the page and lose everything. Build an app that restores itself from the URL.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How does the URL drive the screen? (routes, nesting, params, search params)
2. Who owns server data? (SWR or TanStack Query: keys, cache, revalidation)
3. How do I change data safely? (mutations, optimistic updates, rollback)
4. How do I handle files and sessions? (upload with progress, 401 and 403, guards)
5. Where does each piece of state live? (the placement table)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Support wants links to a single ticket: add a ticket route with params and a 404 page
- E2: Fetch with SWR and display loading and error
- M1: Filters and pagination in the URL that survive a reload
- M2: An optimistic delete with undo and rollback
- H1: A job console with nested routes, an infinite list, an upload with progress and a session-expiry flow
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Client-side routing; state placement; cache keys and invalidation; optimistic updates; stale-while-revalidate; route guards are not security; pagination strategies.

---

## Day 27 - The UI system: Tailwind v4, Radix/shadcn, data tables and charts
*Thu 24 Dec, 3 h*

**How this day is taught**
**Archetype:** A10 Craft and judgment | **Spine:** S7 Compare and decide
**Hook:** Your app needs a dialog, a sortable table and a chart by Friday. Build or borrow?

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What do primitives give me? (focus traps, ARIA, keyboard)
2. How do I own the look? (shadcn copy-in, tokens, cn and cva)
3. How do I show a lot of data? (TanStack Table: sort, filter, paginate, virtualise)
4. How do I show trends? (Recharts, accessibility, validating data)
5. Which tool when? (shadcn vs MUI, chart libraries)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Product wants a confirm-delete dialog and a user menu: add an accessible dialog and dropdown
- E2: Design asks for primary, secondary and danger buttons in three sizes: make a variant-driven Button with cva
- M1: A sortable, filterable job table with 10,000 rows (virtualised)
- M2: An accessible chart with a text alternative
- H1: A command palette, table and chart dashboard with consistent tokens
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Radix vs headless UI; dialog accessibility; cva and tailwind-merge; table performance and virtualisation; chart accessibility; build vs buy for component libraries.

---

## Day 28 - Quality: testing, UX states and accessibility
*Fri 25 Dec, 3 h*

**How this day is taught**
**Archetype:** A11 Reliability, security and quality | **Spine:** S3 Failure-driven
**Hook:** A bug slips through. Write the test that would have caught it.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What deserves a test? (the pyramid and the trophy)
2. How do I test UI like a user? (Testing Library, roles)
3. How do I fake the network, including streams? (MSW)
4. How do I test whole journeys? (Playwright)
5. What states must every screen have, and is it accessible? (empty, loading, error, offline; axe, keyboard, screen reader)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Write a component test that queries by role
- E2: A flaky test hits the real API: mock the fetch with MSW so it is fast and deterministic
- M1: Test a streamed message arriving in chunks
- M2: A Playwright test for the send-message journey
- H1: Audit the console: a keyboard-only pass and axe results, then fix the top five issues with tests
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** The testing trophy; unit vs integration vs end-to-end; mocking strategy; flaky tests; queries by role; accessibility testing; test data.

---

## Day 29 - Vite and Vitest in depth
*Sat 26 Dec, 5 h*

**How this day is taught**
**Archetype:** A9 Tooling, workflow and operations | **Spine:** S8 Open the black box + S3 Failure-driven
**Hook:** Your build is slow and your tests are flaky. Open both machines up.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. Why is Vite fast in dev and different in build?
2. How do I configure it for my needs? (aliases, proxy, plugins, assets, env)
3. How do I ship small? (build, splitting, analysis)
4. How do I write and organise tests? (Vitest basics, async, setup and teardown, environments)
5. How do I fake collaborators? (mock functions, modules, requests)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: The dev server cannot reach your FastAPI because of CORS: add an alias and a proxy to fix it
- E2: A test shares state with the next one and fails randomly: write setup and teardown that isolate it
- M1: The bundle is too big: analyse it and cut 30%
- M2: A test fails in CI because a module calls the network: mock the module and the network without hiding real bugs
- H1: A full suite for the SSE parser and the job board with a coverage threshold in CI
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Dev vs build; pre-bundling; HMR; env-var exposure; code splitting; Vitest vs Jest; mocking; test isolation; what coverage means.

---

## Day 30 - Reliability, performance and safe releases
*Sun 27 Dec, 5 h*

**How this day is taught**
**Archetype:** A11 Reliability, security and quality | **Spine:** S11 Incident replay
**Hook:** Replay an outage: a slow page, silent errors and a release you cannot undo.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How do I know something is wrong? (error monitoring, source maps, real-user monitoring)
2. How fast is fast? (Core Web Vitals and profiling)
3. What do I fix first? (LCP, INP, CLS, bundle, network)
4. How does it fail gently? (timeouts, retries, circuit breakers, degradation)
5. How do I release safely? (feature flags, kill switches, rollout, incidents)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Capture an unhandled error with release information
- E2: Read a Lighthouse report and pick the top fix
- M1: The hero image makes the home page slow to appear: reduce its LCP and prove it with a trace
- M2: Retry with backoff and jitter plus a circuit breaker
- H1: Instrument Pulse: errors, vitals, a flag with a kill switch and a runbook
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Core Web Vitals; the profiling workflow; caching and CDNs; retry strategies; idempotency; feature flags vs config; canary releases; incident response and post-mortems; scaling basics.

---

## Day 31 - React and UI consolidation: ship the Support-ticket console
*Mon 28 Dec, 3 h*

**How this day is taught**
**Archetype:** A12 Integration and product assembly | **Spine:** S4 Case file
**Hook:** Ship the Support-ticket console: requirements, review and demo.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. Can I assemble it? (integration)
2. Where does state live? (placement refactor)
3. Can everyone use it? (accessibility and keyboard pass)
4. Would I approve this pull request? (self-review checklist)
5. How do I show it? (README, architecture note, demo)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Write the README run steps and verify them from a clean clone
- E2: List where each piece of state lives and justify it
- M1: Self-review: find five issues in your code and fix two
- M2: Profile the busiest screen and make one fix
- H1: Present B10 to a 'stakeholder': demo, trade-offs and known limits
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Explain your architecture; state placement; how you test; trade-offs; what you would change at 1,000 users.

---

## Day 32 - Vitest deep dive: the remaining guide pages
*Tue 29 Dec, 3 h*

**How this day is taught**
**Archetype:** A11 Reliability, security and quality | **Spine:** S12 Teach-back
**Hook:** Get to high confidence without mocking everything.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How do I run and select tests? (CLI, features, filtering)
2. How do I fake the world? (classes, modules, globals, dates, timers)
3. How do I test async behaviour?
4. How do I debug a failing test?
5. When should I mock and when should I use the real thing?

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: A 400-test suite takes minutes: filter and watch a single test file while you debug
- E2: A debounced search test takes two seconds: use fake timers to make it instant
- M1: A service class calls a payment API: mock the module and the class without hiding real bugs
- M2: A trial-expiry feature fails only on certain days: freeze dates to reproduce and test it
- H1: Make a flaky async test deterministic and explain the cause
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Mock vs spy vs stub; module-mock hoisting; fake-timer pitfalls; flaky tests; async testing; debugging tests.

---

## Day 33 - Motion and micro-interactions
*Wed 30 Dec, 3 h*

**How this day is taught**
**Archetype:** A10 Craft and judgment | **Spine:** S9 Before and after critique + S6 Constraint playground
**Hook:** Make the list feel alive without making it slow.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. Why animate? (purpose)
2. What is cheap to animate and why? (the compositor)
3. How do I animate presence and layout in React? (Motion)
4. How do I respond to hands and scroll? (gestures, scroll-driven animation)
5. How do pages transition? (ViewTransition)
6. When should I not animate? (reduced motion, budgets)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Add a hover and press micro-interaction in CSS
- E2: A user with vestibular sensitivity reports nausea: honour prefers-reduced-motion everywhere
- M1: Animate add, remove and reorder in a list
- M2: A list animation drops frames on a mid-range laptop: find why animating width is slow and fix it
- H1: An animated list with drag-to-reorder and a list-to-detail ViewTransition, backed by a frame trace
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Compositor properties; layout vs paint vs composite; spring vs tween; reduced motion; View Transitions; performance budgets.

---

## Day 34 - Next.js: websites with server rendering, SEO and a FastAPI back end
*Thu 31 Dec, 3 h*

**How this day is taught**
**Archetype:** A6 Paradigm and library mental model | **Spine:** S7 Compare and decide + S1 Journey trace
**Hook:** A marketing site must rank on Google and still have an app inside.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. Why a framework on top of React? (SSR, SSG, routing, SEO)
2. How do folders become pages and layouts?
3. Server vs client components: what runs where?
4. How does data get fetched and cached? (rendering modes, Cache Components)
5. How do forms, mutations and metadata work? (server actions, route handlers, SEO)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Marketing wants a /pricing page that shares the site header: create the route with a layout
- E2: Shared links show no preview: add metadata and an Open Graph image
- M1: Move a data fetch from client to server and explain the benefit
- M2: A server-action form that posts to FastAPI
- H1: Atlas: a four-page site with a blog, a contact form, SEO and Lighthouse of at least 90
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** SSR vs SSG vs ISR vs CSR; server vs client components; the 'use client' boundary; caching and revalidation; SEO basics; Next.js vs SPA vs Astro.

---

## Day 35 - Next.js in depth: caching, auth, SEO, deployment
*Fri 01 Jan, 3 h*

**How this day is taught**
**Archetype:** A6 Paradigm and library mental model | **Spine:** S11 Incident replay + S4 Case file
**Hook:** Your page shows yesterday's data to today's user. Fix the cache.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How does caching work layer by layer? (browser, CDN, framework; revalidatePath, tags, ISR)
2. How do errors, not-found and loading behave?
3. How do I authenticate and protect data? (sessions, proxy, data access layer, CSP)
4. How do I deliver content globally? (i18n, MDX, JSON-LD, streaming)
5. How do I ship and self-host? (Docker standalone, static export, checklist)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Users see a blank screen on errors and unknown URLs: add error.tsx and not-found.tsx
- E2: Revalidate a page after a content change
- M1: Fix a personalised page leaking through a shared cache
- M2: Internationalised routing for two locales
- H1: An auth-protected dashboard, an MDX blog and a Docker standalone build tested with Playwright
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Cache-invalidation reasoning; revalidatePath vs tags; auth in Next.js; streaming and Suspense; deployment options; the data access layer; Next.js vs framework-mode React Router.

---

## Day 36 - Next.js deep dive II: the remaining guides
*Sat 02 Jan, 5 h*

**How this day is taught**
**Archetype:** A6 Paradigm and library mental model | **Spine:** S12 Teach-back
**Hook:** Walk the production checklist for Atlas.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How do I develop and debug effectively? (local development, debugging)
2. How do I load third-party things responsibly? (scripts, libraries, analytics, video)
3. How do I avoid flashes and jank? (lazy loading, preventing a flash before hydration)
4. What is a page that never changes? (public static pages, interactive apps)
5. Am I ready to ship? (the production checklist)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: The dashboard loads a heavy chart nobody sees at first: lazy-load it and show a placeholder
- E2: Marketing wants page-view analytics: add it without blocking rendering or sending data before consent
- M1: Dark-mode users see a white flash before the page loads: fix the flash before hydration
- M2: A third-party chat widget delays the page: optimise how its script loads and measure the difference
- H1: Run and pass your own production checklist on Atlas
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Hydration mismatch; third-party script cost; lazy loading; static vs dynamic; production readiness.

---

## Day 37 - Electron I: architecture, IPC, security and windows
*Sun 03 Jan, 5 h*

**How this day is taught**
**Archetype:** A5 Runtime and platform architecture | **Spine:** S8 Open the black box + S11 Incident replay
**Hook:** A web page that can read your files must not be trusted. Learn the security model.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What is Electron? (main, renderer, preload)
2. How do processes talk safely? (contextIsolation, contextBridge, IPC invoke and handle)
3. How do I build windows, menus and a tray?
4. How do I develop and debug both sides?
5. How do I keep it secure? (CSP, navigation guards, the sandbox)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Your team wants a desktop version of the web app: open a window and show the React page
- E2: Expose one safe API through contextBridge
- M1: Typed IPC with Zod validation of sender and payload
- M2: Users complain the app forgets its window size and position on restart: persist and restore it, including when a monitor is disconnected
- H1: Desk v0 with a tray, a menu, typed settings IPC and a security checklist
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Electron's process model; why nodeIntegration is dangerous; contextBridge; IPC patterns; preload scripts; update and security practices; Electron vs Tauri vs PWA.

---

## Day 38 - Electron II: native features, a FastAPI sidecar and local data
*Mon 04 Jan, 3 h*

**How this day is taught**
**Archetype:** A5 Runtime and platform architecture | **Spine:** S4 Case file
**Hook:** Quick capture: a global shortcut, a notification, local storage and a Python agent underneath.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How do I use the OS? (notifications, shortcuts, dialogs, clipboard, login items)
2. How does the Python service live with the app? (sidecar, ports, health)
3. Where does data live? (SQLite, userData, migrations, secrets)
4. How does the app behave in the background? (tray, single instance, deep links)
5. How do I debug what users will hit? (permissions, platform differences)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Show a native notification and handle its click
- E2: Users want a shortcut that works when the app is in the background: register a global shortcut and handle conflicts safely
- M1: Spawn a FastAPI sidecar on a free port with crash recovery
- M2: Quick-capture notes must survive restarts and upgrades: store them in SQLite with a migration
- H1: Desk v1: a quick-capture window, a sidecar, local data and recovery when the sidecar is killed
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** IPC vs HTTP to a sidecar; port discovery; graceful shutdown ordering; safeStorage; the single-instance lock; notification permissions and signing; data migration.

---

## Day 39 - Electron III: packaging, signing, auto-update and cross-platform behaviour
*Tue 05 Jan, 3 h*

**How this day is taught**
**Archetype:** A9 Tooling, workflow and operations | **Spine:** S4 Case file + S11 Incident replay
**Hook:** A colleague downloads your app and macOS says it is damaged.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How do I package? (builder or Forge, asar, targets)
2. Why signing and notarisation? (Gatekeeper, hardened runtime)
3. How do updates arrive? (feeds, channels, rollbacks)
4. How do I release repeatably? (CI matrix, artifacts)
5. What differs across operating systems?

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Build an unsigned installer and list what the OS blocks
- E2: A colleague must cut a release while you are away: write the release checklist they can follow
- M1: Configure auto-update with a staged rollout
- M2: A CI matrix for macOS and Windows artifacts
- H1: A signed (or ad-hoc signed) build with documented notarisation steps and a rollback plan
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Signing vs notarisation; auto-update security; universal builds; CI secrets handling; crash reporting; macOS vs Windows differences.

---

## Day 40 - Electron deepening: windows, hardening, processes and testing
*Wed 06 Jan, 3 h*

**How this day is taught**
**Archetype:** A5 Runtime and platform architecture | **Spine:** S3 Failure-driven
**Hook:** Make Desk feel native, hardened and testable.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How do I customise windows? (frameless, title bar, drag regions)
2. How do I harden further? (fuses, asar, ESM)
3. How do I do heavy work off the main process? (utility processes, message ports)
4. How does it behave offline and online?
5. How do I test and profile it? (Playwright, performance)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Design wants a branded top bar: build a custom title bar with a working drag region
- E2: An offline banner from online and offline events
- M1: Move heavy work to a utility process via a MessagePort
- M2: Enable and disable fuses and explain the risks
- H1: A Playwright-for-Electron journey test and start-up time before and after
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Frameless-window accessibility; fuses; utility processes; message ports; web embeds; performance profiling; testing Electron.

---

## Day 41 - Agentic UI I: a streaming chat against any agent API
*Thu 07 Jan, 3 h*

**How this day is taught**
**Archetype:** A12 Integration and product assembly | **Spine:** S1 Journey trace + S2 Reinvent from pain
**Hook:** Your agent streams tokens and tool calls. Turn that into a chat people trust.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What is a message? (parts: text, tool, data, reasoning)
2. How does the stream become UI? (the UI message stream, useChat status, stop, regenerate)
3. How do I adapt my FastAPI SSE to it? (a translation layer)
4. How do I render safely? (markdown, sanitisation, tool UI)
5. How do I persist and resume? (history, cursor)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Render streamed markdown without innerHTML
- E2: The agent calls a tool for 20 seconds and the chat looks frozen: show tool-call progress rows
- M1: Translate FastAPI SSE events into UI parts (pure and tested)
- M2: Resume after a dropped connection without duplicates
- H1: RAG Q&A with citation chips that open the source passage
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Streaming UX; the parts model; status states; sanitising model output; persistence; resume; SDK vs custom; state placement for chat.

---

## Day 42 - Agentic UI II: patterns for serious agent products
*Fri 08 Jan, 3 h*

**How this day is taught**
**Archetype:** A12 Integration and product assembly | **Spine:** S4 Case file
**Hook:** The agent wants to run SQL against production. Design the approval.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. When must a human approve? (human in the loop)
2. How do I ask for missing information? (slot-filling forms)
3. How do I render structured output safely? (validate then render, a registry)
4. How do I handle long-running work? (progress, cancel, notifications)
5. How do failures look? (rate limits, partial results, honest errors)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: An approval card with approve and reject
- E2: Validate a JSON spec with Zod before rendering a table
- M1: Cancel a long-running job and show partial results
- M2: A permission-gated feature enforced in the UI and on the server
- H1: An NL-to-SQL explorer: show the SQL, approve, run read-only, table and chart, and an error-repair flow
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Human-in-the-loop design; structured-output validation; server-side authorisation; long-running task UX; trust and transparency; failure modes.

---

## Day 43 - Automation and internal-tool UIs
*Sat 09 Jan, 5 h*

**How this day is taught**
**Archetype:** A12 Integration and product assembly | **Spine:** S4 Case file
**Hook:** Ops needs a console to start, watch and audit jobs.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What is a job's life? (start, monitor, cancel, retry)
2. How do schedules and time zones work? (cron UI)
3. How does admin CRUD scale? (tables, bulk actions, role-based UI)
4. How do I handle files and heavy work? (upload, CSV export, Web Workers)
5. How does it install and work offline? (PWA, extensions)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: A cron expression preview with a time zone
- E2: Finance asks for a CSV export of the jobs table: export what the user sees, with filters and sort applied
- M1: Parse a 100,000-row CSV in a Web Worker while the UI stays responsive
- M2: An audit log recording who did what and when
- H1: An automation runner: a schedule editor, an audit trail, an upload with progress, a PWA install and an MV3 extension posting to your local FastAPI
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Job state machines; idempotency; cron and time zones; RBAC in UI vs server; Web Workers; service-worker caching; extension security.

---

## Day 44 - Architecture, performance, security review and working with AI assistants
*Sun 10 Jan, 5 h*

**How this day is taught**
**Archetype:** A10 Craft and judgment | **Spine:** S9 Before and after critique + S12 Teach-back
**Hook:** Review a codebase written by an assistant. What do you catch?

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How is the repository structured? (monorepo, layering, shared contracts)
2. Where do state and data live? (the placement table)
3. Is it fast and secure? (Web Vitals, bundle, OWASP, Electron checks)
4. Can I see it in production? (observability)
5. How do I review and work with AI? (checklist, smallest diff, verify)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Draw the dependency direction of your repository
- E2: A security review asks for every place the app writes HTML: find three XSS sinks in the sample code
- M1: Review an AI-generated diff and list the issues
- M2: Add request IDs from browser to BFF to agent
- H1: Audit Pulse, Desk and Agent Console, apply three fixes with tests, and assemble the Launch Kit
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Layering; monorepos; state placement; OWASP; performance budgets; code review; how you use AI tools responsibly; ADRs.

---

## Day 45 - Vue 3 I: reactivity, templates and components basics
*Mon 11 Jan, 3 h*

**How this day is taught**
**Archetype:** A6 Paradigm and library mental model | **Spine:** S2 Reinvent from pain + S7 Compare and decide
**Hook:** Rebuild flashcards in Vue and notice what is different.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How does Vue see my data? (ref, reactive)
2. How do templates bind? (directives, class and style, v-if, v-for)
3. How do I derive and react? (computed, watchers)
4. How do events and forms work? (v-model, lifecycle, refs)
5. How do components talk? (props, emits, slots)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: A flashcard counter must show a derived 'cards left' value: use a ref and a computed
- E2: Render a changing list of flashcards with v-for and show what breaks without keys
- M1: Fix lost reactivity caused by destructuring
- M2: A signup form needs trimmed, numeric and lazily updated inputs: use v-model modifiers and explain each
- H1: Flashcards and a habit tracker in Vue, plus a React-vs-Vue comparison of lines and concepts
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Vue reactivity; ref vs reactive; computed vs watch; v-if vs v-show; Options vs Composition API; React vs Vue differences.

---

## Day 46 - Vue 3 II: components in depth, composables, routing, Pinia, testing
*Tue 12 Jan, 3 h*

**How this day is taught**
**Archetype:** A6 Paradigm and library mental model | **Spine:** S10 Pipeline assembly
**Hook:** Port the jobs view of Pulse to Vue.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How do I design components? (props, emits, v-model, slots, provide and inject)
2. How do I reuse logic? (composables)
3. How do I navigate and share state? (Vue Router, Pinia)
4. How do I type and test it? (TypeScript, Vitest, Test Utils)
5. How do I ship? (best practices)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Three components duplicate the same job-fetching logic: extract a useJobs composable
- E2: The jobs page must be linkable: add routes with params so /jobs/42 opens job 42 directly
- M1: Filters reset when you navigate: move them into a Pinia store and keep them across routes
- M2: A card component needs a custom footer from its parent: build it with a scoped slot
- H1: Port the Pulse jobs view with two Vitest tests
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Composables vs hooks; Pinia vs a shared reactive object; router guards; slot patterns; Vue with TypeScript.

---

## Day 47 - Vue deep dive: the remaining guide pages
*Wed 13 Jan, 3 h*

**How this day is taught**
**Archetype:** A6 Paradigm and library mental model | **Spine:** S12 Teach-back
**Hook:** Finish the Vue guide, from fallthrough attributes to production.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How do components pass things down? (props in depth, attrs, registration)
2. How do they emit things up? (events, v-model)
3. How do I get started and structure a project? (introduction, quick start)
4. How do I make it accessible, fast, secure and deployed? (best practices)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: A shared Button receives wrong prop types in production: declare props with validation
- E2: A wrapper component must pass class and aria attributes to its inner button: forward them with $attrs
- M1: A rating input must emit validated numbers to its parent: implement component v-model with modifiers
- M2: An accessible Vue component (keyboard and ARIA)
- H1: A production checklist for a Vue app covering accessibility, performance, security and deployment
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Props validation; attribute fallthrough; v-model internals; Vue accessibility, performance and security best practices.

---

## Day 48 - Capstone I: scope, build and integrate
*Thu 14 Jan, 3 h*

**How this day is taught**
**Archetype:** A12 Integration and product assembly | **Spine:** S4 Case file
**Hook:** You are the only engineer. Scope a product and build the vertical slice.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What are we building and for whom? (spec, rubric, cut list)
2. What is the contract? (API and types)
3. What is the build order? (static UI, behaviour, realtime)
4. How do storage and auth fit?
5. How do I keep it shippable? (commits, README)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: A stakeholder gives a vague brief: write a one-page spec and a cut list that fit ten hours
- E2: Front end and back end disagree about field names: define the contract with OpenAPI and shared types
- M1: A vertical slice from UI to API to storage
- M2: Choose and justify the stack using the decision cards
- H1: A running slice that starts from a README in one command
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Scoping; trade-offs; contract-first design; handling changing requirements; risk lists.

---

## Day 49 - Capstone II: complete the features, tests and security
*Fri 15 Jan, 3 h*

**How this day is taught**
**Archetype:** A12 Integration and product assembly | **Spine:** S3 Failure-driven + S11 Incident replay
**Hook:** Make it survive real users.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. What does every screen do when things go wrong? (empty, loading, error, offline)
2. What proves it works? (tests)
3. What can an attacker do? (security checklist)
4. Can everyone use it? (accessibility pass)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Before the security review, list every screen's states (empty, loading, error, offline, denied) in a table
- E2: Before release, write a unit test for the riskiest function and say why it is the riskiest
- M1: Write an end-to-end test of the whole send-message journey that fails if streaming breaks
- M2: Prove that user A cannot read, edit or stream user B's data: write authorisation tests for every route
- H1: A feature-complete app with passing tests and a completed security checklist
**Core pick for the lab block:** E1 + M1 (planned 30 min) + the build (about 30 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Testing strategy; security posture; accessibility; edge cases.

---

## Day 50 - Capstone III: ship it, demo it, and plan the next 90 days
*Sat 16 Jan, 5 h*

**How this day is taught**
**Archetype:** A12 Integration and product assembly | **Spine:** S12 Teach-back
**Hook:** Demo day: a stranger must run your product from the README and understand why you built it this way.

**Layers (outer shell to core; each answers one question and its cracks lead to the next):**
1. How do I ship it? (deployment or installer)
2. How do I show it? (demo and README)
3. How good is it, honestly? (rubric score, known limitations)
4. What next? (the next ninety days)

**Assignment bank** (scenario seeds; each is written in full, with solution, twist, interviewer follow-ups and a check, when the lesson is written):
- E1: Write one-command run instructions and test them on a clean clone
- E2: Record a three-minute demo for a stakeholder who will not read the README
- M1: Score yourself against the rubric and list ten improvements
- M2: Your manager asks 'what is not done?': write the known limitations honestly
- H1: Ship and present: architecture, trade-offs and what you would do at 1,000 users
**Core pick for the lab block:** E1 + M1 + H1 (planned 70 min) + the build (about 50 min). The rest is your interview bank.
**Interview surface (what an interviewer can probe):** Presenting your work; architecture and decisions; failures and learning; what you would change at scale.

---
