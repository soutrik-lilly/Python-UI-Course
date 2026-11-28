# Module B Dossier: HTMX
Produced by Agent 1 (Curator). Date: 2026-11-22. Status: DRAFT 1, updated 2026-11-22 (integration playground added, section D4b). Not audited. No score.
Method: source-first (your standing rule). Everything below starts from the author's own pages, release notes and files, then was run in a real browser. Secondary sources are marked.

---

## D0. Sources read today (the author's own)

| Source | What I took from it |
| --- | --- |
| htmx.org/docs/ (fetched 2026-11-22) | Intro, triggers, swapping, OOB, parameters, polling, indicators, history, request and response headers, response handling, events, security, config. Install snippet shows 2.0.11 with an integrity hash |
| htmx.org/reference/ | Full attribute, header, event and config lists |
| htmx.org/attributes/hx-swap-oob/ | OOB values, `<template>` rule for table rows, nested OOB |
| htmx.org/headers/hx-trigger/ | The `HX-Trigger` family |
| htmx.org/examples/active-search/ | The author's own debounced-search example |
| github.com/bigskysoftware/htmx `CHANGELOG.md` (master) | History and defaults. **Latest entry is 2.0.10 (2026-04-21); it has no 2.0.11 entry yet** |
| registry.npmjs.org/htmx.org (read-only metadata, nothing installed) | `latest` = **2.0.11** (published 2026-09-22), `next` = **4.0.2** (2026-11-18), 4.0.0 on 2026-08-28; license 0BSD |
| four.htmx.org: What's New in htmx 4, migration guide, docs | The htmx 4 differences |
| raw.githubusercontent.com tags `v2.0.11` and `v4.0.1` | The two JavaScript files used in every browser check. **Both SHA-384 hashes equal the integrity hashes printed in the official docs** |

Secondary (cross-checks only): a Drupal change record and a dev.to post on htmx 4; flaviocopes.com on htmx 4.

---

## D1. Scope brief

**Syllabus row B, quoted:** "HTMX core (1) | 4 | keep `hx-get/post/target/swap/trigger`, `delay`, `every`, `hx-vals`, `hx-include`, `hx-push-url`, `hx-indicator`, OOB swaps, `HX-Request`; **add** polling with 204, `HX-Trigger`, the htmx 2 error event, the 4.x differences | cut: **SSE (move to Track 2)**".
**Day 1:** "A (2.5) + B (4) + the mock API and a first list page (1)". Done when: "a page filters and pages the list with no reload; polling works".

**Board DoD items B prepares:** 2 (15 s poll, 204 when nothing changed), 3 (debounced search, filters, URL state), 4 (paged table), 6 (row swap, out-of-band strip, toast), 7 (one sentence per error code), 11 (the 204-leaves-DOM test, in H).

**Your request, applied:** every topic uses the Bridge method: known ground, do it by hand, name it, open the box, honest verdict, ladder L1 to L5, Board ticket, mastery gate.

**Exit criteria (all must be true):**
1. Explain what htmx changes about links and forms, and say when you would not use it.
2. Read any `hx-*` attribute set and predict the request (method, URL, parameters, headers) and the DOM change.
3. Choose between the eight swap values and the extended targets (`this`, `closest`, `find`, `next`, `previous`).
4. Build a debounced search and a polling strip that does nothing on `204`.
5. Update several places from one response (OOB and `HX-Trigger`).
6. State what happens to 204, 2xx, 3xx, 4xx, 5xx, a dropped connection, and a 422 in htmx 2, and write the handler.
7. List the htmx 4 differences that would break Board code, and why we pin 2.x.
8. Say what a strict Content-Security-Policy breaks in htmx (and what it does not).
9. Find the bug in a short broken snippet (L5).
10. **Trace one request through every layer** (browser, htmx, FastAPI route, Jinja2 template, response, DOM) using the integration playground (D4b), and say where plain CSS enters.

---

## D2. Topic tree and time budget (240 min)

