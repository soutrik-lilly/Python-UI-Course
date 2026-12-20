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

## 1.1 HTML in depth: elements, attributes, the tree, and how the browser reads your file

**The problem:** You cannot style what you cannot name. Priya's screenshots show broken buttons, cards and lists, and every fix starts by pointing a rule at the right element. Worse, the page the browser builds is not always the page you wrote: it quietly repairs mistakes, and a rule can then miss its target. Before touching CSS, you need to see the page the way the browser does.

**What you will be able to do:** read any HTML file as a tree; name each part of an element; choose the right element for a job; predict how the browser repairs broken markup; and use `class`, `id` and `data-` attributes as handles for CSS.

### Elements, tags and attributes
**HTML (HyperText Markup Language)** is plain text made of **elements**. Most elements are an opening tag, some content and a closing tag. An **attribute** adds information inside the opening tag, as a name and a value in quotes.

```text
      opening tag              content       closing tag
   <a href="pages/menu.html">  Our menu        </a>
      |
      +-- an attribute:  name = "value"
```

Three kinds of attribute matter every day:

| Kind | Examples | What it does |
|---|---|---|
| global (allowed on any element) | `class`, `id`, `lang`, `title`, `hidden` | handles for CSS, the language of the text, a tooltip, hiding |
| element-specific | `href` on links, `src` and `alt` on images, `type` on inputs | only make sense on that element |
| custom data | `data-status`, `data-order-id` | your own information, readable by CSS and JavaScript |

Some attributes are **boolean**: their presence alone means "true", and a value is ignored. `hidden`, `disabled` and `required` work this way. Measured: a paragraph with `hidden` gets `display: none`.

```html
<button type="button" disabled>Paid</button>          <!-- disabled: no value needed -->
<p hidden>Shown later</p>                              <!-- hidden: the browser hides it -->
<li data-status="ready" data-order-id="42">Flat white</li>
```

### Void elements: the ones with no closing tag
A few elements can never have content, so they have no closing tag. They are called **void elements**: `img`, `br`, `hr`, `input`, `link`, `meta`, `source`, `wbr` and a few more. Measured: an `img` never has children. Writing a closing tag for them, or a slash at the end, changes nothing.

```html
<img src="images/lemon-pasta.jpg" alt="Lemon pasta in a white bowl" width="180" height="168">
<link rel="stylesheet" href="css/style.css">
<meta charset="utf-8">
```

### Nesting, and the tree the browser builds
Elements sit inside other elements, which makes a tree: the outer element is the **parent**, the inner one the **child**, children of the same parent are **siblings**, and anything inside at any depth is a **descendant**. The browser builds this tree in memory as the **DOM (Document Object Model)**, and **CSS matches against the DOM, not against your file**.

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

### The browser repairs broken HTML, and your CSS sees the repair
HTML never fails: the browser fixes mistakes and carries on. Three repairs you will meet, all measured:

| You wrote | The DOM contains | Why it matters |
|---|---|---|
| a `div` inside a `p` | the `p` closes before the `div`; the `div` becomes its sibling; an extra empty `p` appears after it | a rule like `p div` matches nothing |
| a table with no `tbody` | a `tbody` is added around the rows | a rule like `table > tr` matches nothing; `table > tbody > tr` does |
| list items with no closing tags | each `li` closes when the next starts (two items) | harmless, but only because the parser expects it |

```html
<!-- What you wrote -->
<p>Today's special<div class="badge">New</div></p>

<!-- What the browser builds (check it in the Elements panel) -->
<p>Today's special</p><div class="badge">New</div><p></p>
```

The rule: **when a selector "should" match but does not, inspect the element in DevTools and compare the DOM with your file.**

### Block, inline and inline-block
Every element has a default way of taking part in layout:

| | block | inline | inline-block |
|---|---|---|---|
| starts a new line | yes | no, flows in text | no |
| width | the parent's full width | only its content | as set |
| accepts `width` and `height` (measured in Chrome) | yes | **no**: a `span` given 300 by 80 px stayed only as big as its text | yes: 300 by 80 |
| examples | `div`, `p`, `h1`, `section`, `article`, `ul`, `li` | `a`, `span`, `strong`, `img` (inline, but it has a size) | `button`, `input` |

One surprise of inline-level boxes: **the space between them in your HTML is real text**. Measured: two inline-blocks separated by one space in the HTML sat 4 px apart at a 16 px font size. That is why a row of inline-block links never lines up exactly, and one reason Session 4 replaces it with Flexbox, which ignores that whitespace.

### Choosing the element: meaning first, `div` and `span` last
**div and span** are blank containers with no meaning: `div` is a block, `span` is inline. They exist only to give CSS something to grab. Use a meaningful element first:

| Need | Element | Why not a `div` |
|---|---|---|
| the top of a page or section | `header` | screen readers announce it as a banner landmark |
| a group of main links | `nav` | users can jump straight to it |
| the one main content area | `main` | "skip to content" lands here |
| a self-contained item (a card, a post, an order) | `article` | it can be read on its own |
| a themed part of a page with a heading | `section` | gives the outline structure |
| something you click to *do* something | `button` | it is focusable, works with Enter and Space, and is announced as a button |
| something you click to *go* somewhere | `a` with `href` | it is a link: it can be opened in a new tab and bookmarked |
| an image with a caption | `figure` with `figcaption` | ties the caption to the image |

**class and id** are the handles CSS uses. A **class** can be shared by many elements, and one element can have several (`class="btn order"`); CSS selects it with a dot (`.order`). An **id** must be unique on the page; CSS selects it with a hash (`#checkout`). **Style with classes**; keep ids for link targets (`href="#hours"` jumps to `id="hours"`) and for connecting labels to inputs. Class names are **case-sensitive** (measured: `.card` did not match `class="Card"`), while element names in selectors are not (`P` matched `p`).

### Character references
Some characters mean something to HTML, so you write them as **character references**: `&lt;` for a less-than sign, `&gt;` for greater-than, `&amp;` for an ampersand, `&copy;` for the copyright sign (measured: they rendered as the characters). Corner Cup's menu caption uses `&amp;` for exactly this reason.

**From Python:** if you have used BeautifulSoup, you already know this world. The parsed tree you walk in BeautifulSoup is the DOM, and BeautifulSoup also repairs broken HTML as it parses. Its method below finds the same six elements that the CSS rule `.card { ... }` styles.

```python
cards = soup.select(".card")   # CSS selectors work in BeautifulSoup too
```

**In real life:**
- **Corner Cup:** Priya's old designer built the page from forty nested `div` elements named `box1` and `red-box`. When the brand turned brown, `red-box` was a lie nobody dared to rename, and Rahul's screen reader found no landmarks to jump between.
- **AgentDesk:** your own `StatusBadge` component renders a plain `span`, and the `Tabs` component marks the selected tab with an attribute (`aria-selected`). React and Vue still produce this same tree; CSS styles the result.
- **GitHub:** its repository page marks the current tab with an `aria-current` attribute (counted in the Week 1 survey), and its styles target that attribute, not a class.

**Try it.** Open `start/index.html`, right-click the header's Order button, choose **Inspect**, and walk the Elements tree. Count the `article` elements inside `div.cards` (six). Then add the broken HTML from the "repairs" example above to the hero, reload, and find the extra empty `p` in the Elements panel. Remove it again.

**Watch out:**
- Two elements with the same id break in-page links and label connections; the browser does not warn you.
- A `div` or `span` with a click handler is not a button: it gets no keyboard focus and no announcement.
- Block elements inside a `p` are split out by the parser, so styles aimed at that nesting silently fail.
- A space between inline-blocks becomes a visible gap.

**When not to use it:** do not reach for `div` when a meaningful element exists, and do not use a heading level for its size (an `h4` because it looks small): choose the level for the outline, and size it with CSS.

**Where it is used:** every page in every framework. React, Vue and server templates all end up as this same tree, so these rules never stop applying.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. `div` versus `span`?**
<details><summary>Answer</summary>

Both are blank containers with no meaning. A `div` is a block (it starts a new line and takes the full width); a `span` is inline (it flows inside text). Use a meaningful element first (`header`, `nav`, `article`, `button`); use `div` to group blocks for layout and `span` to mark part of a sentence, such as a price.
</details>

**Q2. Block versus inline versus inline-block?**
<details><summary>Answer</summary>

A block starts a new line, takes the parent's width and accepts `width` and `height`. An inline box flows in text and ignores `width` and `height` (measured: a `span` given 300 by 80 px stayed as big as its text). An inline-block flows in text but accepts a size (measured: 300 by 80 px); a `button` is inline-block by default. Inline-level boxes also turn the whitespace between them into a visible gap (4 px at 16 px, measured).
</details>

**Q3. `class` versus `id`?**
<details><summary>Answer</summary>

A class can be shared by many elements, an element can have several, and CSS selects it with a dot; an id must be unique and is selected with a hash. Style with classes: they are reusable and keep specificity low. Keep ids for link targets and for connecting labels to inputs. Class names are case-sensitive.
</details>

**Q4. What is a void element? Name four.**
<details><summary>Answer</summary>

An element that can never have content, so it has no closing tag: `img`, `br`, `input`, `link` (also `meta`, `hr`, `source`, `wbr`). A closing tag or a final slash on them changes nothing.
</details>

**Q5. You put a `div` inside a `p`, and the rule `p div` matches nothing. Why?**
<details><summary>Answer</summary>

A paragraph cannot contain a block element, so the parser closes the `p` just before the `div`, places the `div` after it as a sibling, and adds an empty `p` for the stray closing tag (measured). CSS matches the DOM, not your file, and in the DOM the `div` is no longer inside the `p`. Use a `div` as the outer element, or a `span` inside the `p`.
</details>

**Q6. Why does a table rule written as `table > tr` fail?**
<details><summary>Answer</summary>

The parser adds a `tbody` around rows that were written directly inside a `table` (measured), so a `tr` is a child of the `tbody`, not of the `table`. Write `table tr` (any depth) or `tbody > tr`.
</details>

**Q7. Why must a clickable element that performs an action be a `button`, not a `div`?**
<details><summary>Answer</summary>

A `button` is focusable with Tab, activates with Enter and Space, and is announced as a button by screen readers. A `div` gets none of this; recreating it takes extra code and is usually done badly. Use `a` when the click navigates, `button` when it acts.
</details>

## 1.2 What CSS is, and how it reaches the page: rules, selectors and stylesheets

**The problem:** Four pages, four different looks, and the brand colour copied into each file. Change it once and you must edit four files, and you will miss one. Then, once the styles live in one file, every rule must find exactly the right elements, no more and no fewer. We need one stylesheet that every page loads, and selectors precise enough to trust.

**What you will be able to do:** read and write a CSS rule; pick the right selector for any element on Corner Cup's pages; predict exactly which elements a selector matches; attach stylesheets correctly, in the right order, with paths that work from every folder.

### A rule, part by part
**CSS (Cascading Style Sheets)** says how the elements look and where they go. A stylesheet is a list of **rules**. A rule is a **selector** (which elements) followed by a **declaration block** in braces; each **declaration** is a **property**, a colon, a **value** and a semicolon.

```text
   selector     declaration            declaration
      |         (property: value;)     (property: value;)
      v               v                      v
   .order  {  background: #6b3f1d;    color: white;  }
           |__________________________________________|
                       the declaration block
```

```css
/* one selector, two declarations */
.order {
  background: #6b3f1d;
  color: white;
}

/* a selector list: one rule for three kinds of element */
h1, h2, h3 {
  color: #6b3f1d;
}
```

### The selector catalogue
A selector describes elements by their name, their handles, their attributes or their position in the tree. These are the ones you will use every day; pseudo-classes such as `:hover` come in Session 2.

| Selector | Written as | Matches | On Corner Cup |
|---|---|---|---|
| universal | `*` | every element | the `box-sizing` reset (Session 3) |
| type | `p` | every element with that name | every paragraph |
| class | `.card` | every element with that class | the six drink cards |
| id | `#checkout` | the one element with that id | the checkout section |
| attribute present | `[disabled]` | elements that have the attribute | disabled buttons |
| attribute equals | `[data-status="ready"]` | the attribute has exactly that value | orders that are ready |
| attribute starts with | `[href^="https"]` | the value starts with the text | links to other sites |
| attribute ends with | `[href$=".pdf"]` | the value ends with the text | links to printable menu files |
| attribute contains | `[href*="menu"]` | the value contains the text | any link to a menu page |
| list | `h1, h2` | every element matching either | all headings at once |
| compound | `.card.featured` | **one** element with **both** classes | the featured card |
| descendant (a space) | `.cards .price` | a price **anywhere inside** the cards | every price in the gallery |
| child | `nav > ul` | a `ul` **directly** inside the `nav` | the top list only |
| next sibling | `h2 + p` | the `p` **right after** an `h2` | the intro under each heading |
| later siblings | `h2 ~ p` | every `p` **after** an `h2`, same parent | all paragraphs after a heading |

Measured in Chrome: the attribute rules matched only the elements with those values; the next-sibling rule styled the first paragraph after the heading and not the second; the later-siblings rule reached a `span` further down.

```css
[data-status="ready"] { color: #1e5631; }     /* only the ready order */
a[href^="https"] { text-decoration-style: dotted; }   /* only links to other sites */
h2 + p { font-size: 1.125rem; }                /* only the first paragraph after each heading */
nav > ul { display: flex; }                    /* only the list directly in the nav */
```

### One space changes everything
In a selector, **a space is an instruction**: it means "inside". Measured with the same two classes:

```html
<div class="card featured">A</div>          <!-- one element with both classes -->
<div class="card"><p class="featured">B</p></div>   <!-- a featured element inside a card -->
```

```css
.card.featured  { border-left: 4px solid; }   /* no space: matched A only */
.card .featured { border-right: 6px solid; }  /* a space: matched B only */
```

### Child or descendant, and a trap that fools everyone
A **child** selector (`>`) matches only elements one level down; a **descendant** selector (a space) matches every level. Measured on a list with a nested list: a border set with the child selector appeared only on the outer items; an outline set with the descendant selector appeared on both levels.

**The trap:** when you test a selector with `color`, the nested items turn the same colour even though the selector did not match them. They **inherited** the colour from their parent (Session 2). Test selectors with a property that does not inherit, such as `border` or `outline`, or read the matched rules in DevTools.

```css
.list > li { border-left: 4px solid; }   /* outer items only */
.list li   { outline: 1px solid; }       /* outer and nested items */
```

### Three ways to attach CSS
| Way to attach | How | When |
|---|---|---|
| an **external file** | a `link` element in `<head>` (example 1 below) | **always, for a site**: one file styles every page, and the browser caches it |
| a style block | a `style` element in `<head>` (example 2) | a quick experiment, or one page only |
| an inline style | a `style` attribute on one element (example 3) | avoid: no reuse, and it beats almost every rule in a stylesheet (Session 2) |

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

### The link element, its attributes, and the order of stylesheets
- `rel="stylesheet"` says what the linked file is; without it, nothing is applied.
- `href` is the path to the file.
- `media` limits the stylesheet to some conditions. Measured: a stylesheet linked with `media="print"` did not apply on screen; it applies only when the page is printed.

```html
<link rel="stylesheet" href="css/style.css">
<link rel="stylesheet" href="css/print.css" media="print">
```

**Order matters.** When two rules are equally strong (Session 2), the one that comes **later** wins, and the order of `link` elements is part of that order. That is why `index.html` loads `old.css` first and your `style.css` second: your file gets the last word whenever the strength is equal.

**`@import`, and why to avoid it.** A stylesheet can load another with `@import`. Two problems: the browser discovers the second file only after it has downloaded the first, which slows the page; and an `@import` must come before every other rule. Measured: placed after a rule, it was silently ignored; placed first, it worked. Use one `link` per file instead.

```css
@import url("theme.css");   /* works only at the very top of the file */
h1 { color: brown; }
```

### Paths that work from every folder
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

**From Python:** `..` is exactly `Path(__file__).parent.parent` in pathlib: go up one level, then down into a folder. And BeautifulSoup's `select()` accepts every selector in the catalogue above, so you can test a selector from Python too.

**In real life:**
- Priya wants a Christmas look in December. Because all styling lives in one external file, you swap the file and touch no HTML.
- A team loads a component library's stylesheet **after** its own, and every button suddenly changes: equally strong rules, the later file wins. Moving their own link last fixes it.
- A developer writes a descendant selector where a compound one was meant (a space too many), and the featured style lands on every featured element inside a card instead of on the featured card.
- When a path is wrong, the page still works, just unstyled: the benefit of Day 1's meaningful HTML.

**Try it.**
1. In `css/style.css`, add the first rule below, save, reload `index.html`. Then break the link on purpose by misspelling the file name (the second block), reload, find the `404` in the DevTools **Network** tab, and fix it.
2. Write a rule for prices inside the cards only, and check that a price elsewhere is not affected.
3. Write the next-sibling rule and confirm, in DevTools, that only the first paragraph after each heading changed.

```css
h1 { color: brown; }
.cards .price { font-weight: 700; }
h2 + p { font-size: 1.125rem; }
```

```html
<link rel="stylesheet" href="css/stlye.css">
```

**Watch out:**
- CSS never reports errors: a wrong path, a wrong selector or a typo silently does nothing.
- A space in a selector means "inside"; no space means "the same element".
- Testing a selector with `color` can mislead you, because colour inherits.
- Stylesheets loaded later win ties; check the order of the `link` elements.

**When not to use it:** avoid inline styles and `@import`; avoid long descendant chains (`body main section .cards article .price`): they are slow to read, break when the HTML moves, and are hard to override.

**Where it is used:** every website. Every CSS tool you will meet later (Tailwind, component libraries, CSS Modules) still produces plain CSS rules with these selectors.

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

**Q4. What is the difference between `.card.featured` and `.card .featured`?**
<details><summary>Answer</summary>

Without a space, both classes must be on **the same element** (a featured card). With a space, the selector means "an element with the class featured **inside** an element with the class card". Measured: each matched a different element.
</details>

**Q5. Child versus descendant selector, and why can a test with `color` mislead you?**
<details><summary>Answer</summary>

The child selector (`>`) matches only elements one level down; the descendant selector (a space) matches every level. Testing with `color` misleads because nested elements inherit the colour from their parent, so they look matched when they are not. Test with a property that does not inherit (`border`, `outline`) or read the matched rules in DevTools.
</details>

**Q6. Why does the order of `link` elements matter?**
<details><summary>Answer</summary>

When two rules are equally strong, the later one wins, and rules in a later stylesheet come later. That is why your own stylesheet is linked after any library or legacy stylesheet.
</details>

**Q7. Why avoid `@import`?**
<details><summary>Answer</summary>

The browser finds the imported file only after downloading the one that imports it, so the files load one after another and the page appears later. It must also come first in its stylesheet: measured, an `@import` placed after a rule was silently ignored. Use one `link` element per file.
</details>

## 1.3 Writing CSS: values, keywords, shorthand, comments and how mistakes behave

**The problem:** You write a rule, save, reload, and nothing changes. No error appears anywhere, because CSS silently skips whatever it does not understand. Or a rule works, but quietly breaks another one (a shorthand wipes out a value you set earlier). You need to know what makes a declaration valid, what each kind of value means, and exactly how mistakes behave.

**What you will be able to do:** write every kind of value correctly; use the four keywords every property accepts; predict what a shorthand resets; write comments that are really comments; and find any silent CSS mistake in seconds.

### The kinds of value
Every property accepts certain kinds of value. Knowing the kind tells you what to write.

| Kind | Examples | Notes |
|---|---|---|
| keyword | `bold`, `auto`, `none`, `center` | a fixed word the property understands |
| number | `1.5`, `700` | no unit: `line-height: 1.5`, `font-weight: 700` |
| length | `16px`, `1rem`, `2em`, `50vw` | a number **with** a unit (Session 3) |
| percentage | `50%` | a share of something else: for `width`, of the parent's width |
| colour | `#6b3f1d`, `white`, `rgb(107 63 29)` | Session 2 |
| string | `"$"`, `"Segoe UI"` | in quotes: text for `content`, font names with spaces |
| address | `url("images/bean.png")` | a file for a background or a font |
| function | `calc(100% - 2rem)`, `min(320px, 100%)`, `var(--brand)` | computes or looks up a value |

**`calc()` does arithmetic with mixed units.** Measured: `calc(100% - 2rem)` gave a 968 px box in a 1000 px page (1000 minus 32). **The spaces around `+` and `-` are required:** measured, `calc(100%-2rem)` was dropped as invalid, and the box stayed 1000 px wide. (Spaces around `*` and `/` are optional.)

```css
.box  { width: calc(100% - 2rem); }        /* 968px in a 1000px page */
.oops { width: calc(100%-2rem); }          /* invalid: no spaces, so the whole declaration is dropped */
.card { width: min(320px, 100%); }          /* whichever is smaller: never wider than its parent */
```

### Four keywords every property accepts
Every property, without exception, also accepts four **global keywords**. They answer the question "what value do I want if I do not set one myself?"

| Keyword | Means | Measured |
|---|---|---|
| `inherit` | take the parent's value | a button with `font: inherit` takes the page's font |
| `initial` | the property's value **from the specification**, not the browser's default | `color: initial` gave black, even inside a coloured parent |
| `unset` | `inherit` for properties that inherit, `initial` for the others | on `color` it inherited the parent's colour; on a paragraph's `margin` it gave 0 |
| `revert` | the **browser's** default for that element | an `h1` set to 40 px and then reverted went back to 32 px |

The common mistake is to use `initial` when you mean "the browser's normal look". `initial` is the specification's value: for `display` that is `inline`, even on a `div`. For "undo my styles", use `revert`.

