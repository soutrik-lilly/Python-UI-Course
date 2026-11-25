# Integration playground: how the browser, htmx, FastAPI, Jinja2 and plain CSS fit together

A small app with five small examples, built so you can see **how the backend and the page talk to each other**. It is one FastAPI file, eleven short templates, one plain CSS file (no Tailwind, no framework) and a 10-line script. The files are in `integration_playground/app/`. Every code block below is read from those files.

## What was checked, and what was not

- **42 checks passed** in a real headless Chromium, with the real, hash-verified htmx 2.0.11 file. They drive all five examples, the htmx requests (methods, headers, bodies, status codes) and a run under a strict Content-Security-Policy.
- **Not run: real FastAPI.** It is not installed where I work. The route code ran against a small stand-in I wrote that models what FastAPI's own docs say (form fields, path parameters, `TemplateResponse(request, name, context, status_code, headers)`, a 204 with no body, a static mount). The FastAPI patterns come from its docs: `Form` needs `python-multipart`; `TemplateResponse` takes `status_code` and `headers`; `app.mount("/static", StaticFiles(...))`. **You run it for real in step 1 below. If anything differs, tell me.**

## How to run it

```
# 1. A project with the A6 settings (pyproject.toml, .python-version). Put the app/ folder from
#    integration_playground/ next to it (use a new folder if your A6 app/ folder is in the way).
# 2. FastAPI needs one more package to read form fields. It is a new dependency, so it goes through your approval.
uv add python-multipart
# 3. Run it.
uv run uvicorn app.main:app --reload
# 4. Open http://127.0.0.1:8000/ and DevTools, Network tab (tick Preserve log).
```

## The map: one click, every layer

```
 YOU click "Approve" in the page.
   |  The button is HTML with attributes:
   |  <button hx-post="/entries/2/approve" hx-target="closest tr" hx-swap="outerHTML">         (A3, B)
   v
 htmx  (one JavaScript file, served by FastAPI from /static)  reads those attributes
   |  and sends the request:   POST /entries/2/approve     header  HX-Request: true             (A2, A7, B2)
   v
 FastAPI route  approve(request, entry_id)  in app/main.py                                       (A6)
   |  changes the data (app/data.py) and picks a template
   v
 Jinja2 template  _approved.html  turns the data into HTML: one table row                        (A6)
   v
 HTTP response:  200, the HTML fragment, header  HX-Trigger: {"showToast": ...}
   v
 htmx swaps the fragment into the page (that row is replaced) and fires the event
   v
 app.js hears the event and shows the toast.   style.css decides how all of it looks.           (A4, A5)
```

| File | Role |
| --- | --- |
| `app/main.py` | The routes. Each one reads the request, uses `data`, and returns a rendered template |
| `app/data.py` | The data and a version counter. In memory, so one server process only. A real app uses a database |
| `app/templates/base.html` | The page shell: the CSS link, the htmx settings, the two scripts |
| `app/templates/index.html` | The whole page, with one panel per example |
| `app/templates/_*.html` | **Fragments**: small pieces of HTML that routes return to htmx. The underscore is a habit, not a rule |
| `app/static/style.css` | All the styling, in plain CSS |
| `app/static/app.js` | The only JavaScript of ours: the toast |
| `app/static/vendor/htmx.min.js` | htmx 2.0.11. Its SHA-384 equals the hash printed in the official docs |

**Where plain CSS enters, three ways**
1. **Your own classes inside the fragments** the server sends (`badge badge-active`, `error`). The browser applies `style.css` to them the moment htmx puts them in the page.
2. **Classes that htmx adds for you.** `htmx-request` while a request runs; `htmx-added` on new content until it has settled. Plain CSS rules on those two names give you a loading indicator and a fade-in with no JavaScript.
3. **No inline script and no inline style anywhere.** Because of that the page also works under a strict Content-Security-Policy (checked).

---

## Example 1: a random endpoint

**What you see.** A button. You press it, and after a moment text appears that the server made up.

```html
<section class="panel" id="p-dice">
  <h2>1. A random endpoint</h2>
  <p class="hint">Click, then open DevTools, Network: one GET to /dice, answered with a small piece of HTML.</p>
  <button hx-get="/dice" hx-target="#dice-out" hx-indicator="#dice-spin">Roll the dice</button>
  <span id="dice-spin" class="htmx-indicator">rolling...</span>
  <div id="dice-out" class="dice">Press the button.</div>
</section>
```

```python
# Example 1: a random endpoint. The route returns a small piece of HTML, not JSON.
@app.get("/dice")
async def dice(request: Request):
    await asyncio.sleep(0.4)  # pretend the server is thinking, so the indicator is visible
    return templates.TemplateResponse(request, "_dice.html", {"roll": random.randint(1, 6)})
```

