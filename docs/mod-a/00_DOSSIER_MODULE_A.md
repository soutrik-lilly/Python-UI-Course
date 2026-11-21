# Module A Dossier: Web fundamentals
Produced by Agent 1 (Curator). Date: 2026-11-21. Status: DRAFT 1. Not yet audited. No score is given.
Inputs: `UI_MASTERY_SYLLABUS_v3_LKIF_3DAY.md`, `LKIF_DASHBOARD_STACK_DECISION.md`, `LKIF_DASHBOARD_MINIMUM_APIS.md`, AIA `agent/pyproject.toml`, LKIF `pyproject.toml`, and the evidence in `evidence/`.

---

## D1. Scope brief

**Syllabus lines, quoted exactly**
- Table row A: "Web fundamentals (0) | 2.5 | keep; start with a 20-minute skip test; add DevTools (Elements and Network) | the long form"
- Day 1 (7.5 h): "A (2.5) + B (4) + the mock API and a first list page (1)". Done when: "a FastAPI mock returns `me`, `pillars`, `entries`; a page filters and pages the list with no reload; polling works".
- Cut: "the long form" (so no deep HTML/CSS/JS; that is Track 2).

**What "keep" means:** the six objectives of v2 Module 0: nested HTML and block/inline; the DOM; selectors, specificity and the cascade; the box model and `border-box`; events; DevTools.

**Rulings in force**
| Ruling | Decision | Effect on A |
| --- | --- | --- |
| R1 | Yes (you said "yes") | Two segments added inside the 2.5 h: forms and query strings (15 min); Jinja2 minimum with project setup (20 min) |
| R2 | No sandbox installs (not overruled) | FastAPI code is `DESK-CHECKED`; browser and Jinja2 code is executed |
| R3 | Still open | Not needed in A (no vendored assets yet). Needed at B |
| R4 | Resolved: both LKIF documents read | Facts used below; theme tokens go to E |
| Day schedule binding (F1) | Default stands | A = 2.5 h = 150 min |
| Environment | "pyproject and uv as used in AIA" | Appendix 1 |

**DoD items A prepares (it serves none directly):** DoD 3 (state in the URL: query strings), DoD 5 and 6 (DOM, events), DoD 12 (contrast: a finding is carried forward in section 10).

**Exit criteria for the module** (all must be true; the lesson ends with a checklist):
1. Write valid, nested HTML by hand with semantic tags; say which elements are block and which inline.
2. Explain, in your own words, the path from URL to pixels and where FastAPI sits in it.
3. Predict which of two CSS rules wins and say why; state the tie-break.
4. Predict the rendered width of a box under `content-box` and `border-box`.
5. Read a 10-line script; explain `addEventListener`, `event.target`, `preventDefault`, and why `innerHTML` with user text is unsafe.
6. Use DevTools: Elements, Styles/Computed, Console, Network (Headers, Payload, Response, Timing, Preserve log).
7. Explain GET versus POST, and read a query string.
8. Read and write a Jinja2 template (variables, `for/else`, `if`, filters, `extends/block`, macro, `include`) and state when autoescape applies.
9. Create the course project with `uv` and run one FastAPI route that renders a template.

---

## D2. Topic tree and time budget (150 min)

| Block | Min | Topic | Theory : practice | Verbosity | Ends with |
| --- | --- | --- | --- | --- | --- |
| A1 | 20 | Skip test (14 questions) | 0 : 100 | Low | Score and a block-by-block skip/study table (D6) |
| A2 | 10 | The journey from URL to pixels; where FastAPI sits | 70 : 30 | Medium-high | Draw the 6 steps from memory |
| A3 | 20 | HTML: tags, attributes, tree, block/inline, semantic tags, the forgiving parser | 40 : 60 | Medium-high on the tree, low on tag lists | Break-it: repair of bad HTML |
| A4 | 25 | CSS: selectors, specificity and cascade, box model, `border-box`, `display` | 40 : 60 | Medium-high on specificity and box model | Predict-then-verify widths and winners |
| A5 | 20 | DOM and reading JS: queries, `textContent` vs `innerHTML`, events | 40 : 60 | Medium | Click-handler lab, XSS break-it |
| A6 | 20 | From data to HTML: `uv` project, FastAPI route, Jinja2 minimum, autoescape | 30 : 70 | Medium | A running page from a Python list |
| A7 | 15 | Forms and query strings: GET vs POST | 40 : 60 | Medium | Filter form and reason form against your app |
| A8 | 20 | DevTools: Elements, Styles, Console, Network | 20 : 80 | Medium | Find requests, headers, payloads, a 404 and a 422 |
| | **150** | | | | |

