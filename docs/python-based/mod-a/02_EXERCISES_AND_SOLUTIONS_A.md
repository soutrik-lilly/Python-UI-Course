# Module A: Exercise solutions

Open this only after you have tried an exercise, read its hint in the lesson, and tried again. For every exercise you get the answer, why it is the answer, the mistake people usually make, and how to check yourself.

Files with a `file:` line were extracted from this document and run, like the lesson's code. Solutions marked "reasoned" are arithmetic or procedures that need no file.

---

## E1 (A3, easy): a page with header, main and footer

```html
<!-- file: E1/page.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>E1 practice</title>
</head>
<body>
  <header>
    <h1>My first semantic page</h1>
  </header>
  <main>
    <p>The one main part of this page.</p>
  </main>
  <footer>
    <p>Footer text.</p>
  </footer>
</body>
</html>
```

**Why.** Each landmark says what its content is. `main` appears once. The doctype and `lang` are part of a complete page.
**Usual mistake.** Everything in `div`s, or no `<!DOCTYPE html>`. The page still looks fine, which is exactly why you must check the structure in Elements.
**Check.** Inspect the page: Elements shows `header`, `main` and `footer` as siblings under `body`.

---

## E2 (A3, easy): `<p>a<p>b<p>c`

**Answer: three `p` elements, side by side under `body`.**
**Why.** A paragraph cannot contain another paragraph, so each new `<p>` start tag closes the previous one. The browser repairs it without an error.
**Usual mistake.** Answering one, as if each `p` nested inside the last.
**Check.** In the Console of any page: `document.body.innerHTML = "<p>a<p>b<p>c"` then `document.body.children.length` gives `3`.

---

## E3 (A3, medium): a table of three entries

```html
<!-- file: E3/table.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>E3 entries table</title>
</head>
<body>
  <table>
    <thead>
      <tr><th>Status</th><th>Question</th><th>Votes</th></tr>
    </thead>
    <tbody>
      <tr><td>active</td><td>Weekly prescriptions for Product A</td><td>14</td></tr>
      <tr><td>inactive</td><td>Market share by region</td><td>3</td></tr>
      <tr><td>invalidated</td><td>Refill rate by month</td><td>8</td></tr>
    </tbody>
  </table>
</body>
</html>
```

**Why.** `thead` holds the header row (`th` cells), `tbody` holds the data rows (`td` cells). This is the same shape as the Board's table.
**Usual mistake.** Rows directly under `table` with no sections. Browsers add a `tbody` for you; open Elements and see.
**Check.** Elements shows one `thead` row with three `th` and a `tbody` with three rows of three `td`.

---

## E4 (A4, easy): three box widths

**Answers: (a) 230px, (b) 200px, (c) 350px.**
(a) 200 + 10 + 10 + 5 + 5 = 230. (b) `border-box` keeps the whole box at the declared 200. (c) 300 + 24 + 24 + 1 + 1 = 350.
**Usual mistake.** Adding padding and border once instead of twice (both sides).
**Check.** In the Console: `document.getElementById("a").offsetWidth` for each box. Lesson `A4/box.html` gives 230 and 200; `350` is checked in the verifier with the same method.

---

## E5 (A4, medium): score five selectors (reasoned)

| Selector | Count | Score |
| --- | --- | --- |
| `p` | one element | **1** |
| `.chip` | one class | **10** |
| `#row-1` | one ID | **100** |
| `table tr td.num` | three elements (3) and one class (10) | **13** |
| `.a.b:hover` | two classes (20) and one pseudo-class (10) | **30** |

**Usual mistake.** Counting how deep the element sits in the tree. Depth never counts.
**Check.** In DevTools, hover a selector in the Styles pane to see its specificity in a tooltip.

---

## E6 (A4, hard): make `.item.active` red without `!important`

Two clean fixes. **Raise the red rule** to 120 so it beats 110:

```html
<!-- file: E6/fix_raise.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>E6 fix: raise</title>
  <style>
    #sidebar .item { color: blue; }
    #sidebar .item.active { color: red; }
  </style>
</head>
<body>
  <div id="sidebar">
    <p class="item active" id="fight">Which colour am I?</p>
  </div>
</body>
</html>
```

Or **lower the blue rule** so the two tie at 20, and the later red rule wins:

```html
<!-- file: E6/fix_lower.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>E6 fix: lower</title>
  <style>
    .sidebar .item { color: blue; }
    .item.active { color: red; }
  </style>
</head>
<body>
  <div class="sidebar">
    <p class="item active" id="fight">Which colour am I?</p>
  </div>
</body>
</html>
```

