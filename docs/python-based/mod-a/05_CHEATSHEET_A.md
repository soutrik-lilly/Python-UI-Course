# Module A cheat sheet (one page)

**The journey.** URL -> HTTP request -> HTTP response (status line, headers, body) -> browser parses HTML into the DOM -> applies CSS, lays out boxes, paints -> scripts may change the tree.

**HTML**
- Element = start tag + content + end tag. Attribute = field on one instance. Void elements (`img`, `input`, `br`) have no end tag. Boolean attribute: present = true.
- Block (`p`, `div`, `article`, `h1`-`h6`) stacks. Inline (`span`, `a`, `strong`) flows.
- Landmarks: `header`, `nav`, `main` (one), `article`, `section`, `aside`, `footer`. `article` test: lifted out alone, does it still make sense?
- Bad nesting is repaired silently. Read the live tree in Elements.

**CSS**
| Selector | Points |
| --- | --- |
| inline `style=""` | 1000 |
| `#id` | 100 |
| `.class`, `[attr]`, `:pseudo-class` | 10 |
| `element` | 1 |

Highest wins; tie -> later rule; tree distance never counts. Read the Styles pane: losers are crossed out; hover a selector for its specificity.
Box: content, padding, border, margin. Default `width` = content only, so `200 + 2*10 + 2*5 = 230`. Margin never changes the box's own width. Reset: `*, *::before, *::after { box-sizing: border-box; }`.

**DOM and JavaScript**
- `querySelector` = first match (one element). `querySelectorAll` = all matches (`NodeList`, has `forEach`).
- `textContent` = plain text, safe. `innerHTML` = parsed markup, **XSS risk with user text**.
- `el.addEventListener("click", fn)` stacks handlers; `el.onclick = fn` keeps only the last.
- `event.target` = where the event started. `event.target.closest("li")` = nearest `li` above it. `event.preventDefault()` cancels the default action.
- Put scripts in external files: a strict CSP blocks inline `<script>` and `onclick=""`. A CSP is a second line of defence, not a replacement for `textContent`.

**Forms**
| | GET | POST |
| --- | --- | --- |
| Data | in the URL: `?q=acme+logistics&status=inactive` | in the body, form-urlencoded |
| URL after | changes | unchanged |
| Use | search, filters, shareable views | actions |

Space = `+`; `&` inside a value = `%26`. Never put sensitive data in a GET form. Run labs over `http://127.0.0.1`, not `file://`.

**Jinja2**
`{{ x }}` print | `{{ x | length }}` filter | `{% for e in xs %}...{% else %}none{% endfor %}` | `{% if %}` | `{% extends "base.html" %}` + `{% block name %}` | `{% macro f(a) %}` + `{% from "macros.html" import f %}` | `{% include "_row.html" %}`.
Autoescape: bare `Environment()` = off. FastAPI `Jinja2Templates(directory=...)` uses `select_autoescape()`: `.html`, `.htm`, `.xml` escaped; `.txt`, `.jinja`, `.xhtml` not. Name templates `.html`. `|safe` turns escaping off for one value.

**FastAPI route**
`templates.TemplateResponse(request, "entries.html", {"entries": ENTRIES})`: request first.

**uv (AIA convention)**
`export UV_INDEX_LILLY_USERNAME="$JF_ARTIFACTORY_EMAIL"` and `UV_INDEX_LILLY_PASSWORD="$JF_ARTIFACTORY_TOKEN"` -> `uv sync --group dev` -> `uv run uvicorn app.main:app --reload` -> `uv run pytest`. Credentials never go in a file.

**DevTools (Chrome)**
Right-click -> Inspect. Elements = live tree. Styles = rules, crossed-out losers, Box Model (Show sidebar). Computed = final values. Console = errors, JS prompt. Network = rows with Status and Type; tabs Headers, Payload (query string and form data), Preview, Response, Initiator, Timing, Cookies; Preserve log; Edit and resend as fetch.
When something "does nothing": was a request sent? What status? What was in the response body? Then Console.

**Codes seen in A8:** 200 ok, 404 not found, 422 request data not acceptable.