| Block | Min | Topic | Theory : practice | Ends with |
| --- | --- | --- | --- | --- |
| B0 | 10 | **The stack map**: one Approve click traced through every layer | 80 : 20 | Draw it from memory |
| B1 | 25 | Why htmx exists; the by-hand fetch lab versus two attributes | 30 : 70 | Same request in Network, two ways |
| B2 | 30 | Requests and what they send: verbs, parameters, headers | 30 : 70 | Predict three requests |
| B3 | 25 | Targets and swaps; row actions | 30 : 70 | Eight swaps predicted, then run |
| B4 | 25 | Triggers: defaults, `changed`, `delay`, `load`, `from`; debounced search; filters | 30 : 70 | A debounced search |
| B5 | 25 | **The server side: the integration playground, end to end** (browser, htmx, FastAPI, Jinja2, plain CSS); one URL, two answers; `hx-push-url` | 40 : 60 | Trace one request through every layer in Network |
| B6 | 20 | Feedback and polling: indicators, `every`, 204, 286 | 30 : 70 | A strip that polls |
| B7 | 25 | Updating several places: OOB and `HX-Trigger` | 30 : 70 | One response, four updates |
| B8 | 20 | Errors in htmx 2; one sentence per code | 40 : 60 | A handler and a config |
| B9 | 10 | htmx 4.x differences; Content-Security-Policy; vendoring | 60 : 40 | The comparison table, run |
| B10 | 25 | Review: find-the-bug labs, mastery gate, Board ticket | 10 : 90 | Gate passed |
| | **240** | | | |

The playground added 5 minutes to B5; I took them from B9 (the CSP experiment is shorter because the playground already runs under a strict CSP). The total stays 240.

Order: B0 gives you the map. B1 earns trust before syntax. B2 to B4 are what one request sends and does. B5 puts the server back in the picture. B6 and B7 are the two Board patterns (polling, multi-update). B8 is errors. B9 is the future and the security edge. B10 proves it.
Not taught (named only): `hx-boost`, `hx-sync`, `hx-preserve`, `hx-select`, extensions, view transitions, WebSockets and SSE (Track 2), `hx-confirm` and `hx-prompt` (the Board uses a native dialog).

---

## D3. Version and source ledger (provisional; re-check on build day)

| Item | Value | Source | Status |
| --- | --- | --- | --- |
| htmx 2.x, **pinned for the course** | **2.0.11** (`dist/htmx.min.js`, 52,182 bytes, 16,835 bytes with `gzip -9`) | docs install snippet, npm `latest`, tag `v2.0.11` | RUN. SHA-384 `2OatzQy1H+Zd/IIrjr1TcuDGqLXeHhbooAyJY1KdQMKnr4LZ22k31GBLdYKHmVjg` equals the docs' integrity value |
| htmx 4.x | `next` = 4.0.2; stable since 4.0.0 (2026-08-28); tested file 4.0.1 | npm metadata; four.htmx.org | RUN. SHA-384 `BivyoXHiNijYCSpD4U2yACTWhtepF1zpbeioAObmLqqrXC4JOMj5lRs37Vfz52qm` equals the official docs value |
| Where docs live | htmx.org = 2.x (says "the latest version of htmx is 2.x"); four.htmx.org = 4.x; v2.htmx.org = pinned 2.x | the sites | OK |
| Changelog gap | master `CHANGELOG.md` has no 2.0.11 entry although npm and the docs have 2.0.11 | GitHub | **Flag.** Pin 2.0.11 and cite docs and hash |
| License | 0BSD | npm metadata | OK |
| Size claim | docs say "~14k min.gz'd". I measured 16,835 bytes with `gzip -9` | docs; my measurement | Report both; do not repeat 14k as fact |
| Earlier statements of mine, corrected | I said 2.0.10 was latest, and that 4.x was beta. Both were out of date | npm metadata | Fixed here |

---

## D4. Concept inventory (the Bridge method per topic)

Format: **Known ground** (you already have this), **By hand** (the lab you write first), **Name it**, **Open the box**, **Verdict**, **Trap**.

### B0. The stack map
One click on Approve, traced: HTML attributes (A3) -> htmx reads them and builds the request (B) -> HTTP POST with headers (A2, A7) -> FastAPI route (A6) -> Jinja renders a row fragment (A6, F) -> response with `HX-Trigger` -> htmx swaps the row, updates the strip out of band, fires the toast event (B) -> Alpine drawer and dialog state (C) -> Tailwind and daisyUI classes style it (D, E). Every later module marks "you are here". The diagram is text, drawn in the lesson.

### B1. Why htmx exists
- **Known ground.** A link (GET) and a form (GET or POST) both replace the **whole page** (A2, A7).
- **By hand.** A short external script: on click, `fetch` a fragment, set `innerHTML` (A5 skills). Then the same with `hx-get`, `hx-include`, `hx-target`.
- **Name it.** Official statement: `<button hx-post="/clicked" hx-trigger="click" hx-target="#parent-div" hx-swap="outerHTML">` means "when clicked, POST to `/clicked` and replace the element `#parent-div` with the response". Four things become possible (docs): any element can issue a request; any event can trigger it; any HTTP verb; any element can be the target.
- **Open the box.** In Network, both versions send `GET /frag2`. (S15, run.) The htmx one adds `HX-Request: true`. **Observed:** the by-hand `URLSearchParams` sends `q=acme+logistics`, htmx sends `q=acme%20logistics`. The server decodes both the same.
- **Verdict.** Easier: no JavaScript for this class of job, the server stays in charge, you answer with HTML you already template. Harder: behavior lives in attributes, so you read HTML to understand logic; your server must return fragments. Not for: heavy client-only interaction (drag and drop, offline, canvas).
- **Trivia, sourced.** The CHANGELOG's first entry says htmx was "originally named kutty" (0.0.1, 2020). The README calls it the successor to intercooler.js. Every official page ends with a haiku, "javascript fatigue: longing for a hypertext already in hand".

