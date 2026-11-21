# UI Mastery Syllabus v3: the 3-day cut, aimed at the LKIF dashboard

Date: 2026-11-19. This is a **review of v2** (`UI_MASTERY_SYLLABUS_v2_MODULE_ARCHITECTURE.md`) and a **revised plan**. It is written to be dropped into your `python-ui` chat and to keep the work continuous with the LKIF dashboard decision (`LKIF_DASHBOARD_STACK_DECISION.md`).

## 1. Verdict
**Yes: spend 3 days learning, with one dummy project, then build the real dashboard next week. That is the right process.** The v2 architecture is sound and the facts I could check are right, but **v2 cannot be run in 3 days as written**, and it points at a different target. Four reasons:
1. **Size.** v2 itself totals **34 to 42 hours** and says it is "a 5 to 6 day program". You have 3 days (about 22 to 24 hours of real learning).
2. **Target.** v2's North Star and its biggest capstone (A: streaming chat with SSE, a two-tab race test) serve your **vendor-risk chat** project. The LKIF dashboard is a different shape: tables, filters, approve and reject with a reason, polling, ops screens.
3. **It is a plan, not content.** v2 ends with "Awaiting confirmation to proceed with Module 0's full content build". Nine modules, each through a Builder and Validator pass, cannot be built and learned in 3 days.
4. **A few items conflict with the LKIF decision** (section 3) and some LKIF skills are missing (section 4).
**What to do:** keep v2 as the long-term map ("Track 2", for the chat project), and run the **v3 cut below** as "Track 1". Generate lesson content **just in time**, one module at a time, rather than all up front.
**What I could not check:** the `python-ui` chat itself (it is not among the transcripts I can read, so I judged the file, not the discussion), and the references to your vendor-risk project Bible (§2.1, §5.6, §5.7, §9.5, §16, §18 gates), which I have not seen.

## 2. What I verified in v2
| v2 claim | Result |
| --- | --- |
| FastHX offers `@jinja.hx(...)` and `@jinja.page(...)`; the `Jinja` object is built once | **Correct.** FastHX is MIT, tiny (about 14 KB) and its only dependency is FastAPI |
| The HTMX SSE extension differs between 2.x and 4.x ("no `sse-swap` in 4.x") | **Correct.** 2.x uses `hx-ext="sse"`, `sse-connect`, `sse-swap`; 4.x streams any response with `Content-Type: text/event-stream` and drops `sse-swap` |
| Tailwind v4 is CSS-first (`@theme`), not `tailwind.config.js` | **Correct**, and daisyUI 5 repeats it |
| DaisyUI themes are pure CSS via `data-theme` | **Correct**; v2 omits that **daisyUI 5 requires Tailwind 4** and that a custom theme is defined with `@plugin "daisyui/theme"` |
| A wrong DaisyUI class "fails silently" | not verified by me; plausible, test it on Day 2 |
| Playwright or Cypress must wait on `htmx:afterSwap`, never a fixed timeout | the principle is right; not verified in detail |
**Two htmx 4 facts v2 does not mention, which matter for LKIF:** htmx 2 does **not** swap 4xx and 5xx responses, while htmx 4 swaps everything except 204 and 304; and out-of-band swaps run in a different order. The dashboard's error messages and its 204-on-no-change polling depend on this.

## 3. Where v2 conflicts with the LKIF decision
| v2 says | LKIF needs | Change |
| --- | --- | --- |
| "Zero-build", "zero-tooling" | one Tailwind build step; assets **vendored** (no CDN allowed in the org) | allow one build: the Tailwind standalone CLI (with daisyUI) or a committed `app.css`; teach the CDN once for experiments only |
| HTMX version not pinned (only a warning) | pin **2.x** (4.0 is still "next" on npm until early 2027) | pin 2.x; spend 20 minutes on the 4.x differences |
| Module 8: **Cypress** (Node and npm) | Python-only, packages from Artifactory | replace with **pytest + httpx** against the app and a mock LKIF; Playwright for Python only if time remains |
| Module 2: FastHX as a core module | an extra dependency to approve | make it a **1-hour optional comparison** on Day 2; the capstone uses plain `Jinja2Templates` |
| DaisyUI uses a built-in theme | a **Lilly theme** from design tokens | add a custom-theme exercise |
| Capstone B (dashboard): "a chart, to be evaluated later" | server-drawn **SVG or CSS bars** | decide now: no JavaScript chart library in the first slice |

