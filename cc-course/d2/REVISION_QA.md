# Day 2 - Revision questions and answers (CSS: the cascade, Flexbox and Grid)

**What this is:** every kind of question on Day 2, each with a full answer. Use it to revise, to memorise, and to prepare for interviews.

**How to use it:**
1. Read the question. **Answer it first**, aloud or in writing, without looking.
2. Then open the answer (click **Answer**) and compare. Mark the question in your journal: right, partly, or wrong.
3. Every wrong or partly-right one goes into `method/RECALL_BANK.md` for spaced recall.
4. Do this tonight, again in 3 days, and again in a week. By the third pass the answers should come without effort.

**The sections:** 1 definitions, 2 short questions, 3 conceptual questions, 4 long questions, 5 application questions, 6 predict the result, 7 debugging questions, 8 interview questions, 9 compare and choose, 10 memorise this. Every number here was measured on your starter site or computed with the WCAG formula during the Day 2 checks.

---

## 1. Definitions
One or two sentences each. Say the definition, then the example.

**1. Element**
<details><summary>Answer</summary>

One part of an HTML page: an opening tag, its content and a closing tag. Example: a link to the menu page with the text "Our menu".
</details>

**2. Attribute**
<details><summary>Answer</summary>

Extra information inside an opening tag, written as a name and a quoted value. Example: the `href` of a link, or the `class` of a card.
</details>

**3. The DOM (Document Object Model)**
<details><summary>Answer</summary>

The tree of elements the browser builds in memory from your HTML. CSS selectors and, later, JavaScript work on this tree, not on the text of the file.
</details>

**4. Block, inline and inline-block**
<details><summary>Answer</summary>

A **block** box starts on a new line and takes the full width (`div`, `p`, `h1`). An **inline** box flows inside text and ignores `width` and `height` (`span`, `a`). An **inline-block** flows inside text but accepts a size (a `button`).
</details>

**5. Class and id**
<details><summary>Answer</summary>

A **class** is a label many elements can share; CSS selects it with a dot (`.card`). An **id** must be unique on the page; CSS selects it with a hash (`#checkout`). Style with classes; keep ids for link targets.
</details>

**6. Rule, selector and declaration**
<details><summary>Answer</summary>

A **rule** is a selector followed by declarations in braces. The **selector** says which elements; each **declaration** is a property and a value ending in a semicolon.

```css
.order { background: #6b3f1d; color: white; }
```
</details>

**7. The cascade**
<details><summary>Answer</summary>

The algorithm that picks one value when several rules set the same property on one element. It decides in rounds: importance and origin, cascade layers, specificity, and finally the order in the source (the later rule wins a tie).
</details>

**8. Specificity**
<details><summary>Answer</summary>

A selector's score, written as three counts compared from left to right: ids, classes (with attribute selectors and pseudo-classes), types (with pseudo-elements). One id beats any number of classes.
</details>

**9. Inheritance**
<details><summary>Answer</summary>

Some properties pass from a parent to its children when the child has no value of its own. Text properties inherit (`color`, `font-family`, `line-height`); box properties never do (`margin`, `padding`, `border`, `background`).
</details>

**10. Custom property**
<details><summary>Answer</summary>

A named value you define once and reuse with `var()`. It cascades and inherits like any property, so a value set on `:root` is available everywhere.

```css
:root { --brand: #6b3f1d; }
.order { background: var(--brand); }
```
</details>

**11. Pseudo-class and pseudo-element**
<details><summary>Answer</summary>

A **pseudo-class** selects an element by state or position (`:hover`, `:focus-visible`, `:disabled`, `:first-child`). A **pseudo-element** selects a part of an element, or adds one (`::before`, `::after`, `::placeholder`).
</details>

**12. The box model**
<details><summary>Answer</summary>

Every element is a box of four layers, from the inside out: content, padding, border, margin.
</details>

**13. `box-sizing`**
<details><summary>Answer</summary>

Decides what `width` measures. With `content-box` (the default), `width` is the content only and padding and border are added. With `border-box`, `width` includes padding and border.
</details>

**14. Margin collapse**
<details><summary>Answer</summary>

Two vertical margins that meet merge into one, the size of the larger. It happens between siblings, between a parent and its first or last child with nothing between them, and in empty blocks. It never happens to horizontal margins, or to flex items, grid items, floats or absolutely positioned boxes.
</details>

**15. `rem`, `em`, `dvh`, `ch`**
<details><summary>Answer</summary>

