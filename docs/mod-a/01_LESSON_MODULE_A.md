# Module A: Web fundamentals
Day 1 | 150 minutes | comes before Module B (HTMX)

You already build servers. This module teaches you the three things a browser does with what your server sends: it reads **structure** (HTML), applies **style** (CSS), and runs **behavior** (JavaScript). You will not become a front-end developer in 150 minutes. You will learn exactly what Modules B to G use, and you will learn it well enough to read code and say "that line is wrong, and here is why".

---

## How this module works

**The loop.** Every block follows the same six beats:

| Beat | What you do |
| --- | --- |
| **Predict** | Write your guess on paper before you run anything. Being wrong here is the point. |
| **Mental model** | I give you a picture and an analogy from things you already know. |
| **Build** | You type the code. In small steps. After each step you know what you should see. |
| **Break it** | You damage the code on purpose and read the error. Errors are teachers. |
| **Explain** | You say the idea aloud in your own words. If you cannot, read the block again. |
| **Recall** | Three to five questions, no notes. |

**Five rules**
1. **Type every file.** Do not paste. Your fingers need the practice and your eyes need to read every character.
2. **Predict first.** A guess you wrote down teaches more than an answer you were handed.
3. **When something "does nothing", open DevTools.** You will learn how in each block.
4. **Hints in order.** Try an exercise for five minutes. Then read the hint. Then, only then, open the solutions file `02_EXERCISES_AND_SOLUTIONS_A.md`. If your code differs from the lesson and you cannot see why, compare it with the finished files in the `reference_code/` folder, after you have tried.
5. **Trust the labels.** Where I could not run something, I say so (next section).

**Boxes you will meet.** `Keynote` = the one thing to remember. `Trivia` = a true story with a source, there to help you remember.

---

## Before you start

**Version and verification box**

| Item | Value |
| --- | --- |
| Python | 3.12 (`>=3.11,<3.13`, as in your AIA and LKIF repos) |
| FastAPI | `>=0.136.1,<0.137` (your LKIF pin; the public docs show newer versions, so trust the pin) |
| Jinja2 | 3.1.x, exact pin comes from `uv lock` |
| Browser | Google Chrome. Other browsers have the same ideas with different layouts. |
| Tools | A text editor, a terminal, Chrome |

**What I ran, and what I did not.** Every HTML, CSS, JavaScript and Jinja2 file in this module was extracted from this document and executed in a real headless Chromium and in Jinja2 3.1.6 on 2026-11-21. The FastAPI route code (A6 to A8) was run only against a small **stand-in** that I wrote to model FastAPI's documented behavior. So its logic is checked, but **real FastAPI was never run**. You will run it for real in A6; if something fails, that is useful news for me, so tell me.

**Time boxes are estimates, not measurements.** If a block runs over, finish it anyway, and write down how long each block really took. Module B will use your numbers.

**Folders.** Make `Python-UI-Course/labs/` for the small labs (A2 to A5) and `Python-UI-Course/board/` for the project (A6 onward).

**Time map**

| Block | Minutes | Topic |
| --- | --- | --- |
| A1 | 20 | Skip test |
| A2 | 10 | The journey from URL to pixels |
| A3 | 20 | HTML |
| A4 | 25 | CSS |
| A5 | 20 | The DOM and reading JavaScript |
| A6 | 20 | From data to HTML: uv, FastAPI, Jinja2 |
| A7 | 15 | Forms and query strings |
| A8 | 20 | DevTools |

---

## A1. Skip test (20 minutes)

Answer on paper. No searching. Guess if you must. The answers are at the end of this document in the section "A1 answer key".

1. A FastAPI route returns a rendered page. What does the browser receive?
2. What is the DOM?
3. `<p>one<p>two`: how many paragraph elements result, and does the browser raise an error?
4. Which of these are block elements by default: `p`, `span`, `div`, `strong`, `a`?
5. Which tag fits a self-contained card or chat message? Which fits the single main content of a page?
6. `#sidebar .item { color: blue; }` and, later in the file, `.item.active { color: red; }`. An element `<span class="item active">` sits inside `#sidebar`. What colour is its text?
7. `.a { color: red; }` then `.a { color: blue; }`, same element. Which wins?
8. `width: 200px; padding: 10px; border: 5px solid black;` What is the rendered width of the box with default sizing? With `box-sizing: border-box`?
9. Why is `element.innerHTML = userText` dangerous? What do you call instead for plain text?
10. `el.onclick = f; el.onclick = g;` versus two separate `addEventListener("click", ...)` calls. What happens in each case?
11. What does `event.preventDefault()` do inside a form's `submit` handler?
12. A form with `method="get"` has fields `q=acme` and `status=inactive` and posts to `/search`. What URL does the browser go to? Where does the data go with `method="post"`?
13. What does `{% for r in rows %}x{% else %}none{% endfor %}` print when `rows` is empty?
14. In Chrome DevTools, which Network tab shows query-string and form data? Which checkbox keeps requests when the page reloads?

**Scoring.** Mark each answer right or wrong, then look up your blocks:

| Block | Questions | You may skip it if |
| --- | --- | --- |
| A2 | 1, 2 | both right, and you can explain them aloud |
| A3 | 3, 4, 5 | all three right, and you can explain them aloud |
| A4 | 6, 7, 8 | all three right, and you can explain them aloud |
| A5 | 9, 10, 11 | all three right, and you can explain them aloud |
| A6 | 13 | **never skip**: you need the project for Module B |
| A7 | 12 | right, and you can explain it aloud |
| A8 | 14 | right, and you can explain it aloud |

Time you save goes to the Day 1 mock API block. Most people starting from zero get about four right. That is a normal start, not a problem.

---

## A2. The journey from URL to pixels (10 minutes)

### Predict
You type `http://localhost:8000/page` and press Enter. List, in order, what happens until you see a page. Do not look ahead. Aim for six steps.

### Mental model

```
 1. You type a URL.
 2. The browser sends an HTTP request.          <- you know this: it is what FastAPI receives
 3. The server sends an HTTP response:           <- you know this too: status, headers, body
    a status line, headers, and a body of text.
 4. If the body is HTML, the browser PARSES it
    into a tree of objects: the DOM.
 5. The browser applies the style rules (CSS),
    works out the boxes, and PAINTS pixels.
 6. Scripts (JavaScript) can change the tree
    afterwards. The browser repaints.
```

Steps 2 and 3 are the half you already write every day. When your route does `return templates.TemplateResponse(...)`, you are producing step 3. The browser is an HTTP client that also knows how to draw. That is the entire mystery.

**An analogy.** A building project. The HTML is the blueprint. The DOM is the building the crew builds from it. The CSS is the paint and furniture. The JavaScript is a person who moves a wall after everyone has moved in.

> **Keynote.** Everything you see in a browser began as text from a server, or was changed afterwards by a script. This is why HTMX works. In Module B you will see that it simply asks the server for a small piece of HTML and drops it into the tree.