**Why.** Specificity is a score. Equal scores are settled by order. Moving a rule later does nothing while its score is lower.
**Usual mistake.** Reordering the rules (no effect) or reaching for `!important`, which wins now and causes the next fight.
**Check.** The text is red in both files. In the Styles pane, the losing blue declaration is crossed out.

---

## E7 (A5, medium): `textContent` and the `innerHTML` problem

In the Console of `events.html`:

```
document.querySelector("li").textContent = "Changed with textContent"
```
The first list item changes. Then click **"Show hostile text as HTML (unsafe)"** and watch the tab title become `pwned`. The fix is the other button's code: `out.textContent = untrusted`.
**Why.** `textContent` treats the string as plain text. `innerHTML` parses it as markup, so an `<img onerror=...>` runs.
**Usual mistake.** Keeping `innerHTML` and trying to remove bad characters by hand. Use `textContent`, or a template engine that escapes for you.
**Check.** Click "Show hostile text as text": the title stays `Events lab`.

---

## E8 (A5, medium): one listener on a list, and a link that stays put

```html
<!-- file: E8/delegation.html -->
<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>Delegation</title></head>
<body>
  <ul id="menu">
    <li>One</li>
    <li>Two</li>
    <li>Three</li>
  </ul>
  <a id="go" href="https://example.com/">Do not leave this page</a>
  <p id="log"></p>
  <script src="delegation.js"></script>
</body>
</html>
```

```js
// file: E8/delegation.js
const log = document.querySelector("#log");

document.querySelector("#menu").addEventListener("click", (event) => {
  const item = event.target.closest("li");
  if (item !== null) {
    log.textContent = "clicked " + item.textContent;
  }
});

document.querySelector("#go").addEventListener("click", (event) => {
  event.preventDefault();
  log.textContent = "link blocked";
});
```

**Why.** The click starts on an `li` and bubbles up to the `ul`, where the one listener catches it. `closest("li")` finds the `li` even if the click landed on something inside it. `preventDefault()` cancels the navigation.
**Usual mistake.** One listener per `li`. It works until the list changes, then new items have no listener.
**Check.** Clicking "Two" prints `clicked Two`. Clicking the link prints `link blocked` and the address does not change.

---

## E9 (A6, medium): a `votes_label` macro

```html
<!-- file: board/app/templates/macros.html [E9] -->
{% macro status_badge(status) %}
<span class="badge badge-{{ status }}">{{ status | upper }}</span>
{% endmacro %}

{% macro votes_label(n) %}
{% if n == 1 %}1 vote{% else %}{{ n }} votes{% endif %}
{% endmacro %}
```

```html
<!-- file: board/app/templates/_row.html [E9] -->
{% from "macros.html" import status_badge, votes_label %}
<tr>
  <td>{{ entry.question }}</td>
  <td>{{ votes_label(entry.votes) }}</td>
  <td>{{ status_badge(entry.status) }}</td>
</tr>
```

**Why.** A macro is a function for markup, so the "1 vote" rule lives in one place. Each template that uses it must import it.
**Usual mistake.** Forgetting to add `votes_label` to the `import` line in `_row.html`. Jinja then fails when it renders the row.
**Check.** A row with 1 vote shows `1 vote`; a row with 14 shows `14 votes`.

---

## E10 (A7, medium): both forms, in Network (reasoned)

**Answer.** The filter form is a GET: its Network row shows a URL with `?status=...`, and **Payload** lists `status`. The reason form is a POST: its row shows the plain URL `/note`, and **Payload** lists form data with `reason`.
**Usual mistake.** Opening the HTML from disk (`file://`), where there is no server to receive the request. Use `http://127.0.0.1:8000`.
**Check.** The same two facts from the lesson's A7 "Try both forms".

---

## E11 (A8, hard): a 404 and a 422 (reasoned)

**Answer.** An unknown path such as `/nope` gives **404** and a short JSON body saying not found. `/api/entries` with no `parent_agent` gives **422** and JSON with a `detail` that names the missing field. Adding `?parent_agent=AIA` gives **200**.
**Why.** 404 means no such resource. 422 means the request was understood but its data was not acceptable. These are two of the error codes your Board will turn into sentences (DoD 7).
**Usual mistake.** Reading only what the page shows. The Response tab holds the real message.
**Check.** The status column shows the three codes. This exercise needs real FastAPI; I ran the logic only against a stand-in.
