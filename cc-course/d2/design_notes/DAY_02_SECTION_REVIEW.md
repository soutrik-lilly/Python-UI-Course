# Day 2 - section review (Charter R18) - author only

**Reviewed and retrofitted 13 Dec 2026.** The mentor's call, made so that Day 2 stays within about two extra hours (the learner's limit): every section received (1) **"The problem:"** first and (2) **its interview questions with full answers** behind click-to-reveal blocks (50 in all), plus (3) the **five additions with the highest value** from the audit. Everything else the audit found is listed below as deferred, each with the later day that covers it. Days 3 onward are written in R18's full shape from the start.

**Verification:** the five additions were measured in Chromium before writing; the new lesson passed `lesson_lint.py` v6 (all rules, average sentence 15.5 words), the code-block rule, and a diff against the old version (the only lines removed were the 20 one-line interview angles, each replaced by its answered version, and the time line, which was extended). The file on the drive was then compared byte for byte with the tested version: identical.

| Section | Added on 13 Dec | Found in the audit, deferred, and where it is covered |
|---|---|---|
| 1.1 HTML | the problem; 3 answered questions | void elements (`img`, `link`, `meta`); how the browser repairs bad nesting: Day 4 (4.4, 4.6) |
| 1.2 Attaching CSS | the problem; 3 answered questions; **root-relative paths break on files opened from disk** (measured) | `@import` and the order of stylesheets: Day 4 (4.11, organising CSS) |
| 1.3 Writing CSS | the problem; 4 answered questions; **an invalid selector drops the whole list, `:is()` forgives** (measured); **a shorthand resets its other parts** (measured) | the global keywords `initial`, `unset`, `revert`: Day 4 (4.11, the cascade in depth) |
| 1.4 DevTools | the problem; 2 answered questions (a four-step debugging method) | a Computed-tab walkthrough: Day 4 (4.12, debugging) |
| 2.1 Cascade | the problem; 3 answered questions | origins and layers in depth: Day 3 (3.2) and Day 4 (4.11) |
| 2.2 Colour | the problem; 3 answered questions | how the contrast formula works: Day 3 (3.5, the accessibility audit) and Day 6 (colour) |
| 2.3 Pseudo-classes | the problem; 3 answered questions | `:nth-child` formulas, `:is()` and `:where()` in use: Day 4 (4.9, selectors in depth) |
| 3.1 Box model | the problem; 2 answered questions | a full table of `display` values: Day 4 |
| 3.2 Units | the problem; 2 answered questions (with the `dvh` fallback) | percentage pitfalls; `clamp()`: Day 3 (3.1) |
| 3.3 Typography | the problem; 2 answered questions | `text-wrap: balance`, web fonts: Day 4 (4.8) and Day 6 (type) |
| 3.4 Borders and outlines | the problem; 2 answered questions | layered and inset shadows: Day 4 (4.7) and Day 6 (depth) |
| 4.1 Flexbox | the problem; 3 answered questions | `flex-basis` against `width`, `order`, `align-content`: Day 5 (5.10, the same properties as utilities), and the Session 4 exercises |
| 4.2 Centring and the trap | the problem; 2 answered questions | none needed |
| 4.3 Grid | the problem; 3 answered questions; **`grid-template-areas` for page shells** (measured) | implicit rows (`grid-auto-rows`): Day 5 (5.10) |
| 4.4 Galleries | the problem; 2 answered questions | none needed |
| 4.5 Flexbox or Grid | the problem; 2 answered questions | none needed |
| 5.1 Overflow | the problem; 2 answered questions | `overflow: clip`, `scrollbar-gutter`: rare in daily work; recognition only, later if a lab needs them |
| 5.2 Positioning | the problem; 3 answered questions; **`position: fixed` inside a transformed ancestor** (measured) | none needed |
| 5.3 Motion | the problem; 2 answered questions | timing and easing in depth: Day 3 (3.10) and Day 33 (motion) |
| 5.4 New CSS | the problem; 2 answered questions | CSS nesting and a subgrid example: Day 3 (3.2) |

**What could still be explained better (for the learner's feedback to confirm):** sections 1.4 and 2.2 are the thinnest on worked examples for their weight; if the learner reports either as unclear, they are the first candidates for a second pass.