```css
button { font: inherit; }          /* take the page's font instead of the browser's small one */
.plain h1 { font-size: revert; }   /* back to the browser's 32px */
```

### Shorthand and longhand
A **shorthand** sets several properties at once; the separate ones are **longhands**. `margin` and `padding` take one to four values, **clockwise from the top**. Measured in Chrome:

```css
margin: 10px;              /* all four sides 10px */
margin: 10px 20px;         /* top and bottom 10px, left and right 20px */
margin: 1px 2px 3px;       /* top 1px, left and right 2px, bottom 3px */
margin: 1px 2px 3px 4px;   /* top, right, bottom, left */
margin: 0 auto;            /* centres a block with a set width: a 300px box in a 1000px page sat at left 350 */
```

**The reset trap.** A shorthand sets **every** longhand it covers, and the ones you leave out go back to their initial values. Two measured cases that cost real hours:

```css
.a { background-image: linear-gradient(red, blue); }
.a { background: yellow; }            /* background-image is reset to none: the gradient is gone */

p { line-height: 2; }
p { font: 16px sans-serif; }          /* line-height is reset to normal: the spacing is gone */
```

The rule of thumb: use the shorthand when you set things from scratch; use the longhand (`background-color`, `font-size`) when you change one thing.

### Comments, and the ones that are not comments
CSS has **one** comment style: it starts with a slash and a star, and ends with a star and a slash, and it can span lines. Measured: `//` and `#` are **not** comments in CSS. The browser reads them as junk, and the junk runs on **until the next semicolon**. If your fake comment ends with its own semicolon, only that line is lost. If it does not (a note such as "the old brand colour"), the junk swallows the **next declaration** too. Measured: in the block below, the colour was lost and the background still applied.

```css
.card {
  /* a real comment */
  // the old brand colour   /* not a comment: junk that runs on to the next semicolon... */
  color: #6b3f1d;           /* ...so this declaration is swallowed and lost */
  background: white;        /* this one still applies */
}
```

This bites Python and JavaScript developers, who type `#` or `//` from habit. A "comment" written as a note above a declaration silently deletes that declaration.

### Case sensitivity
Measured in Chrome:
- **Property names, values and element names are not case-sensitive** in an HTML page: a rule written in capitals for `h1` with a `COLOR` property still applied.
- **Class names and ids are case-sensitive**: a rule for the class `Card` did not match an element with the class `card`.

Write everything in lower case, and class names with hyphens (`order-row`): it removes the question entirely.

### How mistakes behave
CSS never stops and never reports an error. It **skips the smallest piece it does not understand** and carries on. Measured:

```css
.a { colour: red; background: yellow; }                  /* typo: that declaration is ignored; the background applies */
.b { color: red background: yellow; font-weight: 700; }  /* missing semicolon: the two lines become one invalid value; font-weight survives */
.c { margin: 10; }                                       /* no unit: ignored when the page starts with <!doctype html>; a div keeps 0, a p keeps its 16px */
```

Without `<!doctype html>`, the browser falls into an old **quirks mode** that accepts `margin: 10`, one more reason every page starts with that line.

**Two silent traps that cost real hours.** First, a selector list fails as a whole: if one selector in it is invalid, the browser drops the entire rule (measured: the `h1` below stayed black). `:is()` is forgiving and skips only the invalid part. Second, a shorthand resets every part you leave out (above).
```css
h1, h2:hovr { color: red; }          /* one typo in the list: the whole rule is dropped */
:is(h1, h2:hovr) { color: red; }      /* forgiving: the h1 is red */
```

**From Python:** in Python a typo raises an error and stops the program. CSS does the opposite: it is designed to survive anything, because one bad line must never blank out a whole website. The cost is that you get no message, so DevTools (section 1.4) is your error log. And remember: `#` starts a comment in Python, but not in CSS.

**In real life:**
- Dev's teammate adds `margin: 10` and nothing moves; the Styles pane shows the line as invalid, and `10px` fixes it.
- A Python developer writes a note with `#` above the brand colour before a demo. The note has no semicolon, so it swallows the colour line, and the brand colour disappears from the page.
- A designer tidies `font-size`, `font-family` and `line-height` into one `font` shorthand, and every paragraph's spacing collapses, because the shorthand reset `line-height`.
- A width written as `calc(100%-2rem)` works in nobody's browser, and the layout falls back to full width without a warning.

**Try it.**
1. Write each of the three mistakes from "How mistakes behave" into `css/style.css` on purpose and find how DevTools marks each one. Then delete them.
2. Give the cards `line-height: 2`, then add a `font` shorthand to them, and watch the spacing reset. Fix it with `font-size` instead.
3. Comment out a declaration with `//`, then with a real comment, and compare in DevTools.
4. Set a heading's `font-size` to 40 px, then add `revert` in a later rule and check the computed size.

**Watch out:**
- When a line seems ignored, look at the line **above** it first: a missing semicolon breaks the next declaration.
- `initial` is not "the browser's default"; `revert` is.
- A shorthand silently resets what you leave out.
- `//` and `#` are not comments in CSS.
- `calc()` needs spaces around `+` and `-`.

**When not to use it:** do not use `!important` or `initial` to "fix" a value you do not understand; find out why it is wrong first (section 1.4). Do not use a shorthand to change one detail.

**Where it is used:** every stylesheet you will read or write, including the CSS that Tailwind and component libraries generate.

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

A shorthand sets every part it covers, and the parts you leave out are reset to their initial values. `background: yellow` also sets `background-image` to `none` (measured). Use the longhand `background-color` when you mean only the colour. The `font` shorthand does the same to `line-height`.
</details>

**Q5. `inherit`, `initial`, `unset` and `revert`: what does each do?**
<details><summary>Answer</summary>

`inherit` takes the parent's value. `initial` takes the value from the specification (measured: `color: initial` gave black). `unset` behaves as `inherit` for inherited properties and as `initial` for the others. `revert` returns to the browser's default for that element (measured: an `h1` went back to 32 px). For "undo my styles", use `revert`, not `initial`.
</details>

**Q6. A colleague wrote a note with `//` above a declaration, and that declaration stopped working. What happened?**
<details><summary>Answer</summary>

CSS does not treat `//` (or `#`) as a comment. The browser reads the note as junk that runs on until the next semicolon; the note had none, so the junk swallowed the declaration below it (measured: the colour was lost, the next declaration applied). Only the slash-star form is a comment in CSS.
</details>

**Q7. Why is `calc(100%-2rem)` a bug?**
<details><summary>Answer</summary>

Without spaces around the minus sign, the value is invalid, so the whole declaration is dropped and the property keeps its previous value (measured: the box stayed at full width). Write `calc(100% - 2rem)`, with a space on each side.
</details>

## 1.4 Seeing what the browser did: browser defaults and DevTools

**The problem:** When a style does not apply, guessing wastes hours. CSS reports no errors (section 1.3), and the page you see is your CSS **plus** a stylesheet you never wrote: the browser's own. The browser already knows which rules matched each element, which one won, which lost, and what it applied before your CSS. You need to read that, quickly and every time.

**What you will be able to do:** predict the browser's default look before writing any CSS; use DevTools to find, for any element, every rule that applies and the one that wins; read the final value of any property; and follow a fixed four-step method whenever "my CSS does not work".

### The browser's own stylesheet
Every browser ships a **user-agent stylesheet**: the defaults that make a page with no CSS readable. Your CSS is applied **on top** of it, so every surprise starts here. Measured in Chrome with an empty `style.css`:

| Element | Default (measured) | Why it matters |
|---|---|---|
| `body` | 8 px margin on every side | the gap you remove first |
| `h1` | 32 px, bold | headings have their own sizes and margins |
| `h2` | 24 px, bold | |
| `p` | 16 px margin above and below | the reason two paragraphs are spaced |
| `ul` | 40 px padding on the left, 16 px margin above and below | the indent a nav list must lose |
| `li` | displayed as `list-item` (it draws the bullet) | why `display` changes remove bullets |
| `a` | blue (`rgb(0, 0, 238)`), underlined | links need their own colour rule |
| `button` | grey background (`rgb(239, 239, 239)`), font size about 13.3 px | buttons do not take the page's font |
| `input` | font size about 13.3 px | form fields need `font: inherit` too |
| `table` | 2 px gap between cells (`border-spacing`) | the reason tables look loose |
| `td` | 1 px padding | |
| `figure` | 16 px margin above and below, 40 px on the sides | the recipe photo's surprise indent |

This is why almost every stylesheet starts with a few resets: remove the body margin, set `box-sizing` (Session 3), give form controls the page's font, and remove list styling where a list is used as navigation.

```css
body { margin: 0; }
button, input, select, textarea { font: inherit; }   /* form controls take the page's font */
nav ul { list-style: none; margin: 0; padding: 0; }
```

### DevTools, panel by panel
**DevTools (developer tools)** is built into Chrome and Edge. Open it with Cmd+Option+I on a Mac (Ctrl+Shift+I on Windows), or right-click any element and choose **Inspect**. The parts you will use every day (from the Chrome DevTools documentation):

| Part | Where | What it tells you |
|---|---|---|
| **Elements** tree | Elements tab, left | the DOM the browser built (not your file: section 1.1); hover a node to highlight its box on the page |
| **Styles** pane | Elements tab, right | every rule that matches the selected element, strongest first, each with its file and line number |
| **Computed** tab | next to Styles | the **final** value of every property, after the cascade and inheritance; click a value to jump to the rule that set it |
| **Box model** diagram | bottom of Computed (and Styles) | content, padding, border and margin in pixels; click a number to edit it |
| **Layout** pane | next to Computed | overlays that draw Flexbox and Grid lines on the page (Session 4) |
| **Network** tab | top bar | every file the page loaded; a stylesheet with a wrong path shows a **404** |
| **Device toolbar** | Cmd+Shift+M | the page at a phone's width (360 px), or any width you type |

### Reading the Styles pane
The Styles pane lists rules in the order the cascade ranks them, strongest at the top. Learn to read five signals:

```text
   Styles pane for the "Place order" button, before Session 2's fix
   element.style { }                         <-- inline styles (a style attribute); empty here
   #checkout .btn        old.css:3           <-- background: blue;      (wins: highest specificity)
   .order                style.css:24        <-- background: #6b3f1d;   (crossed out: it lost)
   .btn                  style.css:18
   button                user agent stylesheet   <-- the browser's defaults, at the bottom
   Inherited from section#checkout                <-- values passed down from ancestors
```

- **`element.style`** at the top holds inline styles: a style attribute on the element. If a value appears there, it came from the HTML, not from a stylesheet.
- **A crossed-out declaration** lost to a stronger rule. Its winner is higher up the list.
- **A warning icon or a struck-through name** marks an invalid declaration: a typo, a missing unit, or a value the property does not accept.
- **"user agent stylesheet"** marks the browser's defaults.
- **"Inherited from"** sections show values passed down from ancestors (Session 2).

You can also **edit live**: click a value and type, click an empty line to add a declaration, press the arrow keys on a number (1 per press, Shift for 10), or force a state such as hover with the `:hov` button. **Every edit is temporary**: it disappears on reload until you copy it into your file.

### The four-step method for "my CSS does not work"
Use the same order every time; it finds every silent CSS mistake.

```text
   1. Is the rule listed at all?   no  --> the selector does not match (case, typo, DOM repair: 1.1)
                                          or the file did not load (Network tab: a 404)
            | yes
            v
   2. Is the declaration crossed out?  yes --> another rule won: compare specificity and order (Session 2)
            | no
            v
   3. Is it marked invalid?            yes --> fix the typo, the unit, or the line above (a missing semicolon)
            | no
            v
   4. Read the final value in Computed, and follow its arrow to the rule that set it.
```

### A cache that lies to you
Browsers keep copies of stylesheets to load pages faster. Sometimes you save a change and the page does not show it, because the browser used its old copy. In the Network tab, tick **Disable cache** while DevTools is open, or reload with Cmd+Shift+R. If a change "does nothing", check this before anything else.

**From Python:** DevTools is to CSS what a debugger and a stack trace are to Python. CSS gives no exceptions, so the Styles pane is your traceback: it shows every candidate, the winner, and the losers with the reason they lost.

**In real life:**
- The old designer pasted an inline style onto one button. It showed at the top under `element.style` and was found in seconds.
- A developer's new rule "did nothing" for twenty minutes. The Network tab showed the stylesheet loading from the browser's cache; disabling the cache showed the change at once.
- A list used as a nav kept a mysterious left gap. The Styles pane showed `padding-left: 40px` from the user agent stylesheet; one reset removed it.
- On Dev's phone a layout broke, but not on the laptop. The device toolbar at 360 px reproduced it in one click, without touching a phone.

**Try it.**
1. Click the `h1`, and in `element.style` type `font-size: 40px`. Click the number and press the arrow keys. Reload: it is gone.
2. Select the "Place order" button. Find the crossed-out declaration and the rule that beat it, with its file and line number.
3. Open the Computed tab for the nav list, find `padding-left: 40px`, and click through to the user agent stylesheet.
4. Rename `style.css` in the `link` on purpose, reload, and find the 404 in the Network tab. Fix it.
5. Turn on the device toolbar at 360 px and look at every page.

**Watch out:**
- DevTools edits are temporary: copy what works into your file.
- An unexpected value may come from the browser's stylesheet, not yours.
- A change that "does nothing" may be the cache.
- The Elements tab shows the repaired DOM, not your file.

**When not to use it:** do not design in DevTools and forget to copy the result into the file, and do not trust a fix you made only on a laptop width.

**Where it is used:** every day of front-end work, in every framework. React, Vue and Tailwind all end up as elements and rules in these same panels.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. A style is not applying. How do you debug it?**
<details><summary>Answer</summary>

1. Inspect the element: is the rule listed in the Styles pane at all? If not, the selector does not match (check the class names, which are case-sensitive, and the repaired DOM) or the file did not load (check the Network tab for a 404). 2. Is the declaration crossed out? Another rule won: compare specificity and order. 3. Is it marked invalid? Fix the typo or the unit, and look at the line above for a missing semicolon. 4. Read the final value in the Computed tab and follow it to the rule that set it.
</details>

**Q2. What are the browser's default styles, and why do they matter?**
<details><summary>Answer</summary>

The browser's own (user agent) stylesheet applies before yours: an 8 px page margin, a 32 px bold `h1`, 16 px paragraph margins, 40 px of left padding on lists, blue underlined links, grey buttons and inputs with their own small font (all measured). Your CSS works on top of them, which is why stylesheets start with a few resets (the body margin, `box-sizing`, `font: inherit` on form controls, list styling on navs).
</details>

**Q3. What is the difference between the Styles pane and the Computed tab?**
<details><summary>Answer</summary>

The Styles pane shows every rule that matches the element, ranked, including the losers (crossed out). The Computed tab shows only the final value of each property after the cascade and inheritance, and links each value to the rule that set it. Use Styles to see the fight, Computed to see the result.
</details>

**Q4. You saved a change and the page did not change. Name three causes.**
<details><summary>Answer</summary>

The browser used a cached copy of the stylesheet (disable the cache, or reload with Cmd+Shift+R); you edited a different file from the one the page loads (check the Network tab); or the rule loses to a stronger one or is invalid (check the Styles pane).
</details>

**Q5. Where do inline styles appear in DevTools, and why look there first?**
<details><summary>Answer</summary>

At the top of the Styles pane, under `element.style`. Inline styles beat almost every stylesheet rule (Session 2), so a value there explains many "my rule is ignored" problems in one glance.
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

## 2.1 The cascade: origins, importance, specificity, order and inheritance

**The problem:** Your rule says brown; the "Place order" button stays blue. Two rules want the same property on one element, and the browser can apply only one value. If you do not know exactly how it chooses, every fix is a guess: you add `!important`, the next developer adds another, and soon nobody can predict anything. This is the most important idea in CSS, and the source of most "my CSS does not work" moments.

**What you will be able to do:** predict, for any element, which declaration wins and why; compute the specificity of any selector; use `:is()`, `:not()` and `:where()` knowing their weight; explain inline styles and `!important`; and tell inherited values from matched ones.

### The cascade in rounds
When several declarations set the same property on one element, the browser runs a contest in **rounds**. Each round can decide the winner; only a tie goes on to the next round.

```text
   every declaration that matches the element, for one property
        |
        v
   round 1: ORIGIN AND IMPORTANCE   who wrote it (browser or you), and is it !important?
        |   (a tie goes on)
        v
   round 2: LAYERS                  which cascade layer it is in (Session 5)
        |
        v
   round 3: SPECIFICITY             how precise the selector is
        |
        v
   round 4: ORDER                   the declaration written LATER wins
```

**Round 1, origin and importance.** Styles come from different **origins**: the browser's own stylesheet (section 1.4), the user's settings, and you, the author. Normally, author styles beat the browser's. A declaration marked `!important` jumps ahead of every normal declaration. (The browser's and the user's `!important` styles beat even the author's `!important`, which is how a user's accessibility setting can protect them.)

**Round 3, specificity,** is where most real contests are decided. **Round 4, order,** settles exact ties: later in the stylesheet, or in a stylesheet loaded later (section 1.2), wins.

**Inline styles** (the style attribute) sit between rounds 1 and 3: they beat every selector, however specific, and lose only to `!important`. Measured: an inline colour beat a rule with an id; then a class rule with `!important` beat both.

```css
#a p     { color: blue; }              /* id: loses to the inline style */
p.x      { color: green !important; }  /* important: beats the inline style and the id (measured) */
```

```html
<div id="a"><p class="x" style="color: red">Which colour?</p></div>   <!-- green -->
```

### Specificity, worked
**Specificity** is three counts, compared from the left: **ids**, then **classes** (with attribute selectors and pseudo-classes), then **types** (with pseudo-elements). The universal selector `*` and the combinators (space, `>`, `+`, `~`) add nothing. One id beats any number of classes; one class beats any number of types.

| Selector | Ids, classes, types | Why |
|---|---|---|
| `*` | 0, 0, 0 | the universal selector counts nothing |
| `li` | 0, 0, 1 | one type |
| `ul li` | 0, 0, 2 | two types; the space adds nothing |
| `.order` | 0, 1, 0 | one class |
| `button.order` | 0, 1, 1 | one class, one type |
| `.btn.order:hover` | 0, 3, 0 | two classes and a pseudo-class |
| `[data-status="ready"]` | 0, 1, 0 | an attribute counts as a class |
| `nav > ul li a` | 0, 0, 4 | four types |
| `#checkout` | 1, 0, 0 | one id |
| `#checkout .btn` | 1, 1, 0 | one id, one class |
| `#a .b:hover` | 1, 2, 0 | one id, a class and a pseudo-class |
| `p::first-line` | 0, 0, 2 | a pseudo-element counts as a type |

Compare from the left, like version numbers: (1, 0, 0) beats (0, 9, 9); (0, 2, 0) beats (0, 1, 5).

### `:is()`, `:not()` and `:where()`
These take a list of selectors as an argument, and their weight is not obvious:
- **`:is()` and `:not()` take the weight of their most specific argument.** Measured: `:is(#x, .y) p` carried an id's weight, even when the element matched only through `.y`, and beat a later `.z p`.
- **`:where()` always weighs zero.** Measured: `:where(#x) .q` lost to a plain `.q` written after it. Libraries use `:where()` for defaults that you can override with any simple class.

```css
:is(#x, .y) p { color: brown; }   /* weighs (1, 0, 1): the id inside counts */
.z p          { color: green; }   /* (0, 1, 1): loses, even though it comes later */

:where(#x) .q { color: brown; }   /* weighs (0, 1, 0): the :where() part counts zero */
.q            { color: green; }   /* (0, 1, 0), later: wins */
```

### The blue button, explained
`old.css` has the rule `#checkout .btn` (1, 1, 0); yours is `.order` (0, 1, 0). The contest ends in round 3: the id wins, and the order of the files never matters. Three honest fixes, from best to worst:

```css
/* 1. Match the specificity, and come later: (1, 1, 0) in your file, which loads second */
#checkout .btn { background: #6b3f1d; }

/* 2. Put the old file in a lower cascade layer (Session 5): your simple .order then wins in round 2 */

/* 3. !important: it works, and it starts a war, because the next override needs !important too */
.order { background: #6b3f1d !important; }
```

### Inheritance
Some properties pass from a parent to its children when the child has no value of its own. This is **inheritance**, and it is a separate mechanism from the cascade: a matched rule always beats an inherited value, however weak the rule.

| Inherit (text and list properties) | Do not inherit (box properties) |
|---|---|
| `color`, `font-family`, `font-size`, `font-weight`, `line-height`, `letter-spacing`, `text-align`, `text-transform`, `list-style`, `visibility`, `cursor` | `margin`, `padding`, `border`, `background`, `width`, `height`, `display`, `position`, `overflow`, `box-shadow`, `opacity` |

The keywords from section 1.3 control it: `inherit` forces it, `initial` blocks it, `unset` picks the natural behaviour. The classic case is form controls: the browser's stylesheet **matches** the button with its own font, and a matched value beats inheritance, so a button never inherits the page's font until you write `font: inherit`.

**From Python:** the cascade is a precedence order, like pydantic-settings, where arguments passed in code beat environment variables, which beat the `.env` file, which beat the defaults. Specificity is like comparing tuples in Python: `(1, 0, 0) > (0, 9, 9)` is true for the same reason one id beats nine classes. The final tie-break is like `{**defaults, **overrides}`: for the same key, the later one wins.

