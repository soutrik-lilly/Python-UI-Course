# Days 1-10: Web foundations, Tailwind, UI craft, JavaScript

Read `SYLLABUS_00_README_DESIGN.md` first (decisions, budget, coverage, rubric). Lesson rules: `TEACHING_CHARTER.md`. Decision cards: `DECISION_PLAYBOOK.md`.

---

## Day 1 - Networking, the web platform and semantic HTML
**Sat 28 Nov 2026 (weekend) | 5 h | Phase 1 - Web foundations, networking, CSS, Tailwind and UI craft | Project: P1 SiteKit**

**Time plan:** Learn 131 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 34 min
**Why today:** You said you want to understand how connectivity actually works; every later bug (CORS, proxies, streaming, Docker ports, certificates) is a networking bug in disguise.
**Needs first:** none

**You will be able to:**
- Trace one request from browser to server and back, naming every hop
- Diagnose 'connection refused', DNS and TLS problems with command-line tools
- Write accessible, semantic HTML

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 1.1 | C | IP addresses, ports, localhost vs 127.0.0.1 vs 0.0.0.0, LAN vs internet, NAT at concept level |
| 1.2 | C | DNS: resolution chain, A/CNAME records, TTL, the hosts file |
| 1.3 | C | TCP vs UDP; connection setup; why latency matters |
| 1.4 | C | TLS and HTTPS: handshake, certificates, what a certificate authority is, where TLS terminates |
| 1.5 | C | HTTP anatomy: request line, methods, status classes, headers, body; HTTP/1.1 vs 2 vs 3 at concept level |
| 1.6 | C | Caching and cookies: Cache-Control, ETag, Set-Cookie (HttpOnly, Secure, SameSite) |
| 1.7 | C | Same-origin policy and why CORS exists (preview) |
| 1.8 | C | Proxies: forward vs reverse, load balancer, ingress; where each sits in a real deployment |
| 1.9 | C | Tools: curl, ping, dig/nslookup, lsof or netstat ('what is listening on port 3000'), browser Network tab |
| 1.10 | C | Architecture vocabulary: browser, BFF, API (your FastAPI), database; where each runs (laptop, container, cluster, edge) |
| 1.11 | C | Document skeleton and semantic landmarks; heading outline |
| 1.12 | C | Forms: label, input types, textarea, name/value, submission, Enter-to-submit |
| 1.13 | C | Accessibility core: accessible name, roles, tab order, focus, alt text |
| 1.14 | W | Text, lists, links (rel), images, meta viewport, Open Graph tags |
| 1.15 | W | ARIA: live regions, aria-expanded/controls (native first, ARIA second) |
| 1.16 | W | Tables, details/summary, dialog; data-* attributes |
| 1.17 | A | IPv6; CDNs; the WebSocket upgrade handshake |
| 1.18 | A | HTTP/3 and QUIC |

**Lab:** Run a tiny local server (python -m http.server), fetch it with curl and the browser, and annotate every header you see. Write index.html for your personal site.
**Deliverable / done-when:** A one-page annotated diagram of a single request (DNS, TCP, TLS, HTTP, server) plus a validated, accessible index.html.

**Self-test (closed book):**
1. What happens between typing a URL and the first byte arriving?
2. Why does https://localhost:3000 differ from http://localhost:3000 as an origin?
3. What does a reverse proxy do that a forward proxy does not?

**Classic mistakes:**
- Confusing 'the server is down' with 'nothing is listening on that port'
- Using placeholder text instead of a real <label>

---

## Day 2 - CSS: the cascade, Flexbox and Grid
**Sun 29 Nov 2026 (weekend) | 5 h | Phase 1 - Web foundations, networking, CSS, Tailwind and UI craft | Project: P1 SiteKit**

**Time plan:** Learn 113 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 52 min
**Why today:** Layout is the skill that makes UI look professional; Flexbox and Grid between them solve almost every layout you will meet, on websites and in desktop apps alike.
**Needs first:** Day 1

**You will be able to:**
- Predict which CSS rule wins
- Build any layout with Flexbox or Grid and say why
- Make a region scroll correctly

