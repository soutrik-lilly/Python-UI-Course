# Day 2 - topic map for the whole day (author only, Charter R19)

**Written 13 Dec 2026** before rewriting the lesson. Every subtopic of every section, marked against the old lesson: **covered**, **shallow** (mentioned, not taught: no full explanation, no worked code, no scenario), or **missing**. The rewrite covers every row marked for Day 2; rows deferred name the day that covers them.

**Benchmarks:** web.dev *Learn CSS* (a full module for each of: box model, selectors, cascade, specificity, inheritance, colour, sizing units, layout, Flexbox, Grid, logical properties, spacing, pseudo-elements, pseudo-classes, borders, shadows, focus, z-index and stacking, custom properties, transitions, overflow, typography); MDN's guides (eight for Flexbox alone; the Grid, positioning, overflow, box model and cascade guides); the CSS specifications; the learner's AgentDesk code; real incidents.
**Measured on 13 Dec 2026 for the rewrite (Chromium):** the parser repairs a div inside a p into p, div, a loose text node and an empty p; an unknown element is inline by default; `img` has no children (void); attribute selectors including `^=`; child versus descendant combinators (with a non-inherited property: `color` inherits and fooled the first test); `+` and `~`; a print-only stylesheet does not apply on screen; `@import` after a rule is ignored; `initial`, `unset`, `revert`; `calc()`; property names and type selectors are case-insensitive, class names case-sensitive; `//` and `#` are not comments in CSS; user-agent defaults for lists, buttons, inputs and tables.

## Session 1 - what a page is made of, and how CSS reaches it
| Id | Subtopic | Old lesson | Plan |
|---|---|---|---|
| S1-01 | elements, tags, attributes, nesting, the tree | covered | keep, deepen |
| S1-02 | void elements (`img`, `link`, `meta`, `input`, `br`) | missing | Day 2 rewrite |
| S1-03 | the DOM is not the file: the parser repairs invalid nesting | missing | Day 2 rewrite (measured) |
| S1-04 | block, inline, inline-block, and unknown elements | shallow | Day 2 rewrite (measured) |
| S1-05 | meaningful elements and why (landmarks, buttons, links) | shallow | Day 2 rewrite |
| S1-06 | class and id; several classes; data attributes | shallow | Day 2 rewrite (measured) |
| S1-07 | rule anatomy | covered | keep |
| S1-08 | the selector catalogue: type, class, id, universal, attribute, grouping, descendant, child, adjacent and general siblings | missing | Day 2 rewrite (measured); pseudo-classes stay in Session 2 |
| S1-09 | three ways to attach CSS; the `link` element's attributes (`rel`, `href`, `media`) | shallow | Day 2 rewrite (measured: `media="print"`) |
| S1-10 | the order of stylesheets; `@import` and why to avoid it | missing | Day 2 rewrite (measured) |
| S1-11 | relative, root-relative and full paths | covered (13 Dec) | keep |
| S1-12 | value types: keywords, numbers, lengths, percentages, colours, strings, functions (`calc`, `var`, `min`) | shallow | Day 2 rewrite (measured: `calc`) |
| S1-13 | the global keywords `inherit`, `initial`, `unset`, `revert` | missing | Day 2 rewrite (measured) |
| S1-14 | shorthand and longhand; the reset trap | covered (13 Dec) | keep, deepen |
| S1-15 | comments, and the comments that are not (`//`, `#`) | missing | Day 2 rewrite (measured) |
| S1-16 | case sensitivity | missing | Day 2 rewrite (measured) |
| S1-17 | error recovery: invalid declarations, invalid selectors, `:is()` | covered (13 Dec) | keep |
| S1-18 | quirks mode and the doctype | covered | keep |
| S1-19 | user-agent defaults in full (lists, buttons, inputs, tables, figures) | shallow | Day 2 rewrite (measured) |
| S1-20 | DevTools: Elements, Styles, Computed, the box-model diagram, Network, the device toolbar, forcing states, a debugging method | shallow | Day 2 rewrite (from the Chrome documentation; interface steps not measured) |

## Session 2 - which rule wins
| Id | Subtopic | Old lesson | Plan |
|---|---|---|---|
| S2-01 | the cascade's rounds: origin and importance, layers, specificity, order | covered | deepen with worked cases |
| S2-02 | origins (browser, author, user) and how `!important` flips them | shallow | Session 2 rewrite |
| S2-03 | specificity arithmetic, with many worked selectors | covered | deepen |
| S2-04 | `:is()`, `:not()`, `:where()` and specificity | shallow | Session 2 rewrite |
| S2-05 | inline styles and `!important` in the cascade | shallow | Session 2 rewrite |
| S2-06 | inheritance: the full list of what inherits; forcing it | shallow | Session 2 rewrite |
| S2-07 | colour formats: named, hex (with alpha), `rgb`, `hsl`, `currentColor`, `transparent` | shallow | Session 2 rewrite |
| S2-08 | how contrast is calculated, and how to check it | shallow | Session 2 rewrite |
| S2-09 | opacity versus transparent colours | covered | keep |
| S2-10 | custom properties: scope, inheritance, fallback, overriding per component, invalid values | shallow | Session 2 rewrite |
| S2-11 | pseudo-classes: user action, input states, structural (`:nth-child` basics), `:not` | shallow | Session 2 rewrite; formulas in depth on Day 4 (4.9) |
| S2-12 | pseudo-elements: `::before`, `::after`, `::placeholder`, `::marker`, `::selection` | shallow | Session 2 rewrite |

