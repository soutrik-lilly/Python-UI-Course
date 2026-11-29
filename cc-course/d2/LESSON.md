# Day 2 - Making a page look right on every screen

## The story we will follow

**Characters:** Priya (the owner of the coffee shop Corner Cup), Meera (a customer), Dev (a barista who runs the staff order board), Rahul (a regular who uses a keyboard and a screen reader), and you (the engineer who builds Corner Cup's website).

Yesterday you found why Meera's phone warned about a certificate, and Corner Cup's pages now open for everyone. But they are plain. Day 1 gave you headings, forms and tables with no styling at all.

It is Sunday, 8:30. Priya forwards six screenshots from her old phone, plus a message from Dev: *"The site looks wrong on my phone. Please fix it today."* On your laptop everything looks fine. Here is what she sent:

| # | What Priya sees | Explained in |
|---|---|---|
| 1 | The Order button is blue. The brand colour is brown | Part 1 |
| 2 | The menu cards stick out past the right edge, so the page scrolls sideways | Part 2 |
| 3 | The header links wrap onto three messy lines | Part 3 |
| 4 | On her tablet the menu is one long column with huge empty gaps | Part 4 |
| 5 | Dev's order list will not scroll, so late orders vanish off the screen | Part 5 |
| 6 | The sign-in popup appears behind the page | Part 6 |

Our mystery for the day: **why does the same page look right on your laptop and wrong on Priya's phone?** We will solve it one screenshot at a time.

## What problem are we solving?

**HTML (HyperText Markup Language)** says *what* is on a page: headings, lists, forms. **CSS (Cascading Style Sheets)** says *how it looks and how it is laid out*. Layout is the skill that makes a page look professional. Flexbox and Grid, two layout tools, between them solve almost every layout you will meet, on websites and in desktop apps alike.

By the end of today you will be able to:

1. **Predict which CSS rule wins** when two rules disagree.
2. **Build any layout with Flexbox or Grid, and say why** you chose that tool.
3. **Make one region of a page scroll correctly,** without the whole page scrolling.

**What you need:** the Day 2 starter folder `d2/start`. It is your Day 1 project (the four pages in `d1/assignments`), tidied so the pages agree with each other: `index.html`, a `pages` folder with `menu.html`, `recipe.html` and `login.html`, a leftover `old.css`, and an empty `style.css` (yours). One file has to be copied by you: copy `lemon-pasta.jpg` from `d1/assignments/images` into a new folder `d2/start/images`. You also need a text editor, and Chrome or Edge with **DevTools (the developer tools built into the browser)**, which you open with Cmd+Option+I. Double-click `index.html` to open it, then click through the four pages. You install nothing.

> **About time.** The syllabus gives Flexbox and Grid nine minutes each. That is not enough for what they contain, so Parts 3 and 4 will take longer than their share. Part 0 (the foundations) is new and is not in the syllabus's 113 minutes: it comes out of the day's 52 minutes of slack. The lab is where the practice happens.

## The whole day in one picture

Priya's phone and your laptop show the *same* page, but they give it very different amounts of room:

```
  YOUR LAPTOP                                PRIYA'S OLD PHONE
  1440 px wide, 900 px tall                  360 px wide, about 560 px of it visible
  +--------------------------------+         +-----------+
  |  plenty of room: any layout    |         | no room:  |
  |  "works by luck"               |         | sizes that|
  |                                |         | assumed a |
  +--------------------------------+         | laptop    |
                                             | break     |
                                             +-----------+
```

*Key: `px` means a pixel, one dot on the screen. A phone's width in px here is the space the page may use, not the phone's real pixel count.*

Good CSS does not say "be 340 pixels wide". It describes *how to share out whatever space there is*. Each tool answers one question:

| Question | The tool | Part |
|---|---|---|
| What is a page made of, and how does CSS reach it? | HTML elements, attributes, selectors and rules | 0 |
| Which rule wins when two disagree? | the cascade and specificity | 1 |
| How big is a box, really? | the box model and units | 2 |
| How do I line things up in one direction? | Flexbox | 3 |
| How do I lay out rows *and* columns? | Grid | 4 |
| Which one do I pick, and what scrolls? | the decision rule, overflow and the height chain | 5 |
| What sits on top of what? | positioning and stacking | 6 |

| Part | The story | About |
|---|---|---|
| 0 | What a page is made of (HTML and CSS from the ground up) | about 45 min (new) |
| 1 | The Order button that stays blue | 22 min |
| 2 | The menu cards that stick out | 31 min |
| 3 | The header that wraps | 9 min budget (will run longer) |
| 4 | The menu with the gaps | 9 min budget (will run longer) |
| 5 | The order list that will not scroll | 28 min |
| 6 | The popup behind the page | 14 min |

Then a hands-on lab (2 hours), a self-test, and the exercises in `EXERCISES.md`.

---

# Part 0 - Before the fixes: what a page is made of

**Where we are:** Dev is reading over your shoulder. He has run the kitchen's order board for years but has never opened a stylesheet. "You keep saying selector, rule, class," he says. "Show me what the page is made of first."

He is right to ask. Day 1 gave you the page's structure and meaning, but it did not cover `span`, `class`, or how a box takes part in layout. So before we fix a single screenshot, we build the picture from the ground up: what HTML is, what CSS is, and how the two connect. Open `start/index.html` in your browser now and click through the four pages in the menu. It is Corner Cup's whole site, with no CSS of your own.

## 0.1 HTML in ten minutes: elements, attributes, the tree, div and span

**HTML** is text made of **elements**. An element is an opening tag, some content, and a closing tag. Some elements are *empty*: they have no content and no closing tag.

```
      opening tag            content        closing tag
   <a href="pages/menu.html">   Our menu    </a>
      |
      +-- an attribute:  name = "value"

   an empty element has no content and no closing tag:
   <img src="cup.jpg" alt="A white cup of coffee">
```

An **attribute** gives an element extra information. It is written inside the opening tag as `name="value"`. These are the ones you will meet most:

| Attribute | Used on | What it says |
|---|---|---|
| `href` | `a` | where the link goes |
| `src` and `alt` | `img` | the picture file, and its text description |
| `type` | `button`, `input` | what kind of control it is |
| `class` | any element | a group name that CSS can pick (below) |
| `id` | any element | a unique name for this one element (below) |
| `lang` | `html` | the language of the page |
| `aria-label`, `data-*` | any element | an accessible name (Day 1); custom data |

Elements sit inside other elements. This is called **nesting**. Close tags in the reverse order you opened them: `<p>Hello <strong>there</strong></p>` is right, and `<p>Hello <strong>there</p></strong>` is wrong.

The result is a tree, and it has its own words. An element directly inside another is its **child**, and the outer one is its **parent**. Two children of the same parent are **siblings**. Anything inside an element, at any depth, is its **descendant**. Here is the tree of the page you just opened:

```
   html   (this is index.html; the other three pages have the same header and footer)
   +-- head ........ title, meta, link (old.css), link (style.css)
   +-- body
        +-- header.site-header
        |     +-- a.logo
        |     +-- nav ... ul ... li x4 ... a
        |     +-- button.btn.order
        +-- main
        |     +-- section.hero ........... h1, p (with a link), button
        |     +-- section#specials ....... h2, div.cards ... article.card x6
        |     +-- section#checkout ....... h2, p, button
        |     +-- section#hours .......... h2, p x3
        |     +-- article#espresso ....... h2, h3, ul, ol, p
        |     +-- section#visit .......... h2, p x3
        +-- footer ... p
```

*Key: `.logo` means "has the class logo", and `#hours` means "has the id hours". CSS uses the same dot and hash.*

The browser reads your HTML and builds this tree in memory. The tree is called the **DOM (Document Object Model)**. CSS rules attach to elements of this tree, and the DevTools **Elements** tab shows it to you.

**div and span.** Sometimes no element has the right meaning. HTML gives you two blank ones. `<div>` is a generic **block** box, and `<span>` is a generic **inline** piece of text. They mean nothing, and they exist so CSS has something to grab.

Use a meaningful element first (`header`, `nav`, `main`, `section`, `article`, `footer`, `button`, from Day 1). Reach for a `div` or `span` only when none fits. In the page, `<span class="price">3.00</span>` wraps just the price inside a sentence, so CSS can style it without touching the words around it.

**Block and inline.** Every element starts with a default way of taking part in layout. This table was measured in Chrome:

| | **block** | **inline** | **inline-block** |
|---|---|---|---|
| starts on a new line? | yes | no, it flows in a line of text | no |
| width | the full width of its parent | only as wide as its content | as you set it |
| accepts `width` and `height`? | yes | **no** (a `span` given 300 px by 80 px stayed only as big as its text) | yes (it became 300 by 80) |
| examples | `div`, `p`, `h1`, `section`, `article`, `header`, `nav`, `main`, `footer` | `a`, `span` | `button` |

(`li` is a variant called `list-item`: a block that also draws a bullet.)

```
   block elements stack:                  inline elements flow like words:
   +----------------------------+         Some text with a link, a span and
   | <p> paragraph              |         bold words that wrap onto the next
   +----------------------------+         line like ordinary text.
   +----------------------------+
   | <div> box                  |
   +----------------------------+
```

**class and id.** These two attributes are the handles that CSS uses.

- `class="card featured"` gives an element one or more **class names**, separated by spaces. Many elements can share a class. CSS picks them with a dot: `.card`. Name classes by *purpose*, not looks: `.order-button` survives a rebrand, while `.brown-button` becomes a lie.
- `id="checkout"` gives one element a unique name. No two elements on a page may share an id. CSS picks it with a hash: `#checkout`. The home page also uses ids as link targets: `href="#hours"` (the link in the hero) jumps to the element with `id="hours"`.
- Use classes for styling. Keep ids for link targets and, later, for scripts.

**In real life:** Priya's old designer built the page from forty nested `div` elements named `box1`, `box2` and `red-box`. When the brand changed from red to brown, `red-box` was brown: the name lied, and nobody dared rename it. The new page says what things *are*: `header`, `nav`, `article.card`, `span.price`. A screen-reader user also gets the `nav` as a landmark (Day 1), which a `div class="nav"` never gives.

**Try it.**
1. Open `start/index.html` and click through all four pages in the nav.
2. Right-click the header's Order button and choose **Inspect**.
3. In the **Elements** tab, expand the nodes and match them to the tree above. Hover a node and watch the page highlight its box.
4. Find `div.cards` and count the `article` elements inside it. There are six.
5. Find `span.price` and confirm that its parent is a `p.meta`.
6. Double-click some text in the tree and change it. Reload, and your edit is gone, because DevTools changes only the copy in your browser.

**Watch out:** a missing closing tag makes the browser guess, and the tree may differ from what you meant, so check it in the Elements tab. Class names are case-sensitive: `Card` is not `card`. Two elements with the same id break link targets. A page made only of `div` elements loses meaning for screen readers and search engines.

**Where it is used:** every web page, in every tool. The frameworks you meet later in the course still produce this same tree of elements and attributes.

**Interview angle:** "What is the difference between `div` and `span`?" (Block versus inline; both have no meaning.) "Block versus inline?" (A new line and full width, versus flowing in a line of text, and whether `width` and `height` apply.) "`class` versus `id`?" (Many elements versus one; a style handle versus a unique target.)

## 0.2 What CSS is, and how it connects to HTML

HTML says **what** each part of the page is. **CSS (Cascading Style Sheets)** says **how it looks and where it goes**: colours, sizes, spacing, fonts and layout. (JavaScript, from Day 7, says how it behaves.)

Think of a house. HTML is the walls, doors and rooms. CSS is the paint, the furniture and where it stands. JavaScript is the wiring. A good page still reads properly with the paint stripped off, and that is exactly the page you have open now.

HTML and CSS live in separate files, joined by **selectors**. A CSS rule starts with a selector that points at elements in the tree. The rule's declarations then apply to every element it matches:

```
   HTML (what exists)                        CSS (how it looks)
   <article class="card">  x 6   <------   .card  { border: 1px solid #d9c9b6; }
   <span class="price">    x 6   <------   .price { font-weight: 700; }
   <h1>                    x 1   <------   h1     { color: #6b3f1d; }
```

A **rule** is a selector followed by declarations in curly braces. Each **declaration** is a **property** (what to change) and a **value** (what to change it to), ending in a semicolon:

```
   selector     declaration          declaration
      |         (property: value;)   (property: value;)
      v               v                    v
   .order  {  background: #6b3f1d;    color: white;  }
```

Spaces, tabs and line breaks inside a rule do not matter. Notes for yourself go between `/*` and `*/`.

There are three ways to attach CSS to a page:

| Way | How | When |
|---|---|---|
| An **external file** | `<link rel="stylesheet" href="style.css">` in the `<head>` | **Use this.** One file styles every page, and you change a thing in one place |
| A **style block** | `<style> ... </style>` in the `<head>` | fine for a quick demo or one page |
| An **inline style** | `style="color: blue"` on one element | avoid: it cannot be reused and is very hard to override |

In the `link` element, `rel="stylesheet"` says what the file is, and `href` is the path to it from the HTML file. Your starter page has two of them: `old.css` first and `style.css` second. The order will matter in Part 1.

Here is what the browser does with the two files:

```
   HTML text  -->  a tree of elements  ---+
                                          +-->  work out the style of every element
   CSS text   -->  a list of rules   -----+       -->  lay out the boxes  -->  paint the screen
```

When you save the CSS and reload, the browser repeats these steps.

**In real life:** Priya wants a Christmas look for December. All the styling is in `style.css`, so you write `christmas.css`, change one `href`, and the same HTML looks different. The other direction matters too. If `style.css` fails to load (a wrong path gives a `404`, from Day 1), the page still reads: the headings, links and buttons all still work, only plainer. That is the benefit of the meaningful HTML from Day 1.

**Try it.**
1. Open `start/style.css` (it is empty). Add `h1 { color: brown; }`, save, and reload `index.html`. The heading changes colour.
2. Change `brown` to `teal` and reload.
3. Break the link on purpose: in `index.html` change `href="style.css"` to `href="stlye.css"` and reload. Open the DevTools **Network** tab and find the `404`. The heading is black again, but the page is still readable. Then fix the link.
4. Make a typo in the CSS: `colour: brown;`. Reload. Nothing changes, and there is no error message. In the Styles pane, DevTools marks the declaration as invalid. Then correct it.

**Watch out:** CSS never reports errors. A typo'd property or a bad value is simply skipped: measured in Chrome, `colour: red` was ignored while the rest of the same rule still applied. If a change has no effect, check the path in the Network tab, and try a hard reload (Cmd+Shift+R) in case an old copy of the file is cached.

**Where it is used:** every website. The tools you meet later in the course (Tailwind, component libraries) are all still CSS in the end.

**Interview angle:** "How do HTML and CSS connect?" (Selectors point at elements.) "Why keep CSS in a separate file?" (One change updates every page, the file is reused, and the page degrades gracefully.) "What happens if the stylesheet fails to load?" (The page shows with the browser's default look, and stays readable if the HTML is meaningful.)

## 0.3 Writing CSS: values, the property catalogue, shorthand and mistakes

A value comes in a few kinds. You will use all of them:

| Kind | Examples |
|---|---|
| a keyword | `bold`, `center`, `none`, `auto`, `brown` |
| a number | `1.5`, `0.8`, `700` |
| a length (a number with a unit) | `16px`, `1rem`, `65ch` |
| a percentage | `50%`, `100%` |
| a colour | `#6b3f1d`, `rgb(107 63 29)`, `hsl(26 57% 27%)` |
| a function | `var(--brand)`, `calc(100% - 2rem)`, `min(320px, 100%)`, `repeat(3, 1fr)` |

There are hundreds of properties, but a small group does most of the work. Here is the catalogue, with the part of this lesson that teaches each one:

| Group | Property | What it controls | Example value | Taught in |
|---|---|---|---|---|
| text | `color` | the text colour | `#2b1d12` | 1.3 |
| text | `font-family` | the typeface list | `system-ui, sans-serif` | 2.3 |
| text | `font-size` | the text size | `1rem` | 2.3 |
| text | `font-weight` | the thickness | `700` | 2.3 |
| text | `line-height` | the spacing between lines | `1.5` | 2.3 |
| text | `text-align` | left, centre or right | `center` | 0.4 |
| text | `text-decoration` | underline and so on | `none` | 0.4 |
| text | `text-overflow` | what to show where text is cut off | `ellipsis` | 2.3 |
| box | `width`, `max-width` | how wide | `300px`, `100%` | 2.1, 2.2 |
| box | `height` | how tall | `auto` | 2.2 |
| box | `padding` | space inside the border | `1rem` | 2.1 |
| box | `margin` | space outside the border | `0 auto` | 2.1 |
| box | `border` | the line around the box | `1px solid #ccc` | 2.4 |
| box | `border-radius` | rounded corners | `12px` | 2.4 |
| box | `box-sizing` | what `width` includes | `border-box` | 2.1 |
| box | `overflow` | what to do with too much content | `auto` | 5.2 |
| colour and effects | `background` | the fill | `#fff8ee` | 1.3 |
| colour and effects | `opacity` | how see-through | `0.8` | 1.3 |
| colour and effects | `box-shadow` | a soft shadow | `0 2px 6px rgb(0 0 0 / 0.15)` | 2.4 |
| colour and effects | `cursor` | the pointer shape | `pointer` | 0.4 |
| layout | `display` | how a box takes part in layout | `flex` | 2.1, Parts 3 and 4 |
| layout | `position`, `z-index` | taking a box out of the flow; which is in front | `sticky`, `10` | 6.1 |
| layout | `gap` | space between flex or grid items | `1rem` | Parts 3 and 4 |
| layout | `justify-content`, `align-items` | placing flex items | `center` | 3.1 |
| layout | `grid-template-columns` | the columns of a grid | `repeat(3, 1fr)` | 4.1 |
| motion | `transition`, `transform`, `animation` | smooth change, moving and scaling | `150ms ease` | 6.2 |

**Shorthand.** Some properties let you set several things at once. `margin` and `padding` take one to four values, and the order is **clockwise from the top**: top, right, bottom, left. Measured in Chrome:

| You write | The four sides become |
|---|---|
| `margin: 10px` | 10px on all four sides |
| `margin: 10px 20px` | top and bottom 10px, left and right 20px |
| `margin: 1px 2px 3px` | top 1px, left and right 2px, bottom 3px |
| `margin: 1px 2px 3px 4px` | top 1px, right 2px, bottom 3px, left 4px |

`border: 1px solid #ccc` is a shorthand for a width, a style and a colour. `margin: 0 auto` on a block with a set width centres it horizontally: measured, a 300 px box in a 1000 px page had its left edge at exactly 350.

**What goes wrong.** CSS does not stop on a mistake, it quietly skips it, and that makes mistakes hard to see:

- A property name or value that does not exist is skipped (`colour: red`).
- A **missing semicolon** joins two declarations into one broken one. Measured: `color: red background: yellow;` lost both the colour and the background, while the next declaration survived.
- A number needs a unit, except zero. In a page that starts with `<!doctype html>`, `margin: 10` is ignored (measured: 0 px) and `margin: 10px` works. Without that first line, the browser falls into an old "quirks mode" that tolerates `margin: 10`, which is one more reason Day 1's skeleton begins with it.

Here are the three classic mistakes, with what Chrome did with each (measured):

```css
.a { colour: red; background: yellow; }   /* typo: colour is ignored, background still applies */
.b { color: red background: yellow; font-weight: 700; }   /* missing semicolon: the first line is lost, font-weight survives */
.c { margin: 10; }   /* no unit: ignored, so the margin stays 0 (with <!doctype html>) */
```

**In real life:** A new teammate adds `margin: 10` and nothing moves. With the `doctype` line in place, the browser ignores it, so the Styles pane shows the declaration as invalid, and the fix is `10px`. The same tool, the Styles pane, also shows declarations that were overridden or that do not apply, which is how you separate "my typo" from "another rule won".

**Try it.** Change CSS live, then copy what you like into `style.css`.
1. In the **Elements** tab, click the `h1`. In the **Styles** pane, click inside the `element.style` section, type `color`, press Enter, then type `brown` and press Enter.
2. Add `font-size` with the value `40px`. Click on the number and press the Up and Down arrow keys: each press changes it by 1. Shift+Arrow changes it by 10, and Option+Arrow by 0.1 on a Mac (from the Chrome documentation).
3. Make a deliberate typo, `font-wieght: 700`, and see how DevTools marks it.
4. Reload: all of it disappears. Anything worth keeping must go into `style.css`.

**Watch out:** the missing semicolon is the most common reason "the line after it" does not apply. When a style seems ignored, look for the line *above* it first.

**Where it is used:** every stylesheet you will ever read is made of these pieces: rules, declarations, a few dozen properties, and these value kinds.

**Interview angle:** "What does `margin: 0 auto` do?" (Centres a block that has a width, horizontally.) "In what order do four values go?" (Top, right, bottom, left: clockwise.) "What does `margin: 10px 20px` mean?" (10 top and bottom, 20 left and right.)

## 0.4 Your first styled page, step by step (about 15 minutes)

Now you build it. Open `start/style.css` and add the steps below one at a time. Save and reload after each one, and compare with what you should see. Every number here was measured in Chrome at a 1000-pixel-wide window.

**Step 1: look at the "before".** With an empty `style.css`, the browser uses its own built-in styles. You should see: an 8 px margin around the page, black serif text, a 32 px bold `h1` and 24 px bold `h2`, blue underlined links, the nav links stacked one under another with bullets, grey buttons, six cards stacked full width with no border, and one **blue** "Place order" button (that one comes from `old.css`).

**Step 2: the page basics.** Add:

```css
*, *::before, *::after { box-sizing: border-box; }
body {
  margin: 0;
  font-family: system-ui, sans-serif;
  line-height: 1.5;
  color: #2b1d12;
  background: #fff8ee;
}
```

The first rule makes `width` include padding and border (2.1 explains why). The `body` rule removes the 8 px margin, picks the device's own sans-serif font, spaces lines at 1.5 times the text size (24 px for 16 px text), and sets a dark brown text colour on a cream background. Notice what *inherits* and what does not. The headings and paragraphs now use the new colour and font, because text properties pass down. But the links stay blue, and the buttons stay in their own small font, because the browser gives those elements their own defaults.

**Step 3: headings and links.**

```css
h1, h2, h3 { line-height: 1.2; color: #6b3f1d; }
a { color: #6b3f1d; }
```

A comma makes a **selector list**: the rule applies to every selector in it. Headings and links are now brown.

**Step 4: make the cards look like cards.**

```css
.card { background: #fff; border: 1px solid #d9c9b6; border-radius: 12px; padding: 1rem; margin-bottom: 1rem; }
.price { font-weight: 700; }
```

`.card` matches six `article` elements, because they all have `class="card"`. Each gets a 1 px border, 12 px rounded corners and 16 px of padding (`1rem` is 16 px). `.price` makes the number bold; it is an inline `span`, and bold works on it even though `width` and `height` would not.

**Step 5: the buttons.**

```css
.btn { font: inherit; cursor: pointer; border: 0; border-radius: 8px; padding: 0.6rem 1rem; }
.order { background: #6b3f1d; color: #fff; }
.order:hover { background: #4f2d12; }
```

`font: inherit` makes a button use the page's font instead of its own small one. Every button has `class="btn order"`, so two rules style it: `.btn` for the shape and `.order` for the colour. Now look at the page. The header and hero buttons are brown. **The "Place order" button is still blue.** Leave it. That is Priya's first screenshot, and Part 1 explains it.

**Step 6: the page width and the nav.**

```css
main { max-width: 60rem; margin: 0 auto; padding: 1rem; }
nav ul { list-style: none; margin: 0; padding: 0; }
nav li { display: inline-block; margin-right: 1rem; }
```

`main` is now at most 960 px wide and centred by `margin: 0 auto`: at a 1000 px window its left edge sits at 20 px. The nav list loses its bullets and indent, and `inline-block` puts the four links in one row. That row trick works, but it is a hack: Part 3 shows the right tool.

**Step 7: look at the result.** Drag the window narrower, down to 360 px. At the moment everything still fits, and there is no sideways scroll. That will change as you add fixed widths and fancier layouts in the next Parts, which is exactly how the six problems in Priya's screenshots arise.

**Step 8: one stylesheet for the whole site.** Open `pages/menu.html` in the browser. It has the same header and footer as the home page, but no styling, because it does not link to `style.css` yet. In the `<head>` of `menu.html`, `recipe.html` and `login.html`, add this line (a comment there reminds you):

```html
<link rel="stylesheet" href="../style.css">
```

Reload each page. All four pages now share one look, with no new CSS. The path starts with `../` because these pages live in the `pages` folder, one level *below* `style.css`, and `..` means "the folder above this one". From `index.html`, which sits next to `style.css`, the path is just `style.css`. A wrong path gives the same `404` you found in 0.2.

A **relative path** is a file location written from the page that uses it. Measured on this site: after the link, the header's Order button on every inner page is brown, and the "Place order" button is blue only on the home page, because only the home page links `old.css`.

| | Before (browser defaults) | After (your `style.css`) |
|---|---|---|
| page margin | 8 px | 0 |
| text | black serif, lines close together | dark brown sans-serif, lines 24 px apart |
| page background | none (white) | cream |
| headings and links | black and blue | brown |
| cards | plain blocks, no border | white, bordered, rounded, padded |
| buttons | grey, small font | brown, page font, rounded (except "Place order") |
| nav links | stacked with bullets | one row, no bullets |

**In real life:** this is how almost every project starts. First the page basics (a reset, the body font and colour), then the text, then one component at a time, checking the page after each. Tailwind's own base stylesheet begins the same way, with the `box-sizing` rule from Step 2.

**Watch out:** change one thing at a time and reload. If you add three rules at once and the page breaks, you will not know which one did it. Keep `style.css` open next to DevTools, and use the Styles pane to try a change before you type it into the file.

**Where it is used:** the same seven moves (basics, text, headings, components, buttons, page width, check) are how professionals style a new page, with a framework or without one.

**Interview angle:** "What are the first things you put in a stylesheet?" (A `box-sizing` reset, the body font, size, line height and colour.) "Why `font: inherit` on buttons?" (Form controls do not inherit the page font by default.)

**What we know now:** A page is a tree of elements with attributes. `div` and `span` are blank containers, block elements stack and inline ones flow, and `class` and `id` are the handles CSS uses. CSS is a separate language: a rule is a selector plus declarations, the selector points at elements, and a stylesheet attaches with a `link`. You have the catalogue of the main properties, you know how a mistake behaves, and you have built a styled page. One thing is wrong: the "Place order" button is still blue.

**Next question:** your rule says every `.order` button is brown, and five of them are. Why is the sixth blue? The browser had two rules for that button and picked the other one. How does it pick?

---

# Part 1 - The Order button that stays blue

**Where we are:** It is Sunday morning and Priya has sent six screenshots. We start with the first one: the Order button is blue, not brown, even though you wrote a rule to make it brown. You saw the same thing yourself at the end of Part 0. To find out why, we first need the tool that shows what the browser did.

## 1.1 Seeing which rule won: the DevTools Styles pane

In Part 0 you wrote rules and attached them. Now we need the tool that answers one question: *which rule did the browser actually use?* It is the **Styles pane** in DevTools. Open DevTools (Cmd+Option+I), choose the **Elements** tab, and click an element on the page, or right-click it and choose **Inspect**. The Styles pane then shows:

- **`element.style`** at the top: declarations written directly on this one element, or typed there by you to try something. Click between its brackets to add one.
- **Every rule that matches the element**, strongest first, each with the file and line it came from (such as `style.css:12`).
- A declaration with a **line through it**: it lost to another rule. Hover over a selector to see a tooltip with its specificity (1.2 explains the word).
- Declarations the browser could not use, such as a typo, marked as invalid.

The **Computed** tab lists the *final* value of every property. Tick **Show All** to include the values the element inherited. The Styles pane also has a **box model diagram** (2.1), and a `:hov` button that forces `:hover` and other states on, so you can style a hover without holding the mouse still. Edit a value by double-clicking it. Changes last only until you reload, so copy the good ones into `style.css`.

Here is what the Styles pane shows for the blue "Place order" button after Part 0 (the file names and line numbers will differ on your machine):

```
   element.style { }                          <-- inline styles on this one element (none here)
   #checkout .btn          old.css:2          <-- background: blue;       (the winner)
   .order                  style.css:24       <-- background: #6b3f1d;   (crossed out: it lost)
   .btn                    style.css:20       <-- font, cursor, border, padding ...
   button                  user agent stylesheet   <-- the browser's own defaults
```

**In real life:** Corner Cup's old designer pasted `style="background: blue"` straight onto one button. In the Styles pane it shows at the very top under `element.style`, so you find the culprit in seconds, instead of hunting through three stylesheets. The same technique is the first move for every problem in this lesson: look, do not guess.

**Try it.** On your page, right-click the blue "Place order" button and choose **Inspect**. In the Styles pane, find the rule from `old.css` that sets `background: blue`. Find your `.order` rule from `style.css` and see the line through its `background`. Hover each selector and read the tooltip. Do not fix it yet: 1.2 explains why it loses.

**Watch out:** your own file is the third place to look, not the first. If a change has no effect, first check the Styles pane for a crossed-out line, then for an invalid marker, then check the Network tab (Day 1) to be sure the file loaded.

**Where it is used:** every day of front-end work. It is the first move whenever a style "does not work".

**Interview angle:** "A style is not applying. How do you debug it?" (Inspect the element. In the Styles pane look for a crossed-out line, which means another rule won, or an invalid marker, which means a typo. Check the Computed tab for the final value. Check the selector matches. Check the file loaded.)

## 1.2 Selectors, specificity, the cascade and inheritance

A **selector** says which elements a rule applies to. The kinds you use every day:

| Selector | Matches | Example |
|---|---|---|
| a **type** selector | every element of that kind | `button` |
| a **class** selector | elements with that class name | `.order` |
| an **id** selector | the one element with that id (an *id* is a unique name for one element) | `#checkout` |
| an **attribute** selector | elements with an attribute | `[type="submit"]` |
| a **descendant** combinator (a space) | inside another element, at any depth | `.menu a` |
| a **child** combinator `>` | directly inside | `.menu > li` |

Two rules often want to change the same property of the same element. The browser must pick one, and the way it picks is the **cascade**. Think of a tournament with three rounds:

```
   every rule that matches the element
            |
            v
   Round 1: is it marked !important?  (an important rule beats a normal one)
            |
            v
   Round 2: SPECIFICITY - which selector is more specific?  (the bigger one wins)
            |
            v
   Round 3: a tie? the rule that comes LATER in the file wins
            |
            v
   the winner's value is used
```

(There is a layers round too; it is a newer tool, met in 6.3.)

**Specificity** is a score for how precisely a selector points at an element. You count three things and write them as three numbers: how many **ids**, how many **classes** (this includes attribute selectors and pseudo-classes such as `:hover`), and how many **types** (this includes pseudo-elements). Combinators and `*` add nothing. Compare the numbers from left to right: the first difference decides, and a single id beats any number of classes.

| Selector | ids, classes, types |
|---|---|
| `button` | 0, 0, 1 |
| `.order` | 0, 1, 0 |
| `button.order` | 0, 1, 1 |
| `#checkout .btn` | **1**, 1, 0 |
| `#a .b:hover` | 1, 2, 0 |
| `div p.b` | 0, 1, 2 |
| `:not(.x)`, `:is(.a, .b)` | 0, 1, 0 (they take the weight of their most specific argument) |
| `:where(.a, #b)` | 0, 0, 0 (`:where()` always counts as zero) |

These rules come from MDN (Mozilla Developer Network, a free web reference), which also says the browser considers specificity only after importance and origin.

**Inheritance.** Some properties pass down from a parent to its children on their own. Text properties (`color`, `font-family`, `font-size`, `line-height`, `text-align`) inherit. Box properties (`margin`, `padding`, `border`, `background`, `width`) do not.

That is why setting `font-family` once on `body` styles the whole page, while setting `border` on `body` does not draw borders on every child. You can force it either way with `inherit` (take the parent's value) and `initial` (go back to the default).

**In real life:** Here is the blue button. The old site's stylesheet, `old.css`, has a rule that survived the redesign. Yours says the button is brown:

```css
/* old.css (from the old site) */
#checkout .btn { background: blue; }

/* style.css (yours, loaded later) */
.order { background: #6b3f1d; }
```

Yours loads *later*, so you expect it to win. It does not, because the order only matters in a tie. The old rule scores 1, 1, 0 and yours scores 0, 1, 0, so the old one wins in round 2, before the order is even looked at. In DevTools your `background: #6b3f1d` has a line through it.

You have three honest fixes. **Match it** with a rule that scores the same and comes later: `#checkout .btn { background: #6b3f1d; }`. **Remove the cause:** change the old selector if you own it. Or use **layers** (6.3).

The tempting fourth fix is `!important`, and it is a trap: the next person needs `!important` to beat yours, and soon nobody can predict anything. Keep it for emergencies.

**Watch out:** id selectors in CSS make later overrides painful. Prefer classes. Selectors nested five levels deep score high and are hard to override.

**Where it is used:** every stylesheet you will ever read. This is why utility-class tools such as Tailwind (Day 5) style almost everything with single classes: the scores all tie, so order decides, and surprises are rare.

**Interview angle:** "Specificity of `#a .b:hover` versus `div p.b`?" You can answer it in your self-test at the end of the day, using the table above.

**When not to use it:** do not raise specificity just to win a fight: no ids in selectors, no long chains, no `!important`. And do not count on inheritance for box properties such as `margin` or `border`; set those on the element that needs them.

**Try it.** Predict first, then check. For each selector, write the three numbers (ids, classes, types) on paper before you look at the answer:

| Selector | Answer (ids, classes, types) |
|---|---|
| `nav a` | 0, 0, 2 |
| `.site-header .logo` | 0, 2, 0 |
| `main section h2` | 0, 0, 3 |
| `#checkout .btn.order` | 1, 2, 0 |
| `.hero button.order:hover` | 0, 3, 1 |

Then fix the blue button the first honest way. At the end of your `style.css`, add `#checkout .btn { background: #6b3f1d; }` and reload. The "Place order" button turns brown, because the score ties at 1, 1, 0 and yours comes later. In the Styles pane, the line through the declaration is now the one from `old.css`. Then delete your new rule again, because 6.3 shows a cleaner fix.

## 1.3 Colour, contrast, opacity and custom properties

You can write a colour in several ways. They all name the same colour:

| Notation | Example | Reads as |
|---|---|---|
| a name | `brown` | a built-in name |
| **hex** | `#6b3f1d` | red, green, blue as three two-digit numbers in base 16 |
| **RGB (red, green, blue)** | `rgb(107 63 29)` | the same three numbers in ordinary decimals |
| **HSL (hue, saturation, lightness)** | `hsl(26 57% 27%)` | an angle on the colour wheel, how vivid, how light. Easier to make a darker or lighter shade |

A **colour space** is the system that turns numbers into real colours on a screen. The web's default is sRGB (standard red green blue), which covers most screens. Newer notations such as `oklch()` use other spaces that handle bright colours and even lightness better. You will meet them later; today's colours are plain sRGB.

**Contrast** is how different two colours are in brightness, written as a ratio such as 4.5:1. People with low vision, people in bright sunlight and people with a dirty screen all need it. **WCAG (Web Content Accessibility Guidelines)**, the standard from the **W3C (World Wide Web Consortium)**, asks for these at its common level, **AA (the usual middle level of conformance)**:

| What | Minimum ratio |
|---|---|
| normal text | **4.5 : 1** |
| large text (24 px, or about 18.67 px if bold) | **3 : 1** |
| parts of a control, and focus rings | **3 : 1** |

The ratio is **not rounded**: 4.499 fails. A brand logo has no minimum. These are the ratios, computed, for Corner Cup's colours:

| Text on background | Ratio | Passes 4.5 : 1? |
|---|---|---|
| brand brown `#6b3f1d` on cream `#fff8ee` | **8.46 : 1** | yes |
| white on brown `#6b3f1d` (the Order button) | **8.92 : 1** | yes |
| light grey `#999999` on white | **2.85 : 1** | **no** |
| mid grey `#767676` on white (the lightest grey that passes) | 4.54 : 1 | yes |
| tan `#c9a27a` on cream `#fff8ee` | **2.23 : 1** | **no** |

**Opacity** makes an element see-through, and it affects **the whole element and everything inside it**. A child cannot opt out. A see-through *colour* (`rgb(0 0 0 / 0.5)`) fades only that one colour.

**Custom properties** (also called CSS variables) are values you name and reuse. You declare one with two dashes and read it with `var()`. A declared property is available to the element and everything inside it, so putting it on `:root` (the top element) makes it available everywhere.

```css
:root {
  --brand: #6b3f1d;      /* declared once, available everywhere */
  --cream: #fff8ee;
}
.order {
  background: var(--brand);
  color: white;
}
.card { background: var(--cream); border: 1px solid var(--brand, #333); } /* #333 is the fallback */
```

**In real life:** Priya decides the brown should be a little darker. Because `--brand` is used in forty places, you change one line. Without custom properties you search and replace and miss two.

Another day, you grey out the sold-out menu card with `opacity: 0.5`. It also fades the card's text below the 4.5 : 1 limit and fades the Order button, which people still tap. The fix is a lighter background and a "Sold out" label, not a transparent element.

**Watch out:** light grey placeholder text is the most common failure of the 4.5 : 1 rule. Test colours with a contrast checker before they ship, because your eyes on a good laptop screen are not the test.

**Where it is used:** every design system stores its colours as custom properties, and dark mode (Day 3) is just a second set of values for the same names.

**When not to use it:** do not use `opacity` to fade only a background (use a see-through colour instead). Do not turn every number into a custom property. Keep them for values that repeat or change together, such as colours, spacing and radii.

**Interview angle:** "What is the difference between `opacity: 0.5` and `rgb(0 0 0 / 0.5)`?" (Opacity fades the whole element and its children; the colour fades only itself.) "What contrast does normal text need?" (4.5 : 1 at level AA.)

**Try it.**
1. At the top of `style.css`, add `:root { --brand: #6b3f1d; }`. Change the `.order` rule to `background: var(--brand);` and the headings rule to `color: var(--brand);`.
2. Now change the one value of `--brand` to `#2f6b3a` and reload. Every brand-coloured thing turns green at once. Change it back.
3. In DevTools, click a `.order` button. In the Styles pane, click the small colour square next to `color: #fff`. The colour picker shows a **contrast ratio** against the background (the Chrome documentation says it appears only for `color` values). Check that it reads 4.5 or more.
4. Give a card `opacity: 0.5` in the Styles pane, and watch the text *and* the button inside it fade together. Remove it.
5. Type `#999999` on white and `#767676` on white into a contrast checker, such as the one on the WebAIM site, and compare the results with the table in this section.

## 1.4 Pseudo-classes and pseudo-elements (working knowledge)

A **pseudo-class** selects an element because of a *state or position*, not because of a name: `:hover` (pointer is over it), `:focus-visible` (it has keyboard focus), `:active` (being pressed), `:disabled`, `:first-child`, `:not(...)` and `:is(...)`. A **pseudo-element** selects a *part* of an element that you can style: `::before` and `::after` (generated bits at the start and end), `::placeholder`, `::marker` (a list's bullet). Remember from 1.2: a pseudo-class scores like a class, and a pseudo-element like a type.

```css
.order:hover { background: #4f2d12; }          /* a darker brown while the pointer is over it */
.order:focus-visible { outline: 3px solid #1a73e8; outline-offset: 2px; }
.card.new::before { content: "NEW "; font-weight: 700; }
```

**In real life:** the Order button gets a darker brown on hover, but Meera is on a phone and a phone has no pointer to hover with. The important state, "this is pressed", must not depend on `:hover` alone. The `::before` badge that says "New" is fine as decoration, but text added with `content:` is not reliably read by every screen reader, so never put something people *need* there.

**Watch out:** `:focus-visible` shows a ring for keyboard users and mostly not for mouse clicks, which is what you want. We come back to focus rings in 2.4.

**Try it.** Add these to `style.css` and test each one on the page:

```css
nav li:first-child a { font-weight: 700; }       /* the first link only */
nav li:not(:last-child) { margin-right: 1rem; }  /* every link except the last */
.card:hover { border-color: #6b3f1d; }           /* while the pointer is over a card */
.price::before { content: "$"; }                 /* generated text before each price */
```

Measured in Chrome: the first link is bold (700), the last item has a 0 right margin while the others have 16 px, a hovered card's border turns brown, and the price gets a `$` in front. To test a hover without holding the mouse still, use the `:hov` button in the Styles pane.

**Where it is used:** hover and focus feedback on every button and link; zebra stripes on tables with `:nth-child`; small decorations with `::before` and `::after`; and form states such as `:disabled`.

**Interview angle:** "What is the difference between a pseudo-class and a pseudo-element?" (A state or position of a whole element, versus a part of an element.) "Why `:focus-visible` instead of `:focus`?" (It shows the ring for keyboard use and mostly not for a mouse click.)

**What we know now:** The button stayed blue because an old rule with an id selector scored 1, 1, 0 against your 0, 1, 0, and the order of the files never got a vote. You can now read the Styles pane, count specificity, and choose an honest fix. The Order button is brown.

**Next question:** Priya's second screenshot shows the menu cards sticking out past the right edge of her 360-pixel-wide phone, so the page scrolls sideways. A card that you made 340 pixels wide should fit. How big is a box, really?

---

# Part 2 - The menu cards that stick out

**Where we are:** The Order button is fixed. Now Priya's second screenshot: on her 360-pixel phone the menu cards poke out past the right edge and the whole page scrolls sideways. Dev's phone has a related problem with heights. To fix both, we need to know how the browser works out the size of a box.

## 2.1 The box model, border-box, margin collapse and display

Every element is drawn as a rectangular box made of four layers, from the inside out:

```
   +-----------------------------------------------+
   |  margin    (space OUTSIDE the box)             |
   |   +-----------------------------------------+  |
   |   |  border   (the line around the box)      |  |
   |   |   +-----------------------------------+  |  |
   |   |   |  padding  (space INSIDE the line)  |  |  |
   |   |   |   +-----------------------------+  |  |  |
   |   |   |   |         content             |  |  |  |
   |   |   |   +-----------------------------+  |  |  |
   |   |   +-----------------------------------+  |  |
   |   +-----------------------------------------+  |
   +-----------------------------------------------+
```

When you write `width: 340px`, what does the 340 refer to? By default, to the **content only**, and the padding and border are added on top. This default is `box-sizing: content-box`. With `box-sizing: border-box`, the width includes the padding and border, so the box is exactly the width you asked for.

| `box-sizing` | `width: 340px`, padding 16 px each side, border 1 px each side | The box takes |
|---|---|---|
| `content-box` (the default) | 340 + 32 + 2 | **374 px** |
| `border-box` | 340 includes everything | **340 px** |

Almost every project starts with this reset:

```css
*, *::before, *::after { box-sizing: border-box; }
```

Tailwind CSS, a popular open-source tool, does exactly this in its base stylesheet (called Preflight). Its own source comments record a lesson: they once set the value on the `html` element and let everything inherit it, but that broke elements such as `<details>`, whose hidden inner wrapper uses `content-box`. Setting it directly on every element fixed it.

**Margin collapse.** When two block boxes meet vertically, their margins can **collapse** into one margin as big as the larger of the two, not the sum. It happens in three cases (from MDN): between adjacent siblings; between a parent and its first or last child when nothing (no border, padding or content) separates them; and for an empty block. Margins of floated and absolutely positioned elements never collapse, margins collapse only vertically, and the margins of flex and grid items do not collapse.

**Display** decides how a box takes part in layout:

| `display` | Behaviour |
|---|---|
| `block` | takes the full width, starts on a new line (`div`, `p`, headings) |
| `inline` | flows inside a line of text; ignores `width` and `height` (`span`, `a`, `strong`) |
| `inline-block` | flows in a line like text, but accepts width and height |
| `none` | not shown and takes no space |
| `flex` | a block box whose children are laid out by Flexbox (Part 3) |
| `grid` | a block box whose children are laid out by Grid (Part 4) |

**In real life:** this is Priya's second screenshot. You gave each menu card `width: 340px`, `padding: 16px` and `border: 1px solid`. In the default `content-box` mode each card is 374 px wide, which is **14 px wider than her 360 px phone**, so the page scrolls sideways.

On your 1440 px laptop 14 px is invisible, which is why you never saw it. Adding the one-line reset above makes each card 340 px and fixes it.

A second, smaller case: your heading has `margin-bottom: 24px` and the paragraph under it has `margin-top: 16px`. The gap is 24 px, not 40, because the margins collapse.

**Watch out:** if a child's `margin-top` seems to "escape" and push its parent away from the previous element, that is parent-child collapse. Giving the parent a little padding or `display: flow-root` stops it.

**Where it is used:** every box on every page. When something is "a few pixels too wide", suspect `content-box` first.

**When not to use it:** do not give a box a fixed `height` if its text can grow, because the text will spill out of the bottom. Do not use `inline-block` to lay out a whole page. Do not fake spacing with empty elements or repeated margins when `padding` or `gap` says what you mean.

**Interview angle:** "What does `box-sizing: border-box` change?" (The width then includes the padding and border.) "When do margins collapse, and when do they not?" (Vertical margins of adjacent blocks collapse, and so can a parent's with its first or last child. Flex items, grid items, floats and absolutely positioned boxes never collapse.) "Block, inline and inline-block?" (See 0.1.)

**Try it.**
1. In `style.css`, comment out the first rule from Part 0, Step 2 (put `/*` before it and `*/` after it). Then add `.card { width: 340px; }` at the end.
2. Click a card and look at the **box model diagram** in the Styles pane (scroll down in a narrow DevTools window). The content is 340, with 16 of padding and 1 of border around it: the card is 374 px wide in total (measured).
3. Drag the window down to 360 px. The card pokes out past the right edge, and the page scrolls sideways.
4. Put the reset back. The card is now 340 px, and fits.
5. On `nav li`, switch `display` between `inline-block`, `block` and `inline`, and watch how the links react.

## 2.2 Units

A length can be written in several **units**. Each is relative to something different, and choosing the right one is half of making a layout flexible:

| Unit | Relative to | Good for | Careful |
|---|---|---|---|
| `px` | a fixed dot on the screen | borders, hairlines, shadows | does not scale with the user's chosen text size |
| `rem` | the root (`html`) font size, 16 px by default | font sizes and spacing that respect the user's setting | |
| `em` | the element's *own* font size | padding inside a button, so it grows with its text | compounds inside nested elements |
| `%` | the parent's size | widths inside a flexible parent | percentage of *what* depends on the property |
| `vw`, `vh` | 1% of the window's width or height | full-window sections | `100vh` is wrong on phones (below) |
| `dvh` | 1% of the *dynamic* window height | full-height app shells on phones | newer; add a fallback |
| `ch` | the width of the character "0" in the current font | line length: `max-width: 65ch` | |

**The `100vh` problem.** On a phone the visible height changes: the browser's address bar and toolbar slide away as you scroll. The unit `vh` is measured as if the toolbars were *hidden*, the "large" window. So an element sized `100vh` is taller than what you can see when the page first loads, and its bottom is pushed under the toolbar.

The `dvh` unit (dynamic viewport height) follows the real visible height, between a "small" window (`svh`, toolbars showing) and a "large" one (`lvh`). It works in all current browsers (Chrome 108, Safari 15.4, Firefox 101 and later).

Two caveats from web.dev: `vw` does not count a classic scrollbar, so `100vw` can be slightly too wide, and the on-screen keyboard does not change these units.

```css
.shell {
  height: 100vh;   /* fallback for a browser that does not know dvh */
  height: 100dvh;  /* the real visible height on phones */
}
```

**In real life:** Dev's staff order board is a page-high layout with a "Mark ready" row pinned to the bottom. You gave it `height: 100vh`. On Dev's phone, with the address bar showing, the board is taller than the screen, so the "Mark ready" buttons sit *under* the toolbar and Dev cannot tap them until he scrolls. Swapping in `100dvh` fixes it.

Separately, a card with a fixed `width: 340px` breaks on a 320 px phone. Using `max-width: 100%` lets it shrink.

**Watch out:** fixed pixel widths are the classic reason a page works on your laptop and not on a phone. Prefer `max-width`, percentages, `rem`, and the layout tools of Parts 3 and 4.

**Where it is used:** `rem` for font sizes and spacing in most design systems, `%` and `fr` for widths inside a flexible parent, `dvh` for full-height app shells such as chat windows and dashboards, `ch` for readable article widths, and `px` for hairlines such as borders.

**When not to use it:** do not use `vh` for a full-height layout on a phone. Do not use `px` for text if you want it to follow the user's chosen text size. Do not use `em` for font sizes in nested elements, because the sizes multiply.

**Try it.**
1. Add `html { font-size: 20px; }` to `style.css`. Everything sized in `rem` grows: a card's padding of `1rem` becomes 20 px (measured). Remove the rule.
2. Add `.hero p { max-width: 65ch; }` and resize the window. The paragraph keeps a readable line length instead of stretching across a wide screen.
3. Compare `.hero { height: 100vh; }` with `.hero { height: 100dvh; }` using the DevTools device toolbar on a phone preset. (`dvh` matters on a real phone, where the address bar moves; on a desktop they match.)

**Interview angle:** "`rem` versus `em` versus `px`?" (Root-relative, element-relative, and fixed.) "`vh` versus `dvh`?" (`vh` ignores the moving browser toolbars on a phone; `dvh` follows them.) "Why not size everything in `px`?" (It does not scale with the user's chosen text size, and breaks at small widths.)

## 2.3 Typography

Text is most of a page, so a few settings matter a lot:

| Property | What it does | A good default |
|---|---|---|
| `font-family` | the list of fonts to try, called a **font stack**, ending in a generic family | `system-ui, sans-serif` (the device's own font: nothing to download) |
| `font-size` | the text size | `1rem` for body text, and a **scale** for headings |
| `font-weight` | thickness | `400` normal, `700` bold |
| `line-height` | the height of each line | **`1.5`** for body text, with *no unit*, so it scales with the font |
| `text-overflow` | what to show where text is cut off | `ellipsis` (the "..." sign) |

A **type scale** is a small set of sizes that grow by a steady step, such as 1, 1.25, 1.5 and 2 rem, so a page feels consistent instead of random.

Cutting text with an ellipsis needs three declarations together, and people forget two of them:

```css
.title {
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}
.blurb {                       /* at most 3 lines, then "..." */
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 3;
  overflow: hidden;
}
```

The `-webkit-line-clamp` form works in all current browsers despite its prefix. A standard, unprefixed property is on its way, so check MDN for its current status before relying on it.

**In real life:** One drink on Corner Cup's menu is called "Cinnamon Oat Flat White with Salted Caramel and Extra Shot (Large)". On a narrow card it wraps to four lines and pushes the Order button down, or runs off the edge. With the ellipsis rule the card stays one tidy line. Making body text `line-height: 1.5` is also why Priya's long blurb finally becomes readable instead of a solid grey block.

**Watch out:** an ellipsis on text inside a flex or grid item may need `min-width: 0` on that item too (see 3.2).

**Where it is used:** every page's body text and headings. App interfaces often use `system-ui` so nothing has to download, design systems define a type scale, and ellipsis rules appear in lists, tables and cards. Also: product titles in listings and tables, notification lines, and card blurbs clamped to two or three lines in shops and news lists.

**When not to use it:** do not clip text with an ellipsis when people need all of it, such as an address or an allergy warning. Do not give body text a `line-height` with units. Do not mix many font families.

**Try it.**
1. Set `body { font-family: Georgia, serif; }` and see the whole page change typeface, then set it back to `system-ui, sans-serif`.
2. Change the body `line-height` from `1.5` to `1` and read a paragraph. Then try `2`. Pick the value that reads best (usually 1.4 to 1.6).
3. Make the cards narrow with `.card { max-width: 14rem; }`, then add `.card h3 { overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }`. The long drink name is cut off with an ellipsis (measured: clipped). Remove the `max-width` afterwards.

**Interview angle:** "How do you truncate text with an ellipsis, and why does it take three properties?" (`overflow: hidden` to clip, `white-space: nowrap` to stop wrapping, `text-overflow: ellipsis` to draw the dots.) "Why a unitless `line-height`?" (A plain number is inherited as a ratio, so each child works from its own font size.)

## 2.4 Borders, radius, shadows and outlines (working knowledge)

```css
.card {
  border: 1px solid #d9c9b6;            /* width, style, colour */
  border-radius: 12px;                  /* rounded corners */
  box-shadow: 0 2px 6px rgb(0 0 0 / 0.15);  /* x, y, blur, colour */
}
```

An **outline** is a line drawn around an element *outside* its box: it does not take up space and does not change the layout. Browsers use it as the **focus ring**, the visible marker that shows which control the keyboard is on.

**In real life:** Rahul presses Tab through Corner Cup's order page, and after yesterday's polish he cannot see where he is. A designer added `* { outline: none; }` because the focus ring "looked ugly". For a keyboard user that is like removing the cursor from a text editor. The fix is to restyle the ring, never to remove it:

```css
:focus-visible { outline: 3px solid #1a73e8; outline-offset: 2px; }
```

The ring should have at least a 3 : 1 contrast against what is next to it, the same rule as 1.3.

**Try it.**
1. Add `box-shadow: 0 2px 6px rgb(0 0 0 / 0.15);` to `.card`, and `.card:hover { box-shadow: 0 6px 14px rgb(0 0 0 / 0.2); }`. Move the pointer over a card.
2. Press **Tab** repeatedly. Every link and button shows a focus ring. Now add `* { outline: none; }` and press Tab again: you can no longer see where you are. Delete that line.
3. Add `:focus-visible { outline: 3px solid #1a73e8; outline-offset: 2px; }` and Tab through the page. This is the safe way to restyle the ring.

**Watch out:** a very heavy shadow on many elements looks noisy. A border adds to a box's size in `content-box` mode, but an outline never does. And never remove the focus ring without replacing it.

**Where it is used:** cards, buttons and inputs; every design system's "elevation" levels are sets of shadows; and focus rings on every interactive control.

**Interview angle:** "Outline versus border?" (An outline sits outside the box, takes no space and does not change layout; a border is part of the box.) "Why is `outline: none` a problem?" (Keyboard users lose sight of where they are.)

**What we know now:** The cards overflowed because `width: 340px` plus padding and border made each box 374 px in `content-box` mode. With `border-box`, relative units, `dvh` and a type scale, the boxes behave. We also fixed Rahul's vanished focus ring.

**Next question:** The cards fit. Priya's third screenshot shows the header: the logo and links wrap onto three messy lines instead of sitting in one tidy row. How do we line items up in one direction, and share out the space between them?

---

# Part 3 - The header that wraps

**Where we are:** The cards fit and the focus ring is back. Next is the header, which on Priya's phone has a logo, four links and an Order button crammed into a row that is too short. We need a tool that lines items up in one direction and decides who gets how much space. That tool is Flexbox.

This part will take longer than the 9 minutes the plan gives it, and that is expected.

## 3.1 Flexbox: lining items up in one direction

**Flexbox** (the flexible box layout) lays out the children of one element along a single line, either a row or a column, and shares the space between them. You turn it on with `display: flex`. The element you turn it on for is the **flex container**; its direct children are the **flex items**. Everything is described using two lines:

```
   flex-direction: row  (the default)         flex-direction: column

   main axis  ------------------->             cross axis |
   +---------+---------+---------+                         |  main axis
   |  item 1 |  item 2 |  item 3 |                         |      |
   +---------+---------+---------+                         v      v
   cross axis  |                                  +-----------+
               v                                  |  item 1   |
                                                  +-----------+
                                                  |  item 2   |
                                                  +-----------+
```

*Key: the **main axis** is the direction items flow in. The **cross axis** runs across it. Flipping `flex-direction` swaps them, so "horizontal" and "vertical" are not the right words; "main" and "cross" are.*

| On the container | What it does |
|---|---|
| `flex-direction` | `row` or `column`: sets the main axis |
| `justify-content` | places items **along the main axis**: `flex-start`, `center`, `flex-end`, `space-between` |
| `align-items` | places items **across the cross axis**: `stretch` (the default), `center`, `flex-start`, `flex-end` |
| `gap` | the space between items (use this instead of margins on each item) |
| `flex-wrap` | `nowrap` (the default) or `wrap`: may items drop onto a new line? |

| On an item | What it does |
|---|---|
| `flex-grow` | how much of the *spare* space it takes (0 = none) |
| `flex-shrink` | how much it gives up when there is *too little* space (0 = never shrink) |
| `flex-basis` | its starting size before sharing (`auto` = its normal size) |
| `flex` | the shorthand for those three, in that order |
| `align-self` | overrides `align-items` for this one item |
| `margin-left: auto` | soaks up all the spare space on its left, pushing the item to the right |

The `flex` shorthand has a few forms worth knowing (from MDN):

| You write | It means | In plain words |
|---|---|---|
| `flex: 1` | `1 1 0%` | share the spare space equally; start from zero |
| `flex: auto` | `1 1 auto` | start from my normal size, then grow and shrink |
| `flex: none` | `0 0 auto` | stay my normal size, never grow or shrink |
| (the default) | `0 1 auto` | normal size, may shrink, never grows |

Here is the header fix. The logo stays on the left, the links sit next to it, and the Order button is pushed to the far right by the auto margin. If the space is too small, the links wrap instead of crushing:

```css
.site-header {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.75rem 1.5rem;     /* row gap, column gap */
  padding: 0.75rem 1rem;
}
.site-header nav ul { display: flex; flex-wrap: wrap; gap: 1rem; list-style: none; margin: 0; padding: 0; }
.site-header .order { margin-left: auto; }   /* pushes the button to the right */
```

**In real life:** the same tool is behind the chat composer in a messaging app: a text box and a Send button on one row. The text box gets `flex: 1` so it fills the space, and the button keeps its own size.

Ahmad Shadeed, a well-known CSS author, uses exactly this input-plus-button pattern to explain `flex: 1`. Open-source chat components such as those in Nuxt UI (an open-source library of user interface components) are built from nested flex containers. In Corner Cup's header, the three-line wrap happened because the row had no `flex-wrap` and no `gap`, so every link squeezed and broke inside its own box.

**Try it.** Put these rules in `style.css`, open `index.html`, and use DevTools' device toolbar (Cmd+Shift+M) to drag the width down to 360. Watch the links wrap while the Order button stays on the right of its row.

**Watch out:** `justify-content` follows the *main* axis, so after you change to `flex-direction: column` it works vertically. That swap surprises everyone once.

**Where it is used:** navigation bars, toolbars, button groups, the inside of a card (icon, text, action) and chat composers.

**When not to use it:** do not use Flexbox to build a whole page of columns whose rows must line up. That is Grid's job (Part 4).

**Interview angle:** "What is the difference between `justify-content` and `align-items`?" (The first places items along the main axis, the second across it.) "Why is `gap` better than margins between items?" (It adds space only *between* items, so there is no extra space at the ends and no special case for the last one.) "What changes when you set `flex-direction: column`?" (The main and cross axes swap, so `justify-content` now works vertically.)

## 3.2 Centring, and the `min-width: 0` trap

**Centring** a box inside another is the layout question everyone asks first. There are several ways, and they suit different cases:

| Method | Code | Best for |
|---|---|---|
| Flexbox | `display: flex; justify-content: center; align-items: center;` | centring one or a few items |
| Grid | `display: grid; place-items: center;` | centring one item with the least code |
| auto margins | `margin: auto` on a flex or grid item | centring a single child |
| text alignment | `text-align: center` | centring text and inline items only |
| the old trick | `position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%)` | legacy code you will still meet |

Now the trap that wastes hours. A flex item will not shrink **below the size of its content**. This is deliberate: the specification's author has explained that it is usually what you want, because otherwise buttons would crush their own text. The cost is that an item whose content **cannot wrap** refuses to shrink, and it pushes everything else out of the row. Content that cannot wrap is text with `white-space: nowrap` (which you need for an ellipsis), a very long word with no break points, or a wide image. Text that has spaces or hyphens simply wraps and causes no trouble. There are two cures. `min-width: 0` says "you may shrink below your content". `overflow: hidden` also removes the minimum, because an item that clips its content can safely be smaller than it. Measured in Chrome, either one is enough on its own:

```
   before: the text cannot wrap, so the item will not shrink
   +----------------------------------------+
   | ORDER20261129000710CinnamonOatFlatWhiteSaltedCaramel   Done  <-- pushed past the edge
   +----------------------------------------+

   after: min-width: 0 (and the text clipped)
   +----------------------------------------+
   | ORDER2026112900071...                         Done |   <-- both fit
   +----------------------------------------+
```

```css
.order-row { display: flex; gap: 0.5rem; }
.order-row .title {
  flex: 1;
  min-width: 0;                /* may shrink below its content */
  overflow: hidden;            /* clip what does not fit (this alone also removes the minimum) */
  white-space: nowrap;
  text-overflow: ellipsis;     /* now the ellipsis from 2.3 works */
}
```

**In real life:** this is Dev's board. Each order is a row with the order name and a "Done" button. One order has a long name that is set not to wrap, and without `min-width: 0` (or `overflow: hidden`) the row gets wider than the screen and the "Done" button is pushed off to the right where Dev cannot reach it. Adding `min-width: 0` and the ellipsis keeps every button on screen.

The same trap shows up in a column as `min-height: 0`, and you will meet it in Part 5.

**Watch out:** you have to tell the *item* it may shrink. Either `min-width: 0` or any `overflow` other than `visible` does it. Use `min-width: 0` alone when you do not want clipping (the text then spills visibly), and `overflow: hidden` with the ellipsis when you do.

**Interview angle:** "What does `flex: 1` mean?" (`1 1 0%`: share spare space equally.) "Why `min-width: 0`?" (the automatic minimum is the content's size.)

**Where it is used:** centring a login box, an empty-state message or a loading spinner; and truncating titles in rows that have an action beside them, such as file lists, message lists and order boards.

**When not to use it:** do not centre long paragraphs with `text-align: center`, because they are hard to read. Do not add `min-width: 0` to every flex item "just in case", since that can hide a real overflow problem. Do not clip text that people must read in full.

**Try it.**
1. Centre the hero. Add `.hero { display: flex; flex-direction: column; align-items: center; text-align: center; }`. Change `align-items` to `flex-start`, then `flex-end`, and watch where the heading, text and button go.
2. See the trap yourself. Save this as `trap.html` and open it:

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>The minimum-size trap</title>
<style>
  * { box-sizing: border-box; }
  body { font-family: system-ui, sans-serif; padding: 1rem; }
  .row { display: flex; gap: 0.5rem; width: 320px; border: 1px solid #999; margin-bottom: 1rem; }
  .title { flex: 1; white-space: nowrap; }
  .b .title { min-width: 0; }
  .c .title { overflow: hidden; text-overflow: ellipsis; }
  button { flex: none; }
</style>
</head>
<body>
  <p>A: nothing extra. B: min-width: 0. C: overflow: hidden with an ellipsis.</p>
  <div class="row a"><span class="title">ORDER20261129000710CinnamonOatFlatWhiteSaltedCaramel</span><button>Done</button></div>
  <div class="row b"><span class="title">ORDER20261129000710CinnamonOatFlatWhiteSaltedCaramel</span><button>Done</button></div>
  <div class="row c"><span class="title">ORDER20261129000710CinnamonOatFlatWhiteSaltedCaramel</span><button>Done</button></div>
</body>
</html>
```

In row A the title will not shrink, so it grows wider than the whole row and pushes the **Done** button out of the 320 px row. (For this string it measured 466 px on our test machine; your number depends on your font.) In row B it shrinks, but the text spills over the button. In row C it shrinks and shows an ellipsis. (We measured these results in Chrome.)

**What we know now:** The header wraps neatly because it is a flex container with `flex-wrap`, `gap` and an auto margin. We also know why a flex item can refuse to shrink and how to allow it. Flexbox handles one line at a time.

**Next question:** The fourth screenshot is the menu. On Priya's tablet the cards sit in one long column with huge gaps beside them.

The menu needs rows *and* columns that line up, and a number of columns that changes with the screen. Flexbox is not the right tool. What is?

---

# Part 4 - The menu with the gaps

**Where we are:** The header is tidy. Now the menu gallery: one card per drink, which should be one column on a phone and more columns as the screen gets wider. We need a tool that works in rows and columns at the same time. That tool is Grid.

Like Part 3, this part will run longer than its plan budget.

## 4.1 Grid: rows and columns together

**Grid** (the grid layout) places the children of one element into a table of rows and columns that you define. You turn it on with `display: grid`. The container defines **tracks** (a track is one row or one column), separated by **lines**, and the spaces where a row and a column cross are **cells**. Items go into cells, or span several.

```
   column lines   1          2          3          4
                  |          |          |          |
   row line 1 --- +----------+----------+----------+
                  |  cell    |  cell    |  cell    |   <- row track 1
   row line 2 --- +----------+----------+----------+
                  |  cell    |  cell    |  cell    |   <- row track 2
   row line 3 --- +----------+----------+----------+
                   ^ column   ^ column   ^ column
                   track 1    track 2    track 3
```

| Property | What it does |
|---|---|
| `grid-template-columns` | defines the column tracks, for example `240px 1fr` |
| `grid-template-rows` | defines the row tracks |
| `fr` | a **fraction of the leftover space**: `1fr 2fr` gives a third and two thirds |
| `repeat(3, 1fr)` | three equal columns, written short |
| `minmax(min, max)` | a track no smaller than `min` and no bigger than `max` |
| `gap` | the space between tracks |
| `grid-column: 1 / -1` | place an item from the first line to the last (it spans every column) |
| `grid-column: span 2` | make an item two tracks wide |
| `grid-template-areas` | name regions in the layout, as a drawing in text |
| `place-items` | align items inside their cells (`center` centres them both ways) |

`grid-template-areas` lets you draw a page shell almost like a picture:

```css
.shell {
  display: grid;
  grid-template-columns: 220px 1fr;
  grid-template-rows: auto 1fr;
  grid-template-areas:
    "top  top"
    "side main";
  gap: 0;
}
.topbar  { grid-area: top; }
.sidebar { grid-area: side; }
.board   { grid-area: main; }
```

**In real life:** Dev's staff board is a page shell: a top bar across the whole width, a sidebar on the left, and the order list on the right. Header, sidebar and content must line up in true columns and rows, and that is why this is a Grid. Likewise, a price list where the prices must line up down a column, or a sign-in form with labels in one column and fields in the next, are Grid jobs, because the rows must line up across items.

**Watch out:** an `fr` track is really "at least the size of its content, then a fraction". That "at least" will bite us in Part 5, in both directions: a row can grow taller than the screen, and a column can grow wider than it.

**Where it is used:** page shells, dashboards of tiles, galleries, forms with aligned labels, and pricing tables whose rows must line up.

**When not to use it:** do not use Grid for a single row of buttons or a small toolbar, because Flexbox is shorter and adapts to its content. Do not build a grid just to space two items.

**Interview angle:** "What does `fr` mean?" (A share of the leftover space.) "What is the difference between `1fr` and `minmax(0, 1fr)`?" (`1fr` will not go below its content size; `minmax(0, 1fr)` will.) "What is `grid-template-areas` good for?" (Drawing a page layout as named regions, almost like a picture.) "How do you make one item span several columns?" (`grid-column: span 2`, or `1 / -1` for all of them.)

**Try it.**
1. Turn the gallery into a three-column grid: `.cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; }`. At a 1000 px window the columns are about 299 px each (measured on your styled page: 928 px of content, minus two 16 px gaps, divided by three).
2. Make the first card span the whole row: `.card:first-child { grid-column: 1 / -1; }`. It becomes 928 px wide, the full width of the gallery (measured).
3. Change the columns to `200px 1fr 2fr` and watch the widths: a fixed first column, then a third and two thirds of the rest (measured at 1000 px: 200, 232 and 464 px).
4. In the Elements tab, find the small **grid** badge next to `div.cards`. Click it, and DevTools overlays the grid lines on the page.

## 4.2 Responsive galleries with `auto-fit` and `minmax`

Here is the menu gallery in a single line that needs no screen-size rules:

```css
.cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 1rem;
}
```

Read it as: *"make as many columns as will fit if each is at least 220 px wide, and share any leftover room equally."* On a 360 px phone one column fits. Measured with a 1 rem page margin, you get two columns at 700 px and five at 1200 px. The page rearranges itself with no breakpoints.

`auto-fit` has a twin, `auto-fill`. Both count how many columns fit. The difference appears when there are **fewer cards than columns**:

```
   container wide enough for 5 columns, but only 3 cards

   auto-fill  (keeps the empty columns)
   +------+------+------+------+------+
   | card | card | card | (empty)     |     cards stay 220 px wide,
   +------+------+------+------+------+     empty tracks stay as gaps

   auto-fit   (collapses the empty columns)
   +-----------+-----------+-----------+
   |   card    |   card    |   card    |     the 3 cards stretch to fill
   +-----------+-----------+-----------+     the freed space
```

In the specification's words, `auto-fit` behaves like `auto-fill` except that, after the items are placed, any empty repeated tracks are collapsed.

**Two refinements.** First, grid items in a row stretch to the same height by default, so cards of unequal text length come out equal. To keep each card's Order button at the bottom, make the card itself a flex column and give the button `margin-top: auto`.

Second, a column that must be at least 220 px breaks on a 200 px screen. A safe version is `minmax(min(220px, 100%), 1fr)`, which never asks for more than the screen has.

```css
.card { display: flex; flex-direction: column; }
.card .order { margin-top: auto; }        /* pushes the button to the bottom of the card */
```

**In real life:** This is screenshot 4. Corner Cup's menu cards were each given a fixed width and left in the normal flow, so on a tablet they stacked in one column with a huge gap beside them, and on a phone they overflowed. With the `auto-fit` rule above, Priya's phone shows one column, a small tablet two, and your laptop several, from one line of CSS. With cards of different text lengths, every Order button lines up at the bottom, which Priya had asked for.

**Interview angle:** "`auto-fit` versus `auto-fill`?" (Both create as many tracks as fit; `auto-fit` collapses the empty ones so the items stretch.) "How do you make equal-height cards with aligned buttons?" (Grid stretches the cards; the card is a flex column; the button gets `margin-top: auto`.)

**Where it is used:** product lists, photo galleries, card grids on dashboards and documentation indexes.

**When not to use it:** do not use it when the columns must follow an exact design grid, or when cards need very different sizes (place those items explicitly instead). If you need exactly three columns at a certain width, write `repeat(3, 1fr)`.

**Try it.**
1. Replace the gallery rule with `.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem; }`. Drag the window from 1200 px down to 360 px and watch the columns change from four (measured at 1000 and 1200 px) to two (at 700 px) to one (at 360 px). (Add `.card { margin-bottom: 0; }` if the cards sit too far apart.)
2. Make the cards equal in height with aligned buttons: `.card { display: flex; flex-direction: column; }` and `.card .order { margin-top: auto; }`.
3. Delete four of the six cards in `index.html` and *predict* what `auto-fit` will do. Then change `auto-fit` to `auto-fill` and compare. (On your styled page at 1000 px we measured the two cards stretching to 456 px each with `auto-fit`, and staying 220 px each with `auto-fill`.)

**Watch out:** a column minimum bigger than the screen overflows it. `minmax(300px, 1fr)` on a 280 px phone is too wide, so write `minmax(min(300px, 100%), 1fr)`.

**What we know now:** The menu now works on every width because Grid builds the columns from a minimum card size, and `auto-fit` shares out the rest. We have two layout tools, each with a clear job.

**Next question:** We now have Flexbox and Grid, and sooner or later you will stop and ask which one to use for a given region. And there is a problem Dev reported that neither tool has solved yet: his order list will not scroll. How do you choose, and why won't a list scroll?

---

# Part 5 - The order list that will not scroll

**Where we are:** Menu and header work. Dev's complaint, screenshot 5, is that on the staff board the list of orders runs off the bottom of the screen and cannot be scrolled, so late orders are lost. Before fixing it we need a clear rule for choosing between our two tools, and then we need to understand how a region scrolls.

## 5.1 Which tool: Flexbox or Grid? (Decision Card 1)

**The question:** *Which layout tool do I use for this region of the screen?*

**Where each is used in real life.**
- **Flexbox:** navigation bars, toolbars, button groups, the inside of a card (icon, text and action), a chat composer (input and send), centring a sign-in box, and lists of tags that wrap.
- **Grid:** whole-page shells (header, sidebar, content, footer), dashboards of tiles, photo galleries, pricing tables whose rows must line up, and forms where labels and fields align in columns.

**Why you would choose each.**
- Flexbox lays items out along **one axis** and lets them negotiate the space (grow, shrink, wrap). It is **content-driven**: the items decide.
- Grid defines **rows and columns** and places items into them. It is **layout-driven**: you decide the structure first.

**How: the smallest example.** A Grid page shell with a Flexbox toolbar inside it. The spacer pushes Help to the right edge. The sidebar is a fixed 240 px track and the content takes the rest.

```html
<!-- file: layout-demo.html -->
<style>
  * { box-sizing: border-box; margin: 0; }
  .dashboard { display: grid; grid-template-columns: 240px 1fr; grid-template-rows: auto 1fr; min-height: 100vh; min-height: 100dvh; }
  .toolbar { grid-column: 1 / -1; display: flex; align-items: center; gap: .75rem; padding: .75rem; border-bottom: 1px solid #ccc; }
  .toolbar .spacer { flex: 1; }
  .sidebar { padding: 1rem; }
  .content { padding: 1rem; }
</style>
<div class="dashboard">
  <header class="toolbar"><strong>AgentDesk</strong><span class="spacer"></span><button id="help">Help</button></header>
  <nav class="sidebar">History</nav>
  <main class="content">Chat</main>
</div>
```

Notice the two height lines: `100dvh` is the real height on phones, and `100vh` is only a fallback (see 2.2).

| Option | Pros | Cons |
|---|---|---|
| Flexbox | Easy alignment and distribution; sizes follow content; perfect for components | Items in different rows do not line up; wrapping can surprise you |
| Grid | True two-dimensional control; named areas; `auto-fit` and `minmax` give responsive grids without screen-size rules | More planning up front; overkill for a simple row |

**When not to use it.**
- Do not use Grid for a single row of buttons.
- Do not fake a grid with wrapping Flexbox when columns must line up across rows.

**Rule of thumb:** one axis, use Flexbox. Rows **and** columns must line up, use Grid. They nest: **Grid for the page, Flexbox inside components.**

Here is how Corner Cup's regions come out:

| Region | Tool | Why |
|---|---|---|
| the header's row of links | Flexbox | one line, items share space |
| the menu gallery | Grid | rows and columns, count changes with width |
| the staff board's page shell | Grid | header, sidebar and content line up |
| the inside of a menu card (title, text, button) | Flexbox | one column of items, button at the bottom |
| the order row (name and Done button) | Flexbox | one line, the name takes the rest |
| the sign-in form (labels and fields) | Grid | two columns that line up |
| centring the sign-in popup | either | one item in the middle |

**In real life:** A teammate builds a pricing table with `flex-wrap: wrap` and card widths set by hand. It looks right until one price has a longer description, and then the rows no longer line up, because each Flexbox row sizes itself. Rebuilt as a Grid, the rows line up by construction. The reverse mistake is a Grid for the three buttons in a card footer: it works, but a Flexbox row is half the code and adapts to the button text.

**Interview angle:** "Flexbox or Grid for a nav bar, a gallery and a page shell?" (Flexbox, Grid, Grid, with Flexbox inside the shell's components.) "How would you justify the choice to a teammate?" (Name the axes: one axis that adapts to its content is Flexbox, and two axes that must line up is Grid.)

**Try it.** On paper, list five regions of the Corner Cup page: the header's links, the hero, the menu gallery, the inside of one card, and the footer. For each, write the tool you would use and one reason, using the table above. Then build the header with Flexbox and the gallery with Grid, and compare with your table. Then cover the **Tool** column of the decision table above, decide each region yourself, say why, and uncover it to compare.

**Watch out:** do not force one tool onto the whole page. Nesting is normal: Grid for the page, Flexbox inside each component. Do not use Grid for a single row of buttons, and do not fake columns with wrapping Flexbox.

## 5.2 Overflow, scroll containers and the height chain

**Overflow** is what happens when content is bigger than its box. The `overflow` property decides what to do:

| `overflow` | What the browser does |
|---|---|
| `visible` (the default) | the content spills outside the box |
| `hidden` | cuts the extra off, with no way to see it |
| `auto` | shows a scrollbar **only if needed** |
| `scroll` | always shows scrollbars |

An element with `overflow` other than `visible` becomes a **scroll container**. But there is a catch that explains Dev's bug. **A region can only scroll if its height is limited.** An element with no height limit simply grows to fit all its content, and there is nothing to scroll.

So the height has to be handed down from the top, link by link. This is the **height chain**:

```
   the window (visible height, e.g. 560 px)
        |
        v
   .shell        height: 100dvh                 <-- the limit starts here
        |
        v
   grid row      "1fr" = minmax(auto, 1fr)      <-- the trap: "auto" means as tall as its content
        |
        v
   .board        (fills that row)
        |
        v
   .orders       overflow: auto                 <-- the list that should scroll
```

Here is the trap. A grid track written `1fr` really means `minmax(auto, 1fr)`: its minimum is `auto`, which means "as big as its content" (a flex item has the same default, as in 3.2). So the row refuses to be shorter than the whole list, the list grows with it, nothing is ever limited, and the **whole page** scrolls instead, taking the header with it. Setting `overflow: auto` on `.orders` does not help while a link above it is still allowed to grow. The cure is to let that link shrink:

```css
.shell { display: grid; height: 100dvh; grid-template-columns: 220px minmax(0, 1fr); grid-template-rows: auto minmax(0, 1fr); }  /* not plain 1fr */
.board { display: flex; flex-direction: column; }
.orders { flex: 1; overflow-y: auto; }          /* the one scroller */
```

There are two spellings of the same cure, and either one is enough (both were measured in Chrome). Write the track as `minmax(0, 1fr)`, or keep `1fr` and put `min-height: 0` on the item that fills that row. You do not need both.

Notice the columns in the code too. A `1fr` column has the same hidden minimum in the *width* direction, so long text that cannot wrap can stretch it wider than a phone and make the page scroll sideways. That is why the columns are `minmax(0, 1fr)` as well. In a chain of *flex* items, such as a chat page with a header, a thread and a composer, there is no track to rewrite, so each flex item in the chain that is not the scroller needs `min-height: 0`.

This is not a bug that nobody noticed. The author of the Flexbox specification has explained that the content-based minimum was a deliberate trade-off: items that refuse to shrink below their content cause fewer surprises than content that silently overflows. The price is that you must say so when you *do* want a region to shrink and scroll.

**In real life:** This is the planted bug in your lab, and it is common in real products. Nuxt UI's chat component, an open-source library used with the Vercel AI (artificial intelligence) SDK (software development kit), sets `min-h-0` and `min-w-0` on the flex container that wraps the messages and gives the scrolling area `overflow-y-auto` and `flex-1`. A public bug report in another open-source agent project describes a sidebar with `flex: 1; overflow: auto` that would not scroll because its flex ancestors never reset the minimum.

On Corner Cup's board, with 30 orders, Dev scrolled the page and lost the header and the filter bar. With the chain fixed, only the list scrolls and the header stays.

**Try it.** In the lab you will fix a starter file where the list will not scroll. In DevTools, click each ancestor of the list and look in the **Computed** tab: the element that is as tall as all its content is the broken link in the chain.

**Watch out:** `overflow: hidden` on the list "fixes" the sideways spill by hiding it. That cuts off orders silently. Use `auto`.

**Interview angle:** "Why does a flex child refuse to scroll until `min-height: 0`?" (A flex item's minimum height is its content height by default, so it never gets smaller than its content, so it never needs to scroll. `min-height: 0` lets the height chain constrain it.)

**Where it is used:** chat windows, log viewers, order boards, side panels, and modals with a scrolling body and a fixed footer.

**When not to use it:** do not put a scroll area inside another scroll area on a phone if the page itself could simply scroll, because that is awkward to use. Do not use `overflow: hidden` to cover up a layout bug.

**What we know now:** To pick a layout tool, ask "one axis or two?" and remember to nest Grid for the page and Flexbox for components. For a region to scroll, a height limit must reach it through every ancestor, and each flex or grid item on the way needs `min-height: 0` (or `minmax(0, 1fr)`) so it can shrink. Dev's order list scrolls.

**Next question:** One screenshot is left, and it is about depth instead of size: the sign-in popup appears *behind* the page. Which element sits on top of which, and why does `z-index: 9999` sometimes do nothing?

---

# Part 6 - The popup behind the page

**Where we are:** Only the sixth screenshot remains: the sign-in popup is hidden behind the page. It is a problem about layers, not sizes. Then we close the story and see why none of the six problems showed up on your laptop.

## 6.1 Positioning and stacking

By default, elements sit in the **normal flow**, one after another. The `position` property takes an element out of it, in different ways:

| `position` | Behaviour |
|---|---|
| `static` (the default) | normal flow; `top`, `left` and `z-index` do nothing |
| `relative` | stays in the flow, can be nudged, and becomes the **anchor** for absolute children |
| `absolute` | taken out of the flow and placed against its nearest *positioned* ancestor (its **containing block**) |
| `fixed` | placed against the window, and stays there as you scroll |
| `sticky` | scrolls normally until it reaches a set edge, then sticks (a header that stays at the top) |

`inset: 0` is short for `top`, `right`, `bottom` and `left` all being 0. A common recipe for a popup backdrop is `position: fixed; inset: 0;`.

When elements overlap, `z-index` decides which is in front: a bigger number is nearer. But `z-index` works only inside a **stacking context**, which is an independent set of layers. A context is created by `position` together with a `z-index`, and also, which surprises people, by `opacity` less than 1, by `transform`, and by `filter`. A child can never escape its context: **the child's `z-index` only means something against its siblings inside the same context.**

```
   page (root stacking context)
   +-----------------------------------------------------------+
   |  sticky header      z-index: 10                            |  <-- on top of the cards
   |                                                            |
   |  menu card          transform: scale(1)  --> NEW CONTEXT   |
   |   +----------------------------------------------+         |
   |   |  sign-in popup   z-index: 9999               |         |
   |   |  (9999 only ranks inside the card's context) |         |
   |   +----------------------------------------------+         |
   +-----------------------------------------------------------+
   The whole card ranks as ONE layer, below the header (10).
   So the popup, trapped inside it, is behind the header.
```

**In real life:** This is screenshot 6. You wrapped the sign-in popup inside a menu card and gave the card `transform: scale(1)` for a hover effect. That `transform` created a new stacking context, so the popup's `z-index: 9999` ranks only *inside the card*. The card as a whole ranks below the header's `z-index: 10`, so the popup hides behind the page.

Raising the number does nothing. The fix is structural: put the popup as a direct child of `body` (or remove the transform), so it competes at the top level. (Modern browsers also offer the `<dialog>` element, whose modal form is drawn in a special top layer above everything, which you will use from Day 9.)

**Watch out:** if `z-index` seems to do nothing, stop raising the number. Look at the ancestors for `transform`, `opacity` below 1, or `position` with a `z-index`, and ask "which stacking context am I in?". Also note that a `transform` on an ancestor changes what `fixed` is attached to.

**Where it is used:** sticky headers, popups and dialogs, tooltips, dropdown menus, and badges pinned to a corner of a card (an absolute badge inside a relative card).

**When not to use it:** do not use `absolute` to lay out a whole page. Do not invent huge `z-index` numbers; keep a small, named scale such as 10, 20 and 30. Do not use `fixed` for something that should simply flow with the page.

**Try it.**
1. In `index.html`, add `<span class="badge">New</span>` as the first child of one `article`. Then add:

```css
.card { position: relative; }
.badge { position: absolute; top: 0.5rem; right: 0.5rem; background: #6b3f1d; color: #fff; padding: 0.1rem 0.5rem; border-radius: 999px; font-size: 0.8rem; }
.site-header { position: sticky; top: 0; background: #fff8ee; z-index: 10; }
```

2. Scroll the page. The header stays at the top (measured: its top edge stays at 0), and the badge sits 8 px from the card's top and right edges. Without `position: relative` on the card, the badge would be placed against the page instead.
3. Add `transform: scale(1)` to `.card`, then give the badge a `z-index` of 9999. Notice that a `z-index` still cannot lift it out of its card's stacking context.
4. Reproduce the popup problem from the picture above. Give the sticky header `z-index: 10`, put a popup with `z-index: 9999` inside a card, and overlap them. While the card has `transform: scale(1)` or an `opacity` below 1, the header covers the popup. Remove either one and the popup comes to the front.

**Interview angle:** "`static`, `relative`, `absolute`, `fixed` and `sticky`?" (See the table above.) "Why does `z-index` sometimes do nothing?" (The element is inside a stacking context, and its `z-index` only ranks within it.) "What creates a stacking context?" (`position` with a `z-index`, `opacity` below 1, `transform`, and `filter`, among others.)

## 6.2 Transitions, transforms and keyframes (working knowledge)

A **transition** animates a property smoothly from one value to another when it changes (for example on hover). A **transform** moves, scales or rotates an element *without* disturbing the layout around it. A **keyframes** animation runs through steps you name.

```css
.card {
  transition: transform 150ms ease, box-shadow 150ms ease;
}
.card:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 14px rgb(0 0 0 / 0.2);
}
@keyframes pulse { from { opacity: 1; } to { opacity: 0.4; } }
.badge { animation: pulse 1s ease-in-out infinite alternate; }
```

**In real life:** the menu card lifts by two pixels when the pointer is over it, so it feels clickable. Browsers can animate `transform` and `opacity` cheaply, while animating `width` or `top` makes the page re-lay itself out on every frame and can stutter on Priya's old phone. (Day 33 teaches motion properly.)

**Watch out:** `transition: all` animates things you did not mean to, and motion should never be the only way a state is shown. Some people turn animation off in their device settings, and a good page respects that (you will meet the setting tomorrow).

Here are three small patterns you will use all the time:

```css
/* a button that "presses" */
.btn { transition: background 150ms ease, transform 150ms ease; }
.btn:active { transform: scale(0.97); }

/* a loading spinner */
@keyframes spin { to { transform: rotate(360deg); } }
.spinner { width: 1.25rem; height: 1.25rem; border: 3px solid #d9c9b6; border-top-color: #6b3f1d; border-radius: 50%; animation: spin 1s linear infinite; }

/* cards that fade in */
@keyframes fade-in { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
.card { animation: fade-in 300ms ease both; }

/* respect people who turn animation off */
@media (prefers-reduced-motion: reduce) {
  .card { animation: none; }
  .spinner { animation: none; }
  .btn { transition: none; }
}
```

The `transition` shorthand reads: *which property, how long, which timing curve*. A **keyframes** block names the steps of an animation (`from` and `to`, or percentages), and `animation` plays it: *name, duration, timing, repeat*. The value `both` keeps the first step before the animation starts and the last step after it ends. The `@media (prefers-reduced-motion: reduce)` block applies only when the person has asked their device to reduce motion.

**Try it.**
1. Add the `.btn` rules. Click and hold a button (the `:active` state): it shrinks slightly. Release it.
2. Add `<span class="spinner"></span>` next to "Place order" and the spinner rules, and watch it turn.
3. Add the `fade-in` rule and reload. The cards slide up as they appear.
4. On a Mac, turn on **Reduce motion** in the Accessibility settings and reload. The fade-in and the spinner stop.

**Where it is used:** hover and press feedback on buttons, loading spinners and skeleton loaders, menus and panels that slide in, and the entrance of a page. (Day 33 covers motion in depth.)

**Interview angle:** "Which properties are cheap to animate, and why?" (`transform` and `opacity`, because the browser can animate them without re-laying out the page.) "What is `prefers-reduced-motion`?" (A setting from the person's device that a page should respect by removing non-essential motion.)

## 6.3 What is new in CSS (just be aware)

Several newer tools are now ready for normal use. Google's web.dev Baseline reports, which track when features work in all major browsers, say that **`:has()`**, **container queries** and **subgrid** all became "Widely available" in June 2026.

| Tool | One line | Where it would help Corner Cup |
|---|---|---|
| `@layer` (cascade layers) | lets you put whole stylesheets in lower or higher layers so *layer order beats specificity* | put the old site's `old.css` in a low layer, so your `.btn` wins over its `#checkout .btn` without `!important` |
| `:has()` | selects an element based on what it contains | highlight a menu card that contains an out-of-stock label |
| container queries | change a component's style based on its container's width, not the window's | the same card looks right in a narrow sidebar or a wide page |
| subgrid | lets a nested grid reuse its parent's tracks | card titles and prices line up across cards |
| logical properties | `margin-inline`, `padding-block` instead of left/right and top/bottom | right-to-left languages like Arabic work with no changes |

**In real life:** The blue-button fight from 1.2 ends cleanly with layers. You place the old site's `old.css` in a low layer, and your `style.css` in a higher one, and your plain `.btn { background: brown; }` wins even though the old rule has an id selector. The reason is that layer order is decided *before* specificity is even compared. Nobody had to write `!important`.

A few of them in code (the layer, `:has()` and container-query lines were tested in Chrome):

```css
@layer legacy, site;                           /* a later layer wins, whatever the specificity */
.card:has(.sold-out) { border-color: #999; }   /* style a card by what it contains */
.cards { container-type: inline-size; }        /* let children react to this box's width */
@container (min-width: 480px) { .card { flex-direction: row; } }
.card { padding-block: 1rem; padding-inline: 1.5rem; }   /* top and bottom, then left and right */
```

Here is each tool in one short snippet. They all ran in Chrome; the notes say what we saw:

```css
/* @layer: a later layer beats an earlier one, whatever the specificity */
@layer legacy, site;
@layer site { .order { background: #6b3f1d; } }

/* :has(): style a parent by what it contains */
.card:has(.sold-out) { border: 2px dashed #b3261e; }

/* container query: respond to the container's width, not the window's */
.cards { container-type: inline-size; }
@container (min-width: 40rem) { .card h3 { font-size: 1.5rem; } }

/* subgrid: cards share the parent's rows, so titles, text and buttons line up */
.cards .card { display: grid; grid-template-rows: subgrid; grid-row: span 4; }

/* logical properties: work in any writing direction */
.note { margin-inline: auto; padding-block: 1rem; }
```

What we saw: in the layer test the *later* layer won; the `:has()` rule drew a dashed border on a card containing a `.sold-out` element; in a 600 px container the title grew to 24 px; with `subgrid` the buttons of neighbouring cards sat at the same height; and `margin-inline: auto` centred a box.

**Watch out:** these tools are new enough that an older device may not support them. Priya's old phone is exactly that case, so check the support information for your audience (MDN and web.dev publish it), and design so that a missing feature leaves a plain but working page: a `:has()` rule that fails simply leaves the card looking normal.

**Where it is used:** container queries and `:has()` in component libraries; `subgrid` in card grids where titles and buttons must line up; `@layer` in design systems and when mixing third-party CSS with your own; logical properties on sites that must work in right-to-left languages.

**Try it.**
1. Add `<span class="sold-out">Sold out</span>` inside one card and add the `:has()` rule. Only that card changes.
2. Add the container rule and widen and narrow the window past the 40rem line (640 px of gallery width). The card titles change size.
3. Put the gallery on `repeat(auto-fit, minmax(220px, 1fr))` (4.2), add the `subgrid` rule, and compare the buttons in a row with and without it.

**Interview angle:** "Why do cascade layers exist?" (To control which stylesheet wins without fighting over specificity.) "What is the difference between a media query and a container query?" (The window's width versus the container's width.) "What problem does `:has()` solve?" (Selecting a parent based on its children, which CSS could not do before.)

**What we know now:** The sixth screenshot was a stacking problem. A `transform` created a new stacking context, so the popup's high `z-index` only ranked inside the card. Moving the popup to the top level fixed it. We also met the newer tools that make some of the earlier fixes cleaner.

**The whole story:** Priya's six screenshots had six causes, and none of them showed on your laptop:

- The Order button stayed blue because an old rule with an id selector outscored yours in the cascade (1.2).
- The cards stuck out because `content-box` made each one 374 px on a 360 px phone (2.1).
- Dev's buttons hid under the toolbar because `100vh` is taller than the visible height on a phone (2.2).
- The header wrapped because a row of flex items had no `flex-wrap` and no `gap` (3.1).
- The menu gaps came from fixed widths where a Grid with `auto-fit` and `minmax` belonged (4.2).
- The order list would not scroll because one link in the height chain could not shrink (5.2).
- The popup hid behind the page because a `transform` made a stacking context (6.1).

On your wide, tall laptop screen every one of those happened to look fine. On a small screen, each one broke. **The page was the same; only the room was different.** Now you can predict which rule wins, build a layout with Flexbox or Grid and say why, and make the right region scroll.

---

# Hands-on lab (about 2 hours)

Use the starter folder `d2/start` (personal practice content only, nothing from work). The story continues: Priya wants Corner Cup's whole site styled today. The brief, with a clean-up checklist and what to hand in, is in `ASSIGNMENT.md`. The four layouts you build below are exactly where the exercises land, so you do each exercise **inside** the layout it belongs to, rather than doing two separate jobs.

## Setup (about 10 minutes)
1. Keep working in your `style.css` from Part 0. If you did not finish it, do Steps 2 to 8 now, so all four pages are linked to it. Open `start/index.html` by double-clicking it; you do not need a server.
2. Open the page with DevTools' device toolbar (Cmd+Shift+M) and test at **360 px** and **1440 px** wide.

## Warm-up: exercise E0 (about 15 minutes)
Do **E0** in `EXERCISES.md`. It checks the basics from Part 0 (elements, attributes, `div` and `span`, `class`, selectors and properties) on a fresh page, with no steps to follow.

## Layout 1: the nav bar with Flexbox (build, about 15 minutes)
On `index.html`, style the header so the logo, the links and the Order button sit in one row, wrap on a narrow screen, and have the Order button pushed to the right (3.1). Replace the `inline-block` nav rule from Part 0, Step 6 with Flexbox. Because all four pages share `style.css` and the same header, check that the change shows up on every page, not just the home page. Check at 360 px.

## Layout 2: the centred sign-in card (exercise E1, about 15 minutes)
Do **E1** in `EXERCISES.md` (a popup on a page of its own). Then do the same job on the real page: on `pages/login.html`, make `form.signin` a card (a maximum width, padding, border and rounded corners), centred in the page, with the labels and fields in two aligned columns using Grid. The form's children are label, input, label, input, button, so the button needs `grid-column: 1 / -1`.

## Layout 3: the menu card gallery with Grid (exercise M1, about 20 minutes)
Your `index.html` already has the six cards in `div.cards`, so do **M1** there: an `auto-fit` grid of cards with equal heights and Order buttons lined up at the bottom. (`M1` in `EXERCISES.md` also has the same six cards as a clean sandbox file.)

## Layout 4: the staff app shell, with the planted bug (exercise H1, about 40 minutes)
Do **H1**. The starter file contains the bug where the order list will not scroll. Find the broken link in the height chain with DevTools, fix it, then make the shell work on a phone.

## Pages tour (stretch, about 20 minutes)
Two pages still look plain. On `pages/menu.html`, give the table `border-collapse: collapse`, light borders, a striped look with `tbody tr:nth-child(even)`, and right-aligned prices with `td:last-child`. On `pages/recipe.html`, make `.recipe-body` a Grid so the image and the text sit side by side when there is room and stack when there is not, with no media query (use `auto-fit` and `minmax` from 4.2, written as `minmax(min(14rem, 100%), 1fr)`), and give the image `max-width: 100%` and `height: auto` so it never overflows a phone. Look closely at the top of the two columns: the browser gives `figure` a default margin of 16 px above and below and 40 px at the sides (measured), which leaves the image 16 px lower than the text. This is Part 0's browser default styles again, and `.recipe figure { margin: 0; }` fixes it.

## Finish (about 25 minutes)
Resize each page from 1440 px down to 320 px and back. Press Tab through each page and check the focus ring is visible. Write one sentence per region naming its layout tool and why (this is your done-when).

**Done when:** four layouts survive resizing, and you can name the layout tool for any region without hesitating.

---

# Where this fits in the Corner Cup platform

Corner Cup is not a practice page. Over the next 48 days it grows into a complete online coffee shop: customers order and track drinks, baristas run a live queue, managers run the back office, and an assistant answers questions about the business. The whole picture is in `NORTH_STAR.md`, and each day's place in it is in the day-by-day plan in the same folder.

**Today's increment.** Yesterday the site was four linked pages with no styling. After today the storefront looks right on a phone and on a laptop, and you have the first layout of the staff's order board. This is what each thing you built today becomes later:

| What you built today | What it becomes |
|---|---|
| one shared `style.css` for four pages | Day 3: mobile-first with a dark theme. Day 5: rebuilt in Tailwind. Day 6: a token file |
| the navigation bar | Day 9: a mobile menu with a button that opens and closes it |
| the drink gallery | Day 8: cart functions. Day 9: search. Day 14: drinks loaded from an API (an application programming interface, a way for one program to ask another for data) |
| the sign-in card | Day 9: a validated form. Day 24: real sign-in with sessions |
| the staff order board (the scroll bug) | Day 10: a drag-and-drop barista board. Day 15: live order status. Day 22: the staff console |
| the leftover `old.css` | Day 4: moved into a cascade layer, the clean fix |

Keep your finished folder tidy, because tomorrow's work starts from it.

---

# Check yourself (closed book, 20 minutes)

Say the answer out loud first, then check.

**1. What is the specificity of `#a .b:hover` versus `div p.b`, and which wins?**
`#a .b:hover` is 1 id, 2 classes (the class and the `:hover` pseudo-class), 0 types, so 1, 2, 0. `div p.b` is 0 ids, 1 class, 2 types, so 0, 1, 2. Compare left to right: the first has an id and the second has none, so **`#a .b:hover` wins.**

**2. Why does a flex child refuse to scroll until `min-height: 0`?**
A flex item's minimum size is, by default, its content's size, so it never gets smaller than its content and never needs to scroll. `min-height: 0` removes that minimum so the height limit can reach it. In a long chain, every flex or grid item between the limited height and the scroller needs it.

**3. When Grid, and when Flexbox?**
One axis (a row or column of items that share space) is Flexbox. Rows *and* columns that must line up is Grid. Nest them: Grid for the page, Flexbox inside components.

**4. Why is `100vh` wrong on a phone, and what replaces it?**
On a phone `vh` assumes the browser toolbars are hidden, so `100vh` is taller than the visible area while they show. `100dvh` follows the real visible height.

**5. What does `flex: 1` mean?**
`1 1 0%`: it may grow and shrink, and starts from zero, so spare space is shared equally.

**6. What is the difference between `auto-fit` and `auto-fill`?**
Both create as many tracks as fit. With fewer items than tracks, `auto-fill` keeps the empty tracks, while `auto-fit` collapses them so the items stretch.

**7. Why does `z-index: 9999` sometimes do nothing?**
The element is inside a stacking context (made by `transform`, `opacity` below 1, or `position` plus `z-index`), and its `z-index` only ranks within that context. Raise the *context's* position or move the element out of it.

**8. Two margins meet: 24 px below a heading and 16 px above a paragraph. What is the gap?**
24 px. The vertical margins collapse into the larger one.

**9. What is the difference between a `div` and a `span`?**
Both are blank containers with no meaning, there to give CSS something to grab. A `div` is a block: it starts a new line and takes the full width. A `span` is inline: it flows inside a line of text and ignores `width` and `height`.

**10. What is the difference between `class` and `id`?**
Many elements can share a class, and CSS picks them with a dot (`.card`). An id names one element only, and CSS picks it with a hash (`#checkout`). Style with classes. Keep ids for link targets.

**11. How do HTML and CSS connect, and in how many ways can you attach CSS?**
A selector in a CSS rule points at elements in the HTML tree, and the rule's declarations apply to every element it matches. You attach CSS three ways: an external file with `<link rel="stylesheet" href="style.css">` (the one to use), a `<style>` block, or an inline `style` attribute.

**12. You write `colour: red;` and `margin: 10;`. What happens?**
Nothing, and no error message. An unknown property is skipped, and a number without a unit is ignored in a page that starts with `<!doctype html>`. The Styles pane in DevTools marks both as invalid.

**13. What does `margin: 10px 20px` mean, and what does `margin: 0 auto` do?**
The first is 10 px top and bottom, and 20 px left and right. The second centres a block that has a set width, horizontally, by sharing the leftover space equally.

**14. Why do the headings take the page's colour and font from `body`, but a button does not take its font?**
Text properties such as `color`, `font-family` and `line-height` inherit from parent to child. Form controls such as buttons have their own default font, so they need `font: inherit`. Box properties such as `border` and `margin` never inherit.

**15. `pages/menu.html` must use `style.css`, which sits one folder up. What do you write, and why?**
`<link rel="stylesheet" href="../style.css">`. A relative path is written from the page that uses the file, and `..` means "the folder above". From `index.html`, next to `style.css`, the path is just `style.css`.

## The two classic mistakes

- **`height: 100vh` on mobile.** It is taller than the visible area. Use `100dvh`, with `100vh` only as a fallback.
- **Fixed pixel widths that break at small sizes.** Use `max-width`, percentages, relative units, and Grid or Flexbox.

And three more worth knowing: using `!important` to win an argument with the cascade; removing the focus outline instead of restyling it; and forgetting `min-height: 0` on a flex or grid item in a scrolling region.

---

# Where the facts come from

- Specificity: MDN https://developer.mozilla.org/en-US/docs/Web/CSS/Specificity and web.dev https://web.dev/learn/css/specificity
- Viewport units (`dvh`): https://web.dev/blog/viewport-units
- Baseline status of `:has()`, container queries and subgrid (June 2026): https://web.dev/blog/baseline-digest-jun-2026
- Margin collapsing: https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Box_Model/Mastering_margin_collapsing
- Stacking context: https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Positioning/Understanding_z-index/Stacking_context
- The `flex` shorthand: https://developer.mozilla.org/en-US/docs/Web/CSS/flex
- Flexbox minimum size, explained by the specification's author: https://lists.w3.org/Archives/Public/public-css-archive/2021Jun/0336.html
- Contrast: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html and https://webaim.org/articles/contrast/
- Flexbox examples by Ahmad Shadeed: https://ishadeed.com/article/css-flex-property
- Tailwind CSS Preflight (the `box-sizing` reset): https://tailwindcss.com/docs/preflight
- Nuxt UI chat components (a real chat layout): https://ui3.nuxt.com/components/chat-palette

The contrast numbers in 1.3 were computed with the WCAG formula. The browser behaviour shown in the diagrams follows the specifications listed above.

---

# Glossary

Every term this lesson introduced, in alphabetical order.

- **AA** (the usual middle level of WCAG conformance): the level most laws and standards require. First met in 1.3.
- **AI** (artificial intelligence): software that does tasks that normally need human judgement. First met in 5.2.
- **API** (application programming interface): a way for one program to ask another program for data. First met in the platform section.
- **CSS** (Cascading Style Sheets): the language that says how HTML looks and is laid out. First met in the opening.
- **DevTools** (developer tools): the inspection tools built into Chrome and Edge. First met in the opening.
- **DOM** (Document Object Model): the tree of elements the browser builds from your HTML. First met in 0.1.
- **HSL** (hue, saturation, lightness): a way to write a colour as an angle, a vividness and a lightness. First met in 1.3.
- **HTML** (HyperText Markup Language): the text that says what is on a page. First met in the opening.
- **MDN** (Mozilla Developer Network): a free reference for web technologies. First met in 1.2.
- **RGB** (red, green, blue): a way to write a colour as three numbers. First met in 1.3.
- **SDK** (software development kit): a bundle of code that helps you build on a service. First met in 5.2.
- **UI** (user interface): everything a person sees and uses on screen. First met in 3.1.
- **W3C** (World Wide Web Consortium): the group that publishes web standards. First met in 1.3.
- **WCAG** (Web Content Accessibility Guidelines): the standard for making web content usable by everyone. First met in 1.3.

Other words, in plain terms:

- **element**: one part of an HTML page: an opening tag, its content, and a closing tag. A **tag** is the `<p>` or `</p>` marker.
- **attribute**: extra information inside an opening tag, written `name="value"`, such as `href` or `class`.
- **nesting**, **parent**, **child**, **sibling**, **descendant**: elements inside elements; the outer element, the inner one, two inner ones side by side, and anything inside at any depth.
- **div** and **span**: a blank block container and a blank inline container.
- **block**, **inline**, **inline-block**: starts a new line and takes full width; flows inside a line of text; flows in a line but accepts width and height.
- **class** and **id**: a group name many elements can share; a unique name for one element.
- **rule**: a selector followed by declarations in curly braces.
- **shorthand**: one property that sets several things, such as `margin: 10px 20px`.
- **relative path**: a file location written from the page that uses it, such as `style.css` or `../style.css` (`..` means the folder above).
- **selector list**: several selectors separated by commas, sharing one rule.
- **browser default styles**: the look the browser gives a page before any of your CSS.
- **cascade**: the process the browser uses to pick one rule when several disagree.
- **specificity**: a score for how precisely a selector points at an element.
- **selector**: the part of a rule that says which elements it applies to.
- **declaration**: one `property: value` pair.
- **property** and **value**: what to change, and what to change it to.
- **inheritance**: a property passing from a parent to its children on its own.
- **custom property**: a named value, written `--name`, that you reuse with `var()`.
- **contrast ratio**: how different two colours' brightness is, such as 4.5 : 1.
- **pseudo-class**: a selector for a state or position, such as `:hover`.
- **pseudo-element**: a selector for a part of an element, such as `::before`.
- **box model**: the four layers of every box: content, padding, border and margin.
- **padding**: space inside the border. **border**: the line around the box. **margin**: space outside the box.
- **margin collapse**: two vertical margins merging into the larger one.
- **viewport**: the visible window area of the page.
- **rem** and **em**: lengths relative to the root font size and to the element's own font size.
- **font stack**: a list of fonts to try in order.
- **flex container** and **flex item**: the element with `display: flex`, and its direct children.
- **main axis** and **cross axis**: the direction items flow in, and the direction across it.
- **track**: one row or one column of a grid. **fr**: a fraction of the leftover space in a grid.
- **scroll container**: an element whose `overflow` is not `visible`.
- **height chain**: the series of ancestors that must pass a height limit down to a scrolling region.
- **stacking context**: an independent set of layers; a `z-index` only ranks inside its own.
- **containing block**: the ancestor an absolutely positioned element is placed against.
- **transition**, **transform**, **keyframes**: smooth change between values; moving or scaling without disturbing layout; a named series of animation steps.
