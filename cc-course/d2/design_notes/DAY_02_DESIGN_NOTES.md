# Day 2 - Design notes (author only; never shown to the learner)

## Design record
- **Archetype:** A3 Visual and spatial system. **Spine:** S6 Constraint playground + S7 Compare and decide (from `LESSON_DESIGN_MAP.md`).
- **Story:** Corner Cup, the morning after launch. Priya forwards six screenshots from her old phone; each part fixes one. Mystery: why does it look fine on the laptop and broken on the phone? Answer (final part): fixed sizes and hidden minimum sizes that only show when there is little room.
- **Characters reused from Day 1:** Priya, Meera, Rahul (his focus ring appears in 2.4), the engineer. New: Dev, the barista who runs the staff order board.
- **Part map (six parts; the syllabus's five layers, with layer 5 split in two for weight):**

| Part | Story beat | Items (syllabus numbers) |
|---|---|---|
| 1 | the Order button stays blue | how CSS gets onto a page and reading the Styles pane (supporting), 2.1, 2.2, 2.3 |
| 2 | the menu cards stick out | 2.4, 2.5, 2.6, 2.7 |
| 3 | the header wraps | 2.8 (two sections: 3.1 Flexbox, 3.2 centring and the minimum-size trap) |
| 4 | the menu with the gaps | 2.9 (4.1 Grid, 4.2 `auto-fit` and `minmax`) |
| 5 | the order list will not scroll | 2.10 and 2.13 (Decision Card 1, in full), 2.11 |
| 6 | the popup behind the page | 2.12, 2.14, 2.15 and the whole story |

## Requirements coverage (from the syllabus Day 2 block)
- **15 coverage items:** all taught (see the map). Core (C) items carry an 'In real life', 'Watch out', 'Where it is used' or 'Interview angle'.
- **Decision Card 1:** all eight card sections appear in 5.1 (question, where used, why, how, pros and cons, when not, rule of thumb) plus a Corner Cup decision table. **The playbook's own example was corrected to `100dvh`** (it contradicted this day's classic mistake).
- **Outcomes:** predict which rule wins (1.2, E2, self-test 1); build with Flexbox or Grid and say why (5.1, M1, H1); make a region scroll (5.2, H1, M2).
- **Lab:** the four layouts are where E1, M1 and H1 land (nav bar, popup, gallery, staff shell); the planted bug is the staff shell's list. E2 and M2 are the interview bank.
- **Self-test:** the three syllabus questions are answered verbatim, with five more.
- **Classic mistakes:** `100vh` on mobile; fixed pixel widths. Plus three more.
- **Interview surface (10 probes):** specificity arithmetic (1.2, E2, check 1); box-sizing (2.1, M1); margin collapse (2.1, check 8, H1); Flexbox vs Grid (5.1, H1, check 3); what `flex: 1` means (3.1, E1, check 5); the minimum-size trap (3.2, 5.2, M2, H1); `auto-fit` vs `auto-fill` (4.2, M1, check 6); centring methods (3.2, E1); stacking contexts (6.1, check 7, H1); `dvh` vs `vh` (2.2, check 4).
- **Time:** the syllabus budget is 113 min of learning. Parts 3 and 4 are budgeted 9 minutes each, which is not enough, and the lesson says so openly.

## Decisions to confirm with the learner (syllabus mismatches found in the plan review)
1. **Exercise H1 needs one `@media` line** (`@media (max-width: 640px)`), which is Day 3's topic and not among Day 2's 15 items. The lesson and exercise give it as a one-line preview. The 'drawer' is a native `<details>` so it needs no JavaScript.
2. **The `<script>` in M2 and H1** only fills a list with items so there is something to scroll. JavaScript begins on Day 7; the exercises say so.
3. **The four lab layouts and the core pick (E1, M1, H1) were merged** so they are one piece of work, not two.
4. **The syllabus time for Flexbox and Grid** (9 minutes each) is too small and was not followed.

