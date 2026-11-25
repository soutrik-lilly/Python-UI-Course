# Module B: exercise solutions

Open this file only **after** you tried the exercise, read its hint in the lesson, and tried again. For each exercise you get the answer, why it is the answer, the mistake people usually make, and how to check yourself.

Code blocks with a `file:` line were taken out of this document and run, like the lesson's code. They all use stage `[S]`: the finished lab plus the solutions. The solutions live in a new router file so they do not disturb your lab.

---

## EB1 (B2, easy): `hx-post` with `hx-vals`

```html
<button hx-post="/inspect" hx-vals='{"k":"v"}' hx-target="#out">Send</button>
```

**Answer.** The Inspector shows `method: POST`, `query: {}`, and `form: {'k': 'v'}`.
**Why.** A POST puts its values in the **body**, not in the address. `hx-vals` adds the pair `k=v` to the values.
**Usual mistake.** Expecting `query: {'k': 'v'}`. That happens only with `hx-get`.
**Check.** Type this button into `lab_requests.html` and click it.

---

## EB2 (B3, easy): `afterend` and `beforebegin`

**Answer.** With `afterend` the new text appears **after** the target, outside it. With `beforebegin` it appears **before** the target, outside it.
**Why.** Both put the answer next to the target, not inside it. `innerHTML`, `afterbegin` and `beforeend` put it inside.
**Usual mistake.** Thinking `afterend` means "at the end inside". The word *after* tells you it is outside: after the **end tag**.
**Check.** The lab page `/lab/swaps` shows both.

---

## EB3 (B3, medium): a "Mark done" button that replaces only its own row

First a new router for all the solutions:

```python
# file: htmx-lab/app/routes_solutions.py [S]
from fastapi import APIRouter, Request, Response

from app import data
from app.templating import templates

router = APIRouter()


@router.get("/lab/solutions")
async def solutions_page(request: Request):
    context = {"rows": [1, 2, 3], "entries": data.ENTRIES, "counts": data.counts(), "version": data.version()}
    return templates.TemplateResponse(request, "lab_solutions.html", context)


@router.get("/lab/done/{row_id}")
async def done_row(request: Request, row_id: int):
    return templates.TemplateResponse(request, "_done_row.html", {"row_id": row_id})


@router.get("/entries/votes")
async def entries_by_votes(request: Request, q: str = ""):
    shown = [entry for entry in data.ENTRIES if q.strip() in str(entry["votes"])]
    return templates.TemplateResponse(request, "_rows.html", {"entries": shown})


@router.get("/summary5")
async def summary_five(request: Request, since: str = ""):
    current = data.version()
    if since == current:
        return Response(status_code=204)
    return templates.TemplateResponse(request, "_summary5.html", {"counts": data.counts(), "version": current})
```

The answer for one row:

```html
<!-- file: htmx-lab/app/templates/_done_row.html [S] -->
<tr id="done-row-{{ row_id }}"><td>Row {{ row_id }} (done)</td><td></td></tr>
```

**Why it works.** The button has `hx-target="closest tr"` and `hx-swap="outerHTML"`. The answer is a whole new row, so the old row is replaced. The button disappears with the old row, because the new row has no button.
**Usual mistake.** Leaving out `hx-swap="outerHTML"`. The default `innerHTML` puts a row **inside** the old row.

---

## EB4 (B4, medium): a search box that looks only at the votes

The route `/entries/votes` above keeps the entries whose votes (as text) contain what you typed. The page uses the same recipe as the search lab: `input changed delay:300ms`.

**Check.** Type `5`. Only "Patient starts by channel" (5 votes) stays.
**Usual mistake.** Forgetting `str(...)`. Votes are numbers, and `"5" in 5` is an error in Python.

---

## EB5 (B5, medium): `?status=` by typing the address

Open `http://127.0.0.1:8000/entries?status=inactive` in a browser tab.

**Answer.** You get the **whole page** (this is a normal visit, with no `HX-Request`), with the drop-down showing "Waiting" and three rows.
**Why.** The route already reads `status`, and the page puts it back into the drop-down (the `selected` line).
**Usual mistake.** Expecting bare rows. That was B4's behaviour, before the two-answers route.

---

## EB6 (B6, medium): a second strip that polls every 5 seconds

The route `/summary5` above is a copy of `/summary` for the new strip. Its template is a copy of `_summary.html` with two changes: `/summary5` and `every 5s`.

```html
<!-- file: htmx-lab/app/templates/_summary5.html [S] -->
<div id="slow-strip" class="frame" hx-get="/summary5" hx-trigger="every 5s" hx-vals='{"since": "{{ version }}"}' hx-swap="outerHTML">
  {{ counts.active }} active (checks every 5 seconds, data {{ version }})
</div>
```

**Why a new route and template.** The replacement strip must carry **its own** `hx-get` and `hx-trigger`. If the second strip used `/summary`, the first change would turn it into a 2-second strip.
**Usual mistake.** Copying the strip but not changing the `hx-get` address.

---

## EB7 (B7, hard): put the entry's question in the log

