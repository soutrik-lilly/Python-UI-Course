# Day 2 - Solutions

> **Terms in this file** (CSS, UI, DevTools and so on) are explained in the **Glossary at the end of `LESSON.md`**.

**The solution gate (`method/RUNBOOK.md`, section 4): open an answer only after 25 minutes of honest work on that exercise, note in your journal what you tried and where you were stuck, and rewrite the solution from memory the next day.** For each exercise: how to think about it, the answer (a copy-ready `<style>` block to replace the one in your starter), a different way to do it, short answers to the interview questions, and the common wrong answers. The answers show *how to reason*; do not memorise them. The answers to the lesson's "Check yourself" are at the end.

---

## E0 - Coffee of the day: a first page from nothing

**How to think.** Start from the *tree*, not the colours. The page is one `main`, holding one `article`, holding a heading, three paragraphs and a button. Two of the paragraphs have a word or number that needs its own style (the origin and the amount), and that is exactly what `span` is for: a small piece of text inside a sentence. No `div` is needed, because every part has a meaning already (`main`, `article`, `h1`, `p`, `button`). Then go through the CSS list one rule at a time, reload after each, and check it in the Styles pane.

**Answer: `e0.html`.**

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Coffee of the day</title>
  <link rel="stylesheet" href="e0.css">
</head>
<body>
  <main>
    <article class="special" id="special">
      <h1>Coffee of the day</h1>
      <p>From <span class="origin">Ethiopia Yirgacheffe</span></p>
      <p class="notes">Blueberry, jasmine and a clean, tea-like finish.</p>
      <p class="price">Only <span class="amount">4.20</span></p>
      <button class="btn" type="button">Order</button>
    </article>
  </main>