**Decision cards today:** Card 1: Flexbox vs Grid

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 2.1 | C | Selectors; specificity arithmetic; cascade order; inheritance |
| 2.2 | C | Box model, box-sizing: border-box, margin collapse, display values |
| 2.3 | C | Units: px, rem, em, %, vw/vh/dvh, ch; when each is right |
| 2.4 | C | Typography: font stacks, scale, weight, line-height, text-overflow, line-clamp |
| 2.5 | C | Colour spaces, contrast, opacity; custom properties (scope, fallback) |
| 2.6 | C | Flexbox: axes, direction, justify/align, gap, wrap, grow/shrink/basis, the min-width:0 trap |
| 2.7 | C | Grid: tracks, fr, repeat, minmax, auto-fit/auto-fill, areas, placement |
| 2.8 | C | Flexbox vs Grid decision rule (one axis vs two) |
| 2.9 | C | Overflow and scroll containers; the height chain; min-height:0 so a flex child can scroll |
| 2.10 | C | Positioning: relative/absolute/fixed/sticky; stacking contexts and z-index |
| 2.11 | D | Decision card 1: Flexbox vs Grid (full card in DECISION_PLAYBOOK.md) |
| 2.12 | W | Pseudo-classes (:hover :focus-visible :not :is) and pseudo-elements |
| 2.13 | W | Borders, radius, shadows; outlines are for accessibility |
| 2.14 | W | Transitions, transforms, keyframes |
| 2.15 | A | @layer, :has(), subgrid, container queries, logical properties |

**Lab:** Rebuild four layouts from scratch: an app shell (Grid), a nav bar (Flexbox), an auto-fit card gallery (Grid), a centred modal. One lab contains a planted bug (a list that will not scroll).
**Deliverable / done-when:** Four layouts that survive resizing; you can name the layout tool for any region without hesitation.

**Self-test (closed book):**
1. Specificity of #a .b:hover versus div p.b?
2. Why does a flex child refuse to scroll until min-height:0?
3. When Grid, when Flexbox?

**Classic mistakes:**
- height:100vh on mobile (use dvh)
- Fixed pixel widths that break at small sizes

---

## Day 3 - Responsive design, theming, accessibility and Git
**Mon 30 Nov 2026 | 3 h | Phase 1 - Web foundations, networking, CSS, Tailwind and UI craft | Project: P1 SiteKit**

**Time plan:** Learn 71 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 39 min
**Why today:** This finishes your first shippable project and installs two habits you will use daily: audit your work, and commit small.
**Needs first:** Days 1-2

**You will be able to:**
- Make a site work from 360 px to 1440 px
- Ship light and dark themes
- Work in small Git commits with pull requests

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 3.1 | C | Mobile-first, viewport meta, breakpoints, fluid type and spacing with clamp() |
| 3.2 | C | Theming with custom properties; prefers-color-scheme; data-theme toggle; no flash on load |
| 3.3 | C | Accessibility audit: keyboard path, visible focus, WCAG AA contrast, reduced motion |
| 3.4 | C | Visual design rules that make UI look good: spacing scale, type scale, hierarchy, alignment, consistency |
| 3.5 | C | Git: init, add/commit, branches, merge, rebase at concept level, .gitignore, remotes, GitHub, pull requests |
| 3.6 | C | Modern CSS you will meet in real code: container queries, :has(), @layer, nesting, view transitions (concept) |
| 3.7 | W | Responsive images: srcset, picture, object-fit, aspect-ratio |
| 3.8 | W | Lighthouse and axe |
| 3.9 | W | Git beyond basics: resolving conflicts, stash, reflog, bisect |
| 3.10 | W | Animation performance: animate transform and opacity, will-change, avoiding layout thrash |
| 3.11 | A | CSS architecture styles (BEM, utilities) |

**Lab:** Finish SiteKit v0.1: a 3-page responsive site with dark mode. Push to GitHub and open a pull request to yourself.
**Deliverable / done-when:** SiteKit v0.1 tagged; Lighthouse accessibility 95+; keyboard-operable; at least 6 meaningful commits.

**Self-test (closed book):**
1. How do you check text contrast?
2. What does mobile-first change about how you write media queries?
3. Why commit small and often?

**Classic mistakes:**
- Desktop-first max-width queries that cascade badly
- Hard-coded colours that make dark mode a rewrite

---

## Day 4 - HTML and CSS in depth: media, SVG, tables, text, selectors, debugging, accessibility
**Tue 01 Dec 2026 | 3 h | Phase 1 - Web foundations, networking, CSS, Tailwind and UI craft | Project: P1 SiteKit**

**Time plan:** Learn 108 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 2 min
**Why today:** Days 1-3 gave you the core; this closes the gaps that separate a confident HTML/CSS developer from someone who only knows layout.
**Needs first:** Days 1-3