`rem` is relative to the root font size (16 px by default). `em` is relative to the element's own font size. `dvh` is 1% of the dynamic visible height of the window. `ch` is the width of the "0" character, used for reading width.
</details>

**16. Flex container, flex item, main axis, cross axis**
<details><summary>Answer</summary>

`display: flex` makes an element a **flex container**; its children become **flex items**. The **main axis** is the direction items are laid along (a row by default); the **cross axis** runs across it.
</details>

**17. Grid track and `fr`**
<details><summary>Answer</summary>

A **track** is a row or a column of a grid. `fr` is a fraction of the leftover space in the grid container.
</details>

**18. Scroll container**
<details><summary>Answer</summary>

An element whose `overflow` is anything other than `visible`. It clips its content and can scroll, but only if its size is limited.
</details>

**19. Stacking context**
<details><summary>Answer</summary>

A group of elements that is layered as one unit. `z-index` compares elements only inside the same context. It is created by a positioned element with a `z-index`, and also by `opacity` below 1, `transform` and `filter`, among others.
</details>

**20. Contrast ratio**
<details><summary>Answer</summary>

The brightness difference between text and its background, from 1 : 1 (none) to 21 : 1 (black on white). WCAG (Web Content Accessibility Guidelines) level AA asks 4.5 : 1 for normal text, and 3 : 1 for large text and for focus rings and controls.
</details>

---

## 2. Short questions
One line to one short paragraph.

**1. What does `..` mean in a path?**
<details><summary>Answer</summary>

"The folder above." From `pages/menu.html`, `..` is `start/`, so the stylesheet path is the one below.

```html
<link rel="stylesheet" href="../css/style.css">
```
</details>

**2. Name the three ways to attach CSS, and the one a site should use.**
<details><summary>Answer</summary>

An external file with a `link` element (use this: one file styles every page), a `style` block in the head (quick experiments), and an inline `style` attribute (avoid: no reuse, very hard to override).
</details>

**3. What is the specificity of `#checkout .btn`?**
<details><summary>Answer</summary>

(1, 1, 0): one id and one class.
</details>

**4. What does `:where()` add to specificity?**
<details><summary>Answer</summary>

Nothing: it is always (0, 0, 0). By contrast, `:is()` and `:not()` take the weight of their most specific argument.
</details>

**5. A card is 340 px wide, with 16 px padding and a 1 px border on each side, and default `box-sizing`. How wide is it?**
<details><summary>Answer</summary>

374 px (340 + 32 + 2). With `border-box` it is 340 px.
</details>

**6. Margins of 24 px and 16 px meet vertically. The gap?**
<details><summary>Answer</summary>

24 px: they collapse into the larger one.
</details>

**7. What does `flex: 1` mean in full?**
<details><summary>Answer</summary>

`flex: 1 1 0%`: it may grow, it may shrink, and it starts from zero, so spare space is shared equally.
</details>

**8. What is the default value of `flex`?**
<details><summary>Answer</summary>

`0 1 auto`: items do not grow, may shrink, and start from their content size.
</details>

**9. What does `margin: 0 auto` do?**
<details><summary>Answer</summary>

Zero margin top and bottom, and automatic margins left and right that share the leftover space, which centres a block that has a set width. A 300 px box in a 1000 px page sat at left 350 (measured).
</details>

**10. Why does a page need `<!doctype html>` as its first line?**
<details><summary>Answer</summary>

Without it the browser uses the old **quirks mode**, where invalid CSS such as a unitless margin is accepted (a `div` given `margin: 10` got 10 px, measured). With it, the browser follows the standards.
</details>

**11. How do you write a fallback for `100dvh`?**
<details><summary>Answer</summary>

Write the old value first and the new one second; a browser that does not know `dvh` keeps the first line.

```css
.shell { height: 100vh; height: 100dvh; }
```
</details>

**12. Which two properties are cheap to animate?**
<details><summary>Answer</summary>

`transform` and `opacity`: the browser can change them without laying the page out again.
</details>

**13. What does `:target` match?**
<details><summary>Answer</summary>

The element whose id is in the address after `#`. It lets a link open a panel with no JavaScript (the C1 drawer).
</details>

**14. What colour does a border take if you give it no colour?**
<details><summary>Answer</summary>

`currentColor`: the element's text colour. That is how each C1 notice gets a left bar in its own tone with one shared rule.
</details>