Order rationale: A2 gives the map. A3 to A5 build the three layers of a page (structure, style, behavior). DevTools Elements, Styles and Console are used from A3 on, taught in 3-minute doses inside each block, so the labs are inspectable. A6 closes the loop from A2 by making your own server produce the page. A7 needs that server. A8 comes last so Network is practiced on your own app's requests.

Skip rule: a block can be skipped only if every question mapped to it is right **and** you can say the "why" aloud. A6 is never skipped (project setup is needed for B). Time freed goes to the Day 1 mock API block.

---

## D3. Version and source ledger

| Item | Value | Source and quality | Status |
| --- | --- | --- | --- |
| Python | 3.12 (`.python-version`); `requires-python >=3.11,<3.13` | AIA `agent/.python-version`, AIA and LKIF `pyproject.toml` | Primary (your repos) |
| FastAPI | `>=0.136.1,<0.137` | LKIF `pyproject.toml`. AIA: `>=0.116.1,<0.137`, with a comment that 0.139 broke OpenAPI generation | Primary. **My probe today resolved 0.165.0, outside your pin. The pin governs.** |
| Starlette | `>=1.3.1,<1.5` | LKIF `pyproject.toml` | Primary |
| Jinja2 | Not in LKIF's dependencies, so it is **new** for the dashboard. 3.1.6 is installed in my sandbox and used for the evidence | Sandbox; resolve the real pin with `uv lock` | Provisional; pin on project creation |
| `TemplateResponse(request, name, context)` | Request first; `Jinja2Templates(directory=...)` builds its environment with `select_autoescape()` | FastAPI reference "Templating" (current docs) | Signature confirmed on current docs. Confirm against Starlette 1.3.x source once an install is allowed |
| Browser used for evidence | Chromium build 1243 via Playwright 1.63 (headless) | Sandbox | Your Chrome may differ; the checked behaviors are standard |
| Chrome DevTools Network panel | Request tabs: Headers, Payload, Preview, Response, Initiator, Timing, Cookies; "Preserve log" checkbox; "Edit and resend as fetch" | developer.chrome.com Network reference | Primary |
| Form submission | GET appends name/value pairs to the URL with an empty body; POST sends them in the body; form-urlencoded is the default | MDN "Sending form data" | Primary; canonical MDN URL to be re-checked by the Auditor (MDN moves Learn pages) |
| Specificity, `box-sizing` | Weights 1000/100/10/1; default `content-box` | MDN pages fetched earlier in this session; behavior **re-verified in Chromium today** (log: `run_log_A.txt`) | Behavior verified; Auditor re-fetches MDN |
| History facts | See D4 A2 | CERN, W3C (primary); Wikipedia and freeCodeCamp (secondary, marked) | Mixed |

---

## D4. Concept inventory (what the lesson must teach)

Format per concept: definition, why it exists, backend analogy, second analogy, keynote. Trivia only if sourced.