> **Where you will use this.** Every Board screen is step 3 (your server sends HTML) followed by steps 4 to 6. Module B shrinks step 3 to small pieces of HTML.

### Build: watch step 3 with your own eyes

Make the folder `labs/A2/` and type this file.

```html
<!-- file: A2/hello.html -->
<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>Hello</title></head>
<body><p>Hello from a file the server sent.</p></body>
</html>
```

In a terminal, inside `labs/A2/`, start Python's built-in web server. It needs nothing installed.

```
python3 -m http.server 8000 --bind 127.0.0.1
```

In a second terminal, ask for the page the way a browser would, but with curl, which prints the raw response:

```
curl -i http://127.0.0.1:8000/hello.html
```

You will see something like this. Your dates and Python version will differ.

```
HTTP/1.0 200 OK
Server: SimpleHTTP/0.6 Python/3.12.3
Date: Sat, 21 Nov 2026 06:11:17 GMT
Content-type: text/html
Content-Length: 152
Last-Modified: Sat, 21 Nov 2026 06:11:16 GMT

<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>Hello</title></head>
<body><p>Hello from a file the server sent.</p></body>
</html>
```

Read it like a server engineer. The first line is the **status line**. The lines down to the blank line are **headers**. Everything after the blank line is the **body**. The header `Content-type: text/html` is what tells the browser "treat this body as a web page". Now open `http://127.0.0.1:8000/hello.html` in Chrome. The browser fetched the same bytes and turned them into a page.

### Break it
1. Ask for a file that does not exist: `curl -i http://127.0.0.1:8000/nope.html`. The first line becomes `HTTP/1.0 404 File not found`.
2. Stop the server with Ctrl+C, then run the first curl again. You get `curl: (7) Failed to connect to 127.0.0.1 port 8000 ... Couldn't connect to server`. Nothing answered at step 2, so there was never a step 3.

### Explain
Say aloud, without notes: what are the six steps, and which two do you already write?

### Recall
1. What are the three parts of an HTTP response?
2. Which header tells the browser the body is a web page?
3. What is the browser building in step 4?
4. In which step can JavaScript change the page?

<details><summary>Answers</summary>

1. Status line, headers, body. 2. `Content-type` (the value is `text/html`). 3. The DOM, a tree of objects. 4. Step 6, after the page is built.
</details>

> **Trivia.** In March 1989 Tim Berners-Lee wrote a proposal for sharing documents at CERN, and his boss wrote on it "Vague, but exciting" (CERN archive). The first web page address was `http://info.cern.ch/hypertext/WWW/TheProject.html` (CERN). The W3C says HTML "was conceived as a very simple solution, matched with a very simple network protocol HTTP". Sources are in "Further reading".

---

## A3. HTML (20 minutes)

### Predict
Look at this and write down how many paragraph elements the browser will create, and whether it will complain:

```
<p>One<p>Two<p>Three
```

### Mental model
HTML is a **tree written as text**. You know this shape: it is a nested dictionary.

```
<body>                          body
  <main>                         └─ main
    <article>                          └─ article
      <h3>Title</h3>                         ├─ h3 ── "Title"
      <p>Votes: 14</p>                       └─ p  ── "Votes: 14"
    </article>
  </main>
</body>
```

- An **element** is a start tag, some content, and an end tag: `<p>Votes: 14</p>`.
- A **tag** is the angle-bracket marker. Think of it as the **type** of thing: a paragraph, a link, an image.
- An **attribute** is a `name="value"` pair inside the start tag. Think of it as a **field on one instance**: this link, going to this address. `<a href="/entries">` is the type `a` with the field `href` set.
- A **boolean attribute** means true when it is present: `<input required>`.
- A **void element** has no content and no end tag, because nothing could ever go inside it: `<img>`, `<input>`, `<br>`.

**Why a tree?** Because a tree needs clean nesting. Every child must be closed before its parent closes. If two tags overlap, the shape is not a tree, and the browser cannot store it. It will not tell you. It will quietly repair it. You will see this in "Break it".

**Block and inline.** Some elements stack, some flow. `p`, `div`, `article`, `h1` to `h6` are **block**: each starts on a new line and takes the full width, like paragraphs in a book. `span`, `a`, `strong` are **inline**: they flow along the line like words in a sentence.

**Semantic tags.** A `div` says nothing about its content. These tags say what the content is: `header`, `nav`, `main` (use one per page), `article`, `section`, `aside`, `footer`. To choose `article`, ask: **if I lifted this out and put it alone on a page, would it still make sense?** A news story: yes. A product card: yes. A recipe: yes. A single chat message: yes. A lone menu item: no, it needs its menu.

Why does this matter? Tools such as screen readers read the structure of a page, not its looks. MDN's accessibility guide explains how semantic elements help (link in "Further reading"). Read it after this module. For now, the rule is simple: pick the specific tag when one fits.

### Build
Make `labs/A3/` and type this page by hand. It is the practice version of the Board's page.

```html
<!-- file: A3/page.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Review Board (practice page)</title>
</head>
<body>
  <header>
    <h1>Review Board</h1>
    <nav>
      <a href="#entries">Entries</a>
      <a href="#about">About</a>
    </nav>
  </header>
  <main>
    <section id="entries">
      <h2>Entries waiting for a decision</h2>
      <article>
        <h3>Weekly prescriptions for Product A in Q3</h3>
        <p>Votes: 14. Status: waiting.</p>
      </article>
      <article>
        <h3>Market share by region</h3>
        <p>Votes: 3. Status: active.</p>
      </article>
    </section>
  </main>
  <footer>
    <p>Practice page. Not real data.</p>
  </footer>
</body>
</html>
```

Open it by double-clicking the file. Now your first look inside the browser: **right-click the page, choose Inspect, and click the Elements tab.** Elements shows the **live tree**, not your file. Move your mouse over each line and watch the page highlight the matching box. Click the little triangles to fold and unfold branches. This is the tree from the diagram, made visible.

**Reading the skeleton.** `<!DOCTYPE html>` tells the browser to read the page as modern HTML (without it, browsers fall back to an old compatibility mode called quirks mode). `lang="en"` tells tools such as screen readers which language the text is in. `<meta charset="UTF-8">` says how the text is encoded, so accented and non-English characters show correctly. `<title>` is the text on the browser tab, not on the page. `href="#entries"` jumps to the element whose `id` is `entries` on the same page.

Be able to say why each tag is that tag and not a `div`. Do this before moving on.

### Break it
Type a second file, `labs/A3/broken.html`. It contains two mistakes.

```html
<!-- file: A3/broken.html -->
<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>Broken on purpose</title></head>
<body>
  <p id="one">First paragraph, never closed.
  <p id="two">Second paragraph, never closed.
  <p id="three"><strong>Overlap</p></strong>
</body>
</html>
```

**Predict:** how many paragraphs, and what does the page show? Now open it, then inspect it. In Elements you will find three `p` elements side by side (siblings, not nested), and the `strong` sits inside `#three`. The browser raised no error and the page looks fine. The source file is wrong, but the live tree is valid. That is the danger: **the browser repairs HTML silently, so you cannot count on an error to find your mistakes.** You find them by reading the tree in Elements.

