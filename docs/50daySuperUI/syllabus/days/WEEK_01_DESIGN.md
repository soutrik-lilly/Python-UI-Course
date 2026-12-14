# Week 1 design pack - CSS, responsive design, HTML and CSS in depth, Tailwind
**Days:** 2-5
**Built days:** 2 (cc-course/d2)

Written 11 Dec 2026 from the template `method/WEEK_DESIGN_TEMPLATE.md`. **Day 2 was built before this rule existed;** it was audited against this pack, which added exercise C1. Days 3 to 5 are designed here and built only after approval.

## A. Goal and gate
- **What the learner can build alone at the end of the week:** a responsive, accessible, themed multi-page site and a kit of everyday components (buttons in every state, pills, tabs, notices, a ribbon, a skeleton, a drawer, a data table, a cinematic hero), in plain CSS and in Tailwind, and say which tool fits which region.
- **The week's gate** (from `WEEKS.md`): style a page from an empty file with Flexbox and Grid; predict which rule wins; explain the box model.
- **AgentDesk:** `index.css` theme tokens and `cva` badges are this week's CSS; its `Button`, `Tabs`, `StatusBadge`, `Notice`, `Skeleton`, `Drawer` and `DataTable` are the components practised. **Apopax:** its window layout is Flexbox and Grid.

## B. Reference survey
Inspected on 11 Dec 2026 in headless Chromium at 1440 by 900, with the same measuring script on every page (elements, buttons, tables, tabs, dialogs, inputs, icons, badge-like classes; elements using Flexbox, Grid, sticky or fixed positioning; scroll containers; transitions; custom properties; media queries), plus a screenshot. The sandbox can reach only approved domains, so **some pages loaded without their stylesheets**; their layout numbers are marked invalid.

| # | Kind | Product | How it was inspected | Valid? | Components and techniques found |
|---|---|---|---|---|---|
| 1 | the learner's own code (dashboard) | AgentDesk Validation | source read (`components/ui/*`, `index.css`) | yes | `Button` (4 variants, 3 sizes, disabled), `Tabs` (underline, -1 px margin, `aria-selected`), `DataTable` (tinted header, no-wrap headers, row hover, no line under the last row), `Drawer` (fixed right panel, `min-h-0 flex-1 overflow-y-auto`), `StatusBadge` and `Notice` (4 tones, AA-checked), `Skeleton` (pulse, reduced motion), tokens with a `.dark` override, one global `:focus-visible` ring |
| 2 | government data app | clinicaltrials.gov (search results) | Chromium, full CSS | **yes** | 208 buttons, 137 form fields (filters), 20 badge-like elements, 180 flex and 10 grid elements, 3 sticky, 9 fixed, 3 scroll containers, 228 elements with transitions, 1,234 custom properties, 548 media queries |
| 3 | pharma marketing | zepbound.lilly.com | Chromium, full CSS, screenshot | **yes** | a dismissible announcement bar; a hero with a large rounded panel over a full-colour product image; the logo and menu in a pill-shaped capsule; a round icon button; an accent-coloured word in the headline; a fixed bottom safety panel with an expand button. 58 flex, 39 grid, 706 custom properties, 66 media queries, own font |
| 4 | government information | fda.gov/drugs | Chromium, screenshot | mostly | a notice with a coloured left bar and an icon; a dark header with outlined icon buttons; a back link with an arrow; an "In this section" disclosure; a fixed "Feedback" side tab with rotated text; a three-column card grid with images; 290 media queries |
| 5 | financial dashboard | finance.yahoo.com (most active) | Chromium | **HTML only** (stylesheets blocked) | a table with 12 header cells, 9 tabs, 3 dialogs, 24 buttons |
| 6 | web app | github.com (a repository) | Chromium | **HTML only** | a file table, 5 navigation landmarks, 20 buttons, 193 SVG icons, `aria-current` on the current tab |
| 7 | developer product page | npmjs.com (a package) | Chromium | **HTML only** | 5 tabs, 23 SVG icons |
| 8 | marketing (cinematic) | tesla.com, spacex.com | **not reachable** from the sandbox; published analyses, **unofficial** | indicative | full-viewport photo or video sections; a navigation bar with no background over the hero; Tesla: a frosted bar on scroll, two calls to action, product tiles; SpaceX: a black canvas, uppercase spaced headings, one outlined pill button per band, a hamburger menu on phones |
| - | news | bbc.com, apnews.com | failed (a redirect to a domain not approved; a 403 for the headless browser) | **no** | none |

