# Day 2 - Build plan (version 1, before evaluation)

Author-only. Sources read: `SYLLABUS_01_DAYS_01-10.md` (Day 2), `TEACHING_CHARTER.md` (sections 0A, 0B, Appendix A), `LESSON_DESIGN_MAP.md` (Day 2 design), `DECISION_PLAYBOOK.md` (Card 1), `SYLLABUS_00_README_DESIGN.md` (build ladder, SiteKit).

## 1. What the sources require
- **Day:** Sun 29 Nov 2026, 5 h. Learn 113 min = 10 core x 9 + 1 decision card x 10 + 3 working x 4 + 1 aware x 1. Lab 120, self-test 15, slack 52. Needs first: Day 1.
- **Items (15):** 2.1 selectors, specificity, cascade, inheritance; 2.2 colour, contrast, opacity, custom properties; 2.3 pseudo-classes and pseudo-elements (W); 2.4 box model, border-box, margin collapse, display; 2.5 units; 2.6 typography; 2.7 borders, radius, shadows, outlines (W); 2.8 Flexbox; 2.9 Grid; 2.10 Flexbox vs Grid rule; 2.11 overflow, scroll containers, the height chain, min-height:0; 2.12 positioning, stacking contexts, z-index; 2.13 **Decision Card 1**; 2.14 transitions, transforms, keyframes (W); 2.15 @layer, :has(), subgrid, container queries, logical properties (A).
- **Parts (the syllabus's five layers):** 1 why did my rule lose (2.1-2.3, 22 min); 2 how big is anything (2.4-2.7, 31 min); 3 Flexbox (2.8, 9 min); 4 Grid (2.9, 9 min); 5 which one and what scrolls (2.10-2.15, 42 min).
- **Outcomes:** predict which rule wins; build any layout with Flexbox or Grid and say why; make a region scroll correctly.
- **Lab:** rebuild four layouts (app shell with Grid, nav bar with Flexbox, auto-fit card gallery with Grid, centred modal); one has a planted bug (a list that will not scroll). **Done when:** four layouts survive resizing, and the learner names the layout tool for any region.
- **Exercise seeds:** E1 centre a login card with Flexbox and Grid; E2 specificity bug (button stays blue); M1 equal-height pricing cards with aligned buttons; M2 chat page with fixed header, scrolling list, pinned composer; H1 responsive app shell (sidebar becomes a drawer on mobile, no sideways scroll, justify each tool). **Core pick:** E1 + M1 + H1.
- **Interview surface:** specificity arithmetic; box-sizing; margin collapse; Flexbox vs Grid; what `flex:1` means; the `min-width:0` trap; `auto-fit` vs `auto-fill`; centring methods; stacking contexts; `dvh` vs `vh`.
- **Self-test:** (1) specificity of `#a .b:hover` vs `div p.b`; (2) why a flex child refuses to scroll until `min-height:0`; (3) when Grid, when Flexbox. **Classic mistakes:** `height:100vh` on mobile; fixed pixel widths.
- **Rules:** reader rules R1-R8 (plain English, every term expanded, an 'In real life' in every concept section, one story with openers and closers, a diagram per part, nothing invented as output, short sentences); effort rule 0B (research first; run only vital or complex code).

## 2. The story
Continue **Corner Cup** from Day 1 (Meera, Priya, Rahul, the engineer). Sunday morning, the day after launch. Priya forwards screenshots from her old phone: the menu cards are squashed, the page's Order button is blue instead of the brand brown, the staff order board's list will not scroll, the header wraps badly. The mystery: **why does the page look fine on your laptop and broken on Priya's phone?** Each part fixes one complaint. The answer, in the last part, is a handful of causes (fixed pixel widths, `100vh`, a flex child that cannot shrink, a rule that lost the cascade).

## 3. Part plan (story beat -> content -> open question)
| Part | Story beat | Content | Hands the next part |
|---|---|---|---|
| 1 | the button stays blue | cascade, specificity arithmetic, inheritance, custom properties, colour and contrast, pseudo-classes | which sizes do the cards actually get? |
| 2 | the cards are squashed on the phone | box model, border-box, margin collapse, units, typography, borders and shadows | how do we line things up in a row? |
| 3 | the header nav wraps badly | Flexbox | how do we line up rows and columns together (menu cards)? |
| 4 | the menu cards | Grid, auto-fit and minmax | which tool for which region? and the staff board will not scroll |
| 5 | the staff board and the sign-in popup | decision card, overflow and the height chain, positioning and stacking, transitions, aware items | (end: the whole story) |

## 4. Build steps
1. **Requirements register** from the syllabus (done, above).
2. **Research (Charter 0B):** primary sources (CSS specifications and MDN for cascade, specificity, box model, units, Flexbox, Grid, overflow, stacking contexts, `dvh`, `:has()`, container queries, `@layer`, and current browser support); at least three good articles; at least two real open-source projects that apply the topic; real incidents (for example the mobile `100vh` problem). Record in `DAY_02_RESEARCH_NOTES.md`.
3. **Draft `LESSON.md`** as the story with the Appendix A templates: every concept has a definition, an everyday comparison, a diagram where it is a structure, an 'In real life' example, a 'Try it' with a small snippet, a 'Watch out', where it is used, trade-off and when not to use it, and an interview angle. Decision Card 1 appears in full in Part 5.
4. **Exercises and solutions:** E1, E2, M1, M2, H1 as realistic situations (Appendix A2) with three hints, interview questions, an extra challenge, and full solutions with a different way to do it.
5. **Lab:** one starter file with the four regions and the planted scroll bug, plus instructions.
6. **Checks:** lesson linter; read every CSS snippet by eye; run in Chromium only the few genuinely tricky layouts (equal-height cards, scrolling chat with `min-height:0`, the app shell) and the CSS behaviours I am not sure of.
7. **Housekeeping:** glossary, example bank, design notes; deliver into `cc-course/d2`.

## 5. Evaluation of version 1 (an adversarial review of the plan by the author, not by an independent agent)

| # | Severity | Finding | Fix in version 2 |
|---|---|---|---|
| F1 | **Critical** | Exercise H1 says the sidebar 'collapses to a drawer on mobile'. That needs a **media query** (`@media`), which is Day 3's topic and is not among Day 2's 15 items, and a drawer normally needs JavaScript (Day 9) | Teach one `@media` line as a clearly flagged preview inside H1 only, and make the 'drawer' a native `<details>` menu (Day 1's expander), so it works with no JavaScript. Tell the learner it is taught properly tomorrow. **Flag to the user as a syllabus mismatch** |
| F2 | **Critical** | The lab asks for four layouts **and** the core pick asks for E1, M1 and H1. They overlap (E1 is the centred modal, M1 the card gallery, H1 the app shell). Doing both is duplicated work and would not fit in 120 minutes | Merge them. The four layouts **are** the places where the exercises land: nav bar = the build, centred modal = E1, card gallery = M1, app shell = H1, and the **planted bug** (a list that will not scroll) lives inside the app shell. M2 stays in the interview bank as the same trap in a chat page |
| F3 | Major | The syllabus gives Flexbox 9 minutes and Grid 9 minutes. Their content is far larger. Written to fit, they would be too thin | Teach them properly. Say plainly in the lesson that Parts 3 and 4 take longer than their budget, and that the lab and the 52 minutes of slack are where it is absorbed. **Tell the user.** |
| F4 | Major | Day 2 uses capital-letter terms (CSS, HTML, RGB, HSL, WCAG, UI, ID) that the linter will require expanded, and many lowercase terms (cascade, specificity, viewport, flex container, track, stacking context) that must be defined at first use. The plan has no term list | Build a term list up front. Expand every capital-letter term; define every lowercase term in plain words with an everyday comparison; glossary at the end |
| F5 | Major | Day 2 begins CSS, yet the plan never says **how to attach CSS to a page** (an external file, a `<style>` block, an inline `style` attribute) or **how to use the DevTools Styles pane**, which is how a learner sees which rule won and which were crossed out. Without them, 'predict which rule wins' cannot be practised | Add a short 'how CSS gets onto a page' section and a 'reading the Styles pane' section at the start of Part 1, and mark them as supporting tools |
| F6 | Major | **Decision Card 1's own example uses `min-height: 100vh`**, which is exactly Day 2's classic mistake ('use `dvh`, not `vh`, on mobile'). The lesson and the playbook would contradict each other | Fix the example in `DECISION_PLAYBOOK.md` to use `100dvh` (with a `100vh` fallback line) and say why |
| F7 | Major | There is no plan to check **version-sensitive facts as of Nov 2026**: current support for `dvh`, `:has()`, container queries, subgrid, `@layer`, and whether `line-clamp` is unprefixed | Add a currency pass on MDN and the web platform Baseline status, recorded in the research notes |
| F8 | Major | Part 5 carries 6 items and 42 minutes (decision card, overflow, positioning, stacking, transitions, aware items) plus the closing of the whole story. Too heavy for one part | Split into Part 5 (which tool, and what scrolls) and Part 6 (layers on top: positioning, stacking, motion, newer features, and the whole story) |
| F9 | Major | The plan does not connect to **Day 1's files**. B2 in the README is 'coffee-shop landing page', so Day 2 should style the learner's own `mysite/index.html` and `menu.html` | The lab styles their Day 1 pages with `style.css` (header nav as Flexbox, menu cards as Grid). Add a one-line bridge from Day 1 at the start of the story |
| F10 | Major | Research is listed but not targeted. A vague 'find three articles' leads to weak sources | Fix the research targets in advance (below) |
| F11 | Minor | No mapping from the **interview surface** (10 probes) to where each is taught and exercised | Add the coverage table (below) and make sure each probe is a hint, an interview question or a solution point |
| F12 | Minor | The story needs a mystery thread with a real answer | Answer: Priya's old phone has a narrow screen and a browser toolbar that shrinks the visible height, and the page used fixed pixel widths, `100vh`, a flex child that could not shrink, and a rule that lost the cascade |
| F13 | Minor | Effort split (0B): the plan's validation step is fine, but it must not grow into a test harness | Keep checks to: linter, reading every snippet, and a single short Chromium run of the three layouts whose behaviour is non-obvious |

## 6. Plan version 2 (the plan we build from)

**Changes from version 1:** items F1-F13 above.

### Parts (six, not five)
| Part | Story beat | Content (items) | Budget |
|---|---|---|---|
| 1 | Priya's Order button stays blue instead of brown | how CSS gets onto a page; reading the Styles pane; 2.1 selectors, specificity, cascade, inheritance; 2.2 colour, contrast, opacity, custom properties; 2.3 pseudo-classes (W) | 22 min |
| 2 | the menu cards are squashed on her phone | 2.4 box model, border-box, margin collapse, display; 2.5 units; 2.6 typography; 2.7 borders, radius, shadows, outlines (W) | 31 min |
| 3 | the header nav wraps badly | 2.8 Flexbox (incl. the `min-width:0` trap) | 9 min budget; will take longer |
| 4 | the menu cards need rows and columns | 2.9 Grid, `auto-fit` and `minmax` | 9 min budget; will take longer |
| 5 | the staff order board will not scroll | 2.10 the rule; 2.13 Decision Card 1; 2.11 overflow and the height chain, `min-height:0` | 28 min |
| 6 | the sign-in popup hides behind the page | 2.12 positioning and stacking; 2.14 transitions (W); 2.15 newer features (aware); the whole story | 14 min |

### Lab (120 min) = the four layouts, with the exercises as their specs
1. **Nav bar** (Flexbox) on the learner's own `index.html` (build, about 15 min).
2. **Centred sign-in popup** (E1, 10 min).
3. **Menu card gallery** (Grid, auto-fit, equal height: M1, 20 min).
4. **Staff app shell** (Grid + Flexbox, with the **planted bug**: the order list will not scroll; responsive with a `<details>` drawer: H1, 40 min). Plus about 35 minutes for set-up, checking by resizing, and the story's finishing touches.
Bank: E2 (specificity bug) and M2 (chat page, the same trap in another shape).

### Research targets (Charter 0B, B5)
- **Primary:** CSS Cascading and Inheritance (W3C), MDN specificity, box model, `box-sizing`, margin collapsing, CSS values and units (`dvh`, `ch`, `rem`), Flexbox and Grid (W3C and MDN), overflow, stacking contexts, `:is()` `:where()` `:not()` `:has()`, container queries, subgrid, `@layer`; **browser support (Baseline) as of Nov 2026**.
- **Articles (at least 3):** for example Josh W. Comeau's interactive Flexbox and Grid guides; Ahmad Shadeed's 'Defensive CSS'; the CSS-Tricks complete guides; web.dev on `dvh` and viewport units; a good write-up on the `min-height: 0` flex scroll problem.
- **Open-source projects (at least 2):** Tailwind CSS (its Preflight reset: `box-sizing`, margins); a modern reset such as modern-normalize; and a real chat or dashboard UI that uses `min-height: 0` or `min-h-0` in its layout. Note repo, file and what it shows. Do not copy code beyond its licence.
- **Real incidents:** the mobile browser `100vh` problem (documented by browser vendors and web.dev); a public write-up of an overflow or flex bug in a real product, if one can be found and verified.

### Coverage of the interview surface
| Probe | Taught in | Exercised in |
|---|---|---|
| specificity arithmetic | 1 | E2 (bank), self-test 1 |
| box-sizing | 2 | M1 hint |
| margin collapse | 2 | H1 follow-up |
| Flexbox vs Grid | 5 (Card 1) | H1, self-test 3 |
| what `flex:1` means | 3 | E1 follow-up |
| the `min-width:0` trap | 3 | M2, H1 planted bug |
| `auto-fit` vs `auto-fill` | 4 | M1 follow-up |
| centring methods | 3 and 4 | E1 |
| stacking contexts | 6 | H1 follow-up (the drawer) |
| `dvh` vs `vh` | 2 | H1, classic mistake |

### Build steps (version 2)
1. Term list (capital-letter terms and lowercase jargon).
2. Research per the targets above; write `DAY_02_RESEARCH_NOTES.md`; run the currency pass for support facts.
3. Fix `DECISION_PLAYBOOK.md` Card 1 (`100dvh`).
4. Write `LESSON.md` (six parts, templates from Appendix A), then `EXERCISES.md` and `SOLUTIONS.md`, then the lab starter file.
5. Checks: lint; read every snippet; run **only** the three non-obvious layouts in Chromium (equal-height cards with aligned buttons; the scrolling list with `min-height:0`; the responsive shell) and any behaviour I am unsure of.
6. Update glossary, example bank and design notes; deliver into `cc-course/d2`.

### Things to tell the user (surfaced by the review)
(a) H1 needs one `@media` line before Day 3 teaches it. (b) Flexbox and Grid are given 9 minutes each by the syllabus, which is not enough, so those parts will run over and the slack absorbs it. (c) The Decision Playbook's Card 1 example had the `100vh` mistake and was corrected.