Why is HTML forgiving? Because the early web was full of sloppy pages, and a browser that refused to show them would have lost to one that did. Forgiveness stayed. (This is a common explanation. I could not find a primary source for it, so treat it as a story that helps you remember, not as history.)

### Explain
Why can two overlapping tags never exist in the DOM? Use the word "tree".

### Recall
1. What is the difference between a tag and an attribute? Use "type" and "instance".
2. Name two block and two inline elements.
3. What is the test for `article`?
4. Why does a void element have no end tag?
5. Where do you look to see what the browser really built?

<details><summary>Answers</summary>

1. The tag is the type (a link). The attribute is a field on one instance (this link's `href`). 2. Block: `p`, `div`. Inline: `span`, `strong`. 3. Would it still make sense if lifted out and placed alone? 4. Nothing can go inside it, so an end tag would mean nothing. 5. The Elements tab.
</details>

> **Keynote.** Choose the specific tag over `div` when one fits, and read the live tree in Elements. The browser will never warn you.

> **Where you will use this.** The Board's tabs, table and drawer are all elements in this tree. In every later module you will be asked to read a piece of markup and say what it is.

**Exercises for this block:** E1, E2, E3 (near the end of this document).

---

## A4. CSS (25 minutes)

### Predict
Two rules target the same element. Which colour does the text get? Write your answer, and a reason, before you read on.

```css
#sidebar .item { color: blue; }
.item.active   { color: red; }
```
The element is `<p class="item active">` inside `<div id="sidebar">`. The red rule comes later.

### Mental model

**A rule has two halves:** a **selector** (which elements) and **declarations** (what to do). `p { color: red; }` means: every `p`, make the text red. A selector is a `WHERE` clause over the tree.

| Selector | Picks |
| --- | --- |
| `p` | every `p` element |
| `.item` | every element with `class="item"` |
| `#sidebar` | the element with `id="sidebar"` |
| `#sidebar .item` | any `.item` somewhere inside `#sidebar` |
| `.item.active` | an element that has both classes |
| `[data-role="user"]` | an element with that attribute value |
| `a:hover` | an `a` while the mouse is over it |

**When two rules fight, the browser scores them.** This score is called **specificity**:

| What the selector uses | Points |
| --- | --- |
| An inline `style="..."` attribute | 1000 |
| An ID (`#id`) | 100 |
| A class, an attribute, or a pseudo-class, which is a state such as `:hover` (`.item`, `[x]`, `:hover`) | 10 |
| An element name (`p`, `div`) | 1 |

Highest total wins. If the totals tie, the **later** rule wins. How far the element sits down the tree does not matter. So `#sidebar .item` scores 100 + 10 = **110**, and `.item.active` scores 10 + 10 = **20**. Blue wins, even though red came later. A tie only happens when scores are equal.

An imperfect analogy: it is like FastAPI route matching, where a more specific path should win. The difference is that in CSS the order of the file matters only when the scores tie.

**The box model.** Every element is a rectangle made of four layers, like a framed picture:

```
┌───────────────────────────────┐
│ margin   (wall space around)  │
│  ┌─────────────────────────┐  │
│  │ border   (the frame)    │  │
│  │  ┌───────────────────┐  │  │
│  │  │ padding (the mat) │  │  │
│  │  │  ┌─────────────┐  │  │  │
│  │  │  │   content   │  │  │  │
│  │  │  │ (the picture)│ │  │  │
│  │  │  └─────────────┘  │  │  │
│  │  └───────────────────┘  │  │
│  └─────────────────────────┘  │
└───────────────────────────────┘
```

**The trap.** By default, `width` sets only the **content**. Padding and border are added on top. So `width: 200px; padding: 10px; border: 5px solid` renders **200 + 10 + 10 + 5 + 5 = 230px** wide. Margin sits outside the box and never changes the box's own width. With `box-sizing: border-box`, `width` means the whole box up to the border, so the same box renders **200px**. The reset almost everyone uses:

```css
*, *::before, *::after { box-sizing: border-box; }
```

(`::before` and `::after` are extra boxes the browser can generate around an element. The reset covers them so everything is measured the same way.)

`display` has two values to know now: `block` (full width, new line) and `inline` (flows). `flex` and `grid` arrive in Module D.

### Build
Make `labs/A4/`. Type the box lab first.

```html
<!-- file: A4/box.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Box model lab</title>
  <style>
    body { margin: 0; }
    .box { width: 200px; padding: 10px; border: 5px solid black; margin: 20px; background: #eee; }
    #b { box-sizing: border-box; }
  </style>
</head>
<body>
  <div class="box" id="a">Box A: default sizing</div>
  <div class="box" id="b">Box B: border-box</div>
</body>
</html>
```

**Predict** the width of A and of B. Then open the page and the **Console** (right-click, Inspect, Console tab). Type `document.getElementById("a").offsetWidth`, then the same for `"b"`. `offsetWidth` is the width of the whole box up to the border. You get 230 and 200.

Now see the layers. Right-click Box A, choose Inspect, and open the **Styles** tab. The **Box Model** diagram (click **Show sidebar** in the Styles tab if you cannot see it) shows content, padding, border and margin as nested boxes with the real numbers. Hover over padding in that diagram and the page highlights it. Double-click a number to change it and watch the box move. The **Computed** tab beside Styles lists the final value of every property.

Now the cascade lab.

```html
<!-- file: A4/cascade.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Cascade lab</title>
  <style>
    #sidebar .item { color: blue; }
    .item.active { color: red; }
    .tie { color: green; }
    .tie { color: purple; }
  </style>
</head>
<body>
  <div id="sidebar">
    <p class="item active" id="fight">Which colour am I?</p>
  </div>
  <p class="tie" id="tie">And me?</p>
</body>
</html>
```

The first paragraph is blue. The second is purple (equal score, later rule wins). Open Inspect, click the "Which colour am I?" line, and look at the **Styles** pane: it lists every rule that applies, and a declaration that lost is **crossed out**. Hover over a selector and DevTools shows a tooltip with its specificity. **Never guess at a style fight. Read which rule won.**

### Break it
You want the active item to be red. The tempting fixes are wrong: moving the rule later does nothing (110 still beats 20), and `!important` is a sledgehammer that causes the next fight. Two clean fixes: raise the red rule to match, or lower the blue rule. Copy `cascade.html` to `cascade_fixed.html`, change the rules as shown below, and confirm the text turns red.

```html
<!-- file: A4/cascade_fixed.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Cascade lab, fixed</title>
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

`#sidebar .item.active` scores 100 + 10 + 10 = 120, which beats 110.

### Explain
Say aloud how the browser decides between two rules. Use the words "score" and "later".

### Recall
1. Give the four specificity weights.
2. What is the rendered width of `width:300px; padding:24px; border:1px solid` with default sizing?
3. What does `margin` add to a box's own width?
4. Which line makes `width` mean the whole box?
5. Where do you look to see which rule won?

<details><summary>Answers</summary>

1. 1000, 100, 10, 1. 2. 300 + 48 + 2 = 350px. 3. Nothing. 4. `box-sizing: border-box`. 5. The Styles pane (a declaration that lost is crossed out).
</details>

> **Keynote.** A selector's power is a score, not a distance. Read the Styles pane instead of guessing.

> **Where you will use this.** Tailwind (Module D) and daisyUI (Module E) are CSS rules with short names. The box model explains why a card is wider than you set it, and specificity explains why a theme colour sometimes does not apply (DoD 12).

> **Out of scope, only named.** `!important`, `@layer`, margin collapsing, `inline-block`. You will meet them if you need them.

**Exercises for this block:** E4, E5, E6.

---

## A5. The DOM and reading JavaScript (20 minutes)

### Predict
A script adds a second `<li>` to a list after the page loads. Does the file on disk change? Does the page change? What does Elements show?

### Mental model
When the browser parses your HTML it builds the **DOM**: a live tree of objects. "Live" matters. Your file is only the starting text. After that, scripts can add, remove and change nodes, and the browser redraws. This is the same move as `json.loads`: text in, a nested object out, which you then change in memory.

An **event** is a notification the browser sends when something happens: a click, a key press, a form submit. A **listener** is a function you register to run when it arrives. Same idea as a callback fired by something outside your code.

**How much JavaScript you need.** You will read far more than you write. HTMX and Alpine replace most of it. You must be able to read a short script, so here is the whole vocabulary of this module:

| You read | It means |
| --- | --- |
| `const x = 5;` | a name that is set once |
| `(event) => { ... }` | a small function, like a Python `lambda` that may have several lines |
| `"text" + variable` | joining strings |
| `if (a === null) { return; }` | a check; `return` leaves the function |
| `console.log(x)` | print to the Console |
| `document.querySelector(".m")` | the **first** element matching that selector |
| `document.querySelectorAll(".m")` | **all** matches, as a list-like `NodeList` |
| `el.textContent = "hi"` | set plain text |
| `el.addEventListener("click", fn)` | run `fn` on each click |
| `event.target` | the exact element that was clicked |
| `event.preventDefault()` | cancel the browser's default action |
| `event.target.closest("li")` | start at the clicked element and walk up the tree to the nearest `li` (or `null` if there is none) |
| `item.dataset.id` | the value of the attribute `data-id` on that element |
| `typeof x` | the kind of thing `x` is, as text (for example `"function"` or `"undefined"`) |
| `'...'` or `"..."` | a string; a backslash before a quote (as in `\'`) keeps that quote inside the string |

**Two facts that save you from real bugs:**
- `textContent` sets text. `innerHTML` sets **markup**, which the browser parses. If the markup came from a user, it can carry code. This is an XSS (cross-site scripting) hole.
- `addEventListener` stacks handlers. Assigning `el.onclick = f` twice keeps only the last one.

### Build
Make `labs/A5/` and type two files. The script lives in its **own file**, not inside the page. Your real dashboard will forbid inline scripts (you will see why in "Break it, round 2").

```html
<!-- file: A5/events.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Events lab</title>
</head>
<body>
  <h1>Events lab</h1>
  <ul id="entries">
    <li data-id="1">Weekly prescriptions for Product A</li>
    <li data-id="2">Market share by region</li>
    <li data-id="3">Refill rate by month</li>
  </ul>
  <p>Last clicked: <span id="last">nothing yet</span></p>
  <a id="docs" href="https://example.com/">A link we will stop from navigating</a>
  <hr>
  <button id="as-text">Show hostile text as text</button>
  <button id="as-html">Show hostile text as HTML (unsafe)</button>
  <div id="out"></div>
  <script src="app.js"></script>
</body>
</html>
```

```js
// file: A5/app.js
const list = document.querySelector("#entries");
const last = document.querySelector("#last");

list.addEventListener("click", (event) => {
  const item = event.target.closest("li");
  if (item === null) {
    return;
  }
  last.textContent = "entry " + item.dataset.id;
});

document.querySelector("#docs").addEventListener("click", (event) => {
  event.preventDefault();
  last.textContent = "link click stopped";
});

const untrusted = '<img src=x onerror="document.title = \'pwned\'">';
const out = document.querySelector("#out");

document.querySelector("#as-text").addEventListener("click", () => {
  out.textContent = untrusted;
});

document.querySelector("#as-html").addEventListener("click", () => {
  out.innerHTML = untrusted;
});
```

**Read `app.js` aloud, top to bottom.** The first two lines grab two elements and give them names. The first listener is attached to the `ul`: when a click arrives, find the `li` the click started in. If there is none (you clicked the gap between items), `return` and do nothing. Otherwise write the entry's id into the page. The second listener cancels the link's default navigation and writes a message. `untrusted` is a string holding an `<img>` tag with an `onerror` attribute, standing in for hostile text typed by a user. The last two listeners put that same string on the page in two different ways.

**Console first.** Open `events.html`, open Inspect, click the **Console** tab, and type these one at a time. Predict each answer before you press Enter:

```
document.querySelectorAll("li").length
document.querySelector("li").textContent
typeof document.querySelector("li").forEach
typeof document.querySelectorAll("li").forEach
```
You get `3`, the first entry's text, `"undefined"` and `"function"`. The third line shows why `querySelector(...).forEach` fails: it returns one element, not a list.

**Now the page.** Click the entries: the "Last clicked" line shows which one. **One listener is on the `ul`, not one per `li`.** The click bubbles up from the `li` to the `ul`, and `event.target` tells you which `li` it started at. This is called delegation. It also keeps working when HTMX later replaces the list items. Click the link: it does not navigate, because `preventDefault()` cancelled the default action.

### Break it
Click **"Show hostile text as text"**. The strange string appears as ordinary text and the browser tab title does not change. Now click **"Show hostile text as HTML (unsafe)"**. Watch the tab title: it becomes `pwned`. The "text" was parsed as an `<img>` tag whose `onerror` ran code. Your server never sent that script. You let user text become markup.

**The fix is one word:** use `textContent` for user text. Jinja2 does the same for you on the server, which you will meet in A6.

### Break it, round 2 (optional, 5 minutes)
Your real dashboard will send a **Content-Security-Policy** (CSP): a header that tells the browser what code it may run. A strict one forbids inline script. Try it. This file serves the same folder with a strict CSP, using only the standard library.

```python
# file: A5/csp_demo.py
"""Serve this folder with a strict Content-Security-Policy. Standard library only.

Run:  python3 csp_demo.py   then open http://127.0.0.1:8765/events.html
"""
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765


class StrictHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Content-Security-Policy", "default-src 'self'")
        super().end_headers()


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", PORT), StrictHandler).serve_forever()
```

Open the page and repeat the two buttons. The external `app.js` still works (the clicks are handled). But the hostile `onerror` is blocked, and the title does not change. A CSP is a **second line of defence**, not a replacement for `textContent`. This is also why every example in this course puts JavaScript in an external file: an inline `<script>` or an `onclick="..."` attribute is blocked by a strict policy.

### Explain
Why does the page you see differ from the file on disk? Use the words "live" and "tree".

### Recall
1. What does `querySelector` return, and what does `querySelectorAll` return?
2. Why is `innerHTML` with user text dangerous?
3. What does `event.target` tell you in a listener on a parent?
4. What happens if you assign `onclick` twice?
5. What does `preventDefault()` do on a link or a form?

<details><summary>Answers</summary>

1. One element (the first match); a list of all matches. 2. The text is parsed as markup, so it can carry script or event handlers (XSS). 3. The exact element the event started on. 4. Only the second handler remains. 5. It cancels the browser's default action (following the link, submitting the form).
</details>

> **Keynote.** The tree is live. Behavior lives in files, attached by listeners. User text goes in with `textContent`.

> **Where you will use this.** Alpine's `@click` and HTMX's `hx-trigger` are these same events, written inside the HTML (you will confirm this in Modules B and C). The Board's reason dialog (DoD 6) is a listener at work. The `textContent` rule is why every value on the Board must be escaped.

**Exercises for this block:** E7, E8.

---

## A6. From data to HTML: uv, FastAPI, Jinja2 (20 minutes)

### Predict
You have a Python list of dictionaries and you want an HTML table. Describe how you would build it without a template. What goes wrong when a value contains `<`?

### Mental model
Building HTML by gluing strings together is slow and unsafe. A **template** is HTML with holes. The **context** is the dictionary of data you pour in. A template is an f-string with structure. The server renders the template with the context and returns the finished HTML as the response body: step 3 of the journey.

**Jinja2 in one table.** This is everything you need today:

| You write | It does |
| --- | --- |
| `{{ entry.question }}` | prints a value (a missing one prints nothing, no error) |
| `{{ entries \| length }}` | a **filter**: transforms the value (`length`, `upper`, `title`, `default`, `join`) |
| `{% for e in entries %} ... {% else %} ... {% endfor %}` | a loop; the `else` part runs when the list is empty |
| `{% if x == "a" %} ... {% endif %}` | a condition |
| `{% extends "base.html" %}` and `{% block name %}` | a child page fills named holes in a parent layout |
| `{% macro badge(s) %} ... {% endmacro %}` | a reusable function; import it with `{% from "macros.html" import badge %}` |
| `{% include "_row.html" %}` | pastes another template here, with the same variables |

**Autoescape: the important part.** When a value contains `<b>`, you want to see the characters `<b>`, not bold text, and certainly not running code. **Autoescape** turns `<` into `&lt;` for you. Two facts decide whether you are protected:

1. A bare Jinja2 `Environment()` has autoescape **off**.
2. FastAPI's `Jinja2Templates(directory=...)` builds its environment with `select_autoescape()`, which turns escaping on **by file extension**. `.html` is escaped. `.txt` and `.jinja` are **not**. So **name your templates `.html`.** Your LKIF design document says "autoescape stays on". This is the reason the name matters.

### Build

**Pre-flight (two minutes).** Check these in a terminal. Do not paste your token anywhere.

```
uv --version
test -n "$JF_ARTIFACTORY_EMAIL" && echo "email is set" || echo "email NOT set"
test -n "$JF_ARTIFACTORY_TOKEN" && echo "token is set" || echo "token NOT set"
export UV_INDEX_LILLY_USERNAME="$JF_ARTIFACTORY_EMAIL"
export UV_INDEX_LILLY_PASSWORD="$JF_ARTIFACTORY_TOKEN"
```

The last two lines are how your AIA project passes Artifactory credentials to `uv`, without ever writing them in a file. If anything above is missing, stop and fix it first. Everything in this course installs through your Lilly Artifactory index, never straight from PyPI.

**The project.** Make `Python-UI-Course/board/`. This is the tightest block, and `uv sync` also waits on the network, so if you run over, finish anyway. The settings file below is configuration, not the lesson, so you may **copy** it instead of typing it. Read every line and be able to say what it does. It follows your AIA and LKIF `pyproject.toml` files: same Artifactory index, `package = false` (this is an app, not a library), and a `dev` group for test tools. Type everything else.

```toml
# file: board/pyproject.toml [A6]
[project]
name = "lkif-review-board"
version = "0.1.0"
description = "Course capstone: the LKIF Review Board against a mock LKIF API."
requires-python = ">=3.11,<3.13"

dependencies = [
    "fastapi>=0.136.1,<0.137",
    "starlette>=1.3.1,<1.5",
    "uvicorn>=0.35.0",
    "httpx>=0.28.0",
    "jinja2>=3.1.6",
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

```
# file: board/.python-version [A6]
3.12
```

Also create an empty file `board/app/__init__.py`. Then install:

```
cd board
uv sync --group dev
```

`uv` reads the file, creates a `.venv` folder and a `uv.lock` file. Commit `uv.lock`; never commit credentials. Note that `jinja2` is a new dependency compared with LKIF, which is why it is listed with a version floor you should confirm in the lock.

Now the page layout, the macro, the row partial, and the page itself.

```html
<!-- file: board/app/templates/base.html [A6] -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{% block title %}Review Board{% endblock %}</title>
</head>
<body>
  <header><h1>Review Board</h1></header>
  <main>
    {% block content %}{% endblock %}
  </main>
</body>
</html>
```

```html
<!-- file: board/app/templates/macros.html [A6] -->
{% macro status_badge(status) %}
<span class="badge badge-{{ status }}">{{ status | upper }}</span>
{% endmacro %}
```

```html
<!-- file: board/app/templates/_row.html [A6] -->
{% from "macros.html" import status_badge %}
<tr>
  <td>{{ entry.question }}</td>
  <td>{{ entry.votes }}</td>
  <td>{{ status_badge(entry.status) }}</td>
</tr>
```

```html
<!-- file: board/app/templates/entries.html [A6] -->
{% extends "base.html" %}

{% block title %}Entries - Review Board{% endblock %}

{% block content %}
<h2>{{ entries | length }} entries</h2>
<table>
  <thead>
    <tr><th>Question</th><th>Votes</th><th>Status</th></tr>
  </thead>
  <tbody>
    {% for entry in entries %}
      {% include "_row.html" %}
    {% else %}
      <tr><td colspan="3">Nothing here yet.</td></tr>
    {% endfor %}
  </tbody>
</table>
{% endblock %}
```

Now the Python file. The status `inactive` means "waiting for a decision": your real LKIF API uses that exact word.

```python
# file: board/app/main.py [A6]
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=BASE_DIR / "templates")
app = FastAPI()