### B2. Requests and what they send
- **Known ground.** GET query string and POST body (A7), the Network Payload tab (A8).
- **By hand.** Predict the request for each of the attribute sets in the lab, then check Network.
- **Name it.** Verbs: `hx-get`, `hx-post`, `hx-put`, `hx-patch`, `hx-delete`. Parameters (docs): an element sends its own value if it has one; a form sends all its inputs; a **non-GET** request also sends the enclosing form's inputs; `hx-include` adds other elements (CSS selector); `hx-vals` adds JSON pairs; `hx-params` filters. Default triggers: `input`, `textarea`, `select` fire on `change`; `form` on `submit`; everything else on `click`.
- **Open the box (run).** S2: typing alone sends nothing, blur sends `q=abc`; form submit sends a POST body `a=1`; a div click sends a GET. S6: `hx-include` adds `extra=E1`; `hx-vals='{"k":"v"}'` adds `k=v`; a POST button inside a form sends `f1=F1` in the body; **a GET button inside the same form does not**. S20: an input **without `name` sends nothing**.
- **Request headers (docs, S1, S19).** `HX-Request: true`; `HX-Target` and `HX-Trigger` carry the element `id` and are **absent when the element has no id**; also `HX-Trigger-Name`, `HX-Current-URL`, `HX-Boosted`, `HX-Prompt`, `HX-History-Restore-Request`.
- **DELETE (docs and changelog 2.0.0).** DELETE sends parameters in the URL, not a body (`htmx.config.methodsThatUseUrlParams` defaults to `["get","delete"]`). Not run.
- **Verdict.** Easier: forms you already know now work without reload. Trap: a field with no `name`.

### B3. Targets and swaps
- **Known ground.** CSS selectors (A4); `innerHTML` versus text (A5).
- **By hand.** Do the same eight updates with `innerHTML`, `outerHTML`, `insertAdjacentHTML` in the Console, then with `hx-swap`.
- **Name it.** Default target = the element itself; default swap = `innerHTML`. Values: `innerHTML`, `outerHTML`, `beforebegin`, `afterbegin`, `beforeend`, `afterend`, `delete`, `none`. Extended selectors in `hx-target`: `this`, `closest <selector>`, `next`, `previous`, `find`. Modifiers: `swap:`, `settle:`, `ignoreTitle:`, `scroll:`, `show:` (named only).
- **Open the box (run).** S3: all eight produce the documented HTML. S17: `hx-target="closest tr"` with `hx-swap="outerHTML"` replaces exactly one row, and a `<tr>` as the main response works. Transient detail: new content carries the class `htmx-added` until the settle step (about 20 ms).
- **Verdict.** This is the whole Board row action. Trap: forgetting that `outerHTML` removes the element, so its own `hx-*` attributes must be in the new HTML (see B6).

### B4. Triggers
- **Known ground.** Events (A5); typing in a text box.
- **By hand.** A `keyup` listener that fetches on every key. Count the requests. Then fix it by hand with a timer, then with `delay`.
- **Name it.** Modifiers (docs): `changed`, `once`, `delay:<t>` (the timer restarts on each event), `throttle:<t>`, `from:<selector>`. Special events: `load`, `revealed`, `intersect`. Several triggers separated by commas. The author's own example: `hx-trigger="input changed delay:500ms, keyup[key=='Enter'], load"`.
- **Open the box (run).** S4: `keyup changed delay:300ms` and three quick keys send **one** request with the full text; a key that does not change the value sends none; without `delay`, three keys send three.
- **Trigger filters** (`click[ctrlKey]`, `keyup[key=='Enter']`) are JavaScript expressions that htmx evaluates. **Observed (S18):** with a strict CSP, or with `allowEval:false`, the filter is silently **ignored and the request fires on every matching event** (a request after pressing `a`). Prefer a `<form>` (Enter submits it) over a filter.
- **Verdict.** Trap: `keyup` without `changed delay` floods the server.