### A2. The journey from URL to pixels
- **Definition.** You type a URL. The browser sends an HTTP request. The server answers with a response whose body is text. When that text is HTML, the browser **parses** it into a tree (the **DOM**), applies style rules, lays out boxes, and paints pixels. Scripts can change the tree afterwards.
- **Why.** One universal, plain-text format lets any server talk to any browser.
- **Backend analogy.** The server half is what you write daily: `return HTMLResponse(...)` or a template response. The browser is an HTTP client that also renders.
- **Second analogy.** Blueprint (HTML) -> built structure (DOM) -> paint and furnishings (CSS) -> a person moving a wall later (JS).
- **Keynote.** Everything on screen started as text from a server, or was changed afterwards by a script. This is the whole reason HTMX works (forward link to B: it asks for a fragment and puts it into the tree).
- **Sourced trivia.** CERN: Berners-Lee wrote the first proposal in March 1989; his boss's note on it was "Vague, but exciting" (CERN public archive). By Christmas 1990 he had defined HTML, HTTP and the URL and written the first browser and server (CERN). The first page address was `http://info.cern.ch/hypertext/WWW/TheProject.html` (CERN). W3C: HTML "was conceived as a very simple solution, matched with a very simple network protocol HTTP."

### A3. HTML
- **Definitions.** *Element* = a start tag, content, an end tag. *Tag* = the angle-bracket marker. *Attribute* = `name="value"` inside the start tag; *boolean attribute* = presence means true. *Void element* = no content, no end tag (`img`, `input`, `br`). *Block* vs *inline* default layout. *Semantic element* = a tag that says what the content is.
- **Why.** Plain text so any program can read it. SGML lineage, sourced: W3C says some CERN people used SGML and Berners-Lee wanted something simpler; Wikipedia (secondary) says the first 18 elements were strongly influenced by SGMLguid, CERN's in-house SGML-based format; freeCodeCamp (secondary) says tags in pairs and angle brackets came from SGML.
- **Backend analogy.** HTML is a serialized tree, like a nested dict or JSON. A tag is the type, attributes are fields on one instance.
- **Second analogy.** Block elements stack like paragraphs on a page; inline elements flow like words inside a sentence. (A teaching picture, not a history claim.)
- **Nesting is a tree rule.** A child must close before its parent. Overlapping tags cannot be a tree; the browser repairs them silently. Reproduced: `<p><strong>text</p></strong>` becomes `<p><strong>text</strong></p>`; `<p>one<p>two` becomes two sibling paragraphs.
- **Semantic tags to teach:** `header`, `nav`, `main` (one per page), `article`, `section`, `aside`, `footer`; plus `table/thead/tbody/tr/th/td`, `form/input/button/label`, `ul/li`. **Test for `article`:** if lifted out alone, does it still make sense? (A chat message, a news story, a table row card: yes.)
- **Why semantic tags matter: only what is sourced.** MDN's accessibility page covers semantic HTML for assistive technology. The lesson quotes it at lesson time (**to source: how screen readers announce landmarks**). Dropped from the old Module 0, because I could not source them: "Google weights `article` differently", "AI agents rely on the accessibility tree", and the typesetter `<italic>` story. A teammate-readability point may stay, labelled opinion.
- **Keynote.** Choose the specific tag over `div` when one fits; the browser will not warn you either way.

### A4. CSS
- **Definitions.** *Rule* = selector + declarations. *Selector* picks nodes. *Declaration* = property: value. *Specificity* = a score for how targeted a selector is. *Cascade* = how conflicting rules are resolved. *Box model* = every element is a box: content, padding, border, margin. *`box-sizing`* = whether `width` means the content box or the border box.
- **Selectors to teach:** element, class, ID, descendant, attribute (`[data-role="user"]`), pseudo-class `:hover`. Combinators beyond descendant are only named.
- **Specificity (verified in Chromium):** inline style beats ID (100) beats class/attribute/pseudo-class (10) beats element (1). Highest score wins. A tie goes to the later rule. Distance in the tree does not matter. Worked cases reproduced: `#sidebar .item` (110) beats a later `.item.active` (20); `#sidebar .item.active` (120) beats an earlier `#sidebar .item` (110); a class beats `div span` whatever the nesting depth.
- **Box model (verified):** default is `content-box`: `width:160px; padding:20px; border:8px` renders 216 px; with `border-box` it renders 160 px; margin never changes the box's own width. Universal reset to teach: `*, *::before, *::after { box-sizing: border-box; }`. (Forward claim, verify in D: Tailwind sets this for you.)
- **Display.** Block fills the available width (reproduced: 500 px). Inline flows. `flex` and `grid` belong to D.
- **Backend analogy.** A selector is a `WHERE` clause over the DOM tree. (Imperfect for specificity: unlike route order in FastAPI, CSS order only breaks ties.)
- **Second analogy.** Box model = a framed picture: picture (content), mat (padding), frame (border), wall space (margin).
- **Out of scope, only named:** `!important`, `@layer`, margin collapse, `inline-block`.
- **Keynote.** Never guess at a style fight: open Styles/Computed and read which rule won.