ENTRIES = [
    {"id": 1, "question": "Weekly prescriptions for Product A in Q3", "votes": 14, "status": "active"},
    {"id": 2, "question": "Market share by region", "votes": 3, "status": "inactive"},
    {"id": 3, "question": "Refill rate by month", "votes": 8, "status": "invalidated"},
]


@app.get("/")
async def entries_page(request: Request):
    return templates.TemplateResponse(request, "entries.html", {"entries": ENTRIES})
```

Read the last two lines like a senior engineer: the route is `async`, it takes the `request`, and `TemplateResponse(request, name, context)` returns the rendered page. Request comes first.

Run it from the `board/` folder, and open `http://127.0.0.1:8000/` in Chrome:

```
uv run uvicorn app.main:app --reload
```

You should see a table with three rows. Right-click, Inspect: the badges are there with their classes, and the page has the `header`, `main`, `table` structure from A3. You built a page from a Python list.

### Break it
**Round 1: see the escaping with your own eyes.** In `main.py`, change the first question to `"<b>bold?</b> Weekly prescriptions"`. Reload. The page shows the characters `<b>bold?</b>`, not bold text. Open Elements: the browser holds the escaped characters as text. Jinja2 escaped it for you because the template is named `.html`. Put the question back.

**Round 2: prove that the name matters.** Make `board/experiments/escape_experiment.py`. It uses Jinja2 directly, so it also runs without a server.