**In real life:**
- Screenshot 1: an id rule in a leftover stylesheet beat a class in the new one, and the "Place order" button stayed blue.
- A team's stylesheet became so full of `!important` that a one-line colour change took a day, because every override needed a stronger one.
- A component library wrote its defaults inside `:where()`, so any team could restyle its buttons with a single class.
- A developer asked why the price inherited the card's brown: the card set `color`, the price had no colour of its own, and colour inherits.

**Try it.**
1. Compute the specificity of: `nav a`, `.site-header .logo`, `main section h2`, `#checkout .btn.order`, `.hero button.order:hover`. Then hover each selector in the Styles pane: DevTools shows its specificity.
2. Recreate the inline-versus-id-versus-important example above and check the winner in the Computed tab.
3. Fix "Place order" with the first honest fix, and read the crossed-out line in DevTools.
4. Give `body` a colour and watch which elements take it and which (buttons, links) do not; explain each.

**Watch out:**
- Ids in selectors make later overrides painful; style with classes.
- `!important` spreads: avoid it except for deliberate utilities.
- `:is()` can carry an id's weight without you noticing.
- A matched rule always beats an inherited value.
- Order only matters for exact ties.

**When not to use it:** do not reach for `!important` or an id to win a contest you do not understand; read the Styles pane, find the winner, and match or lower the specificity instead.

**Where it is used:** every stylesheet. It is why utility-class tools such as Tailwind (Day 5) style with single classes of equal weight, and why component libraries use `:where()` for their defaults.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. What is the specificity of `#a .b:hover`, and of `div p.b`? Which wins?**
<details><summary>Answer</summary>

`#a .b:hover` is (1, 2, 0): one id, one class, one pseudo-class. `div p.b` is (0, 1, 2). The first wins, because the counts are compared from the left and one id beats any number of classes.
</details>

**Q2. Name the four rounds of the cascade.**
<details><summary>Answer</summary>