### A5. The DOM and reading JavaScript
- **Definitions.** *DOM* = the live in-memory tree; the source text is only its starting point. *Event* = a notification the browser dispatches (click, input, submit). *Listener* = a function registered for an event.
- **Why.** Scripts and styles need one shared structure to read and change.
- **Backend analogy.** Parsing HTML to a DOM is like `json.loads` to a nested object; an event is a callback fired by something external.
- **Live versus source (reproduced).** A script inserted a second `<li>`; the DOM has two, the source file has one. DevTools Elements shows the live tree.
- **Reading level only.** `const`, arrow functions, arrays, `if`, `console.log`, `document.querySelector`, `textContent`, `addEventListener`. The course writes almost no JS; HTMX and Alpine replace it. You must be able to read it.
- **Queries (reproduced).** `querySelector` returns one element (the first); `querySelectorAll` returns a `NodeList`, which has `forEach`; `querySelector(...).forEach` does not exist.
- **`textContent` vs `innerHTML` (reproduced).** `innerHTML` with `<img src=x onerror=...>` ran the handler (XSS). `textContent` showed the same string as inert text and created no child.
- **Events (reproduced).** Two `addEventListener` calls both run, in order. Assigning `onclick` twice keeps only the second. `event.target` from a parent listener is the exact element clicked (bubbling, the basis of delegation). `preventDefault()` on `submit` stops the page navigation.
- **Content-Security-Policy link (reproduced).** Under `Content-Security-Policy: default-src 'self'`, inline `<script>` and `onclick="..."` attributes were blocked; an external `.js` file with `addEventListener` ran. This matches the LKIF decision ("no inline script"), so **every lesson example puts JS in an external file**, never inline.
- **Keynote.** Behavior lives in files, attached by listeners; the tree is live; user text goes in with `textContent`.

### A6. From data to HTML: `uv`, FastAPI, Jinja2
- **Definitions.** *Template* = HTML with holes. *Context* = the data poured into the holes. *Autoescape* = turning `<` into `&lt;` automatically. *Macro* = a reusable template function. *Include/extend* = reuse of whole files.
- **Why.** Building HTML by string concatenation is slow and unsafe; templates separate layout from data.
- **Backend analogy.** A template is an f-string with structure. A context is the dict you pass in.
- **Jinja2 to teach (all reproduced):** `{{ var }}`; `{% for %}` with `loop.index`, `loop.last`, and `{% else %}` for empty lists; `{% if %}`; filters `default`, `title`, `join`, `upper`, `length`; `{% extends %}` with `{% block %}`; `{% macro %}` imported with `{% from ... import %}`; `{% include %}`. A missing variable renders as empty text with no error.
- **Autoescape facts (reproduced in Jinja2 3.1.6).** A bare `Environment()` has autoescape **off**. `select_autoescape()` turns it on **by file extension**: `.html` is escaped; `.txt` and `.jinja` are **not**; a string template (`from_string`) is escaped by default. `|safe` switches escaping off for one value. FastAPI's `Jinja2Templates(directory=...)` builds its environment with `select_autoescape()` (FastAPI reference docs), so **name templates `*.html`**. LKIF rule: "autoescape stays on".
- **Route shape (DESK-CHECKED):** `templates.TemplateResponse(request, "entries.html", {"entries": ENTRIES})`.
- **Environment.** Appendix 1: `pyproject.toml` with `uv`, the `lilly` index, `[tool.uv] package = false`, dependency groups.
- **Keynote.** A template named `.html` is escaped; a template named `.txt` is not. Check the name before blaming Jinja.