### B5. The server side
- **Known ground.** A6 routes and templates; A7 query strings.
- **By hand.** A FastAPI route that returns a full page for a normal visit and a fragment when the header `HX-Request` is `true`.
- **Name it.** `hx-push-url="true"` writes the request URL to the address bar. **Rule from the docs:** if you push a URL you must be able to open it and get a **full page**. Docs on caching: if one URL returns a full page or a fragment depending on `HX-Request`, send `Vary: HX-Request`. Docs on history: set `htmx.config.historyRestoreAsHxRequest` to `false` so a history-restore request is not treated as a fragment request.
- **Open the box (run).** S16: the same URL gives `fragment` to htmx and a full page to a normal visit. S7: `hx-push-url` changes the address bar to `/list?status=active` and the page is not reloaded (a JavaScript marker survives).
- **Verdict.** Easier than a JSON API plus client rendering. Trap: pushing a URL whose route only returns a fragment, then pressing reload. (FastHX removes the branching code at F2.)

### B6. Feedback and polling
- **Known ground.** CSS classes (A4).
- **By hand.** A `setInterval` that fetches a number every few seconds.
- **Name it.** While a request runs htmx puts the class `htmx-request` on the element (or on the one named by `hx-indicator`), and `.htmx-indicator` elements fade in. `hx-disabled-elt` disables elements for the duration. Polling: `hx-trigger="every 2s"`; a **204** is not an error and does not swap; HTTP **286** stops polling.
- **Open the box (run).** S8: indicator opacity `0` before, `1` during (button disabled, `htmx-request` present), `0` after. S5: `every 500ms` polls; each poll sends the last known version via `hx-include`; **a 204 leaves the very same DOM element in place**; when the data changes the strip is replaced and a hidden input is updated out of band; polling continues with the new version and gets 204 again. 286: exactly three requests, then none.
- **Board pattern (DoD 2).** The poll sends the last `last_change_at`; the server answers 204 if equal.
- **Verdict.** Trap: with `hx-swap="outerHTML"`, the replacement HTML must repeat `hx-get` and `hx-trigger`, or polling dies after the first swap.

### B7. Updating several places
- **Known ground.** IDs; `innerHTML`.
- **By hand.** Update a table row, a counter and a message with three separate `getElementById` lines after one `fetch`.
- **Name it.** **OOB:** an element in the response with `hx-swap-oob="true"` replaces the element with the same `id`. Values: `true` (same as `outerHTML`), any swap style, or `style:selector`. With a non-`outerHTML` style the wrapper tag is stripped. Table rows, cells and `li` must be wrapped in `<template>`. `hx-swap-oob` is not inherited. `HX-Trigger` response header: an event name, several names, or JSON (`{"showToast":{"level":"success","message":"Saved"}}` puts each key on `event.detail`); `HX-Trigger-After-Swap` and `-After-Settle` exist; **response headers are not processed on 3xx responses**.
- **Open the box (run).** S9: one response updated the main target, the strip, appended to a toast container (the container survived), and replaced a table row. **A `<tr>` sent out of band without `<template>` was ignored** (row 3 stayed "old"). S10: `HX-Trigger: refreshList` made an element listening with `refreshList from:body` refetch; a JSON `HX-Trigger` reached an external handler through `event.detail`.
- **Verdict.** This is the Board's reply to Approve (DoD 6). Trap: the missing `<template>`.

### B8. Errors in htmx 2
- **Known ground.** HTTP status codes (A8).
- **By hand.** A `fetch` that checks `res.ok` and shows a message.
- **Name it.** Docs default `responseHandling`: 204 no swap and not an error; `[23]..` swapped; `[45]..` not swapped and an error; anything else not swapped. Events: `htmx:responseError` (HTTP error; `event.detail.xhr.status`), `htmx:sendError` (network), `htmx:beforeSwap` (set `shouldSwap`, `isError`, `target`). Configure with a `<meta name="htmx-config">` tag or code. The docs' own 422 example uses `beforeSwap`.
- **Open the box (run).** S11: 404, 409, 500 are not swapped and fire `htmx:responseError` with the status; 204 neither swaps nor errors; a `beforeSwap` handler makes 422 swap; a dropped connection fires `htmx:sendError`; **a meta `responseHandling` makes 409 swap with no JavaScript while 404 still does not**.
- **Board use (DoD 7).** 401 -> "reload to sign in again"; 403, 404, 409, 422 -> one sentence each; the 409 message comes from the server's fragment (swap it via config) and the others from a small handler.
- **Verdict.** Trap: expecting a validation error fragment to appear without opting in.