## 4. What v2 is missing for the LKIF dashboard
Add these to the cut: the **BFF pattern** (a FastAPI service that forwards the user's token and `X-EMAIL` to another API with a shared async `httpx` client); **HTMX polling** (`every 15s`, `204` for no change); **HX-Trigger** responses to raise toasts; **error handling in htmx 2** (4xx and 5xx do not swap, so listen for the error event); **server-side filtering, sorting and paging** driven by query parameters with `hx-push-url`; **drawer and dialog** patterns (native `<dialog>`, daisyUI `drawer`, Alpine `x-transition`); **Jinja macros chosen by field kind** (the registry's kinds: text, answer, sql-list, text-list, ordered-questions, entities, tags); **role-aware rendering**; **CSRF and Content-Security-Policy basics** (a cookie-based gateway means another site could trigger a POST); **simple server-drawn SVG bars**; **accessibility basics** (focus, `aria`, contrast); **design basics** (a spacing scale, a type scale, color roles: the part that makes it look good); **testing with an ASGI mock**.

## 5. The v3 cut
| # | Module (v2 number) | Hours | Keep, change or add | Cut |
| --- | --- | --- | --- | --- |
| A | Web fundamentals (0) | 2.5 | keep; start with a 20-minute skip test; add DevTools (Elements and Network) | the long form |
| B | HTMX core (1) | 4 | keep `hx-get/post/target/swap/trigger`, `delay`, `every`, `hx-vals`, `hx-include`, `hx-push-url`, `hx-indicator`, OOB swaps, `HX-Request`; **add** polling with 204, `HX-Trigger`, the htmx 2 error event, the 4.x differences | **SSE (move to Track 2)** |
| C | Alpine (3) | 2 | keep the rule (ephemeral state in Alpine, server-owned state in HTMX); build a drawer, a toggle and a dialog | `$watch`, `x-for` depth |
| D | Tailwind v4 (4) | 2.5 | keep the CSS-first `@theme`; layout (flex, grid), spacing, type; the build | v3 history |
| E | daisyUI 5 (5) | 2.5 | `stat`, `table`, `badge`, `tabs`, `drawer`, `modal`, `toast`, `join`, `skeleton`, `menu`; **the Lilly theme**; check no gradients | `chat-bubble` |
| F | Jinja structure (6, contrast part) | 0.5 | partials, macros by field kind | **htmy (Track 2)**; FastHX (optional, 1 h) |
| G | **Capstone: the LKIF Review Board (mock)** (7B, reshaped) | 8 | the dashboard from section 7 | Capstones A and C (Track 2) |
| H | Testing (7 and 8, reshaped) | 1.5 | pytest + httpx ASGI tests on HTML fragments | **Cypress (Track 2, as Playwright for Python)** |
| | **Total** | **23.5** | | about 3 days of 7.5 to 8 hours |

## 6. The schedule
| Day | Blocks | Done when |
| --- | --- | --- |
| **1** (7.5 h) | A (2.5) + B (4) + the mock API and a first list page (1) | a FastAPI mock returns `me`, `pillars`, `entries`; a page filters and pages the list with no reload; polling works |
| **2** (8 h) | C (2) + D (2.5) + E (2) + F (0.5) + start the Board shell (1) | the Lilly theme builds; a drawer slides in; tabs, stat strip and table look like the design |
| **3** (8 h) | G (finish the Board, 6.5) + H (1.5) | every item in the definition of done (section 7) passes |
Hours are my estimates. If you fall behind, **cut polish, never the capstone**: the Board is what proves the skills.