## Session 3 - how big is a box
| Id | Subtopic | Old lesson | Plan |
|---|---|---|---|
| S3-01 | the four boxes, with numbers | covered | deepen with diagrams |
| S3-02 | `box-sizing`, the reset, and how the reset is written | covered | keep |
| S3-03 | margin collapse: the three cases and how to stop it | shallow | Session 3 rewrite |
| S3-04 | negative margins; `auto` margins | missing | Session 3 rewrite |
| S3-05 | the `display` values in one table | missing | Session 3 rewrite |
| S3-06 | width and height: `auto`, percentages, `min-`/`max-`, intrinsic sizes (`min-content`, `max-content`, `fit-content`) | missing | Session 3 rewrite |
| S3-07 | units: absolute, font-relative, viewport (with `svh`, `lvh`, `dvh`), percentages and what they refer to | shallow | Session 3 rewrite |
| S3-08 | `min()`, `max()`, `clamp()` | missing | Session 3 rewrite (basics); fluid type on Day 3 (3.1) |
| S3-09 | typography: font stacks, weights, size scale, `line-height`, `letter-spacing`, text alignment, wrapping, truncation, line clamp | shallow | Session 3 rewrite; web fonts on Day 4 (4.8) |
| S3-10 | borders (styles, per side), `border-radius` (per corner, pills, circles) | shallow | Session 3 rewrite |
| S3-11 | shadows: offsets, blur, spread, inset, layered; text shadow | shallow | Session 3 rewrite |
| S3-12 | outlines and focus rings | covered | keep |

## Session 4 - lining things up
| Id | Subtopic | Old lesson | Plan |
|---|---|---|---|
| S4-01 | Flexbox: container and items, the two axes, `flex-direction` (four values) | shallow | Session 4 rewrite |
| S4-02 | `flex-wrap` and `flex-flow` | shallow | Session 4 rewrite |
| S4-03 | alignment: `justify-content` (all values), `align-items`, `align-self`, `align-content` for several lines | shallow | Session 4 rewrite |
| S4-04 | `flex-grow`, `flex-shrink`, `flex-basis`: how free space and overflow are shared, with arithmetic | missing | Session 4 rewrite |
| S4-05 | the `flex` shorthand and its common values | covered | deepen |
| S4-06 | `gap`; `order` and why reordering hurts keyboard and screen-reader users | missing | Session 4 rewrite |
| S4-07 | auto margins in Flexbox | shallow | Session 4 rewrite |
| S4-08 | the minimum-size trap | covered | keep |
| S4-09 | typical Flexbox patterns: nav bar, media object, input group, sticky footer, card | shallow | Session 4 rewrite |
| S4-10 | Grid: tracks, lines, `fr`, `repeat`, `minmax` | covered | deepen |
| S4-11 | explicit versus implicit grid; `grid-auto-rows`, `grid-auto-flow`, `dense` | missing | Session 4 rewrite |
| S4-12 | placing items by line numbers and spans; negative lines; named lines | shallow | Session 4 rewrite |
| S4-13 | `grid-template-areas` | covered (13 Dec) | keep |
| S4-14 | alignment in Grid: `justify-items`, `align-items`, `place-items`, `justify-content` | missing | Session 4 rewrite |
| S4-15 | `auto-fit` and `auto-fill` | covered | keep |
| S4-16 | subgrid | missing | Session 4 rewrite (recognise); depth on Day 6 |
| S4-17 | choosing between Flexbox and Grid | covered | keep |

## Session 5 - what scrolls, and what sits on top
| Id | Subtopic | Old lesson | Plan |
|---|---|---|---|
| S5-01 | `overflow` values, per axis; scroll containers | covered | deepen |
| S5-02 | the height chain | covered | keep |
| S5-03 | `overflow: clip`, `scrollbar-gutter`, `overscroll-behavior`, `scroll-behavior` | missing | Session 5 rewrite (recognise) |
| S5-04 | positioning: the five values, offsets, `inset`, the containing block | shallow | Session 5 rewrite |
| S5-05 | sticky positioning and why it sometimes does not stick | shallow | Session 5 rewrite |
| S5-06 | stacking contexts, `z-index` scales in real code | covered | deepen |
| S5-07 | fixed inside a transformed ancestor | covered (13 Dec) | keep |
| S5-08 | transitions: properties, duration, easing, delay; what can be transitioned | shallow | Session 5 rewrite |
| S5-09 | transforms: translate, scale, rotate, origin | shallow | Session 5 rewrite |
| S5-10 | keyframe animations: iteration, direction, fill mode; reduced motion | shallow | Session 5 rewrite; depth on Day 33 |
| S5-11 | newer CSS: layers, `:has()`, container queries, logical properties, nesting | shallow | recognise here; depth on Days 3 and 4 |

**Totals:** 72 subtopics. Old lesson: 22 covered, 33 shallow, 17 missing (counted row by row). In other words, more than two thirds of the day's subtopics (50 of 72) were not properly taught. Every shallow or missing row is now taught on Day 2, except the rows deferred above (each to a named later day).