### B9. htmx 4, security, vendoring
**htmx 4 differences (official four.htmx.org; run where marked):**
| Topic | htmx 2.0.11 | htmx 4.x |
| --- | --- | --- |
| Transport | XMLHttpRequest | `fetch()` (cannot be reverted) |
| Attribute inheritance | implicit (**run**, S13) | explicit: `hx-target:inherited` (**run**); revert with `htmx.config.implicitInheritance = true` |
| Error responses | 4xx and 5xx not swapped (**run**, S11, S14) | all swapped except 204 and 304 (**run**, S14); revert with `htmx.config.noSwap`; `hx-status` per code |
| Error event | `htmx:responseError` | `htmx:response:error` (**run**, S14); event names follow `htmx:phase:action` |
| OOB order | OOB before main | main first, then OOB and `<hx-partial>` (docs, not run) |
| `hx-delete` | sends the enclosing form's fields in 2.x per docs | does not (docs, not run) |
| Request headers (**observed**, S14) | `HX-Request`, `HX-Target` = id, `HX-Trigger` = id | `HX-Request`, `HX-Request-Type: partial`, `HX-Target: div#out`, `HX-Source: button#b404`; **server code that reads `HX-Target` or `HX-Trigger` changes** |
| Support | continues indefinitely (official) | `next` on npm; your stack decision and a post say it stays `next` until early 2027 |
Also: `htmx-2-compat` extension restores 2.x defaults; `npx htmx.org@4 upgrade-check` scans a project. Secondary only (post, not run): `hx-disable` changed meaning, indicator styles use constructable stylesheets so no nonce is needed.
**Why the course pins 2.0.11:** syllabus rule; the Board's 204 polling and error handling depend on the 2.x defaults.

**Content-Security-Policy (run, S12):** with `default-src 'self'` a plain `hx-get` works. **Two things break:** (1) htmx injects its indicator CSS as an inline style; under the policy the browser refuses it (console: "Applying inline style violates ...") and `.htmx-indicator` is **visible at rest** (opacity 1). Fix: `{"includeIndicatorStyles":false}` in the meta config plus your own external CSS (verified: opacity 0 at rest). (2) Features that use `eval` do not work: `hx-on:click` did nothing, and trigger filters are ignored (fail open). Docs list the eval features: event filters, `hx-on:`, `hx-vals` and `hx-headers` with the `js:` prefix; `allowEval:false` disables them.
**Docs security rules to teach:** escape all user content (this is A6's autoescape rule); `hx-disable` around raw HTML; `selfRequestsOnly` defaults to true; CSRF token via `hx-headers` on `<body>` (the docs show the pattern; the Board's version is taught in G6).
**Vendoring:** download the file, verify the hash against the official docs, commit it, serve it yourself. The docs themselves suggest considering not using CDNs in production. Command (verified): `openssl dgst -sha384 -binary htmx.min.js | openssl base64 -A`. Source choice is ruling R3.

### B10. Review, labs, gate, ticket
See D6.

---

## D4b. The integration playground (added at your request)

**Purpose.** Show, with working code, how a backend and a page talk to each other: **FastAPI + Jinja2 + htmx + plain CSS** (no Tailwind). One small app, five small examples. Files: `integration_playground/app/`. Readable walkthrough: `01_INTEGRATION_PLAYGROUND.md` (generated from the tested files, so it cannot drift from what ran).

| Example | Shows | Used in | Layers it exercises |
| --- | --- | --- | --- |
| 1. A random endpoint (`GET /dice`) | The smallest loop: a route returns a **fragment**; the page puts it in; a loading text driven by plain CSS | B1 (the by-hand fetch lab runs against this route), B6 | request, route, template, htmx classes, CSS |
| 2. Live search (`GET /entries`) | **One URL, two answers** (`HX-Request`); debounce; `hx-push-url`; an out-of-band count; the form still works without JavaScript | B4, B5 | query parameters, templates, full page versus fragment |
| 3. Add an entry (`POST /entries`) | `Form` fields; validation with **422**; re-targeting an error reply by config; three out-of-band updates; a CSS fade-in from htmx's own class | B7, B8 | form body, status codes, config |
| 4. Approve a row (`POST /entries/{id}/approve`) | A row action (`closest tr`); the **`HX-Trigger`** response header; a stale-page **409** | B3, B7, B8 | response headers, events, errors |
| 5. A polling strip (`GET /summary`) | `every 2s`; the page sends the version it knows; **204** when unchanged | B6 | server state, 204, a hidden input updated out of band |

**Design decisions (each checked)**
- **Plain CSS only**, one external file. htmx's own indicator style is turned off (`includeIndicatorStyles:false`) and `style.css` supplies it, so the page also works under a strict CSP (run, P6: no console errors).
- **External JavaScript only**, one 10-line file (the toast). No inline script, no inline style, no `onclick` (a script check enforces it).
- **FastAPI patterns come from FastAPI's own docs** (fetched today): `Annotated[str, Form()]` for form fields, `TemplateResponse(request, name, context, status_code, headers)`, `app.mount("/static", StaticFiles(directory=...))`, `Response(status_code=204)`. **`Form` needs the `python-multipart` package** (the docs say `uv add python-multipart`). That is a **new dependency** on top of the A6 `pyproject.toml`.
- **`data.py` is in memory** (one server process). A real app uses a database. Same six entries as Module A.
- **No new concepts without a home:** every example reuses a topic of B0 to B9. Examples replace the generic examples I had planned, so they add no minutes except B5's 5.

