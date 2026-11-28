# Module B: HTMX
Day 1 | 240 minutes | comes after Module A (web basics), before Module C (Alpine)

You will learn one thing in this module: **how a page can ask your Python server for a small piece of HTML, and put that piece into itself, without reloading.**

That is all htmx does. We go slowly. Every idea starts with the smallest example. Then we make it a little harder. By the end you will build real patterns: live search, a table that updates one row, a box that checks for news every few seconds, and clear error messages.

---

## How this module works

**The six beats.** Each block has the same steps, as in Module A.

| Beat | What you do |
| --- | --- |
| **Predict** | Write down what you think will happen. Do it before you run anything. |
| **The idea** | A simple picture and a word you already know. |
| **Build** | You type small pieces of code. After each piece I tell you what you should see. |
| **Break it** | You break the code on purpose and read the result. |
| **Explain** | Say the idea aloud in your own words. |
| **Recall** | A few questions, no notes. |

**Five rules**
1. **Type the code.** Do not paste it. You may **copy** these, because they are not the lesson: the settings file (`pyproject.toml`), the data file (`data.py`), the stylesheet (`style.css`, CSS is Module D), the two "bench" files of the Errors lab in B8 (`routes_errors.py`, `lab_errors.html`) and the small files of the security lab in B9. Everything else: type it. When a block shows the whole `main.py` again, **only two lines are new** (one `import` and one `include_router`). Add those two lines; do not retype the file.
2. **Predict first.** A wrong guess teaches more than a right answer you were given.
3. **Look at the Network tab** (DevTools) every time you click. You will see exactly what the page sent and got back.
4. **Go in order.** Each block uses what the last one built.
5. **Stuck?** Read the "If something goes wrong" box. Then the hint. Then the solutions file `03_EXERCISES_AND_SOLUTIONS_B.md`.

**Words you will see a lot** (you will meet each one again, with a picture):
- **htmx**: a small JavaScript file. It reads special words (attributes) in your HTML and sends requests for you.
- **Request**: the page asks the server for something.
- **Response**: the server answers.
- **Fragment**: a small piece of HTML, not a whole page. Like one brick, not the whole wall.
- **Swap**: putting the new fragment into the page.

---

## Before you start

**Version and verification box**

| Item | Value |
| --- | --- |
| htmx | **2.0.11** (the file `htmx.min.js`, 52,182 bytes) |
| Python | 3.12 (your AIA and LKIF repos use it) |
| FastAPI | `>=0.136.1,<0.137` (your LKIF pin) |
| Browser | Google Chrome |
| New package | `python-multipart` (FastAPI needs it to read form fields) |

**What I ran, and what I did not.**
- Every HTML, CSS and JavaScript file in this module was taken out of this document and run in a real headless Chrome with the **real htmx 2.0.11 file**. The file matches the fingerprint printed in the official htmx docs.
- The FastAPI code ran against a small **stand-in** that I wrote to copy FastAPI's documented behaviour. **Real FastAPI, uvicorn and uv were not run.** You run them for real in this module. If something is different, tell me. That is useful for me.
- Time boxes are estimates. Write down how long each block really takes you.

### Setup: seven small steps (about 20 minutes)

You will make a new practice project called `htmx-lab`. Keep it separate from your Module A project.

**Step 1. Make the folders.** Open a terminal.

```
cd Python-UI-Course
mkdir htmx-lab
cd htmx-lab
mkdir -p app/templates app/static/vendor
touch app/__init__.py
```

What this did: `mkdir` makes folders. `-p` makes the folder and any missing parent folders. `touch` makes an empty file. The empty `__init__.py` tells Python that `app` is a package, so one file can import another.

**Step 2. Make the settings file.** This is the same style as your AIA and LKIF projects. It is configuration, not the lesson, so you may copy it. Read every line anyway.

```toml
# file: htmx-lab/pyproject.toml [B1]
[project]
name = "htmx-lab"
version = "0.1.0"
description = "Module B practice app: FastAPI and htmx."
requires-python = ">=3.11,<3.13"

dependencies = [
    "fastapi>=0.136.1,<0.137",
    "starlette>=1.3.1,<1.5",
    "uvicorn>=0.35.0",
    "httpx>=0.28.0",
    "jinja2>=3.1.6",
    "python-multipart>=0.0.20",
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
# file: htmx-lab/.python-version [B1]
3.12
```

Two lines are new compared with Module A. `python-multipart` lets FastAPI read the fields of an HTML form. FastAPI's own docs say: "To use forms, first install python-multipart". **It is a new package for you, so it goes through your approval process.** `jinja2` was new in Module A and is already approved if you did that step.

**Step 3. Check your Lilly package login.** Same as Module A. Do not paste your token anywhere.

```
test -n "$JF_ARTIFACTORY_EMAIL" && echo "email is set" || echo "email NOT set"
test -n "$JF_ARTIFACTORY_TOKEN" && echo "token is set" || echo "token NOT set"
export UV_INDEX_LILLY_USERNAME="$JF_ARTIFACTORY_EMAIL"
export UV_INDEX_LILLY_PASSWORD="$JF_ARTIFACTORY_TOKEN"
```

**Step 4. Install the packages.**

```
uv sync --group dev
```

`uv` reads `pyproject.toml`, makes a `.venv` folder and a `uv.lock` file. If it prints an error about login (401), fix Step 3. If it says it cannot find a package, tell me the package name.

**Step 5. Get the htmx file.** htmx is one JavaScript file. We keep our own copy, so our app does not depend on a website being online (the htmx docs themselves suggest you think twice before using a CDN in production). We also check the file's **fingerprint** (called a hash). A fingerprint is a short text made from the file's content. If one letter of the file changes, the fingerprint changes. The official htmx docs print the right fingerprint for 2.0.11. If yours matches, you have the real file.

```
curl -L -o app/static/vendor/htmx.min.js https://raw.githubusercontent.com/bigskysoftware/htmx/v2.0.11/dist/htmx.min.js
openssl dgst -sha384 -binary app/static/vendor/htmx.min.js | openssl base64 -A
```

The second command prints one line. It must be exactly this:

```
2OatzQy1H+Zd/IIrjr1TcuDGqLXeHhbooAyJY1KdQMKnr4LZ22k31GBLdYKHmVjg
```

The file should be 52,182 bytes (`wc -c app/static/vendor/htmx.min.js`). **If the line is different, delete the file and do not use it.** Download again. If your company network blocks that address, the htmx docs give another place (jsDelivr). Check the fingerprint the same way. **Please also ask your platform team that this download source is allowed.** I did not install anything on your machine and I used no package manager to get this file.

**Step 6. Type the first Python and HTML files.** They are in block B1 below.

**Step 7. Run the app.**

```
uv run uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/`. Stop the server any time with Ctrl+C.

> **If something goes wrong**
> - *The page says "Not Found" for a file under /static*: the file is missing or in the wrong folder. Check the path.
> - *`ModuleNotFoundError: No module named 'app'`*: you are not inside the `htmx-lab` folder. Run `pwd`.
> - *`TemplateNotFound`*: the template file name or folder is different from the one in the code. Names matter.
> - *The server says the address is already in use*: an old server is still running. Press Ctrl+C in that terminal.
> - *You changed a file and nothing changed*: refresh the page. If it still does not change, stop the server and start it again.

**Time map**

| Block | Minutes | Topic |
| --- | --- | --- |
| B0 | 10 | The map: one click through every layer |
| B1 | 25 | Why htmx exists |
| B2 | 30 | Requests: what is sent |
| B3 | 25 | Targets and swaps |
| B4 | 25 | Triggers and live search |
| B5 | 20 | The server side: one URL, two answers |
| B6 | 20 | Feedback and polling |
| B7 | 25 | Updating several places |
| B8 | 30 | Errors |
| B9 | 15 | htmx 4, security, vendoring |
| B10 | 15 | Review and your ticket |

---

## B0. The map: one click through every layer (10 minutes)

### Predict
You press a button on a web page. The page changes, but it does not reload. List what you think happened, in order. Aim for five steps.

### The idea
Think of a restaurant.
- You (the browser) sit at a table.
- You tell the waiter (htmx) what you want.
- The waiter walks to the kitchen (the FastAPI route).
- The kitchen makes a small dish (a Jinja template makes a fragment of HTML).
- The waiter puts the dish on your table (htmx swaps the fragment into the page).

You never leave your table. The restaurant is not rebuilt. Only one dish arrives.

```
 1. You press a button. The button has special words in it:
        <button hx-post="/entries/2/approve" hx-target="closest tr">     (HTML)
 2. htmx reads those words and sends a request to the server:
        POST /entries/2/approve          header  HX-Request: true         (HTTP)
 3. A FastAPI route receives it. It changes some data.                    (Python)
 4. The route asks a Jinja template to make a small piece of HTML.        (Jinja2)
 5. The server answers: 200 OK, and the small piece of HTML.              (HTTP)
 6. htmx puts that piece into the page, where you said.                   (htmx)
 7. CSS decides how it looks. JavaScript can react to it.                 (CSS, JS)
```

You already know steps 2 to 5 from Module A. They are just a request and a response. **The only new thing in this module is step 1 and step 6: the words in the HTML, and the swap.**

> **Keynote.** htmx = "read the words in the HTML, send the request, put the answer where I said."

> **Where you will use this.** Most screens of your Review Board follow this seven-step path. In later modules we add Alpine (small client behaviour), Tailwind and daisyUI (the look).

---

## B1. Why htmx exists (25 minutes)

### What you will learn
Why htmx exists, and how a click can ask the server for a small piece of HTML.

### Predict
A normal link `<a href="/blog">` sends a request when you click. What happens to the **whole page**? Write your answer. (You learned it in Module A: it is replaced.)

### The idea
Plain HTML has two ways to ask the server for something: a **link** and a **form**. Both have two limits:
1. They replace the **whole page**.
2. Only a link or a form can do it, and only on a click or a submit.

htmx removes those limits. Its own docs say it like this: now any element can send a request, any event can trigger it, any HTTP method can be used, and any element can be the one that changes.

First we do it **by hand**, with plain JavaScript (Module A skills). Then with htmx. You will see that htmx is a short name for the same work.

### Build, step 1: the smallest app

Type these files. First, a helper that every route will use. It tells FastAPI where the `templates` folder is.

```python
# file: htmx-lab/app/templating.py [B1]
from pathlib import Path

from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=BASE_DIR / "templates")
```

What each part does: `Path(__file__)` is this file's own address. `.resolve().parent` is the folder it sits in (`app`). `Jinja2Templates(directory=...)` makes the object that turns template files into HTML. We make it once, here, and import it where we need it.