**You will be able to:**
- Mark up media, tables and rich text correctly
- Use advanced selectors, fonts, backgrounds and cascade layers
- Debug and test HTML, CSS and accessibility

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 4.1 | C | Audio and video in HTML: video and audio elements, controls, captions and transcripts, multimedia accessibility |
| 4.2 | C | Vector graphics in HTML: inline SVG and img with SVG, scaling, accessible labels |
| 4.3 | C | Tables done properly: thead/tbody, scope, caption, colspan, table accessibility, and styling tables (borders, striping, sticky header) |
| 4.4 | C | Advanced text semantics: blockquote, cite, abbr, time, code, definition lists; webpage metadata and Open Graph |
| 4.5 | C | Links and images in depth: relative vs absolute URLs, download, mailto, emphasis and importance (em vs strong), figure, srcset, lazy loading |
| 4.6 | C | Backgrounds and borders: gradients, multiple backgrounds, shadows; advanced styling effects (filters, blend modes, clip-path) |
| 4.7 | C | Text styling: web fonts (@font-face, font-display, WOFF2), styling links (link states), styling lists, text direction and logical properties |
| 4.8 | C | Selectors in depth: attribute selectors, combinators, pseudo-classes and pseudo-elements (:nth-child, :focus-within, ::marker) |
| 4.9 | C | Cascade layers (@layer) and organising CSS: file structure, custom properties, naming |
| 4.10 | C | Debugging HTML and CSS: validators, DevTools computed styles and cascade view |
| 4.11 | C | Accessibility depth: WAI-ARIA basics (roles, states, properties), accessibility tooling, accessibility troubleshooting, CSS and JavaScript accessibility pitfalls |
| 4.12 | W | Multiple-column layout: column-count and column-gap |
| 4.13 | W | Legacy layout awareness: floats and why they were replaced |
| 4.14 | A | Print stylesheets |

**Lab:** Build a documentation page and a data table page: an article with figure, video with captions, inline SVG chart, an accessible table, custom fonts, and a cascade-layered stylesheet. Validate and audit both.
**Deliverable / done-when:** Both pages pass the validator and an axe audit; you can explain every layer in the stylesheet.

**Self-test (closed book):**
1. When is an inline SVG better than an img?
2. What does @layer change about specificity?
3. Which ARIA attribute do you reach for first, and when should you not use ARIA at all?

**Classic mistakes:**
- Using tables for layout
- Loading web fonts with no font-display strategy

---

## Day 5 - Tailwind CSS v4: concepts, theme and the utility families
**Wed 02 Dec 2026 | 3 h | Phase 1 - Web foundations, networking, CSS, Tailwind and UI craft | Project: P1 SiteKit**

**Time plan:** Learn 110 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 0 min
**Why today:** You asked for HTML, CSS, then Tailwind before JavaScript: the same page, rebuilt, so you feel exactly what utility-first changes.
**Needs first:** Days 1-3

**You will be able to:**
- Style a whole page with utilities
- Configure the theme with design tokens
- Know which utility family answers any styling question

**Decision cards today:** Card 2: Plain CSS vs CSS Modules vs Tailwind vs CSS-in-JS

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 5.1 | C | Utility-first thinking: styling with utility classes, why it scales, comparing it with hand-written CSS |
| 5.2 | C | Installing Tailwind v4 (Vite plugin and CLI), editor setup (IntelliSense, class sorting), and how Tailwind detects classes in source files |
| 5.3 | C | Preflight, the base reset: what it changes and why |
| 5.4 | C | Hover, focus and other states: variants, group and peer, data-* and aria-* variants, stacking variants |
| 5.5 | C | Responsive design with breakpoints (mobile-first) and container queries |
| 5.6 | C | Dark mode and color-scheme |
| 5.7 | C | Theme variables with @theme, colors, the spacing scale, and custom design tokens |
| 5.8 | C | Adding custom styles: arbitrary values, @utility, @layer, and when to avoid @apply; functions and directives (@import, @source, @variant, theme functions) |
| 5.9 | D | Decision card 2: Plain CSS vs CSS Modules vs Tailwind vs CSS-in-JS (full card in DECISION_PLAYBOOK.md) |
| 5.10 | W | Layout utilities: display, position, overflow, z-index, aspect ratio, object fit, float and clear, isolation, visibility |
| 5.11 | W | Flexbox and grid utilities: flex, grid, gap, justify, align, place, order |
| 5.12 | W | Spacing and sizing utilities: margin, padding, space between, width, height, min and max sizes |
| 5.13 | W | Typography utilities: font family, size, weight, leading, tracking, text alignment and wrapping, line clamp, list styles, decoration |
| 5.14 | W | Backgrounds, borders and effects: background utilities, border width and radius, outline and ring, box shadow, opacity, blend modes |
| 5.15 | W | Transforms, transitions and animation: translate, scale, rotate, skew, transition utilities, animation, will-change |
| 5.16 | W | Interactivity and tables: cursor, user-select, pointer-events, scroll snap, resize, accent color, appearance, table layout and border collapse |