**Evidence (`evidence/verify_playground.py`, `run_log_playground.txt`):** 42 of 42 checks pass in headless Chromium with the real, hash-verified htmx 2.0.11 file. They cover the static files, all five examples (methods, headers, bodies, status codes, DOM results), the reload of a pushed URL, the no-JavaScript form submit, a run under `default-src 'self'`, compilation of the Python files, and that every template named in a route exists. **Real FastAPI was not run** (R2): the routes ran against a stand-in I wrote that models what FastAPI's docs say. The walkthrough tells you to run it for real and report any difference.

**Backend rules these examples teach (the checklist)**
1. An htmx endpoint returns an **HTML fragment**, not JSON.
2. A URL you push with `hx-push-url` must return a **full page** for a normal visit (branch on `HX-Request`).
3. Status codes carry meaning: 204 nothing to change, 409 conflict, 422 invalid input.
4. Steer the UI with response headers (`HX-Trigger`) or the page's `responseHandling` settings (where an error shows).
5. For no content use `Response(status_code=204)`. FastAPI's own repository discussion #10655 records the trap: `JSONResponse("", status_code=204)` fails with "Too much data for declared Content-Length".
6. Let Jinja autoescape; never mark user text `|safe` (A6).
7. FastAPI's automatic validation error is **JSON** (docs, "Handling Errors"). If 422 is allowed to swap, a required `Form()` field that is missing would put JSON text in the page. Validate in your own code for HTML endpoints, or give the field a default.
8. Read only `HX-Request` on the server; `HX-Target` and `HX-Trigger` change in htmx 4 (S14).