Now the routes for this block. A **router** is a small group of routes, like one chapter of a book. FastAPI's own docs call it a "mini FastAPI".

```python
# file: htmx-lab/app/routes_hello.py [B1]
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from app.templating import templates

router = APIRouter()


@router.get("/")
async def home(request: Request):
    return templates.TemplateResponse(request, "index.html")


@router.get("/hello", response_class=HTMLResponse)
async def hello_html():
    return "<p>Hello from the server.</p>"


@router.get("/api/hello")
async def hello_json():
    return {"message": "Hello from the server."}
```

Read it slowly:
- `@router.get("/")` means: when the browser asks `GET /`, run the function under it.
- `home` returns a whole page made from the template `index.html`.
- `hello_html` returns a **fragment**: just one `<p>`. `response_class=HTMLResponse` tells FastAPI "this is HTML, not JSON".
- `hello_json` returns a dictionary. FastAPI turns it into **JSON**. JSON is for programs. We will use it only to compare.

Now the main file. It makes the app, shares the `static` folder, and plugs the router in.

```python
# file: htmx-lab/app/main.py [B1]
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes_hello import router as hello_router
from app.templating import BASE_DIR

app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
app.include_router(hello_router)
```

`app.mount("/static", ...)` means: any address that starts with `/static` is served from the `static` folder. That is where your htmx file lives.

Now the page. `base.html` is the frame that every page shares. It loads the htmx file.

```html
<!-- file: htmx-lab/app/templates/base.html [B1] -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{% block title %}htmx lab{% endblock %}</title>
  <link rel="stylesheet" href="/static/style.css">
  <script src="/static/vendor/htmx.min.js"></script>
</head>
<body>
  <header><a href="/">htmx lab</a></header>
  <main>
    {% block content %}{% endblock %}
  </main>
  {% block scripts %}{% endblock %}
</body>
</html>
```

The line `<script src="/static/vendor/htmx.min.js"></script>` is the whole "installation" of htmx in the page. That is all it takes. Our own scripts go in `{% block scripts %}` at the end of the page, so the page elements exist when they run.

The home page has two parts: one by hand, one with htmx.

```html
<!-- file: htmx-lab/app/templates/index.html [B1] -->
{% extends "base.html" %}
{% block title %}Why htmx{% endblock %}
{% block content %}
<h1>Why htmx</h1>

<section class="box">
  <h2>By hand (plain JavaScript)</h2>
  <button id="hand-button">Say hello (by hand)</button>
  <div id="hand-out" class="frame">nothing yet</div>
</section>

<section class="box">
  <h2>With htmx</h2>
  <button hx-get="/hello" hx-target="#htmx-out">Say hello (htmx)</button>
  <div id="htmx-out" class="frame">nothing yet</div>
</section>
{% endblock %}
{% block scripts %}<script src="/static/byhand.js"></script>{% endblock %}
```

Look at the htmx button. It has two special words (called **attributes**):
- `hx-get="/hello"` means: "when I am clicked, send a GET request to `/hello`."
- `hx-target="#htmx-out"` means: "put the answer inside the element with the id `htmx-out`."

Now the by-hand script. It lives in its own file (Module A rule: no inline scripts).

```js
// file: htmx-lab/app/static/byhand.js
const button = document.querySelector("#hand-button");
const out = document.querySelector("#hand-out");

button.addEventListener("click", async () => {
  const response = await fetch("/hello");
  out.innerHTML = await response.text();
});
```

Read it: when the button is clicked, `fetch("/hello")` sends a GET request. `await` means "wait here until the answer comes back". It is the same idea as `await` in Python async code. Then we put the answer text into the box with `innerHTML`. (This is safe here because the HTML comes from **our own** server. Never do it with text typed by a user. Module A, A5.)

And a little style so the boxes are easy to see (you may copy this file; later blocks give a longer version of it):

```css
/* file: htmx-lab/app/static/style.css [B1] */
* { box-sizing: border-box; }
body { font-family: system-ui, sans-serif; margin: 0; }
header { padding: 12px 16px; background: #f1f5f9; }
main { padding: 16px; max-width: 800px; }
button { padding: 6px 12px; }
pre { background: #f8fafc; padding: 8px; }
.box { border: 1px solid #cbd5e1; border-radius: 6px; padding: 12px; margin: 12px 0; }
.frame { border: 1px dashed #94a3b8; padding: 8px; margin: 8px 0; }
```

### Try it
Start the server (`uv run uvicorn app.main:app --reload`) and open `http://127.0.0.1:8000/`. Open DevTools, **Network** tab, and tick **Preserve log**.

1. Click **Say hello (by hand)**. The text "Hello from the server." appears in the first box.
2. Click **Say hello (htmx)**. The same text appears in the second box.
3. In the Network tab you will see two rows named `hello`. Click each one. Look at **Headers**.

**What you should see:** both are `GET /hello` and both answer `200`. The htmx request has an extra line in its headers: `HX-Request: true`. The by-hand request does not. That extra line is how your server can tell an htmx request from a normal one. (We use it in B5.)

Also open `http://127.0.0.1:8000/hello` and `http://127.0.0.1:8000/api/hello` directly in the browser. One shows an HTML piece, the other shows JSON.

### The idea, again
The htmx button did the same job as the by-hand script. It was **two attributes instead of seven lines**, and you wrote no JavaScript. That is the whole promise.

**An honest verdict.**
- Easier: no JavaScript for this kind of job. The server stays in charge.
- Harder: the behaviour is hidden inside attributes, so you must read the HTML to see what happens. And your server must return HTML pieces.
- Not for: very interactive things that never need the server (drag and drop, drawing, offline apps).

### Break it
1. In `index.html`, change `hx-target="#htmx-out"` to `hx-target="#nothing"`. Click. Nothing appears. Open the Console: htmx reports that it could not find the target. Change it back.
2. Change `hx-get="/hello"` to `hx-get="/api/hello"`. Click. You see JSON text in the box, something like `{"message":"Hello from the server."}`. htmx needs **HTML** back, not JSON. Change it back.

### Explain
Say aloud: what two limits of links and forms does htmx remove? What does `hx-get` mean? What does `hx-target` mean?

### Recall
1. What is a fragment?
2. Which header tells the server that a request came from htmx?
3. Why is JSON not what htmx wants here?
4. What did the by-hand script do that htmx now does for you?

<details><summary>Answers</summary>

1. A small piece of HTML, not a whole page. 2. `HX-Request: true`. 3. htmx puts the answer into the page, so it needs HTML. 4. It sent a GET request and put the answer into a box.
</details>

> **Trivia, with a source.** htmx was first called "kutty" (the oldest note in its changelog says so). It describes itself as the successor to a library called intercooler.js.

> **Keynote.** An htmx button is a request plus a swap, written as words in HTML.

> **Where you will use this.** Every row action, filter and search on your Board starts as one of these small buttons.

---

## B2. Requests: what is sent (30 minutes)

### What you will learn
What each kind of htmx element sends to the server, so you can predict it.

### Predict
You press a button with `hx-get="/inspect"`. What do you think it sends? A body? Parameters? Write your guess.

### The idea
A request is like a letter. It has: a **method** (GET or POST), an **address**, some **values** (parameters), and **headers** (extra notes on the envelope).

htmx follows plain rules for the values:
- A text box, a select or a textarea sends **its own value**, when it changes.
- A form sends **all the fields inside it**.
- A request that is not a GET also sends the fields of the form around the button.
- `hx-include` borrows the value of **another** element.
- `hx-vals` adds values you write yourself, as JSON.

To see this, we build an **Inspector**. It is a route that answers with a list of what it received. You will use it a lot.

### Build
A new router for this block:

```python
# file: htmx-lab/app/routes_requests.py [B2]
from urllib.parse import parse_qs

from fastapi import APIRouter, Request

from app.templating import templates

router = APIRouter()


@router.get("/lab/requests")
async def requests_page(request: Request):
    return templates.TemplateResponse(request, "lab_requests.html")


@router.get("/inspect")
@router.post("/inspect")
async def inspect_request(request: Request):
    body = (await request.body()).decode()
    context = {
        "method": request.method,
        "query": dict(request.query_params),
        "form": {key: values[0] for key, values in parse_qs(body, keep_blank_values=True).items()},
        "hx_headers": {key: value for key, value in request.headers.items() if key.startswith("hx-")},
    }
    return templates.TemplateResponse(request, "_inspect.html", context)
```

What it does: the two decorators `@router.get` and `@router.post` mean this one function answers both GET and POST for `/inspect`. It reads three things: the **query** (values in the address), the **form** (values in the body, using `parse_qs` from Module A, A7), and the headers that start with `hx-`. Then it gives them to a template.

```html
<!-- file: htmx-lab/app/templates/_inspect.html [B2] -->
<pre>method:   {{ method }}
query:    {{ query }}
form:     {{ form }}
headers:  {{ hx_headers }}</pre>
```

Now plug the router in. Only two lines are new: the `import` of `requests_router` and the `include_router(requests_router)` line. (The same is true for every later `main.py`.)

```python
# file: htmx-lab/app/main.py [B2]
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes_hello import router as hello_router
from app.routes_requests import router as requests_router
from app.templating import BASE_DIR

app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
app.include_router(hello_router)
app.include_router(requests_router)
```

Now the lab page with six small experiments:

```html
<!-- file: htmx-lab/app/templates/lab_requests.html [B2] -->
{% extends "base.html" %}
{% block title %}Requests lab{% endblock %}
{% block content %}
<h1>Requests lab</h1>
<p>Each box sends a request to <code>/inspect</code>. The answer lists what the server received.</p>

<section class="box">
  <h2>1. A button with hx-get</h2>
  <button hx-get="/inspect" hx-target="#out-1">Send</button>
  <div id="out-1" class="frame"></div>
</section>

<section class="box">
  <h2>2. A text box (type, then press Tab)</h2>
  <input name="q" placeholder="type here" hx-get="/inspect" hx-target="#out-2">
  <div id="out-2" class="frame"></div>
</section>

<section class="box">
  <h2>3. hx-include: borrow another box</h2>
  <input id="extra" name="extra" value="E1">
  <button hx-get="/inspect" hx-include="#extra" hx-target="#out-3">Send with extra</button>
  <div id="out-3" class="frame"></div>
</section>

<section class="box">
  <h2>4. hx-vals: add values yourself</h2>
  <button hx-get="/inspect" hx-vals='{"colour": "blue"}' hx-target="#out-4">Send with colour</button>
  <div id="out-4" class="frame"></div>
</section>

<section class="box">
  <h2>5. A form with hx-post</h2>
  <form hx-post="/inspect" hx-target="#out-5">
    <input name="first" value="Ada">
    <input name="last" value="Lovelace">
    <button>Send form</button>
  </form>
  <div id="out-5" class="frame"></div>
</section>

<section class="box">
  <h2>6. A text box WITHOUT a name</h2>
  <input placeholder="type here" hx-get="/inspect" hx-target="#out-6">
  <div id="out-6" class="frame"></div>
</section>
{% endblock %}
```