## C. Component and concept inventory
| Component or concept | Seen in | Home | Exercise or example |
|---|---|---|---|
| button variants, sizes, icon button | AgentDesk, FDA, Zepbound, GitHub | Day 2 | C1 |
| button states: hover, pressed, focus, disabled, loading | AgentDesk, clinicaltrials.gov | Day 2 | C1; Session 2 (2.3) |
| status pills and badges | AgentDesk, clinicaltrials.gov | Day 2 | C1 |
| underline tabs (the look; scrolling on a phone) | AgentDesk, Yahoo, npm, GitHub | Day 2 | C1 |
| tab keyboard behaviour (arrows, Home, End) | AgentDesk | later: Day 9 (needs JavaScript) | - |
| notices and alerts | AgentDesk, FDA | Day 2 | C1 |
| corner ribbon | (classic pattern) | Day 2 | C1; Session 5 (5.2, 5.3) |
| loading skeleton | AgentDesk | Day 2 | C1 |
| side drawer (layout) | AgentDesk, Zepbound's fixed panel | Day 2 | C1; H1 |
| drawer focus trap, Escape, focus return | AgentDesk | later: Day 9 and Day 27 (needs JavaScript) | - |
| centred modal | Yahoo (dialogs) | Day 2 | E1 |
| nav bar with Flexbox | every site | Day 2 | Session 4 build |
| card grid with `auto-fit` | FDA, Corner Cup | Day 2 | M1 |
| app shell and a scrolling list | AgentDesk, clinicaltrials.gov | Day 2 | H1; M2 |
| sticky header | clinicaltrials.gov, Zepbound | Day 2 | Session 5 (5.2) |
| dark mode by tokens | AgentDesk (`.dark`) | Day 3 | the Day 3 lab |
| responsive header that collapses to a menu button | FDA, Zepbound, SpaceX | Day 3 | the Day 3 lab |
| cinematic hero (plain CSS) | Tesla, SpaceX (unofficial), Zepbound | Day 3 | the Day 3 lab |
| announcement bar; fixed side tab | Zepbound; FDA | Day 3 (optional) | the Day 3 lab extensions |
| data table | AgentDesk, Yahoo, GitHub | Day 4 | the Day 4 lab |
| disclosure (`<details>`) | FDA | Day 4 | the Day 4 lab |
| cinematic page in Tailwind; product tiles; scroll snap | Tesla, SpaceX (unofficial) | Day 5 | the Day 5 lab |
| C1 in Tailwind | AgentDesk (`cva`) | Day 5 (stretch) | the Day 5 stretch |
| frosted bar on scroll (`backdrop-filter`) | Tesla (unofficial), AgentDesk's drawer backdrop | later: Day 6 (6.7 filters and backdrop filters) | - |
| dropdowns, tooltips, toasts | Yahoo, GitHub | later: Day 27 (Radix, focus management) | - |
| breadcrumbs, pagination | FDA (back link) | later: Day 6 (6.9 the pattern library) | - |

## D. Day designs