## What the browser test run corrected (author's own errors, found by running the code)
These were all in the first draft. Reading the code had not caught them.
1. I had said `min-height: 0` on `.board` is 'the second link' in the height chain. **False in a grid shell:** `minmax(0, 1fr)` alone fixes the scroll, and plain `1fr` with `min-height: 0` also does. They are two spellings of one cure.
2. **The `1fr` columns have the same hidden minimum** in the width direction. My first H1 solution overflowed sideways at 360 and 600 px until the columns were `minmax(0, 1fr)`.
3. **My example order number had hyphens,** which are line-break points, so it wraps and does not trigger the trap. The trap needs content that cannot wrap (`nowrap`, a long word with no break points, a wide image).
4. **`overflow: hidden` removes the automatic minimum by itself,** so `min-width: 0` is not needed when it is present.
5. **A claim about margin collapse was wrong:** margins of flex items never collapse, so the H1 heading is not affected by it.
6. **The 'three or four columns on a laptop' wording was a guess;** measured 1 column at 360, 2 at 700 and 5 at 1200 px (with a 1 rem page margin).
7. **E1's extra challenge was verified:** with `align-items: center` a dialog taller than the screen has its top at -51 px (unreachable); with `margin: auto` and a scrollable backdrop it is at 16 px.

## What was run, and what was not (R6, B2)
- **Run in real Chromium (18 checks, all pass):** E1 (both answers and the short-screen extra), E2 (the bug, answer A, the cascade-layer answer B), M1 (equal heights, bottoms aligned, no sideways scroll at 4 widths; column counts; `auto-fit` vs `auto-fill`), M2 (the bug, two answers), H1 (the bug, the answer at 3 sizes, the alternative cure, the plain-`1fr` column claim). Also one computation of the contrast ratios and a series of small experiments on the flex minimum size.
- **Not run (checked by reading and sources):** the snippets in Parts 1, 2, 3.1, 4.1 and 6.2 (small, standard CSS); `-webkit-line-clamp` in browsers other than Chromium (tested in Chromium only; support elsewhere is from long-standing documentation, not re-verified this session); `<dialog>` top layer (stated as a pointer only); `@import ... layer()` form (the single-file `@layer` form was tested, the `@import` form was not).
- **Not verified, not claimed:** the support status of the unprefixed `line-clamp`; one public bug report's claim that Chromium 'masks' a flex problem.
- **Linter:** passes (11.4k words, 11 terms, all expanded and in the glossary; 17 concept sections all with an 'In real life'; avg sentence 16.9 words). Six paragraphs still run over four sentences (a note, not a failure).

## Second audit: completeness of depth (run after the learner asked 'is there enough to understand every topic?')
- **Topic coverage:** every sub-topic keyword named in the 15 syllabus rows was searched for in the lesson. **0 missing.**
- **Depth gap found:** the Charter requires every core item to ship with an Apply line (where used, why, when NOT). The first draft was short of it: 'When not to use it' was missing from 9 of 11 core sections, 'Where it is used' from 6, 'Interview angle' from 7, and a hands-on 'Try it' from 8.
- **Fixed:** every core and decision section now has an 'In real life' (12 of 12), 'Where it is used' (12 of 12), 'When not to use it' (12 of 12), 'Interview angle' (12 of 12) and 'Try it' (12 of 12). The lesson grew by about 1,300 words.
- **Claims tested in Chromium during this audit (previously only read):** a `transform` on a card traps a popup's `z-index: 9999` behind a `z-index: 10` header (header covers the popup); so does `opacity` below 1 (0.99 was tested); without them the popup is on top. A `fixed` child attaches to a transformed ancestor instead of the window. `-webkit-line-clamp: 3` clamps to three lines (Chromium only). A unitless `line-height: 1.5` gives a 40 px child 60 px lines, while a fixed 24 px gives it 24 px. The `:has()` and container-query snippets work. Not claimed: `margin-inline: auto` on a grid item (behaved unexpectedly in a quick test, so it is not used).