### Try it
Open `http://127.0.0.1:8000/lab/requests`. For each box, **write your guess first**, then try.

| Box | Do this | You should see |
| --- | --- | --- |
| 1 | Click Send | `method: GET`, empty query and form. Headers include `hx-request` = `true` and `hx-target` = `out-1` |
| 2 | Type `abc`, then press Tab | `query: {'q': 'abc'}`. Nothing is sent while you type. It is sent when you leave the box |
| 3 | Click | `query: {'extra': 'E1'}`. The button borrowed the other box |
| 4 | Click | `query: {'colour': 'blue'}` |
| 5 | Click | `method: POST`, and `form: {'first': 'Ada', 'last': 'Lovelace'}`. A POST sends values in the body |
| 6 | Type `abc`, press Tab | `query: {}`. **Nothing was sent: the box has no name** |

Also look at the headers in the Network tab for box 1: htmx sends `HX-Request`, `HX-Target` (the id of the target) and `HX-Current-URL`. It sends `HX-Trigger` only if the element has an `id`.

### Why does a text box send its value only when you leave it?
The default trigger for a text box is the **change** event. That event fires when you finish editing and leave the box. Buttons use **click**. Forms use **submit**. In B4 we change this on purpose.

### Break it
1. In box 6, add `name="q"` to the input. Type and press Tab. Now the value is sent. **A box without a `name` sends nothing.** This is the most common beginner mistake.
2. In box 5, change `hx-post` to `hx-get`. Click. The values move from the body into the address: `query: {'first': 'Ada', 'last': 'Lovelace'}`. (A form with GET puts values in the address, like Module A.)

### Explain
Say aloud: what does a text box send, and when? What does a POST send, and where? How do you add a value that no box has?

### Recall
1. Which header does every htmx request carry?
2. When does a text box with `hx-get` send its request?
3. What do `hx-include` and `hx-vals` do?
4. Why did box 6 send nothing?

<details><summary>Answers</summary>

1. `HX-Request: true`. 2. When its value changes and you leave it (the change event). 3. `hx-include` adds the value of another element. `hx-vals` adds values you write as JSON. 4. It has no `name`.
</details>

> **Trap.** An input without a `name` sends no value. A GET button inside a form does **not** send the form's fields (a POST button does).

> **Keynote.** Predict the request: method, address, values, headers.

> **Where you will use this.** Your Board's filters send their values exactly like this.

---

## B3. Targets and swaps (25 minutes)

### What you will learn
Where the answer goes (`hx-target`) and how it goes in (`hx-swap`).

### Predict
A button has `hx-get="/new"` and no `hx-target`. Where does the answer go?

### The idea
htmx needs to know two things about the answer:
1. **Where?** That is the **target**. If you say nothing, the target is the element that sent the request. You can name another with `hx-target`, using a CSS selector from Module A (`#id`, `.class`, or special words like `this` and `closest tr`).
2. **How?** That is the **swap**. By default the answer goes **inside** the target (`innerHTML`). There are eight ways.

Think of a photo frame. You can: put a new photo inside (innerHTML), throw the whole frame away and use a new one (outerHTML), put a photo before or after the frame, add to the inside at the start or the end, remove the frame, or do nothing.

### Build

```python
# file: htmx-lab/app/routes_swaps.py [B3]
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from app.templating import templates

router = APIRouter()

SWAP_STYLES = ["innerHTML", "outerHTML", "beforebegin", "afterbegin", "beforeend", "afterend", "delete", "none"]


@router.get("/lab/swaps")
async def swaps_page(request: Request):
    return templates.TemplateResponse(request, "lab_swaps.html", {"styles": SWAP_STYLES, "rows": [1, 2, 3]})


@router.get("/new", response_class=HTMLResponse)
async def new_piece():
    return "<b>NEW</b>"


@router.get("/lab/row/{row_id}")
async def row_piece(request: Request, row_id: int):
    return templates.TemplateResponse(request, "_lab_row.html", {"row_id": row_id, "updated": True})
```

`{row_id}` in the address is a **path parameter**. A request to `/lab/row/2` gives the function `row_id = 2`. Because we wrote `row_id: int`, FastAPI turns the text `"2"` into the number 2.

```html
<!-- file: htmx-lab/app/templates/lab_swaps.html [B3] -->
{% extends "base.html" %}
{% block title %}Swaps lab{% endblock %}
{% block content %}
<h1>Swaps lab</h1>
<p>Each box has a target that says "old". The button asks <code>/new</code> for <code>&lt;b&gt;NEW&lt;/b&gt;</code> and swaps it in a different way.</p>

{% for style in styles %}
<section class="box">
  <h2>hx-swap="{{ style }}"</h2>
  <div class="frame"><div id="target-{{ style }}">old</div></div>
  <button hx-get="/new" hx-target="#target-{{ style }}" hx-swap="{{ style }}">Try {{ style }}</button>
</section>
{% endfor %}

<h2>A row that refreshes itself</h2>
<table>
  <tbody>
    {% for row_id in rows %}
      {% include "_lab_row.html" %}
    {% endfor %}
  </tbody>
</table>
{% endblock %}
```

This page uses a Jinja loop (Module A, A6) to make eight boxes, so you do not type eight times.

```html
<!-- file: htmx-lab/app/templates/_lab_row.html [B3] -->
<tr id="lab-row-{{ row_id }}">
  <td>Row {{ row_id }}{% if updated %} (updated){% endif %}</td>
  <td><button hx-get="/lab/row/{{ row_id }}" hx-target="closest tr" hx-swap="outerHTML">Refresh this row</button></td>
</tr>
```

Add the router to `main.py`:

```python
# file: htmx-lab/app/main.py [B3]
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes_hello import router as hello_router
from app.routes_requests import router as requests_router
from app.routes_swaps import router as swaps_router
from app.templating import BASE_DIR

app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
app.include_router(hello_router)
app.include_router(requests_router)
app.include_router(swaps_router)
```

### Try it
Open `http://127.0.0.1:8000/lab/swaps`. **For each of the eight boxes, write on paper what you think the frame will contain after you click.** Then click and check.

| Swap | The frame afterwards (the target is the `old` div) |
| --- | --- |
| `innerHTML` | the div still exists, and holds `NEW` instead of `old` |
| `outerHTML` | the div is gone. `NEW` is there instead |
| `beforebegin` | `NEW` appears **before** the div, outside it |
| `afterbegin` | inside the div, at the **start**: `NEW` then `old` |
| `beforeend` | inside the div, at the **end**: `old` then `NEW` |
| `afterend` | `NEW` appears **after** the div, outside it |
| `delete` | the div is removed (the answer is ignored) |
| `none` | nothing changes |

Then click **Refresh this row**. Only that one row changes to "Row 1 (updated)". The other rows stay.

### Why `closest tr` works
`hx-target="closest tr"` means: start at the button and go **up** until you find a `tr`. That is the row the button is in. This is a special htmx word. It saves you from giving every row an id. The other special words are `this`, `next`, `previous` and `find`.

### Break it
1. Open the Network tab and click **Refresh this row** twice. Look at the answer: it is a whole `<tr>`. That works because `hx-swap="outerHTML"` replaces the whole row with the new row.
2. Change `hx-swap="outerHTML"` in `_lab_row.html` to `innerHTML` and refresh the page. Click. A row appears **inside** the old row (a broken table). The swap style matters.

### Explain
Say aloud: what is the default target? What is the default swap? What does `closest tr` mean?

### Recall
1. Which swap keeps the target element and changes only its content?
2. Which swap replaces the target element itself?
3. What does `hx-target="closest tr"` pick?
4. Which swap appends to the end of a list?

<details><summary>Answers</summary>

1. `innerHTML` (the default). 2. `outerHTML`. 3. The nearest `tr` above the clicked element. 4. `beforeend`.
</details>

> **Keynote.** The target says where. The swap says how.

> **Where you will use this.** Your Approve button will swap one row, using `closest tr` and `outerHTML`.

---

## B4. Triggers and live search (25 minutes)

### What you will learn
How to choose **when** a request is sent, and how to build a search box that does not flood the server.

### Predict
You want a search box that updates the table as you type. You use `hx-trigger="keyup"`. You type the word "market". How many requests are sent?

### The idea
By default htmx chooses the "natural" event. You can choose your own with `hx-trigger`. You can add small words after the event (called **modifiers**):
- `changed`: send only if the value really changed.
- `delay:300ms`: wait until the person has stopped for 300 milliseconds. Every new key restarts the wait. This is called **debouncing**. It is like a lift door: it waits for people to stop coming in before it closes.
- `load`: send once, when the element first appears.

One more you will see later: `every 2s` (repeat, B6).

### Build
First, some data. This file is just data and helpers. You may copy it. We use it from now on.

```python
# file: htmx-lab/app/data.py [B4]
"""In-memory data for the lab. A real app would use a database."""

ENTRIES = [
    {"id": 1, "question": "Weekly prescriptions for Product A in Q3", "votes": 14, "status": "active"},
    {"id": 2, "question": "Market share by region", "votes": 3, "status": "inactive"},
    {"id": 3, "question": "Refill rate by month", "votes": 8, "status": "invalidated"},
    {"id": 4, "question": "Patient starts by channel", "votes": 5, "status": "inactive"},
    {"id": 5, "question": "Discontinuation reasons", "votes": 2, "status": "inactive"},
    {"id": 6, "question": "Average days of therapy", "votes": 9, "status": "active"},
]

# "version" goes up on every change. In B6 a polling box uses it to know when something changed.
STATE = {"version": 1, "next_id": 7}


def version():
    return f"v{STATE['version']}"


def touch():
    STATE["version"] += 1


def counts():
    result = {"active": 0, "inactive": 0, "invalidated": 0}
    for entry in ENTRIES:
        result[entry["status"]] += 1
    return result


def find(entry_id):
    return next((entry for entry in ENTRIES if entry["id"] == entry_id), None)


def search(q, status):
    needle = q.strip().lower()
    return [
        entry
        for entry in ENTRIES
        if (status == "all" or entry["status"] == status) and needle in entry["question"].lower()
    ]


def add_entry(question):
    entry = {"id": STATE["next_id"], "question": question, "votes": 0, "status": "inactive"}
    STATE["next_id"] += 1
    ENTRIES.append(entry)
    touch()
    return entry


def set_status(entry_id, status):
    entry = find(entry_id)
    if entry is not None:
        entry["status"] = status
        touch()
```