**What you run yourself (turns docs into evidence).** Real FastAPI is not installed where I work. The route code ran only against a stand-in I wrote. For real evidence, the lesson phase will add `tests/test_b_integration.py` (pytest with FastAPI's `TestClient`) asserting each contract: content types, status codes, `HX-Trigger`, the empty 204, and the JSON 422 trap. You run `uv run pytest` and paste the result.

**New facts found while building it**
1. **A re-targeted reply keeps the element's own swap style.** With `responseHandling` `target` alone, the button's `outerHTML` swap replaced the message paragraph with raw text and the paragraph vanished. `swapOverride: "innerHTML"` fixes it. (Also run in the main harness, S21.)
2. The request's parameter order depends on which control fired it (typing box: `q` first; select: `status` first).
3. htmx writes a space as `%20` in a POST body. `fetch` with `URLSearchParams` writes `+`. FastAPI reads both.
4. Out-of-band elements placed after a `<tr>` in the main reply worked in 2.0.11 (the docs still say an out-of-band table **row** needs `<template>`).
5. Pages left open keep polling: close old tabs when testing.

---

## D5. Code bank and evidence

Harness: `evidence/verify_htmx_B.py`; log: `evidence/run_log_B.txt`. Run on 2026-11-22: **62 of 62 checks pass, plus 12 recorded observations** (S1 to S24), in headless Chromium (Playwright 1.63, build 1243) against a standard-library server, with the real, hash-verified `htmx 2.0.11` and `htmx 4.0.1` files. One check failed on my first run because I read the page before htmx's `htmx-added` class settled (a test-timing mistake, now fixed).

**Provenance note.** The integration playground and its walkthrough were produced earlier in this session, before my current working notes begin, so I did not watch them being made. I read all of it, re-ran both harnesses myself, found and fixed one bug (above), and renamed one harness block (S21 to S23) to make room for my own S21, S22 and S24.

| Scenario | Claims | Status |
| --- | --- | --- |
| S1 | `hx-get` basics; `HX-Request`, `HX-Target`, `HX-Trigger`, `HX-Current-URL`; default swap; normal load has no `HX-Request` | BROWSER-RUN |
| S2, S6, S19, S20 | Default triggers; parameters; `hx-include`, `hx-vals`; GET vs POST form inclusion; no id, no name | BROWSER-RUN |
| S3, S17 | Eight swap values; `closest tr`; row fragments | BROWSER-RUN |
| S4, S18 | Debounce, `changed`; filters under CSP and `allowEval:false` | BROWSER-RUN |
| S5 | `every`, `hx-include` of last version, 204, 286 | BROWSER-RUN |
| S7, S16 | `hx-push-url`; one URL, two answers | BROWSER-RUN |
| S8 | Indicator and `hx-disabled-elt` | BROWSER-RUN |
| S9, S10 | OOB, `<template>`, `HX-Trigger` | BROWSER-RUN |
| S11 | Errors, 422, `htmx:sendError`, meta `responseHandling` | BROWSER-RUN |
| S21, S22 | Approve-a-row reply (a `<tr>` plus an out-of-band counter plus a toast event); a 409 that the server re-targets with `HX-Retarget` and `HX-Reswap` | BROWSER-RUN |
| S23 | A re-targeted reply keeps the button's swap style; `swapOverride` fixes it (called S21 before I added two scenarios) | BROWSER-RUN |
| S24 | One combined settings tag under a strict CSP: indicator style off, 409 and 422 swap, 404 does not | BROWSER-RUN |
| S12 | CSP: indicator style, eval features | BROWSER-RUN |
| S13, S14 | htmx 2 versus 4: inheritance, error swap, events, headers | BROWSER-RUN (4.0.1) |
| S15 | By hand versus htmx | BROWSER-RUN |
| FastAPI route code that branches on `HX-Request` | not yet written | will be run against my stand-in; real FastAPI stays unrun (R2) |

The integration playground has its own harness (D4b): **42 of 42**, re-run by me today after I fixed a bug in its demo route (an unknown id made `/simulate/approve/{id}` crash with a server error; it now answers 404, and there is a check for it).

Docs-only (not run): DELETE parameters, OOB order in 4.x, `hx-delete` in 4.x, `Vary: HX-Request`, `historyRestoreAsHxRequest`, `hx-boost`.

---

## D6. Labs, exercises, gate

**By-hand labs (inside the block minutes):** B1 fetch lab; B4 key-flood lab; B6 `setInterval` lab; B7 three-`getElementById` lab; B8 `res.ok` lab.

**Find-the-bug labs (L5), each reproduced above**
| # | Snippet has | Symptom | Fix |
| --- | --- | --- | --- |
| 1 | A polling strip whose reply HTML has no `hx-get`/`hx-trigger` (with `outerHTML`) | Polls once, then stops | Repeat the attributes in the fragment |
| 2 | OOB `<tr>` without `<template>` | Row never updates | Wrap in `<template>` |
| 3 | `<input hx-get="/x">` with no `name` | Server gets no value | Add `name` |
| 4 | A 422 fragment expected on screen | Nothing appears | `beforeSwap` or meta `responseHandling` |
| 5 | `hx-push-url` to a route that only returns a fragment | Reload shows a bare fragment | Branch on `HX-Request` and return a full page otherwise |
| 6 | `hx-trigger="keyup"` with no `changed delay` | A request per key | `keyup changed delay:300ms` |
| 7 | `keyup[key=='Enter']` under a strict CSP | Requests on every key | Use a form |

**Exercises (answers at lesson time):** EB1 predict the request for 3 attribute sets; EB2 predict the DOM after each of 4 swaps; EB3 write a debounced search; EB4 write a polling strip with 204; EB5 write an OOB response for a row, a counter and a toast; EB6 write a `beforeSwap` handler for 422; EB7 write the meta config that swaps 409; EB8 list which of 204, 301, 404, 409, 422, 500 swap in htmx 2 and in 4.x.

**Playground exercises (run against the playground):** EB9 add an Invalidate button that follows the Approve pattern (route, template, `HX-Trigger`, 409 on a stale click); EB10 predict, then check in Network, what the strip's poll sends and receives after you add an entry; EB11 delete `swapOverride` from the 409 setting and explain what happens to `#message`.

**Mastery gate (answer aloud, no notes):** the four things htmx adds; request prediction x2; swap prediction x2; why a 204 poll is cheap; one OOB response; which statuses swap in 2.x and in 4.x; what a strict CSP breaks; one find-the-bug. Pass = all; a miss maps back to its block.

**Board ticket (B10):** on your A8 app, add a debounced status-and-text search that returns row fragments, and a polling strip that does nothing on 204. G1 (the next hour) reuses both against the mock API.

---

## D7. Error catalog (what you see, why, fix)

| # | You see | Why | Fix | Run |
| --- | --- | --- | --- | --- |
| P1 | Typing sends nothing | Input trigger is `change` (on blur) | Add `hx-trigger="keyup changed delay:300ms"` | S2 |
| P2 | Server gets an empty value | No `name` | Add `name` | S20 |
| P3 | A GET button ignores the form fields | GET does not include the enclosing form | `hx-include` or use POST | S6 |
| P4 | Response vanishes with 404 or 409 | htmx 2 does not swap 4xx and 5xx | `htmx:responseError`, or config | S11 |
| P5 | Polling stops | `outerHTML` reply lacks the trigger attributes | Repeat them | S5 |
| P6 | OOB table row ignored | No `<template>` | Wrap it | S9 |
| P7 | Indicator always visible under CSP | Injected style blocked | `includeIndicatorStyles:false` plus own CSS | S12 |
| P8 | `hx-on:` does nothing; filters fire on every key | `eval` blocked | Use form submit, or events from your own file | S12, S18 |
| P9 | Page works after click, breaks on reload | Pushed URL returns only a fragment | Full page when no `HX-Request` | S16 |
| P10 | Row action replaces the wrong thing | Wrong `hx-target` | `closest tr` | S17 |
| P11 | Server code breaks after moving to htmx 4 | `HX-Target`/`HX-Trigger` changed | Read `HX-Source`/`HX-Target` selector form | S14 |
| P12 | An error message paragraph disappears after a 409 | A re-targeted reply keeps the button's own swap style (`outerHTML` replaced the target) | Add `swapOverride:"innerHTML"` to that `responseHandling` entry | S21, P4 |
| P13 | A second 422 message piles up under the first | The form's `beforeend` swap applied to the re-targeted error element | Same fix | P3 |
| P14 | Form field arrives with `%20` and `fetch` code expects `+` | htmx encodes a space as `%20` in a POST body | Let the framework decode (FastAPI does) | P3 |

---

## D8. Usage notes (sourced only)
- The author's Active Search example is the model for the Board's search (htmx.org/examples/active-search).
- The docs' progressive-enhancement section says an htmx-only search does not work without JavaScript, and shows wrapping it in a form. It also says the `HX-Request` header lets the server tell the two apart.
- The docs say a form submitted through htmx no longer needs the Post/Redirect/Get pattern; you can return the new fragment directly.
- No company claims are made. None are needed.

---

## D9. Lesson script (the order I will write it in)

| Block | Script |
| --- | --- |
| B0 | The stack map, text diagram; predict where each term lives; redraw |
| B1 | Predict what a click on a link does; by-hand fetch lab; the same with htmx; Network side by side; verdict box |
| B2 | Table of attributes; three predictions; run; the no-name and no-id traps |
| B3 | Eight swaps: predict on paper, run, compare; row action with `closest tr` |
| B4 | Key-flood lab; `delay` and `changed`; the debounced search; filter warning |
| B5 | Run the playground; trace Example 2 end to end in Network and in `main.py`; the manual branch route; push-url; the reload test |
| B6 | `setInterval` lab; indicator; polling with 204; 286 |
| B7 | Three-line lab; OOB response; `<template>`; `HX-Trigger` toast with an external script |
| B8 | `res.ok` lab; the status table; `beforeSwap`; meta config |
| B9 | Same page under 2.0.11 and 4.0.1; CSP experiment; hash check |
| B10 | Seven find-the-bug labs; gate; ticket |

Code in steps of about 15 lines; every step after a prediction; JavaScript only in external files (CSP rule from A5); examples use the Board's entries so they carry forward.

---

## 10. Findings carried forward
1. **Alpine (C):** the same `eval` question applies to Alpine's default build. A separate CSP build package exists (`@alpinejs/csp`). Verify in C.
2. **Tailwind and daisyUI (D, E):** the Board will set `includeIndicatorStyles:false` in a meta tag and define `.htmx-indicator` in its own stylesheet.
3. **FastHX (F2):** it replaces the manual `HX-Request` branch of B5. The `Vary: HX-Request` and history guidance still apply.
4. **Server code and htmx 4:** `HX-Target` and `HX-Trigger` differ. Do not rely on them in code you want to port.
5. **Changelog gap:** the maintainers' CHANGELOG lacks 2.0.11. Recheck on build day.
6. **htmx 2.x docs now mention `<hx-partial>`** (a 4.x idea). It is not taught in B.
7. **`python-multipart` is a new dependency** for `Form` (FastAPI docs). Needs your approval route; until then the A7 pattern (`await request.body()` plus `parse_qs`) works without it.
8. **Re-targeting plus `swapOverride`** (D4b) belongs in the Board's DoD 7 error handling.
9. The playground's structure (routes, fragments, one stylesheet, one tiny script) is the shape G1 will reuse against the mock API.

## 11. Open items
- **R3 (still open):** where the vendored file may come from (GitHub release, npm, jsDelivr, or an Artifactory mirror). I used the official GitHub tag for testing, hash-verified; I installed nothing and used no package manager. The lesson tells you to verify the hash and confirm the source with your platform team.
- **R2 (still open):** real FastAPI is still not installed here; server routes will be checked against my stand-in only.
- **`python-multipart` approval:** see finding 7.
- **Module A timings:** still unknown to me; B has the same time risk (the by-hand labs).