```python
# file: board/experiments/escape_experiment.py
"""Autoescape depends on the template's file name. Run: uv run python experiments/escape_experiment.py"""
import jinja2

TEMPLATES = {
    "card.html": "{{ text }}",
    "card.txt": "{{ text }}",
}
text = "<b>bold</b>"

plain = jinja2.Environment(loader=jinja2.DictLoader(TEMPLATES))
guarded = jinja2.Environment(loader=jinja2.DictLoader(TEMPLATES), autoescape=jinja2.select_autoescape())

print("plain   card.html:", plain.get_template("card.html").render(text=text))
print("guarded card.html:", guarded.get_template("card.html").render(text=text))
print("guarded card.txt :", guarded.get_template("card.txt").render(text=text))
```

**Predict the three lines, then run it.** You should see:

```
plain   card.html: <b>bold</b>
guarded card.html: &lt;b&gt;bold&lt;/b&gt;
guarded card.txt : <b>bold</b>
```

Same text, three results. A bare environment never escapes. A guarded one escapes `.html` and not `.txt`. A template named `.jinja` is also not escaped. So: name templates `.html`, and treat `|safe` (a filter that switches escaping off for one value) as dangerous.

### Explain
Say aloud: what are a template and a context, and why does a template file's name matter?

### Recall
1. In `TemplateResponse(request, name, context)`, what does each argument do?
2. What does `{% for %}...{% else %}...{% endfor %}` do with an empty list?
3. What is the difference between `extends` and `include`?
4. Which file extension turns on escaping with FastAPI's `Jinja2Templates`?
5. Where do your Artifactory credentials live?