Change one line of `_approved.html`. The log piece now says which question was approved:

```html
<!-- file: htmx-lab/app/templates/_approved.html [S] -->
{% include "_row.html" %}
<p id="counts" hx-swap-oob="true">{{ counts.active }} active</p>
<ul hx-swap-oob="beforeend:#log"><li>Entry {{ entry.id }} approved: {{ entry.question }}</li></ul>
```

**Why it works.** `entry` is already given to the template. Jinja escapes `entry.question`, so even a question with `<` in it is safe (Module A).
**Usual mistake.** Writing the extra text outside the `<li>`. Then it lands in the page, not in the log.

---

## EB8 (B8, hard): a button for a 401

Give the Errors lab more buttons:

```python
# file: htmx-lab/app/routes_errors.py [S]
from fastapi import APIRouter, Request, Response
from fastapi.responses import HTMLResponse

from app.templating import templates

router = APIRouter()


@router.get("/lab/errors")
async def errors_page(request: Request):
    return templates.TemplateResponse(request, "lab_errors.html", {"codes": [200, 204, 401, 403, 404, 409, 422, 500]})


@router.get("/fail/{code}")
async def fail(code: int):
    if code == 204:
        return Response(status_code=204)
    return HTMLResponse(content=f"<p>The server answered {code}.</p>", status_code=code)
```

**Answer.** Press **401**: "Please reload the page to sign in again." appears under "Our own message". Press **403**: "You are not allowed to do that."
**Why.** A 401 is an error status, so htmx 2 does not swap it. It fires `htmx:responseError`, and `errors.js` turns the status into a sentence with `messageFor`.
**Usual mistake.** Adding a 401 line to `responseHandling` so it swaps. Then the plain text from the server would appear, instead of your clear sentence.

---

## The ticket: a "Waiting only" button on the search lab

```html
<!-- file: htmx-lab/app/templates/lab_search.html [S] -->
{% extends "base.html" %}
{% block title %}Search lab{% endblock %}
{% block content %}
<h1>Search lab</h1>
<form action="/entries" method="get">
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
<button type="button" hx-get="/entries?status=inactive" hx-target="#rows" hx-push-url="true">Waiting only</button>
<table>
  <thead><tr><th>Question</th><th>Votes</th><th>Status</th><th></th></tr></thead>
  <tbody id="rows">
    {% include "_rows.html" %}
  </tbody>
</table>
{% endblock %}
```

**What is new.** One button with three words: `hx-get="/entries?status=inactive"` (the address with the filter), `hx-target="#rows"` (where the rows go) and `hx-push-url="true"` (keep the address in step).
**Check.** Click it: three rows stay, and the address bar shows `/entries?status=inactive`. Reload: the whole page comes back, with "Waiting" selected.
**An honest note.** After the click, the drop-down still says "All" until you reload. The button only replaced the rows. Keeping the drop-down in step too is a good stretch exercise (hint: an out-of-band piece).
**Usual mistake.** Leaving out `type="button"`. A button inside a form submits the form (the page reloads). Here the button sits outside the form, but writing `type="button"` is a good habit.

---

## The router and the main file for all the solutions

```html
<!-- file: htmx-lab/app/templates/lab_solutions.html [S] -->
{% extends "base.html" %}
{% block title %}Solutions lab{% endblock %}
{% block content %}
<h1>Solutions lab</h1>

<h2>EB3: Mark done</h2>
<table>
  <tbody>
    {% for row_id in rows %}
      <tr id="done-row-{{ row_id }}">
        <td>Row {{ row_id }}</td>
        <td><button hx-get="/lab/done/{{ row_id }}" hx-target="closest tr" hx-swap="outerHTML">Mark done</button></td>
      </tr>
    {% endfor %}
  </tbody>
</table>

<h2>EB4: search by votes</h2>
<input type="search" name="q" placeholder="Votes contain..." hx-get="/entries/votes" hx-trigger="input changed delay:300ms" hx-target="#vote-rows">
<table>
  <tbody id="vote-rows">
    {% include "_rows.html" %}
  </tbody>
</table>

<h2>EB6: a strip that checks every 5 seconds</h2>
{% include "_summary5.html" %}
{% endblock %}
```

```python
# file: htmx-lab/app/main.py [S]
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes_actions import router as actions_router
from app.routes_errors import router as errors_router
from app.routes_hello import router as hello_router
from app.routes_poll import router as poll_router
from app.routes_requests import router as requests_router
from app.routes_search import router as search_router
from app.routes_solutions import router as solutions_router
from app.routes_swaps import router as swaps_router
from app.routes_versions import router as versions_router
from app.templating import BASE_DIR

app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
app.include_router(hello_router)
app.include_router(requests_router)
app.include_router(swaps_router)
app.include_router(search_router)
app.include_router(poll_router)
app.include_router(actions_router)
app.include_router(errors_router)
app.include_router(versions_router)
app.include_router(solutions_router)
```

Open `http://127.0.0.1:8000/lab/solutions` to try EB3, EB4 and EB6 on one page.
