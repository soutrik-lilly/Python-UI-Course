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

**Coverage checklist, in teaching order** (every row carries the layer that teaches it, [L1] to [L6]; C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 1.1 | C | [L1] IP addresses, ports, localhost vs 127.0.0.1 vs 0.0.0.0, LAN vs internet, NAT at concept level |
| 1.2 | C | [L1] DNS: resolution chain, A/CNAME records, TTL, the hosts file |
| 1.3 | C | [L1] TCP vs UDP; connection setup; why latency matters |
| 1.4 | C | [L1] TLS and HTTPS: handshake, certificates, what a certificate authority is, where TLS terminates |
| 1.5 | C | [L2] Tools: curl, ping, dig/nslookup, lsof or netstat ('what is listening on port 3000'), browser Network tab |
| 1.6 | C | [L3] HTTP anatomy: request line, methods, status classes, headers, body; HTTP/1.1 vs 2 vs 3 at concept level |
| 1.7 | C | [L3] Caching and cookies: Cache-Control, ETag, Set-Cookie (HttpOnly, Secure, SameSite) |
| 1.8 | A | [L3] HTTP/3 and QUIC |
| 1.9 | C | [L4] Document skeleton and semantic landmarks; heading outline |
| 1.10 | C | [L4] Forms: label, input types, textarea, name/value, submission, Enter-to-submit |
| 1.11 | W | [L4] Text, lists, links (rel), images, meta viewport, Open Graph tags |
| 1.12 | W | [L4] Tables, details/summary, dialog; data-* attributes |
| 1.13 | C | [L5] Accessibility core: accessible name, roles, tab order, focus, alt text |
| 1.14 | W | [L5] ARIA: live regions, aria-expanded/controls (native first, ARIA second) |
| 1.15 | C | [L6] Same-origin policy and why CORS exists (preview) |
| 1.16 | C | [L6] Proxies: forward vs reverse, load balancer, ingress; where each sits in a real deployment |
| 1.17 | C | [L6] Architecture vocabulary: browser, BFF, API (your FastAPI), database; where each runs (laptop, container, cluster, edge) |
| 1.18 | A | [L6] IPv6; CDNs; the WebSocket upgrade handshake |

**Items per layer:** L1 4, L2 1, L3 3, L4 4, L5 2, L6 4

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

**Coverage checklist, in teaching order** (every row carries the layer that teaches it, [L1] to [L6]; C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 2.1 | C | [L1] Selectors; specificity arithmetic; cascade order; inheritance |
| 2.2 | C | [L1] Colour spaces, contrast, opacity; custom properties (scope, fallback) |
| 2.3 | W | [L1] Pseudo-classes (:hover :focus-visible :not :is) and pseudo-elements |
| 2.4 | C | [L2] Box model, box-sizing: border-box, margin collapse, display values |
| 2.5 | C | [L2] Units: px, rem, em, %, vw/vh/dvh, ch; when each is right |
| 2.6 | C | [L2] Typography: font stacks, scale, weight, line-height, text-overflow, line-clamp |
| 2.7 | W | [L2] Borders, radius, shadows; outlines are for accessibility |
| 2.8 | C | [L3] Flexbox: axes, direction, justify/align, gap, wrap, grow/shrink/basis, the min-width:0 trap |
| 2.9 | C | [L4] Grid: tracks, fr, repeat, minmax, auto-fit/auto-fill, areas, placement |
| 2.10 | C | [L5] Flexbox vs Grid decision rule (one axis vs two) |
| 2.11 | C | [L5] Overflow and scroll containers; the height chain; min-height:0 so a flex child can scroll |
| 2.12 | C | [L5] Positioning: relative/absolute/fixed/sticky; stacking contexts and z-index |
| 2.13 | D | [L5] Decision card 1: Flexbox vs Grid (full card in DECISION_PLAYBOOK.md) |
| 2.14 | W | [L5] Transitions, transforms, keyframes |
| 2.15 | A | [L5] @layer, :has(), subgrid, container queries, logical properties |

**Items per layer:** L1 3, L2 4, L3 1, L4 1, L5 6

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

**Coverage checklist, in teaching order** (every row carries the layer that teaches it, [L1] to [L6]; C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 3.1 | C | [L1] Mobile-first, viewport meta, breakpoints, fluid type and spacing with clamp() |
| 3.2 | C | [L1] Modern CSS you will meet in real code: container queries, :has(), @layer, nesting, view transitions (concept) |
| 3.3 | W | [L1] Responsive images: srcset, picture, object-fit, aspect-ratio |
| 3.4 | C | [L2] Theming with custom properties; prefers-color-scheme; data-theme toggle; no flash on load |
| 3.5 | C | [L3] Accessibility audit: keyboard path, visible focus, WCAG AA contrast, reduced motion |
| 3.6 | C | [L4] Git: init, add/commit, branches, merge, rebase at concept level, .gitignore, remotes, GitHub, pull requests |
| 3.7 | W | [L4] Git beyond basics: resolving conflicts, stash, reflog, bisect |
| 3.8 | C | [L5] Visual design rules that make UI look good: spacing scale, type scale, hierarchy, alignment, consistency |
| 3.9 | W | [L5] Lighthouse and axe |
| 3.10 | W | [L5] Animation performance: animate transform and opacity, will-change, avoiding layout thrash |
| 3.11 | A | [L5] CSS architecture styles (BEM, utilities) |

**Items per layer:** L1 3, L2 1, L3 1, L4 2, L5 4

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

**Coverage checklist, in teaching order** (every row carries the layer that teaches it, [L1] to [L6]; C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 4.1 | C | [L1] Audio and video in HTML: video and audio elements, controls, captions and transcripts, multimedia accessibility |
| 4.2 | C | [L1] Vector graphics in HTML: inline SVG and img with SVG, scaling, accessible labels |
| 4.3 | C | [L1] Tables done properly: thead/tbody, scope, caption, colspan, table accessibility, and styling tables (borders, striping, sticky header) |
| 4.4 | C | [L1] Advanced text semantics: blockquote, cite, abbr, time, code, definition lists; webpage metadata and Open Graph |
| 4.5 | C | [L1] Links and images in depth: relative vs absolute URLs, download, mailto, emphasis and importance (em vs strong), figure, srcset, lazy loading |
| 4.6 | C | [L2] Accessibility depth: WAI-ARIA basics (roles, states, properties), accessibility tooling, accessibility troubleshooting, CSS and JavaScript accessibility pitfalls |
| 4.7 | C | [L3] Backgrounds and borders: gradients, multiple backgrounds, shadows; advanced styling effects (filters, blend modes, clip-path) |
| 4.8 | C | [L3] Text styling: web fonts (@font-face, font-display, WOFF2), styling links (link states), styling lists, text direction and logical properties |
| 4.9 | C | [L3] Selectors in depth: attribute selectors, combinators, pseudo-classes and pseudo-elements (:nth-child, :focus-within, ::marker) |
| 4.10 | W | [L3] Multiple-column layout: column-count and column-gap |
| 4.11 | C | [L4] Cascade layers (@layer) and organising CSS: file structure, custom properties, naming |
| 4.12 | C | [L4] Debugging HTML and CSS: validators, DevTools computed styles and cascade view |
| 4.13 | W | [L4] Legacy layout awareness: floats and why they were replaced |
| 4.14 | A | [L4] Print stylesheets |

**Items per layer:** L1 5, L2 1, L3 4, L4 4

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

**Coverage checklist, in teaching order** (every row carries the layer that teaches it, [L1] to [L6]; C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 5.1 | C | [L1] Utility-first thinking: styling with utility classes, why it scales, comparing it with hand-written CSS |
| 5.2 | C | [L2] Installing Tailwind v4 (Vite plugin and CLI), editor setup (IntelliSense, class sorting), and how Tailwind detects classes in source files |
| 5.3 | C | [L2] Preflight, the base reset: what it changes and why |
| 5.4 | C | [L3] Hover, focus and other states: variants, group and peer, data-* and aria-* variants, stacking variants |
| 5.5 | C | [L3] Responsive design with breakpoints (mobile-first) and container queries |
| 5.6 | C | [L3] Dark mode and color-scheme |
| 5.7 | C | [L4] Theme variables with @theme, colors, the spacing scale, and custom design tokens |
| 5.8 | C | [L4] Adding custom styles: arbitrary values, @utility, @layer, and when to avoid @apply; functions and directives (@import, @source, @variant, theme functions) |
| 5.9 | W | [L5] Layout utilities: display, position, overflow, z-index, aspect ratio, object fit, float and clear, isolation, visibility |
| 5.10 | W | [L5] Flexbox and grid utilities: flex, grid, gap, justify, align, place, order |
| 5.11 | W | [L5] Spacing and sizing utilities: margin, padding, space between, width, height, min and max sizes |
| 5.12 | W | [L5] Typography utilities: font family, size, weight, leading, tracking, text alignment and wrapping, line clamp, list styles, decoration |
| 5.13 | W | [L5] Backgrounds, borders and effects: background utilities, border width and radius, outline and ring, box shadow, opacity, blend modes |
| 5.14 | W | [L5] Transforms, transitions and animation: translate, scale, rotate, skew, transition utilities, animation, will-change |
| 5.15 | W | [L5] Interactivity and tables: cursor, user-select, pointer-events, scroll snap, resize, accent color, appearance, table layout and border collapse |
| 5.16 | D | [L6] Decision card 2: Plain CSS vs CSS Modules vs Tailwind vs CSS-in-JS (full card in DECISION_PLAYBOOK.md) |

**Items per layer:** L1 1, L2 2, L3 3, L4 2, L5 7, L6 1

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

**Coverage checklist, in teaching order** (every row carries the layer that teaches it, [L1] to [L6]; C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 6.1 | C | [L1] Visual hierarchy: size, weight, colour and spacing as the four levers; the squint test |
| 6.2 | C | [L2] A spacing system (4 or 8 pt scale), layout rhythm, and density (compact vs comfortable) |
| 6.3 | C | [L2] Type systems: scale, pairing, line length, line height, tabular figures for data |
| 6.4 | D | [L2] Decision card 22: Fonts: system stack vs self-hosted web fonts vs variable fonts vs a font CDN (full card in DECISION_PLAYBOOK.md) |
| 6.5 | C | [L3] Colour systems: building a palette (HSL/OKLCH), semantic roles, contrast, dark-mode palettes |
| 6.6 | C | [L3] Elevation and depth: shadows, borders, overlays and surfaces as one system |
| 6.7 | W | [L3] Filters, backdrop filters and masks |
| 6.8 | C | [L4] Icons, imagery and illustration: icon sets, SVG, image treatment, empty-state art, brand assets |
| 6.9 | C | [L4] The UI pattern library: navigation (top, side, tabs, breadcrumbs), settings pages, forms, tables, cards, dashboards - where each is used |
| 6.10 | D | [L4] Decision card 20: Icons: SVG icon libraries vs inline SVG vs sprites vs icon fonts vs emoji (full card in DECISION_PLAYBOOK.md) |
| 6.11 | W | [L4] States and feedback designed on purpose: hover, focus, active, loading, success, error, empty |
| 6.12 | A | [L4] SVG and accessibility utilities (fill, stroke, forced-color-adjust) |
| 6.13 | C | [L5] Design critique: reading a screen, five-minute fixes, studying real products and design systems and copying with understanding |
| 6.14 | W | [L5] Design handoff: reading a Figma file (inspect, tokens, auto layout), exporting assets, building from a mockup |
| 6.15 | W | [L5] Basic Figma use; colour and motion accessibility |
| 6.16 | A | [L5] Brand identity and logo design |

**Items per layer:** L1 1, L2 3, L3 3, L4 5, L5 4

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

**Coverage checklist, in teaching order** (every row carries the layer that teaches it, [L1] to [L6]; C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 7.1 | C | [L1] const/let (var avoided); naming; reassignment vs mutation |
| 7.2 | C | [L1] Types, typeof, NaN, floating point (0.1+0.2), BigInt at concept level |
| 7.3 | C | [L1] Coercion and equality: ===, truthy/falsy list, == pitfalls, explicit conversion |
| 7.4 | C | [L1] Operators: arithmetic, logical, ??, ?., ternary, compound assignment |
| 7.5 | W | [L1] Running JS: browser console, module scripts, Node REPL |
| 7.6 | W | [L1] Control flow, strings, template literals (same ideas as Python) |
| 7.7 | W | [L1] Dates and Intl for display |
| 7.8 | C | [L2] Functions: declarations, expressions, arrows, defaults, rest; functions as values |
| 7.9 | C | [L3] Scope: block, function, global; shadowing; hoisting and the temporal dead zone |
| 7.10 | A | [L3] strict mode, IIFE, labels |
| 7.11 | C | [L4] Closures: what a function remembers; counters, factories, memoize, once |
| 7.12 | C | [L5] The call stack and how JavaScript executes a line (preview of the event loop) |

**Items per layer:** L1 7, L2 1, L3 2, L4 1, L5 1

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

**Coverage checklist, in teaching order** (every row carries the layer that teaches it, [L1] to [L6]; C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 8.1 | C | [L1] Value vs reference; mutation; shallow vs deep copy; structuredClone |
| 8.2 | C | [L2] Destructuring (nested, defaults, rename); rest and spread |
| 8.3 | C | [L2] Array methods: map, filter, find, some, every, reduce (trace it by hand), flat, includes; mutating vs non-mutating |
| 8.4 | W | [L2] Objects (like Python dicts), Object.keys/values/entries, Map and Set, JSON |
| 8.5 | W | [L2] Sorting correctly (comparators; toSorted) |
| 8.6 | C | [L3] Immutable update patterns: add, update by id, remove |
| 8.7 | C | [L4] ES modules: named/default exports, imports, live bindings |
| 8.8 | W | [L4] this (four rules plus arrows); classes: extends, #private, getters |
| 8.9 | C | [L5] Errors: throw, try/catch/finally, Error subclasses, error propagation |
| 8.10 | A | [L5] Symbol, Proxy, recursion |

**Items per layer:** L1 1, L2 4, L3 1, L4 2, L5 2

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

**Coverage checklist, in teaching order** (every row carries the layer that teaches it, [L1] to [L6]; C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 9.1 | C | [L1] DOM tree; selecting; creating and updating; textContent vs innerHTML (how XSS works) |
| 9.2 | C | [L2] Events: listeners, target vs currentTarget, bubbling vs capture, preventDefault |
| 9.3 | C | [L2] Event delegation and why it works |
| 9.4 | C | [L2] Key events: click, input, change, submit, keydown (Enter vs Shift+Enter), focus; passive listeners |
| 9.5 | W | [L2] Observers: IntersectionObserver, ResizeObserver, MutationObserver; clipboard; scroll control |
| 9.6 | C | [L3] Browser storage: localStorage and sessionStorage (JSON), cookies at concept level |
| 9.7 | D | [L3] Decision card 12: localStorage vs IndexedDB vs cookies vs SQLite (desktop) (full card in DECISION_PLAYBOOK.md) |
| 9.8 | W | [L3] Forms in JS: FormData, constraint validation |
| 9.9 | W | [L3] Timers; debounce and throttle built from closures; requestAnimationFrame |
| 9.10 | A | [L3] IndexedDB; Shadow DOM and web components |
| 9.11 | C | [L5] Accessibility in JS: managing focus, aria-expanded toggles, keyboard operation |

**Items per layer:** L1 1, L2 4, L3 5, L4 0, L5 1 (L4: taught through the lab and assignments, no separate checklist item)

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

**Coverage checklist, in teaching order** (every row carries the layer that teaches it, [L1] to [L6]; C = master it, D = decision card, W = working knowledge with docs open, A = aware it exists; every C item ships with an Apply line: where it is used, why, when NOT)

| # | Tier | Topic |
|---|---|---|
| 10.1 | C | [L1] DOM navigation: parent, children, siblings, closest; DOM node properties; attributes vs properties |
| 10.2 | C | [L1] Styles and classes from JavaScript: classList, style, getComputedStyle |
| 10.3 | C | [L1] Sizes, scrolling and coordinates: clientWidth, offsetHeight, scrollTop, getBoundingClientRect, scrollIntoView |
| 10.4 | C | [L2] Mouse and pointer events: mouse events basics, mouseenter and mouseleave vs mouseover and mouseout, pointer events |
| 10.5 | C | [L2] Drag and drop: mouse-driven drag and the HTML drag-and-drop API for files |
| 10.6 | C | [L3] Custom events: CustomEvent and dispatchEvent |
| 10.7 | A | [L3] Web components and Shadow DOM |
| 10.8 | C | [L4] Page lifecycle: DOMContentLoaded vs load, script async and defer, onload and onerror for resources |
| 10.9 | C | [L5] Forms in depth: form elements, focus and blur, input and change events, submit handling, constraint validation |
| 10.10 | C | [L5] Scroll and observers: scroll events, MutationObserver, IntersectionObserver, ResizeObserver |
| 10.11 | W | [L5] Selection and Range, the clipboard, fullscreen, and the Notifications API basics |

**Items per layer:** L1 3, L2 2, L3 2, L4 1, L5 3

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