### A7. Forms and query strings
- **Definitions.** *Query string* = the part of a URL after `?`: `name=value` pairs joined with `&`, URL-encoded. *GET* asks for a resource: no body, data in the URL. *POST* sends a body.
- **Why it matters here.** HTMX filters and DoD 3 keep state in the URL; HTMX forms are ordinary forms.
- **Reproduced.** A `method="get"` form with `q=acme logistics` and `status=inactive` loaded `?q=acme+logistics&status=inactive`; the server saw the same path. A `method="post"` form left the URL clean and sent `reason=duplicate+entry` in the body with `application/x-www-form-urlencoded`. A space encodes as `+`; `&` encodes as `%26`. The browser treats an invalid method such as `delete` as `get`; only GET and POST (and `dialog`) are real form methods (the HTML spec statement is secondary here: **Auditor to cite**).
- **Server side without extras.** GET: `request.query_params`. POST: `await request.body()` then `urllib.parse.parse_qs`, which shows what a framework does. `Form(...)` needs `python-multipart`; that is introduced in B after its dependency is checked.
- **Backend analogy.** A query string is the kwargs of a GET call.
- **Pitfalls with sources.** MDN: never put a password or other sensitive data in a GET form, because it shows in the URL; and a `file:` action does not carry the query, so run labs over `http://localhost`.
- **Keynote.** GET = data in the URL, shareable and bookmarkable. POST = data in the body.

### A8. DevTools
- **Definitions.** Elements = the live DOM. Styles/Computed = which rules applied and the box model. Console = errors and a JS prompt. Network = every request: Status, Type, and per request the tabs Headers, Payload (query string and form data), Preview, Response, Initiator, Timing, Cookies.
- **Features to use (Chrome docs):** Preserve log, Filter box, "Edit and resend as fetch".
- **Why.** Every HTMX bug in B is found in Network.
- **Backend analogy.** Network is your server log, but for the browser's side, with bodies.
- **Keynote.** When something "does nothing", open Network first: was a request sent, what status came back, what was in the body?

---

## D5. Code bank and evidence

All executed code is in `evidence/`. Run on 2026-11-21: browser and Jinja2 script **44 of 44 passed**; CSP script **2 of 2**; contrast script run once. One of my own first-run failures is worth knowing: the `onclick` check failed once because Playwright calls an expression whose value is a function; I fixed the test (trailing `; 0`) and re-ran. The claim itself was right.

| ID | Shows | Status | Evidence |
| --- | --- | --- | --- |
| C-A1 | Parser repairs bad nesting and unclosed tags | BROWSER-RUN | `run_log_A.txt` lines 1-2 |
| C-A2 | Default `display`: block vs inline; block fills width | BROWSER-RUN | lines 3-4 |
| C-A3 | Box model: 216 vs 160 px; margin does not change width; default `content-box` | BROWSER-RUN | lines 5-9 |
| C-A4 | Specificity and cascade (5 cases) | BROWSER-RUN | lines 10-14 |
| C-A5 | Events: `onclick` overwrite, two listeners, `target`, `preventDefault` | BROWSER-RUN | lines 15-18 |
| C-A6 | Live DOM differs from source | BROWSER-RUN | line 19 |
| C-A7 | `innerHTML` runs a handler; `textContent` does not | BROWSER-RUN | lines 20-21 |
| C-A8 | `querySelector` vs `querySelectorAll` | BROWSER-RUN | lines 22-24 |
| C-A9 | GET query string and POST body; URL encoding; invalid form method | BROWSER-RUN against a stdlib server | lines 25-31 |
| C-A10 | Jinja2: autoescape off by default; `select_autoescape` by extension; `|safe`; loops, `else`, extends, macro, include, filters, missing variable | RUN (Jinja2 3.1.6) | lines 33-45 |
| C-A11 | Strict CSP blocks inline script and `onclick`; external listener works | BROWSER-RUN | `run_log_A_csp.txt` |
| C-A12 | FastAPI route `TemplateResponse(request, ...)` and POST body parsing | **DESK-CHECKED** (FastAPI not installed here) | Signature from FastAPI reference |
| C-A13 | `uv` project from AIA/LKIF conventions | **DESK-CHECKED** against your two `pyproject.toml` files | Appendix 1 |