**Lab:** Build B3: rebuild your coffee-shop landing page in Tailwind, then add a pricing page and a dark theme driven by @theme tokens. Compare file size, readability and time with the hand-written CSS version.
**Deliverable / done-when:** A Tailwind page that matches the CSS version, with one custom design token set and zero custom CSS besides tokens.

**Self-test (closed book):**
1. What does Preflight reset?
2. How does Tailwind know which classes to generate?
3. When would you choose arbitrary values over a theme token?

**Classic mistakes:**
- Dynamically building class names ('bg-' + colour) so Tailwind cannot see them
- Overusing @apply and recreating the CSS you left

---

## Day 6 - UI craft for developers: hierarchy, colour, type, depth, icons, patterns
**Thu 03 Dec 2026 | 3 h | Phase 1 - Web foundations, networking, CSS, Tailwind and UI craft | Project: P1 SiteKit**

**Time plan:** Learn 110 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 0 min
**Why today:** You asked for apps that look good and scale. This is the day that turns a working layout into a product people trust: it comes right after Tailwind so every later build is designed on purpose.
**Needs first:** Days 1-3, 4, 5

**You will be able to:**
- Apply hierarchy, spacing, type and colour as one system
- Choose icons, imagery and UI patterns deliberately
- Critique and improve a screen, and work from a Figma file

**Decision cards today:** Card 20: Icons: SVG icon libraries vs inline SVG vs sprites vs icon fonts vs emoji; Card 22: Fonts: system stack vs self-hosted web fonts vs variable fonts vs a font CDN

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 6.1 | C | Visual hierarchy: size, weight, colour and spacing as the four levers; the squint test |
| 6.2 | C | A spacing system (4 or 8 pt scale), layout rhythm, and density (compact vs comfortable) |
| 6.3 | C | Type systems: scale, pairing, line length, line height, tabular figures for data |
| 6.4 | C | Colour systems: building a palette (HSL/OKLCH), semantic roles, contrast, dark-mode palettes |
| 6.5 | C | Elevation and depth: shadows, borders, overlays and surfaces as one system |
| 6.6 | C | Icons, imagery and illustration: icon sets, SVG, image treatment, empty-state art, brand assets |
| 6.7 | C | The UI pattern library: navigation (top, side, tabs, breadcrumbs), settings pages, forms, tables, cards, dashboards - where each is used |
| 6.8 | C | Design critique: reading a screen, five-minute fixes, studying real products and design systems and copying with understanding |
| 6.9 | D | Decision card 20: Icons: SVG icon libraries vs inline SVG vs sprites vs icon fonts vs emoji (full card in DECISION_PLAYBOOK.md) |
| 6.10 | D | Decision card 22: Fonts: system stack vs self-hosted web fonts vs variable fonts vs a font CDN (full card in DECISION_PLAYBOOK.md) |
| 6.11 | W | States and feedback designed on purpose: hover, focus, active, loading, success, error, empty |
| 6.12 | W | Design handoff: reading a Figma file (inspect, tokens, auto layout), exporting assets, building from a mockup |
| 6.13 | W | Basic Figma use; colour and motion accessibility |
| 6.14 | W | Filters, backdrop filters and masks |
| 6.15 | A | Brand identity and logo design |
| 6.16 | A | SVG and accessibility utilities (fill, stroke, forced-color-adjust) |

**Lab:** Build B-craft: redesign your coffee-shop landing page and the Support-ticket console mockup with the checklist: a token file (colour, spacing, type, shadow), an icon set, one empty state and one onboarding screen. Keep before and after screenshots.
**Deliverable / done-when:** A one-page 'polish checklist' you wrote, a token file in use, and measurable before/after screenshots of two screens.

**Self-test (closed book):**
1. What are the four levers of visual hierarchy, and how does the squint test use them?
2. Why use semantic colour roles instead of raw colours?
3. When is an icon-only button acceptable, and what must it have?