<details><summary>Answers</summary>

1. The incoming request; the template file name; the dictionary of data. 2. The `else` part runs. 3. `extends` makes this page fill the blocks of a parent layout. `include` pastes a smaller template in, with the same variables. 4. `.html` (also `.htm` and `.xml`). 5. In environment variables (`UV_INDEX_LILLY_USERNAME` and `UV_INDEX_LILLY_PASSWORD`), never in a file.
</details>

> **Keynote.** A template named `.html` is escaped. A template named `.txt` is not. Check the file name before you blame Jinja2.

> **Where you will use this.** Every Board page is a template with a context. Module F adds one macro per field kind (DoD 5). The escaping rule is why your design document says autoescape stays on.

**Exercise for this block:** E9.

---

## A7. Forms and query strings (15 minutes)

### Predict
A page has a form with a text box named `q` and a button. You type `acme logistics` and press the button. Write down the URL the browser goes to. Now suppose the form uses `method="post"`. What does the URL look like?

### Mental model
A **query string** is the part of a URL after `?`: `name=value` pairs joined with `&`. Spaces are encoded as `+`, and an `&` inside a value is encoded as `%26`. A **form** collects fields and sends them in a request. Two methods matter:

| | GET | POST |
| --- | --- | --- |
| Meaning | "Give me this resource" | "Here is data for you to act on" |
| Where the data goes | In the URL, as a query string | In the request body |
| Body | Empty | The fields, form-encoded (`name=value&...`) |
| URL after submit | `/search?q=acme+logistics` | unchanged |
| Good for | Searches, filters, anything you want to bookmark or share | Actions that change something |

The server receives the data as a **string** and must parse it into key/value pairs. Frameworks hide this. In this block you will do it by hand once, so you know what they hide.

Why does this matter for your course project? The Board's filters will live in the URL. A reviewer will be able to send a colleague a link to exactly the filtered view. That is a GET form. HTMX forms are ordinary forms. Never put a password or anything sensitive in a GET form: it shows in the URL.

### Build
Start from your A6 `entries.html`. Two things change: a `status` dropdown built from a list goes above the table, and a reason form goes below it. The full finished file is shown so you can compare. Edit your file; do not retype all of it.

```html
<!-- file: board/app/templates/entries.html [A7] -->
{% extends "base.html" %}

{% block title %}Entries - Review Board{% endblock %}

{% block content %}
<h2>{{ entries | length }} entries</h2>

<form method="get" action="/">
  <label for="status">Status</label>
  <select id="status" name="status">
    {% for value, label in [("all", "All"), ("inactive", "Waiting"), ("active", "Active"), ("invalidated", "Invalidated")] %}
      <option value="{{ value }}" {% if value == status %}selected{% endif %}>{{ label }}</option>
    {% endfor %}
  </select>
  <button type="submit">Filter</button>
</form>

<table>
  <thead>
    <tr><th>Question</th><th>Votes</th><th>Status</th></tr>
  </thead>
  <tbody>
    {% for entry in entries %}
      {% include "_row.html" %}
    {% else %}
      <tr><td colspan="3">Nothing here yet.</td></tr>
    {% endfor %}
  </tbody>
</table>

<form method="post" action="/note">
  <label for="reason">Reason</label>
  <input id="reason" name="reason" required>
  <button type="submit">Send</button>
</form>
{% endblock %}
```

A page to show what the server received:

```html
<!-- file: board/app/templates/note.html [A7] -->
{% extends "base.html" %}

{% block content %}
<h2>Received</h2>
<p>Raw body: <code>{{ raw }}</code></p>
<p>Parsed reason: {{ reason }}</p>
<p><a href="/">Back</a></p>
{% endblock %}
```

Now edit `main.py`. Two things change: the home page reads the `status` query parameter, and a new route handles the POST. The finished file is shown so you can compare. The POST route reads the raw body and parses it with the standard library's `parse_qs`, which is exactly what a framework does for you.

```python
# file: board/app/main.py [A7]
from pathlib import Path
from urllib.parse import parse_qs

from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=BASE_DIR / "templates")
app = FastAPI()

ENTRIES = [
    {"id": 1, "question": "Weekly prescriptions for Product A in Q3", "votes": 14, "status": "active"},
    {"id": 2, "question": "Market share by region", "votes": 3, "status": "inactive"},
    {"id": 3, "question": "Refill rate by month", "votes": 8, "status": "invalidated"},
]


@app.get("/")
async def entries_page(request: Request):
    status = request.query_params.get("status", "all")
    shown = ENTRIES if status == "all" else [entry for entry in ENTRIES if entry["status"] == status]
    return templates.TemplateResponse(request, "entries.html", {"entries": shown, "status": status})


@app.post("/note")
async def note(request: Request):
    raw = (await request.body()).decode()
    fields = parse_qs(raw)
    reason = fields.get("reason", [""])[0]
    return templates.TemplateResponse(request, "note.html", {"reason": reason, "raw": raw})
```