**15. How do you truncate one line of text with "..."?**
<details><summary>Answer</summary>

All three declarations together (and, inside a flex item, `min-width: 0` as well):

```css
.title { overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
```
</details>

---

## 3. Conceptual questions
Why things work the way they do.

**1. Why did your later `.order` rule not beat the earlier `#checkout .btn` rule?**
<details><summary>Answer</summary>

Because the cascade looks at specificity **before** source order. `#checkout .btn` scores (1, 1, 0); `.order` scores (0, 1, 0). The id wins in the specificity round, so the order of the files is never consulted. Writing your rule later only helps when the specificity ties.
</details>

**2. Why do the headings inherit the brown text colour from `body`, but the buttons keep their own small font?**
<details><summary>Answer</summary>

`color` and `font-family` are inherited properties, and the headings have no colour of their own, so they take the parent's. A button does inherit too, but the browser's own stylesheet gives buttons an explicit font, and an explicit value on the element beats an inherited one. That is why the button rule needs `font: inherit`.
</details>

**3. Why is `border-box` the usual reset?**
<details><summary>Answer</summary>

Because with `content-box`, adding padding or a border silently makes a box wider than its `width`, and layouts break by a few pixels (374 instead of 340 px on a 360 px phone). With `border-box`, the width you write is the width you get. Tailwind's base stylesheet starts the same way.
</details>

**4. Why does a flex item refuse to shrink below its content?**
<details><summary>Answer</summary>

A flex item's automatic minimum size is its content size, on purpose, so that buttons and labels are never crushed. Content that cannot wrap (a long unbroken name, `white-space: nowrap`) then pushes the row wider. `min-width: 0` removes the minimum; `overflow: hidden` does too, because the minimum of a scroll container is zero.
</details>

**5. Why does `1fr` cause the scrolling bug in a grid?**
<details><summary>Answer</summary>

`1fr` really means `minmax(auto, 1fr)`: "at least as big as the content, then a share of the rest". A row written `1fr` therefore refuses to be shorter than all its orders, nothing is limited, and the page scrolls instead of the list. `minmax(0, 1fr)` removes that minimum.
</details>

**6. Why can a popup with `z-index: 9999` sit behind a header with `z-index: 10`?**
<details><summary>Answer</summary>

`z-index` ranks elements only inside their own stacking context. If the popup's ancestor has a `transform` (or `opacity` below 1, or a `filter`), that ancestor forms a context, and the whole ancestor, popup included, is ranked as one unit against the header. Inside, 9999 is irrelevant.
</details>

**7. Why is `100vh` wrong on a phone?**
<details><summary>Answer</summary>

`vh` is based on the window with the browser's toolbars hidden. While they show, `100vh` is taller than the visible area, so the bottom of the page (Dev's "Mark ready" row) hides under the toolbar. `dvh` follows the real visible height.
</details>

**8. Why does `auto-fit` make two cards stretch, while `auto-fill` keeps them narrow?**
<details><summary>Answer</summary>

Both create as many columns as fit. `auto-fill` keeps the empty columns as tracks, so two cards keep their minimum width; `auto-fit` collapses the empty tracks to zero, so the free space goes to the two cards. Measured at 1000 px: 456 px each with `auto-fit`, 220 px with `auto-fill`.
</details>

**9. Why does `:focus-visible` exist, when `:focus` already did?**
<details><summary>Answer</summary>

`:focus` also matches after a mouse click, so designers often removed the ring for everyone, and keyboard users lost it. `:focus-visible` shows the ring when the browser judges it is needed (keyboard use), so the ring can stay without bothering mouse users.
</details>

**10. Why does `overflow-x: auto` on a tab row break AgentDesk's -1 px margin trick?**
<details><summary>Answer</summary>

A scrolling element cannot scroll one axis and leave the other visible, so `overflow-x: auto` also makes `overflow-y` compute to `auto`. The -1 px overlap of each tab then sits outside the row's box and becomes a 1 px vertical scrollbar (measured). Drawing the row's line as an inset shadow keeps it inside the box.
</details>

---

## 4. Long questions
Answer in a few paragraphs, as you would explain to a colleague.

**1. Explain the cascade end to end, using the blue "Place order" button.**
<details><summary>Answer</summary>

When several rules set `background` on the button, the browser collects every rule that matches it and decides in rounds.

First, **importance and origin**: a declaration with `!important` beats a normal one, and author styles beat the browser's own defaults. None of the button rules use `!important`.