**Classic mistakes:**
- Adding more colours instead of fixing hierarchy and spacing
- Icon-only buttons with no accessible name

---

## Day 7 - JavaScript core: values, scope, functions, closures
**Fri 04 Dec 2026 | 3 h | Phase 2 - JavaScript, browser, tooling and realtime | Project: P1 SiteKit**

**Time plan:** Learn 85 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 25 min
**Why today:** Every later framework concept (React hooks, async callbacks, Electron IPC handlers) is scope and closures in disguise.
**Needs first:** none (you know Python)

**You will be able to:**
- Predict coercion, equality and scope results
- Explain closures with examples
- Write small, pure, testable functions

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 7.1 | C | const/let (var avoided); naming; reassignment vs mutation |
| 7.2 | C | Types, typeof, NaN, floating point (0.1+0.2), BigInt at concept level |
| 7.3 | C | Coercion and equality: ===, truthy/falsy list, == pitfalls, explicit conversion |
| 7.4 | C | Operators: arithmetic, logical, ??, ?., ternary, compound assignment |
| 7.5 | C | Functions: declarations, expressions, arrows, defaults, rest; functions as values |
| 7.6 | C | Scope: block, function, global; shadowing; hoisting and the temporal dead zone |
| 7.7 | C | Closures: what a function remembers; counters, factories, memoize, once |
| 7.8 | C | The call stack and how JavaScript executes a line (preview of the event loop) |
| 7.9 | W | Running JS: browser console, module scripts, Node REPL |
| 7.10 | W | Control flow, strings, template literals (same ideas as Python) |
| 7.11 | W | Dates and Intl for display |
| 7.12 | A | strict mode, IIFE, labels |

**Lab:** Write a utils module: clamp, slugify, memoize, once, formatTime (Intl); test each with assertions you write.
**Deliverable / done-when:** All helpers pass your own tests; you can explain each closure aloud.

**Self-test (closed book):**
1. What does a for-loop with var and setTimeout print, and why?
2. null vs undefined?
3. Why is const not immutability?

**Classic mistakes:**
- Loop-variable closure bug with var
- Trusting == to 'do what I mean'

---

## Day 8 - JavaScript core II: objects, arrays, immutability, modules, errors
**Sat 05 Dec 2026 (weekend) | 5 h | Phase 2 - JavaScript, browser, tooling and realtime | Project: P1 SiteKit**

**Time plan:** Learn 67 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 98 min
**Why today:** Immutable data handling is the biggest prerequisite for React, and error handling is what separates scripts from software.
**Needs first:** Day 7

**You will be able to:**
- Transform data with array methods
- Update objects and arrays without mutating
- Organise code with ES modules and handle errors

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 8.1 | C | Value vs reference; mutation; shallow vs deep copy; structuredClone |
| 8.2 | C | Destructuring (nested, defaults, rename); rest and spread |
| 8.3 | C | Array methods: map, filter, find, some, every, reduce (trace it by hand), flat, includes; mutating vs non-mutating |
| 8.4 | C | Immutable update patterns: add, update by id, remove |
| 8.5 | C | ES modules: named/default exports, imports, live bindings |
| 8.6 | C | Errors: throw, try/catch/finally, Error subclasses, error propagation |
| 8.7 | W | Objects (like Python dicts), Object.keys/values/entries, Map and Set, JSON |
| 8.8 | W | this (four rules plus arrows); classes: extends, #private, getters |
| 8.9 | W | Sorting correctly (comparators; toSorted) |
| 8.10 | A | Symbol, Proxy, recursion |

**Lab:** Build an inventory module (add, update, remove, group, search) of pure functions with tests; prove with Object.freeze that nothing mutates.
**Deliverable / done-when:** Tests pass against frozen input; modules import cleanly.

**Self-test (closed book):**
1. Why does [...arr] not protect nested objects?
2. Trace reduce on [1,2,3] with initial value 10.
3. What does a custom Error subclass give you?

**Classic mistakes:**
- Mutating data then wondering why the UI did not update
- Swallowing errors with an empty catch

---

## Day 9 - The DOM, events and browser storage
**Sun 06 Dec 2026 (weekend) | 5 h | Phase 2 - JavaScript, browser, tooling and realtime | Project: P1 SiteKit**

**Time plan:** Learn 77 min of 165 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 120 min | Self-test and retrieval 15 min | Slack 88 min
**Why today:** Even when React later hides the DOM, event flow and delegation explain how frameworks, Electron renderers and browser extensions all work.
**Needs first:** Days 1-8

