# UI Course Build Plan v1
For: `UI_MASTERY_SYLLABUS_v3_LKIF_3DAY.md` (dated 2026-11-19). This plan dated 2026-11-21.

Rule for this whole plan: the v3 syllabus is fixed. I change nothing in it. Where it is silent or inconsistent, I flag it (section 2) and state the default I will use. You can overrule any default.

---

## 1. What the syllabus asks (my reading)

- **Goal:** in 3 days (23.5 hours), learn enough to build and review a server-rendered dashboard: FastAPI + Jinja2 + HTMX 2.x + Alpine 3.x + Tailwind 4 + daisyUI 5.
- **Proof of learning:** one capstone, the "LKIF Review Board (mock)", with a 12-item definition of done (DoD).
- **Build rule:** write lesson content just in time, one module at a time, each followed by an independent check.
- **Deferred to Track 2:** SSE and streaming chat, htmy, Cypress/Playwright E2E, CRUD capstone, HTML/CSS depth.
- **Version rule:** pin exact versions on the day; vendor assets (no CDN in the real dashboard).

| Block | Module | Hours (table) | Day |
| --- | --- | --- | --- |
| A | Web fundamentals (with 20-min skip test, DevTools) | 2.5 | 1 |
| B | HTMX core (+ polling/204, HX-Trigger, htmx 2 errors, 4.x differences) | 4 | 1 |
| C | Alpine (rule, drawer, toggle, dialog) | 2 | 2 |
| D | Tailwind v4 (`@theme`, layout, spacing, type, build) | 2.5 | 2 |
| E | daisyUI 5 (10 components, Lilly theme, no gradients) | 2.5 | 2 |
| F | Jinja structure (partials, macros by field kind) | 0.5 | 2 |
| G | Capstone: the Board | 8 | 1, 2, 3 |
| H | Testing (pytest + httpx on HTML fragments) | 1.5 | 3 |

---

## 2. Flags from the read (nothing edited)