In `data.py`, `search(q, status)` returns the entries whose question contains the text `q` (any capital letters) and, unless `status` is `"all"`, that have the status you ask for. `counts()` counts entries per status.

The route. For now it answers only with table rows (a fragment).

```python
# file: htmx-lab/app/routes_search.py [B4]
from fastapi import APIRouter, Request

from app import data
from app.templating import templates

router = APIRouter()


@router.get("/lab/search")
async def search_page(request: Request):
    context = {"entries": data.search("", "all"), "q": "", "status": "all"}
    return templates.TemplateResponse(request, "lab_search.html", context)


@router.get("/entries")
async def entries(request: Request, q: str = "", status: str = "all"):
    return templates.TemplateResponse(request, "_rows.html", {"entries": data.search(q, status)})
```

Three small templates. The first holds one row, the second loops over many rows (and shows a message when there are none), and the third is the page.

```html
<!-- file: htmx-lab/app/templates/_row.html [B4] -->
<tr id="row-{{ entry.id }}">
  <td>{{ entry.question }}</td>
  <td>{{ entry.votes }}</td>
  <td>{{ entry.status }}</td>
  <td></td>
</tr>
```

```html
<!-- file: htmx-lab/app/templates/_rows.html [B4] -->
{% for entry in entries %}
  {% include "_row.html" %}
{% else %}
  <tr><td colspan="4">No entries match.</td></tr>
{% endfor %}
```

```html
<!-- file: htmx-lab/app/templates/lab_search.html [B4] -->
{% extends "base.html" %}
{% block title %}Search lab{% endblock %}
{% block content %}
<h1>Search lab</h1>
<input type="search" name="q" placeholder="Search questions"
       hx-get="/entries" hx-trigger="input changed delay:300ms" hx-target="#rows">
<table>
  <thead><tr><th>Question</th><th>Votes</th><th>Status</th><th></th></tr></thead>
  <tbody id="rows">
    {% include "_rows.html" %}
  </tbody>
</table>
{% endblock %}
```

Look at `hx-trigger="input changed delay:300ms"`:
- `input` is the event that fires on every key (and on paste).
- `changed` means "only if the text really changed".
- `delay:300ms` means "wait until the person pauses for 300 ms".

```python
# file: htmx-lab/app/main.py [B4]
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes_hello import router as hello_router
from app.routes_requests import router as requests_router
from app.routes_search import router as search_router
from app.routes_swaps import router as swaps_router
from app.templating import BASE_DIR

app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
app.include_router(hello_router)
app.include_router(requests_router)
app.include_router(swaps_router)
app.include_router(search_router)
```

### Try it
Open `http://127.0.0.1:8000/lab/search` with the Network tab open. Click the search box. Type `market` **quickly**.

- You should see **one** new request to `entries`, with `q=market`. Only one row stays: "Market share by region".
- Clear the box. After a short pause the full list returns.

Now press the **Shift** key with your finger while in the box: no request is sent. The text did not change (that is `changed`).

### Break it
1. Change the trigger to `hx-trigger="input"` (no `changed`, no `delay`). Reload and type `market` quickly. Count the requests in the Network tab: one for every key. That is the flood we want to avoid.
2. Change it back to the `input changed delay:300ms` version.

### Explain
Say aloud: what does `delay` do? Why do we use `changed`? What would happen to a real server with 500 people typing if there were no delay?

### Recall
1. What does `delay:300ms` do?
2. What does `changed` do?
3. Which trigger fires once, when the element first appears?
4. What is the default trigger of a text box?

<details><summary>Answers</summary>

1. Waits until the person pauses for 300 ms, restarting the wait on each new event. 2. Sends only if the value changed. 3. `load`. 4. `change` (when you leave the box).
</details>

> **Trap, with a warning.** You may see `hx-trigger="keyup[key=='Enter']"` in other tutorials. That uses a small piece of JavaScript inside the attribute (a *filter*). It stops working in a very strict security setup (B9). Prefer a `<form>`: pressing Enter submits it for free.

> **Keynote.** `input changed delay:300ms` is the search recipe.

> **Where you will use this.** The search box of your Review Board (DoD item 3).

---

## B5. The server side: one URL, two answers (20 minutes)

### What you will learn
A page address that gives a whole page to a normal visit, and only the rows to htmx. Plus how to put the address in the address bar.

### Predict
Visit `http://127.0.0.1:8000/entries?q=market` directly in your browser. (Do it now.) What do you see?

### The idea
You see **a bare list of table rows with no page around it.** That is the problem. Our `/entries` route only knows one answer: rows.

Now add `hx-push-url="true"`. It writes the request address into the browser's address bar, so you can share it. But think: if someone opens that shared address, the browser sends a **normal** request. The server must answer with a **whole page**. So the same address needs **two answers**:
- a normal visit -> the whole page.
- an htmx request (it has `HX-Request: true`) -> only the rows.

This is the single most important rule of the server side. The official htmx docs say: if you push a URL into history you must be able to navigate to it and get a full page.

### Build
Change the route. It looks at the header and chooses.

```python
# file: htmx-lab/app/routes_search.py [B5]
from fastapi import APIRouter, Request

from app import data
from app.templating import templates

router = APIRouter()


@router.get("/lab/search")
async def search_page(request: Request):
    context = {"entries": data.search("", "all"), "q": "", "status": "all"}
    return templates.TemplateResponse(request, "lab_search.html", context)


@router.get("/entries")
async def entries(request: Request, q: str = "", status: str = "all"):
    context = {"entries": data.search(q, status), "q": q, "status": status}
    if request.headers.get("HX-Request") == "true":
        return templates.TemplateResponse(request, "_rows.html", context)
    return templates.TemplateResponse(request, "lab_search.html", context)
```

The new part is the `if`. `request.headers.get("HX-Request")` reads the header. If it is `"true"`, htmx asked, so we send rows. Otherwise we send the whole page.

Update the page: add a status drop-down, push the URL, and make the page show the current search and status when it is opened from an address. A small form around it means the page also works with no JavaScript: pressing Enter or the button submits a normal GET.

```html
<!-- file: htmx-lab/app/templates/lab_search.html [B5] -->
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
<table>
  <thead><tr><th>Question</th><th>Votes</th><th>Status</th><th></th></tr></thead>
  <tbody id="rows">
    {% include "_rows.html" %}
  </tbody>
</table>
{% endblock %}
```

New words: `hx-push-url="true"` writes the address into the address bar. `hx-include="#status"` makes the search box also send the drop-down's value (and the drop-down sends the search box's value), so the two work together. `value="{{ q }}"` and the `selected` line put the current search back into the boxes when the page is opened from an address.

### Try it
Visit `http://127.0.0.1:8000/lab/search`.
1. Type `market`. The rows change, and the address bar becomes `/entries?q=market&status=all`. The page did not reload.
2. **Reload the page** (the address is now `/entries?...`). You get the whole page back, with `market` still in the box.
3. Choose "Waiting" in the drop-down. The address changes, the rows change.
4. Copy the address, open it in a **new tab**. You see the same filtered page. A teammate could open it too.

### Break it
Temporarily change the route so it **always** returns `_rows.html` (delete the `if` and the last `return`). Search, then reload. You get bare rows again. This is what happens if a pushed address returns only a fragment. Put the code back.

> **Cache note (from the htmx docs, not run here).** When one address returns two different answers depending on a header, browsers can mix them up in their cache. The fix is a response header `Vary: HX-Request`. The docs also advise setting `htmx.config.historyRestoreAsHxRequest` to `false`. We add that setting in B9.

### Explain
Say aloud: why must a pushed address return a whole page? How does the server know which answer to send?

### Recall
1. What does `hx-push-url="true"` do?
2. Which header does the route read?
3. What do you get if a pushed address returns only rows and you reload?
4. Why is the small `<form>` around the search useful?

<details><summary>Answers</summary>

1. Writes the request address into the address bar. 2. `HX-Request`. 3. A bare list of rows with no page. 4. It makes the search work even without JavaScript (Enter submits a normal GET).
</details>

> **Keynote.** One address, two answers: whole page for a normal visit, fragment for htmx.

> **Where you will use this.** Every filter on your Board keeps its state in the address (DoD item 3).

---

## B6. Feedback and polling (20 minutes)

### What you will learn
How to show "loading...", and how to build a box that checks for news by itself every few seconds, without wasting work.

### Predict
A page asks the server "anything new?" every 2 seconds. Most of the time the answer is "no". What should the server send back, so the page does as little as possible?

### The idea
**Feedback.** While a request runs, htmx puts the class `htmx-request` on the element. An element with the class `htmx-indicator` fades in during that time. So a "loading..." message is just one attribute and no JavaScript.

**Polling** means asking again and again. In htmx: `hx-trigger="every 2s"`. Polling can waste work. The trick: the page tells the server **which version it knows**. If nothing changed, the server sends **HTTP 204** ("No Content"): an empty answer. htmx does **nothing** with a 204. The page is not touched.

### Build
Add the routes for this block.

```python
# file: htmx-lab/app/routes_poll.py [B6]
import asyncio

from fastapi import APIRouter, Request, Response
from fastapi.responses import HTMLResponse

from app import data
from app.templating import templates

router = APIRouter()


@router.get("/lab/poll")
async def poll_page(request: Request):
    return templates.TemplateResponse(request, "lab_poll.html", {"counts": data.counts(), "version": data.version()})


@router.get("/slow", response_class=HTMLResponse)
async def slow():
    await asyncio.sleep(1)
    return "<p>Done thinking.</p>"


@router.get("/summary")
async def summary(request: Request, since: str = ""):
    current = data.version()
    if since == current:
        return Response(status_code=204)
    return templates.TemplateResponse(request, "_summary.html", {"counts": data.counts(), "version": current})


@router.post("/simulate/touch")
async def touch():
    data.touch()
    return Response(status_code=204)
```