(`uvicorn --reload` restarts for you. If it does not, stop and run it again.)

**Try both forms.** Choose "Waiting" and press Filter. Look at the address bar: `http://127.0.0.1:8000/?status=inactive`. The data is in the URL, and only one row is shown. Copy that URL into a new tab: you get the same filtered view. Now type `duplicate entry` into the reason box and press Send. The address bar shows `/note` with **no** query string, and the page prints the raw body: `reason=duplicate+entry`. The space became `+`.

### Break it
1. In the reason box, type `a&b` and send it. The raw body shows `reason=a%26b`, and the parsed reason is `a&b`. Without the encoding, the `&` would have split the value in two.
2. Open the filter form's URL by hand and add a made-up status: `http://127.0.0.1:8000/?status=banana`. You get the page with zero rows and the "Nothing here yet." row, because the `else` branch ran. Servers must handle strange input without crashing.

Two cautions from MDN: sensitive data does not belong in a GET form, and a form opened from a `file://` address does not carry the query string. That is why this lab runs on `http://127.0.0.1`.

### Explain
Say aloud: where does the data travel in GET and in POST, and what does the server receive?

### Recall
1. What does the browser put in the URL for a GET form with `q=acme logistics`?
2. Where does POST data travel?
3. What does `+` mean in a query string? What does `%26` mean?
4. Why will the Board put its filters in the URL?
5. Which Python function split the raw body into fields?

<details><summary>Answers</summary>

1. `?q=acme+logistics`. 2. In the request body, form-encoded, and the URL stays unchanged. 3. A space; an `&` character. 4. So a view can be bookmarked or shared as a link. 5. `parse_qs` from `urllib.parse`.
</details>

> **Keynote.** GET puts the data in the URL: shareable, bookmarkable. POST puts it in the body: for actions.

> **Where you will use this.** DoD 3 keeps the filter state in the URL, and HTMX's `hx-get` is a GET that updates part of a page instead of reloading it (you will confirm this in Module B). The reason box in DoD 6 is a POST.

**Exercise for this block:** E10.

---

## A8. DevTools (20 minutes)

### Predict
Your page "does nothing" when you click a button. List the three questions you would ask first. (Answer in the Keynote below.)

### Mental model
DevTools is your debugger for everything the browser does. You have already used two panels. Now the full set you need:

| Panel | Use it to |
| --- | --- |
| **Elements** | see and edit the live tree |
| **Styles / Computed** | Styles: the rules that apply (losers crossed out) and the Box Model diagram. Computed: the final value of each property |
| **Console** | read errors (red) and run JavaScript |
| **Network** | see every request and response |

In **Network**, each row is one request. Two default columns: **Status** (the HTTP code) and **Type**. Click a row to see its tabs: **Headers**, **Payload** (query-string parameters and form data), **Preview** (a basic rendering), **Response** (the raw body), **Initiator** (what caused it), **Timing**, and **Cookies**. Network is your server log, for the browser's side, with the bodies included.

### Build: a guided hunt on your own app
Start the app (`uv run uvicorn app.main:app --reload`). First edit `main.py`. Two changes: a helper `filter_entries` replaces the filtering line you wrote twice, and a new JSON route `/api/entries` is added for the hunt. The route requires a query parameter, so leaving it out is an error you can read. The finished file is shown so you can compare.

```python
# file: board/app/main.py [A8]
from pathlib import Path
from urllib.parse import parse_qs

from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=BASE_DIR / "templates")
app = FastAPI()

ENTRIES = [
    {"id": 1, "question": "Weekly prescriptions for Product A in Q3", "votes": 14, "status": "active"},
    {"id": 2, "question": "Market share by region", "votes": 3, "status": "inactive"},
    {"id": 3, "question": "Refill rate by month", "votes": 8, "status": "invalidated"},
]


def filter_entries(status: str) -> list[dict]:
    return ENTRIES if status == "all" else [entry for entry in ENTRIES if entry["status"] == status]


@app.get("/")
async def entries_page(request: Request):
    status = request.query_params.get("status", "all")
    return templates.TemplateResponse(request, "entries.html", {"entries": filter_entries(status), "status": status})


@app.post("/note")
async def note(request: Request):
    raw = (await request.body()).decode()
    fields = parse_qs(raw)
    reason = fields.get("reason", [""])[0]
    return templates.TemplateResponse(request, "note.html", {"reason": reason, "raw": raw})


@app.get("/api/entries")
async def api_entries(parent_agent: str, status: str = "all"):
    shown = filter_entries(status)
    return {"parent_agent": parent_agent, "count": len(shown), "entries": shown}
```

Now follow these steps in order. Do not skip any.

1. Open `http://127.0.0.1:8000/`. Open DevTools, click **Network**, and tick **Preserve log** (so rows survive page loads). Reload. Click the first row. In **Headers**, find the Request URL, the Request Method, and the Status Code (200). Find the response `content-type`: it should say `text/html`. Click **Response**: that is the raw HTML your template produced, exactly what `curl -i` showed you in A2. Click **Preview** to see the rendered version.
2. Use the status filter on the page. In Network, a new row appears. Click it and open **Payload**: you see `status` with the value you chose. That is the query string, parsed for you.
3. Send the reason form. Click its row (method POST). Open **Payload**: you see the form data, `reason`. This time the data is in the body, and the URL has no query.
4. Visit `http://127.0.0.1:8000/nope`. The row has status **404**. Open **Response**: a short JSON message that the page was not found.
5. Visit `http://127.0.0.1:8000/api/entries` with no query. The row has status **422**. Open **Response**: JSON with a `detail` that names the missing field `parent_agent`. Now visit `http://127.0.0.1:8000/api/entries?parent_agent=AIA`: status **200** and JSON with the entries. You just read a validation error without logs.
6. In **Console**, nothing should be red. If it is, read it first.

Handy later: right-click a Network row and choose **Edit and resend as fetch** to replay a request from the Console. The filter box above the rows narrows by URL text.

### Break it
Stop `uvicorn` (Ctrl+C). Reload the page. Chrome shows an error page, and the Network row shows a failure instead of an HTTP status code (the request never got an answer). Restart `uvicorn`. You can now tell "the server answered with an error" (a status code) from "nobody answered" (no status at all). That difference is the first thing to check every time.

### Explain
Say aloud: what does each of Headers, Payload, Response and Timing tell you?

### Recall
1. Which tab shows form data and query-string parameters?
2. Which checkbox keeps requests when a page reloads?
3. What status did the unknown path return? What status did the missing parameter return?
4. How can you tell "the server returned an error" from "the server was not running"?