Second, **cascade layers**: styles in a later layer beat styles in an earlier one, and unlayered styles beat layered ones. There are no layers yet.

Third, **specificity**: `#checkout .btn` in `old.css` scores (1, 1, 0) and `.order` in your file scores (0, 1, 0). The id wins here, so the button stays blue, and the fourth round never runs.

Fourth, **source order**: only if two rules tie in specificity does the later one win. That is why the fix is a rule that ties and comes later:

```css
#checkout .btn { background: var(--brand); }
```

The alternative, `!important`, wins in round one, but then the next override also needs `!important`, and the stylesheet becomes a war nobody can predict. The clean long-term fix is cascade layers: put the old file in an earlier layer and your normal rule wins without any fight.
</details>

**2. Explain the box model, `box-sizing` and margin collapse, with numbers.**
<details><summary>Answer</summary>

Every box has content, padding, border and margin. With the default `content-box`, `width` sets the content only, so a card with `width: 340px`, 16 px padding and a 1 px border is 340 + 16 + 16 + 1 + 1 = 374 px wide. On a 360 px phone that is 14 px too wide, and the page scrolls sideways. With `border-box`, the 340 includes the padding and border, so the card is exactly 340 px. That is why every stylesheet starts with:

```css
*, *::before, *::after { box-sizing: border-box; }
```

Margins behave differently vertically: two vertical margins that touch collapse into the larger one, so a heading's 24 px bottom margin and a paragraph's 16 px top margin make a 24 px gap, not 40. A child's top margin can also escape through a parent that has no padding or border above it; a little padding on the parent stops it. Flex and grid items never collapse their margins, which is one reason layouts built with them are more predictable.
</details>

**3. Dev's order list will not scroll. Explain the height chain and how you fix it.**
<details><summary>Answer</summary>

A region scrolls only when its height is limited and the content is taller. The limit has to travel down every level from the window to the list: the shell is `100dvh` tall, its middle grid row should be "whatever is left", the board fills that row, and the list inside the board takes the rest and scrolls.

The break is usually a minimum. A grid row written `1fr` means `minmax(auto, 1fr)`, and `auto` means "at least as tall as the content". So the row grows to fit all thirty orders, the limit never reaches the list, and the whole page scrolls instead. The fix is to say "this row may shrink":

```css
.shell {
  display: grid;
  height: 100vh;
  height: 100dvh;
  grid-template-columns: 220px minmax(0, 1fr);
  grid-template-rows: auto minmax(0, 1fr);
}
.board  { display: flex; flex-direction: column; }
.orders { flex: 1; overflow-y: auto; }
```

In a chain of flex items, where there is no track to rewrite, each item between the limit and the scroller needs `min-height: 0` instead. To find the broken link, click upwards from the list in DevTools: the first ancestor that is as tall as all its content is the one that refuses to shrink.
</details>

**4. Flexbox or Grid: explain the decision and show both.**
<details><summary>Answer</summary>

Ask how many directions must line up. **One direction** (a row of links, a toolbar, the inside of a card): Flexbox. Items share the space along one line and wrap if allowed. **Two directions** (a page shell, a gallery, a form with aligned labels): Grid. Rows and columns line up by construction.

```css
/* Flexbox: a header with links and a button pushed to the far end */
.site-header { display: flex; flex-wrap: wrap; align-items: center; gap: 0.75rem 1.5rem; }
.site-header .order { margin-left: auto; }

/* Grid: a gallery with as many 220px columns as fit */
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(220px, 100%), 1fr)); gap: 1rem; }
```

The usual architecture nests them: **Grid for the page, Flexbox inside components**. The common mistakes are Grid for one row of buttons (more code, no benefit) and wrapping Flexbox for a price list whose columns must align (they drift as soon as one text is longer).
</details>

**5. Explain stacking contexts with the hidden sign-in popup.**
<details><summary>Answer</summary>

Elements are painted in layers, and `z-index` decides the order, but only among siblings inside the same **stacking context**. A context is created by a positioned element with a `z-index`, and also, less obviously, by `opacity` below 1, `transform` and `filter`.

The popup lived inside a card that had `transform: scale(1)` for a hover effect. That made the card a context. The popup's `z-index: 9999` then only ranked it above other things inside the card; the card as a whole was ranked against the header, whose `z-index: 10` placed it in front. Raising 9999 to any number changes nothing.