Rule for the lesson phase: the lesson's final code blocks get extracted and run; the evidence log is regenerated from them. Today's checks used equivalent snippets, not the final lesson text.

---

## D6. Skip test and exercise bank

### Skip test (20 min, 14 questions). Answers, and where to study if wrong
| # | Question | Answer | Block |
| --- | --- | --- | --- |
| 1 | A FastAPI route returns a rendered page. What does the browser receive? | An HTTP response whose body is HTML text, which it then parses | A2 |
| 2 | What is the DOM? | The live in-memory tree the browser builds from the HTML | A2 |
| 3 | `<p>one<p>two`: how many paragraphs, and is an error raised? | Two; no error, the parser repairs it | A3 |
| 4 | Which are block by default: `p`, `span`, `div`, `strong`, `a`? | `p`, `div` | A3 |
| 5 | Which tag fits a self-contained card or chat message; which the single main content? | `article`; `main` | A3 |
| 6 | `#sidebar .item {color:blue}` and a later `.item.active {color:red}` on `<span class="item active">` inside `#sidebar`: which colour? | Blue (110 beats 20) | A4 |
| 7 | `.a{color:red}` then `.a{color:blue}`, same element: which wins? | Blue; equal score, later rule wins | A4 |
| 8 | `width:200px; padding:10px; border:5px solid`: rendered width under default sizing? Under `border-box`? | 230 px; 200 px | A4 |
| 9 | Why is `el.innerHTML = userText` dangerous? What is the safe call for plain text? | Injected markup can run script or handlers (XSS); `textContent` | A5 |
| 10 | `el.onclick = f; el.onclick = g;` versus two `addEventListener('click', ...)` calls? | Only `g` runs; both run | A5 |
| 11 | What does `event.preventDefault()` do in a form's `submit` handler? | Stops the browser's navigation or reload | A5 |
| 12 | A `method="get"` form with `q=acme`, `status=inactive` posts to `/search`: URL? Where does `method="post"` data go? | `/search?q=acme&status=inactive`; the request body | A7 |
| 13 | What does `{% for r in rows %}x{% else %}none{% endfor %}` print for an empty list? | `none` | A6 |
| 14 | Which Network tab shows query-string and form data; which checkbox keeps requests across page loads? | Payload; Preserve log | A8 |

### Exercise bank (solutions go in a separate file at lesson time)
| ID | Block | Level | Task | Answer | Likely wrong answer |
| --- | --- | --- | --- | --- | --- |
| E1 | A3 | Easy | Page with `header`, `main`, `footer`; open it from disk | `<!DOCTYPE html>` plus the three landmarks | All `div`; no doctype |
| E2 | A3 | Easy | Predict body children of `<p>a<p>b<p>c` | 3 siblings | 1 nested chain |
| E3 | A3 | Medium | A table of 3 entries (status, question, votes) with `thead`/`tbody` | `th` in `thead`, `td` in `tbody` | Rows directly under `table`, no sections |
| E4 | A4 | Easy | Widths: (a) 200/10/5 content-box, (b) same border-box, (c) 300/24/1 content-box; confirm in Computed | 230, 200, 350 | Forgetting padding or border is added on both sides |
| E5 | A4 | Medium | Score `p`, `.chip`, `#row-1`, `table tr td.num`, `.a.b:hover`; test with colors | 1, 10, 100, 13, 30 | Counting tree depth |
| E6 | A4 | Hard | Make `.item.active` red without `!important` and without deleting the ID rule | `#sidebar .item.active`, or lower the first rule to `.sidebar .item` | Moving the rule later (does not help) |
| E7 | A5 | Medium | In Console set one element's `textContent`; show the `innerHTML` handler firing; fix it | `textContent` | `innerHTML` plus manual escaping |
| E8 | A5 | Medium | One listener on a `ul` logs which `li` was clicked; stop a link from navigating | `event.target`; `preventDefault()` | One listener per `li` |
| E9 | A6 | Medium | `/entries` route and template: `for/else`, a status macro; pass `<b>x</b>` and confirm it is escaped | Template named `.html` | Template named `.txt` or `.jinja` (not escaped) |
| E10 | A7 | Medium | GET filter form and POST reason form against your app; find both in Network, Payload | Query in URL; body for POST | Using `file://` |
| E11 | A8 | Hard | Trigger a 404 and a 422 (omit a required query parameter) and report code and body from Network | 404 for unknown path; 422 for missing parameter | Reading only the page, not the response |