</body>
</html>
```

**Answer: `e0.css`.**

```css
*, *::before, *::after { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, sans-serif; line-height: 1.5; color: #2b1d12; background: #fff8ee; }
main { padding: 2rem 1rem; }
.special {
  max-width: 24rem;
  margin: 0 auto;
  padding: 1.5rem;
  background: #fff;
  border: 1px solid #d9c9b6;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgb(0 0 0 / 0.15);
}
h1 { color: #6b3f1d; line-height: 1.2; }
.origin { font-weight: 700; }
.amount { font-weight: 700; font-size: 1.5rem; }
.btn { font: inherit; cursor: pointer; border: 0; border-radius: 8px; padding: 0.6rem 1rem; background: #6b3f1d; color: #fff; }
.btn:hover { background: #4f2d12; }
```

**Why it works.**
- `.special` is a block, so it fills the width of `main` up to its `max-width` of 24 rem (384 px). `margin: 0 auto` then splits the leftover space equally on both sides, which centres it. That trick needs a block with a limited width.
- `font: inherit` on `.btn` is needed because buttons do not take the page font on their own.
- Selecting with `.special` (a class) means a second card with the same class gets the same style for free. An id is for one element only.
- The text colours pass the 4.5 : 1 rule: brown on white and white on brown both come out above 8 : 1.

**A different way.** Use `width: min(24rem, 100%)` with `margin-inline: auto`. It centres in the same way and also never exceeds the screen. Both are fine; the version above is the simplest.

**Interview answers.**
- *`div` versus `span`:* both are blank containers with no meaning. A `div` is a block, so it starts a new line and takes the full width. A `span` is inline, so it flows inside a line of text. This page used `span` for the origin and the amount, because they sit inside sentences. It needed no `div`, because every other part already has a meaningful element.
- *`class` versus `id`:* many elements can share a class, and only one element can have a given id. Style with classes. The `id="special"` is only a link target here, for example `href="#special"`.
- *What `margin: 0 auto` needs:* a block-level box whose width is less than its container's width (set by `width` or `max-width`). Auto margins then share the leftover space.
- *What inherited:* `color`, `font-family` and `line-height` passed from `body` to the headings and paragraphs. The button did not take the font on its own (hence `font: inherit`), and `background`, `margin`, `padding` and `border` never inherit.
- *If `e0.css` fails to load:* the browser shows the page with its default styles: black serif text, a grey button, no card. It is plain, but it is readable and the button works, because the HTML is meaningful.

**Extra challenge answer.** A second `article` with the class `special` gets the full style with no new CSS. If the rules had used `#special`, the second card would be unstyled, and two elements with the same id would be invalid HTML. For the currency sign, the rule below works, but text added with `content:` is not reliably read by every screen reader, so a price that people must hear should be in the HTML itself.
```css
.amount::before { content: "$"; }
```

**Common wrong answers.** Using a `div` for the price instead of a `span` (it breaks the sentence onto a new line); selecting `#special`; setting `width: 24rem` instead of `max-width` (the card then overflows a 320 px phone); forgetting `font: inherit` so the button looks different; and writing `margin: 0 auto` on the `span`s.

---

## E1 - The sign-in popup stuck in the corner

**How to think.** The thing doing the centring is always the **container**, not the item being centred. The backdrop covers the whole screen and holds one child, so make the backdrop a flex container (or a grid container) and let it place its child. For the width, you want "320 px, but never wider than the screen minus a gap", which is `min()`.

**Answer 1: Flexbox.**

```css
* { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, sans-serif; }
.backdrop {
  position: fixed; inset: 0; background: rgb(0 0 0 / 0.5);
  display: flex; justify-content: center; align-items: center;
}
.dialog { background: #fff; padding: 1.5rem; width: min(320px, 100% - 2rem); border-radius: 12px; }
.dialog input, .dialog button { display: block; width: 100%; margin-top: 0.5rem; padding: 0.5rem; }
```

**Answer 2: Grid** (replace only the `.backdrop` rule). Fewer lines:

```css
.backdrop {
  position: fixed; inset: 0; background: rgb(0 0 0 / 0.5);
  display: grid; place-items: center;
}
```

**Part 4: the sign-in card on your real `pages/login.html`.** Think: the form is one box to centre horizontally (`max-width` plus `margin: auto`), and inside it labels and fields must line up in two columns, which is a Grid job. The button is the fifth child, so it must span both columns.
```css
.signin {
  display: grid;
  grid-template-columns: auto 1fr;   /* labels as wide as the longest; fields take the rest */
  gap: 0.75rem 1rem;
  align-items: center;
  max-width: 24rem;
  margin: 2rem auto;
  padding: 1.5rem;
  background: #fff;
  border: 1px solid #d9c9b6;
  border-radius: 12px;
}
.signin button { grid-column: 1 / -1; }   /* from the first column line to the last */
```
Measured in Chrome at 1000 px: the card is 384 px wide (24 rem) and centred. At 320 px it shrinks with the screen, because `max-width` is a ceiling, not a fixed size.

**Extra challenge (a very short screen).** With `align-items: center`, a dialog taller than the screen is cut off at the top and cannot be reached. The safe pattern is to let the *item* centre itself with auto margins and let the backdrop scroll:

```css
.backdrop { position: fixed; inset: 0; background: rgb(0 0 0 / 0.5); display: flex; overflow-y: auto; padding: 1rem; }
.dialog   { margin: auto; background: #fff; padding: 1.5rem; width: min(320px, 100%); border-radius: 12px; }
```

When there is spare space `margin: auto` centres the dialog. When there is none, the margins become zero and the backdrop scrolls, so the whole dialog is reachable.

**Interview answers.**
- *Four ways to centre:* Flexbox (`justify-content` and `align-items`), Grid (`place-items: center`), auto margins on a flex or grid item, and `text-align: center` for text only. A fifth, older, is `position: absolute` with a `transform`. Use Flexbox or Grid for boxes, `text-align` for words.
- *What `flex: 1` means:* `1 1 0%`. The item may grow and shrink and starts from zero, so the spare space is shared equally. Give it to the one item that should fill the rest of a row, like a text box next to a button.
- *Why `margin: auto` works in a flex container:* auto margins soak up the free space on that side, so an item with auto margins on both sides sits in the middle. In normal text flow, auto only centres horizontally for a block with a width.
- *What is wrong with the absolute-and-transform trick:* it works, but it takes the item out of the flow so the container cannot size to it, a `transform` creates a new stacking context (which can hide the popup, Session 5), and it needs more code than Grid's one line.

**Common wrong answers.** Centring the *dialog* with `margin: 0 auto` (horizontal only); putting `align-items` on the dialog instead of the backdrop; forgetting the width limit, so the dialog touches the screen edge on a small phone.

---

## E2 - The button that stays blue

**How to think.** First count: `#checkout .btn` has one id, one class, no types, so **1, 1, 0**. Yours, `.btn`, is **0, 1, 0**. Specificity is compared left to right, and the old rule has an id where yours has none, so it wins in the specificity round, *before* the order of the rules is looked at. Your rule coming later only helps in a tie.

**Answer A: match the score, and come later.** Same specificity, so the later rule wins:

```css
/* old.css: untouched */
#checkout .btn { background: blue; color: white; padding: 0.6rem 1rem; border: 0; }
/* style.css: yours, later */
#checkout .btn { background: #6b3f1d; }
```

**Answer B: cascade layers.** Put the old stylesheet in a *lower* layer. Layer order is decided before specificity, so your plain `.btn` wins. In a real project the old file stays exactly as it is:

```css
/* style.css */
@import url("old.css") layer(legacy);
@layer legacy, site;
@layer site { .btn { background: #6b3f1d; } }
```

(In the single-file starter, you can show the same idea by placing the old rule in `@layer legacy { ... }`.)

**Answer C: `!important`.** The rule below also works, and it is the one to avoid: the next person needs `!important` to beat yours.
```css
.btn { background: #6b3f1d !important; }
```

**Interview answers.**
- *Specificity of `#checkout .btn`, and of `.btn:hover`:* 1, 1, 0 and 0, 2, 0 (the class and the `:hover` pseudo-class).
- *Why `!important` is risky, and when it is acceptable:* it skips the normal rules, so the only way to beat it is another `!important`, and CSS becomes unpredictable. It is acceptable for a deliberate utility such as a "hidden" helper class, or in your own emergency override, with a comment.
- *What `:where()` does:* it always counts as zero specificity. A library wraps its defaults in `:where()` so that any rule you write, however simple, beats them.
- *Same specificity, which wins?* The rule that comes later in the CSS.

**Common wrong answers.** "Move my file after theirs" (it already was after); "use a longer selector" (works only if it beats 1, 1, 0); "delete the id from the HTML" (it breaks the other old rules).

---

## M1 - Menu cards that line up

**How to think.** Three jobs: let the number of columns follow the screen (Grid with `auto-fit` and `minmax`), make the cards in a row equal height (Grid items stretch by default), and pin the button to the bottom (make the card a flex column and give the button `margin-top: auto`). Then check the smallest screen.

**Answer.**

```css
* { box-sizing: border-box; }
body { margin: 0; padding: 1rem; font-family: system-ui, sans-serif; }
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(220px, 100%), 1fr)); gap: 1rem; }
.card { display: flex; flex-direction: column; border: 1px solid #d9c9b6; border-radius: 12px; padding: 1rem; background: #fff8ee; }
.card h3 { margin: 0 0 0.5rem; }
.card .order { margin-top: auto; align-self: flex-start; background: #6b3f1d; color: #fff; border: 0; padding: 0.6rem 1rem; border-radius: 8px; }
```

**A different way.** Use `auto-fill` instead of `auto-fit`. With six cards you will not notice. It matters only when there are fewer cards than columns (the extra challenge).

**Extra challenge answer.** With two cards on a wide screen: `auto-fill` keeps the empty columns, so the two cards stay at their minimum width and leave a gap on the right. `auto-fit` collapses the empty columns, so the two cards stretch to fill the whole row.

**Interview answers.**
- *`auto-fit` vs `auto-fill`:* both make as many columns as fit. With fewer items than columns, `auto-fill` keeps the empty columns and `auto-fit` collapses them so the items grow. Three cards in a 5-column space: `auto-fill` leaves two empty slots, `auto-fit` makes three wide cards.
- *Why `border-box` matters:* with the default `content-box`, a card's padding and border are added to its width, so a card can be wider than its column and overflow. `border-box` keeps the card inside its column.
- *Why `margin-top: auto` needs a flex column:* auto margins absorb free space. In a flex column the free space in the main (vertical) direction is the empty area under the text, so an auto top margin on the button pushes it to the bottom. In a normal block there is no free vertical space to absorb.
- *Ellipsis for a long title:* give the title the three declarations below. If the card ever sits in a flex row, also give it `min-width: 0` so it is allowed to shrink.
  ```css
  .card h3 { overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
  ```

**Common wrong answers.** Setting the same fixed `height` on every card (breaks when text changes); `position: absolute` on the button (takes it out of the card's height); using media queries for every screen size when `minmax` does it.

---

## M2 - The chat page that will not scroll

**How to think.** Draw the height chain: the window, then `.chat` (fixed at the window height), then `.thread` (a flex item, `flex: 1`), then `.messages` (the scroller). `.messages` has `overflow-y: auto`, so it *can* scroll, but it is only ever limited if its parent is shorter than its content. `.thread` is a flex item with the default automatic minimum, so it refuses to be shorter than all forty messages. It grows, the list grows with it, nothing is limited, and the page scrolls. Let `.thread` shrink.

**Answer.**

```css
* { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, sans-serif; }
.chat { display: flex; flex-direction: column; height: 100vh; height: 100dvh; }
.chat header { padding: 0.75rem 1rem; background: #6b3f1d; color: #fff; }
.thread { flex: 1; min-height: 0; display: flex; flex-direction: column; }
.messages { flex: 1; min-height: 0; overflow-y: auto; padding: 1rem; margin: 0; list-style: none; }
.composer { display: flex; gap: 0.5rem; padding: 0.75rem; border-top: 1px solid #ccc; }
.composer input { flex: 1; padding: 0.5rem; }
```

**A different way.** Skip the inner flex and put the scrolling on `.thread` itself with the rule below (and drop `overflow-y` from `.messages`). A flex item that is itself a scroll container has an automatic minimum of zero, so it can shrink and scroll in one declaration.
```css
.thread { flex: 1; overflow-y: auto; }
```

**Interview answers.**
- *Why a flex child refuses to scroll until `min-height: 0`:* a flex item's minimum height is, by default, its content's height, so it can never be shorter than its content and never needs to scroll. `min-height: 0` removes that minimum so the height limit from the container can reach the item.
- *Is `min-width: 0` the same problem?* Yes, in the other direction. In a row, an item will not shrink below its content *width*, so a long unbroken string pushes the row wider. You need `min-width: 0` there.
- *`overflow` values:* `hidden` cuts the extra off with no way to see it; `auto` shows a scrollbar only when needed; `scroll` always shows scrollbars.
- *Why `100dvh` over `100vh`:* on a phone `100vh` is the height with the toolbars hidden, so it is taller than the visible area while they show. `100dvh` follows the real visible height.

**Extra challenge answer.** `flex-direction: column-reverse` on the list makes the *newest* (last in the source) appear at the bottom and keeps the scroll at the bottom, but it also reverses the visual order against the reading order for keyboard and screen-reader users, so many teams avoid it and set the scroll position with JavaScript later in the course.

**Common wrong answers.** `overflow: hidden` on the page (hides the composer instead of fixing it); a fixed `height: 500px` on the list (breaks on every other screen); adding `min-height: 0` to the scroller `.messages` only (it is not the item that is too tall).

---

## H1 - The staff board that works on a phone

**How to think.** Two jobs. First, the scroll: draw the chain (window, `.shell`, grid row, `.board`, `.orders`). The link that refuses to shrink is the grid row written `1fr` (really `minmax(auto, 1fr)`). The columns have the same hidden minimum in the width direction, so fix the rows *and* the columns. Second, the phone: below 640 px make the shell one column, so the sidebar sits above the board, and show the `<summary>` so the "Menu" can be collapsed.

**Answer.** Replace the `<style>` block with:

```css
* { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, sans-serif; }
.shell { display: grid; grid-template-columns: 220px minmax(0, 1fr); grid-template-rows: auto minmax(0, 1fr); height: 100vh; height: 100dvh; }
.topbar { grid-column: 1 / -1; display: flex; align-items: center; gap: 1rem; padding: 0.75rem 1rem; background: #6b3f1d; color: #fff; }
.topbar .spacer { flex: 1; }
.sidebar { background: #f3e9dc; padding: 1rem; }
.sidebar ul { list-style: none; margin: 0; padding: 0; }
.sidebar a { display: block; padding: 0.4rem 0; }
.drawer summary { display: none; }
.board { display: flex; flex-direction: column; padding: 1rem; }
.orders { flex: 1; overflow-y: auto; list-style: none; margin: 0; padding: 0; }
.orders li { display: flex; gap: 0.5rem; padding: 0.6rem 0; border-bottom: 1px solid #e5d8c8; }
.orders .name { flex: 1; min-width: 0; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }

@media (max-width: 640px) {
  .shell { grid-template-columns: minmax(0, 1fr); grid-template-rows: auto auto minmax(0, 1fr); }
  .drawer summary { display: block; font-weight: 700; cursor: pointer; }
}
```

**Why each change.**
- `minmax(0, 1fr)` on the **row** lets the content row shrink below its content, so the height limit continues down the chain. This is the fix for the scroll bug.
- `minmax(0, 1fr)` on the **columns** stops a long, no-wrap order name from stretching the column wider than a phone. With plain `1fr` columns, the page scrolled sideways at 360 and at 600 pixels wide (we measured it).
- The two declarations below on `.orders` make it the one scroller. (An element with `overflow` set already has a zero automatic minimum, so it needs no `min-height: 0` of its own.)
  ```css
  .orders { flex: 1; overflow-y: auto; }
  ```
- `100dvh` replaces `100vh`, with `100vh` kept as the fallback line.
- `overflow: hidden` plus the ellipsis stops a long name from pushing "Done" off the screen. The `min-width: 0` beside it is the explicit way to say "you may shrink"; either one would do on its own.
- In the media query, one `minmax(0, 1fr)` column puts the sidebar above the board, and the summary appears so the drawer can be collapsed.

**The justification table.**

| Region | Tool | Why |
|---|---|---|
| the page shell | Grid | top bar, sidebar and board must line up as true rows and columns |
| the top bar | Flexbox | one line of items, with a spacer pushing Help to the right |
| the sidebar links | plain block links (a vertical list needs no layout tool) | each link is one full-width line |
| the order rows | Flexbox | one line: the name takes the rest, the button keeps its size |
| the Menu drawer | the native `<details>` | the browser already provides open and close, and the keyboard works |

**A different way.** Keep the row as plain `1fr` and put `min-height: 0` on `.board` instead. We measured that this fixes the scroll too, so you need only one of the two. Do not use `overflow: hidden` on `.board` to get the same effect, because it can hide content you did not mean to hide.

**Interview answers.**
- *Why Grid for the shell and Flexbox for the rows:* the shell has two axes that must line up (rows *and* columns), which is Grid's job. A row of one name and one button has a single axis and should adapt to its content, which is Flexbox. The other way round, a Flexbox shell cannot make a sidebar and a content area line up in a clean two-column, two-row structure without hacks, and a Grid for each order row is more code for no gain.
- *Why `1fr` needs `minmax(0, 1fr)`:* `1fr` means `minmax(auto, 1fr)`. The `auto` minimum is the content's height, so the row refuses to be shorter than thirty orders. `minmax(0, 1fr)` sets the minimum to zero. The same is true of a `1fr` *column*: with plain `1fr` columns, long no-wrap names stretched the column wider than a 360 or 600 pixel screen and the page scrolled sideways.
- *Margin collapse and the heading:* it does not apply here. `.board` is a flex container, so the `<h1>` inside it is a flex item, and the margins of flex items do not collapse (neither with each other nor with the container). If `.board` were an ordinary block with no padding or border, the heading's top margin could escape through the top of the board and push the whole board down, which is the parent-and-child collapse from 3.1.
- *The stacking problem with a drawer:* if the drawer were a popup positioned over the board, and an ancestor had a `transform` or `opacity` below 1, the drawer's `z-index` would only rank inside that ancestor's stacking context, and could end up behind the top bar. Keep overlays as direct children of `body`.
- *`100vh` or `100dvh`:* `100dvh`, because on a phone `100vh` is taller than the visible area while the toolbar shows.

**Extra challenge answer.** The rule below. A `z-index` on it only works against its *siblings in the same stacking context*, so if a later sibling or an ancestor creates its own context with a higher position, the number will not help. This is Session 5 again.
```css
.topbar { position: sticky; top: 0; z-index: 10; }
```

**Common wrong answers.** Adding `overflow: auto` to `.shell` (the whole shell scrolls, the top bar goes with it); setting a pixel `height` on `.orders`; hiding the sidebar completely on a phone (Dev loses navigation); forgetting that the media query must also change the row template; leaving the columns as plain `1fr`, so long no-wrap names make the page scroll sideways.

---

## C1 - Corner Cup staff UI kit

**How to think about it.** Before writing a line, split the page into *components*, and each component into *what every copy shares* and *what varies*. A button family shares its shape, padding, font and transitions; only the colours vary. So the shared part goes on one base class and each variant sets colours only. That is exactly what AgentDesk's `Button.tsx` does with `cva`: one base string, then variants and sizes. Then list each component's **states** (hover, pressed, focus, disabled, loading; current and not current) and style every one, because a component that looks right only at rest is half built. Last, check every colour pair for contrast and every width for overflow.

**The answer** (copy-ready: replace the `<style>` block of the starter; checked in Chromium, 23 of 23 checks: every variant and state, every tone at 4.5 : 1 or better (lowest 6.54), the tabs at 1000 and 360 px, the ribbon, the drawer at 1000 by 700 and 360 by 640, reduced motion):
```css
:root {
  --brand: #6b3f1d; --brand-dark: #4f2d12; --cream: #fff8ee; --ink: #2b1d12; --muted: #5c4a3d;
  --line: #d9c9b6; --tint: #f3e9dc; --danger: #b3261e; --danger-dark: #8c1d18; --ring: #1a73e8;
}
*, *::before, *::after { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, sans-serif; line-height: 1.5; color: var(--ink); background: var(--cream); }
.kit-header { padding: 1rem; border-bottom: 1px solid var(--line); }
.kit-header h1 { margin: 0; font-size: 1.5rem; }
main { max-width: 60rem; margin: 0 auto; padding: 1rem; }
section { margin-bottom: 2rem; }
.row { display: flex; flex-wrap: wrap; align-items: center; gap: 0.75rem; }

/* Buttons: one base class, then variants, sizes and states */
.btn {
  display: inline-flex; align-items: center; justify-content: center; gap: 0.5rem;
  white-space: nowrap; font: inherit; font-weight: 600; text-decoration: none; cursor: pointer;
  border: 1px solid transparent; border-radius: 8px; padding: 0.5rem 1rem;
  transition: background-color 150ms ease, transform 100ms ease;
}
.btn:active { transform: translateY(1px); }
.btn:focus-visible { outline: 3px solid var(--ring); outline-offset: 2px; }
.btn:disabled { opacity: 0.5; cursor: not-allowed; }
.btn:disabled:active { transform: none; }
.btn-primary { background: var(--brand); color: #fff; }
.btn-primary:hover:not(:disabled) { background: var(--brand-dark); }
.btn-secondary { background: #fff; color: var(--ink); border-color: var(--line); }
.btn-secondary:hover:not(:disabled) { background: var(--tint); }
.btn-ghost { background: transparent; color: var(--brand); }
.btn-ghost:hover:not(:disabled) { background: var(--tint); }
.btn-danger { background: var(--danger); color: #fff; }
.btn-danger:hover:not(:disabled) { background: var(--danger-dark); }
.btn-sm { padding: 0.25rem 0.75rem; font-size: 0.875rem; }
.btn-icon { width: 2.25rem; height: 2.25rem; padding: 0; }
.btn[aria-busy="true"] { cursor: progress; }
.btn[aria-busy="true"]::after {
  content: ""; width: 1em; height: 1em; border: 2px solid currentColor;
  border-right-color: transparent; border-radius: 50%; animation: spin 0.8s linear infinite;
}
@keyframes spin { to { transform: rotate(360deg); } }

/* Status pills */
.pill { display: inline-flex; align-items: center; white-space: nowrap; border-radius: 999px; padding: 0.125rem 0.75rem; font-size: 0.875rem; font-weight: 600; }
.pill-success { background: #e6f4ea; color: #1e5631; }
.pill-warning { background: #fff4e0; color: #7a4f01; }
.pill-error   { background: #fdecea; color: #8c1d18; }
.pill-info    { background: #e8f0fb; color: #1d4f91; }

/* Underline tabs. The row's line is an inset shadow, drawn inside the box, so the row
   can scroll sideways on a phone and the current tab's 2px line still covers it. */
.tabs { display: flex; gap: 0.25rem; overflow-x: auto; box-shadow: inset 0 -1px 0 var(--line); }
.tabs a {
  padding: 0.625rem 1rem; border-bottom: 2px solid transparent;
  color: var(--muted); font-weight: 600; text-decoration: none; white-space: nowrap;
}
.tabs a:hover { color: var(--ink); }
.tabs a[aria-current="page"] { color: var(--ink); border-bottom-color: var(--brand); }
.tabs a:focus-visible { outline: 3px solid var(--ring); outline-offset: -3px; }

/* Notices: the left bar takes the text colour (a border with no colour uses currentColor) */
.notice { margin: 0 0 0.75rem; padding: 0.75rem 1rem; border-radius: 8px; border-left: 4px solid; }
.notice-info    { background: #e8f0fb; color: #1d4f91; }
.notice-success { background: #e6f4ea; color: #1e5631; }
.notice-warning { background: #fff4e0; color: #7a4f01; }
.notice-error   { background: #fdecea; color: #8c1d18; }

/* A card with a corner ribbon: the card clips, the ribbon is rotated 45 degrees */
.card { position: relative; overflow: hidden; max-width: 20rem; padding: 1rem; background: #fff; border: 1px solid var(--line); border-radius: 12px; }
.card h3 { margin-top: 0; padding-right: 3rem; }
.ribbon {
  position: absolute; top: 1rem; right: -2.5rem; width: 9rem; padding: 0.25rem 0;
  transform: rotate(45deg); text-align: center; background: var(--danger); color: #fff;
  font-size: 0.75rem; font-weight: 700; letter-spacing: 0.05em; text-transform: uppercase;
}

/* Loading skeleton */
.skeleton-card { max-width: 20rem; padding: 1rem; background: #fff; border: 1px solid var(--line); border-radius: 12px; }
.skeleton { background: #eadfd2; border-radius: 6px; animation: pulse 1.5s ease-in-out infinite; }
.skeleton-title { height: 1.25rem; width: 60%; margin-bottom: 0.75rem; }
.skeleton-line { height: 0.75rem; margin-bottom: 0.5rem; }
.skeleton-line.short { width: 40%; }
@keyframes pulse { 50% { opacity: 0.4; } }
@media (prefers-reduced-motion: reduce) { .skeleton, .btn[aria-busy="true"]::after { animation: none; } }

/* The drawer, opened by a link to #order-42: the :target pseudo-class, no JavaScript */
.drawer-layer { display: none; }
.drawer-layer:target { display: block; }
.backdrop { position: fixed; inset: 0; background: rgb(0 0 0 / 0.4); }
.drawer {
  position: fixed; top: 0; right: 0; bottom: 0; width: 100%; max-width: 28rem;
  display: flex; flex-direction: column; background: #fff;
  border-left: 1px solid var(--line); box-shadow: -8px 0 24px rgb(0 0 0 / 0.15);
}
.drawer-header, .drawer-footer { display: flex; align-items: center; gap: 0.75rem; padding: 1rem 1.5rem; }
.drawer-header { justify-content: space-between; border-bottom: 1px solid var(--line); }
.drawer-header h2 { margin: 0; font-size: 1.25rem; }
.drawer-footer { justify-content: flex-end; border-top: 1px solid var(--line); }
.drawer-body { flex: 1; min-height: 0; overflow-y: auto; padding: 1rem 1.5rem; }
```

**A different way, and a real trade-off (the tabs).** AgentDesk's `Tabs.tsx` draws the row's line as a `border-bottom` and pulls each tab down with a -1 px margin (`-mb-px`) so the selected tab's line covers it. That works while the row never scrolls. On a phone the row must scroll sideways, and a scrolling element clips whatever sits outside its box. Measured in Chromium: setting `overflow-x: auto` also turns `overflow-y` to `auto` (CSS cannot scroll one axis and leave the other visible), so the 1 px overlap becomes a **1 px vertical scrollbar** in the tab row. The inset shadow above draws the line inside the box and works in both cases. Neither is wrong: choose the margin trick for a row that always fits, the shadow for one that may scroll.

**Interview answers.**
- *A fifth variant touches one place:* the shared shape lives on the base class; a variant is one rule with two or three colours. AgentDesk's `cva` and Tailwind's variants (Day 5) are the same idea written differently.
- *`:focus-visible` versus `:focus`:* `:focus` also matches a mouse click, so designers remove the ring and keyboard users lose it; `:focus-visible` shows the ring when the browser judges it is needed (keyboard use). A disabled button must not react to hover, because a hover change says "you can press me".
- *When the -1 px trick breaks:* inside a scrolling row (above), and when the container's border width changes.
- *An accessible drawer:* focus moves into it when it opens, Tab stays inside, Escape closes it, focus returns to the opener. All four need JavaScript (AgentDesk's `Drawer.tsx` does each of them); the native `<dialog>` element with `showModal()` gives most of them for free (Day 9 and later). The `:target` version here is the layout only.
- *`role="alert"` versus `role="status"`:* both are live regions read out when their text changes; `alert` interrupts at once (for errors), `status` waits for a pause (for ordinary news).

**Common wrong answers.** Copying the whole button rule into every variant (four places to change later); `outline: none` with no replacement; styling `:hover` without `:not(:disabled)`, so a disabled button still lights up; a ribbon without `overflow: hidden` on the card, so it sticks out of the corner; `height: 100%` on the drawer body instead of `flex: 1` with `min-height: 0`, so the footer is pushed off the screen; text colours on the tints picked by eye and never checked (pale yellow on cream is the classic failure).

---

## Check yourself: the answers
Answer every question first, closed book. Then compare.
1. `#a .b:hover` is (1, 2, 0); `div p.b` is (0, 1, 2). The first wins: one id beats any number of classes.
2. 374 px (340 + 2 x 16 + 2 x 1). With `border-box` it would be 340.
3. 24 px: vertical margins collapse into the larger one.
4. One axis: Flexbox. Rows and columns that must line up: Grid. Grid for the page, Flexbox inside components.
5. A flex item's minimum height is, by default, its content's height, so it never shrinks below its content and never needs to scroll. `min-height: 0` removes that minimum (for a grid track, write `minmax(0, 1fr)`).
6. `vh` assumes the browser's toolbars are hidden, so `100vh` is taller than the visible area while they show. `100dvh` follows the real visible height.
7. `flex: 1 1 0%`: it may grow and shrink, and starts from zero, so spare space is shared equally.
8. Both make as many columns as fit. `auto-fill` keeps empty columns; `auto-fit` collapses them, so the items stretch (measured: two cards at 1000 px were 456 px wide with `auto-fit`, 220 px with `auto-fill`).
9. `z-index` ranks only inside a stacking context. If an ancestor has `transform`, `opacity` below 1 or `filter`, it creates a context, and the child can never rise above that ancestor's siblings.
10. `div` is a block box and `span` an inline one, both without meaning. A class can be shared by many elements; an id is unique on the page.
11. The link below: up one folder to `start/`, then into `css/`.
    ```html
    <link rel="stylesheet" href="../css/style.css">
    ```
12. `colour: red;` is ignored (not a property); `margin: 10;` is ignored in standards mode (no unit), so the margin keeps the value it would otherwise have (0 on a `div`, 16 px on a paragraph). CSS reports neither error.
13. `margin: 10px 20px` is 10 px top and bottom and 20 px left and right. `margin: 0 auto` centres a block that has a set width.
14. `color` is a text property, so it inherits from `body`. A button does inherit, but the browser's own stylesheet sets its font, and that explicit value beats inheritance, so you add `font: inherit`.
15. Importance and origin; cascade layers; specificity; then the order in the source (the later rule wins a tie).