**You will be able to:**
- Build interactivity with plain DOM APIs
- Use event delegation
- Prevent XSS in rendering code

**Decision cards today:** Card 12: localStorage vs IndexedDB vs cookies vs SQLite (desktop)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 9.1 | C | DOM tree; selecting; creating and updating; textContent vs innerHTML (how XSS works) |
| 9.2 | C | Events: listeners, target vs currentTarget, bubbling vs capture, preventDefault |
| 9.3 | C | Event delegation and why it works |
| 9.4 | C | Key events: click, input, change, submit, keydown (Enter vs Shift+Enter), focus; passive listeners |
| 9.5 | C | Browser storage: localStorage and sessionStorage (JSON), cookies at concept level |
| 9.6 | C | Accessibility in JS: managing focus, aria-expanded toggles, keyboard operation |
| 9.7 | D | Decision card 12: localStorage vs IndexedDB vs cookies vs SQLite (desktop) (full card in DECISION_PLAYBOOK.md) |
| 9.8 | W | Forms in JS: FormData, constraint validation |
| 9.9 | W | Timers; debounce and throttle built from closures; requestAnimationFrame |
| 9.10 | W | Observers: IntersectionObserver, ResizeObserver, MutationObserver; clipboard; scroll control |
| 9.11 | A | IndexedDB; Shadow DOM and web components |

**Lab:** Make SiteKit interactive: persisted theme toggle, accessible mobile menu, debounced search over a list, validated contact form.
**Deliverable / done-when:** SiteKit v0.2: everything works by keyboard; theme survives reload.

**Self-test (closed book):**
1. Why does one listener on a list catch clicks on items added later?
2. textContent vs innerHTML for user text?
3. target vs currentTarget?

**Classic mistakes:**
- innerHTML with user-supplied text
- A listener per item instead of delegation

---

## Day 10 - Browser APIs and events in depth
**Mon 07 Dec 2026 | 3 h | Phase 2 - JavaScript, browser, tooling and realtime | Project: P1 SiteKit**

**Time plan:** Learn 86 min of 110 (core items count 9 min each, including the Apply line; decision cards 10) | Lab 60 min | Self-test and retrieval 10 min | Slack 24 min
**Why today:** Day 9 gave you the working set; this is the rest of the browser surface you will meet in real apps and in Electron renderers.
**Needs first:** Days 1-9

**You will be able to:**
- Navigate and measure the DOM
- Handle mouse, pointer, drag and custom events
- Control page loading and use observers

**Decision cards today:** none (every core item still carries its *Where it is used* and *When NOT to use it* lines)

**Syllabus** (C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 10.1 | C | DOM navigation: parent, children, siblings, closest; DOM node properties; attributes vs properties |
| 10.2 | C | Styles and classes from JavaScript: classList, style, getComputedStyle |
| 10.3 | C | Sizes, scrolling and coordinates: clientWidth, offsetHeight, scrollTop, getBoundingClientRect, scrollIntoView |
| 10.4 | C | Mouse and pointer events: mouse events basics, mouseenter and mouseleave vs mouseover and mouseout, pointer events |
| 10.5 | C | Drag and drop: mouse-driven drag and the HTML drag-and-drop API for files |
| 10.6 | C | Custom events: CustomEvent and dispatchEvent |
| 10.7 | C | Page lifecycle: DOMContentLoaded vs load, script async and defer, onload and onerror for resources |
| 10.8 | C | Forms in depth: form elements, focus and blur, input and change events, submit handling, constraint validation |
| 10.9 | C | Scroll and observers: scroll events, MutationObserver, IntersectionObserver, ResizeObserver |
| 10.10 | W | Selection and Range, the clipboard, fullscreen, and the Notifications API basics |
| 10.11 | A | Web components and Shadow DOM |

**Lab:** Build B4b: a kanban board with drag and drop between columns, keyboard-accessible alternatives, custom events for 'card moved', and an infinite-scroll column using IntersectionObserver.
**Deliverable / done-when:** Cards can be moved by mouse, touch and keyboard; the board announces moves to assistive technology.

**Self-test (closed book):**
1. Why use pointer events instead of mouse and touch events separately?
2. When does DOMContentLoaded fire compared with load?
3. What does getBoundingClientRect return and when is it stale?

**Classic mistakes:**
- Reading layout (offsetHeight) inside a loop that also writes styles
- Drag and drop with no keyboard alternative

---