### Day 2 - CSS: the cascade, Flexbox and Grid (built)
- **Depth plan:** (recorded after the build) **Heavy:** the cascade and specificity (Session 2), the box model and units (Session 3), Flexbox and Grid with their minimum-size traps (Session 4), the height chain and stacking contexts (Session 5), and the everyday components (C1): they are used on every screen the learner will build, AgentDesk included, so they got five sessions, six exercises plus C1, and 89 revision questions. **Light:** the newest CSS (5.4, recognise only), keyframes beyond press feedback and a skeleton, line-clamp details. **Cost:** already in the calendar (all five weekday hours, C1 from Week 2's buffer).
- **Examples:** the six screenshots of Corner Cup; AgentDesk's `Button`, `Tabs`, `Drawer`; FDA's notice bar; Zepbound's pill buttons; the tab rows of Yahoo and npm.
- **Explanation angles:** five sessions with the runbook loop; "From Python" boxes (BeautifulSoup selectors, pathlib's `..`, settings precedence, module constants); for components, "what every copy shares, what varies, every state".
- **Exercises:** E0, E1, E2, M1, M2, H1, C1
- **Assignment:** style Corner Cup's four pages ("The project", at the end of `EXERCISES.md`).
- **Theory questions:** the 15 "Check yourself" questions (answers in `SOLUTIONS.md`).
- **Interview questions:** per section in `LESSON.md` and per exercise in `EXERCISES.md`.
- **Mix and match:** the header and the gallery each built with Flexbox and with Grid, with two decision records.

### Day 3 - Responsive design, theming, accessibility and Git (to build)
- **Depth plan:** **Heavy:** mobile-first responsive design and `clamp()` (every page the learner builds), theming with custom properties and dark mode without a flash on load (AgentDesk's `.dark` block), the accessibility audit (keyboard path, focus, contrast in both themes), and the cinematic hero (responsive images, `object-fit`). **Medium:** Git; the learner uses it at work, so the session's recall first finds which parts are solid, and conflicts, `rebase` and `reflog` get worked examples only where it shows gaps. **Light:** Lighthouse and axe as tools (shown once, used in the lab), CSS architecture styles (recognise only). **Cost:** to be measured when the lesson is designed; it may exceed Day 3's 39 minutes of slack, and if so it takes Week 2's last buffer hour first, then moves the calendar (R17).
- **Examples:** AgentDesk's `.dark` block and its measured contrast fixes; FDA's and Zepbound's headers collapsing on a phone; the Tesla and SpaceX heroes (unofficial analyses); Zepbound's announcement bar; FDA's side tab.
- **Explanation angles:** mobile-first as a habit; why tokens make dark mode one block of CSS; `clamp()` for type; why a photo needs a dark layer before text goes on it; the "From Python" link: settings per environment, like `.dark` per theme.
- **Exercises:** to be decided when Day 3 is built, around the three targets: the C1 kit in dark mode, the collapsing header, the plain-CSS cinematic hero.
- **Assignment:** SiteKit v0.1 (the syllabus lab), with the cinematic hero on its home page and dark mode throughout.
- **Theory questions:** media versus container queries; what `prefers-color-scheme` reads; contrast in both themes; merge versus rebase.
- **Interview questions:** the design map's Day 3 list, plus: how would you avoid a flash of the wrong theme on load?
- **Mix and match:** a media query versus a container query for the same card.

### Day 4 - HTML and CSS in depth (to build)
- **Depth plan:** **Heavy:** tables done properly (the AgentDesk-style data table, with many real data-table examples: sorting arrows, sticky headers, numbers, status cells, phone layouts), selectors in depth (attribute selectors and combinators, which every stylesheet and every Tailwind variant uses), cascade layers and organising a stylesheet, and ARIA basics with the rule of when *not* to use ARIA. **Light:** multi-column layout, floats (history only), print stylesheets, audio and video beyond captions. **Cost:** Day 4 has 2 minutes of slack, so the heavy table section takes its time from the light items first, then from the next buffer, then moves the calendar (R17).
- **Examples:** AgentDesk's `DataTable`; Yahoo Finance's 12-column table; GitHub's file table; FDA's "In this section" disclosure.
- **Explanation angles:** a table is for data with rows and columns, never for layout; why numbers right-align and use `tabular-nums`; a sticky header needs a scrolling box (Day 2's height chain); `scope` and `caption` for screen readers.
- **Exercises:** to be decided when Day 4 is built, around the data table and the disclosure.
- **Assignment:** the syllabus lab's two pages, with the table page as an AgentDesk-style data table.
- **Theory questions:** `th` with `scope`; why `border-collapse`; what `aria-sort` announces.
- **Interview questions:** the design map's Day 4 list, plus: how do you make a wide table usable on a phone?
- **Mix and match:** a real `<table>` versus a Grid of `div`s for the same data (and why the table wins for data).

### Day 5 - Tailwind CSS v4 (to build)
- **Depth plan:** **Heavy:** utility-first thinking against hand-written CSS (side-by-side examples on the same components), `@theme` tokens (how AgentDesk's `index.css` uses them), variants (states, responsive, dark, `aria-*` and `data-*`), and the line-by-line comparison of the rebuilt page. **Light:** the long catalogue of utility families (used as a reference and looked up, not memorised), installation details. **Cost:** Day 5 has no slack; keeping the catalogue as a reference protects the heavy parts; any overflow moves the calendar (R17).
- **Examples:** AgentDesk's `index.css` (`@theme`, `@custom-variant dark`) and its `cva` components; Day 3's cinematic page.
- **Explanation angles:** utility-first versus semantic classes; why Tailwind uses single classes (Day 2's specificity); `@theme` as the token file.
- **Exercises:** to be decided when Day 5 is built, around the Tailwind rebuild.
- **Assignment:** rebuild Day 3's cinematic landing page in Tailwind; product tiles; scroll snap if time allows; C1 in Tailwind as a stretch.
- **Theory questions:** what Preflight resets; why dynamic class names break source detection; when `@apply` is wrong.
- **Interview questions:** the design map's Day 5 list.
- **Mix and match:** the same page in plain CSS (Day 3) and in Tailwind (Day 5): line counts, readability, how a rebrand is made; one decision record.

## E. Coverage check
| Item | Tier | Topic | Where |
|---|---|---|---|
| 2.1 | C | Selectors; specificity arithmetic; cascade order; inheritance | Session 2 (2.1) |
| 2.2 | C | Colour spaces, contrast, opacity; custom properties (scope, fallback) | Session 2 (2.2) |
| 2.3 | W | Pseudo-classes (:hover :focus-visible :not :is) and pseudo-elements | Session 2 (2.3); C1 states |
| 2.4 | C | Box model, box-sizing: border-box, margin collapse, display values | Session 3 (3.1) |
| 2.5 | C | Units: px, rem, em, %, vw/vh/dvh, ch; when each is right | Session 3 (3.2) |
| 2.6 | C | Typography: font stacks, scale, weight, line-height, text-overflow, line-clamp | Session 3 (3.3) |
| 2.7 | W | Borders, radius, shadows; outlines are for accessibility | Session 3 (3.4); C1 focus ring |
| 2.8 | C | Flexbox: axes, direction, justify/align, gap, wrap, grow/shrink/basis, the min-width:0 trap | Session 4 (4.1, 4.2); C1 rows |
| 2.9 | C | Grid: tracks, fr, repeat, minmax, auto-fit/auto-fill, areas, placement | Session 4 (4.3, 4.4) |
| 2.10 | C | Flexbox vs Grid decision rule (one axis vs two) | Session 4 (4.5) |
| 2.11 | C | Overflow and scroll containers; the height chain; min-height:0 so a flex child can scroll | Session 5 (5.1); C1 drawer |
| 2.12 | C | Positioning: relative/absolute/fixed/sticky; stacking contexts and z-index | Session 5 (5.2); C1 ribbon, drawer |
| 2.13 | D | Decision card 1: Flexbox vs Grid | Session 4 (4.5) |
| 2.14 | W | Transitions, transforms, keyframes | Session 5 (5.3); C1 spinner, skeleton |
| 2.15 | A | @layer, :has(), subgrid, container queries, logical properties | Session 5 (5.4) |
| 3.1 | C | Mobile-first, viewport meta, breakpoints, fluid type and spacing with clamp() | Day 3 lesson (to build) |
| 3.2 | C | Modern CSS you will meet in real code: container queries, :has(), @layer, nesting, view transitions | Day 3 lesson (to build) |
| 3.3 | W | Responsive images: srcset, picture, object-fit, aspect-ratio | Day 3 lesson (to build); the cinematic hero |
| 3.4 | C | Theming with custom properties; prefers-color-scheme; data-theme toggle; no flash on load | Day 3 lesson (to build); C1 in dark mode |
| 3.5 | C | Accessibility audit: keyboard path, visible focus, WCAG AA contrast, reduced motion | Day 3 lesson (to build) |
| 3.6 | C | Git: init, add/commit, branches, merge, rebase at concept level, .gitignore, remotes, GitHub, pull requests | Day 3 lesson (to build) |
| 3.7 | W | Git beyond basics: resolving conflicts, stash, reflog, bisect | Day 3 lesson (to build) |
| 3.8 | C | Visual design rules that make UI look good: spacing scale, type scale, hierarchy, alignment, consistency | Day 3 lesson (to build) |
| 3.9 | W | Lighthouse and axe | Day 3 lesson (to build) |
| 3.10 | W | Animation performance: animate transform and opacity, will-change, avoiding layout thrash | Day 3 lesson (to build) |
| 3.11 | A | CSS architecture styles (BEM, utilities) | Day 3 lesson (to build) |
| 4.1 | C | Audio and video in HTML: video and audio elements, controls, captions and transcripts | Day 4 lesson (to build) |
| 4.2 | C | Vector graphics in HTML: inline SVG and img with SVG, scaling, accessible labels | Day 4 lesson (to build) |
| 4.3 | C | Tables done properly: thead/tbody, scope, caption, colspan, table accessibility, styling tables | Day 4 lesson (to build); the data table |
| 4.4 | C | Advanced text semantics; webpage metadata and Open Graph | Day 4 lesson (to build) |
| 4.5 | C | Links and images in depth | Day 4 lesson (to build) |
| 4.6 | C | Accessibility depth: WAI-ARIA basics, accessibility tooling and troubleshooting | Day 4 lesson (to build); `aria-sort` |
| 4.7 | C | Backgrounds and borders: gradients, multiple backgrounds, shadows; filters, blend modes, clip-path | Day 4 lesson (to build) |
| 4.8 | C | Text styling: web fonts, link states, lists, text direction and logical properties | Day 4 lesson (to build) |
| 4.9 | C | Selectors in depth: attribute selectors, combinators, pseudo-classes and pseudo-elements | Day 4 lesson (to build) |
| 4.10 | W | Multiple-column layout: column-count and column-gap | Day 4 lesson (to build) |
| 4.11 | C | Cascade layers (@layer) and organising CSS | Day 4 lesson (to build) |
| 4.12 | C | Debugging HTML and CSS: validators, DevTools computed styles and cascade view | Day 4 lesson (to build) |
| 4.13 | W | Legacy layout awareness: floats and why they were replaced | Day 4 lesson (to build) |
| 4.14 | A | Print stylesheets | Day 4 lesson (to build) |
| 5.1 | C | Utility-first thinking, compared with hand-written CSS | Day 5 lesson (to build); the rebuild |
| 5.2 | C | Installing Tailwind v4, editor setup, source detection | Day 5 lesson (to build) |
| 5.3 | C | Preflight, the base reset | Day 5 lesson (to build) |
| 5.4 | C | States: variants, group and peer, data-* and aria-* variants | Day 5 lesson (to build) |
| 5.5 | C | Responsive design with breakpoints and container queries | Day 5 lesson (to build) |
| 5.6 | C | Dark mode and color-scheme | Day 5 lesson (to build) |
| 5.7 | C | Theme variables with @theme and custom design tokens | Day 5 lesson (to build) |
| 5.8 | C | Custom styles: arbitrary values, @utility, @layer, when to avoid @apply | Day 5 lesson (to build) |
| 5.9 | W | Layout utilities | Day 5 lesson (to build) |
| 5.10 | W | Flexbox and grid utilities | Day 5 lesson (to build) |
| 5.11 | W | Spacing and sizing utilities | Day 5 lesson (to build) |
| 5.12 | W | Typography utilities | Day 5 lesson (to build) |
| 5.13 | W | Backgrounds, borders and effects | Day 5 lesson (to build) |
| 5.14 | W | Transforms, transitions and animation | Day 5 lesson (to build) |
| 5.15 | W | Interactivity and tables: scroll snap and more | Day 5 lesson (to build); scroll snap |
| 5.16 | D | Decision card 2: Plain CSS vs CSS Modules vs Tailwind vs CSS-in-JS | Day 5 lesson (to build) |

## F. Time check
| Day | Learn | Labs and tests | Additions from this pack | Fits? |
|---|---|---|---|---|
| 2 | 113 min of syllabus, taught as five 1-hour sessions | 120 + 15 min | C1: +30 min | yes, with C1 taken from Week 2's buffer (about 1 hour left) |
| 3 | 71 min | 60 + 10 min | dark mode for C1, the collapsing header, the cinematic hero | yes: uses Day 3's 39 minutes of slack; the bar and side tab are optional |
| 4 | 108 min | 60 + 10 min | the data table replaces the generic table | yes: no time added (2 minutes of slack); the sort arrow is a stretch |
| 5 | 110 min | 60 + 10 min | the Tailwind rebuild is the original lab's scope | yes: no time added (no slack); C1 in Tailwind is a stretch |

**If a day overflows:** the optional extensions and stretches go first (Day 3's bar and side tab, Day 4's sort arrow, Day 5's C1 in Tailwind and scroll snap), then the working and aware items (read later). The Day 2 sessions and labs are never cut.

## G. Approval
Approved: not yet