---

## D7. Pitfalls (WRONG, ERROR, WHY, FIX; all reproduced unless noted)

| # | Wrong | What you see | Why | Fix |
| --- | --- | --- | --- | --- |
| P1 | `<p>one<p>two` | Two siblings, no error | Parsers repair, they do not reject | Close tags; check Elements |
| P2 | `<p><strong>text</p></strong>` | Repaired to valid nesting | A tree cannot overlap | Nest fully |
| P3 | `width:160px; padding:20px; border:8px` | Box is 216 px | Default `content-box` | `box-sizing: border-box` reset |
| P4 | Style fight lost to an ID rule | Wrong colour | 110 beats 20 | Read Computed; raise or lower specificity |
| P5 | `el.onclick = f; el.onclick = g` | Only `g` runs | One slot per property | `addEventListener` |
| P6 | `el.innerHTML = userText` | Handler runs | Markup is parsed | `textContent` |
| P7 | `querySelector('.m').forEach` | `forEach` is not a function | It returns one element | `querySelectorAll` |
| P8 | Template named `card.txt` or `card.jinja` | `<b>` not escaped | `select_autoescape` works by extension | Name it `.html` |
| P9 | Bare `jinja2.Environment()` | Not escaped | Default is off | Use FastAPI's `Jinja2Templates` or `select_autoescape()` |
| P10 | Inline `<script>` or `onclick="..."` under a strict CSP | Silently does nothing | CSP blocks inline code | External file plus `addEventListener` |
| P11 | Sensitive field in a GET form | Value in the URL | GET puts data in the URL | Use POST (MDN) |
| P12 | Form lab opened from `file://` | No query appended | `file:` cannot carry a query (MDN; **not reproduced**) | Serve over `http://localhost` |

---

## D8. Usage notes (sourced only)
- Query-string state is how a search form works: the MDN example `/greet?say=Hi&to=Mom`. The Board's DoD 3 puts filters in the URL for the same reason.
- FastAPI's own documentation uses `Jinja2Templates` for server-rendered pages (reference page above).
- No company claims are made in A. None are needed. Any added later must carry a source.

---

## D9. Lesson script (the order I will write it in)

Each block runs the loop: predict, mental model, build, break, explain, recall. One keynote box per block. Code appears in steps of about 15 lines, always after a prediction.

| Block | Script |
| --- | --- |
| A1 | Skip test with the answer key hidden at the end; map misses to blocks |
| A2 | Diagram of the 6 steps; predict what a browser does with a JSON body vs an HTML body; recall: redraw it |
| A3 | Type a page by hand; predict the repair of two broken snippets, then check in Elements; the `article` test on four examples (news, product, recipe, chat) |
| A4 | Predict three winners, then Computed; the framed-picture box with the width calculation; the reset line |
| A5 | Console first; then an external `app.js` with `addEventListener`; XSS break-it with a harmless payload |
| A6 | Pre-flight (uv installed, `JF_ARTIFACTORY_EMAIL` and `JF_ARTIFACTORY_TOKEN` set), `uv sync`, one route, one template, then the autoescape experiment |
| A7 | Two forms; compare URL and Payload; server prints what it received |
| A8 | Guided hunt in Network on your own app; the 404 and 422 exercise; closing checklist |

---

## Appendix 1. Course environment (AIA and LKIF conventions)

Copied in structure from AIA `agent/pyproject.toml` and LKIF `pyproject.toml`. **DESK-CHECKED.** Proposed location: `Python-UI-Course/board/` (so the Board can later become `dashboard/`); you can overrule.