<details><summary>Answers</summary>

1. Payload. 2. Preserve log. 3. 404; 422. 4. A status code means the server answered. A failure marker with no status code means nobody answered.
</details>

> **Keynote.** When something "does nothing", ask three things in Network: was a request sent? What status came back? What was in the response body? Then look at Console.

> **Where you will use this.** Every HTMX bug in Module B is found in Network: the request, its status, its payload, its response. The error messages in DoD 7 start from the status codes you read here.

**Exercise for this block:** E11.

---

## Module A checklist

You are ready for Module B when you can honestly say yes to all of these:

- [ ] I can write valid, nested HTML by hand with semantic tags, and say which elements are block and which inline.
- [ ] I can explain the path from URL to pixels, and where FastAPI sits in it.
- [ ] I can predict which of two CSS rules wins, and state the tie-break.
- [ ] I can predict a box's rendered width under `content-box` and `border-box`.
- [ ] I can read a 10-line script. I can explain `addEventListener`, `event.target`, `preventDefault`, and why `innerHTML` with user text is unsafe.
- [ ] I can use Elements, Styles, Console and Network (Headers, Payload, Response, Timing, Preserve log).
- [ ] I can explain GET versus POST and read a query string.
- [ ] I can read and write a Jinja2 template (variable, `for/else`, `if`, filter, `extends/block`, macro, `include`) and say when autoescape applies.
- [ ] I created the project with `uv` and ran a FastAPI route that renders a template.

If one box is empty, that is the one thing to fix before Module B. It is not a reason to redo the module.

---

## Exercises

Solutions are in `02_EXERCISES_AND_SOLUTIONS_A.md`. Try, read the hint, try again, then look.

| ID | Block | Level | Task | Hint |
| --- | --- | --- | --- | --- |
| E1 | A3 | Easy | Build a page with `header`, `main` and `footer`. Open it from disk. | Do not forget `<!DOCTYPE html>` and `lang`. |
| E2 | A3 | Easy | Predict, then check in Elements: how many children does `<body>` get from `<p>a<p>b<p>c`? | A `p` cannot contain another `p`. |
| E3 | A3 | Medium | Build a table of three entries (status, question, votes) with a header section and a body section. | Which tags separate the two sections? |
| E4 | A4 | Easy | Compute by hand the widths of three boxes, then confirm each with `offsetWidth` in the Console: (a) 200/10/5 default sizing, (b) same with border-box, (c) 300/24/1 default sizing. | Padding and border count on both sides. |
| E5 | A4 | Medium | Score these selectors, then test with colours: `p`, `.chip`, `#row-1`, `table tr td.num`, `.a.b:hover`. | Count IDs, classes and pseudo-classes, elements. |
| E6 | A4 | Hard | Make `.item.active` red without `!important` and without deleting the `#sidebar .item` rule. Find two ways. | You can raise one score or lower the other. |
| E7 | A5 | Medium | In the Console, change one `li`'s text with `textContent`. Then show the `innerHTML` problem and fix it. | The page `events.html` already has both buttons. |
| E8 | A5 | Medium | Write a listener on a `ul` that logs which `li` was clicked, and make a link not navigate. | `event.target` and `closest`. |
| E9 | A6 | Medium | Add a macro `votes_label(n)` to `macros.html` that prints `1 vote` for 1 and `N votes` otherwise. Use it in `_row.html`. | A macro can contain an `if`. |
| E10 | A7 | Medium | Use both forms against your app. Find both requests in Network, Payload. | Query in the URL, body for POST. |
| E11 | A8 | Hard | Trigger a 404 and a 422, and report the code and the response body from Network. | Visit a path that does not exist, then omit a required parameter. |

---

## Glossary

| Term | Plain meaning |
| --- | --- |
| HTTP | The request and response protocol between browser and server |
| Header | A name and value line sent before the body |
| Body | The content part of a request or response |
| HTML | The text format for a page's structure |
| Element, tag, attribute | A unit of the page; its marker; a field on it |
| Void element | An element with no content and no end tag |
| Block, inline | Stacks on its own line; flows inside a line |
| Semantic element | A tag that says what its content is |
| DOM | The live tree of objects the browser builds from HTML |
| CSS | The rules that style the tree |
| Selector | The part of a rule that picks elements |
| Specificity | The score deciding which of two rules wins |
| Cascade | The whole process of choosing the winning rule |
| Box model | Content, padding, border, margin |
| `box-sizing` | Whether `width` means just the content or the whole box |
| Event, listener | A notification from the browser; a function that handles it |
| Bubbling | An event travelling up from the element to its parents |
| Delegation | One listener on a parent handling its children |
| XSS | Running code that an attacker slipped in as text |
| CSP | A header telling the browser what code it may run |
| Query string | The `?name=value&...` part of a URL |
| URL-encoding | Rewriting spaces and special characters for a URL |
| Template, context | HTML with holes; the data poured in |
| Autoescape | Automatically turning `<` into `&lt;` |
| Macro, include, extends | A reusable template function; paste another template; fill a parent layout |
| `uv`, lockfile | The Python package manager your repos use; the file fixing exact versions |

---

## Further reading (verified sources)

- CERN, "A short history of the Web": https://home.cern/science/computing/the-birth-of-the-web/short-history-web/
- W3C, "Some early ideas for HTML": https://www.w3.org/MarkUp/historical
- MDN, "HTML: A good basis for accessibility": https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/HTML
- MDN, Specificity: https://developer.mozilla.org/en-US/docs/Web/CSS/Specificity
- MDN, `box-sizing`: https://developer.mozilla.org/en-US/docs/Web/CSS/box-sizing
- MDN, "Sending form data": https://developer.mozilla.org/docs/Learn/Forms/Sending_and_retrieving_form_data (MDN has moved its Learn pages over time; if the link redirects or fails, search the page title)
- Chrome DevTools, Network features reference: https://developer.chrome.com/docs/devtools/network/reference
- FastAPI, Templating reference: https://fastapi.tiangolo.com/reference/templating/

---

## A1 answer key

<details><summary>Open only after you have answered all 14</summary>

1. An HTTP response whose body is HTML text. The browser parses it.
2. The live in-memory tree the browser builds from the HTML.
3. Two paragraphs. No error: the parser repairs it.
4. `p` and `div`.
5. `article`; `main`.
6. Blue. `#sidebar .item` scores 110 and `.item.active` scores 20.
7. Blue. The scores are equal, so the later rule wins.
8. 230px with default sizing (200 + 10 + 10 + 5 + 5); 200px with `border-box`.
9. The text is parsed as markup, so it can carry script or event handlers (XSS). Use `textContent`.
10. With `onclick`, only `g` runs (the second assignment replaces the first). With two `addEventListener` calls, both run, in order.
11. It stops the browser's own navigation or page reload for that submit.
12. `/search?q=acme&status=inactive`. With `method="post"` the data goes in the request body and the URL stays `/search`.
13. `none`.
14. Payload. Preserve log.
</details>
