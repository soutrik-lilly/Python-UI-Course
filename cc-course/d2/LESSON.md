# Day 2 - CSS (Cascading Style Sheets): making Corner Cup look right on every screen

**Characters:** Priya (the owner of the coffee shop Corner Cup), Meera (a customer), Dev (a barista who runs the staff order board), Rahul (a regular who uses a keyboard and a screen reader), and you (the engineer who builds Corner Cup's website).

## The story
On Day 1 you built Corner Cup's site as plain HTML (HyperText Markup Language): four linked pages, no styling. On Sunday morning Priya forwards six screenshots from her old phone, plus a message from Dev: *"The site looks wrong on my phone. Please fix it."* On your laptop everything looks fine.

| # | What Priya sees | Solved in |
|---|---|---|
| 1 | The "Place order" button is blue. The brand colour is brown | Session 2 |
| 2 | The menu cards stick out past the right edge, so the page scrolls sideways | Session 3 |
| 3 | The header links wrap onto three messy lines | Session 4 |
| 4 | On her tablet the menu is one long column with huge gaps | Session 4 |
| 5 | Dev's order list will not scroll, so late orders vanish | Session 5 |
| 6 | The sign-in popup appears behind the page | Session 5 |

The mystery for the day: **why does the same page look right on your laptop and wrong on Priya's phone?**

## How this day runs
This is Week 1 of the mentor edition (`WEEKS.md`). The process is `method/RUNBOOK.md` in the syllabus folder.

| When | What | Time |
|---|---|---|
| Mon 14 Dec | Session 1: what a page is made of, and how CSS reaches it | 1 h |
| Tue 15 Dec | Session 2: which rule wins (the cascade) | 1 h |
| Wed 16 Dec | Session 3: how big is a box | 1 h |
| Thu 17 Dec | Session 4: lining things up (Flexbox and Grid) | 1 h |
| Fri 18 Dec | Session 5: what scrolls, and what sits on top | 1 h |
| Sat 19 Dec | the Day 2 lab: four layouts on your real site, the exercises, and the staff UI (user interface) kit | about 2 h 45 |
| Sun 20 Dec | recall, the first half of the week's mix-and-match drill, and a first pass through `REVISION_QA.md` (in the weekly review) | 30 min |

**Every session runs the same loop:** **Recall** (5 min, no notes), **Predict** (5 min, write your answer first), **the model** (15 min, read and ask), **Build** (25 min, you type everything), **Break it** (5 min), **Explain back** (5 min, aloud or in your journal).

**The solution gate:** `SOLUTIONS.md` has every answer. Open it only after **25 minutes** of honest work on an exercise, write in your journal where you are stuck, open the solution for that one exercise, and rewrite it from memory the next day.

**Time, honestly:** Day 2 takes all five weekday hours, because it is the foundation everything else stands on. The learning of Days 3 to 5 therefore moves to the weekend, and about 2.5 hours spill into Week 2, whose buffer (4 hours) absorbs it (`WEEKS.md`). The staff UI kit (exercise C1, 30 minutes) comes out of Week 2's buffer too. The problem statements, the answered questions in every section and five additions (11 Dec 2026) add about 1.5 hours to Day 2 in total (Charter R17: depth wins over the calendar).

**What you need:** your starter folder `d2/start/` (your Day 1 site, tidied: `index.html`, `pages/menu.html`, `pages/recipe.html`, `pages/login.html`, `images/lemon-pasta.jpg`, and the stylesheets in `css/`: `old.css`, which you must not edit, and your own `style.css`, which already holds one rule you wrote (below): keep it, Step 3 shows why a later rule beats it). A text editor, and Chrome or Edge with **DevTools (the developer tools built into the browser)**, opened with Cmd+Option+I. You install nothing.

```css
h1 { color: teal; }
```

**From Python:** wherever a CSS idea has a Python counterpart, a short box maps it. CSS is not a programming language, so there are fewer than in later weeks.

---

# Part 1 - Session 1 (Mon 14 Dec): what a page is made of, and how CSS reaches it

**Where we are:** Priya has sent six screenshots, and Dev, who has never opened a stylesheet, asks the right first question: "What is the page made of, and how does styling get onto it?" Before fixing a single screenshot, we build that picture from the ground up.

**Recall (5 min, no notes):** answer recall-bank questions 1 to 3 (Day 1): the steps from a web address to a page; what `curl` codes 6, 7 and 28 mean; 404 versus 500.

**Predict (5 min, write it down):** your `index.html` loads its stylesheet with `href="css/style.css"`. The file `pages/menu.html` sits one folder lower. What exact `href` makes `menu.html` load the same `style.css`? Write it down; the build step checks it.

## 1.1 HTML in ten minutes: elements, attributes, the tree, div and span

**The problem:** You cannot style what you cannot name. Priya's screenshots show broken buttons, cards and lists, and every fix starts by pointing a rule at the right element. Before touching CSS, you need to see the page the way the browser does: a tree of elements.

**HTML (HyperText Markup Language)** is text made of **elements**. An element is an opening tag, its content and a closing tag. An **attribute** adds information inside the opening tag as `name="value"`.

```text
      opening tag              content       closing tag
   <a href="pages/menu.html">  Our menu        </a>
      |
      +-- an attribute:  name = "value"
```

Elements sit inside other elements (**nesting**), which makes a tree: the outer element is the **parent**, the inner one the **child**, children of the same parent are **siblings**, and anything inside at any depth is a **descendant**. The browser builds this tree in memory as the **DOM (Document Object Model)**, and CSS attaches to it.

```text
   html  (index.html; the other three pages share its header and footer)
   +-- head ..... title, meta, link (css/old.css), link (css/style.css)
   +-- body
        +-- header.site-header ..... a.logo, nav (ul, li x4, a), button.btn.order
        +-- main
        |    +-- section.hero ............. h1, p (with a link), button
        |    +-- section#specials ......... h2, div.cards ... article.card x6
        |    +-- section#checkout ......... h2, p, button
        |    +-- section#hours, article#espresso, section#visit
        +-- footer ... p
```

**div and span** are blank containers with no meaning, there only to give CSS something to grab: `<div>` is a **block**, `<span>` is **inline**. Use a meaningful element first (`header`, `nav`, `main`, `section`, `article`, `button`).

| | block | inline | inline-block |
|---|---|---|---|
| starts a new line | yes | no, flows in text | no |
| width | the parent's full width | only its content | as set |
| accepts `width` and `height` (measured in Chrome) | yes | **no**: a `span` given 300 by 80 px stayed only as big as its text | yes: 300 by 80 |
| examples | `div`, `p`, `h1`, `section`, `article` | `a`, `span` | `button` |

**class and id** are the handles CSS uses. `class="card featured"` can be shared by many elements (CSS picks it with `.card`). `id="checkout"` is unique on the page (CSS picks it with `#checkout`). Style with classes; keep ids for link targets, as `href="#hours"` in the hero jumps to `id="hours"`.

**From Python:** if you have used BeautifulSoup, you already know CSS selectors: `soup.select(".card")` finds the same six elements that the CSS rule `.card { ... }` styles, and the parsed tree you walk in BeautifulSoup is the DOM.

**In real life:** Priya's old designer built the page from forty nested `div` elements named `box1` and `red-box`. When the brand turned brown, `red-box` was a lie nobody dared rename, and screen-reader users like Rahul got no landmarks. The new page says what things are.

**Try it.** Open `start/index.html`, right-click the header's Order button, choose **Inspect**, and walk the Elements tree. Count the `article` elements inside `div.cards` (six). Hover nodes and watch their boxes light up.

**Watch out:** class names are case-sensitive (`Card` is not `card`), and two elements with the same id break link targets.

**Where it is used:** every page in every framework; React and Vue still produce this same tree.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. `div` versus `span`?**
<details><summary>Answer</summary>

Both are blank containers with no meaning. A `div` is a block (it starts a new line and takes the full width); a `span` is inline (it flows inside text). Use a meaningful element first (`header`, `nav`, `article`, `button`); use `div` to group blocks for layout and `span` to mark part of a sentence, such as a price.
</details>

**Q2. Block versus inline versus inline-block?**
<details><summary>Answer</summary>

A block starts a new line, takes the parent's width and accepts `width` and `height`. An inline box flows in text and ignores `width` and `height` (measured: a `span` given 300 by 80 px stayed as big as its text). An inline-block flows in text but accepts a size (measured: 300 by 80 px); a `button` is inline-block by default.
</details>

**Q3. `class` versus `id`?**
<details><summary>Answer</summary>

A class can be shared by many elements and selected with a dot; an id must be unique and is selected with a hash. Style with classes: they are reusable and keep specificity low. Keep ids for link targets (an in-page link to `#hours`) and, later, for wiring labels and scripts.
</details>

## 1.2 What CSS is, and how it reaches the page

**The problem:** Four pages, four different looks, and the brand colour copied into each file. Change it once and you must edit four files, and you will miss one. We need one stylesheet that every page loads, with paths that work from every folder.

**CSS (Cascading Style Sheets)** says how the elements look and where they go. A **rule** is a **selector** (which elements) followed by **declarations** (`property: value;`) in braces:

```text
   selector     declaration            declaration
      |         (property: value;)     (property: value;)
      v               v                      v
   .order  {  background: #6b3f1d;    color: white;  }
```

| Way to attach | How | When |
|---|---|---|
| an **external file** | a `link` element in `<head>` (example 1 below) | **always, for a site**: one file styles every page |
| a style block | a `style` element in `<head>` (example 2) | a quick experiment |
| an inline style | a `style` attribute on one element (example 3) | avoid: no reuse, very hard to override |

```html
<!-- 1. An external file (use this) -->
<link rel="stylesheet" href="css/style.css">

<!-- 2. A style block -->
<style>
  h1 { color: brown; }
</style>

<!-- 3. An inline style (avoid) -->
<p style="color: blue">Hello</p>
```

**A relative path** is written from the page that uses it. `index.html` sits next to the `css` folder, so its path is `css/style.css`. A page inside `pages/` must first go **up one folder**, which is what `..` means. Check your prediction in Step 7 of the build.

```text
   start/
   +-- index.html ............. href="css/style.css"
   +-- css/
   |    +-- old.css, style.css
   +-- pages/
        +-- menu.html ......... href="../css/style.css"   (.. = up to start/, then into css/)
```

**Three kinds of path, and the one that bites.** A relative path (`css/style.css`) is resolved from the page's own folder; a root-relative path (`/css/style.css`) from the root of the site; a full address (`https://...`) from anywhere. When you open a file straight from disk, the "root" is your whole disk: measured, `/css/style.css` resolved to `file:///css/style.css`, and the page was unstyled. Root-relative paths are fine once a server serves the site (Day 13); until then, use relative paths.

**From Python:** `..` is exactly `Path(__file__).parent.parent` in pathlib: go up one level, then down into a folder.

**In real life:** Priya wants a Christmas look in December. Because all styling lives in one external file, you swap the file and touch no HTML. And when a path is wrong, the page still works, just unstyled, which is the benefit of Day 1's meaningful HTML.

**Try it.** In `css/style.css`, add the rule below, save, reload `index.html`. Then break the link on purpose by misspelling the file name (the second block), reload, find the `404` in the DevTools **Network** tab, and fix it.

```css
h1 { color: brown; }
```

```html
<link rel="stylesheet" href="css/stlye.css">
```

**Watch out:** CSS never reports errors; a wrong path or a typo silently does nothing.

**Where it is used:** every website; every CSS tool you meet later (Tailwind, component libraries) still produces plain CSS.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. How do HTML and CSS connect?**
<details><summary>Answer</summary>

The page loads a stylesheet with a `link` element; the browser builds the DOM from the HTML; every rule's selector is matched against that tree, and each matching element gets the declarations. HTML never names its styles; the selectors find the elements.
</details>

**Q2. What happens if the stylesheet fails to load?**
<details><summary>Answer</summary>

The page still shows, with the browser's default look: plain, but readable and usable, because the HTML is meaningful. In DevTools the Network tab shows the stylesheet request with a 404, usually caused by a wrong path.
</details>

**Q3. Why use `css/style.css` rather than `/css/style.css` while you build?**
<details><summary>Answer</summary>

A path starting with `/` is resolved from the root of the site. When you open a file directly, the root is your whole disk: measured, it resolved to `file:///css/style.css` and the page was unstyled. The relative path is resolved from the page's own folder and works both from disk and on a server. Root-relative paths are fine once a server serves the site (Day 13).
</details>

## 1.3 Writing CSS: values, shorthand and how mistakes behave

**The problem:** You write a rule, save, reload, and nothing changes. No error appears anywhere, because CSS silently skips whatever it does not understand. You need to know what makes a declaration valid, and how mistakes behave.

Values come in kinds: keywords (`bold`, `auto`), numbers (`1.5`), lengths (`16px`, `1rem`), percentages, colours (`#6b3f1d`), and functions (`var(--brand)`, `min(320px, 100%)`).

**Shorthand.** `margin` and `padding` take one to four values, **clockwise from the top**. Measured in Chrome:

```css
margin: 10px;              /* all four sides 10px */
margin: 10px 20px;         /* top and bottom 10px, left and right 20px */
margin: 1px 2px 3px;       /* top 1px, left and right 2px, bottom 3px */
margin: 1px 2px 3px 4px;   /* top, right, bottom, left */
margin: 0 auto;            /* centres a block with a set width: a 300px box in a 1000px page sat at left 350 */
```

**Mistakes are skipped silently.** Measured:

```css
.a { colour: red; background: yellow; }                  /* typo: ignored; background still applies */
.b { color: red background: yellow; font-weight: 700; }  /* missing semicolon: that line is lost; font-weight survives */
.c { margin: 10; }                                       /* no unit: ignored when the page starts with <!doctype html>; a div keeps 0, a p keeps its 16px */
```

Without `<!doctype html>`, the browser falls into an old **quirks mode** that accepts `margin: 10`, one more reason every page starts with that line.

**Two silent traps that cost real hours.** First, a selector list fails as a whole: if one selector in it is invalid, the browser drops the entire rule (measured: the `h1` below stayed black). `:is()` is forgiving and skips only the invalid part. Second, a shorthand resets every part you leave out: `background: yellow` also sets `background-image` back to `none`, so an earlier gradient disappears (measured).
```css
h1, h2:hovr { color: red; }          /* one typo in the list: the whole rule is dropped */
:is(h1, h2:hovr) { color: red; }      /* forgiving: the h1 is red */
.a { background-image: linear-gradient(red, blue); }
.a { background: yellow; }            /* the shorthand resets background-image to none */
```

**In real life:** Dev's teammate adds `margin: 10` and nothing moves; the Styles pane shows the line as invalid, and `10px` fixes it.

**Try it.** Write each of the three mistakes above into `css/style.css` on purpose and find how DevTools marks each one. Then delete them.

**Watch out:** when a line seems ignored, look at the line **above** it first: a missing semicolon breaks the next declaration.

**Where it is used:** every stylesheet you will read.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. What does `margin: 0 auto` do?**
<details><summary>Answer</summary>

No margin at the top and bottom, and automatic margins left and right that share the leftover space, which centres a block that has a set width or `max-width` (measured: a 300 px box in a 1000 px page sat at left 350).
</details>

**Q2. In which order do four values go?**
<details><summary>Answer</summary>

Clockwise from the top: top, right, bottom, left. Two values mean top and bottom, then left and right; three values mean top, left and right, then bottom.
</details>

**Q3. A rule with a selector list styles nothing. What is the likely cause?**
<details><summary>Answer</summary>

One selector in the list is invalid, so the browser drops the whole rule (measured: an `h1` in a list next to a mistyped pseudo-class stayed black). Fix the typo, or wrap the list in `:is()`, which forgives an invalid part and still matches the rest.
</details>

**Q4. An earlier gradient vanished after you set `background: yellow`. Why?**
<details><summary>Answer</summary>

A shorthand sets every part it covers, and the parts you leave out are reset to their initial values. `background: yellow` also sets `background-image` to `none` (measured). Use the longhand `background-color` when you mean only the colour.
</details>

## 1.4 Seeing what the browser did: browser defaults and the Styles pane

**The problem:** When a style does not apply, guessing wastes hours. The browser already knows which rules matched the element, which one won and which lost, and what it applied before your CSS. You need to read that.

Before you write any CSS, the browser already styles the page. Measured in Chrome with an empty `style.css`: an 8 px page margin, a 32 px bold `h1`, a 24 px bold `h2`, 16 px margins on paragraphs, blue underlined links (`rgb(0, 0, 238)`), grey buttons (`rgb(239, 239, 239)`), and a bulleted list for the nav.

The **Styles** pane (DevTools, Elements tab, click an element) shows every rule that matches it, strongest first, each with its file and line. A **crossed-out** declaration lost to another rule; an invalid one is marked; `element.style` at the top holds inline styles. The **Computed** tab shows the final value of every property.

```text
   Styles pane for the "Place order" button, after this session
   element.style { }                         <-- inline styles (none)
   #checkout .btn        old.css             <-- background: blue;      (wins)
   .order                style.css           <-- background: #6b3f1d;   (crossed out)
   .btn                  style.css
   button                user agent stylesheet   <-- the browser's defaults
```

**In real life:** the old designer pasted `style="background: blue"` onto one button; it shows at the top under `element.style`, found in seconds.

**Try it.** Click the `h1`, and in `element.style` type `font-size: 40px`. Click the number and press the arrow keys (1 per press, Shift for 10). Reload: it is gone. Keep only what you copy into `style.css`.

**Watch out:** DevTools edits are temporary.

**Where it is used:** the first move whenever "my CSS does not work".

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. A style is not applying. How do you debug it?**
<details><summary>Answer</summary>

1. Inspect the element: is the rule listed in the Styles pane at all? If not, the selector does not match (check the class names, which are case-sensitive) or the file did not load (check the Network tab for a 404). 2. Is the declaration crossed out? Another rule won: compare specificity and order. 3. Is it marked invalid? Fix the typo or the unit, and look at the line above for a missing semicolon. 4. Read the final value in the Computed tab.
</details>

**Q2. What are the browser's default styles, and why do they matter?**
<details><summary>Answer</summary>

The browser's own stylesheet applies before yours: an 8 px page margin, a 32 px bold `h1`, 16 px paragraph margins, blue underlined links, grey buttons with their own small font (all measured). Your CSS works on top of them, which is why stylesheets start by resetting a few (the body margin, `box-sizing`) and why buttons need `font: inherit`.
</details>

## Build (25 min): your first styled site
Add each step to `css/style.css`, save, reload, and check **what you should see** (measured in Chrome at a 1000-pixel-wide window).

**Step 1: look at the before.** The defaults from 1.4, and one **blue** "Place order" button, from `old.css`.

**Step 2: page basics.**
```css
*, *::before, *::after { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, sans-serif; line-height: 1.5; color: #2b1d12; background: #fff8ee; }
```
You should see: no page margin, the system font, lines 24 px apart, dark brown text on cream. The headings take the brown colour because text properties **inherit**; the links stay blue and the buttons keep their own small font, because the browser gives those elements their own defaults.

**Step 3: headings and links.** A comma makes a **selector list**: one rule for three kinds of heading.
```css
h1, h2, h3 { line-height: 1.2; color: #6b3f1d; }
a { color: #6b3f1d; }
```

**Step 4: the cards.**
```css
.card { background: #fff; border: 1px solid #d9c9b6; border-radius: 12px; padding: 1rem; margin-bottom: 1rem; }
.price { font-weight: 700; }
```
Six cards get a 1 px border, 12 px corners and 16 px padding.

**Step 5: the buttons.**
```css
.btn { font: inherit; cursor: pointer; border: 0; border-radius: 8px; padding: 0.6rem 1rem; }
.order { background: #6b3f1d; color: #fff; }
.order:hover { background: #4f2d12; }
```
The header and hero buttons turn brown. **"Place order" stays blue.** Leave it: that is screenshot 1, and Session 2 explains it.

**Step 6: page width and nav.**
```css
main { max-width: 60rem; margin: 0 auto; padding: 1rem; }
nav ul { list-style: none; margin: 0; padding: 0; }
nav li { display: inline-block; margin-right: 1rem; }
```
`main` is centred (left edge at 20 px); the links sit in one row. The row trick is a stopgap; Session 4 replaces it with Flexbox.

**Step 7: one stylesheet for all four pages.** In the `<head>` of `pages/menu.html`, `pages/recipe.html` and `pages/login.html`, add the link you predicted. **Check it against 1.2:**
```html
<link rel="stylesheet" href="../css/style.css">
```
Reload each page: all four share one look. Only the home page links `old.css`, so "Place order" is blue only there.

**Step 8: narrow the window to 360 px** (device toolbar, Cmd+Shift+M). Everything still fits. The six problems appear as you add fixed sizes and real layouts in later sessions.

## Break it (5 min)
Change Step 7's link in one page to `href="css/style.css"` (without `..`). Reload: that page loses all styling. Explain in one sentence why, then fix it.

## Explain back (5 min)
In your own words, without notes: (1) how does a rule in `style.css` find an element on `menu.html`? (2) why do headings inherit the brown colour but links do not? (3) what does `..` mean in a path?

**What we know now:** a page is a tree of elements; CSS rules point at them with selectors; one external stylesheet styles all four pages through relative paths. One thing is wrong: "Place order" is blue.

**Next question:** your `.order` rule says brown and five buttons obey. Why does the sixth stay blue, and how does the browser pick between two rules?

---

# Part 2 - Session 2 (Tue 15 Dec): which rule wins

**Where we are:** after Session 1, five of Priya's buttons are brown and "Place order" stays blue. Rahul has a second complaint: on the order page he cannot see where his keyboard is. Both are questions about which rule the browser uses.

**Recall (5 min):** recall-bank questions 4 to 6, plus: "What does `..` mean in `../css/style.css`?"

**Predict (5 min):** three rules, in this order, target the same button. Which colour wins, and why? Write a score for each rule.
```html
<section id="checkout">
  <button class="btn order">Place order</button>
</section>
```
```css
#checkout .btn { background: blue; }
.order { background: brown; }
button.order { background: green; }
```

## 2.1 Selectors, specificity, the cascade and inheritance

**The problem:** Your rule says brown; the button stays blue. Two rules want the same property on one element, and the browser applies only one. Knowing which wins, and why, decides whether a fix works or starts a war.

When several rules set the same property on one element, the **cascade** picks one in rounds:

```text
   every rule that matches
        |
        v
   round 1: importance and origin (an !important declaration beats a normal one)
        |
        v
   round 2: cascade layers (Session 5)
        |
        v
   round 3: SPECIFICITY - the more specific selector wins
        |
        v
   round 4: a tie? the rule written LATER wins
```

**Specificity** is three counts, compared left to right: **ids**, **classes** (including attribute selectors and pseudo-classes like `:hover`), **types** (including pseudo-elements). Combinators and `*` add nothing. One id beats any number of classes.

| Selector | ids, classes, types |
|---|---|
| `button` | 0, 0, 1 |
| `.order` | 0, 1, 0 |
| `button.order` | 0, 1, 1 |
| `#checkout .btn` | 1, 1, 0 |
| `#a .b:hover` | 1, 2, 0 |
| `:not(.x)`, `:is(.a, .b)` | 0, 1, 0 (the weight of their most specific argument) |
| `:where(.a, #b)` | 0, 0, 0 (always zero) |

**Inheritance:** text properties (`color`, `font-family`, `font-size`, `line-height`) pass from parent to child; box properties (`margin`, `padding`, `border`, `background`) never do.

**From Python:** the cascade is a precedence order, like pydantic-settings, where arguments passed in code beat environment variables, which beat the `.env` file, which beat the defaults. The final tie-break is like `{**defaults, **overrides}`: for the same key, the later one wins.

**In real life:** this is screenshot 1. `old.css` has the first rule below, scoring (1, 1, 0); yours is the second, (0, 1, 0). The old rule wins in round 3, before the file order is ever looked at. The tempting fix, `!important`, starts a war: the next person needs `!important` to beat yours.
```css
#checkout .btn { background: blue; }   /* old.css: (1, 1, 0) */
.order { background: #6b3f1d; }       /* yours:   (0, 1, 0) */
```

**Try it.** Predict, then check in DevTools: `nav a` (0, 0, 2); `.site-header .logo` (0, 2, 0); `main section h2` (0, 0, 3); `#checkout .btn.order` (1, 2, 0); `.hero button.order:hover` (0, 3, 1). Hover a selector in the Styles pane: DevTools shows its specificity.

**Watch out:** id selectors in CSS and deeply nested selectors make later overrides painful.

**Where it is used:** every stylesheet; it is why utility-class tools such as Tailwind (Day 5) style with single classes.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. What is the specificity of `#a .b:hover`, and of `div p.b`? Which wins?**
<details><summary>Answer</summary>

`#a .b:hover` is (1, 2, 0): one id, one class, one pseudo-class. `div p.b` is (0, 1, 2). The first wins, because the counts are compared from the left and one id beats any number of classes.
</details>

**Q2. Name the four rounds of the cascade.**
<details><summary>Answer</summary>

Importance and origin (an `!important` declaration beats a normal one); cascade layers (a later layer beats an earlier one); specificity; and finally the order in the source, where the later rule wins a tie.
</details>

**Q3. Which properties inherit, and how do you force inheritance?**
<details><summary>Answer</summary>

Text properties inherit (`color`, `font-family`, `font-size`, `line-height`); box properties never do (`margin`, `padding`, `border`, `background`). The keyword `inherit` forces it: `font: inherit` makes a button take its parent's font instead of the browser's default.
</details>

## 2.2 Colour, contrast, opacity and custom properties

**The problem:** The brand colour is repeated in forty places, grey text is too faint to read, and a dimmed card also dims its button. Colour must be written once, readable by everyone, and faded only where you mean it.

The same colour can be written as a name, **hex** (`#6b3f1d`), **RGB (red, green, blue)** (`rgb(107 63 29)`) or **HSL (hue, saturation, lightness)** (`hsl(26 57% 27%)`, easier for lighter and darker shades).

**Contrast** is the brightness difference between text and its background. **WCAG (Web Content Accessibility Guidelines)**, the standard from the **W3C (World Wide Web Consortium)**, asks at level **AA (the usual middle level of conformance)** for **4.5 : 1** for normal text, **3 : 1** for large text (24 px, or about 18.67 px bold) and for focus rings and control parts. Ratios are not rounded: 4.499 fails. Computed with the WCAG formula:

| Text on background | Ratio | Passes 4.5 : 1 |
|---|---|---|
| brown `#6b3f1d` on cream `#fff8ee` | 8.46 : 1 | yes |
| white on brown `#6b3f1d` | 8.92 : 1 | yes |
| grey `#999999` on white | 2.85 : 1 | **no** |
| grey `#767676` on white | 4.54 : 1 | yes |
| tan `#c9a27a` on cream | 2.23 : 1 | **no** |

**Opacity** fades an element **and everything inside it**; a transparent colour (`rgb(0 0 0 / 0.5)`) fades only that colour. **Custom properties** are named values you reuse:

```css
:root { --brand: #6b3f1d; --cream: #fff8ee; }
.order { background: var(--brand); color: white; }
.card  { border: 1px solid var(--brand, #333); }   /* #333 is used if --brand is missing */
```

**From Python:** a custom property on `:root` is a module-level constant every component reads; change it once and every use changes.

**In real life:** Priya darkens the brand brown: one line, forty places updated. Dimming a sold-out card with `opacity: 0.5` also fades its text below 4.5 : 1 and fades its button, so use a lighter background and a label instead.

**Try it.** Move your brown into `--brand` and use `var(--brand)` everywhere. In DevTools, click the colour square next to a `color` value: the picker shows the contrast ratio.

**Watch out:** light-grey placeholder text is the most common contrast failure.

**Where it is used:** every design system stores colours as custom properties; dark mode (Day 3) is a second set of values for the same names.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. `opacity: 0.5` versus `rgb(0 0 0 / 0.5)`?**
<details><summary>Answer</summary>

`opacity` fades the element and everything inside it, text and buttons included, and it creates a stacking context. A colour with transparency fades only that one colour, for example a backdrop's background.
</details>

**Q2. What contrast does body text need?**
<details><summary>Answer</summary>

At least 4.5 : 1 against its background (WCAG level AA); large text (24 px, or about 18.67 px bold) and focus rings need 3 : 1. Measured on Corner Cup: brown on cream is 8.46 : 1 and passes; `#999999` on white is 2.85 : 1 and fails.
</details>

**Q3. When is the fallback in `var(--brand, #333)` used?**
<details><summary>Answer</summary>

When `--brand` is not defined for that element (it was never set, or it is set somewhere that does not apply). It is a safety net for components that may be used outside the theme.
</details>

## 2.3 Pseudo-classes and pseudo-elements

**The problem:** Rahul presses Tab and cannot see where he is, and buttons give no sign they react. Styles must change with an element's state (hovered, focused, disabled), and sometimes target only a part of it.

A **pseudo-class** selects by state or position (`:hover`, `:focus-visible`, `:disabled`, `:first-child`, `:not()`); a **pseudo-element** selects a part of an element (`::before`, `::after`, `::placeholder`, `::marker`).

```css
.order:hover         { background: #4f2d12; }
:focus-visible       { outline: 3px solid #1a73e8; outline-offset: 2px; }
nav li:first-child a { font-weight: 700; }
.price::before       { content: "$"; }
```

**In real life:** Rahul tabs through the page and cannot see where he is, because someone wrote the rule below. The `:focus-visible` rule gives keyboard users a clear ring without showing one on every mouse click.
```css
* { outline: none; }   /* never do this without a replacement */
```

**Try it.** Add the four rules above. Hover a card; press Tab through the page. Use the `:hov` button in the Styles pane to force `:hover` without the mouse.

**Watch out:** a phone has no hover, so nothing important may depend on `:hover` alone; text added with `content:` is decoration, not reliably read by screen readers.

**Where it is used:** hover and focus feedback on every control; zebra stripes with `:nth-child`.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Pseudo-class versus pseudo-element?**
<details><summary>Answer</summary>

A pseudo-class (one colon) selects a whole element by state or position: `:hover`, `:focus-visible`, `:disabled`, `:first-child`. A pseudo-element (two colons) selects a part of an element, or adds one: `::before`, `::after`, `::placeholder`, `::marker`.
</details>

**Q2. Why `:focus-visible` instead of `:focus`?**
<details><summary>Answer</summary>

`:focus` also matches after a mouse click, which is why designers used to remove the ring for everyone, leaving keyboard users lost. `:focus-visible` shows the ring when the browser judges it is needed (keyboard use), so the ring can stay.
</details>

**Q3. Why must nothing important depend on `:hover` alone?**
<details><summary>Answer</summary>

Touch screens have no hover, and keyboard users never hover. Anything shown only on hover (a menu, an explanation, a button) is invisible to them; show it on focus as well, or make it always visible.
</details>

## Build (25 min): the blue button and the focus ring
1. Fix "Place order" **without** editing `old.css` and without `!important`: add the rule below at the end of `style.css`. It now ties with the old rule at (1, 1, 0) and comes later, so it wins. In DevTools, the crossed-out line is now in `old.css`.
   ```css
   #checkout .btn { background: var(--brand); }
   ```
2. Put every brand colour into custom properties.
3. Add the `:focus-visible` rule and Tab through all four pages.

## Break it (5 min)
Add the rule below. Every order button turns red. Then try to make one button green without `!important`: you cannot. Delete it, and write in your journal why `!important` spreads.
```css
.order { background: red !important; }
```

## Explain back (5 min)
(1) The four rounds of the cascade, in order. (2) Why did writing your rule later not help at first? (3) What would cascade layers change (preview of Session 5)?

**What we know now:** "Place order" stayed blue because an id rule beat a class rule in the specificity round; Rahul's focus ring is back. Priya's screenshot 1 is fixed.

**Next question:** Priya's second screenshot shows cards poking out past the right edge of her 360-pixel phone. A card you make 340 px wide should fit. How big is a box, really?

---

# Part 3 - Session 3 (Wed 16 Dec): how big is a box

**Where we are:** the colours and the focus ring are right. Now sizes: Priya's cards overflow her phone, and Dev's order board hides its bottom buttons under the phone's toolbar.

**Recall (5 min):** recall-bank questions 7 and 8, plus: "Name the four rounds of the cascade."

**Predict (5 min):** a card has `width: 340px`, `padding: 16px` on each side and a 1 px border, with the default settings. How wide is it on screen, and does it fit a 360 px phone?

## 3.1 The box model, box-sizing, margin collapse and display

**The problem:** A card you made 340 px wide overflows a 360 px phone. A size in CSS is not what it seems until you know what `width` measures and how margins combine.

Every element is a box of four layers:

```text
   +-------------------------------------------+
   |  margin   (space outside)                  |
   |   +-----------------------------------+    |
   |   |  border   (the line)               |    |
   |   |   +---------------------------+    |    |
   |   |   |  padding  (space inside)   |    |    |
   |   |   |   +-------------------+   |    |    |
   |   |   |   |     content       |   |    |    |
   |   |   |   +-------------------+   |    |    |
   |   |   +---------------------------+    |    |
   |   +-----------------------------------+    |
   +-------------------------------------------+
```

By default (`box-sizing: content-box`) `width` is the content only, and padding and border are **added**. With `border-box`, `width` includes them. Measured: `width: 340px`, 16 px padding, 1 px border is **374 px** in `content-box` and **340 px** in `border-box`. That is why Session 1's first rule was the `border-box` reset; Tailwind's base stylesheet starts the same way.

**Margin collapse:** two vertical margins that meet merge into the larger one (24 px and 16 px make a 24 px gap), between siblings, between a parent and its first or last child when nothing separates them, and in empty blocks. Margins of floats, absolutely positioned elements, flex items and grid items never collapse; horizontal margins never collapse.

**`display`** decides how a box takes part in layout: `block`, `inline`, `inline-block`, `none`, `flex` (Session 4), `grid` (Session 4).

**In real life:** screenshot 2. Without the reset, each card is 374 px on a 360 px phone: 14 px too wide, so the page scrolls sideways. On your 1440 px laptop the extra 14 px is invisible.

**Try it.** Comment out the reset, add the rule below, and read the box model diagram at the bottom of the Styles pane (340 + 32 + 2). Narrow to 360 px and watch the overflow. Restore the reset.
```css
.card { width: 340px; }
```

**Watch out:** if a child's top margin seems to push its parent down, that is parent-child collapse; a little padding on the parent stops it.

**Where it is used:** every box; when something is "a few pixels too wide", suspect `content-box`.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. What does `border-box` change? Give the numbers.**
<details><summary>Answer</summary>

It makes `width` include padding and border. A card with `width: 340px`, 16 px padding and a 1 px border is 374 px wide with the default `content-box`, and exactly 340 px with `border-box` (both measured). That 14 px is what made Priya's page scroll sideways.
</details>

**Q2. When do margins collapse, and when never?**
<details><summary>Answer</summary>

Vertical margins collapse into the larger one: between siblings, between a parent and its first or last child when no padding, border or content separates them, and in empty blocks. They never collapse horizontally, and never for flex items, grid items, floats or absolutely positioned boxes.
</details>

## 3.2 Units

**The problem:** A layout that is perfect on your laptop breaks on Priya's phone, and Dev's buttons hide under the browser's toolbar. Fixed pixels and the wrong viewport unit are the usual causes.

| Unit | Relative to | Use for |
|---|---|---|
| `px` | a fixed screen dot | borders, shadows |
| `rem` | the root font size (16 px by default) | font sizes and spacing that respect the user's text-size setting |
| `em` | the element's own font size | padding that grows with its text |
| `%` | the parent | widths inside flexible parents |
| `vw`, `vh` | 1% of the window | full-window sections (with care) |
| `dvh` | 1% of the **dynamic** visible height | full-height layouts on phones |
| `ch` | the width of "0" | readable line length: `max-width: 65ch` |

**The `100vh` problem:** on a phone `vh` assumes the toolbars are hidden, so `100vh` is taller than the visible area while they show. `dvh` follows the real height (Chrome 108, Safari 15.4, Firefox 101 and later). Two caveats: `vw` ignores a classic scrollbar, and the on-screen keyboard does not change these units.

```css
.shell { height: 100vh; height: 100dvh; }   /* a fallback first, then the real value */
```

**In real life:** Dev's board uses `height: 100vh`; on his phone the "Mark ready" row sits under the toolbar. `100dvh` fixes it.

**Try it.** Add the first rule below: a card's `1rem` padding becomes 20 px (measured). Remove it. Then add the second rule and resize.
```css
html { font-size: 20px; }
.hero p { max-width: 65ch; }
```

**Watch out:** fixed pixel widths are the classic reason a page works on a laptop and not on a phone.

**Where it is used:** `rem` throughout design systems; `dvh` for app shells on phones.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. `rem` versus `em` versus `px`?**
<details><summary>Answer</summary>

`px` is fixed (good for borders and shadows). `rem` follows the root font size and respects the user's text-size setting (measured: with the root at 20 px, a `1rem` padding became 20 px); use it for font sizes and spacing. `em` follows the element's own font size, so it compounds when nested; use it for padding that should grow with its text.
</details>

**Q2. `vh` versus `dvh`, and how do you write the fallback?**
<details><summary>Answer</summary>

`vh` assumes the phone's toolbars are hidden, so `100vh` is taller than the visible area while they show. `dvh` follows the visible height. Write the old value first, so a browser that does not know `dvh` keeps it:

```css
.shell { height: 100vh; height: 100dvh; }
```
</details>

## 3.3 Typography

**The problem:** A drink name wraps onto four lines and breaks its card, and very long lines tire the reader. Text needs a font that appears instantly, a readable size and line length, and a clean way to cut overflow.

A **font stack** lists fonts to try (`system-ui, sans-serif`: the device's own font, nothing to download). A **type scale** is a few sizes that grow by a steady step (1, 1.25, 1.5, 2 rem). `line-height: 1.5` with **no unit** is inherited as a ratio, so each child works from its own font size.

```css
.title { overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }   /* one line, then "..." */
.blurb { display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 3; overflow: hidden; }
```

The prefixed `-webkit-line-clamp` works in all current browsers; check MDN (Mozilla Developer Network) for the status of the standard, unprefixed property before relying on it.

**In real life:** "Cinnamon Oat Flat White with Salted Caramel and Extra Shot" wraps to four lines on a narrow card; the ellipsis keeps it on one.

**Try it.** Add the rules below (the `.title` rule from above, applied to `.card h3`): the long name is cut with an ellipsis (measured). Remove the `max-width` afterwards.
```css
.card { max-width: 14rem; }
.card h3 { overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
```

**Watch out:** the ellipsis needs all three declarations; inside a flex or grid item it may also need `min-width: 0` (Session 4).

**Where it is used:** product titles, table cells, card blurbs.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Why does truncating text take three properties?**
<details><summary>Answer</summary>

Each does one job: `overflow: hidden` clips the text, `white-space: nowrap` keeps it on one line so there is something to clip, and `text-overflow: ellipsis` draws the "...". Inside a flex or grid item, add `min-width: 0` so the item can shrink at all.

```css
.title { overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
```
</details>

**Q2. Why write `line-height` without a unit?**
<details><summary>Answer</summary>

A unitless value is inherited as a ratio, so every child computes its own line height from its own font size. With a unit (`24px` or `1.5em`), children inherit the computed length, and a heading with large text gets lines that are too tight.
</details>

## 3.4 Borders, radius, shadows and outlines

**The problem:** The cards look flat, and someone removed the focus outline, so Rahul is lost. Edges, depth and the focus ring are small properties with big effects, and one of them is about access, not looks.

```css
.card { border: 1px solid #d9c9b6; border-radius: 12px; box-shadow: 0 2px 6px rgb(0 0 0 / 0.15); }
```

An **outline** is drawn outside the box, takes no space and is the browser's **focus ring**. Never remove it without a replacement, and give the ring at least 3 : 1 contrast.

**In real life:** a designer's rule that removed every outline (below) left Rahul lost; Session 2's `:focus-visible` rule replaced it.
```css
* { outline: none; }
```

**Try it.** Add the shadow and a stronger one on `.card:hover`. Tab through a page: every link and button shows the ring.

**Watch out:** a border adds to a box's size in `content-box`; an outline never does.

**Where it is used:** cards, inputs, buttons; design systems' elevation levels are sets of shadows.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Outline versus border?**
<details><summary>Answer</summary>

A border is part of the box and adds to its size in `content-box`; an outline is drawn outside the box, takes no space, and is what browsers use for the focus ring. Use outlines for focus, borders for design.
</details>

**Q2. Why is `outline: none` a problem, and what do you write instead?**
<details><summary>Answer</summary>

It removes the only sign of where keyboard focus is. Replace it, never just remove it, with a visible ring that has at least 3 : 1 contrast:

```css
:focus-visible { outline: 3px solid #1a73e8; outline-offset: 2px; }
```
</details>

## Build (25 min): sizes that survive a phone
1. Prove the 374 versus 340 result yourself (3.1), then keep the reset.
2. Give the hero paragraph `max-width: 65ch`; truncate long card titles at narrow widths.
3. Add the card shadow and a hover shadow.
4. Test every page at 360 px and at 1440 px.

## Break it (5 min)
Add the rule below and look at 360 px: find the overflow with DevTools (the element that is wider than the page). Remove it.
```css
.card { width: 400px; }
```

## Explain back (5 min)
(1) `content-box` versus `border-box` with numbers. (2) Why `dvh`? (3) Which unit for a font size, and why?

**What we know now:** the cards overflowed because `content-box` made them 374 px on a 360 px phone; units, typography and outlines now behave. Screenshot 2 is fixed.

**Next question:** the cards fit, but Priya's header wraps onto three messy lines and the menu is one long column on her tablet. How do we line items up in a row, and in rows and columns?

---

# Part 4 - Session 4 (Thu 17 Dec): lining things up

**Where we are:** sizes behave. Now arrangement: Priya's header wraps badly (screenshot 3) and her tablet shows one long column of cards with gaps (screenshot 4). Dev needs his order rows to keep the "Done" button on screen.

**Recall (5 min):** recall-bank questions 9 and 10, plus: "Why is `100vh` wrong on a phone?"

**Predict (5 min):** a row holds a long order name that cannot wrap and a "Done" button, inside a 320 px box. With nothing else set, does the button stay inside the row?

## 4.1 Flexbox: one direction

**The problem:** The header links wrap onto three messy lines, and the Order button will not move to the far end. Laying items along a line, sharing the space and pushing one aside is the job of Flexbox.

**Flexbox** lays out the children of one element along a line. `display: flex` makes the element a **flex container** and its children **flex items**. Everything is described with two axes:

```text
   flex-direction: row (default)           flex-direction: column
   main axis  -------------------->        main axis  |
   +--------+--------+--------+                       v
   | item 1 | item 2 | item 3 |            +--------+
   +--------+--------+--------+            | item 1 |
   cross axis |                            +--------+
              v                            | item 2 |
```

| On the container | Does | On an item | Does |
|---|---|---|---|
| `flex-direction` | sets the main axis | `flex-grow` | share of spare space |
| `justify-content` | places items **along** the main axis | `flex-shrink` | share of the shortfall |
| `align-items` | places items **across** it | `flex-basis` | starting size |
| `gap` | space between items | `margin-left: auto` | pushes the item to the far end |
| `flex-wrap` | lets items wrap | `align-self` | overrides `align-items` |

`flex: 1` means `1 1 0%` (share spare space equally); `flex: auto` is `1 1 auto`; `flex: none` is `0 0 auto`; the default is `0 1 auto` (from MDN).

```css
.site-header { display: flex; flex-wrap: wrap; align-items: center; gap: 0.75rem 1.5rem; padding: 0.75rem 1rem; }
.site-header nav ul { display: flex; flex-wrap: wrap; gap: 1rem; list-style: none; margin: 0; padding: 0; }
.site-header .order { margin-left: auto; }
```

**In real life:** screenshot 3: the header had no `flex-wrap` and no `gap`. A chat composer (a text box with `flex: 1` beside a fixed Send button) is the same tool.

**Try it.** Replace Session 1's `inline-block` nav with the rules above and drag the window down to 360 px.

**Watch out:** after `flex-direction: column`, `justify-content` works vertically.

**Where it is used:** nav bars, toolbars, button groups, the inside of a card.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. `justify-content` versus `align-items`?**
<details><summary>Answer</summary>

`justify-content` places the items along the main axis (left to right in a row); `align-items` places them across it (top to bottom in a row). With `flex-direction: column` the two swap directions on screen.
</details>

**Q2. What does `flex: 1` mean?**
<details><summary>Answer</summary>

`flex: 1 1 0%`: the item may grow, may shrink, and starts from zero, so the spare space is shared equally among such items. The default is `0 1 auto`: do not grow, may shrink, start from the content size.
</details>

**Q3. Why `gap` instead of margins between items?**
<details><summary>Answer</summary>

`gap` puts space only between items, never at the outer edges, and needs no exceptions for the first or last item; with margins you fight the extra edge space and margin collapse rules. It also works the same way in Grid.
</details>

## 4.2 Centring, and the minimum-size trap

**The problem:** A sign-in popup sits in a corner, and a long order name pushes the Done button off the row. Centring and the minimum-size trap are the first two Flexbox problems everyone meets.

| Method | Code | Best for |
|---|---|---|
| Flexbox | example 1 below | one or a few items |
| Grid | example 2 | one item, least code |
| auto margins | example 3 | one child |
| text | example 4 | text and inline items only |

```css
/* 1. Flexbox */
.box { display: flex; justify-content: center; align-items: center; }
/* 2. Grid */
.box { display: grid; place-items: center; }
/* 3. Auto margins, on the one child of a flex or grid container */
.child { margin: auto; }
/* 4. Text and inline items only */
.box { text-align: center; }
```

**The trap:** a flex item will not shrink below its content's size. That is deliberate (it protects buttons from crushing their text), but content that **cannot wrap** (text with `white-space: nowrap`, a long word with no break points, a wide image) then pushes everything else out. Two cures, each enough alone (measured): `min-width: 0` (the text then spills visibly), or `overflow: hidden` (the item clips, so it may be smaller than its content).

```css
.order-row { display: flex; gap: 0.5rem; }
.order-row .name { flex: 1; min-width: 0; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
```

**In real life:** Dev's row with a long no-wrap order name grew to 466 px on our test machine (your number depends on your font) and pushed "Done" out of a 320 px row.

**Try it.** Build three rows in a scratch file: one with nothing extra, one with `min-width: 0`, one with `overflow: hidden` and the ellipsis. Compare them in a 320 px box.

**Watch out:** text with spaces or hyphens wraps and never triggers the trap; test with an unbroken string.

**Where it is used:** rows of a name and an action: orders, files, messages.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Why does a long name push the Done button out of the row, and why does `min-width: 0` fix it?**
<details><summary>Answer</summary>

A flex item's automatic minimum width is its content's width, so an unbreakable name never shrinks below itself and pushes the button past the edge (measured in a 320 px row). `min-width: 0` removes that minimum, so the name can shrink; add the ellipsis rule to cut it cleanly. `overflow: hidden` alone also works, because a scroll container's minimum is zero.
</details>

**Q2. Name four ways to centre a box.**
<details><summary>Answer</summary>

Flexbox with `justify-content` and `align-items` set to `center`; Grid with `place-items: center`; auto margins on the one child of a flex or grid container; `text-align: center` for text and inline content. For one block with a set width in normal flow, `margin: 0 auto` centres it horizontally.
</details>

## 4.3 Grid: rows and columns together

**The problem:** Dev's board needs a top bar, a sidebar and a content area that line up exactly, and price columns that align. That needs rows and columns at the same time: Grid.

**Grid** places children into a table of **tracks** (rows and columns) separated by **lines**. `fr` is a fraction of the leftover space.

```text
   column lines  1        2        3        4
   row line 1 -- +--------+--------+--------+
                 |  cell  |  cell  |  cell  |
   row line 2 -- +--------+--------+--------+
```

```css
.cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; }
.card:first-child { grid-column: 1 / -1; }   /* from the first line to the last */
```

Measured on your styled home page at 1000 px: three columns of about 299 px each (928 px of content, minus two 16 px gaps, divided by three); the first card spanning all is 928 px; `200px 1fr 2fr` gives 200, 232 and 464 px.

**Naming the areas.** For a page shell, `grid-template-areas` draws the layout as text, which is easier to read and change than line numbers. Measured at 1000 by 600: the top bar spans both columns at 56 px tall, the sidebar is 220 px wide, and the main area takes the other 780 px.
```css
.shell {
  display: grid;
  grid-template-columns: 220px 1fr;
  grid-template-rows: auto 1fr;
  grid-template-areas:
    "top  top"
    "side main";
}
.topbar  { grid-area: top; }
.sidebar { grid-area: side; }
.content { grid-area: main; }
```

**In real life:** Dev's staff board (a top bar, a sidebar, a content area) and a price list whose prices must line up are Grid jobs.

**Try it.** Turn `.cards` into the three-column grid, span the first card, then try `200px 1fr 2fr`. In the Elements tab, click the **grid** badge to overlay the lines.

**Watch out:** an `fr` track means "at least its content, then a fraction"; that "at least" matters in Session 5.

**Where it is used:** page shells, dashboards, galleries, forms with aligned labels.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. What is `fr`?**
<details><summary>Answer</summary>

A fraction of the space left in the grid after fixed sizes and gaps. Measured with `200px 1fr 2fr` in 928 px with two 16 px gaps: 200, 232 and 464 px, because the remaining 696 px is split into three equal parts and the last column takes two.
</details>

**Q2. How do you make one item span all the columns?**
<details><summary>Answer</summary>

Place it from the first column line to the last: `grid-column: 1 / -1` (negative numbers count from the end). Measured: the first card spanned the full 928 px.
</details>

**Q3. Why use `grid-template-areas` for a page shell?**
<details><summary>Answer</summary>

It draws the layout as text, so anyone can read it and change it without counting line numbers. Each item is given a name with `grid-area`, and the strings place it. Measured at 1000 by 600: the top bar spanned both columns at 56 px tall, the sidebar was 220 px wide and the main area took the other 780 px.
</details>

## 4.4 Responsive galleries: `auto-fit` and `minmax`

**The problem:** On Priya's tablet the menu is one long column with gaps, and writing a media query for every screen width would never end. One rule should give the right number of columns at any width.

```css
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(220px, 100%), 1fr)); gap: 1rem; }
.card  { display: flex; flex-direction: column; }
.card .order { margin-top: auto; }   /* every Order button sits at the bottom of its card */
```

Read it as "as many columns as fit at 220 px or more, sharing the rest". Measured on your styled page: 1 column at 360 px, 2 at 700 px, 4 at 1000 and 1200 px, with no media queries. `auto-fill` keeps empty tracks; `auto-fit` collapses them: with two cards at 1000 px, they stretched to 456 px each with `auto-fit` and stayed 220 px with `auto-fill`. `min(220px, 100%)` stops the minimum from overflowing a screen narrower than 220 px.

**In real life:** screenshot 4. The cards had fixed widths in normal flow, so a tablet showed one column with gaps. One rule fixes every width.

**Try it.** Apply the rule, resize from 1200 px to 360 px, then delete four cards and compare `auto-fit` with `auto-fill`.

**Watch out:** `minmax(300px, 1fr)` overflows a 280 px phone; use `min(300px, 100%)`.

**Where it is used:** product listings, photo galleries, dashboards of tiles.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. `auto-fit` versus `auto-fill`?**
<details><summary>Answer</summary>

Both make as many columns as fit. With fewer items than columns, `auto-fill` keeps the empty columns and `auto-fit` collapses them so the items stretch. Measured with two cards at 1000 px: 456 px each with `auto-fit`, 220 px with `auto-fill`.
</details>

**Q2. How do you make cards equal in height with their buttons aligned?**
<details><summary>Answer</summary>

Grid already makes the items of one row equally tall. Make each card a flex column and give its button `margin-top: auto`, which absorbs the free space above it, so every button sits at the bottom of its card (measured: the bottoms of a row's buttons matched).
</details>

## 4.5 Choosing: Flexbox or Grid (Decision Card 1)

**The problem:** Most layouts can be built with either Flexbox or Grid, and the wrong choice costs extra code and breaks when the content changes. You need a quick rule you can defend.

**Rule of thumb:** one axis, Flexbox; rows **and** columns that must line up, Grid; nest them, **Grid for the page, Flexbox inside components**. The full card is in `DECISION_PLAYBOOK.md` (Card 1).

| Region of Corner Cup | Tool | Why |
|---|---|---|
| header links | Flexbox | one line that shares space |
| menu gallery | Grid | rows and columns, count follows the width |
| staff board shell | Grid | top bar, sidebar and content line up |
| inside a card | Flexbox | one column, button at the bottom |
| sign-in form labels and fields | Grid | two aligned columns |

```css
/* Grid for the page, Flexbox inside a component */
.shell { display: grid; grid-template-columns: 220px minmax(0, 1fr); }
.card  { display: flex; flex-direction: column; }
.card .order { margin-top: auto; }
```

**In real life:** a pricing table built with wrapping Flexbox looks right until one description is longer and the rows stop lining up; as a Grid they line up by construction.

**Try it (the mix-and-match drill, part 1):** build the header **twice**, once with Flexbox and once with Grid, and the gallery **twice**, with `flex-wrap` and with Grid `auto-fit`. Write a decision record for each (the format is in `STACK_ATLAS.md`, section 6).

**Watch out:** do not use Grid for one row of buttons, or fake columns with wrapping Flexbox.

**Where it is used:** every layout decision you make from now on.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Flexbox or Grid for a nav bar, a dashboard, and the inside of a card?**
<details><summary>Answer</summary>

Nav bar: Flexbox (one line that shares space). Dashboard: Grid (rows and columns must line up). Inside a card: Flexbox (one column, button pushed to the bottom). The general rule: Grid for the page, Flexbox inside components.
</details>

**Q2. When is the wrong choice a real problem?**
<details><summary>Answer</summary>

Wrapping Flexbox for a table-like layout (prices, form labels) looks right until one text is longer, then the columns stop lining up; Grid aligns them by construction. Grid for a simple row of buttons works but costs more code than Flexbox for no benefit.
</details>

## Build (25 min): the header and the gallery
1. The header with Flexbox (4.1). 2. The gallery with `auto-fit` (4.4), equal heights and aligned buttons. 3. Check 360, 700, 1000 and 1440 px on all four pages.

## Break it (5 min)
Remove `flex-wrap: wrap` from the header and narrow to 360 px. Then remove `min(…)` from the gallery and narrow to 200 px. Explain each failure.

## Explain back (5 min)
(1) Main axis versus cross axis. (2) Why the minimum-size trap exists. (3) `auto-fit` versus `auto-fill` with numbers.

**What we know now:** Flexbox lines items up in one direction, Grid in rows and columns; the header and the gallery now survive every width. Screenshots 3 and 4 are fixed.

**Next question:** two screenshots remain, both about Dev's staff board: his order list will not scroll, and the sign-in popup hides behind the page. What decides what scrolls, and what sits on top?

---

# Part 5 - Session 5 (Fri 18 Dec): what scrolls, and what sits on top

**Where we are:** layouts work. Dev's order list does not scroll (screenshot 5), and Meera's sign-in popup sits behind the page (screenshot 6). The last session also previews the newest CSS tools.

**Recall (5 min):** recall-bank questions 11 and 12, plus: "When Flexbox, when Grid?"

**Predict (5 min):** a list has `overflow: auto` and sits inside a grid row written `1fr`, inside a shell that is `100dvh` tall. Thirty orders do not fit. Does the list scroll, or the whole page?

## 5.1 Overflow, scroll containers and the height chain

**The problem:** Dev's order list will not scroll, so late orders vanish below the screen. A region scrolls only when a height limit reaches it, and one link in the chain can silently break it.

`overflow` decides what happens when content is bigger than its box: `visible` (spills; default), `hidden` (cut off), `auto` (scrollbar when needed), `scroll` (always). An element with `overflow` other than `visible` is a **scroll container**. But **a region scrolls only if its height is limited**, and the limit must pass down every link of the chain:

```text
   the window (visible height)
        |
   .shell   height: 100dvh                      <-- the limit starts here
        |
   grid row "1fr" = minmax(auto, 1fr)           <-- the trap: "auto" = as tall as its content
        |
   .board   (fills the row)
        |
   .orders  overflow: auto                      <-- should scroll
```

`1fr` really means `minmax(auto, 1fr)`, so the row refuses to be shorter than all thirty orders, nothing is limited, and the **page** scrolls. Two spellings of the same cure, each enough alone (measured): write the track as `minmax(0, 1fr)`, or keep `1fr` and give the item `min-height: 0`. Columns have the same hidden minimum: plain `1fr` columns made the page scroll sideways at 360 and 600 px with long no-wrap names (measured). In a chain of **flex** items there is no track to rewrite, so each flex item between the limit and the scroller needs `min-height: 0`.

```css
.shell  { display: grid; height: 100vh; height: 100dvh;
          grid-template-columns: 220px minmax(0, 1fr); grid-template-rows: auto minmax(0, 1fr); }
.board  { display: flex; flex-direction: column; }
.orders { flex: 1; overflow-y: auto; }
```

The specification's author has explained that the content-based minimum is deliberate; you must say so when you *do* want a region to shrink and scroll.

**In real life:** screenshot 5, and a real pattern: the chat components of Nuxt UI (user interface), an open-source Vue library, set `min-h-0` on the container around their scrolling messages, and public bug reports describe lists with `overflow: auto` that would not scroll because an ancestor never reset its minimum.

**Try it.** Exercise H1 holds this exact bug. In DevTools click up from the list through each ancestor; the one as tall as all its content is the broken link.

**Watch out:** `overflow: hidden` on the list "fixes" the look by cutting orders off silently.

**Where it is used:** chat windows, dashboards with a fixed top bar, mail clients, sidebars.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Why does a flex child refuse to scroll until `min-height: 0`?**
<details><summary>Answer</summary>

A flex item's automatic minimum height is its content's height, so it never becomes shorter than its content and never needs to scroll. `min-height: 0` removes that minimum, and every flex item between the element with the height limit and the scroller needs it.
</details>

**Q2. Why write `minmax(0, 1fr)` instead of `1fr`?**
<details><summary>Answer</summary>

`1fr` means `minmax(auto, 1fr)`: at least as big as the content. A row written that way grows to hold every order, so the page scrolls instead of the list. `minmax(0, 1fr)` lets the row shrink, so the height limit reaches the scroller (measured on the H1 board).
</details>

## 5.2 Positioning and stacking

**The problem:** Meera's sign-in popup appears behind the page, even with `z-index: 9999`. Positioning puts things on top, but stacking contexts decide what can be on top of what.

| `position` | Behaviour |
|---|---|
| `static` | normal flow (default) |
| `relative` | stays in flow; anchors absolute children |
| `absolute` | out of flow, placed against the nearest positioned ancestor |
| `fixed` | placed against the window |
| `sticky` | scrolls until it reaches an edge, then sticks |

`z-index` decides what is in front, but **only within a stacking context**, created by `position` with a `z-index`, and also by `opacity` below 1, `transform` and `filter`. A child can never rank above its context's siblings.

```text
   page
   +-- sticky header   z-index: 10                      (in front of the card)
   +-- menu card       transform: scale(1)  -> NEW stacking context
        +-- sign-in popup  z-index: 9999   (ranks only inside the card)
```

**In real life:** screenshot 6. The popup lived inside a card with `transform: scale(1)` for a hover effect; its `z-index: 9999` ranked only inside the card, which as a whole sat below the header's 10. Raising the number does nothing; move the popup to be a child of `body`, or remove the transform.

**One more trap: a `fixed` element that is not fixed.** An ancestor with a `transform` (or a `filter`) becomes the containing block for its `position: fixed` children, so they scroll with it instead of staying on the screen. Measured: after scrolling 300 px, a fixed element inside a card with `transform: scale(1)` sat at 100 px and moved with the card; without the transform it stayed at 0. The cure is the same as for stacking: make the overlay a direct child of `body`.

**Try it.** Add the sticky header rule and scroll (measured: its top stays at 0). Then add a "New" badge to a card (the HTML below) with the two positioning rules (measured: 8 px inside the card's 1 px border, so 9 px from its outer edge, because offsets count from inside the border).
```css
.site-header { position: sticky; top: 0; background: var(--cream); z-index: 10; }
```
```html
<span class="badge">New</span>
```
```css
.card { position: relative; }
.badge { position: absolute; top: 0.5rem; right: 0.5rem; }
```

**Watch out:** if `z-index` seems to do nothing, stop raising it and look for `transform`, `opacity` or `filter` on an ancestor.

**Where it is used:** sticky headers, popups, dropdowns, badges.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Why does `z-index: 9999` sometimes do nothing?**
<details><summary>Answer</summary>

`z-index` only ranks elements inside the same stacking context. If an ancestor creates a context (with `transform`, `opacity` below 1, `filter`, or `position` with a `z-index`), the element can never rise above that ancestor's siblings, whatever its number.
</details>

**Q2. What creates a stacking context?**
<details><summary>Answer</summary>

A positioned element with a `z-index`; `opacity` below 1; `transform`; `filter`; and a few others. The rule of thumb: when a `z-index` seems ignored, look up the ancestors for these properties.
</details>

**Q3. A `position: fixed` element scrolls away with its card. Why?**
<details><summary>Answer</summary>

An ancestor with a `transform` (or a `filter`) becomes the containing block for its fixed children, so they are placed against that ancestor and scroll with it (measured: after scrolling 300 px, a fixed element inside a transformed card sat at 100 px, while one without the transform stayed at 0). Move the overlay to be a direct child of `body`.
</details>

## 5.3 Transitions, transforms and keyframes

**The problem:** A click that gives no feedback feels dead, and an animation that stutters on Priya's old phone makes the whole site feel broken. Motion must give feedback, stay smooth, and stop for people who ask.

```css
.btn { transition: background 150ms ease, transform 150ms ease; }
.btn:active { transform: scale(0.97); }
@keyframes fade-in { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
.card { animation: fade-in 300ms ease both; }
@media (prefers-reduced-motion: reduce) { .card { animation: none; } .btn { transition: none; } }
```

A **transition** animates a change; a **transform** moves or scales without disturbing layout; **keyframes** name the steps of an animation. Browsers animate `transform` and `opacity` cheaply; animating `width` or `top` makes the page re-lay itself out on every frame.

**In real life:** a card that lifts slightly on hover feels clickable; on Priya's old phone, animating `width` would stutter.

**Try it.** Add the button press and the fade-in. On a Mac, turn on **Reduce motion** in the Accessibility settings and reload: the fade stops.

**Watch out:** `transition: all` animates things you did not mean to; motion must never be the only signal.

**Where it is used:** press feedback, loading spinners, panels that slide in (Day 33 goes deeper).

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Which properties are cheap to animate, and why?**
<details><summary>Answer</summary>

`transform` and `opacity`: the browser can change them without laying the page out again or repainting the rest. Animating `width`, `height`, `top` or `margin` makes it recalculate the layout on every frame, which stutters on slow devices.
</details>

**Q2. What is `prefers-reduced-motion`?**
<details><summary>Answer</summary>

A media feature that is true when the user has asked the operating system for less motion. Wrap or cancel your animations inside it, so people who get dizzy or distracted still get a usable page:

```css
@media (prefers-reduced-motion: reduce) { .card { animation: none; } }
```
</details>

## 5.4 What is new in CSS (be aware)

**The problem:** Old CSS keeps fighting new CSS (the blue button), and a card cannot adapt to the width of the box it sits in. Newer CSS tools solve both cleanly; you need to recognise them.

Google's web.dev Baseline reports list `:has()`, container queries and subgrid as **Widely available since June 2026**.

```css
@layer legacy, site;                                     /* later layers beat earlier ones, before specificity */
@layer site { .order { background: var(--brand); } }
.card:has(.sold-out) { border: 2px dashed #b3261e; }    /* style a parent by what it contains */
.cards { container-type: inline-size; }
@container (min-width: 40rem) { .card h3 { font-size: 1.5rem; } }
.note { margin-inline: auto; padding-block: 1rem; }      /* logical properties: any writing direction */
```

Measured: the later layer won; the `:has()` card got a dashed border; titles grew to 24 px in a container wider than 40 rem; `margin-inline: auto` centred the box.

**In real life:** with layers, Session 2's blue button ends cleanly: put `old.css` in a low layer and your plain `.order` wins with no fight. Priya's old phone may not support these tools, so a missing feature must leave a plain, working page.

**Try it.** Add the span below inside one card, and the `:has()` rule from above.
```html
<span class="sold-out">Sold out</span>
```

**Watch out:** check support for your audience before relying on new features.

**Where it is used:** component libraries (container queries, `:has()`), design systems (layers), right-to-left sites (logical properties).

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Why do cascade layers exist?**
<details><summary>Answer</summary>

To order whole groups of styles (old code, components, utilities) by layer instead of by specificity. A later layer beats an earlier one before specificity is even compared, so old, heavily specific CSS can be placed in a low layer and your simple selectors win without `!important`.
</details>

**Q2. Media query versus container query?**
<details><summary>Answer</summary>

A media query asks about the window ("is the viewport at least 40 rem wide?"); a container query asks about the box the component sits in. A card in a narrow sidebar and the same card in a wide main area can then look different, which a media query cannot express.
</details>

## Build (25 min): Dev's board and Meera's popup
1. Fix the scroll in a copy of exercise H1's starter (5.1). 2. The sticky header and the badge (5.2). 3. The press feedback and reduced motion (5.3).

## Break it (5 min)
Change `minmax(0, 1fr)` back to `1fr` and watch the page scroll instead of the list. Give a parent `transform: scale(1)` and watch a popup hide.

## Explain back (5 min)
(1) The height chain, link by link. (2) Why `z-index` can fail. (3) One new CSS tool and the problem it solves.

**What we know now:** a region scrolls only when a height limit reaches it, and a popup's `z-index` ranks only inside its stacking context. Screenshots 5 and 6 are fixed.

**The whole story:** six screenshots, six causes, none visible on your laptop:
- "Place order" stayed blue: an id rule outscored yours in the cascade (Session 2).
- The cards stuck out: `content-box` made them 374 px on a 360 px phone (Session 3).
- Dev's buttons hid: `100vh` is taller than a phone's visible area (Session 3).
- The header wrapped: a row with no `flex-wrap` and no `gap` (Session 4).
- The gallery had gaps: fixed widths instead of Grid `auto-fit` (Session 4).
- The list would not scroll: a link in the height chain could not shrink (Session 5).
- The popup hid: a `transform` made a stacking context (Session 5).

**The page was the same; only the room was different.** On a wide laptop each of these happened to look fine; on a small screen each broke.

---

# Saturday 19 Dec: the lab (about 2 hours 45 minutes)
Use `d2/start/`. The four layouts are where the exercises land (`EXERCISES.md`):

| Block | Exercise | Time |
|---|---|---|
| Warm-up: a page from nothing | **E0** | 15 min |
| The nav bar on all four pages (Flexbox) | the build of Session 4 | 15 min |
| The centred sign-in card on `pages/login.html` | **E1** | 15 min |
| The menu gallery | **M1** | 20 min |
| The staff board with the planted bug, responsive | **H1** | 40 min |
| The staff UI kit: buttons in every state, status pills, tabs, notices, a ribbon, a skeleton, a drawer | **C1** | 30 min |
| Check every page at 360, 700, 1000 and 1440 px; Tab through each; self-test | | 30 min |

**E2** and **M2** are extra practice (and interview material). The project brief, with what to hand in, is at the end of `EXERCISES.md` ("The project"). Every exercise follows the **solution gate**.

# Sunday 20 Dec: your part of the week
Do the recall questions due today. Keep your two decision records from Session 4 (Flexbox versus Grid): on Day 5 you add the **plain CSS versus Tailwind** comparison of the same card, and the week's gate (Sunday, after Day 5) asks you to style a page from an empty file and explain it.

# Check yourself (closed book, 15 minutes)
Answer each aloud or in writing first. **The answers are in `SOLUTIONS.md`**, section "Check yourself", behind the same gate. For the full revision (definitions, conceptual, long, application, prediction, debugging and interview questions, all with answers), use `REVISION_QA.md`.
1. Specificity of `#a .b:hover` versus `div p.b`, and which wins?
2. A card is `width: 340px` with 16 px padding and a 1 px border, default `box-sizing`. How wide?
3. Margins of 24 px and 16 px meet vertically. The gap?
4. When Flexbox, when Grid?
5. Why does a flex child refuse to scroll until `min-height: 0`?
6. Why is `100vh` wrong on a phone, and what replaces it?
7. What does `flex: 1` mean in full?
8. `auto-fit` versus `auto-fill`?
9. Why does `z-index: 9999` sometimes do nothing?
10. `div` versus `span`; `class` versus `id`.
11. From `pages/menu.html`, the link to `css/style.css`?
12. `colour: red;` and `margin: 10;`: what happens?
13. `margin: 10px 20px`, and `margin: 0 auto`?
14. Why do headings inherit `color` from `body` but a button not its font?
15. Name the four rounds of the cascade.

# Where this fits in the Corner Cup platform
Before today, Corner Cup was four plain pages. Now it is one consistently styled site that survives a phone, a tablet and a laptop, with a staff-board layout ready for live orders. That shell becomes Dev's live order board when data arrives (Day 15), and its card and badge become the components of the staff console (Days 22 to 31). Your AgentDesk code's `index.css` and badges are this same CSS underneath.

# Where the facts come from
- Specificity: MDN https://developer.mozilla.org/en-US/docs/Web/CSS/Specificity
- Viewport units (`dvh`): https://web.dev/blog/viewport-units
- Baseline status (June 2026): https://web.dev/blog/baseline-digest-jun-2026
- Margin collapsing: https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Box_Model/Mastering_margin_collapsing
- Stacking context: https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Positioning/Understanding_z-index/Stacking_context
- The `flex` shorthand: https://developer.mozilla.org/en-US/docs/Web/CSS/flex
- Contrast: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- Chrome DevTools, CSS: https://developer.chrome.com/docs/devtools/css
- The contrast ratios above were computed with the WCAG formula; every "measured" number was measured in Chromium on your starter site.

# Glossary
- **AA** (the usual middle level of WCAG conformance): the level most standards require.
- **CSS** (Cascading Style Sheets): the language that styles and lays out HTML.
- **DevTools** (developer tools): the inspection tools built into Chrome and Edge.
- **DOM** (Document Object Model): the tree of elements the browser builds from your HTML.
- **HSL** (hue, saturation, lightness): a colour as an angle, a vividness and a lightness.
- **HTML** (HyperText Markup Language): the text that says what is on a page.
- **MDN** (Mozilla Developer Network): a free web reference.
- **RGB** (red, green, blue): a colour as three numbers.
- **UI** (user interface): everything on the screen a person sees and uses.
- **W3C** (World Wide Web Consortium): the group that publishes web standards.
- **WCAG** (Web Content Accessibility Guidelines): the standard for accessible web content.

Other words, in plain terms:
- **element**, **tag**, **attribute**: one part of the page; its `<p>` marker; extra information as `name="value"`.
- **parent**, **child**, **sibling**, **descendant**: positions in the tree.
- **block**, **inline**, **inline-block**: new line and full width; flows in text; flows but takes a size.
- **rule**, **selector**, **declaration**: a selector plus `property: value;` pairs.
- **relative path**: a file location written from the page that uses it (`..` is the folder above).
- **cascade**, **specificity**, **inheritance**: how one rule wins; a selector's score; values passed to children.
- **custom property**: a named, reusable value (`--brand`).
- **pseudo-class**, **pseudo-element**: a state or position; a part of an element.
- **box model**, **padding**, **border**, **margin**, **margin collapse**.
- **viewport**: the visible window. **rem**, **em**, **dvh**, **ch**: relative units.
- **flex container**, **flex item**, **main axis**, **cross axis**.
- **track**, **fr**: a row or column of a grid; a fraction of the leftover space.
- **scroll container**, **height chain**, **stacking context**, **containing block**.
- **transition**, **transform**, **keyframes**.