```toml
[project]
name = "lkif-review-board"
version = "0.1.0"
description = "Course capstone: the LKIF Review Board against a mock LKIF API."
requires-python = ">=3.11,<3.13"

dependencies = [
    "fastapi>=0.136.1,<0.137",       # LKIF pin
    "starlette>=1.3.1,<1.5",         # LKIF pin
    "uvicorn>=0.35.0",
    "httpx>=0.28.0",
    "jinja2>=3.1.6",                 # new for the dashboard; confirm the pin with `uv lock`
    "pydantic>=2.11.7",
    "pydantic-settings>=2.10.1",
    "loguru>=0.7.3",
]

[tool.uv]
package = false

[[tool.uv.index]]
name = "lilly"
url = "https://elilillyco.jfrog.io/artifactory/api/pypi/Lilly-Python/simple"
default = true

[dependency-groups]
dev = [
    "pytest>=8.3.2",
    "pytest-asyncio>=0.24.0",
    "black>=26.1.0",
    "ruff>=0.16.8",
    "pre-commit>=3.8.0",
]

[tool.black]
line-length = 120
target-version = ["py311"]

[tool.ruff]
line-length = 120
target-version = "py311"

[tool.pytest.ini_options]
asyncio_mode = "auto"
asyncio_default_fixture_loop_scope = "function"
```
- `.python-version`: `3.12`. Lockfile: `uv.lock`, committed.
- Credentials (never committed): `UV_INDEX_LILLY_USERNAME=$JF_ARTIFACTORY_EMAIL` and `UV_INDEX_LILLY_PASSWORD=$JF_ARTIFACTORY_TOKEN`, as in AIA's comments.
- Commands in the lesson: `uv sync --group dev`, `uv run uvicorn app.main:app --reload`, `uv run pytest`.
- Added later with a stated reason: `python-multipart` (for `Form`, at B). `pytailwindcss-extra` or a committed `app.css` waits for ruling R3.
- Minimal app for A6 (`app/main.py`), **DESK-CHECKED**:
```python
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=BASE_DIR / "templates")
app = FastAPI()

ENTRIES = [
    {"id": 1, "question": "Weekly TRx for Zepbound Q3", "votes": 14, "status": "active"},
    {"id": 2, "question": "Market share by region", "votes": 3, "status": "inactive"},
]


@app.get("/")
async def entries_page(request: Request):
    return templates.TemplateResponse(request, "entries.html", {"entries": ENTRIES})
```

---

## 10. Findings to carry forward (discovered while building A)
1. **Contrast (for E and DoD 12).** Computed with the WCAG formula from your theme tokens (`evidence/contrast_log.txt`): muted text `#818C94` is 3.44:1 on white and 3.19:1 on `#F3F7FA`. Both are below 4.5:1, the usual AA threshold for normal-size text (W3C citation to be added in E). Everything else passes: Lilly red on white and white on Lilly red 5.38:1, body text 17.58:1, info 11.53:1, success 10.72:1, dark text on warning 10.37:1, error on its tint 4.99:1. The Lilly theme will need a darker muted text colour or a size and use rule. Decision for you at E.
2. **CSP and Alpine (for C).** Inline script is blocked under a strict CSP (verified). Alpine's default build and htmx `allowEval` behavior under a strict CSP are to be verified in C and B. Examples use external files from now on.
3. **FastAPI docs show the latest version; your pin is 0.136.x.** Every FastAPI behavior in later modules is checked against the pin, not the current docs.
4. **Unsourced claims removed from my earlier Module 0 and v2 files** (listed in A3). Those files are superseded.
5. **Do not rely on the old Module 0 audit.** It was self-scored.

## 11. Open items for you
- Is `uv` installed on your laptop, and are `JF_ARTIFACTORY_EMAIL` and `JF_ARTIFACTORY_TOKEN` set? A6 depends on both. The lesson starts with a pre-flight check for them.
- Approval of `jinja2` (and later `python-multipart`) as new dashboard dependencies is your process, not mine.