## Known weaknesses
- The lesson is about 12,700 words for 113 minutes of learning plus a 2-hour lab; it is long. Candidates to cut if you want it shorter: the 1.3 colour notation table, the `display` table in 2.1, the six-row stacking table in 6.1, and the sources list.
- The linter checks structure and terms, not clarity. Part 5 (Card 1 plus the height chain) is the densest and most likely to lose a reader.
- No independent sub-agent audit was possible in this chat. The plan review and the final review were both done by the author; the browser tests were the strongest independent check.
- The time estimates (for the learner's real pace) have not been measured.

---

# Revision 2 (after the learner's review: 'you are cutting corners; where are the basics?')

## The review was right. What was missing, measured
- **Day 1 never taught `span`, block versus inline, or `class` and `id` as the handles CSS uses.** Counts in the Day 1 lesson: `<span` 0 mentions, `inline` 0, `class=` 3, `id=` 2. Day 2's first draft then defined CSS in one sentence, never taught `div` or `span`, showed zero complete pages, and had no catalogue of properties.
- **Template A1 (the Charter's own standard) was met in few sections.** Of 17 concept sections: 4 had a hands-on step, 5 had 'Where it is used', 4 had an 'Interview angle'. The linter only checked 'In real life', so it passed.
- **The lab told the learner to edit `menu.html`, which does not exist.** The learner's `mysite/index.html` is five lines (one heading and one paragraph), so 'style the header from Day 1' had nothing to style.
- **Printed numbers were measured on a different page** than the one the learner would use (317 px, 984 px, 576/221 px, 'five columns'); on the learner's styled page they are 299, 928, 456/220 and four.

## What changed
1. **New Part 0** (about 4,100 words): HTML elements, attributes, nesting and the tree, `div` and `span`, block and inline (measured), `class` and `id`; what CSS is and how a selector connects it to the tree; the three ways to attach it; a catalogue of about 28 properties with where each is taught; value kinds, shorthand order, and how mistakes behave (measured, including quirks mode); and a **7-step first styled page** with a before and after table. Sources: MDN HTML basics, MDN HTML reference, Chrome and Edge DevTools documentation.
2. **Starter files now exist** in `d2/start/`: `index.html` (a complete unstyled Corner Cup page), `old.css` (the leftover rule that makes 'Place order' blue) and an empty `style.css`. The blue-button bug reproduces on the learner's own screen at Part 0, Step 5, which is the hook into Part 1.
3. **1.1 rewritten** as the DevTools Styles pane (its rule-anatomy and attach-methods content moved into Part 0).
4. **Every concept section brought up to template A1:** a hands-on 'Try it' on the starter page, 'Watch out', 'Where it is used', 'Interview angle', and a code example or diagram.
5. **New exercise E0** (a first page from nothing, no steps) with solution; the lab uses the starter folder and has a warm-up step.
6. **Linter v5, rule R9,** fails any concept section missing a template part. **Charter R9, R10, R11 and B9** record the rules: complete sections; foundations first; printed numbers measured on the learner's files; re-read the live file before editing.

## A concurrency problem found and handled
Mid-session, the lesson on the learner's drive grew from 11,402 to 19,817 words with content the author did not write: ten 'When not to use it' paragraphs, one-line 'Try it' steps (one referring to the non-existent `menu.html`), and extra 'Interview angle' lines in about ten sections. The author's edits then duplicated those items in 14 sections. They were reconciled by rule: one of each label per section; every 'When not to use it' paragraph kept; where two items overlapped, the author's hands-on version on the real starter page was kept and the other's unique ideas were folded in. The source of the other edits is unknown.

## Verification of Revision 2
- Linter v5 passes on the live file. 33 paragraphs still exceed four sentences (reported as a note; many are lists).
- **26 of 26 claims extracted from the lesson text** pass in real Chromium: Part 0.4's steps including the 'Place order' hook, the 1.2 fix, `trap.html`, subgrid on the real four-child cards, `:has()` and container queries on the real page, the 2.1 box-model numbers, the 4.1 and 4.2 numbers, and the E0 solution at 1200 and 320 px with a visible focus ring.
- The earlier 18 exercise checks (E1 to H1) still pass.
- **Not run:** DevTools interface behaviour (the `element.style` section, colour-picker contrast, arrow-key increments, the grid badge, the `:hov` toggle) is taken from the Chrome and Edge documentation. The `prefers-reduced-motion` setting was tested as syntax and computed values only.

## Time, honestly
The syllabus budget was 113 minutes of learning, a 120-minute lab, 15 minutes of self-test and 52 of slack (5 hours). The day now holds the 113 minutes of content, about 45 minutes of Part 0, a lab of 120 minutes plus 15 for E0, and the self-test: about 308 minutes before Parts 3 and 4 overrun their 9-minute budgets. Plan for roughly 5.5 hours, or move 6.2 and 6.3 to Day 3. Decision for the learner.