The fix is structural: move the popup out, as a direct child of `body`, or remove the property that created the context. When `z-index` "does nothing", stop raising the number and look up the ancestors for `transform`, `opacity` or `filter`.
</details>

**6. Design a button family that is easy to extend. What do you share, what varies, and which states do you style?**
<details><summary>Answer</summary>

Split it into what every copy shares and what varies. The shared part (shape, padding, font, cursor, transition, focus ring, disabled look) goes on one base class; each variant sets only its colours; each size sets only padding and font size. Adding a fifth variant is then one short rule. This is what AgentDesk's `Button.tsx` does with `cva`.

```css
.btn {
  display: inline-flex; align-items: center; justify-content: center; gap: 0.5rem;
  font: inherit; font-weight: 600; cursor: pointer; border: 1px solid transparent;
  border-radius: 8px; padding: 0.5rem 1rem; transition: background-color 150ms ease;
}
.btn:focus-visible { outline: 3px solid #1a73e8; outline-offset: 2px; }
.btn:disabled { opacity: 0.5; cursor: not-allowed; }
.btn-primary { background: #6b3f1d; color: #fff; }
.btn-primary:hover:not(:disabled) { background: #4f2d12; }
.btn-sm { padding: 0.25rem 0.75rem; font-size: 0.875rem; }
```

Style **every state**: hover, pressed, keyboard focus, disabled (which must not react to hover, because a hover change says "you can press me"), and loading. Then check every colour pair for 4.5 : 1 contrast.
</details>

---

## 5. Application questions
A real situation: what do you write, and why?

**1. Priya wants every brand colour changeable in one place. What do you do?**
<details><summary>Answer</summary>

Put the colours in custom properties on `:root`, and use `var()` everywhere. Changing one line then updates every use; dark mode (Day 3) becomes a second set of values for the same names.

```css
:root { --brand: #6b3f1d; --cream: #fff8ee; --ink: #2b1d12; }
.order { background: var(--brand); color: white; }
body { background: var(--cream); color: var(--ink); }
```
</details>

**2. The menu must show one column on a phone, two on a tablet and four on a laptop, with no media queries.**
<details><summary>Answer</summary>

One Grid rule with `auto-fit` and `minmax`. Measured on your page: 1 column at 360 px, 2 at 700 px, 4 at 1000 and 1200 px. The `min(220px, 100%)` stops the minimum from overflowing a screen narrower than 220 px.

```css
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(220px, 100%), 1fr)); gap: 1rem; }
```
</details>

**3. Every card's "Order" button must sit at the bottom, aligned across the row, whatever the text length.**
<details><summary>Answer</summary>

Grid already makes the cards in one row equally tall. Make each card a flex column, and give the button an automatic top margin, which absorbs the free space above it.

```css
.card { display: flex; flex-direction: column; }
.card .order { margin-top: auto; }
```
</details>

**4. A row holds a long order name and a "Done" button; on a phone the button is pushed off screen.**
<details><summary>Answer</summary>

The name's automatic minimum width is its content. Let it shrink and cut it with an ellipsis:

```css
.order-row { display: flex; gap: 0.5rem; }
.order-row .name { flex: 1; min-width: 0; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
```
</details>

**5. A side drawer must open from a link, with no JavaScript, and only its middle must scroll.**
<details><summary>Answer</summary>

Use `:target` to show it, `position: fixed` to place it, a flex column to stack header, body and footer, and `flex: 1` with `min-height: 0` on the body.

```css
.drawer-layer { display: none; }
.drawer-layer:target { display: block; }
.drawer { position: fixed; top: 0; right: 0; bottom: 0; width: 100%; max-width: 28rem; display: flex; flex-direction: column; }
.drawer-body { flex: 1; min-height: 0; overflow-y: auto; }
```

For a real product, add JavaScript for focus (move it in, keep it in, return it) and Escape; AgentDesk's `Drawer.tsx` does all four.
</details>

**6. A tab row with four tabs must work on a 360 px phone.**
<details><summary>Answer</summary>

Let the row scroll sideways by itself, and draw its line as an inset shadow so the current tab's line still sits on it:

```css
.tabs { display: flex; gap: 0.25rem; overflow-x: auto; box-shadow: inset 0 -1px 0 #d9c9b6; }
.tabs a { padding: 0.625rem 1rem; border-bottom: 2px solid transparent; white-space: nowrap; }
.tabs a[aria-current="page"] { border-bottom-color: #6b3f1d; }
```
</details>