## 7. The dummy project: the LKIF Review Board (mock)
A FastAPI service that renders a review dashboard from a **mock LKIF API** (a second small FastAPI app returning the real response shapes). Because the mock mirrors the real admin API, **the finished project becomes the first slice of the real dashboard**.
**Mock API (the real shapes, from `LKIF_SYSTEM_MAP.md` 12):**
`GET /admin/me` returns `{email, name, expires_in_seconds, roles{operator, super_admin, domains[{parent_agent, domain, roles}]}, scopes[{parent_agent, domain, domain_name, roles}]}`. `GET /admin/pillars` returns the pillars with `columns` and `actions[{id, label, from}]`. `GET /admin/{pillar}/summary` returns `{counts, oldest_pending_at, last_change_at, by_domain}`. `GET /admin/{pillar}/entries?parent_agent&domain&status&limit&offset` returns `{count, total, offset, entries[]}`. `GET .../entries/{id}` returns `{entry, sync}`; `GET .../history` returns `{entry_id, rows[]}`; `POST .../actions/{approve|invalidate|reopen}` with `{reason}`. Errors: 401, 403, 404, 409, 422. Seed about 60 entries across two pillars, with statuses `inactive`, `active`, `invalidated`.
**Definition of done (the Board):**
1. Scope bar from `scopes`; tabs from `pillars`; a token countdown that turns amber at 10 minutes.
2. Stat strip from `summary`, refreshed every 15 s and **only swapped when `last_change_at` changes** (204 otherwise).
3. Status chips, a domain filter, debounced search; every filter state is in the URL.
4. Paged table (`offset`, `total`) with sortable headers.
5. Row click opens a drawer: detail fields drawn by **kind** with one macro per kind; a history timeline; a sync badge.
6. Approve, invalidate and reopen through a `<dialog>` with a required reason; the reply swaps the row, updates the strip out-of-band and raises a toast.
7. One sentence per error code; a 401 shows "reload to sign in again".
8. Buttons hidden for roles that may not act (an operator sees none).
9. A server-drawn SVG bar chart (entries by status).
10. Skeleton loading, empty states, `prefers-reduced-motion` respected.
11. pytest + httpx tests: each route returns the right fragment; a 409 shows the message; the 204 poll leaves the DOM alone.
12. The Lilly theme builds with no gradients and passes contrast (WCAG AA) on text and buttons.

## 8. Version policy
Look up and **pin exact versions on the day**, as your own rules require. Targets: HTMX **2.x**; Alpine **3.x**; Tailwind **4.x**; daisyUI **5.x** (requires Tailwind 4); FastAPI, Jinja2 and httpx **as pinned in the LKIF lockfile**. For the 3 days only, loading from a CDN is fine for experiments; the real dashboard vendors everything.

## 9. Handoff
**Paste into the `python-ui` chat:** this file; `LKIF_DASHBOARD_STACK_DECISION.md` (sections 1, 6, 7); `LKIF_SYSTEM_MAP.md` sections 12 and 13; and one instruction: *"Build lesson content just in time, one module at a time, from the v3 cut, each followed by a short independent check; the capstone is the LKIF Review Board in section 7."*
**Bring back to this chat when the 3 days end:** the capstone repo (or its file tree), the list of macros and partials you wrote, anything that surprised you, and a yes or no on each decision in `LKIF_DASHBOARD_STACK_DECISION.md` section 10. Then we (1) rebase the LKIF backend patch for the summary, paging, scopes and `detail`, and (2) build the real dashboard from your Board.
**Track 2 (later):** HTML and CSS depth, SSE and the streaming chat capstone, the CRUD capstone, htmy, and E2E tests (Playwright for Python or Cypress), all for the vendor-risk chat project.