| # | Finding | Why it matters | Default I will use | Needed before |
| --- | --- | --- | --- | --- |
| F1 | Hours disagree: E is 2.5 in the table but 2 in Day 2; G is 8 in the table but 1 + 1 + 6.5 = 8.5 across days. Totals still equal 23.5. | Session lengths drive how much each lesson can hold. | The **day schedule** is binding (Day 1 = 7.5, Day 2 = 8, Day 3 = 8). | E, G |
| F2 | Section 4 lists additions and the DoD needs skills that no module owns: CSRF/CSP basics, accessibility basics, design basics (spacing, type, color roles), BFF pattern, SVG bars, role-aware rendering. | Without a home, they get skipped and the DoD cannot pass. | Placed per the traceability table in section 5. Marked PROPOSED. | per item |
| F3 | Two prerequisites sit outside every module: **forms and query strings** (B uses `hx-include`, `hx-vals`, URL state) and **Jinja2 basics** (Day 1's first list page). F covers only partials and macros. | B and Day 1 fail on first contact without them. | Add two short segments **inside A's 2.5 h**: "forms and query strings" (15 min) and "data to HTML with Jinja2, minimum" (20 min). | A |
| F4 | A cannot reach textbook depth in 2.5 h once the skip test and F3 are inside it. | You asked for deep, child-level explanation. The syllabus caps A. | A teaches **only what B to G use**, explained fully, plus a "go deeper after day 3" reading list. Depth for HTML/CSS is Track 2. | A |
| F5 | Files the syllabus refers to are not in the course folder (it holds only the syllabus): `LKIF_DASHBOARD_STACK_DECISION.md`, `LKIF_SYSTEM_MAP.md` sections 12-13. | I need the **Lilly theme tokens** (E, DoD 12), the **field-kind payloads** (F, DoD 5: text, answer, sql-list, text-list, ordered-questions, entities, tags) and "the design" Day 2 says to match. | Until supplied: neutral PLACEHOLDER tokens and invented kind payloads, each labelled "MOCK SHAPE, replace". | E, F |
| F6 | Source policy: the Tailwind standalone binary, `daisyui.mjs`, `daisyui-theme.mjs`, htmx and Alpine files come from GitHub or npm releases. Org rule says packages come from Artifactory. | The course tells you to download and commit these files. | Lesson says: download from the official release, record version and SHA-256, commit to repo, and **confirm the source with your platform team**. Python packages via your Artifactory index. | B (vendoring) |
| F7 | daisyUI's own docs say the CDN build lacks the `is-drawer-open:` and `is-drawer-close:` variants. | The syllabus allows CDN for experiments; the drawer exercise would silently misbehave. | Drawer work uses the **built CSS**. CDN only for non-drawer experiments. | C, E |
| F8 | Syllabus items marked "not verified": a wrong daisyUI class fails silently; Playwright/Cypress must wait on `htmx:afterSwap`. | Lessons must not teach unverified claims. | I run both in a real browser during the E and H builds and report the result. | E, H |
| F9 | `history timeline` (DoD 5) is not in E's component list. | Needs either `timeline` or plain utilities. | Teach it with Tailwind utilities (D); mention `timeline` as optional. | G5 |
| F10 | Token countdown (DoD 1) needs `x-init`, `x-text`, `:class`, `setInterval`; C's list names only drawer, toggle, dialog. | It is the best example of "ephemeral state belongs in Alpine". | C's worked examples include the countdown. | C |

---

## 3. Teaching design (mentor mode, not code dispenser)

**Principles**
1. Problem first, tool second. Every topic opens with the pain it removes.
2. Start from what you already know (FastAPI, HTTP, async, Python objects), then name the web term. Physical-world analogy as a second hook.
3. Explain **why** at every step, in cause chains: "this exists because of that, which is why this happens."
4. You type the code. I explain each line. No wall of code to paste and run.
5. Break things on purpose, then read the error. Errors are taught, not hidden.
6. Everything connects to the Board: each lesson ends by naming the DoD item it serves.
7. If I cannot run something, the lesson says so (section 6).

**The loop inside every topic** (your own order): predict, mental model, build, break, explain, recall.

| Step | What happens |
| --- | --- |
| Predict | I ask what you think will happen before showing it. |
| Mental model | Diagram plus the analogy. Why it exists. |
| Build | Small increments (about 15 lines max per step). After each: the expected visible result and a DevTools check. |
| Break | A deliberate failure, with the error text shown. |
| Explain | You say it back in your own words. |
| Recall | 3-5 questions, no notes. A short warm-up repeats yesterday's key ideas. |

**Lesson components and placement**

| Component | Purpose | Where |
| --- | --- | --- |
| Why / problem | Motivation | Topic opening |
| Objectives (testable) | What you can do after | Module top |
| Definition (plain words, term bold on first use) | Shared vocabulary | After the problem |
| Mental model + diagram | Structure of the idea | Before any code |
| Worked example, narrated | How a senior starts thinking | Before guided build |
| Guided build | Type-along with expected output | Core of every topic |
| Patterns and variations | 2-3 forms of the same idea | After first success |
| Real-world usage | Named, sourced; plus the Board tie | After patterns |
| Break-it lab | Learn the error | After patterns |
| Pitfalls (WRONG, ERROR, WHY, FIX) | Fast failure recognition | End of topic |
| Keynote box | 3-5 lines to remember | End of topic |
| Trivia / history | Memory hooks; 1-2 per topic, sourced, sparing | Anywhere it aids recall |
| Recall questions | Explain-back | End of topic |
| Exercises (easy, medium, hard) | Practice; solvable from taught content only | End of module |
| Cheat-sheet (1 page) | Day-of lookup | Module end |
| Version box | Exact pins, date, source | Module top |
| Further reading | Verified links only | Module end |

**Capstone hint ladder** (so the Board is learning, not copying): L1 a question, L2 a pointer to the lesson section, L3 a skeleton with blanks, L4 the reference solution in a separate file, opened only after you try.

---

## 4. Emphasis matrix

| Module | Theory : practice | Verbosity | Most space goes to | Real-world / trivia |
| --- | --- | --- | --- | --- |
| A Web fundamentals | 45 : 55 | Medium-high on 4 models (DOM, box model, events, request to page); terse on tag lists | Models and "why"; DevTools (Elements, Network); forms and query strings; Jinja2 minimum | History of HTML/HTTP, 1-2 items |
| B HTMX | 25 : 75 | High (core of the course) | Request-to-swap trace for every attribute; polling and 204; HX-Trigger; htmx 2 error handling; OOB; 4.x differences as a comparison table (20 min) | Where hypermedia is used, only if sourced |
| C Alpine | 25 : 75 | Medium | The one rule (ephemeral vs server-owned); countdown, toggle, drawer, dialog; how Alpine meets swapped HTML | Light |
| D Tailwind v4 | 25 : 75 | Medium | The build with the standalone CLI; `@theme`; flex/grid, spacing, type scale | Why utility-first (short) |
| E daisyUI 5 | 20 : 80 | Medium | Ten components built into the Board shell; the Lilly theme; contrast checks; no gradients | Light |
| F Jinja structure | 30 : 70 | Low (30 min) | Partials; one macro per field kind; roles in templates | None |
| G Capstone | 5 : 95 | Low text, high feedback | Session briefs, hint ladder, review checklist | None |
| H Testing | 30 : 70 | Medium | ASGI mock, fragment assertions, the "204 leaves the DOM alone" test | Light |

---

## 5. Traceability: nothing in the syllabus without a home

| Syllabus item | Taught in | Applied in |
| --- | --- | --- |
| DoD 1 scope bar, tabs, token countdown (amber at 10 min) | C (countdown), E (tabs) | G2 |
| DoD 2 stat strip, 15 s poll, 204 unless `last_change_at` changed | B (polling, `hx-vals`/`hx-include`), E (stat) | G3 |
| DoD 3 chips, domain filter, debounced search, URL state | B (`delay`, `hx-push-url`), E (join) | G4 |
| DoD 4 paged, sortable table | B (query params), E (table) | G4 |
| DoD 5 drawer, kind macros, history, sync badge | C/E (drawer), F (macros), D (timeline utilities) | G5 |
| DoD 6 dialog with reason, row swap, OOB strip, toast | C (dialog), B (OOB, HX-Trigger), E (modal, toast) | G6 |
| DoD 7 one sentence per error code; 401 message | B (htmx 2 error events) | G6, H |
| DoD 8 role-aware buttons | F (conditionals on roles) | G6 |
| DoD 9 server-drawn SVG bars | 20-min SVG micro-lesson (PROPOSED) | G7 |
| DoD 10 skeleton, empty states, reduced motion | E (skeleton), D (`motion-reduce`) | G7 |
| DoD 11 pytest + httpx tests | H | G (all) |
| DoD 12 Lilly theme, no gradients, WCAG AA | D (build), E (theme) | G8 |
| BFF pattern (forward token and `X-EMAIL`, shared async `httpx` client) | G1 brief (15 min, PROPOSED) | G1 |
| CSRF and CSP basics | G6 brief (15 min, PROPOSED) | G6 |
| Accessibility basics (focus, `aria`, contrast) | Keynote boxes in A, C, E | G8 |
| Design basics (spacing scale, type scale, color roles) | D (scales), E (roles) | G8 |
| Server-side filter, sort, page with `hx-push-url` | B | G4 |
| Testing with an ASGI mock | H | G |

Topics the dossiers must verify before teaching (I have not confirmed them): Alpine's default build needs `unsafe-eval` under a strict CSP, and a CSP-compatible build exists; htmx's `allowEval` setting; WCAG AA ratios (4.5:1 normal text, 3:1 large text and UI parts) cited from W3C.

---

## 6. Two-agent protocol

**Honest limit:** both agents are the same model in one chat, so they are not truly independent. Your rule says never self-certify a QA score in the session that wrote the content. So:
- In this chat, Agent 2 finds and fixes defects, and issues **findings, not a score**.
- For certification, I give you the module package and the Auditor charter to paste into a **fresh chat**. I suggest this at least for B and G.

**What I can run here (checked today):** Python 3.12, Jinja2 3.1.6, BeautifulSoup, lxml, Playwright 1.63 with headless Chromium, Node 22. **Not present:** FastAPI, Starlette, httpx, pytest, uvicorn. A probe download of the FastAPI wheel succeeded (0.165.0); I deleted it and cannot confirm which index served it. I install nothing further until you rule on this (section 9).

Every code block carries one status label with evidence saved:
`RUN` (executed, output logged) / `BROWSER-RUN` (real headless Chromium, with a stdlib mock backend) / `DESK-CHECKED` (read only; you confirm in the checkpoint) / `UNVERIFIED`.

**Agent 1, Curator and Builder: the dossier, then the lesson**

| Part | Content |
| --- | --- |
| D1 Scope brief | Syllabus lines for this module quoted exactly: hours, keep/cut/add, DoD items served, exit criteria |
| D2 Topic tree | Topics, subtopics, order with reasons, theory:practice weight, verbosity |
| D3 Version and source ledger | Exact pins, date, URL, how verified, breaking changes |
| D4 Concept inventory | Definitions, mental models, analogies, why it exists, keynotes, trivia (sourced) |
| D5 Code bank | Every snippet, with its status label and evidence |
| D6 Exercise bank | Easy, medium, hard; solutions in a separate file; likely wrong answers |
| D7 Pitfalls | WRONG, ERROR, WHY, FIX, each reproduced |
| D8 Usage notes | Industry use, each with a source; unsourced claims are dropped |
| D9 Lesson script | Sequence and minutes, fitting the module's hours |

Sources, in order: official docs and release notes; source repositories; maintainers' posts; then practitioner write-ups. A claim from a single secondary source is marked as such.

**Agent 2, Auditor**

| Check | Passes when |
| --- | --- |
| Syllabus conformance | Every keep/add honored; nothing from the cut list; fits the hours; DoD mapping holds |
| Accuracy and recency | Every version-sensitive claim re-fetched from a primary source on the day |
| Code | Re-run what is runnable; every name defined or imported; versions pinned; no blocking I/O in `async def`; no CDN in production code; no emojis; storage names from config |
| Pedagogy | Predict, break and recall present; no forward references to untaught ideas; jargon defined at first use; exercises solvable from the module alone |
| Completeness | Every dossier topic appears in the lesson; every DoD item served |
| Verbosity | Matches the matrix in section 4 |
| Policy | Artifactory for packages; no Lilly content sent to public sites; no secrets in code |

Severity: Critical (wrong, unsafe, will not run, breaks syllabus or policy), Major (missing component, unverified version claim), Minor (clarity). Maximum 2 fix loops. Any open Critical stops the module. Majors ship only with your sign-off.

**Per-module package:** `lesson`, `dossier`, `exercises` and `solutions` (separate files), `audit findings`, `evidence logs`, `cheat-sheet`.

---

## 7. Build order

Sequence: A, B, C, D, E, F, G, H. Each module: dossier, lesson, audit, fixes, your read-through, your go for the next. The Board's reference solution grows with each wave, so every capstone session has a tested answer key.

| Wave | Modules | Ready before |
| --- | --- | --- |
| 1 | A, B, G1 brief | Day 1 |
| 2 | C, D, E, F, G2 brief | Day 2 |
| 3 | G3 to G8 briefs, H | Day 3 |

My earlier files (`UI_MASTERY_SYLLABUS_v2...`, `MODULE_0_WEB_FUNDAMENTALS.md`) are superseded. Module A starts from scratch. I will not repeat the "42/42" style score used on the old Module 0; it was self-scored.

---

## 8. Version ledger (provisional; re-verified at each module build)

| Component | Syllabus target | Found today | Source quality | Action |
| --- | --- | --- | --- | --- |
| htmx | 2.x | npm `latest` is 2.0.10; 4.0.0 sits under `next` and is described as stable. htmx 2.0 notes: extensions moved out, SSE extension changed, DELETE uses query parameters, response handling configurable | Official 2.0 announcement; the 4.0 status is one secondary post | Confirm on npm and GitHub at B build; pin exact |
| Alpine | 3.x | Not checked | none | Check at C build |
| Tailwind | 4.x | Standalone CLI exists (no Node); a third-party README cites 4.3.1 | Weak for the version | Check releases at D build |
| daisyUI | 5.x | Sources conflict: 5.5.23, "v5.6", "5.7.x". Official standalone install works with `daisyui.mjs` and `daisyui-theme.mjs`; requires Tailwind 4 | Official install doc; conflicting version numbers | Pin from GitHub releases at E build |
| FastAPI | per LKIF lockfile | My probe resolved 0.165.0 | Informational only | Lockfile governs |
| httpx, pytest, async plugin | per lockfile | Not checked | none | Check at H build |

Correction to what I told you earlier: I said htmx 4.x was "currently beta". That was based on an older page. The newer source says 4.0 is stable while npm `latest` stays on 2.x, which fits the syllabus's pin to 2.x.

---

## 9. Rulings needed

| # | Ruling | My default if you say nothing | Blocks |
| --- | --- | --- | --- |
| R1 | Add "forms and query strings" and "Jinja2 minimum" inside A's 2.5 h (F3, F4)? | Yes | Module A |
| R2 | May I install FastAPI, httpx, pytest in this sandbox for verification, and from which index? | No installs. Server code is `DESK-CHECKED`. Browser behavior is still `BROWSER-RUN`. | Module B verification |
| R3 | Are GitHub-release downloads (Tailwind binary, daisyUI files, htmx/Alpine files) acceptable, or must they be mirrored in Artifactory? | Lesson tells you to confirm with your platform team | Module B |
| R4 | Can you share `LKIF_DASHBOARD_STACK_DECISION.md` (sections 1, 6, 7, 10) and `LKIF_SYSTEM_MAP.md` (12, 13), or the theme tokens and field-kind payloads? | Placeholders, labelled | Modules E, F |

Everything else in section 2 proceeds on its stated default.