**7. The header must stay at the top while the page scrolls.**
<details><summary>Answer</summary>

`position: sticky` with `top: 0`, a background so the content does not show through, and a `z-index` so it paints above the cards. Measured: its top stays at 0 after scrolling.

```css
.site-header { position: sticky; top: 0; background: var(--cream); z-index: 10; }
```
</details>

**8. Skeleton loaders pulse, but some users get dizzy from motion.**
<details><summary>Answer</summary>

Animate only `opacity`, and stop it for people who ask the system for reduced motion:

```css
.skeleton { animation: pulse 1.5s ease-in-out infinite; }
@keyframes pulse { 50% { opacity: 0.4; } }
@media (prefers-reduced-motion: reduce) { .skeleton { animation: none; } }
```
</details>

---

## 6. Predict the result
Predict first, then open the answer.

**1. Which colour is the button?**
```html
<section id="checkout"><button class="btn order">Place order</button></section>
```
```css
#checkout .btn { background: blue; }
.order { background: brown; }
button.order { background: green; }
```
<details><summary>Answer</summary>

**Blue.** The scores are (1, 1, 0), (0, 1, 0) and (0, 1, 1). The id rule wins on specificity, so the order of the rules does not matter.
</details>

**2. What happens to each declaration?**
```css
.a { colour: red; background: yellow; }
.b { color: red background: yellow; font-weight: 700; }
```
<details><summary>Answer</summary>

In `.a`, `colour` is not a property and is skipped; `background: yellow` applies. In `.b`, the missing semicolon joins the first two lines into one invalid value, so the colour is lost; `font-weight: 700` survives. CSS reports neither error, which is why the Styles pane is the first place to look.
</details>

**3. With `<!doctype html>`, what margin does each element get?**
```html
<div class="c">box</div>
<p class="c">paragraph</p>
```
```css
.c { margin: 10; }
```
<details><summary>Answer</summary>