```html
<p class="dice">You rolled <strong>{{ roll }}</strong>.</p>
```

**The trace (what the checks saw)**
1. You click. htmx reads `hx-get="/dice"` and sends `GET /dice` with the headers `HX-Request: true` and `HX-Target: dice-out`.
2. The route sleeps 0.4 s on purpose (`await asyncio.sleep`, so the server stays free for other requests), then picks a number and renders `_dice.html`.
3. The reply is `200` with `<p class="dice">You rolled <strong>4</strong>.</p>`. **A fragment, not a page: there is no `<html>` in it.**
4. htmx puts that into `#dice-out` (the target; the default swap is `innerHTML`).
5. While the request ran, htmx had put the class `htmx-request` on `#dice-spin`. Two plain CSS rules turn that class into a visible "rolling..." and hide it again:

```css
.htmx-indicator { opacity: 0; transition: opacity 200ms ease-in; }
.htmx-request .htmx-indicator, .htmx-request.htmx-indicator { opacity: 1; }
```

**Notice.** The server answered with HTML you could have written by hand. There is no JSON and no client-side template. **Predict, then try:** delete `hx-target="#dice-out"` from the button. Where will the text go? (The docs say: into the element that sent the request, so the button's own label.)

---

## Example 2: one URL, two answers (live search)

**What you see.** A search box and a status filter over a table. You type; the rows change; the address bar changes; the page does not reload. If you reload at that address you get the whole page back with the same filter.

```html
<section class="panel" id="p-search">
  <h2>2. Live search, with the URL kept in step</h2>
  <p class="hint">Type. After a short pause the page asks /entries for rows only. Reload the pushed URL: you get the whole page.</p>
  <form id="search-form" class="inline" action="/entries" method="get">
    <input id="q" type="search" name="q" value="{{ q }}" placeholder="Search questions"
           hx-get="/entries" hx-trigger="input changed delay:300ms" hx-target="#rows"
           hx-push-url="true" hx-include="#status">
    <select id="status" name="status" hx-get="/entries" hx-trigger="change" hx-target="#rows"
            hx-push-url="true" hx-include="#q">
      {% for value, label in [("all", "All"), ("inactive", "Waiting"), ("active", "Active"), ("invalidated", "Invalidated")] %}
        <option value="{{ value }}" {% if value == status %}selected{% endif %}>{{ label }}</option>
      {% endfor %}
    </select>
    <button type="submit">Search</button>
  </form>
  <table>
    <thead><tr><th>Question</th><th>Votes</th><th>Status</th><th></th></tr></thead>
    <tbody id="rows">
      {% include "_rows.html" %}
    </tbody>
  </table>
  <p id="count" class="muted">{{ entries | length }} shown</p>
</section>
```

```python
# Example 2: one URL, two answers. A normal visit gets the whole page, htmx gets only the rows.
@app.get("/entries")
async def entries(request: Request, q: str = "", status: str = "all"):
    template = "_search_result.html" if is_htmx(request) else "index.html"
    return templates.TemplateResponse(request, template, page_context(q, status))
```

```html
<!-- _search_result.html: what htmx gets -->
{% include "_rows.html" %}
<p id="count" class="muted" hx-swap-oob="true">{{ entries | length }} shown</p>
```

**The trace**
1. You type `market`. After 300 ms of quiet (`delay:300ms`, and only if the text really changed: `changed`), htmx sends `GET /entries?q=market&status=all` with `HX-Request: true`. (`status=all` comes from `hx-include="#status"`.)
2. The route sees the header, so it renders `_search_result.html`: the matching rows **plus** a `<p id="count" hx-swap-oob="true">`.
3. htmx puts the rows into `#rows` and, because of `hx-swap-oob`, replaces the existing `#count` paragraph with the new one. **One reply, two places.**
4. `hx-push-url="true"` writes `/entries?q=market&status=all` into the address bar.
5. You reload. The browser sends an ordinary request: **no `HX-Request` header**. The route renders the whole `index.html`, and the inputs show the state (`value="{{ q }}"`, `selected`). That is why a pushed URL must always return a full page.
6. Without JavaScript the same form works too: the **Search** button submits it as a normal GET, and the route returns the whole page.

**Notice.** The order of the parameters in the address bar depends on which control sent the request: the typing box sends `q` first, the select sends `status` first. The server does not care.

---

## Example 3: a POST form with validation

**What you see.** A text box and an Add button. Two letters: an error message. A real question: a new row appears at the bottom, the box empties, the error disappears, and the count goes up.

```html
<section class="panel" id="p-add">
  <h2>3. Add an entry (a POST form)</h2>
  <p class="hint">Try two letters first (422), then a real question. One reply updates the table, the field, the message and the count.</p>
  <form id="add-form" class="inline" hx-post="/entries" hx-target="#rows" hx-swap="beforeend">
    <input id="question" name="question" placeholder="New question (min 3 characters)">
    <button type="submit">Add</button>
  </form>
  <p id="form-error" class="error"></p>
</section>
```

```python
# Example 3: a POST form. Bad input gets 422, good input gets a new row plus out-of-band updates.
@app.post("/entries")
async def add_entry(request: Request, question: Annotated[str, Form()]):
    question = question.strip()
    if len(question) < 3:
        return templates.TemplateResponse(
            request, "_form_error.html", {"message": "Please enter at least 3 characters."}, status_code=422
        )
    entry = data.add_entry(question)
    return templates.TemplateResponse(request, "_added.html", {"entry": entry, "total": len(data.ENTRIES)})
```

```html
<!-- _added.html -->
{% include "_row.html" %}
<input id="question" name="question" placeholder="New question (min 3 characters)" hx-swap-oob="true">
<p id="form-error" class="error" hx-swap-oob="true"></p>
<p id="count" class="muted" hx-swap-oob="true">{{ total }} shown</p>
```

The page's settings for error replies (in `base.html`):

```html
  <meta name="htmx-config" content='{"includeIndicatorStyles": false, "responseHandling": [
    {"code": "204", "swap": false},
    {"code": "[23]..", "swap": true},
    {"code": "422", "swap": true, "target": "#form-error", "swapOverride": "innerHTML"},
    {"code": "409", "swap": true, "target": "#message", "swapOverride": "innerHTML"},
    {"code": "[45]..", "swap": false, "error": true},
    {"code": "...", "swap": false}
  ]}'>
```

**The trace, bad input**
1. `POST /entries`, body `question=ab`, the server answers **422** with the text `Please enter at least 3 characters.`
2. htmx 2 does not swap 4xx and 5xx replies by default. The settings above change that for 422 only: swap it, **into `#form-error`**, replacing its content (`swapOverride`).

**The trace, good input**
1. `POST /entries`, body `question=New%20question%20about%20refills` (htmx writes a space as `%20`; FastAPI decodes it).
2. The route stores it and answers `200` with `_added.html`: the new row, plus three out-of-band pieces: a fresh empty input (which clears the box), an empty error paragraph, and the new count.
3. `hx-swap="beforeend"` appends the row to `#rows`. The row first carries the class `htmx-added`, and this plain CSS makes it fade in:

```css
tr { transition: opacity 400ms ease-in; }
tr.htmx-added { opacity: 0; }
```

**Notice (a trap I hit while building this).** When a reply is *re-targeted* by the settings, the button's own `hx-swap` style still applies to the new target. Without `"swapOverride": "innerHTML"` the first version of this page **replaced the message paragraph with raw text and the paragraph vanished** (checked in a browser). Re-targeting a reply and choosing how it swaps are two separate settings.

---

## Example 4: approve a row (an action, a toast, a conflict)

**What you see.** An Approve button on each waiting row. Click: that one row becomes "active" and a small message pops up. A second button pretends someone else approved a row; if you then approve that row from your out-of-date page, you get a message instead.

```html
<!-- _row.html -->
<tr id="row-{{ entry.id }}">
  <td>{{ entry.question }}</td>
  <td>{{ entry.votes }}</td>
  <td><span class="badge badge-{{ entry.status }}">{{ entry.status }}</span></td>
  <td>
    {% if entry.status != "active" %}
    <button hx-post="/entries/{{ entry.id }}/approve" hx-target="closest tr" hx-swap="outerHTML">Approve</button>
    {% endif %}
  </td>
</tr>
```

```python
# Example 4: a row action. Success returns the new row and a toast event; a stale click gets 409.
@app.post("/entries/{entry_id}/approve")
async def approve(request: Request, entry_id: int):
    entry = data.find(entry_id)
    if entry is None:
        return templates.TemplateResponse(request, "_message.html", {"message": "That entry no longer exists."}, status_code=404)
    if entry["status"] == "active":
        return templates.TemplateResponse(
            request, "_message.html", {"message": f"Entry {entry_id} is already approved."}, status_code=409
        )
    data.set_status(entry_id, "active")
    toast = json.dumps({"showToast": {"message": f"Entry {entry_id} approved"}})
    return templates.TemplateResponse(request, "_approved.html", {"entry": entry}, headers={"HX-Trigger": toast})
```

```js
// The only JavaScript in this app. It listens for the event the server asks for with the HX-Trigger header.
const toast = document.getElementById("toast");
let hideTimer = null;

document.body.addEventListener("showToast", (event) => {
  toast.textContent = event.detail.message;
  toast.classList.add("show");
  clearTimeout(hideTimer);
  hideTimer = setTimeout(() => toast.classList.remove("show"), 2500);
});
```

**The trace, success**
1. `POST /entries/2/approve`. `hx-target="closest tr"` plus `hx-swap="outerHTML"` means: replace the whole row that holds the button.
2. The route changes the data and returns `_approved.html`: the new row. In its **response headers** it sets `HX-Trigger: {"showToast": {"message": "Entry 2 approved"}}`.
3. htmx swaps the row, then fires an event called `showToast` on the page. `app.js` listens for it and shows the toast.

**The trace, conflict**
1. Press **Simulate**: `POST /simulate/approve/4` answers **204** (no body) and, with `hx-swap="none"`, the page does not change. The server now knows entry 4 is approved; your page still shows an Approve button.
2. Click that stale button: `POST /entries/4/approve`. The route sees it is already active and answers **409** with a sentence.
3. The settings send a 409 body into `#message`. The row stays as it was.

**Notice.** The server is the source of truth, and the page can be out of date. Answering with a status code and a sentence is how the two are brought back in line. This is the shape of the Board's Approve, Invalidate and Reopen.

---

## Example 5: a strip that polls

**What you see.** A blue strip with counts. Approve or add something above, and within two seconds the strip changes.

```html
<div id="strip" class="strip" hx-get="/summary" hx-trigger="every 2s" hx-include="#since" hx-swap="outerHTML">
  Active {{ counts.active }} | Waiting {{ counts.inactive }} | Invalidated {{ counts.invalidated }}
</div>
<input type="hidden" id="since" name="since" value="{{ version }}" hx-swap-oob="true">
```

```python
# Example 5: polling. The page sends the version it knows. Nothing new means 204 and no swap.
@app.get("/summary")
async def summary(request: Request, since: str = ""):
    current = f"v{data.STATE['version']}"
    if since == current:
        return Response(status_code=204)
    return templates.TemplateResponse(request, "_summary.html", {"counts": data.counts(), "version": current})
```

**The trace**
1. The strip has `hx-trigger="every 2s"`, so htmx sends `GET /summary?since=v1` again and again. `since` is the version the page knows, read from the hidden input `#since` (`hx-include="#since"`).
2. Nothing changed, so the route answers **204**. htmx does **nothing**: the strip is the very same element as before (checked). Network shows a column of 204s, each tiny.
3. You approve something. The version becomes `v2`. The next poll sends `since=v1`, which is out of date, so the route answers `200` with a new strip **and** a new hidden `#since` with `v2` (out of band).
4. Polling goes on with `since=v2`, and the 204s return.

**Notice.** The new strip carries `hx-get` and `hx-trigger` again. With `hx-swap="outerHTML"` the old strip is gone, and the polling instruction lived on it. If the reply left them out, polling would stop after the first change.

---

## What the plain CSS does, in one table

| Rule in `style.css` | What it does |
| --- | --- |
| `*, *::before, *::after { box-sizing: border-box; }` | The reset from A4 |
| `.htmx-indicator`, `.htmx-request .htmx-indicator` | The loading text: hidden, visible while a request runs |
| `button.htmx-request { opacity: 0.6; }` | A button dims itself while its request is in flight |
| `tr { transition... }` and `tr.htmx-added { opacity: 0; }` | New rows fade in |
| `.badge`, `.badge-active`, `.badge-inactive`, `.badge-invalidated` | Status colours; the class name is built by the template from the data |
| `.error`, `.muted`, `.empty`, `.strip`, `.dice` | Small text styles |
| `.toast`, `.toast.show` | The toast: hidden, shown when `app.js` adds `show` |

The server never sets a colour. It only puts class names in the HTML, and the stylesheet does the rest.

## Small things the checks showed

- The first typing request sends `q` then `status`; the select sends them the other way round. Same result.
- htmx writes a space as `%20` in a POST body, `fetch` with `URLSearchParams` writes `+`. FastAPI reads both.
- Out-of-band elements placed **after** a `<tr>` in the main reply worked in htmx 2.0.11 (the count and the input). The htmx docs still say that an out-of-band **table row** needs a `<template>` wrapper.
- A page that stays open keeps polling the server. When you test, close old tabs.

## Sources
- FastAPI docs: Form Data (needs `python-multipart`), Templating `TemplateResponse` reference, Static Files (`app.mount`).
- htmx docs: Triggers, Swapping, Out of Band Swaps, Polling, Requests and Responses, Configuring Response Handling (the `target` and `swapOverride` fields), and the `HX-Trigger` response headers page.