Origin and importance (an `!important` declaration beats a normal one; author styles beat the browser's); cascade layers (a later layer beats an earlier one); specificity; and finally the order in the source, where the later declaration wins a tie.
</details>

**Q3. Where do inline styles and `!important` fit?**
<details><summary>Answer</summary>

An inline style beats every selector, however specific, and loses only to `!important` (measured: an inline colour beat an id rule; a class rule with `!important` beat both). Both make later overrides hard, which is why they are avoided.
</details>

**Q4. What weight do `:is()`, `:not()` and `:where()` carry?**
<details><summary>Answer</summary>

`:is()` and `:not()` take the weight of their most specific argument (measured: `:is(#x, .y) p` carried an id's weight). `:where()` always weighs zero (measured: it lost to a plain class written later), which is why libraries put their defaults inside it.
</details>

**Q5. Which properties inherit, and why does a button not inherit the page's font?**
<details><summary>Answer</summary>

Text properties inherit (`color`, `font-family`, `font-size`, `line-height`); box properties do not (`margin`, `padding`, `border`, `background`). The browser's own stylesheet matches buttons with an explicit font, and a matched value always beats an inherited one, so a button needs `font: inherit`.
</details>

**Q6. Three ways to fix the blue button, from best to worst?**
<details><summary>Answer</summary>

Best: a rule of equal specificity (`#checkout .btn`) in your later stylesheet. Next: put the legacy stylesheet in a lower cascade layer so your simple class wins before specificity is compared. Worst: `!important`, which works but forces every future override to use it too.
</details>

## 2.2 Colour, contrast, opacity and custom properties

**The problem:** The brand brown is typed in forty places, so changing it means forty edits and one forgotten spot. Grey text that looks elegant on your bright screen is unreadable on Priya's phone in the sun. A "sold out" card dimmed with one property also dims its button and its text. Colour must be written once, readable by everyone, and faded only where you mean it.

**What you will be able to do:** write any colour in the format that suits the job; calculate and check contrast; choose between opacity and a transparent colour; and build a small colour system with custom properties that can be overridden per component.

### Writing colours
The same colour can be written in several ways. All of these are understood by every current browser:

| Format | Example | Best for |
|---|---|---|
| named | `white`, `black`, `transparent` | quick values; about 150 names exist |
| hex | `#6b3f1d` | copying from a design tool |
| hex with transparency | `#6b3f1d80` | a hex colour at about half opacity (measured: `rgba(107, 63, 29, 0.5)`) |
| **RGB (red, green, blue)** | `rgb(107 63 29)` or `rgb(107 63 29 / 0.5)` | values from code; the part after the slash is transparency |
| **HSL (hue, saturation, lightness)** | `hsl(26 57% 27%)` | making lighter and darker shades by changing one number |
| the text colour | `currentColor` | borders and icons that follow the text colour |

**Hex** is red, green and blue in pairs of base-16 digits: `6b` is 107, `3f` is 63, `1d` is 29. **HSL** is easier for people: hue is an angle on the colour wheel (26 is orange-brown), saturation is how vivid, lightness how light. Formats convert approximately: measured, `hsl(26 57% 27%)` became `rgb(108, 64, 30)`, one step away from the brand's `rgb(107, 63, 29)` on each channel. Copy exact brand colours in the format the designer gave you.

```css
.price  { color: #6b3f1d; }                     /* hex */
.hover  { background: hsl(26 57% 20%); }        /* the same hue, darker: change the last number */
.scrim  { background: rgb(0 0 0 / 0.5); }        /* black at half transparency */
.notice { border-left: 4px solid currentColor; } /* the border follows the text colour */
```

### Contrast: what it is and how it is calculated
**Contrast** is the difference in brightness between text and its background, written as a ratio from 1 : 1 (identical) to 21 : 1 (black on white). **WCAG (Web Content Accessibility Guidelines)**, the accessibility standard from the **W3C (World Wide Web Consortium)**, asks at level **AA (the usual middle level of conformance)** for:

| What | Minimum ratio |
|---|---|
| normal text | 4.5 : 1 |
| large text (24 px, or about 18.67 px bold) | 3 : 1 |
| focus rings and parts of controls | 3 : 1 |

Ratios are not rounded: 4.499 fails. The calculation has three steps:
1. Turn each colour into its **relative luminance** (its brightness as the eye sees it, from 0 for black to 1 for white): each channel is converted to a linear value, then mixed as 21% red, 72% green and 7% blue, because the eye is most sensitive to green.
2. Add 0.05 to both luminances (a small allowance for screen glare).
3. Divide the lighter by the darker.

Worked on Corner Cup's brown text on cream:

```text
   brown #6b3f1d   channels 107, 63, 29     linear 0.1470, 0.0497, 0.0123   luminance 0.0677
   cream #fff8ee   channels 255, 248, 238   linear 1.0000, 0.9387, 0.8550   luminance 0.9457

   ratio = (0.9457 + 0.05) / (0.0677 + 0.05) = 8.46 : 1     passes 4.5 easily
```

Computed the same way:

| Text on background | Ratio | Passes 4.5 : 1 |
|---|---|---|
| brown `#6b3f1d` on cream `#fff8ee` | 8.46 : 1 | yes |
| white on brown `#6b3f1d` | 8.92 : 1 | yes |
| grey `#999999` on white | 2.85 : 1 | **no** |
| grey `#767676` on white | 4.54 : 1 | yes, just |
| tan `#c9a27a` on cream | 2.23 : 1 | **no** |

You will rarely calculate by hand: the DevTools colour picker shows the ratio, and so do browser extensions. But knowing the formula explains why a bright yellow fails on white while a dark blue passes: green and red carry most of the brightness.

### Opacity versus a transparent colour
`opacity` fades **the whole element and everything inside it**, text, images and buttons included, and it creates a stacking context (Session 5). A transparent colour fades **only that one colour**.

```css
.sold-out { opacity: 0.5; }                         /* the text and the Order button fade too */
.sold-out { background: rgb(255 255 255 / 0.6); }    /* only the background fades */
```

### Custom properties
A **custom property** is a named value you define once and reuse with `var()`. Its name starts with two hyphens. Custom properties follow the normal cascade and **inherit**, which makes them far more powerful than constants: a value set on an element applies to that element and everything inside it.

```css
:root {                       /* the whole page */
  --brand: #6b3f1d;
  --cream: #fff8ee;
  --space: 1rem;
}
.order { background: var(--brand); color: white; padding: var(--space); }
.card  { border: 1px solid var(--brand, #333); }   /* #333 is used only if --brand is not defined */
```

**Scope and overriding.** A component can redefine a custom property for itself and everything inside it. Measured: the same text rule gave brown outside a card and green inside a card that redefined `--brand`.

```css
.card.seasonal { --brand: #1e5631; }   /* every var(--brand) inside this card is now green */
```

**The fallback.** The second value inside `var()` is used when the property is not defined at all.

**The trap: an invalid value does not fall back to your earlier line.** Normally, an invalid declaration is dropped and an earlier one survives (section 1.3). With `var()`, the browser cannot know the value is wrong until it uses it, so the property is treated as **unset**. Measured: a paragraph with a blue colour, followed by a colour taken from a custom property holding `20px`, did not stay blue: it inherited its parent's red.

```css
p { color: blue; color: var(--size); }   /* --size is 20px: not a colour. Result: inherited, NOT blue */
```

**From Python:** a custom property on `:root` is like a module-level constant; a custom property redefined on a component is like a value overridden in a nested scope, which every function inside that scope sees. Python raises an error for a value of the wrong type; CSS silently treats the property as unset.

**In real life:**
- Priya darkens the brand brown in one line of `:root`, and forty places update. Dark mode (Day 3) is the same names given a second set of values.
- AgentDesk's `index.css` keeps every colour as a custom property and defines a second set for dark mode; its comments record measured contrast fixes.
- A "sold out" card dimmed with `opacity` also dimmed its Order button below 4.5 : 1, so the button looked disabled but still worked. A lighter background and a "Sold out" label fixed it.
- Placeholder text in light grey is the most common contrast failure on the web; `#999999` on white is 2.85 : 1.

**Try it.**
1. Move every brand colour in your `style.css` into custom properties on `:root`, and use `var()` everywhere.
2. In DevTools, click the colour square next to a `color` value: the picker shows the contrast ratio. Check all your text.
3. Redefine `--brand` on one card only and watch only that card change.
4. Set a custom property to `20px` and use it as a colour; read the computed value and explain it.

**Watch out:**
- Light grey text is the classic contrast failure.
- `opacity` fades everything inside, and creates a stacking context.
- A custom property with an invalid value makes the property unset, not "the earlier line".
- Custom property names are case-sensitive: `--Brand` and `--brand` are different.

**When not to use it:** do not put every number in a custom property: use them for values that are shared or themed (colours, spacing, radius), not for one-off sizes.

**Where it is used:** every design system stores colours as custom properties; dark mode is a second set of values for the same names; Tailwind v4 (Day 5) generates its theme as custom properties.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. `opacity: 0.5` versus `rgb(0 0 0 / 0.5)`?**
<details><summary>Answer</summary>

`opacity` fades the element and everything inside it, text and buttons included, and it creates a stacking context. A colour with transparency fades only that one colour, for example a backdrop's background.
</details>

**Q2. What contrast does body text need, and how is it calculated?**
<details><summary>Answer</summary>

At least 4.5 : 1 (WCAG level AA); large text and focus rings need 3 : 1. Each colour is turned into its relative luminance (linear channels weighted about 21% red, 72% green, 7% blue), 0.05 is added to both, and the lighter is divided by the darker. Brown on cream: (0.9457 + 0.05) / (0.0677 + 0.05) = 8.46 : 1.
</details>

**Q3. When is the fallback in `var(--brand, #333)` used?**
<details><summary>Answer</summary>

When `--brand` is not defined for that element at all. It is a safety net for components used outside the theme. It is **not** used when `--brand` is defined but holds an invalid value.
</details>

**Q4. A colour uses `var(--size)`, and `--size` is `20px`. What colour does the text get?**
<details><summary>Answer</summary>

The property is treated as unset: `color` inherits from the parent (measured: the text became the parent's red, not the blue written on the line before). The browser can only find the value invalid when it substitutes it, too late to fall back to an earlier declaration.
</details>

**Q5. How do you restyle one component's colours without touching its rules?**
<details><summary>Answer</summary>

Redefine the custom properties on that component: every `var()` inside it picks up the new value, because custom properties inherit (measured: a card that redefined `--brand` turned its text green while the rest stayed brown).
</details>

**Q6. Why can `#c9a27a` on cream fail while `#6b3f1d` on cream passes?**
<details><summary>Answer</summary>

The tan is light, so its luminance is close to the cream's: the ratio is 2.23 : 1. The brown is dark, so the ratio is 8.46 : 1. Contrast depends on the difference in luminance, not on how different the colours look in hue.
</details>

## 2.3 Pseudo-classes and pseudo-elements: styling states and parts

**The problem:** Rahul presses Tab and cannot see where he is. Buttons give no sign that they react to a pointer. The order form shows no difference between an empty field and a wrong one. And every second row of the price list should be shaded, but you do not want to add a class to every row by hand. Styles must change with an element's **state** and **position**, and sometimes target only a **part** of an element.

**What you will be able to do:** style hover, press and keyboard focus correctly; style form states; select items by their position in a list with formulas; and add or style parts of elements (a currency sign, bullet colours, placeholders) without changing the HTML.

### Pseudo-classes: a state or a position
A **pseudo-class** (one colon) selects a whole element when it is in a certain state or position. It counts as a class in specificity.

**User action:**

| Pseudo-class | Matches | Use |
|---|---|---|
| `:hover` | the pointer is over it | feedback on a mouse; never the only signal (phones have no hover) |
| `:active` | it is being pressed | a pressed look |
| `:focus` | it has keyboard focus (also after a click) | rarely styled alone |
| `:focus-visible` | it has focus **and** the browser judges a ring is needed (keyboard use) | the focus ring |
| `:focus-within` | it, **or anything inside it**, has focus | highlight a whole form or card while one field is active (measured: a form got its outline when its input was focused) |

**Form states:**

| Pseudo-class | Matches |
|---|---|
| `:disabled`, `:enabled` | form controls that are, or are not, disabled |
| `:checked` | ticked checkboxes and selected radio buttons |
| `:required`, `:optional` | fields with or without the required attribute |
| `:invalid`, `:valid` | fields whose value breaks, or meets, their rules (for example an email field with no @) |
| `:placeholder-shown` | a field still showing its placeholder, so it is empty |

**Position in the tree (structural):**

| Pseudo-class | Matches | Measured |
|---|---|---|
| `:first-child`, `:last-child` | the first or last child of its parent | the last list item turned bold |
| `:only-child` | an element with no siblings | |
| `:nth-child(2n)` or `:nth-child(even)` | the 2nd, 4th, 6th ... | items 2 and 4 matched, item 1 did not |
| `:nth-child(odd)` or `:nth-child(2n+1)` | the 1st, 3rd, 5th ... | |
| `:nth-child(3n+1)` | the 1st, 4th, 7th ... | |
| `:nth-child(-n+3)` | the first three | |

The formula `an+b` counts from 1: `n` takes the values 0, 1, 2 and so on, and every result that is a real position matches. `2n` gives 0, 2, 4, 6, so positions 2, 4, 6 match.

**Logical:** `:not(.sold-out)` matches elements that do not match the argument; `:is()` and `:where()` group selectors (their weight is in 2.1); `:has()` selects a parent by what it contains (Session 5).

```css
.btn:hover:not(:disabled) { background: #4f2d12; }     /* feedback, but never on a disabled button */
.btn:active { transform: translateY(1px); }              /* the pressed look */
:focus-visible { outline: 3px solid #1a73e8; outline-offset: 2px; }   /* one ring for the whole site */
.signin:focus-within { box-shadow: 0 0 0 3px #f3e9dc; }  /* the whole form while a field is active */
input:invalid:not(:placeholder-shown) { border-color: #b3261e; }     /* wrong, but only after typing */
.menu-table tr:nth-child(even) { background: #fff4e0; }  /* zebra stripes */
nav li:first-child a { font-weight: 700; }
```

The last-but-two rule shows a real pattern: `:invalid` alone would paint every empty required field red before the user has typed anything. Adding `:not(:placeholder-shown)` waits until the field has content.

### Pseudo-elements: a part of an element
A **pseudo-element** (two colons) selects a part of an element, or creates one. It counts as a type in specificity.

| Pseudo-element | Selects or creates | Use |
|---|---|---|
| `::before`, `::after` | a new first or last child inside the element | decoration, icons, the currency sign |
| `::placeholder` | the placeholder text of a field | its colour (mind the contrast) |
| `::marker` | the bullet or number of a list item | bullet colour and size |
| `::selection` | the text the user has selected | the selection colour |
| `::first-letter`, `::first-line` | the first letter or line of a block | drop caps in articles |

**`::before` and `::after` need `content`.** Without it, they are not created at all. Measured: a rule with a background but no `content` produced nothing (its content stayed `none`); with `content` set, the pseudo-element appeared.

```css
.price::before { content: "$"; }                 /* shows a dollar sign before every price */
.badge::after  { content: ""; display: inline-block; width: 6px; height: 6px; border-radius: 50%; background: currentColor; }
li::marker     { color: #6b3f1d; }
::placeholder  { color: #767676; }               /* 4.54 : 1 on white: still readable */
```

**Text added with `content` is decoration.** Screen readers do not reliably read it, and it cannot be selected or copied. A price that people must hear belongs in the HTML.

**From Python:** pseudo-classes are like computed properties in Python: you do not store "is hovered" or "is the second item" anywhere; the browser works it out from the current state, and your rule reacts.

**In real life:**
- Rahul tabs through the page and cannot see where he is, because someone wrote a rule that removed every outline. One `:focus-visible` rule gives keyboard users a clear ring without showing one on every mouse click.
- A sign-up form painted every empty field red on page load with `:invalid`; adding `:not(:placeholder-shown)` made it wait for the user.
- Priya's price list gets zebra stripes from one `:nth-child(even)` rule, and they stay correct when a drink is added.
- A menu hid its sub-links behind `:hover`; on Meera's phone they could never be reached.

**Try it.**
1. Add the `:focus-visible` rule and press Tab through all four pages. Then click a button with the mouse: no ring.
2. Use the `:hov` button in the Styles pane to force `:hover` and `:active` on a button without the mouse.
3. Stripe the menu table with `:nth-child(even)`, then try `3n+1` and `-n+3` and predict before you look.
4. Add a dollar sign to every price with `::before`, then remove `content` and watch it disappear.

**Watch out:**
- Phones have no hover: nothing important may depend on `:hover` alone.
- `:invalid` matches empty required fields before the user types.
- `::before` and `::after` do nothing without `content`.
- `:nth-child` counts all children, not only those of one type; `:nth-of-type` counts one type.
- Placeholder text must still pass contrast.

**When not to use it:** do not put important text in `content`, and do not use `:nth-child` to style one specific item that has a meaning of its own: give it a class.

**Where it is used:** every interactive control (hover, press, focus), every form (validation states), every list and table (stripes), and every icon added without extra markup.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Pseudo-class versus pseudo-element?**
<details><summary>Answer</summary>

A pseudo-class (one colon) selects a whole element by state or position: `:hover`, `:focus-visible`, `:disabled`, `:nth-child()`. A pseudo-element (two colons) selects a part of an element, or creates one: `::before`, `::after`, `::placeholder`, `::marker`. A pseudo-class weighs like a class; a pseudo-element like a type.
</details>

**Q2. Why `:focus-visible` instead of `:focus`?**
<details><summary>Answer</summary>

`:focus` also matches after a mouse click, which is why designers used to remove the ring for everyone, leaving keyboard users lost. `:focus-visible` shows the ring when the browser judges it is needed (keyboard use), so the ring can stay.
</details>

**Q3. What does `:focus-within` do, and where is it useful?**
<details><summary>Answer</summary>

It matches an element when the element itself or anything inside it has focus (measured: a form got its outline when its input was focused). Use it to highlight a whole form, card or search bar while the user works inside it.
</details>

**Q4. Which items does `:nth-child(2n+1)` match, and how do you work it out?**
<details><summary>Answer</summary>

The 1st, 3rd, 5th and so on: put n = 0, 1, 2 ... into 2n + 1 to get 1, 3, 5. It is the same as `:nth-child(odd)`.
</details>

**Q5. Why does a `::before` rule with a background show nothing?**
<details><summary>Answer</summary>

`::before` and `::after` are only created when `content` is set (measured: without it, nothing was generated). Add `content: ""` for a purely decorative shape.
</details>

**Q6. How do you show a field as wrong only after the user has typed?**
<details><summary>Answer</summary>

Combine `:invalid` with `:not(:placeholder-shown)`: an empty field still shows its placeholder, so the rule waits until there is content. `:invalid` alone paints every empty required field red on load.
</details>

**Q7. Why must nothing important depend on `:hover` alone?**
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

## 3.1 The box model: sizes, margins, display and intrinsic sizing

**The problem:** A card you made 340 px wide overflows a 360 px phone. A gap you set to 30 px appears above the wrong element. A box you gave `height: 50%` ignores you completely. In CSS a size is not what it seems until you know what `width` measures, how margins combine, and what percentages refer to. Every layout bug you will ever chase starts here.

**What you will be able to do:** calculate the real size of any box; prevent and use margin collapse; choose the right `display`; size boxes by their content with `min-content`, `max-content` and `fit-content`; and predict what a percentage refers to.

### The four layers of a box
Every element is a box of four layers, from the inside out:

```text
   +-------------------------------------------+
   |  margin   (space outside, transparent)      |
   |   +-----------------------------------+    |
   |   |  border   (the line)               |    |
   |   |   +---------------------------+    |    |
   |   |   |  padding  (space inside,   |    |    |
   |   |   |            takes the       |    |    |
   |   |   |            background)     |    |    |
   |   |   |   +-------------------+   |    |    |
   |   |   |   |     content       |   |    |    |
   |   |   |   +-------------------+   |    |    |
   |   |   +---------------------------+    |    |
   |   +-----------------------------------+    |
   +-------------------------------------------+
```

The background fills the content and the padding, and stops at the border. The margin is always transparent: it is space between boxes, not part of the box's look.

### What `width` measures: `box-sizing`
By default (`box-sizing: content-box`) `width` sets the **content only**, and padding and border are **added** on top. With `border-box`, `width` includes the padding and the border. Measured: a card with `width: 340px`, 16 px padding and a 1 px border is **374 px** wide with `content-box` (340 + 16 + 16 + 1 + 1) and **340 px** with `border-box`.

```css
*, *::before, *::after { box-sizing: border-box; }   /* the reset every modern stylesheet starts with */
```

The selector list includes `::before` and `::after` because pseudo-elements are boxes too and do not match `*` alone. Tailwind's base stylesheet starts with the same reset.

### Margin collapse
**Vertical** margins that touch **collapse**: the gap becomes the larger of the two, not their sum. It happens in three situations:
1. **Between siblings:** a heading's 24 px bottom margin and a paragraph's 16 px top margin give a 24 px gap, not 40.
2. **Between a parent and its first or last child,** when nothing separates them (no padding, no border, no content). The child's margin **escapes** through the parent. Measured: a child with a 30 px top margin pushed its parent 30 px down the page, and the child sat at the parent's top edge.
3. **An empty block** with no height: its top and bottom margins collapse into one.

Margins **never** collapse horizontally, and never for flex items, grid items, floats or absolutely positioned boxes, which is one reason Flexbox and Grid layouts are more predictable.

**How to stop parent and child collapsing.** Put something between them, or make the parent start a new layout context. Measured: with 1 px of padding on the parent, the child's margin stayed inside (the child sat 31 px below the parent's top: 30 px of margin plus 1 px of padding); with `display: flow-root` on the parent, the margin stayed inside with no padding at all.

```css
.card { padding-top: 1px; }      /* anything between the edges stops the collapse */
.card { display: flow-root; }    /* the clean modern fix: a new layout context, nothing else changes */
```

### Negative and automatic margins
- A **negative margin** pulls the box, and the boxes after it, the other way. Measured: a second 50 px box with `margin-top: -20px` started at 30 px, overlapping the first by 20 px. Used to pull an image to the edge of a padded card, or to overlap avatars.
- An **automatic margin** takes the free space on its side. Two automatic side margins on a block with a set width centre it (`margin: 0 auto`, section 1.3). In Flexbox and Grid (Session 4), an automatic margin pushes an item to the far end.

### `display`: how a box takes part in layout
| Value | Behaves as | Used for |
|---|---|---|
| `block` | new line, full width, accepts sizes | sections, cards, paragraphs |
| `inline` | flows in text, ignores width and height | links, emphasis, spans |
| `inline-block` | flows in text, accepts sizes | buttons, badges |
| `none` | removed from the page and from screen readers | hidden content (not `visibility: hidden`, which keeps the space) |
| `flex` / `inline-flex` | a Flexbox container (Session 4) | rows, toolbars, card insides |
| `grid` / `inline-grid` | a Grid container (Session 4) | page shells, galleries |
| `flow-root` | a block that contains its children's margins and floats | stopping margin collapse |
| `list-item` | a block with a bullet | list items |
| `contents` | the box disappears, its children stay | advanced; can hide meaning from screen readers |

### Sizing a box
- **`width: auto`** (the default for a block) fills the parent's content width, minus the box's own margins.
- **A percentage width** is a share of the parent's content width.
- **`min-width` and `max-width`** set limits: `max-width: 60rem` with `width: 100%` fills small screens and stops growing on large ones. `max-width` wins over `width`; `min-width` wins over both.
- **Intrinsic sizes** size a box by its content. Measured with "Cinnamon Oat Flat White": `min-content` was 72.94 px (the longest word, "Cinnamon"), `max-content` was 179.63 px (the whole name on one line), and `fit-content` on the word "Espresso" was 66.7 px (as wide as the content, never wider than the space).

```css
main  { max-width: 60rem; margin: 0 auto; }   /* full width on a phone, capped on a laptop */
.tag  { width: fit-content; }                 /* as wide as its text */
.cell { width: min-content; }                 /* as narrow as its longest word */
```

### Two percentage traps
1. **Padding and margin percentages refer to the parent's width, even at the top and bottom.** Measured: `padding-top: 10%` in a 400 px wide parent was 40 px. This surprises everyone, and it was the classic way to keep a box's shape before `aspect-ratio` existed.
2. **A percentage height needs a parent with a set height.** Measured: `height: 50%` inside a parent with an automatic height did nothing; the box stayed as tall as its content (18 px). This is the same height chain that breaks scrolling in Session 5.

**From Python:** margin collapse is like `max(a, b)` instead of `a + b`; `border-box` is like measuring a parcel including its packaging instead of only its contents.

**In real life:**
- Screenshot 2: without the reset, each card was 374 px wide on a 360 px phone, 14 px too wide, so the page scrolled sideways. On a 1440 px laptop the extra 14 px was invisible.
- A designer gave a card's first heading a top margin, and the whole card moved down instead: the margin escaped through the card. `display: flow-root` on the card fixed it.
- Dev's board used `height: 50%` on a panel inside a parent with no height, and the panel collapsed to its content.
- A product page kept its image boxes square with `padding-top: 100%`, an old trick that works because padding percentages use the width.

**Try it.**
1. Comment out the reset, add `width: 340px` to `.card`, and read the box model diagram in DevTools (340 + 32 + 2). Narrow to 360 px and watch the overflow. Restore the reset.
2. Give a card's first heading `margin-top: 30px` and watch the card move; then add `display: flow-root` to the card.
3. Give a test box `padding-top: 10%` inside a 400 px parent and check the 40 px in the Computed tab.
4. Try `width: min-content`, `max-content` and `fit-content` on the longest drink name.

**Watch out:**
- Without the reset, padding and border make boxes wider than their `width`.
- A child's top margin can escape through its parent.
- Padding percentages use the parent's width, even vertically.
- A percentage height needs a parent with a set height.
- `display: none` removes the element for screen readers too; `visibility: hidden` keeps its space.

**When not to use it:** do not fix a few-pixel overflow with `overflow: hidden` before checking `box-sizing`; do not use negative margins to fix spacing you do not understand.

**Where it is used:** every box on every page. When something is "a few pixels too wide", suspect `content-box`; when a gap appears in the wrong place, suspect margin collapse.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. What does `border-box` change? Give the numbers.**
<details><summary>Answer</summary>

It makes `width` include padding and border. A card with `width: 340px`, 16 px padding and a 1 px border is 374 px wide with the default `content-box`, and exactly 340 px with `border-box` (both measured). That 14 px is what made Priya's page scroll sideways.
</details>

**Q2. When do margins collapse, and when never?**
<details><summary>Answer</summary>

Vertical margins collapse into the larger one: between siblings, between a parent and its first or last child when no padding, border or content separates them, and in empty blocks. They never collapse horizontally, and never for flex items, grid items, floats or absolutely positioned boxes.
</details>

**Q3. A heading's top margin moves its whole card down. Why, and how do you fix it?**
<details><summary>Answer</summary>

The margin collapses through the card, because nothing separates the card's top edge from the heading's. Add padding or a border to the card, or give it `display: flow-root` (measured: the margin then stayed inside).
</details>

**Q4. `padding-top: 10%` in a 400 px wide, 100 px tall parent: how much padding?**
<details><summary>Answer</summary>

40 px (measured). Padding and margin percentages always refer to the parent's width, even at the top and bottom.
</details>

**Q5. Why does `height: 50%` sometimes do nothing?**
<details><summary>Answer</summary>

A percentage height is a share of the parent's height, and a parent with an automatic height has no fixed height to share, so the percentage is ignored and the box takes its content height (measured). Give the parent a height, or use Flexbox or Grid to share the space.
</details>

**Q6. What are `min-content`, `max-content` and `fit-content`?**
<details><summary>Answer</summary>

Sizes taken from the content: `min-content` is as narrow as possible without overflowing (the longest word), `max-content` is the content on one line with no wrapping, and `fit-content` is the content's size but never more than the available space. Measured for "Cinnamon Oat Flat White": 72.94 and 179.63 px.
</details>

**Q7. `display: none` versus `visibility: hidden`?**
<details><summary>Answer</summary>

`display: none` removes the box: it takes no space and screen readers skip it. `visibility: hidden` hides it but keeps its space in the layout (and screen readers skip it too). Use `display: none` to remove, `visibility: hidden` when the space must stay.
</details>

## 3.2 Units, and `min()`, `max()` and `clamp()`

**The problem:** A layout that is perfect on your laptop breaks on Priya's phone. Dev's "Mark ready" buttons hide under the phone's browser toolbar. A user who set a larger text size in their browser still gets tiny text, because every size was written in pixels. The unit you choose decides how a size reacts to the screen, to the text size, and to the parent.

**What you will be able to do:** choose the right unit for each job; predict how `em` compounds; size full-height layouts that work on phones; and write sizes that adapt to the screen within limits, with `min()`, `max()` and `clamp()`.

### Absolute and relative units
| Unit | Relative to | Use for |
|---|---|---|
| `px` | a fixed screen dot | borders, shadows, small fixed details |
| `rem` | the **root** font size (16 px by default) | font sizes and spacing: they follow the user's text-size setting |
| `em` | the element's **own** font size | padding that grows with its text (button padding) |
| `%` | something of the parent: its width for `width`, padding and margin; its font size for `font-size` | flexible widths |
| `vw`, `vh` | 1% of the window's width or height | full-window sections, with care |
| `svh`, `lvh`, `dvh` | 1% of the smallest, largest, or current (dynamic) visible height | full-height layouts on phones |
| `ch` | the width of the "0" character in the current font | reading width: `max-width: 65ch` |

### `rem` versus `em`, with numbers
`rem` always refers to the root (the `html` element), so it means the same everywhere. Measured: with the root at 20 px, a card's `padding: 1rem` became 20 px. Users who set a larger default font size in their browser get bigger text and spacing automatically, which pixels would ignore.

`em` refers to the element's own font size, so it **compounds** when nested: a list at `1.2em` inside a list at `1.2em` is 1.2 x 1.2 = 1.44 times the base size. That is useful for padding that should grow with a button's text, and a trap for font sizes in nested components.

```css
html { font-size: 100%; }          /* respect the user's setting: 16px by default */
h1   { font-size: 2rem; }          /* 32px, and it grows with the user's setting */
.btn { padding: 0.5em 1em; }        /* padding follows the button's own text size */
.small { font-size: 0.875rem; }    /* use rem, not em, for font sizes that nest */
```

### The viewport units, and the problem with `100vh` on phones
`vh` is 1% of the window's height. On a phone the browser's toolbars appear and disappear as you scroll, so "the window's height" changes. `vh` is defined from the **largest** height (toolbars hidden), so `100vh` is taller than what you can see while the toolbars show, and the bottom of the page hides under them. Three newer units make the choice explicit:
- `svh`: the **small** height, toolbars showing. Never too tall.
- `lvh`: the **large** height, toolbars hidden. The same as `vh`.
- `dvh`: the **dynamic** height, which follows the toolbars as they move.

They are supported in Chrome 108, Safari 15.4 and Firefox 101 and later (web.dev). Write the old unit first as a fallback:

```css
.shell { height: 100vh; height: 100dvh; }   /* browsers without dvh keep the first line */
```

Two caveats: `vw` includes a classic scrollbar's width, so `width: 100vw` can cause a few pixels of sideways scroll on desktop; and the on-screen keyboard does not change these units.

### `min()`, `max()` and `clamp()`
These functions choose a value at the moment of layout:
- **`min(a, b)`** takes the smaller: a size that never exceeds a limit.
- **`max(a, b)`** takes the larger: a size that never falls below a limit.
- **`clamp(min, preferred, max)`** takes the preferred value, held between the two limits.

Measured at a 1000 px window and at a 360 px window:

| Value | At 1000 px | At 360 px |
|---|---|---|
| `font-size: clamp(1rem, 2.5vw, 2rem)` | 25 px (2.5% of 1000) | 16 px (2.5vw would be 9 px, held at the 1rem minimum) |
| `width: min(320px, 100%)` | 320 px | 320 px (the page still had room) |
| `width: max(200px, 50%)` | 492 px (half of the 984 px body) | 200 px (half would be 172, held at 200) |

```css
h1      { font-size: clamp(1.5rem, 4vw, 2.5rem); }   /* grows with the window, within limits */
.dialog { width: min(32rem, 100% - 2rem); }           /* never wider than the screen minus a margin */
.sidebar { width: max(14rem, 25%); }                  /* a quarter of the page, never narrower than 14rem */
```

`clamp()` for type and spacing is the base of fluid design, which Day 3 builds on.

**From Python:** `min()`, `max()` and `clamp()` are exactly Python's `min(a, b)`, `max(a, b)` and `max(lo, min(x, hi))`, evaluated by the browser whenever the window changes size.

**In real life:**
- Dev's board used `height: 100vh`; on his phone the "Mark ready" row sat under the toolbar. `100dvh`, with `100vh` as the fallback line, fixed it.
- A site written entirely in pixels ignored a user who had set a 20 px default text size; written in `rem`, it would have grown for them.
- A nested menu written in `em` grew larger at each level until the third level was unreadable; `rem` fixed it.
- A hero heading with `clamp()` reads well from a phone to a large monitor with one rule and no media queries.

**Try it.**
1. Set the root font size to 20 px (the first rule in the block below): a card's `1rem` padding becomes 20 px (measured). Remove it.
2. Set the hero heading to `clamp(1.5rem, 4vw, 2.5rem)` and drag the window from 360 to 1440 px; read the computed size at each end.
3. Give the hero paragraph `max-width: 65ch` and compare how easy long lines are to read.
4. Nest two lists with `font-size: 1.2em` each and compute the inner size before you look.

```css
html { font-size: 20px; }                        /* step 1: then remove it */
h1 { font-size: clamp(1.5rem, 4vw, 2.5rem); }    /* step 2 */
.hero p { max-width: 65ch; }                     /* step 3 */
ul { font-size: 1.2em; }                         /* step 4: nested lists compound */
```

**Watch out:**
- Fixed pixel widths are the classic reason a page works on a laptop and not on a phone.
- `em` compounds when nested; use `rem` for font sizes.
- `100vh` is too tall on phones while the toolbars show.
- `100vw` includes the scrollbar on desktop.

**When not to use it:** do not size text in `vw` alone (it ignores the user's text-size setting and becomes tiny on phones); always hold it inside `clamp()` with `rem` limits.

**Where it is used:** `rem` throughout design systems (Tailwind's spacing scale is in `rem`); `dvh` for app shells on phones; `clamp()` for fluid type and spacing; `ch` for readable article widths.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. `rem` versus `em` versus `px`?**
<details><summary>Answer</summary>

`px` is fixed (good for borders and shadows). `rem` follows the root font size and respects the user's text-size setting (measured: with the root at 20 px, a `1rem` padding became 20 px); use it for font sizes and spacing. `em` follows the element's own font size, so it compounds when nested; use it for padding that should grow with its text.
</details>

**Q2. `vh` versus `dvh`, and how do you write the fallback?**
<details><summary>Answer</summary>

`vh` assumes the phone's toolbars are hidden, so `100vh` is taller than the visible area while they show. `dvh` follows the visible height as the toolbars move (`svh` is the smallest height, `lvh` the largest). Write the old value first, so a browser that does not know `dvh` keeps it:

```css
.shell { height: 100vh; height: 100dvh; }
```
</details>

**Q3. What does `clamp(1rem, 2.5vw, 2rem)` give at 1000 px and at 360 px?**
<details><summary>Answer</summary>

25 px at 1000 px (2.5% of 1000, between the limits) and 16 px at 360 px (2.5vw would be 9 px, so it is held at the 1rem minimum). Both measured.
</details>

**Q4. A list at `1.2em` sits inside another list at `1.2em`. How big is the inner text?**
<details><summary>Answer</summary>

1.2 x 1.2 = 1.44 times the base size, because `em` refers to the parent's computed font size, which is already 1.2 times larger. Use `rem` to avoid the compounding.
</details>

**Q5. Why does `width: 100vw` sometimes cause a sideways scrollbar on desktop?**
<details><summary>Answer</summary>

`vw` is measured on the whole window, including a classic vertical scrollbar, so `100vw` is wider than the space beside the scrollbar by the scrollbar's width. Use `width: 100%` for "the full width of the parent".
</details>

**Q6. Why size text with `clamp()` and `rem` limits rather than `vw` alone?**
<details><summary>Answer</summary>

`vw` alone makes text tiny on phones and huge on large screens, and it ignores the user's text-size setting. `clamp()` with `rem` limits keeps the text between a readable minimum and a sensible maximum, and the `rem` limits follow the user's setting.
</details>

## 3.3 Typography: fonts, sizes, spacing, wrapping and truncation

**The problem:** "Cinnamon Oat Flat White with Salted Caramel and Extra Shot" wraps onto four lines and breaks its card. A pasted web address in Dev's order notes runs straight out of its box. Paragraphs stretched across a wide laptop are tiring to read, and headings inherit line spacing that makes them look cramped. Most of a page is text, so how text is set decides whether the page feels finished.

**What you will be able to do:** choose a font stack that appears instantly; set a size scale and readable line spacing; control spacing, alignment and case; stop long words and addresses from overflowing; and cut text cleanly to one line or to a few lines.

### Font stacks
`font-family` takes a **list** of fonts; the browser uses the first one it has. The list should end with a **generic family** (`sans-serif`, `serif`, `monospace`) as the last fallback. Font names with spaces go in quotes.

```css
body { font-family: system-ui, sans-serif; }                           /* the device's own font: nothing to download */
code { font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; }
h1   { font-family: Georgia, "Times New Roman", serif; }
```

`system-ui` uses the operating system's interface font (San Francisco on a Mac, Segoe UI on Windows), which appears instantly and matches the device. Web fonts that you download (Day 4) look distinctive but must load first.

### Weight and size
**Weight** is a number from 100 (thin) to 900 (black); `400` is normal and `700` is bold. A font only shows the weights it has; others are approximated.

**A type scale** is a small set of sizes that grow by a steady step, so headings look related rather than random:

```css
:root {
  --text-sm: 0.875rem;   /* 14px */
  --text-md: 1rem;       /* 16px: body text */
  --text-lg: 1.25rem;    /* 20px */
  --text-xl: 1.5rem;     /* 24px */
  --text-2xl: 2rem;      /* 32px */
}
h1 { font-size: var(--text-2xl); }
h2 { font-size: var(--text-xl); }
```

### Line height, and why it has no unit
`line-height` sets the distance between lines. For body text, 1.4 to 1.6 times the font size reads comfortably; for large headings, closer to 1.1 or 1.2.

Write it **without a unit**. A unitless value is inherited as a **ratio**, so each element multiplies it by its own font size. A value with a unit is inherited as the **computed length**, so a large heading inside a paragraph-sized parent gets lines that are too tight:

```css
body { line-height: 1.5; }      /* a 16px paragraph gets 24px lines; a 32px heading gets 48px lines */
body { line-height: 24px; }     /* every element gets 24px lines: a 32px heading's lines overlap */
h1, h2, h3 { line-height: 1.2; }   /* tighter for large headings */
```

### Spacing, alignment and case
| Property | Example | Use |
|---|---|---|
| `letter-spacing` | `0.05em` | widen small uppercase labels; never tighten body text |
| `word-spacing` | `0.1em` | rarely needed |
| `text-align` | `left`, `center`, `right`, `justify` | `center` for short headings; avoid `justify` on narrow columns (rivers of white space) |
| `text-transform` | `uppercase`, `capitalize` | uppercase labels, keeping the HTML in normal case |
| `text-decoration` | `underline`, `none` | links; `text-underline-offset: 3px` moves the line away from the letters |
| `font-variant-numeric` | `tabular-nums` | numbers of equal width, so prices line up in a column (Day 4's data table) |

Keep text in normal case in the HTML and uppercase it with CSS: screen readers may spell out text typed in capitals letter by letter, and the design can change without touching the content.

### Readable line length
Very long lines are hard to follow back to the start of the next line. Cap paragraphs at about 60 to 75 characters with the `ch` unit:

```css
.hero p, article p { max-width: 65ch; }
```

### Long words and web addresses
A word longer than its box (a long order code, a pasted web address) does not wrap by default, and runs out of the box. `overflow-wrap: anywhere` lets the browser break it at any point when it must.

```css
.notes { overflow-wrap: anywhere; }   /* breaks a long address instead of overflowing */
```

### Cutting text: one line, or a few lines
**One line with "..."** needs three properties together: clip, no wrapping, and the ellipsis. Measured: a long drink name in a 14 rem card was cut with "...".

```css
.title { overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
```

**A few lines, then "..."** uses line clamping. The prefixed form works in all current browsers; check MDN (Mozilla Developer Network) for the status of the unprefixed `line-clamp` property before relying on it.

```css
.blurb { display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 3; overflow: hidden; }
```

### Balanced headings
`text-wrap: balance` makes the lines of a short heading roughly equal in length, instead of a long first line and one orphan word. It is newer: check MDN for support, and use it for headings only (it is limited to a few lines).

```css
h1, h2 { text-wrap: balance; }
```

**From Python:** a type scale in custom properties is like a dictionary of named sizes; `text-transform: uppercase` is like calling `.upper()` at display time, without changing the stored string.

**In real life:**
- The long cinnamon drink name wrapped onto four lines; the ellipsis rule kept it on one, with the full name still in the HTML for screen readers and search.
- Dev's order notes contained a pasted delivery address with no spaces; `overflow-wrap: anywhere` stopped it from breaking the order card.
- A blog's paragraphs ran 180 characters wide on a large monitor; `max-width: 65ch` made them comfortable.
- A heading with `line-height: 24px` inherited from the body overlapped itself at 32 px; a unitless line height fixed it everywhere.

**Try it.**
1. Add the two line-height rules from this section (unitless on the body, 1.2 on the headings); then change the body's value to `24px` and look at the headings.
2. Give the hero paragraph `max-width: 65ch` and compare.
3. Add `max-width: 14rem` and the three truncation properties to a card title (measured: the long name is cut). Then try the three-line clamp on a card description.
4. Paste a long web address into a card and fix it with `overflow-wrap: anywhere`.

**Watch out:**
- The ellipsis needs all three properties; inside a flex or grid item it may also need `min-width: 0` (Session 4).
- A `line-height` with a unit is inherited as a fixed length.
- Text typed in capitals in the HTML may be read letter by letter; use `text-transform`.
- `justify` on narrow columns leaves large gaps between words.

**When not to use it:** do not truncate text that people need to read in full (an address, a price, an error message); truncate only when the full text is available elsewhere (a detail page, a tooltip, the HTML).

**Where it is used:** product titles, table cells and card descriptions (truncation); every design system's type scale; Day 4's data table (`tabular-nums`).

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

A unitless value is inherited as a ratio, so every child computes its own line height from its own font size. With a unit (`24px` or `1.5em`), children inherit the computed length, and a heading with large text gets lines that are too tight or overlapping.
</details>

**Q3. Why end a font stack with `sans-serif` or `serif`?**
<details><summary>Answer</summary>

The browser uses the first font in the list that it has. If none of the named fonts is available, the generic family guarantees a suitable fallback instead of the browser's default, which is often a serif font.
</details>

**Q4. A pasted web address overflows its card. Which property fixes it, and why does it happen?**
<details><summary>Answer</summary>

A long string with no spaces is one word, and words do not break by default, so it runs out of its box. `overflow-wrap: anywhere` lets the browser break it at any point when it would otherwise overflow.
</details>

**Q5. Why cap paragraphs at about `65ch`?**
<details><summary>Answer</summary>

Lines of about 60 to 75 characters are the easiest to read: the eye finds the start of the next line without effort. The `ch` unit is the width of the "0" character, so `65ch` holds about 65 characters whatever the font size.
</details>

**Q6. Why uppercase with `text-transform` instead of typing capitals?**
<details><summary>Answer</summary>

Screen readers may spell out text typed in capitals letter by letter, and the stored content stays in normal case, so the design can change without editing the content.
</details>

## 3.4 Borders, corners, shadows and outlines

**The problem:** The cards look flat and unfinished; the status labels need to be pills; the user avatar should be a circle; and someone removed the focus outline, so Rahul cannot see where he is. Edges, corners and depth are small properties with large effects, and one of them, the outline, is about access, not looks.

**What you will be able to do:** draw any border on any side; round corners into pills and circles; build soft, layered and inner shadows; and keep a clear focus ring that never shifts the layout.

### Borders
A border has a **width**, a **style** and a **colour**. The shorthand takes all three; any side can be set on its own.

| Style | Looks like | Use |
|---|---|---|
| `solid` | a line | cards, inputs, dividers |
| `dashed` | short dashes | drop zones, "sold out" outlines |
| `dotted` | dots | rarely; subtle dividers |
| `double` | two lines | decorative frames |
| `none` | no border | removing a browser default |

```css
.card    { border: 1px solid #d9c9b6; }          /* width, style, colour */
.notice  { border-left: 4px solid; }             /* one side only; no colour means currentColor */
.divider { border-top: 1px dashed #d9c9b6; }
.input   { border: 1px solid; border-color: #d9c9b6 #d9c9b6 #6b3f1d; }   /* top, sides, bottom */
```

A border with no colour takes the text colour (`currentColor`), which is how one rule gives every notice tone a matching bar (exercise C1). Remember that in `content-box` a border adds to the box's size (3.1).

### Rounded corners
`border-radius` rounds the corners; one value rounds all four, four values go clockwise from the top left.

```css
.card   { border-radius: 12px; }                 /* soft corners */
.pill   { border-radius: 999px; }                /* fully rounded ends, whatever the height */
.avatar { width: 80px; height: 80px; border-radius: 50%; }   /* a circle (measured: 50% on an 80px square) */
.tab    { border-radius: 8px 8px 0 0; }           /* top corners only */
```

Use a large fixed value such as `999px` for pills: it stays a pill as the text grows. Use `50%` for circles and ellipses: it is half of each side.

### Shadows
`box-shadow` draws a shadow outside the box (or inside, with `inset`). The values are: horizontal offset, vertical offset, blur, spread, and colour.

```text
   box-shadow:   0      4px      12px     -2px      rgb(0 0 0 / 0.15)
                 |       |        |         |              |
                 x       y       blur     spread         colour
              (right) (down)  (softness) (grow/shrink)
```

```css
.card       { box-shadow: 0 1px 3px rgb(0 0 0 / 0.12); }              /* a quiet resting shadow */
.card:hover { box-shadow: 0 8px 24px rgb(0 0 0 / 0.15); }             /* lifted: further and softer */
.raised     { box-shadow: 0 1px 2px rgb(0 0 0 / 0.08), 0 4px 12px rgb(0 0 0 / 0.08); }   /* two layers */
.pressed    { box-shadow: inset 0 2px 4px rgb(0 0 0 / 0.15); }        /* inside: looks pressed in */
.focus-ring { box-shadow: 0 0 0 3px #1a73e8; }                         /* spread only: a solid ring */
h1          { text-shadow: 0 1px 2px rgb(0 0 0 / 0.3); }               /* for text over images */
```

Real shadows are soft and come from above, so the vertical offset is positive and the colour is a transparent black, never solid grey. **Layered shadows** (several, separated by commas) look more natural than one heavy shadow: a tight, faint one for the contact edge, and a wide, soft one for the distance. Design systems define a few levels of **elevation** this way and reuse them.

### Outlines and the focus ring
An **outline** is drawn outside the border, **takes no space** (it never moves the layout), and is what browsers use for the **focus ring**. In current browsers it follows the border's rounded corners.

```css
:focus-visible { outline: 3px solid #1a73e8; outline-offset: 2px; }   /* a gap between the box and the ring */
```

Never remove the outline without a replacement, and give the ring at least 3 : 1 contrast against what is around it (2.2). A ring drawn with `box-shadow` also takes no space, but it can be hidden by `overflow: hidden` on a parent, and it does not show in Windows' high-contrast mode; outlines do.

**From Python:** a set of named shadow levels in custom properties is like a small enum of styles: components pick a level by name instead of inventing a new shadow each time.

**In real life:**
- A designer's rule removing every outline left Rahul lost; Session 2's `:focus-visible` rule replaced it.
- AgentDesk's status badges are pills (`rounded-full`, Tailwind's name for a very large radius), and the notice bar on the FDA (U.S. Food and Drug Administration) website uses a thick coloured left border.
- A shop's product cards use a faint resting shadow and a stronger one on hover, so the card feels clickable.
- A ring drawn with `box-shadow` disappeared inside a scrolling list with `overflow: hidden`; an outline with a negative offset stayed visible.

**Try it.**
1. Give the cards a 1 px border, 12 px corners and the resting shadow; add the hover shadow and a transition (Session 5) between them.
2. Make the price a pill with `border-radius: 999px` and some padding.
3. Make a circle from an 80 px square with `border-radius: 50%`.
4. Tab through the page: every link and button shows the ring, and nothing moves when it appears.

**Watch out:**
- In `content-box`, a border adds to the box's size; an outline never does.
- Removing the outline without a replacement hides keyboard focus.
- Heavy solid-grey shadows look dated; use soft, transparent, layered ones.
- A `box-shadow` ring can be clipped by an ancestor's `overflow: hidden`.

**When not to use it:** do not use borders for spacing (use margin or `gap`), and do not use shadows on every element: depth means something only when most things are flat.

**Where it is used:** cards, inputs, buttons, badges and avatars everywhere; design systems define their radius and elevation scales as custom properties; Tailwind's `rounded-*` and `shadow-*` classes are these same properties (Day 5).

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

**Q3. How do you make a pill, and how do you make a circle?**
<details><summary>Answer</summary>

A pill: `border-radius: 999px` (a radius larger than half the height rounds the ends fully, whatever the text length). A circle: a square box with `border-radius: 50%` (measured on an 80 px square).
</details>

**Q4. Read this shadow: `0 4px 12px -2px rgb(0 0 0 / 0.15)`.**
<details><summary>Answer</summary>

No horizontal offset, 4 px down, 12 px of blur, shrunk by 2 px (negative spread), in black at 15% opacity: a soft shadow that falls a little below the box, as if lit from above.
</details>

**Q5. Why use layered shadows?**
<details><summary>Answer</summary>

Real objects cast a sharp, faint shadow where they touch a surface and a soft, wide one further away. Two layers (a tight one and a wide one) imitate that and look more natural than one heavy shadow.
</details>

**Q6. A border with no colour: which colour does it take, and why is that useful?**
<details><summary>Answer</summary>

The element's text colour (`currentColor`). One shared rule can then give each tone of a notice or badge a border that matches its text, by changing only the text colour.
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

**Where we are:** sizes behave. Now arrangement, on **your** Corner Cup pages. Priya's header (your logo and your four nav links) stacks badly and wraps badly on a phone (screenshot 3). Her seven drink cards sit in one long column with gaps on her tablet (screenshot 4). The recipe photo should sit beside the recipe, and the sign-in form should be centred with its labels lined up. This session builds all of it, on your files, one property at a time.

**Recall (5 min):** recall-bank questions 9 and 10, plus: "Why is `100vh` wrong on a phone?"

**Predict (5 min):** your header holds the logo and the nav list. If you write only `display: flex` on the header, what happens to the logo's **height**? (Answer in 4.1, measured on your page.)

## Before you start: tidy your `style.css`
Your `style.css` already contains some Session 4 work, plus a few leftovers from earlier "Try it" steps. Leftovers silently change every number in this session, so fix them first. Measured on your page:

| Leftover in your file | What it does now | Do this |
|---|---|---|
| a rule that sets the `html` font size to 20 px (from Session 3's Try it) | every `rem` becomes 20 px instead of 16: your `14rem` columns become 280 px, and every number in this session changes | delete it |
| a rule that gives `.cards .card` a `max-width` of `20rem` | the cards stop filling their grid columns: at 700 px they are 320 px inside 326 px columns, and your full-width Espresso card shrinks to 320 px instead of 668 | delete it (4.4 explains why) |
| the `.site-header .order` rule with `calc(100% - 12rem)` | your header has no Order button any more, so it does nothing | delete it |
| `#checkout .btn` set back to `blue` | it undoes Session 2's fix | set it back to `var(--brand)` |
| the Session 4 rules you already wrote (`.site-header`, `.cards`, `.card` as a flex column) | they are fine, but rebuild them with this session so you know why each line is there | keep them, and compare with each step below |

Everything below is measured on your `index.html`, `pages/recipe.html` and `pages/login.html`, with your stylesheet tidied as above, at window widths of 360 px (a phone), 700 px (a tablet), 1000 px and 1200 px (laptops).

**Three numbers you will see again and again** (all measured):
- The window is 1000 px wide; `main` is at most `60rem` = 60 x 16 = **960 px**, centred.
- `main` has `padding: 1rem` = 16 px on each side, so the space **inside** `main` is 960 - 16 - 16 = **928 px**.
- At 700 px the inside of `main` is 700 - 32 = **668 px**; at 360 px it is 360 - 32 = **328 px**.

```text
   window 1000 px
   |<-20->|<------------------ main: 960 px ------------------>|<-20->|
          |<-16->|<-------- inside main: 928 px -------->|<-16->|
```

(`px` means pixels, the dots on the screen. `rem` means "root em": a multiple of the root font size, which is 16 px unless you change it.)

## 4.1 Flexbox: putting things in a row (your header)

**The problem:** In your page the header's logo sits on one line and the four nav links stack below it, one per line, filling 120 px of height (measured). Priya wants the logo on the left and the links on the right, in one row, centred vertically, with even spaces between links, and on a phone the links should move below the logo instead of breaking the page.

**What you will be able to do:** turn any group of elements into a row or a column; space them, align them and push them apart; let them wrap on small screens; and predict how the free space is shared, with the arithmetic.

### Step 1: what Flexbox is
**Flexbox** (the "flexible box" layout) arranges the **children** of one element along **one line**: a row or a column.
- The element you give `display: flex` is the **flex container**. On your page: the `header`.
- Its **direct children** become **flex items**. On your page: the logo link and the `nav`. (The `li` elements inside the nav are grandchildren, so they are not affected until the `ul` becomes a flex container too.)

```text
   <header class="site-header">        <- flex container (you add display: flex)
       <a class="logo">Corner Cup</a>   <- flex item 1
       <nav> <ul> <li>... </ul> </nav>  <- flex item 2  (its li's are NOT flex items yet)
   </header>
```

### Step 2: the two directions, called axes
Flexbox always talks about two directions:
- The **main axis**: the direction the items are placed in. By default it runs **left to right**: a row.
- The **cross axis**: across the main axis. In a row it runs **top to bottom**.

```text
   main axis (the row) ---------------------------------->
   +----------------------------------------------------------+   ^
   | [Corner Cup]                      [Home Menu Recipe Login] |   |  cross axis
   +----------------------------------------------------------+   v
```

Every Flexbox property works on one of the two axes. Remember the pairing: **"justify" works along the main axis, "align" works across it.**

### Step 3: `display: flex`, and the surprise
Add only this to `style.css`:

```css
.site-header { display: flex; }
```

Measured at 1000 px: the logo and the nav now sit side by side, and the header shrank from 120 px to 96 px tall. **The surprise:** the logo became **86 px tall**, as tall as the nav with its four stacked links. That is the default of `align-items`, which is `stretch`: every item is stretched across the cross axis to the height of the tallest one. (The logo has 5 px of margin above and below from your own rule that gives every link `margin: 5px`, so 5 + 86 + 5 = 96.)

### Step 4: one property at a time
Now write the full rule. Each line has one job:

```css
.site-header {
  display: flex;                    /* 1. put the children in a row */
  align-items: center;              /* 2. centre them across the row, instead of stretching them */
  justify-content: space-between;   /* 3. push the first and last items to the two ends */
  gap: 1.5rem;                      /* 4. keep at least 24px between items */
  padding: 0.75rem 1rem;            /* 5. space inside the header: 12px top and bottom, 16px left and right */
}
.site-header nav ul {
  display: flex;                    /* 6. the links in a row too: the ul becomes a second flex container */
  gap: 1rem;                        /* 7. 16px between links */
}
```

| Line | Property | Why it is there |
|---|---|---|
| 1 | `display: flex` | makes the header a flex container |
| 2 | `align-items: center` | the cross-axis position of every item; `center` puts each item's middle on the row's middle; the default `stretch` made the logo 86 px tall |
| 3 | `justify-content: space-between` | the main-axis position; `space-between` puts all the free space **between** the items, so the logo goes left and the nav right |
| 4 | `gap` | the minimum space between items; only **between** them, never at the edges |
| 6 | `display: flex` on the `ul` | the `li` elements are children of the `ul`, not of the header, so the `ul` needs its own `display: flex` |
| 7 | `gap: 1rem` | even spaces between the links, with no margins to manage |

### Step 5: the free space, calculated
Measured at 1000 px: the header is 58 px tall, the logo starts at 21 px from the left, the nav is 268.84 px wide and starts at 715.16 px. Where does 715.16 come from?

```text
   header width                                   1000.00
   minus padding left and right (16 + 16)          -32.00
   = space for the items                           968.00
   minus the logo (87.81) and its side margins (5 + 5)   -97.81
   minus the nav (268.84)                          -268.84
   = free space                                    601.35   <- space-between puts ALL of it between the two items

   nav starts at: 16 (padding) + 97.81 (logo and margins) + 601.35 (free space) = 715.16   (measured)
```

The 24 px `gap` is a **minimum**: it only matters when the free space would be smaller than 24 px.

### Step 6: the other `justify-content` values
`justify-content` decides what happens to the free space along the main axis. On your header, with two items, the useful values are `space-between` (one at each end) and `flex-start` (both on the left). For reference, measured with three 100 px boxes in a 500 px row (the left edge of each box, in pixels):

| Value | Box positions | The free space goes |
|---|---|---|
| `flex-start` (default) | 0, 100, 200 | all at the end |
| `center` | 100, 200, 300 | half at each end |
| `flex-end` | 200, 300, 400 | all at the start |
| `space-between` | 0, 200, 400 | all between the boxes |
| `space-around` | 33.33, 200, 366.66 | around each box (half-size at the edges) |
| `space-evenly` | 50, 200, 350 | equal gaps everywhere, edges included |

`space-around` worked out: free space = 500 - 300 = 200; each of the three boxes gets 200 / 3 = 66.67 around it, half on each side, so the first box starts at 33.33.

### Step 7: wrapping on a phone
Narrow the window to 360 px. Measured **without** wrapping: the logo is squeezed to 52.36 px (its two words break onto two lines), the nav keeps its full 268.84 px, and **the page becomes 371 px wide**: it scrolls sideways. Flex items shrink to fit, but each item will not shrink below the width of its own content (4.2 explains this rule), and the four links cannot wrap.

Add wrapping, and a separate gap for rows and columns:

```css
.site-header { flex-wrap: wrap; gap: 0.75rem 1.5rem; }   /* 12px between rows, 24px between items in a row */
```

Measured at 360 px with wrapping: the logo stays 87.81 px wide on the first line, the nav moves to a **second line**, with a 12 px gap between the two lines, and the page is exactly 360 px wide. No sideways scroll.

```text
   360 px, no wrap                         360 px, with flex-wrap: wrap
   +------------------------------+--+     +------------------------------+
   |[Corner|[Home Menu Recipe Login]|>>    | [Corner Cup]                  |
   | Cup]  |                         |     | [Home  Menu  Recipe  Login]   |
   +------------------------------+--+     +------------------------------+
     the page is 371 px: it scrolls         fits in 360 px
```

### Step 8: sharing the space with `flex-grow`
Instead of pushing the nav to the right with `space-between`, you can let the nav **take** all the free space and place its links at its right edge. Each flex item has three sizing numbers:
- **`flex-basis`**: its starting size before any sharing (`auto` means "use the content's size").
- **`flex-grow`**: how many shares of the **free space** it takes (default 0: none).
- **`flex-shrink`**: how much it gives up when space is short (default 1).

```css
.site-header .logo { flex: none; }                    /* never grow or shrink */
.site-header nav   { flex: 1; }                       /* take all the free space */
.site-header nav ul { justify-content: flex-end; }    /* links at the right edge of the nav */
```

Measured at 1000 px: the nav became **846.19 px** wide. The calculation:

```text
   space for the items                   968.00   (1000 - 32 padding)
   minus the logo and its margins         -97.81
   minus the gap between logo and nav     -24.00
   = what the nav can take                846.19   (measured)
```

When several items grow, the free space is split **by their grow numbers**. Three 100 px boxes in a 600 px row have 300 px free; with grow values of 1, 2 and 0 that is 3 shares of 100 px, so the boxes become 100 + 100 = 200, 100 + 200 = 300, and 100 + 0 = 100 px (measured). Shrinking is shared the same way, but weighted by each item's size, so big items give up more (measured: boxes of 100 and 300 px in a 300 px row shrank to 75 and 225).

**The `flex` shorthand** sets all three numbers: `flex: 1` means grow 1, shrink 1, start from 0, so items with `flex: 1` share the space equally; `flex: none` means a fixed size; the default is `flex: 0 1 auto`.

### Step 9: what Flexbox does not change
`flex-direction: row-reverse` and the `order` property change the **picture** only. Measured: with `row-reverse`, buttons 1, 2 and 3 appeared right to left, but pressing Tab after button 1 still went to button 2. Keyboard and screen-reader users follow the HTML order, so never use them to fix an order that has meaning: change the HTML.

**From Python:** the grow arithmetic is a weighted split: `[free * g / sum(grows) for g in grows]`; the header's free space is simply `width - padding - sum(item widths) - gaps`.

**In real life:**
- Screenshot 3 is your own header: without `flex-wrap`, the links pushed the page past 360 px.
- Almost every site header you will build is a flex row: logo on one side, links or actions on the other, `align-items: center`, a `gap`.
- AgentDesk's buttons are small flex rows (`inline-flex` with a `gap`) so an icon and a label line up.

**Try it.**
1. Add only `display: flex` to the header and find the 86 px logo in DevTools. Then add `align-items: center`.
2. Add the full header rule and check the nav's left edge in DevTools: 715.16 px at 1000 px.
3. Turn on the flex overlay (Layout pane) and see the free space between the logo and the nav.
4. Narrow to 360 px without `flex-wrap`, see the sideways scroll, then add `flex-wrap: wrap`.
5. Replace `space-between` with the `flex-grow` version and check the nav's 846.19 px.

**Watch out:**
- `display: flex` affects only the direct children: the links need their own flex container (the `ul`).
- The default `align-items: stretch` makes items as tall as the tallest one.
- Without `flex-wrap: wrap`, items squeeze and can overflow a small screen.
- `order` and `row-reverse` change the picture, not the reading or Tab order.

**When not to use it:** when things must line up in rows **and** columns at the same time (your cards, the sign-in labels), use Grid (4.3).

**Where it is used:** headers, nav bars, toolbars, button groups, the inside of cards, chat boxes.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Which elements does `display: flex` affect?**
<details><summary>Answer</summary>

Only the element's direct children (the flex items). On your page, `display: flex` on the header lines up the logo and the `nav`; the `li` elements inside the nav are not affected until the `ul` also gets `display: flex`.
</details>

**Q2. Why did your logo become 86 px tall when you added only `display: flex`?**
<details><summary>Answer</summary>

The default value of `align-items` is `stretch`: every item is stretched across the cross axis to the height of the tallest item. The nav, with its four stacked links, was 86 px tall (measured). `align-items: center` stops the stretching and centres each item instead.
</details>

**Q3. `justify-content` versus `align-items`?**
<details><summary>Answer</summary>

`justify-content` places the items along the main axis (left to right in a row); `align-items` places them across it (top to bottom in a row). With `flex-direction: column` the two swap directions on screen.
</details>

**Q4. Work out where the nav starts with `space-between` at 1000 px.**
<details><summary>Answer</summary>

Space for the items: 1000 - 32 (padding) = 968. Free space: 968 - 97.81 (logo with margins) - 268.84 (nav) = 601.35. `space-between` puts it all between the two items, so the nav starts at 16 + 97.81 + 601.35 = 715.16 px (measured).
</details>

**Q5. Why did your page scroll sideways at 360 px, and what fixed it?**
<details><summary>Answer</summary>

Flex items stay on one line by default and will not shrink below their content's width; the four links could not wrap, so the nav pushed the page to 371 px (measured). `flex-wrap: wrap` lets the nav move to a second line, and the page fits in 360 px.
</details>

**Q6. What does `flex: 1` on the nav do, and how wide did it become?**
<details><summary>Answer</summary>

It lets the nav grow to take all the free space. 968 (inside the padding) - 97.81 (logo with margins) - 24 (gap) = 846.19 px (measured).
</details>

**Q7. Why is `order` an accessibility risk?**
<details><summary>Answer</summary>

It changes only the visual order. Keyboard focus and screen readers follow the HTML order (measured: Tab went from button 1 to button 2 even though `row-reverse` drew them right to left), so the page tabs and reads in a different order from what is shown.
</details>

## 4.2 Three problems every layout meets: items that will not shrink, buttons that will not line up, and centring

**The problem:** Three things went wrong on your pages: at 360 px the header's nav refused to shrink and pushed the page sideways (4.1); your cards' Order buttons sit at different heights; and the sign-in form hugs the left edge of a wide screen. Each has a standard fix, and the first one appears in almost every project you will build.

**What you will be able to do:** explain and fix the "will not shrink" problem anywhere; line up the buttons in a row of cards without changing their width; and centre anything, choosing the right method.

### Problem 1: items that will not shrink (the minimum-size rule)
**The rule:** a flex item will not shrink below the width of its own content. The browser calls this its **automatic minimum size**. It is deliberate: it stops a button's label from being crushed. But it means that content which cannot wrap pushes everything wider:
- your nav's four links (they cannot wrap in a row) pushed the page to 371 px at 360 px (measured, 4.1);
- in Dev's order rows, a long order code with no spaces pushed the "Done" button out of a 320 px row (measured).

There are two cures, for two situations:

```css
/* Cure 1: let the items move to a new line (your header) */
.site-header { flex-wrap: wrap; }

/* Cure 2: let one item shrink below its content, and cut the text (Dev's order rows) */
.order-row { display: flex; gap: 0.5rem; }
.order-row .name {
  flex: 1;
  min-width: 0;              /* remove the automatic minimum */
  overflow: hidden;          /* cut what does not fit */
  white-space: nowrap;
  text-overflow: ellipsis;   /* and show "..." */
}
```

`min-width: 0` overrides the automatic minimum. `overflow: hidden` alone also works, because an item that cuts its content has a minimum of zero. You will meet the same rule in Grid (your sign-in form, 4.3) and in scrolling (Session 5).

### Problem 2: buttons at different heights in a row of cards
Measured at 1000 px with your seven cards in the grid (4.4): the three cards of a row are **equally tall** (265.08 px each), because a grid stretches the items of one row to the same height. But the Order buttons sit at **569.1, 617.1 and 614.0** px from the top of the page: each button sits straight after its own text, and the descriptions have different lengths.

**The fix, in two lines:** make each card a flex **column**, and give the button an automatic top margin. An automatic margin in a flex container takes **all the free space** on its side, so it pushes the button to the bottom.

```css
.card { display: flex; flex-direction: column; }   /* the card's children stack top to bottom */
.card .order { margin-top: auto; }                  /* the free space goes above the button */
```

Measured: all three buttons now end at **649.1 px**.

**The new surprise:** the buttons became **264.67 px wide**, the full width of the card. In a flex **column** the cross axis runs left to right, and the default `align-items: stretch` stretches every child to the card's width. Stop it for the button only:

```css
.card .order { margin-top: auto; align-self: flex-start; }   /* the button keeps its own width */
```

Measured: each button is back to **79.75 px**, and the bottoms still line up at 649.1 px. `align-self` is `align-items` for one item.

```text
   before                 margin-top: auto          + align-self: flex-start
   +-----------+          +-----------+             +-----------+
   | Espresso  |          | Espresso  |             | Espresso  |
   | text      |          | text      |             | text      |
   | [Order]   |          |           |             |           |
   |           |          |[  Order  ]|  stretched  | [Order]   |  its own width
   +-----------+          +-----------+             +-----------+
```

### Problem 3: centring
For something inside a parent, the **parent** decides. The five methods, and when each is right:

```css
/* 1. Flexbox: one or a few items, both directions */
.box { display: flex; justify-content: center; align-items: center; }
/* 2. Grid: one item, both directions, the shortest code */
.box { display: grid; place-items: center; }
/* 3. Automatic margins: the one child of a flex or grid container */
.child { margin: auto; }
/* 4. Text and inline items only */
.box { text-align: center; }
/* 5. A block with a maximum width, horizontally, in normal flow */
.child { max-width: 24rem; margin-inline: auto; }
```

**On your sign-in page,** the form is a normal block, so method 5 is enough: give it a maximum width and automatic side margins (`margin-inline` means the left and right margins together). Measured at 1000 px: the form is 384 px wide (`24rem` = 24 x 16) and starts at **308 px**, because (1000 - 384) / 2 = 308.

**Avoid for normal layout:** absolute positioning with `top: 50%`, `left: 50%` and a transform. It takes the box out of the page's flow, so its neighbours no longer make room for it, and it can push content off a short screen. Keep it for overlays (Session 5). A centred box that is taller than its container is cut off at the top; exercise E1's extra challenge shows the fix.

**From Python:** the minimum-size rule is like a function that refuses to truncate a string until you pass an explicit flag: `min-width: 0` is that flag.

**In real life:**
- Your header at 360 px, Dev's order rows, a chat input next to a Send button: the same "will not shrink" rule, every time.
- Every product grid in an online shop lines up its "Add to basket" buttons with `margin-top: auto`.
- Sign-in pages on most sites are a narrow form centred with a maximum width and automatic margins.

**Try it.**
1. Add the two card rules and check the button bottoms in DevTools (649.1 px at 1000 px). Then notice the full-width buttons and add `align-self: flex-start`.
2. Centre your sign-in form with a maximum width of `24rem` and `margin-inline: auto`; check the 308 px.
3. Build Dev's order row with a long code in a 320 px box; watch the button escape; add `min-width: 0` and the ellipsis.

**Watch out:**
- Content that cannot wrap pushes a flex row wider: wrap the row, or give the item `min-width: 0`.
- `margin-top: auto` only works inside a flex (or grid) container.
- In a flex column, children stretch to the full width unless you change `align-items` or `align-self`.
- A centred box taller than its container is cut off at the top.

**When not to use it:** do not centre ordinary content with absolute positioning; do not use `min-width: 0` on text that people must read in full without also giving them a way to see it.

**Where it is used:** every card grid (aligned buttons), every list row with a name and an action (the shrink rule), every dialog and sign-in page (centring).

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. What is a flex item's automatic minimum size, and why does it exist?**
<details><summary>Answer</summary>

A flex item will not shrink below the width of its content. It protects content from being crushed, but content that cannot wrap then pushes the row wider (measured: your nav pushed the page to 371 px at 360 px).
</details>

**Q2. Two ways to stop a row from overflowing because of the minimum size?**
<details><summary>Answer</summary>

Let the items wrap onto a new line (`flex-wrap: wrap`, your header), or let one item shrink below its content with `min-width: 0` and cut its text with the ellipsis rule (Dev's order rows).
</details>

**Q3. How do you line up the Order buttons of cards with different text lengths?**
<details><summary>Answer</summary>

Make each card a flex column and give the button `margin-top: auto`: the automatic margin takes the free space above the button and pushes it to the bottom (measured: all three bottoms at 649.1 px).
</details>

**Q4. Why did the buttons become as wide as the card, and how do you fix it?**
<details><summary>Answer</summary>

In a flex column the cross axis runs left to right, and the default `align-items: stretch` stretches every child to the full width (measured: 264.67 px). `align-self: flex-start` on the button keeps its own width (measured: 79.75 px).
</details>

**Q5. Your sign-in form is 384 px wide in a 1000 px window. Where does `margin-inline: auto` put it?**
<details><summary>Answer</summary>

The two automatic margins share the free space equally: (1000 - 384) / 2 = 308 px from the left (measured).
</details>

**Q6. Name the five ways to centre, and one place for each.**
<details><summary>Answer</summary>

Flexbox (`justify-content` and `align-items` on `center`) for a few items; Grid `place-items: center` for one item; `margin: auto` on the one child of a flex or grid container; `text-align: center` for text; `max-width` with `margin-inline: auto` for a block such as your sign-in form.
</details>

## 4.3 Grid: rows and columns (your recipe page and your sign-in form)

**The problem:** On your recipe page, the photo of the lemon pasta should sit on the left and the ingredients and method on the right, with the text taking whatever width is left. On your sign-in page, the two labels ("Email", "Password") should form one column and the two fields another, perfectly lined up. Flexbox lines things up in **one** direction; here things must line up in **two**: across and down. That is Grid's job.

**What you will be able to do:** define columns with fixed and flexible widths and calculate their sizes; read and use the vocabulary (tracks, lines, cells, `fr`); make an item span several columns; size a column by its content; and avoid Grid's version of the "will not shrink" problem.

### Step 1: what Grid is, in plain words
**Grid** places the children of one element into **rows and columns**, like a table drawn with CSS.
- The element you give `display: grid` is the **grid container**. On your recipe page: `div.recipe-body`.
- Its **direct children** are **grid items**. On your recipe page: the `figure` and `div.recipe-text`.

**The vocabulary, one word at a time:**
- A **column** or a **row** is called a **track**.
- The lines between tracks are numbered: the first column line is 1, and line numbers also count backwards from the end, so -1 is the last line.
- One column crossing one row is a **cell**.

```text
   column lines:  1                2                                   3
                  |   column 1     |             column 2              |
                  |   (180px)      |          (the rest: 1fr)          |
                  +----------------+-----------------------------------+
                  |   figure       |  recipe text: Ingredients, Method |   <- row 1
                  +----------------+-----------------------------------+
```

### Step 2: your recipe page, line by line
```css
.recipe-body {
  display: grid;                          /* 1. its children go into a grid */
  grid-template-columns: 180px 1fr;       /* 2. two columns: 180px, then all the rest */
  gap: 1.5rem;                            /* 3. 24px between the columns */
  align-items: start;                     /* 4. the photo does not stretch to the text's height */
}
.recipe-body figure { margin: 0; }        /* 5. remove the browser's 40px side margins on figure (Session 1) */
```

| Line | Why it is there |
|---|---|
| `grid-template-columns: 180px 1fr` | lists the columns from left to right, with their widths, separated by spaces: a fixed 180 px column for the 180 px photo, then a flexible one |
| `1fr` | **`fr` means "fraction"**: one share of the space that is **left over** after the fixed columns and the gaps |
| `gap` | the space between columns (and rows); like Flexbox's gap, never at the outer edges |
| `align-items: start` | grid items stretch to the row's height by default; `start` keeps the photo at its own height |

### Step 3: the calculation for `1fr`
Measured at 1000 px: the figure is **180 px** wide, and the recipe text is **724 px** wide. The browser works it out in three steps:

```text
   1. the space inside main                      928 px
   2. take away the fixed parts:  the 180px column and the 24px gap
                                  928 - 180 - 24 = 724 px left over
   3. share the left-over space among the fr columns:
      there is 1fr in total, so 1fr = 724 / 1 = 724 px            (measured: 724)
```

**With two flexible columns.** Write `1fr 2fr` instead (the photo gets one share, the text two):

```text
   1. space inside main                 928 px
   2. take away the gap                 928 - 24 = 904 px left over
   3. 1fr + 2fr = 3 shares;  1 share = 904 / 3 = 301.33 px
      figure = 1 share = 301.33 px      text = 2 shares = 602.67 px     (both measured)
```

`fr` is always "a share of what is left after everything fixed". It never includes the gaps.

**On a phone, two columns are too tight.** Measured at 360 px with `180px 1fr`: the inside of `main` is 328 px, so the text column is squeezed to about 133 px, a few words per line. The page needs one column on phones and two on wider screens; Day 3 teaches media queries for exactly this, and 4.4 shows a rule that does it automatically.

### Step 4: your sign-in form: a column sized by its content
The form has five children in this order: label, input, label, input, button. With two columns, the grid fills the cells in order, left to right, row by row:

```text
               column 1 (labels)      column 2 (fields)
   row 1:      [Email   ]             [ email field          ]
   row 2:      [Password]             [ password field       ]
   row 3:      [ Log in button, spanning both columns        ]
```

```css
.signin {
  display: grid;
  grid-template-columns: max-content minmax(0, 1fr);   /* labels as wide as the widest label; fields take the rest */
  align-items: center;                                  /* each label in the middle of its row, beside its field */
  gap: 0.75rem 1rem;                                    /* 12px between rows, 16px between the columns */
  max-width: 24rem;                                     /* 384px at most */
  margin-inline: auto;                                  /* centred (4.2) */
}
.signin input  { font: inherit; padding: 0.5rem; border: 1px solid #d9c9b6; border-radius: 8px; }
.signin button { grid-column: 1 / -1; }                  /* from the first column line to the last: both columns */
```

**Each new word explained:**
- `max-content`: the column is exactly as wide as its widest content on one line. Measured: **74.05 px**, the width of the word "Password".
- `grid-column: 1 / -1`: "start at column line 1, end at the last line (-1)". The button spans both columns: measured **384 px**, the whole form.

**The calculation for the field column at 1000 px:**

```text
   form width                        384.00   (24rem x 16)
   minus the label column            -74.05   ("Password", measured)
   minus the gap between columns     -16.00
   = the field column                293.95   (measured)
```

### Step 5: Grid's "will not shrink" trap (why `minmax(0, 1fr)`)
Write the second column as plain `1fr` and narrow to 360 px. Measured: the fields stay **266 px** wide and the page becomes **372 px** wide: it scrolls sideways. Why? A text field has a built-in natural width (about 20 characters), and plain `1fr` secretly means `minmax(auto, 1fr)`: "**at least as wide as the content**, then a share". The field's 266 px is that minimum, and it does not fit in 328 - 74.05 - 16 = 237.95 px.

`minmax(minimum, maximum)` sets a track's smallest and largest size. Writing `minmax(0, 1fr)` says "**the minimum is zero**, the maximum one share". Measured at 360 px: the fields shrink to **237.95 px**, and the page is exactly 360 px wide. At 1000 px nothing changes (still 293.95 px). It is the same rule as Flexbox's `min-width: 0` in 4.2, written the Grid way.

### Step 6: more Grid you will meet
- **Rows you did not define.** Your gallery (4.4) defines only columns. When there are more items than one row holds, the browser adds rows by itself; these are the **implicit** rows (your seven cards make three rows). `grid-auto-rows` sets their height.
- **Naming areas.** For a page with a top bar, a sidebar and content (Dev's staff board, Session 5 and exercise H1), you can draw the layout as text with `grid-template-areas` and name each item's area. Measured at 1000 by 600: the top bar spanned both columns at 56 px tall, the sidebar was 220 px wide, and the content took the other 780 px.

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

- **Subgrid.** A grid item can reuse its parent's columns with `grid-template-columns: subgrid`, so content inside different cards lines up across all of them (Day 6).

**From Python:** a grid is like a two-dimensional list with named column widths; `grid-column: 1 / -1` uses a negative index from the end the way `row[-1]` does; and `1fr` is "the remainder, divided by the number of shares".

**In real life:**
- Your recipe page: a fixed column for the photo, a flexible one for the text.
- Your sign-in form: labels sized by their content, fields taking the rest; most forms on the web are built this way.
- Dashboards and admin consoles are a grid shell: a top bar, a sidebar and a content area that must line up exactly.

**Try it.**
1. Add the recipe rule; check the 180 px and 724 px in DevTools, with the grid overlay on (Layout pane) to see the column lines.
2. Change the columns to `1fr 2fr` and check 301.33 and 602.67 px.
3. Build the sign-in grid with plain `1fr`, narrow to 360 px and find the sideways scroll; then change to `minmax(0, 1fr)`.
4. Remove `grid-column: 1 / -1` from the button and see it squeeze into the first column.

**Watch out:**
- `fr` shares only what is left after fixed widths **and gaps**.
- Plain `1fr` means "at least the content": use `minmax(0, 1fr)` when a column must be able to shrink.
- Grid items stretch to the row's height by default; `align-items: start` stops it.
- Only direct children are grid items.

**When not to use it:** for one row of items that only share space (your nav links), Flexbox is shorter and simpler.

**Where it is used:** page shells, forms, galleries, dashboards, recipe and article layouts, calendars.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. What does `fr` mean, and what does it share?**
<details><summary>Answer</summary>

"Fraction": one share of the space left over after fixed widths and gaps. On your recipe page at 1000 px: 928 - 180 - 24 = 724 px left over, and with `1fr` the text column gets all of it (measured: 724 px).
</details>

**Q2. With `1fr 2fr` and a 24 px gap in 928 px, how wide is each column?**
<details><summary>Answer</summary>

928 - 24 = 904 px to share; 3 shares of 301.33 px; the first column 301.33 px, the second 602.67 px (both measured).
</details>

**Q3. What is a track, a line and a cell?**
<details><summary>Answer</summary>

A track is one column or one row. Lines are the numbered boundaries between tracks (the first is 1, the last is -1). A cell is where one column crosses one row.
</details>

**Q4. What does `max-content` do in your sign-in form?**
<details><summary>Answer</summary>

It makes the label column exactly as wide as its widest content on one line: the word "Password", 74.05 px (measured). The field column takes the rest: 384 - 74.05 - 16 = 293.95 px.
</details>

**Q5. Why did the sign-in form overflow at 360 px with `1fr`, and why does `minmax(0, 1fr)` fix it?**
<details><summary>Answer</summary>

Plain `1fr` means `minmax(auto, 1fr)`: at least as wide as the content. A text field's natural width (266 px, measured) did not fit in the 237.95 px available, so the page became 372 px wide. `minmax(0, 1fr)` sets the minimum to zero, so the fields shrink to 237.95 px and the page fits.
</details>

**Q6. How does the button span both columns?**
<details><summary>Answer</summary>

`grid-column: 1 / -1` places it from the first column line to the last one, so it covers every column (measured: 384 px, the whole form).
</details>

## 4.4 Your gallery: the right number of columns at every width

**The problem:** Your seven drink cards sit in one long column on Priya's tablet (screenshot 4). A phone needs one column, a tablet two, a laptop three, and new screen sizes appear every year, so writing a rule for every width would never end. One rule should choose the number of columns by itself, and you should be able to **calculate** what it will choose.

**What you will be able to do:** write the self-adjusting gallery rule; calculate its number of columns and their widths at any window size; choose between `auto-fit` and `auto-fill`; make one card span the full width; and avoid the `max-width` mistake that breaks a grid.

### The rule, read from the inside out
This is the rule in your file, with your own minimum of `14rem`:

```css
.cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(14rem, 100%), 1fr));
  gap: 1rem;
}
```

Read it in four steps, from the inside out:
1. `14rem` is 14 x 16 = **224 px**: the narrowest a card may be.
2. `min(14rem, 100%)` takes the **smaller** of 224 px and the gallery's full width, so on a screen narrower than 224 px the minimum shrinks to fit instead of overflowing.
3. `minmax(that, 1fr)` makes each column **at least** the minimum and **at most** one share of the free space.
4. `repeat(auto-fit, ...)` makes **as many columns as fit**, then shares out whatever space is left.

### How many columns fit: the calculation
With `n` columns of 224 px and 16 px gaps **between** them (there are `n - 1` gaps), the row needs:

```text
   needed width = n x 224 + (n - 1) x 16
```

The browser takes the largest `n` whose needed width fits inside `main` (928 px at 1000 px, 668 px at 700 px, 328 px at 360 px):

| Window | Inside `main` | Try 2 columns | Try 3 | Try 4 | Columns (measured) |
|---|---|---|---|---|---|
| 360 px | 328 | 2 x 224 + 16 = 464: too wide | | | **1** |
| 700 px | 668 | 464: fits | 3 x 224 + 32 = 704: too wide | | **2** |
| 1000 px | 928 | fits | 704: fits | 4 x 224 + 48 = 944: too wide | **3** |
| 1200 px | 928 (`main` stops at 960) | | 704: fits | 944: too wide | **3** |

### How wide each column is: the second calculation
Once the number of columns is known, `1fr` shares out the space: the gaps come off first, then the rest is divided equally.

```text
   at 1000 px:  (928 - 2 gaps x 16) / 3 columns = 896 / 3 = 298.67 px each   (measured: 298.67)
   at  700 px:  (668 - 1 gap  x 16) / 2 columns = 652 / 2 = 326 px each      (measured: 326)
   at  360 px:  328 / 1 column = 328 px                                       (measured: 328)
```

So every card is always **at least 224 px** and the row is always **completely filled**.

### Your seven cards, and the full-width first card
Your file makes the first card span every column:

```css
.card:first-child { grid-column: 1 / -1; }   /* from the first column line to the last */
```

Measured at 1000 px: Espresso is **928 px** wide on its own row, and the other six cards fill two rows of three. The rows were never defined: the browser **adds them** as needed (the implicit rows of 4.3).

```text
   1000 px:  +-----------------------  Espresso (928 px)  -----------------------+
             +------------+  +------------+  +------------+
             | Flat white |  | Cinnamon...|  | Cappuccino |     298.67 px each
             +------------+  +------------+  +------------+
             | Iced coffee|  |   Mocha    |  |   Latte    |
             +------------+  +------------+  +------------+
```

### The `max-width` mistake
A `max-width` on the cards fights the grid. The grid sizes each **column**; a card with a smaller maximum no longer fills its column. Measured at 700 px with your `max-width: 20rem` (320 px): the columns are 326 px, but the cards stop at 320 px, leaving uneven gaps; and the full-width Espresso card, which should be 668 px, stops at **320 px**. Size cards with the grid's columns, not with widths on the cards.

### `auto-fit` versus `auto-fill`
Both make as many columns as fit. They differ only when there are **fewer cards than columns**. Measured at 1000 px with only two of your cards:
- `auto-fit` removes the empty third column and stretches the two cards: (928 - 16) / 2 = **456 px** each.
- `auto-fill` keeps the empty third column, so the cards stay at **298.67 px** and a gap remains on the right.

For a menu that should always look full, use `auto-fit`.

### Equal heights and aligned buttons
Your grid already makes the cards of one row equally tall; 4.2 lined up their buttons with a flex column and `margin-top: auto`. Together, the gallery is complete.

**From Python:** the number of columns is the largest `n` with `n * 224 + (n - 1) * 16 <= width`, which you can compute as `(width + 16) // (224 + 16)`: at 928 that gives 944 // 240 = 3.

**In real life:**
- Screenshot 4 is your gallery before this rule: one column with gaps on a tablet.
- Online shops' product grids, photo galleries and dashboard tiles use this exact rule.
- A gallery with `minmax(300px, 1fr)` and no `min()` overflows phones narrower than 300 px plus padding; `min(300px, 100%)` fixes it.

**Try it.**
1. Delete the `max-width` leftover, apply the rule, and drag the window from 1200 px down to 360 px. Check the column counts against the table.
2. In DevTools, check one card's width at 1000 px (298.67) and at 700 px (326).
3. Predict the number of columns at 900 px before you look. (Inside `main`: 868 px.)
4. Delete five cards and compare `auto-fit` with `auto-fill`. Then restore them.

**Watch out:**
- The minimum is in `rem`: if the root font size changes (your 20 px leftover), every number changes.
- A `max-width` on grid items fights the grid's columns.
- `auto-fill` leaves empty columns when there are few items.
- The gaps are taken off before the columns share the space.

**When not to use it:** when a design needs an exact number of columns at chosen widths (always two on a tablet, say), use explicit columns with media queries (Day 3).

**Where it is used:** product grids, photo walls, team pages, dashboards of tiles, exercise M1.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. How many columns does your gallery show at 1000 px, and why?**
<details><summary>Answer</summary>

Three. Inside `main` is 928 px. Three columns need 3 x 224 + 2 x 16 = 704 px (fits); four need 4 x 224 + 3 x 16 = 944 px (too wide). Measured: 3 columns.
</details>

**Q2. How wide is each card at 700 px?**
<details><summary>Answer</summary>

Two columns fit in 668 px. (668 - 16) / 2 = 326 px each (measured).
</details>

**Q3. What does `min(14rem, 100%)` protect against?**
<details><summary>Answer</summary>

A container narrower than 224 px. Without `min()`, a 224 px column cannot fit and the gallery overflows sideways; with it, the minimum becomes the container's own width.
</details>

**Q4. `auto-fit` versus `auto-fill`, with your numbers?**
<details><summary>Answer</summary>

With two cards at 1000 px, `auto-fit` removes the empty column and stretches them to 456 px each; `auto-fill` keeps it, so they stay at 298.67 px (both measured).
</details>

**Q5. Why did your full-width Espresso card stop at 320 px?**
<details><summary>Answer</summary>

A `max-width: 20rem` on the cards limited every card to 320 px, whatever the column or span gave it (measured at 700 px: 320 px instead of 668). Remove widths from grid items and let the columns size them.
</details>

## 4.5 Choosing: Flexbox or Grid (Decision Card 1)

**The problem:** You have now built rows with Flexbox and rows and columns with Grid. Most layouts could be built with either, and the wrong choice costs extra code or breaks when the content changes. You need a quick rule you can apply in seconds and defend.

**What you will be able to do:** choose the right tool for any part of a page, explain why, and combine both in one page.

### The deciding question
Ask: **must things line up in one direction, or in two?**
- **One direction** (items in a row that share the space by their content): **Flexbox**. Flexbox starts from the items: each takes its content's size, and Flexbox shares what is left.
- **Two directions** (rows and columns that must line up, or a structure you decide before the content arrives): **Grid**. Grid starts from the layout: you define the columns, and the items are placed into them.

**Rule of thumb:** one direction, Flexbox; rows **and** columns, Grid; and nest them: **Grid for the page, Flexbox inside each part.** The full card is in `DECISION_PLAYBOOK.md` (Card 1).

| Part of **your** pages | Tool | Why |
|---|---|---|
| the header (logo and nav) | Flexbox | one row; the logo and the nav each take their content's size (4.1) |
| the nav links | Flexbox | one row of links, spaced by `gap` (4.1) |
| the drink cards | Grid | rows and columns; the number of columns follows the width (4.4) |
| the inside of each card | Flexbox | one column, the button pushed to the bottom (4.2) |
| the recipe page | Grid | a fixed photo column and a flexible text column (4.3) |
| the sign-in form | Grid | labels and fields line up in two columns (4.3) |
| Dev's staff board | Grid | top bar, sidebar and content line up (Session 5) |

```text
   your home page, as a map:
   header ............. Flexbox   [logo]                [Home Menu Recipe Login]
   main
     .cards ........... Grid      [card][card][card]
                                  [card][card][card]
       each .card ..... Flexbox   title / text / price / [Order] pushed down
```

### Wrong choices, and what goes wrong
| Wrong choice | What goes wrong | Use instead |
|---|---|---|
| wrapping Flexbox for the cards | each line is laid out on its own, so an incomplete last row stretches and the columns do not line up (measured with five cards in a 700 px row: the two last-row cards 342 px wide against 222.7 px in the full row) | Grid |
| Grid with fixed columns for the nav links | a longer link (or a translated one) no longer fits its column | Flexbox |
| fixed widths on items to fake columns | breaks at other screen sizes | Grid |
| absolute positioning for layout | items stop making room for each other | Flexbox or Grid |

**From Python:** choosing between them is like choosing between a list and a two-dimensional table: a list when items only need an order, a table when every item needs a row and a column.

**In real life:**
- Your own home page now uses both: Grid for the gallery, Flexbox for the header and inside each card.
- Admin consoles are usually a Grid shell with Flexbox inside every toolbar, card and form row.
- An interviewer asks "Flexbox or Grid for this card list?" and wants the reason ("rows and columns must line up, so Grid"), not just the name.

**Try it (the mix-and-match drill, part 1):** build your header **twice**, once with Flexbox and once with Grid, and your gallery **twice**, with `flex-wrap` and with Grid `auto-fit`. For each pair, resize from 360 to 1200 px and write down what breaks. Write a decision record for each (the format is in `STACK_ATLAS.md`, section 6).

**Watch out:** do not use Grid for one row of links, or fake columns with wrapping Flexbox; ask the deciding question every time.

**When not to use it:** neither tool is for text flowing inside a paragraph (normal inline layout) or for overlays that sit on top of other content (positioning, Session 5).

**Where it is used:** every layout decision from now on, in plain CSS, in Tailwind (the `flex` and `grid` classes, Day 5), and in every component library.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Flexbox or Grid for a nav bar, a dashboard, and the inside of a card?**
<details><summary>Answer</summary>

Nav bar: Flexbox (one row that shares space). Dashboard: Grid (rows and columns must line up). Inside a card: Flexbox (one column, button pushed to the bottom). The general rule: Grid for the page, Flexbox inside each part.
</details>

**Q2. Why is wrapping Flexbox a poor choice for your drink cards?**
<details><summary>Answer</summary>

Each line of a flex container is laid out on its own, so the cards of an incomplete last line grow to fill it and the columns do not line up across lines (measured: last-row cards 342 px wide against 222.7 px in the full rows). Grid keeps every card in the same columns.
</details>

**Q3. What does "Flexbox starts from the items, Grid starts from the layout" mean?**
<details><summary>Answer</summary>

Flexbox sizes items from their content and shares the leftover space along one line: the items decide. Grid defines the columns (and rows) first and places items into them: the container decides. Choose by which of the two should be in charge.
</details>

**Q4. Name every Flexbox and every Grid on your home page.**
<details><summary>Answer</summary>

Flexbox: the header (logo and nav), the nav's `ul` (the links), and each card (a column with the button at the bottom). Grid: the `.cards` gallery.
</details>

## Build (25 min): your header, gallery, recipe page and sign-in form
1. Tidy your `style.css` ("Before you start").
2. The header: `display: flex`, `align-items: center`, `justify-content: space-between`, `gap`, `flex-wrap: wrap`, and the nav's `ul` as a flex row (4.1).
3. The gallery with `auto-fit` and your `14rem` minimum, Espresso spanning the full width (4.4).
4. The cards as flex columns, with the Order buttons at the bottom and at their own width (4.2).
5. The recipe page: photo beside text (4.3).
6. The sign-in form: centred, labels and fields in two columns, the button across both (4.2 and 4.3).
7. Check all four pages at 360, 700, 1000 and 1200 px: nothing scrolls sideways.

## Break it (5 min)
Remove `flex-wrap: wrap` from the header and narrow to 360 px. Then change the sign-in form's second column back to plain `1fr` at 360 px. Then add `max-width: 20rem` back to the cards at 700 px. Explain each failure with its number.

## Explain back (5 min)
(1) The main axis versus the cross axis, on your header. (2) Why the "will not shrink" rule exists, and its two cures. (3) The number of columns in your gallery at 1000 px, with the calculation. (4) What `fr` shares, with the recipe page's numbers.

**What we know now:** Flexbox lines items up in one direction, Grid in rows and columns; your header, gallery, recipe page and sign-in form now work at every width, and you can calculate every size they take. Screenshots 3 and 4 are fixed.

**Next question:** two screenshots remain, both about Dev's staff board: his order list will not scroll, and the sign-in popup hides behind the page. What decides what scrolls, and what sits on top?

---

# Part 5 - Session 5 (Fri 18 Dec): what scrolls, and what sits on top

**Where we are:** layouts work. Dev's order list does not scroll (screenshot 5), and Meera's sign-in popup sits behind the page (screenshot 6). The last session also previews the newest CSS tools.

**Recall (5 min):** recall-bank questions 11 and 12, plus: "When Flexbox, when Grid?"

**Predict (5 min):** a list has `overflow: auto` and sits inside a grid row written `1fr`, inside a shell that is `100dvh` tall. Thirty orders do not fit. Does the list scroll, or the whole page?

## 5.1 Overflow, scroll containers and the height chain

**The problem:** Dev's order list will not scroll, so late orders vanish below the screen (screenshot 5), and the whole page scrolls instead, taking the top bar with it. Elsewhere, a scrollbar that appears and disappears makes a list jump sideways, and scrolling a popup to its end starts scrolling the page behind it. Which box scrolls, and when, is decided by a few properties and one chain of heights that most developers never learn.

**What you will be able to do:** choose the right `overflow` value; build a layout where exactly one region scrolls; find the broken link in a height chain in seconds; and control the details of scrolling (stable scrollbars, scroll chaining, smooth scrolling).

### What `overflow` does
`overflow` decides what happens when content is bigger than its box. It can be set per axis with `overflow-x` and `overflow-y`.

| Value | What happens | A scroll container? |
|---|---|---|
| `visible` (default) | content spills out of the box | no |
| `hidden` | content is cut off; it can still be scrolled by code or by focusing something inside | yes |
| `clip` | content is cut off and **cannot be scrolled at all** | no |
| `auto` | a scrollbar appears only when needed | yes |
| `scroll` | a scrollbar is always shown | yes |

Measured: setting `scrollTop` to 100 on a 50 px tall box with 300 px of content moved it to 100 with `hidden`, and left it at 0 with `clip`. Use `clip` when content must be cut and never scrolled (for example, the corner ribbon of exercise C1); `hidden` can still jump when a link or field inside it receives focus.

**One axis forces the other.** A box cannot scroll on one axis and stay `visible` on the other: setting `overflow-x: auto` turns `overflow-y` into `auto` as well (measured in exercise C1, where it gave a tab row a 1 px vertical scrollbar).

### A region scrolls only if its height is limited
An element with `overflow: auto` scrolls only when its content is taller than the element. If nothing limits the element's height, it simply grows with its content, and the next box up (eventually the page) scrolls instead. The limit must be passed down **every link of a chain**, from the window to the scrolling list:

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

`1fr` really means `minmax(auto, 1fr)`, so the row refuses to be shorter than all thirty orders, nothing is limited, and the **page** scrolls. Two spellings of the same cure, each enough alone (measured on exercise H1): write the track as `minmax(0, 1fr)`, or keep `1fr` and give the item `min-height: 0`. Columns have the same hidden minimum: plain `1fr` columns made the page scroll sideways at 360 and 600 px with long names that could not wrap (measured). In a chain of **flex** items there is no track to rewrite, so each flex item between the limit and the scroller needs `min-height: 0`.

```css
.shell  { display: grid; height: 100vh; height: 100dvh;
          grid-template-columns: 220px minmax(0, 1fr); grid-template-rows: auto minmax(0, 1fr); }
.board  { display: flex; flex-direction: column; }
.orders { flex: 1; overflow-y: auto; }
```

The specification's author has explained that the content-based minimum is deliberate: it protects content from being crushed. You must say so when you *do* want a region to shrink and scroll.

**Finding the broken link.** In DevTools, select the list and click up through its ancestors one by one. The first ancestor that is as tall as **all** its content (much taller than the window) is the broken link; give it `min-height: 0`, or its track `minmax(0, 1fr)`.

### Scrolling details worth knowing
| Property | What it does | Use |
|---|---|---|
| `scrollbar-gutter: stable` | always reserves the scrollbar's space | stops content jumping sideways when a scrollbar appears (measured: a 200 px box had 185 px of space for content with it, 200 px without) |
| `overscroll-behavior: contain` | stops scrolling from passing to the page when the box reaches its end | popups, drawers and chat panels: scrolling a drawer to its end no longer scrolls the page behind |
| `scroll-behavior: smooth` | in-page links scroll smoothly instead of jumping | the hero's link to the opening hours; wrap it in a reduced-motion query (5.3) |
| `scroll-padding-top` | leaves space above an in-page target | a target is not hidden under a sticky header |

```css
.orders  { overflow-y: auto; scrollbar-gutter: stable; overscroll-behavior: contain; }
html     { scroll-padding-top: 4rem; }   /* the sticky header is about 4rem tall */
@media (prefers-reduced-motion: no-preference) { html { scroll-behavior: smooth; } }
```

**From Python:** the height chain is like passing a limit down a call stack: if one function in the middle ignores the argument and uses a default (`auto`, as tall as the content), every call below it runs without a limit.

**In real life:**
- Screenshot 5: Dev's list did not scroll because a `1fr` row grew with its content; `minmax(0, 1fr)` fixed it.
- The chat components of Nuxt UI (user interface), an open-source Vue library, set `min-h-0` on the container around their scrolling messages, and public bug reports describe lists with `overflow: auto` that would not scroll because an ancestor never reset its minimum.
- A product's filter panel scrolled the whole page once it reached its end; `overscroll-behavior: contain` kept the scroll inside the panel.
- A table whose rows loaded slowly jumped sideways each time its scrollbar appeared; `scrollbar-gutter: stable` reserved the space from the start.

**Try it.**
1. Exercise H1 holds the height-chain bug. In DevTools click up from the list through each ancestor; the one as tall as all its content is the broken link. Fix it both ways.
2. Give a short list `scrollbar-gutter: stable` and compare its content width with and without it.
3. Put a scrolling panel inside a long page, scroll the panel to its end and keep scrolling; then add `overscroll-behavior: contain`.
4. Give the opening-hours link smooth scrolling inside a reduced-motion query, and set `scroll-padding-top` so the sticky header does not cover the heading.

**Watch out:**
- `overflow: hidden` on the list "fixes" the look by cutting orders off silently.
- A region scrolls only if its height is limited; `1fr` and flex items carry a hidden content minimum.
- `overflow-x: auto` makes `overflow-y` auto too.
- `hidden` can still be scrolled by focus; `clip` cannot.

**When not to use it:** do not make several nested regions scroll on a phone (users get trapped in them); on small screens let the page scroll, and keep inner scrolling for wide screens.

**Where it is used:** chat windows, dashboards with a fixed top bar, mail clients, sidebars, drawers (exercise C1's drawer body), data tables.

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Why does a flex child refuse to scroll until `min-height: 0`?**
<details><summary>Answer</summary>

A flex item's automatic minimum height is its content's height, so it never becomes shorter than its content and never needs to scroll. `min-height: 0` removes that minimum, and every flex item between the element with the height limit and the scroller needs it.
</details>

**Q2. Why write `minmax(0, 1fr)` instead of `1fr`?**
<details><summary>Answer</summary>

`1fr` means `minmax(auto, 1fr)`: at least as big as the content. A row written that way grows to hold every order, so the page scrolls instead of the list. `minmax(0, 1fr)` lets the row shrink, so the height limit reaches the scroller (measured on the H1 board).
</details>

**Q3. `overflow: hidden` versus `overflow: clip`?**
<details><summary>Answer</summary>

Both cut off the content. `hidden` still makes a scroll container, so code or focus can scroll it (measured: setting `scrollTop` to 100 moved it); `clip` cannot be scrolled at all (it stayed at 0). Use `clip` when content must never move.
</details>

**Q4. How do you find the broken link in a height chain?**
<details><summary>Answer</summary>

Select the list in DevTools and click up through its ancestors: the first one as tall as all its content, instead of limited by the window, is the link that refuses to shrink. Give it `min-height: 0` (or its grid track `minmax(0, 1fr)`).
</details>

**Q5. What does `overscroll-behavior: contain` fix?**
<details><summary>Answer</summary>

Scroll chaining: when a scrolling panel reaches its end, further scrolling normally passes to the page behind it. `contain` keeps the scroll inside the panel, which is what popups, drawers and chat panels need.
</details>

**Q6. Why does a list jump sideways when its scrollbar appears, and how do you stop it?**
<details><summary>Answer</summary>

A classic scrollbar takes space from the content, so the content gets narrower the moment the list starts to overflow. `scrollbar-gutter: stable` reserves that space from the start (measured: 185 px of content width instead of 200, with or without overflow).
</details>

## 5.2 Positioning and stacking

**The problem:** Meera's sign-in popup appears behind the page, even with `z-index: 9999` (screenshot 6). The "New" badge should sit in a card's corner, but it flies to the corner of the page. The sticky header stops sticking for no visible reason. Positioning takes boxes out of the normal layout and puts them exactly where you want them, and stacking decides what can be drawn on top of what. Both follow strict rules that are invisible until you know them.

**What you will be able to do:** choose the right `position` value; predict exactly what an absolutely positioned box is placed against; make sticky elements stick; and fix any "`z-index` does nothing" bug by finding the stacking context.

### The five values of `position`
| `position` | In the normal flow? | Placed against | Measured |
|---|---|---|---|
| `static` (default) | yes | not placed: offsets are ignored | |
| `relative` | yes: its original space is kept | its own normal position | moved 20 px down with `top: 20px`; the next box stayed where it was |
| `absolute` | **no**: neighbours close the gap | the nearest **positioned** ancestor (any value except `static`); if there is none, the page | inside a positioned parent at (50, 100), it sat at (50, 100); with no positioned ancestor, at (0, 0) |
| `fixed` | **no** | the window (unless an ancestor has a `transform`: below) | |
| `sticky` | yes | scrolls normally until it reaches its offset, then sticks inside its parent | with `top: 0` it stayed at 0 after a 500 px scroll |

The **offsets** `top`, `right`, `bottom` and `left` move a positioned box; `inset` is the shorthand for all four (`inset: 0` fills the box it is placed against). The box an element is placed against is its **containing block**.

### The badge pattern: `relative` parent, `absolute` child
To place a badge in a card's corner, make the card the containing block with `position: relative` (which moves nothing by itself), then position the badge absolutely. Offsets count from **inside** the card's border: measured, a badge placed 0.5 rem from the top and the right sat 8 px inside the card's 1 px border, 9 px from its outer edge.

```css
.card  { position: relative; }                             /* the containing block for the badge */
.badge { position: absolute; top: 0.5rem; right: 0.5rem; } /* the card's corner, not the page's */
```

Without the `relative` card, the badge looks for the nearest positioned ancestor, finds none, and sits in the corner of the page.

### Overlays: `fixed` and `inset: 0`
A backdrop that covers the whole window is a fixed box with `inset: 0`; the dialog sits on top of it (exercise C1's drawer):

```css
.backdrop { position: fixed; inset: 0; background: rgb(0 0 0 / 0.4); }
```

**The trap: a `fixed` element that is not fixed.** An ancestor with a `transform` (or a `filter`) becomes the containing block for its `position: fixed` children, so they scroll with it instead of staying on the screen. Measured: after scrolling 300 px, a fixed element inside a card with `transform: scale(1)` sat at 100 px and moved with the card; without the transform it stayed at 0. The cure: make overlays direct children of `body`.

### Sticky, and why it stops sticking
`position: sticky` is relative until the element reaches its offset while scrolling, then it sticks, but only inside its parent. Two silent failures (both measured):
1. **No offset, no sticking.** Without `top` (or another offset), a sticky element scrolled away like a normal one.
2. **An ancestor with `overflow` set.** Inside a parent with `overflow: hidden`, a sticky header scrolled away with the page, because it sticks inside its nearest scrolling ancestor, and that ancestor was not the one scrolling.

A third, by design: a sticky element never leaves its parent, so a sticky heading inside a short section stops sticking when the section ends.

```css
.site-header { position: sticky; top: 0; background: var(--cream); z-index: 10; }   /* needs top, and a background */
```

### Stacking: what is drawn on top
Normally later elements are drawn over earlier ones, and positioned elements over non-positioned ones. `z-index` changes the order, but **only within a stacking context**: a group of elements that is layered as one unit. A stacking context is created by, among others:
- a positioned element with a `z-index`;
- `opacity` below 1;
- `transform`, `filter` or `backdrop-filter`;
- `isolation: isolate` (created on purpose, with no other effect).

A child can never rank above the siblings of its own context, whatever its number.

```text
   page
   +-- sticky header   z-index: 10                      (in front of the card)
   +-- menu card       transform: scale(1)  -> NEW stacking context
        +-- sign-in popup  z-index: 9999   (ranks only inside the card)
```

**A `z-index` scale for real projects.** Random numbers (9999, 99999) are a sign of a stacking problem nobody understood. Keep a small named scale and use it everywhere:

```css
:root { --z-sticky: 10; --z-dropdown: 20; --z-overlay: 30; --z-dialog: 40; --z-toast: 50; }
.site-header { z-index: var(--z-sticky); }
.backdrop    { z-index: var(--z-overlay); }
```

**From Python:** stacking contexts are like nested scopes: a variable set inside a function cannot shadow a name in an unrelated module, however you name it. A `z-index` inside a context cannot outrank the context's own siblings.

**In real life:**
- Screenshot 6: the popup lived inside a card with `transform: scale(1)` for a hover effect; its `z-index: 9999` ranked only inside the card, which as a whole sat below the header's 10. Raising the number does nothing; move the popup to be a child of `body`, or remove the transform.
- A "New" badge appeared in the corner of the page instead of the card until the card got `position: relative`.
- A sticky table header stopped working after someone added `overflow: hidden` to its wrapper to hide a shadow.
- Component libraries render dialogs, dropdowns and toasts at the end of `body` (a "portal"), precisely to escape their parents' stacking contexts and transforms.

**Try it.**
1. Add the sticky header rule and scroll (measured: its top stays at 0). Remove `top: 0` and scroll again.
2. Add a "New" badge to a card (the HTML below) with the two positioning rules; then remove `position: relative` from the card and watch the badge jump to the page's corner.
3. Wrap the header in a box with `overflow: hidden` and watch it stop sticking.
4. Put a popup with `z-index: 9999` inside a card with `transform: scale(1)` and find why it is hidden; fix it by moving the popup to the end of `body`.

```html
<span class="badge">New</span>
```

**Watch out:**
- An absolute box is placed against its nearest positioned ancestor, or the page.
- If `z-index` seems to do nothing, stop raising it and look for `transform`, `opacity` or `filter` on an ancestor.
- `position: fixed` inside a transformed ancestor scrolls with it.
- Sticky needs an offset, and an `overflow` setting on an ancestor breaks it.

**When not to use it:** do not position ordinary content absolutely to build a layout (its neighbours stop making room for it); use Flexbox or Grid, and keep positioning for badges, overlays, sticky bars and popups.

**Where it is used:** sticky headers and table headers, badges, dropdowns, tooltips, dialogs, drawers and toasts (AgentDesk's `Drawer` is a fixed panel over a fixed backdrop).

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Why does `z-index: 9999` sometimes do nothing?**
<details><summary>Answer</summary>

`z-index` only ranks elements inside the same stacking context. If an ancestor creates a context (with `transform`, `opacity` below 1, `filter`, or `position` with a `z-index`), the element can never rise above that ancestor's siblings, whatever its number.
</details>

**Q2. What creates a stacking context?**
<details><summary>Answer</summary>

A positioned element with a `z-index`; `opacity` below 1; `transform`; `filter`; `backdrop-filter`; `isolation: isolate`; and a few others. The rule of thumb: when a `z-index` seems ignored, look up the ancestors for these properties.
</details>

**Q3. What is an absolutely positioned box placed against?**
<details><summary>Answer</summary>

Its nearest ancestor whose `position` is not `static`; if there is none, the page (measured: inside a positioned parent it sat at the parent's corner; without one, at (0, 0)). That is why a card gets `position: relative` before its badge is positioned.
</details>

**Q4. A `position: fixed` element scrolls away with its card. Why?**
<details><summary>Answer</summary>

An ancestor with a `transform` (or a `filter`) becomes the containing block for its fixed children, so they are placed against that ancestor and scroll with it (measured: after scrolling 300 px, a fixed element inside a transformed card sat at 100 px, while one without the transform stayed at 0). Move the overlay to be a direct child of `body`.
</details>

**Q5. A sticky header does not stick. Name two causes.**
<details><summary>Answer</summary>

It has no offset such as `top: 0` (measured: without one it scrolled away), or an ancestor has `overflow` set, so it sticks inside a box that is not the one scrolling (measured: inside `overflow: hidden` it scrolled away). It also never leaves its own parent.
</details>

**Q6. `position: relative` versus `absolute`?**
<details><summary>Answer</summary>

A relative box stays in the flow (its space is kept) and moves relative to its normal place (measured: moved 20 px, the next box did not move); it also becomes the containing block for absolute children. An absolute box leaves the flow (neighbours close the gap) and is placed against its nearest positioned ancestor.
</details>

## 5.3 Transitions, transforms and keyframe animations

**The problem:** A click that gives no feedback feels dead: did the order go through? A card that jumps instead of lifting feels cheap. And an animation that stutters on Priya's old phone, or makes a customer with a vestibular disorder dizzy, makes the whole site feel broken. Motion must give feedback, stay smooth, and stop for people who ask.

**What you will be able to do:** animate a change of state with a transition; move, scale and rotate elements without disturbing the layout; build keyframe animations such as a spinner or a skeleton pulse; keep motion smooth; and switch it off for people who prefer reduced motion.

### Transitions: animating a change
A **transition** animates a property from its old value to its new one when the value changes (on hover, on focus, when a class is added). It has four parts:

| Part | Example | Meaning |
|---|---|---|
| property | `background-color` | which property to animate (avoid `all`) |
| duration | `150ms` | how long |
| timing function | `ease-out` | the speed curve |
| delay | `0ms` | how long to wait before starting |

```css
.btn { transition: background-color 150ms ease-out, transform 100ms ease-out; }   /* two properties, each with its own timing */
.btn:hover  { background-color: #4f2d12; }
.btn:active { transform: translateY(1px); }
```

**What can be transitioned:** properties whose values can be blended in between (colours, lengths, numbers, `transform`, `opacity`, shadows). Properties with on/off values, such as `display` or `visibility`, jump rather than glide.

**Timing functions** shape the speed:
- `ease` (the default): starts quickly, ends slowly.
- `ease-out`: fast then slow; the most natural for things entering or responding to a click.
- `ease-in`: slow then fast; for things leaving.
- `ease-in-out`: slow at both ends; for things moving from one place to another.
- `linear`: constant speed; for spinners and progress.
- `steps(4)`: jumps in four steps; for frame-by-frame effects.

**Duration, as a common guideline:** about 100 to 200 ms for feedback on a click or hover, 200 to 300 ms for things that appear or move. Longer feels slow in an interface that people use all day.

### Transforms: moving without disturbing the layout
`transform` moves, scales, rotates or skews an element **after** layout, so its neighbours do not move. Measured: a box with `transform: translateY(20px)` moved down 20 px, and the box after it stayed exactly where it was (with relative positioning and a top offset the neighbour also stays, but a margin would have pushed it).

| Function | Example | Effect |
|---|---|---|
| `translate(x, y)` | `translateY(-4px)` | move |
| `scale(n)` | `scale(0.97)` | shrink or grow (1 is normal) |
| `rotate(angle)` | `rotate(45deg)` | turn (exercise C1's ribbon) |
| `skew(angle)` | `skewX(-8deg)` | slant; rarely used |

Several functions in one `transform` apply from right to left, so their order matters. `transform-origin` sets the point the element scales or rotates around (the centre by default). The separate properties `translate`, `scale` and `rotate` can also be set on their own, which lets a hover change one without overwriting the others.

```css
.card { transition: transform 200ms ease-out, box-shadow 200ms ease-out; }
.card:hover { transform: translateY(-4px); box-shadow: 0 8px 24px rgb(0 0 0 / 0.15); }   /* lifts, without moving the next card */
.ribbon { transform: rotate(45deg); transform-origin: center; }
```

### Keyframe animations: motion that runs by itself
A **keyframe animation** runs a sequence of steps you name with `@keyframes`, without waiting for a change of state: a spinner, a pulse, an entrance.

```css
@keyframes fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to   { opacity: 1; transform: none; }
}
@keyframes pulse { 50% { opacity: 0.4; } }
@keyframes spin  { to { transform: rotate(360deg); } }

.card     { animation: fade-in 300ms ease-out both; }      /* runs once on load */
.skeleton { animation: pulse 1.5s ease-in-out infinite; }  /* repeats forever */
.spinner  { animation: spin 0.8s linear infinite; }
```

The `animation` shorthand takes: the name, the duration, the timing function, a delay, the **iteration count** (`infinite` repeats forever), the **direction** (`alternate` plays forwards then backwards), the **fill mode**, and the play state.

**The fill mode decides what happens before and after the animation.** By default an element snaps back to its own styles when the animation ends. Measured: an element that faded from opacity 0 to 1 ended at opacity 1 with `forwards`, and snapped back to 0 without it. `both` applies the first frame during a delay and keeps the last frame afterwards.

### Keep it smooth
Browsers can change `transform` and `opacity` without recalculating the layout of the page. Animating `width`, `height`, `top`, `left` or `margin` forces the layout to be recalculated on every frame, which stutters on slow devices. So: move with `translate`, grow with `scale`, appear with `opacity`. `will-change: transform` can prepare an element for animation, but it costs memory; use it only on elements that animate often, never on everything.

### Reduced motion
Some people get dizzy, distracted or sick from movement on screen, and set **Reduce motion** in their operating system. The media query `prefers-reduced-motion` reads that setting. Remove decorative motion for them, and keep only what carries meaning, in a gentler form:

```css
@media (prefers-reduced-motion: reduce) {
  .card { animation: none; }
  .skeleton, .spinner { animation: none; }
  .btn, .card { transition: none; }
}
```

Motion must never be the only signal: a status that "pulses" must also change its text or colour.

**From Python:** a keyframe animation is like a generator of frames: you describe the start, the end and the steps, and the browser produces every frame in between at the screen's refresh rate.

**In real life:**
- A card that lifts slightly on hover feels clickable; on Priya's old phone, animating `width` instead would stutter.
- AgentDesk's `Skeleton` pulses with an animation and stops for reduced motion; its buttons use colour transitions.
- A loading spinner that never stops is the classic `infinite` animation; under reduced motion it becomes a static "Loading..." label.
- A site that slid every section in on scroll made a customer with a vestibular disorder feel sick; respecting `prefers-reduced-motion` fixed it for her without changing the design for anyone else.

**Try it.**
1. Add the button press and the card lift with transitions; hover and click.
2. Add the fade-in to the cards, then remove `both` from the animation and add a delay: watch the cards flash before fading.
3. Build the pulse and the spinner from exercise C1.
4. On a Mac, turn on **Reduce motion** in the Accessibility settings (or emulate it in DevTools' Rendering panel) and reload: the motion stops.

**Watch out:**
- `transition: all` animates things you did not mean to, including layout properties.
- Animate `transform` and `opacity`, not `width`, `height`, `top` or `margin`.
- Without a fill mode, an animation snaps back to the element's own styles at the end.
- Motion must never be the only signal, and must stop under reduced motion.

**When not to use it:** do not animate everything: motion is for feedback and for explaining a change, not decoration. Long or bouncy animations make a tool used all day feel slow.

**Where it is used:** press and hover feedback, loading spinners and skeletons, panels and drawers that slide in, toasts; Day 33 goes deeper into motion with libraries.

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

**Q3. Transition versus keyframe animation?**
<details><summary>Answer</summary>

A transition animates a property from its old value to its new one when something changes (hover, focus, a class). A keyframe animation runs a named sequence of steps by itself, once or repeatedly, with no change of state needed: spinners, pulses, entrances.
</details>

**Q4. Why does a transform not move the neighbouring boxes?**
<details><summary>Answer</summary>

A transform is applied after layout, as a change to how the element is drawn; the space it takes in the layout stays where it was (measured: a box moved 20 px with `translateY`, the next box did not move). A margin, by contrast, changes the layout and pushes its neighbours.
</details>

**Q5. What does `animation-fill-mode: forwards` do?**
<details><summary>Answer</summary>

It keeps the last frame's values after the animation ends. Without it, the element snaps back to its own styles (measured: an element fading from 0 to 1 ended at opacity 1 with `forwards`, and back at 0 without it).
</details>

**Q6. Which timing function for a button press, and which for a spinner?**
<details><summary>Answer</summary>

`ease-out` for the press (fast response, gentle finish, which feels natural for feedback), and `linear` for the spinner (a constant speed, so the rotation never seems to hesitate).
</details>

## 5.4 What is new in CSS: layers, `:has()`, container queries, logical properties and nesting (recognise now, use from Day 3)

**The problem:** Old CSS keeps fighting new CSS (the blue button) and the only weapons so far are specificity and `!important`. A card cannot adapt to the width of the box it sits in, only to the window. A parent cannot be styled by what it contains without adding classes by hand. And every stylesheet repeats long selectors. Newer CSS solves each of these cleanly; you will meet all of them in real code, starting with AgentDesk and Tailwind.

**What you will be able to do:** recognise and read cascade layers, `:has()`, container queries, logical properties and nesting; explain what problem each solves; and know which day of this course teaches each in depth.

Google's web.dev Baseline reports list `:has()`, container queries and subgrid as **Widely available since June 2026**. For any feature, check its status on MDN or web.dev before relying on it for your audience.

### Cascade layers: order groups of styles, not selectors
`@layer` puts rules into named **layers**. A later layer beats an earlier one in round 2 of the cascade (2.1), **before specificity is compared**. Old, heavily specific CSS can go into a low layer, and your simple class wins with no fight. Measured: a class rule in a later layer beat a rule with an id in an earlier layer.

```css
@layer legacy, site;                                     /* the order is declared once, at the top */
@layer legacy { #checkout .btn { background: blue; } }   /* the old rule: an id, but in the lower layer */
@layer site   { .order { background: var(--brand); } }   /* your plain class wins */
```

Rules outside any layer beat every layer, which is why tools put their own base styles in layers and leave yours unlayered. Day 4 (4.11) teaches organising a whole stylesheet with layers; Tailwind v4 (Day 5) uses them for its base, components and utilities.

### `:has()`: select a parent by what it contains
`:has()` matches an element if something inside it matches the argument. Measured: a card containing a "Sold out" label got a dashed border, with no extra class.

```css
.card:has(.sold-out) { border: 2px dashed #b3261e; }       /* a card that contains a sold-out label */
form:has(input:invalid) .submit { opacity: 0.6; }           /* dim the button while any field is invalid */
.cards:has(> :nth-child(5)) { grid-template-columns: repeat(5, 1fr); }   /* a different layout for five or more cards */
```

### Container queries: adapt to the box, not the window
A **media query** asks about the window ("is the screen at least 40 rem wide?"). A **container query** asks about the component's container. The same card can then show one layout in a narrow sidebar and another in a wide main area. Measured: card titles grew to 24 px inside a container wider than 40 rem.

```css
.cards { container-type: inline-size; }                    /* this box can be queried by its width */
@container (min-width: 40rem) { .card h3 { font-size: 1.5rem; } }
```

Day 3 (3.2) and Day 5 (Tailwind's container variants) use them in depth.

### Logical properties: start and end instead of left and right
Physical properties (`margin-left`, `padding-top`) assume left-to-right text written in lines from top to bottom. **Logical properties** follow the writing direction instead: `inline` is the direction text runs, `block` the direction lines stack. In Arabic or Hebrew, `margin-inline-start` is on the right automatically. Measured: `margin-inline: auto` centred a box like `margin: 0 auto`.

| Physical | Logical |
|---|---|
| `margin-left`, `margin-right` | `margin-inline-start`, `margin-inline-end` (both: `margin-inline`) |
| `padding-top`, `padding-bottom` | `padding-block-start`, `padding-block-end` (both: `padding-block`) |
| `width`, `height` | `inline-size`, `block-size` |
| `top`, `right`, `bottom`, `left` | `inset-block-start` and so on (all four: `inset`) |

```css
.note { margin-inline: auto; padding-block: 1rem; max-inline-size: 40rem; }
```

### Nesting: rules inside rules
Native CSS now allows a rule to be written **inside** another, the way preprocessors such as Sass always did. `&` stands for the outer selector.

```css
.card {
  border: 1px solid #d9c9b6;

  & h3 { margin-top: 0; }            /* the same as .card h3 */
  &:hover { box-shadow: 0 8px 24px rgb(0 0 0 / 0.15); }   /* the same as .card:hover */
  &.featured { border-color: #6b3f1d; }                   /* the same as .card.featured: no space */
}
```

Nesting saves repetition; deep nesting creates long, highly specific selectors that are hard to override, so keep it to one or two levels. Day 3 (3.2) covers it in depth.

**From Python:** cascade layers are like the order of directories on Python's import path: the first match by position wins, whatever the module looks like. Nesting is like a class body: everything inside belongs to the outer name.

**In real life:**
- With layers, Session 2's blue button ends cleanly: put `old.css` in a low layer and your plain `.order` wins with no fight.
- Component libraries use container queries so a card works in a sidebar and in a main column without knowing where it will be placed.
- Online shops use `:has()` to style a product card differently when it contains a discount label, with no extra class from the server.
- Priya's old phone may not support every new feature, so a missing feature must leave a plain, working page.

**Try it.**
1. Add the span below inside one card, and the `:has()` rule from above.
2. Put the old checkout rule into a `legacy` layer and your `.order` rule into a `site` layer, and watch the button turn brown without the id rule.
3. Rewrite three of your card rules with nesting, keeping one level deep.
4. Replace `margin: 0 auto` on `main` with `margin-inline: auto`.

```html
<span class="sold-out">Sold out</span>
```

**Watch out:**
- Unlayered rules beat every layer.
- Check support for your audience before relying on new features, and make sure the page still works without them.
- A space after `&` changes the meaning, exactly as in 1.2 (`& .x` means "inside", `&.x` means "the same element").
- Deep nesting creates selectors that are hard to override.

**When not to use it:** do not reach for `:has()` when a class added by your own code is simpler and clearer, and do not nest just because you can.

**Where it is used:** component libraries (container queries, `:has()`), design systems and Tailwind v4 (layers), right-to-left sites (logical properties), and almost every modern stylesheet (nesting).

**Interview angle:** check your understanding. Answer each question first, aloud or in writing, then open its answer.

**Q1. Why do cascade layers exist?**
<details><summary>Answer</summary>

To order whole groups of styles (old code, components, utilities) by layer instead of by specificity. A later layer beats an earlier one before specificity is even compared, so old, heavily specific CSS can be placed in a low layer and your simple selectors win without `!important` (measured: a class in a later layer beat an id in an earlier one).
</details>

**Q2. Media query versus container query?**
<details><summary>Answer</summary>

A media query asks about the window ("is the viewport at least 40 rem wide?"); a container query asks about the box the component sits in. A card in a narrow sidebar and the same card in a wide main area can then look different, which a media query cannot express.
</details>

**Q3. What does `:has()` let you do that was impossible before?**
<details><summary>Answer</summary>

Select an element by what it contains: a card that contains a "Sold out" label, a form that contains an invalid field. Before `:has()`, CSS could only select downwards, so the parent needed an extra class added by code.
</details>

**Q4. Why use `margin-inline` instead of `margin-left` and `margin-right`?**
<details><summary>Answer</summary>

Logical properties follow the writing direction, so the same CSS works in left-to-right and right-to-left languages without a second stylesheet. `margin-inline: auto` centres a box in either direction (measured).
</details>

**Q5. In nested CSS, what is the difference between `& .featured` and `&.featured`?**
<details><summary>Answer</summary>

With a space, it means "a featured element inside this one" (a descendant). Without a space, it means "this element when it also has the class featured" (a compound selector), exactly as `.card .featured` and `.card.featured` differ.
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
- **FDA** (U.S. Food and Drug Administration): a United States government agency whose website was one of the real sites surveyed for this week.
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