The declaration has no unit, so it is ignored, and each element keeps the margin it would otherwise have: **0 on the `div`, 16 px on the paragraph** (the browser's default). Without the doctype, quirks mode accepts it, and the `div` gets 10 px.
</details>

**4. Where does the badge sit?**
```css
.card { position: relative; border: 1px solid #d9c9b6; }
.badge { position: absolute; top: 0.5rem; right: 0.5rem; }
```
<details><summary>Answer</summary>

8 px inside the card's border, so **9 px from its outer edge**: the offsets of an absolutely positioned element count from the inside of the containing block's border (measured).
</details>

**5. How wide is each column at a 1000 px window, on your styled page (main is 928 px of content)?**
```css
.cards { display: grid; grid-template-columns: 200px 1fr 2fr; gap: 1rem; }
```
<details><summary>Answer</summary>

**200, 232 and 464 px** (measured). The fixed 200 px and the two 16 px gaps come off first; the remaining 696 px is split into three equal fractions of 232, and the last column takes two of them.
</details>

**6. Does the "Done" button stay inside the 320 px box?**
```html
<div class="box"><div class="row"><span class="name">ORDER-2026-12-14-TABLE-7-CINNAMON-OAT-FLAT-WHITE</span><button>Done</button></div></div>
```
```css
.box { width: 320px; }
.row { display: flex; gap: 8px; }
.name { white-space: nowrap; }
```
<details><summary>Answer</summary>

**No.** The name cannot wrap and, as a flex item, will not shrink below its content, so it pushes the button past the box (on the test machine the name alone grew to about 466 px; the exact number depends on the font). Add `min-width: 0` to the name to let it shrink, or `overflow: hidden` with the ellipsis rule to clip it.
</details>

---

## 7. Debugging questions
What is wrong, how do you find it, how do you fix it?

**1. "My CSS does nothing at all on the menu page."**
<details><summary>Answer</summary>

Check the link's path first. From `pages/menu.html`, a path without `..` looks for `pages/css/style.css`, which does not exist. The DevTools **Network** tab shows the request with a 404. Fix:

```html
<link rel="stylesheet" href="../css/style.css">
```
</details>

**2. "One rule is ignored, but the file loads."**
<details><summary>Answer</summary>

Open the element in the Styles pane. If the declaration is **crossed out**, another rule won: compare specificity and order. If it is marked **invalid**, there is a typo or a missing unit; look at the line above it for a missing semicolon. If the rule is not listed at all, the selector does not match the element: check the class names, which are case-sensitive.
</details>

**3. "The page scrolls sideways on my phone."**
<details><summary>Answer</summary>

Something is wider than the screen. Common causes: a fixed width larger than the phone; `content-box` adding padding to a width; a long unbreakable word or a no-wrap row in a flex or grid item without `min-width: 0`; a grid minimum larger than the screen (`minmax(300px, 1fr)` on a 280 px phone). Find it by narrowing to 360 px and looking for the element whose right edge passes the screen; then apply the matching fix.
</details>

**4. "The list should scroll, but the whole page scrolls instead."**
<details><summary>Answer</summary>

A link in the height chain refuses to shrink. Click upwards from the list in DevTools; the first ancestor as tall as all its content is the broken link. Give its grid track `minmax(0, 1fr)`, or the flex item `min-height: 0`. Do not "fix" it with `overflow: hidden` on the list: that cuts orders off silently.
</details>

**5. "`z-index: 9999` and the popup is still behind."**
<details><summary>Answer</summary>

Stop raising the number. Look up the popup's ancestors for `transform`, `opacity` below 1 or `filter`: one of them created a stacking context that traps it. Move the popup to be a direct child of `body`, or remove that property.
</details>

---

## 8. Interview questions
Model answers: short, precise, with the trade-off.

**1. "What is CSS specificity, and how do you keep it under control in a large codebase?"**
<details><summary>Answer</summary>

Specificity is the score that decides between rules: ids, then classes and pseudo-classes, then types. To keep it low and flat: style with single classes, avoid ids in CSS and long descendant chains, never fight with `!important`, and use cascade layers to order whole groups of styles (base, components, utilities) so their order matters more than their weight. This is also why utility-first tools such as Tailwind work: nearly every rule is one class.
</details>

**2. "Explain the box model."**
<details><summary>Answer</summary>

Content, padding, border and margin from the inside out. The key practical point is `box-sizing`: by default `width` is the content only, so padding and border add to it; with `border-box` the width includes them, which makes layouts predictable. Vertical margins can collapse; flex and grid items never collapse theirs.
</details>

**3. "When do you use Flexbox and when Grid?"**
<details><summary>Answer</summary>

Flexbox for one direction, where items share space along a line; Grid for two directions, where rows and columns must align. In practice: Grid for the page and for galleries and forms, Flexbox inside components (toolbars, card contents, button groups).
</details>

**4. "How do you centre a div?"**
<details><summary>Answer</summary>

On the parent, Grid with `place-items: center`, or Flexbox with `justify-content` and `align-items` set to `center`. For one block with a set width in normal flow, `margin: 0 auto` centres it horizontally. Avoid absolute positioning with `top: 50%`, `left: 50%` and a transform for normal layout: it takes the box out of the flow and needs more code.

```css
.parent { display: grid; place-items: center; }
```
</details>

**5. "Why would a flex child not scroll?"**
<details><summary>Answer</summary>

Because a flex item's automatic minimum height is its content's height, so it never becomes shorter than its content and never needs to scroll. Give it `min-height: 0` (and every flex item between the sized ancestor and the scroller), or, in a grid, use `minmax(0, 1fr)` tracks.
</details>

**6. "What creates a stacking context, and why does it matter?"**
<details><summary>Answer</summary>

A positioned element with a `z-index`, and also `opacity` below 1, `transform`, `filter` and a few others. It matters because `z-index` only compares elements inside the same context: a child can never rise above its context's siblings, however large its number.
</details>

**7. "`vh` versus `dvh`?"**
<details><summary>Answer</summary>

`vh` assumes the mobile browser's toolbars are hidden, so `100vh` is taller than the visible area while they show. `dvh` follows the visible height as it changes. Use `dvh` with a `vh` fallback line for full-height layouts on phones.
</details>

**8. "`auto-fit` versus `auto-fill`?"**
<details><summary>Answer</summary>

Both create as many tracks as fit. With fewer items than tracks, `auto-fill` keeps the empty tracks (items stay at their minimum), and `auto-fit` collapses them (items stretch). For a gallery you usually want `auto-fit`.
</details>

**9. "How do you make a site accessible with CSS alone?"**
<details><summary>Answer</summary>

Contrast of at least 4.5 : 1 for text and 3 : 1 for focus rings and large text; a visible focus ring with `:focus-visible` and never `outline: none` without a replacement; nothing important that depends on hover only; motion that stops under `prefers-reduced-motion`; layouts that work at 360 px and when the user enlarges the text (use `rem`). Meaningful HTML underneath does the rest.
</details>

**10. "What is the difference between `opacity: 0.5` and a transparent background colour?"**
<details><summary>Answer</summary>

`opacity` fades the element and everything inside it, text and buttons included, and it creates a stacking context. A transparent colour such as `rgb(0 0 0 / 0.5)` fades only that background.
</details>

**11. "Design a button component. What states must it have?"**
<details><summary>Answer</summary>

Rest, hover, pressed, keyboard focus, disabled and, for actions that take time, loading. Variants share one base (shape, font, padding, focus ring, disabled look) and change only colours; sizes change only padding and font size. Disabled must not respond to hover; every colour pair must pass contrast.
</details>

**12. "Why might the -1 px margin trick for tab underlines break?"**
<details><summary>Answer</summary>

It pulls each tab 1 px over the row's border. If the row must scroll sideways (a phone), `overflow-x: auto` also forces `overflow-y: auto`, and the 1 px overlap becomes a vertical scrollbar. An inset `box-shadow` draws the line inside the box and works in both cases.
</details>

---

## 9. Compare and choose
Say when you would choose each, in one or two sentences.

**1. `rem` or `em`?**
<details><summary>Answer</summary>

`rem` for font sizes and spacing that should stay consistent and follow the user's text-size setting. `em` when something must grow with its own text, such as a button's padding; remember that `em` compounds when nested.
</details>

**2. `border` or `outline`?**
<details><summary>Answer</summary>

A `border` is part of the box and adds to its size in `content-box`. An `outline` is drawn outside, takes no space and is the focus ring. Use outlines for focus, borders for design.
</details>

**3. `:focus` or `:focus-visible`?**
<details><summary>Answer</summary>

`:focus-visible` for the visible ring (keyboard users get it, mouse clicks do not). `:focus` for anything that must apply on every focus, mouse included.
</details>

**4. `!important` or a matching selector?**
<details><summary>Answer</summary>

A matching selector that ties in specificity and comes later, or cascade layers. `!important` only for a deliberate utility (a "hidden" helper) or a commented emergency override.
</details>

**5. `minmax(0, 1fr)` or `min-height: 0`?**
<details><summary>Answer</summary>

The same cure, spelled two ways: `minmax(0, 1fr)` on the grid track, or `min-height: 0` (or `min-width: 0`) on the item. In a flex chain only the item form exists.
</details>

**6. The -1 px margin or an inset shadow for a tab underline?**
<details><summary>Answer</summary>

The margin trick when the tab row always fits; the inset shadow when the row may scroll sideways.
</details>

**7. A `:target` drawer or a JavaScript drawer?**
<details><summary>Answer</summary>

`:target` for a layout prototype or a page without JavaScript. A real product needs JavaScript (or the native `dialog` element) for focus moving in, staying in, Escape and focus returning.
</details>

---

## 10. Memorise this
One screen. Read it until you can say every line without looking.

```text
Specificity            ids, classes, types; one id beats any number of classes
Cascade rounds         importance and origin -> layers -> specificity -> source order
Box                    content -> padding -> border -> margin
content-box            340 + 2 x 16 + 2 x 1 = 374 px     border-box = 340 px
Margin collapse        24 and 16 meet vertically -> 24 px gap
flex: 1                1 1 0%          default flex: 0 1 auto
Flex trap              flex item minimum = content; cure min-width: 0 (or overflow: hidden)
Grid trap              1fr = minmax(auto, 1fr); cure minmax(0, 1fr) or min-height: 0
auto-fit vs auto-fill  two cards at 1000 px: 456 px vs 220 px
Gallery columns        1 at 360, 2 at 700, 4 at 1000 and 1200 px
Units                  rem = root (16 px); em = own font; dvh = visible height; ch = "0" width
100vh                  too tall on phones while toolbars show; use 100dvh with a vh fallback
Stacking context       positioned + z-index, opacity < 1, transform, filter
Absolute offsets       counted from inside the border (badge: 8 px inside, 9 px outside)
Contrast (AA)          4.5 : 1 text; 3 : 1 large text, focus rings, controls
Measured contrast      brown on cream 8.46; white on brown 8.92; #999 on white 2.85 (fails)
Cheap to animate       transform and opacity
overflow-x: auto       forces overflow-y: auto
Flexbox or Grid        one direction -> Flexbox; rows and columns -> Grid
```