Read `summary`: the page sends `since` (the version it knows). If it equals the current version, the route returns `Response(status_code=204)`: no body at all. If not, it returns the new strip. (FastAPI's own issue tracker warns: for a 204, return `Response(status_code=204)`. Do not return an empty JSON response; that fails.) `await asyncio.sleep(1)` pretends the server is thinking, so you can see the indicator.

`/simulate/touch` is a helper for this lab. It pretends someone else changed the data.

```html
<!-- file: htmx-lab/app/templates/lab_poll.html [B6] -->
{% extends "base.html" %}
{% block title %}Poll lab{% endblock %}
{% block content %}
<h1>Poll lab</h1>

<section class="box">
  <h2>1. A request that takes a moment</h2>
  <button hx-get="/slow" hx-target="#slow-out" hx-indicator="#spinner" hx-disabled-elt="this">Think for one second</button>
  <span id="spinner" class="htmx-indicator">thinking...</span>
  <div id="slow-out" class="frame"></div>
</section>

<section class="box">
  <h2>2. A strip that checks for news every 2 seconds</h2>
  {% include "_summary.html" %}
  <button hx-post="/simulate/touch" hx-swap="none">Pretend someone else changed something</button>
</section>
{% endblock %}
```

```html
<!-- file: htmx-lab/app/templates/_summary.html [B6] -->
<div id="strip" class="frame" hx-get="/summary" hx-trigger="every 2s" hx-vals='{"since": "{{ version }}"}' hx-swap="outerHTML">
  {{ counts.active }} active, {{ counts.inactive }} waiting, {{ counts.invalidated }} invalidated (data {{ version }})
</div>
```

New words:
- `hx-indicator="#spinner"` says which element gets the `htmx-request` class.
- `hx-disabled-elt="this"` turns the button off while the request runs.
- `hx-trigger="every 2s"` repeats every 2 seconds.
- `hx-vals='{"since": "{{ version }}"}'` adds `since=v1` to each request. The server writes the current version into the strip every time it sends a new one.
- `hx-swap="outerHTML"` replaces the whole strip, **so the new strip must contain the same `hx-get` and `hx-trigger`**. If it did not, polling would stop after the first swap.
- `hx-swap="none"` on the last button means "ignore the answer".

```python
# file: htmx-lab/app/main.py [B6]
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes_hello import router as hello_router
from app.routes_poll import router as poll_router
from app.routes_requests import router as requests_router
from app.routes_search import router as search_router
from app.routes_swaps import router as swaps_router
from app.templating import BASE_DIR

app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
app.include_router(hello_router)
app.include_router(requests_router)
app.include_router(swaps_router)
app.include_router(search_router)
app.include_router(poll_router)
```

### Try it
Open `http://127.0.0.1:8000/lab/poll` with the Network tab open (Preserve log on).

1. Click **Think for one second**. The button turns off, the word "thinking..." appears, then "Done thinking." replaces it and the button turns on again.
2. Watch the strip. Every 2 seconds there is a new row named `summary`. Click one. The **Status** is **204** and the response is empty. The page does **not** change.
3. Click **Pretend someone else changed something**. Within 2 seconds the strip text changes (`data v2`). The next polls ask with `since=v2` and get 204 again.

### Stopping a poll
The htmx docs say: if the server answers with HTTP status **286**, htmx stops polling that element. (Not run in this lab.)

### Break it
In `routes_poll.py`, replace the last line of `summary` (the line that starts with `return templates.TemplateResponse`) with a plain strip that has no polling words. `HTMLResponse` is already imported in that file.

```python
    return HTMLResponse('<div id="strip" class="frame">changed</div>')
```

Refresh `/lab/poll` and click "Pretend someone else changed something". The strip changes to "changed". Now watch the Network tab: there are **no more `summary` requests**. The first strip had `hx-trigger`, the new one has none, so the polling is gone. Put the old line back.

### Explain
Say aloud: what is a 204? Why is polling cheap when the server can say "nothing changed"?

### Recall
1. Which class does htmx add during a request?
2. What does the server send when nothing changed?
3. Why must the replacement strip repeat `hx-trigger`?
4. What does `hx-swap="none"` do?

<details><summary>Answers</summary>

1. `htmx-request`. 2. 204 with no body. 3. `outerHTML` replaces the element, so the new copy must carry its own polling words. 4. Ignores the answer.
</details>

> **Keynote.** Poll with the version you know; answer 204 when nothing changed.

> **Where you will use this.** The stat strip of your Board refreshes every 15 seconds this way (DoD item 2).

---

## B7. Updating several places from one reply (25 minutes)

### What you will learn
How one answer can change a row, a counter and a log all at once. And how the server can send a message to the page.

### Predict
You approve one row. Three things should change: the row, a counter at the top, and an activity log. You only asked for the row. How can one reply change all three?

### The idea
**Out of band (OOB).** In the reply, you can add extra pieces of HTML marked `hx-swap-oob="true"`. htmx takes each marked piece out of the reply and puts it in the page **in the place that has the same id**. The unmarked part goes to the normal target. It is like a parcel with the main item plus small extra parcels for other people.

**The HX-Trigger header.** The server can add a header to the reply: `HX-Trigger: {"showToast": {"message": "Approved"}}`. htmx turns it into a browser event called `showToast`. A small script listens for it. This is how the server tells the page to do something (like show a message) without changing HTML.

### Build
The approve route:

```python
# file: htmx-lab/app/routes_actions.py [B7]
import json

from fastapi import APIRouter, Request, Response

from app import data
from app.templating import templates

router = APIRouter()


@router.get("/lab/approve")
async def approve_page(request: Request):
    context = {"entries": data.search("", "all"), "counts": data.counts()}
    return templates.TemplateResponse(request, "lab_approve.html", context)


@router.post("/entries/{entry_id}/approve")
async def approve(request: Request, entry_id: int):
    entry = data.find(entry_id)
    if entry is None:
        return Response(status_code=404)
    data.set_status(entry_id, "active")
    toast = json.dumps({"showToast": {"message": f"Entry {entry_id} approved"}})
    context = {"entry": entry, "counts": data.counts()}
    return templates.TemplateResponse(request, "_approved.html", context, headers={"HX-Trigger": toast})
```

`headers={"HX-Trigger": toast}` adds a header to the reply. `json.dumps(...)` turns the dictionary into JSON text, which is the format htmx expects.

The row now gets an **Approve** button (only when it is not already active):

```html
<!-- file: htmx-lab/app/templates/_row.html [B7] -->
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

The reply is the new row, plus **two extra marked pieces**:

```html
<!-- file: htmx-lab/app/templates/_approved.html [B7] -->
{% include "_row.html" %}
<p id="counts" hx-swap-oob="true">{{ counts.active }} active</p>
<ul hx-swap-oob="beforeend:#log"><li>Entry {{ entry.id }} approved</li></ul>
```

- The `<tr>` has no mark. It goes to the normal target (`closest tr`) and replaces the row.
- `<p id="counts" hx-swap-oob="true">` replaces the element with id `counts` on the page.
- `<ul hx-swap-oob="beforeend:#log">` says: put what is **inside** me at the **end** of the element `#log`. The `<ul>` wrapper itself is thrown away. (OOB values can be `true`, any swap style, or a swap style plus a selector, like `beforeend:#log`.)

The page:

```html
<!-- file: htmx-lab/app/templates/lab_approve.html [B7] -->
{% extends "base.html" %}
{% block title %}Approve lab{% endblock %}
{% block content %}
<h1>Approve lab</h1>
<p id="counts">{{ counts.active }} active</p>
<table>
  <thead><tr><th>Question</th><th>Votes</th><th>Status</th><th></th></tr></thead>
  <tbody id="rows">
    {% include "_rows.html" %}
  </tbody>
</table>
<h2>Activity log</h2>
<ul id="log"></ul>
<div id="toast" class="toast"></div>
{% endblock %}
{% block scripts %}<script src="/static/toast.js"></script>{% endblock %}
```

The small script that listens for the event (in its own file):

```js
// file: htmx-lab/app/static/toast.js
const toast = document.querySelector("#toast");

document.body.addEventListener("showToast", (event) => {
  toast.textContent = event.detail.message;
  toast.classList.add("visible");
  setTimeout(() => toast.classList.remove("visible"), 2500);
});
```

When the header says `{"showToast": {"message": "..."}}`, htmx fires an event named `showToast` and puts the inner values on `event.detail`. The script shows the message and hides it after 2.5 seconds.

Styles for the badge and the toast (replace the CSS file):

```css
/* file: htmx-lab/app/static/style.css [B7] */
* { box-sizing: border-box; }
body { font-family: system-ui, sans-serif; margin: 0; }
header { padding: 12px 16px; background: #f1f5f9; }
main { padding: 16px; max-width: 800px; }
button { padding: 6px 12px; }
pre { background: #f8fafc; padding: 8px; }
.box { border: 1px solid #cbd5e1; border-radius: 6px; padding: 12px; margin: 12px 0; }
.frame { border: 1px dashed #94a3b8; padding: 8px; margin: 8px 0; }
.badge { padding: 2px 8px; border-radius: 10px; font-size: 12px; background: #e2e8f0; }
.badge-active { background: #dcfce7; }
.badge-invalidated { background: #fee2e2; }
.toast { position: fixed; bottom: 16px; right: 16px; padding: 10px 14px; background: #0f172a; color: #fff; border-radius: 6px; opacity: 0; transition: opacity 200ms; }
.toast.visible { opacity: 1; }
```

And plug in the router:

```python
# file: htmx-lab/app/main.py [B7]
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes_actions import router as actions_router
from app.routes_hello import router as hello_router
from app.routes_poll import router as poll_router
from app.routes_requests import router as requests_router
from app.routes_search import router as search_router
from app.routes_swaps import router as swaps_router
from app.templating import BASE_DIR

app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
app.include_router(hello_router)
app.include_router(requests_router)
app.include_router(swaps_router)
app.include_router(search_router)
app.include_router(poll_router)
app.include_router(actions_router)
```

### Try it
Open `http://127.0.0.1:8000/lab/approve` (open the page fresh so the new CSS loads).

Click **Approve** on "Market share by region". **One request. Four changes:**
1. That row turns to "active" and its Approve button disappears.
2. The line at the top says `3 active` (it was 2).
3. "Entry 2 approved" appears in the activity log.
4. A dark message "Entry 2 approved" appears at the bottom right for a moment.

Open the Network tab, click the `approve` row, and read the **Response** tab: you will see the row, the `<p>` and the `<ul>` all in one reply. In the **Headers** tab find `HX-Trigger`.

### Break it
1. In `_approved.html`, remove `hx-swap-oob="true"` from the `<p id="counts">`. Approve a row. The counter at the top does **not** change. Instead the unmarked paragraph is put **inside the table**, right after the row, so now two elements have the id `counts` (open the Elements panel and look). OOB needs the mark.
2. Table rows are special. If you send a bare `<tr id="..." hx-swap-oob="true">` as an extra piece, browsers may drop it, because a `<tr>` cannot stand on its own. The htmx docs say: wrap it in `<template>...</template>`. (In our case the row is the **main** reply, which is fine.)

### Explain
Say aloud: what is an OOB piece? What is `HX-Trigger` for? Why does the server not need to know where the toast is on the page?

### Recall
1. What mark makes a piece "out of band"?
2. How does htmx know where an OOB piece goes?
3. What does `beforeend:#log` mean?
4. Where do the values of `HX-Trigger` appear in your JavaScript?

<details><summary>Answers</summary>

1. `hx-swap-oob`. 2. By the id: the same id as an element already on the page (or by the selector you give). 3. Put the piece's inner content at the end of `#log`. 4. On `event.detail`.
</details>

> **Keynote.** One reply, many places: OOB for HTML, `HX-Trigger` for events.

> **Where you will use this.** Approving an entry on your Board updates the row, the stat strip and raises a toast (DoD item 6).

---

## B8. Errors (30 minutes)

### What you will learn
What happens when the server says "no", and how to show a clear message for each kind of error.

### Predict
You click Approve on a row that someone else already approved. The server answers **409** ("conflict") with a message. Will htmx show the message? Write your guess.

### The idea
HTTP status codes are the server's way to say how it went:
- **2xx** (like 200): fine.
- **204**: fine, and nothing to show.
- **409**: "this clashes with the current state".
- **422**: "I understood you, but the data is not acceptable".
- **404**: not found. **401**: not signed in. **403**: not allowed. **5xx**: the server broke.

**htmx 2 shows the answer for 2xx and 3xx only. For 4xx and 5xx it does not show the answer. It fires an event called `htmx:responseError` instead.** This is the official default (htmx docs, "Configuring Response Handling"). So a helpful message from your server would be invisible, unless you tell htmx to show it.

You have two tools:
1. A **setting** (`responseHandling`) in a `<meta>` tag: "for status 409, do swap, and put it in this place".
2. **Events**: `htmx:responseError` (the server answered with an error) and `htmx:sendError` (the server could not be reached at all).

### Build, part 1: the settings
Replace `base.html` with this version. **Only the `<meta name="htmx-config">` tag is new**: add that tag inside `<head>` of your B1 file. The rest is the same.

```html
<!-- file: htmx-lab/app/templates/base.html [B8] -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="htmx-config" content='{"responseHandling": [
    {"code": "204", "swap": false},
    {"code": "[23]..", "swap": true},
    {"code": "422", "swap": true, "target": "#form-error", "swapOverride": "innerHTML"},
    {"code": "409", "swap": true, "target": "#flash", "swapOverride": "innerHTML"},
    {"code": "[45]..", "swap": false, "error": true},
    {"code": "...", "swap": false}
  ]}'>
  <title>{% block title %}htmx lab{% endblock %}</title>
  <link rel="stylesheet" href="/static/style.css">
  <script src="/static/vendor/htmx.min.js"></script>
</head>
<body>
  <header><a href="/">htmx lab</a></header>
  <main>
    {% block content %}{% endblock %}
  </main>
  {% block scripts %}{% endblock %}
</body>
</html>
```

How to read the list. htmx goes down the list and uses the **first** line whose `code` matches the answer's status:
- `204`: do not swap (and it is not an error).
- `[23]..`: any status starting with 2 or 3: swap.
- `422`: swap, but put the answer **into** the element `#form-error` (`target`), and replace its inside (`swapOverride: innerHTML`).
- `409`: the same, into `#flash`.
- `[45]..`: any other 4xx or 5xx: do **not** swap, and mark as an error (so `htmx:responseError` fires).
- `...`: anything else: do not swap.

(Why `swapOverride`? In this module's tests, a re-targeted answer still used the **button's own** swap style. For our Approve button that is `outerHTML`, which would have **replaced** the message element with raw text. `swapOverride: "innerHTML"` fixes that.)

### Build, part 2: the routes
Replace `routes_actions.py`. It adds the 409 and a form to add an entry (with a 422).

```python
# file: htmx-lab/app/routes_actions.py [B8]
import json
from typing import Annotated

from fastapi import APIRouter, Form, Request, Response

from app import data
from app.templating import templates

router = APIRouter()


@router.get("/lab/approve")
async def approve_page(request: Request):
    context = {"entries": data.search("", "all"), "counts": data.counts()}
    return templates.TemplateResponse(request, "lab_approve.html", context)


@router.post("/entries")
async def add_entry(request: Request, question: Annotated[str, Form()] = ""):
    question = question.strip()
    if len(question) < 3:
        message = {"message": "Please enter at least 3 characters."}
        return templates.TemplateResponse(request, "_message.html", message, status_code=422)
    entry = data.add_entry(question)
    return templates.TemplateResponse(request, "_added.html", {"entry": entry, "counts": data.counts()})


@router.post("/entries/{entry_id}/approve")
async def approve(request: Request, entry_id: int):
    entry = data.find(entry_id)
    if entry is None:
        return templates.TemplateResponse(request, "_message.html", {"message": "That entry no longer exists."}, status_code=404)
    if entry["status"] == "active":
        message = {"message": f"Entry {entry_id} is already approved."}
        return templates.TemplateResponse(request, "_message.html", message, status_code=409)
    data.set_status(entry_id, "active")
    toast = json.dumps({"showToast": {"message": f"Entry {entry_id} approved"}})
    context = {"entry": entry, "counts": data.counts()}
    return templates.TemplateResponse(request, "_approved.html", context, headers={"HX-Trigger": toast})
```

Look at the new pieces:
- `question: Annotated[str, Form()] = ""` reads the form field `question`. **Important:** the default `= ""` matters. If the field had no default and the form sent nothing, FastAPI itself would answer 422 with **JSON**, and htmx would drop a block of JSON text into your page. (I could not run real FastAPI, so you can check this yourself: send the form with no field at all.) With a default, our own code decides and sends HTML.
- `status_code=422` and `status_code=409` set the answer's status.

The little answer templates:

```html
<!-- file: htmx-lab/app/templates/_message.html [B8] -->
<p>{{ message }}</p>
```

```html
<!-- file: htmx-lab/app/templates/_added.html [B8] -->
{% include "_row.html" %}
<input id="new-question" name="question" placeholder="New question (at least 3 letters)" hx-swap-oob="true">
<p id="form-error" class="error" hx-swap-oob="true"></p>
<p id="counts" hx-swap-oob="true">{{ counts.active }} active</p>
```

When an entry is added: the new row is the main reply (added at the end of the table). Three OOB pieces: a fresh **empty** input (this clears the box), an empty error line (this removes an old error), and the new counter.

The page, with an add form and two message areas:

```html
<!-- file: htmx-lab/app/templates/lab_approve.html [B8] -->
{% extends "base.html" %}
{% block title %}Approve lab{% endblock %}
{% block content %}
<h1>Approve lab</h1>
<p id="counts">{{ counts.active }} active</p>
<p id="flash" class="flash"></p>
<table>
  <thead><tr><th>Question</th><th>Votes</th><th>Status</th><th></th></tr></thead>
  <tbody id="rows">
    {% include "_rows.html" %}
  </tbody>
</table>
<form hx-post="/entries" hx-target="#rows" hx-swap="beforeend">
  <input id="new-question" name="question" placeholder="New question (at least 3 letters)">
  <button>Add</button>
</form>
<p id="form-error" class="error"></p>
<h2>Activity log</h2>
<ul id="log"></ul>
<div id="toast" class="toast"></div>
{% endblock %}
{% block scripts %}<script src="/static/toast.js"></script>{% endblock %}
```

Add two colours for messages (replace the CSS file again):

```css
/* file: htmx-lab/app/static/style.css [B8] */
* { box-sizing: border-box; }
body { font-family: system-ui, sans-serif; margin: 0; }
header { padding: 12px 16px; background: #f1f5f9; }
main { padding: 16px; max-width: 800px; }
button { padding: 6px 12px; }
pre { background: #f8fafc; padding: 8px; }
.box { border: 1px solid #cbd5e1; border-radius: 6px; padding: 12px; margin: 12px 0; }
.frame { border: 1px dashed #94a3b8; padding: 8px; margin: 8px 0; }
.badge { padding: 2px 8px; border-radius: 10px; font-size: 12px; background: #e2e8f0; }
.badge-active { background: #dcfce7; }
.badge-invalidated { background: #fee2e2; }
.toast { position: fixed; bottom: 16px; right: 16px; padding: 10px 14px; background: #0f172a; color: #fff; border-radius: 6px; opacity: 0; transition: opacity 200ms; }
.toast.visible { opacity: 1; }
.error { color: #b91c1c; }
.flash { color: #92400e; }
```

### Build, part 3: the Errors lab
A page where you can press a button for every kind of status and see what happens. This route answers with whatever status you ask for. **These two files are a test bench, so you may copy them.** Do type `errors.js` (the sentences for each error are the point of this block).

```python
# file: htmx-lab/app/routes_errors.py [B8]
from fastapi import APIRouter, Request, Response
from fastapi.responses import HTMLResponse

from app.templating import templates

router = APIRouter()


@router.get("/lab/errors")
async def errors_page(request: Request):
    return templates.TemplateResponse(request, "lab_errors.html", {"codes": [200, 204, 404, 409, 422, 500]})


@router.get("/fail/{code}")
async def fail(code: int):
    if code == 204:
        return Response(status_code=204)
    return HTMLResponse(content=f"<p>The server answered {code}.</p>", status_code=code)
```

```html
<!-- file: htmx-lab/app/templates/lab_errors.html [B8] -->
{% extends "base.html" %}
{% block title %}Errors lab{% endblock %}
{% block content %}
<h1>Errors lab</h1>
<p>Press each button. Watch where the answer goes.</p>
{% for code in codes %}
  <button hx-get="/fail/{{ code }}" hx-target="#out">{{ code }}</button>
{% endfor %}

<h2>The normal target</h2>
<div id="out" class="frame">nothing yet</div>
<h2>Where a 422 goes</h2>
<p id="form-error" class="error"></p>
<h2>Where a 409 goes</h2>
<p id="flash" class="flash"></p>
<h2>Our own message (from the error event)</h2>
<p id="problem" class="error"></p>
{% endblock %}
{% block scripts %}<script src="/static/errors.js"></script>{% endblock %}
```

And the script that writes **one clear sentence for each kind of error**:

```js
// file: htmx-lab/app/static/errors.js
function messageFor(status) {
  if (status === 401) {
    return "Please reload the page to sign in again.";
  }
  if (status === 403) {
    return "You are not allowed to do that.";
  }
  if (status === 404) {
    return "We could not find that.";
  }
  if (status >= 500) {
    return "The server had a problem. Please try again.";
  }
  return "Something went wrong (code " + status + ").";
}

document.body.addEventListener("htmx:responseError", (event) => {
  document.querySelector("#problem").textContent = messageFor(event.detail.xhr.status);
});

document.body.addEventListener("htmx:sendError", () => {
  document.querySelector("#problem").textContent = "We could not reach the server.";
});
```

```python
# file: htmx-lab/app/main.py [B8]
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes_actions import router as actions_router
from app.routes_errors import router as errors_router
from app.routes_hello import router as hello_router
from app.routes_poll import router as poll_router
from app.routes_requests import router as requests_router
from app.routes_search import router as search_router
from app.routes_swaps import router as swaps_router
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
```

### Try it
**The Errors lab** (`http://127.0.0.1:8000/lab/errors`). Press each button and write down where something appears.

| Button | What you should see |
| --- | --- |
| 200 | "The server answered 200." in the normal target |
| 204 | nothing changes (no swap, no error) |
| 404 | nothing in the normal target. Under "Our own message": "We could not find that." |
| 409 | "The server answered 409." appears under "Where a 409 goes" |
| 422 | "The server answered 422." appears under "Where a 422 goes" |
| 500 | Under "Our own message": "The server had a problem. Please try again." |

**The Approve lab** (`http://127.0.0.1:8000/lab/approve`):
1. In the add box type `ab` and press Add. A red message appears under the form: "Please enter at least 3 characters."
2. Type `Why do patients stop therapy` and press Add. A new row is added at the end, the box empties and the red message goes. (The counter line is refreshed too, but it still says `2 active`, because a new entry starts as waiting.)
3. Open the Approve lab in **two tabs**. In tab 1 approve "Patient starts by channel". Go to tab 2 (it is out of date and still shows that Approve button) and click it. A 409 comes back: the message "Entry 4 is already approved." appears at the top, and **the row is not changed**.

**No server.** Stop `uvicorn` (Ctrl+C) and press a button on the Errors lab. The "Our own message" line says: "We could not reach the server." That is the `htmx:sendError` event.

### Break it
1. Remove the `422` line from the settings in `base.html`. Reload and press Add with `ab`. The message no longer appears. The 422 answer is dropped (it is an error), and nobody told the person.
2. Remove `"swapOverride": "innerHTML"` from the 409 line. Reload, repeat the two-tab 409 test. The message **replaces** the `#flash` element itself with raw text and later errors have nowhere to go. Put it back.

### Explain
Say aloud: which statuses does htmx 2 swap by default? Where did our 409 message go, and why? What is `htmx:sendError`?

### Recall
1. What does htmx 2 do with a 404 answer, by default?
2. What does `htmx:responseError` tell you?
3. What does `htmx:sendError` tell you?
4. Why does the form field have a default of `""`?

<details><summary>Answers</summary>

1. It does not swap it, and it fires `htmx:responseError`. 2. The server answered with an error status (read `event.detail.xhr.status`). 3. The server could not be reached. 4. Without a default, FastAPI's own validation would answer 422 with JSON, and that text could appear in the page.
</details>

> **Trap.** A server message for a 4xx or 5xx is invisible to htmx 2 unless you allow it in `responseHandling`.

> **Keynote.** Decide, for each status, where its message goes.

> **Where you will use this.** DoD item 7: one clear sentence for each error code, and "reload to sign in again" for a 401.

---

## B9. htmx 4, security, vendoring (15 minutes)

### What you will learn
What changes in htmx 4 (so you are not surprised later), what a strict security policy breaks, and why we keep our own copy of the file.

### Part 1: htmx 4, side by side
htmx 4 exists (4.0.0 came out on 28 August 2026). We use **2.0.11** and keep it. Writers who read the announcement report that the htmx team will keep supporting version 2, and on npm version 4 is still tagged `next`, not `latest`. But you should know the main differences. The list below comes from the official `four.htmx.org` pages.

| Topic | htmx 2.0.11 (ours) | htmx 4 |
| --- | --- | --- |
| How requests are sent | `XMLHttpRequest` | the browser's `fetch()` |
| Settings inherited from a parent | automatic | only with `:inherited`, like `hx-target:inherited` |
| 4xx and 5xx answers | not swapped | **swapped** (only 204 and 304 are not) |
| The error event | `htmx:responseError` | `htmx:response:error` |
| Out-of-band order | OOB first, then main | main first, then OOB |

In this module's tests I ran the rows for inheritance, the 404 answer and the error event name. The other rows come from the official pages and were not run. You will see two of these differences with your own eyes. First get the htmx 4 file (the official 4.0.1 file; it is not minified, about 104 KB):

```
curl -L -o app/static/vendor/htmx4.js https://raw.githubusercontent.com/bigskysoftware/htmx/v4.0.1/dist/htmx.js
openssl dgst -sha384 -binary app/static/vendor/htmx4.js | openssl base64 -A
```

The fingerprint must be exactly `BivyoXHiNijYCSpD4U2yACTWhtepF1zpbeioAObmLqqrXC4JOMj5lRs37Vfz52qm` (this is the value printed in the official four.htmx.org docs for this file). If not, delete the file.

Now a page that can load either version.

```python
# file: htmx-lab/app/routes_versions.py [B9]
from fastapi import APIRouter, HTTPException, Request

from app.templating import templates

router = APIRouter()

SCRIPTS = {"2": "/static/vendor/htmx.min.js", "4": "/static/vendor/htmx4.js"}


@router.get("/lab/version/{which}")
async def version_page(request: Request, which: str):
    if which not in SCRIPTS:
        raise HTTPException(status_code=404)
    return templates.TemplateResponse(request, "lab_version.html", {"which": which, "script": SCRIPTS[which]})
```

```html
<!-- file: htmx-lab/app/templates/lab_version.html [B9] -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Version lab {{ which }}</title>
  <script src="{{ script }}"></script>
</head>
<body>
  <h1>This page loads: {{ script }}</h1>
  <div {% if which == "4" %}hx-target:inherited{% else %}hx-target{% endif %}="#out">
    <button hx-get="/fail/200">Test 1: target set on the parent</button>
  </div>
  <button hx-get="/fail/404" hx-target="#out">Test 2: a 404 answer</button>
  <button hx-get="/fail/204" hx-target="#out">Test 3: a 204 answer</button>
  <div id="out">nothing yet</div>
</body>
</html>
```

This page does not extend `base.html`, so it does not load our 2.x file by mistake. Add the router (and see the final `main.py`):

```python
# file: htmx-lab/app/main.py [B9]
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes_actions import router as actions_router
from app.routes_errors import router as errors_router
from app.routes_hello import router as hello_router
from app.routes_poll import router as poll_router
from app.routes_requests import router as requests_router
from app.routes_search import router as search_router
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
```

Open `http://127.0.0.1:8000/lab/version/2` and then `http://127.0.0.1:8000/lab/version/4`. Press the three buttons on each.

| Test | htmx 2.0.11 | htmx 4.0.1 |
| --- | --- | --- |
| 1: target on the parent | "The server answered 200." appears in the box (inherited) | works only because the page says `hx-target:inherited` |
| 2: a 404 answer | the box does not change | "The server answered 404." **appears** |
| 3: a 204 answer | the box does not change | the box does not change |

If a 4.x page used `hx-target` on the parent (no `:inherited`), test 1 would not use the parent's target. That is why moving from 2 to 4 needs a careful check of every page. We stay on 2.0.11.

**One more difference that can break server code.** In htmx 4 the request headers change: `HX-Target` now looks like `div#out` (the tag and id), and a new `HX-Request-Type` header appears. So read only `HX-Request` on the server, as we did. (From a run in this module's tests.)

### Part 2: a strict security policy
Companies often use a **Content-Security-Policy** (CSP): the server tells the browser "only run code and styles that come from my own address, nothing inline". Your LKIF design says "no inline script", so this matters. Let us see what happens to htmx.

Make a folder for a tiny test **outside** the app: `Python-UI-Course/htmx-lab/labs/b9_csp`. The next four files (and the small style file) are plain pages served by a tiny standard-library server (the same idea as `csp_demo.py` in Module A). **You may copy them.** What matters is to run them and watch. First the small piece of HTML the page will ask for:

```html
<!-- file: htmx-lab/labs/b9_csp/hi.html -->
<p>hi from a file</p>
```

The server (standard library only). It adds a strict policy header to every answer:

```python
# file: htmx-lab/labs/b9_csp/csp_demo.py
"""Serve this folder with a strict Content-Security-Policy. Standard library only.

Run:  python3 csp_demo.py   then open http://127.0.0.1:8766/page_default.html
"""
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8766


class StrictHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Content-Security-Policy", "default-src 'self'")
        super().end_headers()


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", PORT), StrictHandler).serve_forever()
```

Two pages. The first uses htmx as it comes. The second turns off htmx's built-in indicator style and uses our own style file.

```html
<!-- file: htmx-lab/labs/b9_csp/page_default.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>CSP default</title>
  <script src="htmx.min.js"></script>
</head>
<body>
  <button hx-get="hi.html" hx-target="#out" hx-indicator="#spinner">Load</button>
  <span id="spinner" class="htmx-indicator">loading...</span>
  <div id="out"></div>
</body>
</html>
```

```html
<!-- file: htmx-lab/labs/b9_csp/page_fixed.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="htmx-config" content='{"includeIndicatorStyles": false}'>
  <link rel="stylesheet" href="indicator.css">
  <title>CSP fixed</title>
  <script src="htmx.min.js"></script>
</head>
<body>
  <button hx-get="hi.html" hx-target="#out" hx-indicator="#spinner">Load</button>
  <span id="spinner" class="htmx-indicator">loading...</span>
  <div id="out"></div>
</body>
</html>
```

```css
/* file: htmx-lab/labs/b9_csp/indicator.css */
.htmx-indicator { opacity: 0; transition: opacity 200ms ease-in; }
.htmx-request .htmx-indicator, .htmx-request.htmx-indicator { opacity: 1; }
```

Copy the htmx file in, start the server, and open both pages:

```
cd labs/b9_csp
cp ../../app/static/vendor/htmx.min.js htmx.min.js
python3 csp_demo.py
```

Open `http://127.0.0.1:8766/page_default.html`. **Look at the page before clicking anything.** You see the word "loading..." sitting there for no reason. Open the Console: the browser complains that applying an inline style violates the policy.

Why: htmx quietly adds a small `<style>` to the page so that `.htmx-indicator` starts hidden. A strict policy blocks that inline style, so the "loading..." text is visible all the time.

Now open `http://127.0.0.1:8766/page_fixed.html`. The word "loading..." is hidden, and when you press Load it shows briefly, then hides. We turned htmx's own style off (`"includeIndicatorStyles": false`) and wrote the same two rules in an **external** file.

Press **Load** on both pages: the button works under the strict policy (the answer from `hi.html` appears). So the core of htmx works.

**What else a strict policy breaks (from the htmx docs and this module's tests).** Anything that needs JavaScript's `eval`: the `hx-on:click="..."` attributes, and trigger filters like `keyup[key=='Enter']`. A filter that cannot run is **ignored, so the request fires on every key**, not only Enter. That is why we avoided filters.

Now put the lessons into the app. This `base.html` adds two settings to the tag you already have: our own indicator style (no inline style), and the history setting from B5. Edit the one line that starts with `<meta name="htmx-config"`. The stylesheet below is a copy-allowed file.

```html
<!-- file: htmx-lab/app/templates/base.html [B9] -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="htmx-config" content='{"includeIndicatorStyles": false, "historyRestoreAsHxRequest": false, "responseHandling": [
    {"code": "204", "swap": false},
    {"code": "[23]..", "swap": true},
    {"code": "422", "swap": true, "target": "#form-error", "swapOverride": "innerHTML"},
    {"code": "409", "swap": true, "target": "#flash", "swapOverride": "innerHTML"},
    {"code": "[45]..", "swap": false, "error": true},
    {"code": "...", "swap": false}
  ]}'>
  <title>{% block title %}htmx lab{% endblock %}</title>
  <link rel="stylesheet" href="/static/style.css">
  <script src="/static/vendor/htmx.min.js"></script>
</head>
<body>
  <header><a href="/">htmx lab</a></header>
  <main>
    {% block content %}{% endblock %}
  </main>
  {% block scripts %}{% endblock %}
</body>
</html>
```

```css
/* file: htmx-lab/app/static/style.css [B9] */
* { box-sizing: border-box; }
body { font-family: system-ui, sans-serif; margin: 0; }
header { padding: 12px 16px; background: #f1f5f9; }
main { padding: 16px; max-width: 800px; }
button { padding: 6px 12px; }
pre { background: #f8fafc; padding: 8px; }
.box { border: 1px solid #cbd5e1; border-radius: 6px; padding: 12px; margin: 12px 0; }
.frame { border: 1px dashed #94a3b8; padding: 8px; margin: 8px 0; }
.badge { padding: 2px 8px; border-radius: 10px; font-size: 12px; background: #e2e8f0; }
.badge-active { background: #dcfce7; }
.badge-invalidated { background: #fee2e2; }
.toast { position: fixed; bottom: 16px; right: 16px; padding: 10px 14px; background: #0f172a; color: #fff; border-radius: 6px; opacity: 0; transition: opacity 200ms; }
.toast.visible { opacity: 1; }
.error { color: #b91c1c; }
.flash { color: #92400e; }
.htmx-indicator { opacity: 0; transition: opacity 200ms ease-in; }
.htmx-request .htmx-indicator, .htmx-request.htmx-indicator { opacity: 1; }
```

Reload `/lab/poll`: the "Think for one second" button still shows "thinking..." only while it works.

### Part 3: why we keep our own copy
- **We vendor** the file: it is in our repo (`app/static/vendor`). The page works even if a website is down, and nobody can change the file behind our back.
- We **check the fingerprint**. We know it is the real file.
- The htmx docs mention a CDN as the quick start, and also say to think twice about CDNs in production. Your company may not allow public CDNs.
- On the server, **always escape user text** (Jinja does it in `.html` templates, Module A). htmx's security notes say the same: "escape all user content".

### Explain
Say aloud: name two differences between htmx 2 and 4. What did the strict policy break, and how did we fix the indicator?

### Recall
1. Which status does htmx 4 swap that htmx 2 does not?
2. What does `:inherited` mean?
3. Why was "loading..." visible all the time under a strict policy?
4. Why do we keep our own copy of `htmx.min.js`?

<details><summary>Answers</summary>

1. 4xx and 5xx (everything except 204 and 304). 2. In htmx 4, a setting passes down to children only if you write `:inherited`. 3. htmx's built-in inline style was blocked. 4. It works offline, nobody can change it, and we checked it is the real file.
</details>

> **Keynote.** Pin 2.0.11. Know the 4.x differences. Keep indicator styles in your own CSS file.

---

## B10. Review and your ticket (15 minutes)

### Read the code and find the bug (5 minutes)
A good developer can read code and see what is wrong. For each short snippet, **say what is wrong before you read the answer.**

1. A polling strip. The server's reply to `hx-get="/summary"` is `<div id="strip">3 active</div>` with `hx-swap="outerHTML"`. The strip updates once and then stops.
2. A text box `<input hx-get="/x" hx-trigger="change">` with no `name`. The server never gets the text.
3. A search box with `hx-trigger="keyup"`. Typing `market` makes six requests.
4. `hx-push-url="true"` on a search. The route always returns only rows. After you reload, you see bare rows.
5. A route answers a failed form with status 422 and a message, but nothing appears on the page.
6. `hx-trigger="keyup[key=='Enter']"` under a strict security policy. The request fires on every key.
7. A reply contains a bare `<tr id="row-3" hx-swap-oob="true">` as an extra piece. Row 3 never updates.

<details><summary>Answers</summary>

1. The new strip has no `hx-get` and `hx-trigger`, so it does not poll any more (B6). 2. No `name` (B2). 3. No `changed` and `delay` (B4). 4. A pushed address must return a whole page for a normal visit (B5). 5. htmx 2 does not swap 4xx and 5xx unless `responseHandling` allows it (B8). 6. The filter needs `eval`, which the policy blocks, so it is ignored (B9). 7. Table rows must be wrapped in `<template>` for out-of-band swaps (B7).
</details>

### Mastery gate (5 minutes)
Answer aloud, no notes. You pass when you can answer all of them.
1. What does htmx change about links and forms?
2. Predict the request for: a button with `hx-post="/x" hx-vals='{"a":"1"}'`; a text box with `hx-get="/s"` and no name.
3. After `hx-swap="beforeend"`, where does the answer go?
4. Why does a poll answer 204?
5. Write an out-of-band piece that replaces a counter with id `total`.
6. Which statuses swap in htmx 2? In htmx 4?
7. What breaks under a strict security policy?

### Your ticket (5 minutes)
On the **search lab**, add a button **"Waiting only"** that shows only the waiting entries, and puts the address in the address bar. You already know everything you need: a button with `hx-get`, `hx-target` and `hx-push-url`. Check your answer in the solutions file.

---

## Module B checklist

- [ ] I can explain what htmx changes about links and forms, and when I would not use it.
- [ ] I can read `hx-*` attributes and predict the request and the change in the page.
- [ ] I can choose a swap style and a target, including `closest tr`.
- [ ] I can build a debounced search with `input changed delay:300ms`.
- [ ] I can make one URL return a whole page and a fragment.
- [ ] I can build a polling strip that answers 204 when nothing changed.
- [ ] I can update several places from one reply (OOB and `HX-Trigger`).
- [ ] I can decide where each error message goes, and write one clear sentence per error.
- [ ] I know the main differences in htmx 4 and what a strict security policy breaks.
- [ ] I ran the app with `uv` and checked the htmx file's fingerprint.

If one box is empty, fix only that one before Module C.

---

## Exercises

Solutions are in `03_EXERCISES_AND_SOLUTIONS_B.md`.

| ID | Block | Level | Task | Hint |
| --- | --- | --- | --- | --- |
| EB1 | B2 | Easy | Predict, then check, what the Inspector shows for `<button hx-post="/inspect" hx-vals='{"k":"v"}'>` | POST sends values in the body |
| EB2 | B3 | Easy | Predict the page after `hx-swap="afterend"` and `hx-swap="beforebegin"` | Outside the target |
| EB3 | B3 | Medium | Make a "Mark done" button that replaces only its own row | `closest tr` and `outerHTML` |
| EB4 | B4 | Medium | Add a second search box that searches only the "Votes" column text | Same recipe, new route |
| EB5 | B5 | Medium | Make `/entries` also accept `?status=` and test it by typing the address | The route already has `status` |
| EB6 | B6 | Medium | Add a second strip that polls every 5 seconds | Copy the strip, change the number |
| EB7 | B7 | Hard | Make Approve also add the line "approved" to the log with the entry's question | Change `_approved.html` |
| EB8 | B8 | Hard | Add a `/fail/401` button and show "Please reload the page to sign in again." | `messageFor` already handles 401 |

---

## Glossary

| Word | Plain meaning |
| --- | --- |
| htmx | A small JavaScript file that sends requests for you when you add `hx-` words |
| Attribute | A word inside an HTML tag, like `hx-get="/hello"` |
| Request, response | The page asks; the server answers |
| Fragment | A small piece of HTML, not a whole page |
| Swap | Putting a fragment into the page |
| Target | The element that changes (`hx-target`) |
| Trigger | The event that sends the request (`hx-trigger`) |
| Debounce | Wait until the person stops, then send once (`delay:300ms`) |
| Polling | Asking again and again (`every 2s`) |
| Out of band (OOB) | An extra piece in the reply that goes to a different place by its id |
| Header | An extra note on a request or a reply |
| Status code | A number for how it went (200, 204, 404, 409, 422, 500) |
| 204 | Fine, and there is nothing to show |
| Route | A function that answers one address |
| Router | A group of routes in their own file |
| Path parameter | A value in the address, like `/entries/2/approve` |
| Hash (fingerprint) | A short text made from a file. A changed file gives a different one |
| Vendor | Keep a copy of a library in your own project |
| CSP | A rule from the server about what code and styles the page may use |

---

## Further reading (official sources)

- htmx documentation: https://htmx.org/docs/
- htmx reference (every attribute, header and event): https://htmx.org/reference/
- htmx out-of-band swaps: https://htmx.org/attributes/hx-swap-oob/
- htmx `HX-Trigger` response headers: https://htmx.org/headers/hx-trigger/
- htmx example, active search: https://htmx.org/examples/active-search/
- What is new in htmx 4: https://four.htmx.org/docs/whats-new-in-htmx-4
- FastAPI, templates: https://fastapi.tiangolo.com/reference/templating/
- FastAPI, form data: https://fastapi.tiangolo.com/tutorial/request-forms/
- FastAPI, header parameters: https://fastapi.tiangolo.com/tutorial/header-params/
- FastAPI, custom responses (HTML): https://fastapi.tiangolo.com/advanced/custom-response/
- FastAPI, bigger applications (routers): https://fastapi.tiangolo.com/tutorial/bigger-applications/
