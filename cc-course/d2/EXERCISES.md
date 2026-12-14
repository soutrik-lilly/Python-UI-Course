# Day 2 - Exercises

> **Terms in this file** (CSS, UI, DevTools and so on) are explained in the **Glossary at the end of `LESSON.md`**. Look them up there if you are unsure.

Six exercises, easy to hard, each tied to a session of `LESSON.md`. Do **E0, E1, M1 and H1** in the Saturday lab (they are the layouts of your real site). **E2 and M2** are extra practice, and they are what an interviewer asks about, so keep them.

**How to work (the runbook's rules):** type everything yourself. When stuck, climb the **hint ladder one rung at a time**: hints 1 to 3 below, then hint 4 (the official docs page named under each exercise), and only then ask the mentor for a partial answer. Check yourself by **resizing the window** (DevTools device toolbar, Cmd+Shift+M, at 360, 700 and 1440 pixels). **The solution gate:** open `SOLUTIONS.md` for an exercise only after **25 minutes** of honest work, note in your journal where you were stuck, and rewrite the solution from memory the next day. Then do the **extra challenge**, and explain your answer aloud in about a minute.

You install nothing. Each starter is one HTML file with its CSS inside a `<style>` block, so you can test it by opening the file directly.

---

## E0 - Coffee of the day: a first page from nothing (15 minutes)
**When:** the Saturday lab warm-up. Uses Session 1.

**The situation.** Dev wants a tiny page for the counter tablet that shows today's special. You will write it from nothing, in two files: `e0.html` and `e0.css`. There is no starter code and there are no steps. This checks that the basics from Session 1 have landed.

**What to do.**

*The HTML (use exactly these elements, classes and ids so the checks below work):*
1. The page skeleton from Day 1: the doctype line, an `html` element with the language English, a `head` with a character-set `meta`, a viewport `meta`, a `title`, and a `link` to `e0.css`.
2. In the `body`: one `main` containing one `article` with the class `special` and the id `special`.
3. Inside the article, in this order: an `h1` saying "Coffee of the day"; a paragraph with the text "From " and then a `span` with the class `origin` holding "Ethiopia Yirgacheffe"; a paragraph with the class `notes` saying "Blueberry, jasmine and a clean, tea-like finish."; a paragraph with the class `price` with the text "Only " and then a `span` with the class `amount` holding "4.20"; and a `button` with the class `btn` and the type `button`, saying "Order".

*The CSS (in `e0.css`; no inline styles, no `!important`, and no id selectors):*
1. Every element: `box-sizing: border-box`.
2. `body`: no margin, the device's sans-serif font, line height 1.5, text colour `#2b1d12`, background `#fff8ee`.
3. `main`: `2rem` of padding above and below, `1rem` at the sides.
4. `.special`: at most `24rem` wide and **centred horizontally**, `1.5rem` padding, a 1 px border `#d9c9b6`, 12 px rounded corners, a white background, and a soft shadow.
5. `h1`: colour `#6b3f1d`, line height 1.2.
6. `.origin`: bold. `.amount`: bold and `1.5rem`.
7. `.btn`: background `#6b3f1d`, white text, no border, 8 px radius, padding `0.6rem 1rem`, a pointer cursor, the same font as the page, and a darker `#4f2d12` on hover.

**How you know you are right.**
- In the DevTools **Elements** tab the tree reads: `main` contains `article.special#special`, which contains `h1`, `p` (with `span.origin`), `p.notes`, `p.price` (with `span.amount`) and `button.btn`.
- At 1200 px wide the card is exactly 384 px wide (24 rem) and centred: the gap on its left equals the gap on its right.
- At 320 px wide the card fits, with a gap on each side and no sideways scroll.
- In the colour picker, the text on white and the button text on brown both show a contrast ratio of 4.5 or more.
- Press Tab: the button shows a visible focus ring.

**Hints.**
1. Write the HTML first and open it with no CSS. It should already be readable.
2. Select the card with `.special`, not `#special`. Why? (Think about what you would do with a second card.)
3. A block with a `max-width` and `margin: 0 auto` centres itself.
4. A button does not inherit the page font on its own. One declaration fixes it.

**Questions an interviewer might ask next:**
- What is the difference between a `div` and a `span`? Where on this page did you use a `span`, and why did the page not need a `div`?
- What is the difference between `class` and `id`? Why did you select `.special`?
- What does `margin: 0 auto` need in order to centre a box?
- What inherited from `body` on this page, and what did not?
- What happens to this page if `e0.css` fails to load?

**Hint 4 (the docs):** MDN on `margin` (https://developer.mozilla.org/en-US/docs/Web/CSS/margin) and `max-width` (https://developer.mozilla.org/en-US/docs/Web/CSS/max-width).

**Extra challenge.** Add a second `article` with the class `special` and a different drink. What changed automatically, and what would have broken if you had used `#special` in the CSS? Then add a currency sign before the amount with `.amount::before`, and say why that sign is only decoration.

---

## E1 - The sign-in popup stuck in the corner (10 minutes)
**When:** the Saturday lab (15 minutes with part 4). Uses Session 4 (4.2).

**The situation.** Meera taps "Sign in" and the popup appears jammed in the top-left corner of the screen. Priya wants it in the middle, on every phone and on your laptop. Save this as `e1.html`:

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>E1 sign-in popup</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; font-family: system-ui, sans-serif; }
  .backdrop { position: fixed; inset: 0; background: rgb(0 0 0 / 0.5); }
  .dialog { background: #fff; padding: 1.5rem; width: 320px; border-radius: 12px; }
  .dialog input, .dialog button { display: block; width: 100%; margin-top: 0.5rem; padding: 0.5rem; }
</style>
</head>
<body>
  <div class="backdrop">
    <form class="dialog">
      <h2>Sign in</h2>
      <label for="email">Email</label>
      <input id="email" type="email">
      <button type="submit">Sign in</button>
    </form>
  </div>
</body>
</html>
```

**What to do.**
1. Centre the dialog, horizontally and vertically, using **Flexbox**.
2. Then change it to use **Grid** instead, with as little CSS as you can.
3. Make sure the dialog never touches the screen edge on a 320-pixel-wide phone.
4. **On your real site:** in `pages/login.html`, make `form.signin` a card (a maximum width of 24 rem, padding, a border, rounded corners), centred in the page, with the labels and fields in two aligned columns using Grid. The form's children are label, input, label, input, button, so the button needs `grid-column: 1 / -1`.

**How you know you are right.**
- At 1440 x 900 and at 360 x 640 the dialog sits in the exact middle of the screen.
- If you make the window narrower than 320 px, there is still a gap at each side of the dialog.
- You have written both versions and can say which has less code.

**Hints.**
1. The backdrop is the *container* that should do the centring, not the dialog. Which two properties of a flex container place items on each axis?
2. Grid can centre a single child in one line, with a property you met in 4.2.
3. For the width: the dialog should be 320 px *or* the screen width minus some space, whichever is smaller. A CSS function called `min()` does exactly that: `min(320px, 100% - 2rem)`.

**Questions an interviewer might ask next:**
- Name four ways to centre a box and say when you would use each.
- What does `flex: 1` mean, and when would you give it to an item?
- Why does `margin: auto` centre an item inside a flex container, when it does nothing for text?
- What is wrong with centring with absolute positioning, as below?
  ```css
  .dialog { position: absolute; top: 50%; left: 50%; }
  ```

**Hint 4 (the docs):** MDN on `justify-content` (https://developer.mozilla.org/en-US/docs/Web/CSS/justify-content), `place-items` (https://developer.mozilla.org/en-US/docs/Web/CSS/place-items) and `min()` (https://developer.mozilla.org/en-US/docs/Web/CSS/min).

**Extra challenge.** On a very short screen (say 360 x 120) the dialog is taller than the screen, and its top is cut off. Make the backdrop scroll instead, so every part of the dialog can be reached.

---

## E2 - The button that stays blue (10 minutes, extra practice)
**When:** extra practice, any time after Session 2.

**The situation.** This is the "Place order" button from Session 2. You may not edit `old.css`, because other pages still depend on it. Priya wants the button brown. Save this as `e2.html`:

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>E2 the blue button</title>
<style>
  /* ---- old.css: you may NOT edit this block ---- */
  #checkout .btn { background: blue; color: white; padding: 0.6rem 1rem; border: 0; }
  /* ---- style.css: yours; this loads later ---- */
  .btn { background: #6b3f1d; }
</style>
</head>
<body>
  <section id="checkout">
    <button class="btn">Order</button>
  </section>
</body>
</html>
```

**What to do.**
1. Open the page, then open DevTools and click the button. Find the line of yours that is crossed out in the **Styles** pane.
2. Work out, with numbers, the specificity of both selectors and say why yours loses even though it comes later.
3. Make the button brown **without** `!important` and without editing the first block. Find at least two ways.

**How you know you are right.**
- The button is brown (`#6b3f1d`), and the **Computed** tab shows that value.
- Your two or more fixes each work on their own.
- You can explain in one sentence why the order of the rules did not help.

**Hints.**
1. Count ids, classes and types for each selector. Compare the numbers from the left.
2. One fix gives your rule *the same score*, and then the order decides. Write that selector.
3. The other fix uses a newer feature, `@layer`, and `@import url("old.css") layer(legacy);`. Layers are compared *before* specificity.

**Questions an interviewer might ask next:**
- What is the specificity of `#checkout .btn`, and of `.btn:hover`?
- Why is `!important` risky, and when is it acceptable?
- What does `:where()` do to specificity, and why would a CSS library use it?
- If two selectors have the same specificity, which wins?

**Hint 4 (the docs):** MDN on specificity (https://developer.mozilla.org/en-US/docs/Web/CSS/Specificity) and `@layer` (https://developer.mozilla.org/en-US/docs/Web/CSS/@layer).

**Extra challenge.** Add a `:hover` colour that is darker than the brown but still has a contrast ratio of at least 4.5 : 1 against the white text. Check it with a contrast checker.

---

## M1 - Menu cards that line up (20 minutes)
**When:** the Saturday lab, directly on the `.cards` of your `index.html` (this sandbox file is there if you want a clean start). Uses Session 4 (4.3, 4.4).

**The situation.** Priya looks at the menu on her tablet: the cards have different heights, so the Order buttons are ragged, and on her phone the cards poke out past the edge. She wants: one column on a phone, more columns on wider screens, cards of equal height, and the Order buttons lined up along the bottom. Save this as `m1.html`:

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>M1 menu cards</title>
<style>
  body { margin: 0; padding: 1rem; font-family: system-ui, sans-serif; }
  .card { border: 1px solid #d9c9b6; border-radius: 12px; padding: 1rem; background: #fff8ee; }
  .card h3 { margin: 0 0 0.5rem; }
  .card .order { background: #6b3f1d; color: #fff; border: 0; padding: 0.6rem 1rem; border-radius: 8px; }
</style>
</head>
<body>
  <h1>Corner Cup menu</h1>
  <section class="cards">
    <article class="card"><h3>Espresso</h3><p>Short and strong.</p><button class="order">Order</button></article>
    <article class="card"><h3>Flat white</h3><p>Velvety milk over a double shot, finished with a small wobble for a leaf shape.</p><button class="order">Order</button></article>
    <article class="card"><h3>Cinnamon Oat Flat White with Salted Caramel and Extra Shot</h3><p>Our sweetest drink.</p><button class="order">Order</button></article>
    <article class="card"><h3>Cappuccino</h3><p>Espresso with steamed milk and a thick layer of foam.</p><button class="order">Order</button></article>
    <article class="card"><h3>Iced coffee</h3><p>Cold coffee over ice. Refreshing on a warm afternoon, and easy to take with you if you are in a hurry.</p><button class="order">Order</button></article>
    <article class="card"><h3>Mocha</h3><p>Espresso, chocolate and steamed milk.</p><button class="order">Order</button></article>
  </section>
</body>
</html>
```

**What to do.** Write the CSS for `.cards` and `.card` so that:
1. there is one column at 360 px wide and more columns on wider screens, with **no** screen-size rules;
2. every card in a row has the **same height**;
3. every Order button sits at the **bottom** of its card, lined up with its neighbours;
4. nothing makes the page scroll sideways, even at 320 px.

**How you know you are right.**
- At 360 px you see one column; at 700 px two; at 1200 px three or more.
- In every row, the cards are the same height and the Order buttons share a bottom edge.
- At 320 px there is no horizontal scrollbar.

**Hints.**
1. A grid whose columns are made by `repeat()` and `minmax()` creates as many columns as fit. Which keyword goes before `minmax`, `auto-fit` or `auto-fill`?
2. Grid items in a row are stretched to the same height *by default*. What can you do inside each card to push the button down?
3. To stop the cards overflowing at 320 px, make the minimum width in `minmax()` ask for no more than the screen has: `min(220px, 100%)`.

**Questions an interviewer might ask next:**
- What is the difference between `auto-fit` and `auto-fill`? Show it with three cards.
- Why might `box-sizing: border-box` matter here?
- Why do the buttons line up with `margin-top: auto`, and why does that need the card to be a flex column?
- How would you make the long drink name show an ellipsis instead of wrapping?

**Hint 4 (the docs):** MDN on `repeat()` (https://developer.mozilla.org/en-US/docs/Web/CSS/repeat) and `minmax()` (https://developer.mozilla.org/en-US/docs/Web/CSS/minmax).

**Extra challenge.** Delete four of the cards, leaving two, and predict what the layout will do with `auto-fit` and with `auto-fill`. Then test both and see if you were right.

---

## M2 - The chat page that will not scroll (20 minutes, extra practice)
**When:** extra practice after Session 5 (5.1).

**The situation.** Corner Cup's staff chat has a header, a long message list and a composer at the bottom. The header and the composer must stay in place and only the messages should scroll. Right now the whole page scrolls, so the composer disappears off the bottom. Save this as `m2.html`:

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>M2 chat</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; font-family: system-ui, sans-serif; }
  .chat { display: flex; flex-direction: column; height: 100vh; }
  .chat header { padding: 0.75rem 1rem; background: #6b3f1d; color: #fff; }
  .thread { flex: 1; }
  .messages { overflow-y: auto; padding: 1rem; }
  .composer { display: flex; gap: 0.5rem; padding: 0.75rem; border-top: 1px solid #ccc; }
  .composer input { flex: 1; padding: 0.5rem; }
</style>
</head>
<body>
  <div class="chat">
    <header>Staff chat</header>
    <main class="thread">
      <ul class="messages" id="messages"></ul>
    </main>
    <form class="composer"><input aria-label="Message" placeholder="Type a message"><button>Send</button></form>
  </div>
  <script>
    /* fills the list with 40 messages so it is long enough to need scrolling */
    const ul = document.getElementById("messages");
    for (let i = 1; i <= 40; i++) { const li = document.createElement("li"); li.textContent = "Message number " + i; ul.appendChild(li); }
  </script>
</body>
</html>
```

(The small `<script>` only adds forty list items so you have something to scroll. You do not need to understand it yet; JavaScript starts on Day 7.)

**What to do.**
1. Open it and confirm the bug: the whole page scrolls, and the composer is pushed off the bottom.
2. Using DevTools, find the element in the height chain that is as tall as all the messages.
3. Fix it so only the message list scrolls and the header and composer stay put.
4. Replace `100vh` with the better value for phones.

**How you know you are right.**
- At 1440 x 900 and at 360 x 640, the header is at the top, the composer is at the bottom, and only the message list has a scrollbar.
- The page itself has no scrollbar.

**Hints.**
1. `.messages` has `overflow-y: auto`, but is its *parent* allowed to be shorter than its content?
2. Which flex item sits between the fixed-height `.chat` and the scrolling list?
3. One fix is a single line on that item, and another way is to move the `overflow` onto it.

**Questions an interviewer might ask next:**
- Why does a flex child refuse to scroll until `min-height: 0`?
- Is `min-width: 0` the same problem? When do you need it?
- What is the difference between `overflow: hidden`, `auto` and `scroll`?
- Why is `100dvh` better than `100vh` on a phone?

**Hint 4 (the docs):** MDN on `min-height` (https://developer.mozilla.org/en-US/docs/Web/CSS/min-height) and `overflow` (https://developer.mozilla.org/en-US/docs/Web/CSS/overflow).

**Extra challenge.** Make the list start scrolled to the bottom (newest message visible). This is hard with CSS alone, so look up `flex-direction: column-reverse` and decide whether you would use it.

---

## H1 - The staff board that works on a phone (40 minutes)
**When:** started in Session 5's build, finished in the Saturday lab. Uses Sessions 4 and 5.

**The situation.** Dev runs the kitchen from the staff order board on his phone and on a tablet on the counter. The board is a page shell: a top bar, a sidebar with links, and a list of orders. Two things are wrong: the order list will not scroll (the whole page scrolls and the top bar disappears), and on a phone it is unusable. You will fix both and explain every layout choice. (The small `<script>` only fills the list with 30 orders so there is something to scroll; JavaScript starts on Day 7.) Save this as `h1.html`:

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H1 staff board</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; font-family: system-ui, sans-serif; }
  .shell { display: grid; grid-template-columns: 220px 1fr; grid-template-rows: auto 1fr; height: 100vh; }
  .topbar { grid-column: 1 / -1; display: flex; align-items: center; gap: 1rem; padding: 0.75rem 1rem; background: #6b3f1d; color: #fff; }
  .topbar .spacer { flex: 1; }
  .sidebar { background: #f3e9dc; padding: 1rem; }
  .sidebar ul { list-style: none; margin: 0; padding: 0; }
  .sidebar a { display: block; padding: 0.4rem 0; }
  .board { display: flex; flex-direction: column; padding: 1rem; }
  .orders { overflow-y: auto; list-style: none; margin: 0; padding: 0; }
  .orders li { display: flex; gap: 0.5rem; padding: 0.6rem 0; border-bottom: 1px solid #e5d8c8; }
  .orders .name { flex: 1; }
</style>
</head>
<body>
  <div class="shell">
    <header class="topbar"><strong>Corner Cup staff</strong><span class="spacer"></span><button>Help</button></header>
    <nav class="sidebar">
      <details class="drawer" open>
        <summary>Menu</summary>
        <ul>
          <li><a href="#">Orders</a></li><li><a href="#">Stock</a></li><li><a href="#">Reports</a></li>
        </ul>
      </details>
    </nav>
    <main class="board">
      <h1>Orders</h1>
      <ul class="orders" id="orders"></ul>
    </main>
  </div>
  <script>
    /* fills the board with 30 orders so the list is long enough to need scrolling */
    const ul = document.getElementById("orders");
    for (let i = 1; i <= 30; i++) { const li = document.createElement("li"); li.innerHTML = '<span class="name">Order ' + i + ' - Cinnamon Oat Flat White with Salted Caramel and Extra Shot</span><button>Done</button>'; ul.appendChild(li); }
  </script>
</body>
</html>
```

**What to do.**
1. **Fix the scroll bug.** Only the order list should scroll. The top bar and sidebar must stay in view. Find the broken link in the height chain with DevTools.
2. **Use the right height unit** for a phone instead of `100vh`.
3. **Stop long names breaking the rows:** a long order name must not push the "Done" button off the screen.
4. **Make it work on a phone.** At 640 px or narrower, the sidebar moves above the board and becomes a collapsible "Menu" (the `<details>` is already in the markup), and nothing scrolls sideways. For this one step you need a **media query**. It is taught properly tomorrow, so here is all you need: `@media (max-width: 640px) { ...rules... }` means "apply these rules only when the window is 640 pixels wide or narrower".
5. **Justify each choice.** For the shell, the top bar, the sidebar links, the order rows and the "Menu" drawer, write which layout tool you used and why.

**How you know you are right.**
- At 1440 x 900: the page itself does not scroll; the order list scrolls inside the board; the top bar and sidebar stay put.
- At 360 x 640 (and again at 600 x 800): no horizontal scrollbar; the sidebar sits above the board and the "Menu" can be collapsed; the order list still scrolls; every "Done" button is on screen.
- Your justification names Grid for the page shell and Flexbox for the rows and the top bar, with a reason for each.

**Hints.**
1. Click each ancestor of `.orders` in DevTools and open the **Computed** tab. One of them is as tall as all 30 orders: that is the broken link.
2. A grid track written `1fr` really means `minmax(auto, 1fr)`. What would you write instead? Remember that the **columns** have the same hidden minimum as the rows, so test at 360 *and* 600 pixels wide.
3. For the long names, you met the same trap in the *width* direction in 4.2. For the drawer, inside the media query change the shell to one column and make the summary visible (on desktop it is hidden by your own CSS).

**Questions an interviewer might ask next:**
- Why Grid for the shell and Flexbox for the rows? What would go wrong the other way round?
- Why does `1fr` need `minmax(0, 1fr)` here?
- What is margin collapse, and could it affect the heading at the top of the board?
- If the drawer needed to appear on top of the board, what stacking-context problem could you meet?
- `100vh` or `100dvh`, and why?

**Hint 4 (the docs):** MDN on `minmax()` (https://developer.mozilla.org/en-US/docs/Web/CSS/minmax), media queries (https://developer.mozilla.org/en-US/docs/Web/CSS/@media) and `<details>` (https://developer.mozilla.org/en-US/docs/Web/HTML/Element/details).

**Extra challenge.** Make the top bar `position: sticky` so it stays visible even if some other part of the page scrolls, and say what stops a `z-index` on it from working inside the board.

---

## C1 - Corner Cup staff UI kit (30 minutes)
**When:** the Saturday lab, after H1. Uses every session of the day. **Why this exercise exists:** real products are built from a small set of components used everywhere. These are the ones your AgentDesk code uses (`Button`, `StatusBadge`, `Tabs`, `Notice`, `Skeleton`, `Drawer`), and the ones seen on real sites in the Week 1 survey (`days/WEEK_01_DESIGN.md`): FDA's notice bar and outlined icon buttons, the tabs on Yahoo Finance and npm, Zepbound's pill-shaped buttons.

**The situation.** Dev wants one page that shows every part of the staff console, so everyone builds screens from the same pieces. The markup is given; you write **all** the CSS. Save this as `c1.html`:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Corner Cup - staff UI kit</title>
  <style>
    /* Your CSS goes here. */
  </style>
</head>
<body>
  <header class="kit-header"><h1>Corner Cup staff UI kit</h1></header>
  <main>
    <section aria-labelledby="h-buttons">
      <h2 id="h-buttons">Buttons</h2>
      <div class="row">
        <button class="btn btn-primary" type="button">Mark ready</button>
        <button class="btn btn-secondary" type="button">Print ticket</button>
        <button class="btn btn-ghost" type="button">Skip</button>
        <button class="btn btn-danger" type="button">Cancel order</button>
        <button class="btn btn-primary" type="button" disabled>Paid</button>
        <button class="btn btn-primary btn-sm" type="button">Small</button>
        <button class="btn btn-secondary btn-icon" type="button" aria-label="Refresh orders">
          <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M13.5 8a5.5 5.5 0 1 1-1.6-3.9M13.5 2.5v3.5H10" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>
        </button>
        <button class="btn btn-primary" type="button" aria-busy="true">Saving</button>
      </div>
    </section>

    <section aria-labelledby="h-pills">
      <h2 id="h-pills">Status pills</h2>
      <div class="row">
        <span class="pill pill-success">Ready</span>
        <span class="pill pill-warning">Waiting</span>
        <span class="pill pill-error">Failed</span>
        <span class="pill pill-info">New</span>
      </div>
    </section>

    <section aria-labelledby="h-tabs">
      <h2 id="h-tabs">Tabs</h2>
      <nav class="tabs" aria-label="Order views">
        <a href="#" aria-current="page">Open</a>
        <a href="#">Ready</a>
        <a href="#">Done</a>
        <a href="#">Cancelled</a>
      </nav>
    </section>

    <section aria-labelledby="h-notices">
      <h2 id="h-notices">Notices</h2>
      <p class="notice notice-info" role="status">The espresso machine is warming up.</p>
      <p class="notice notice-success" role="status">Order 42 is ready.</p>
      <p class="notice notice-warning" role="status">Oat milk is running low.</p>
      <p class="notice notice-error" role="alert">The card reader is offline.</p>
    </section>

    <section aria-labelledby="h-card">
      <h2 id="h-card">A card with a ribbon</h2>
      <article class="card">
        <span class="ribbon">New</span>
        <h3>Cinnamon oat flat white</h3>
        <p>Our winter special, with a shot of caramel.</p>
      </article>
    </section>

    <section aria-labelledby="h-skeleton">
      <h2 id="h-skeleton">Loading skeleton</h2>
      <p>Loading orders...</p>
      <div class="skeleton-card" aria-hidden="true">
        <div class="skeleton skeleton-title"></div>
        <div class="skeleton skeleton-line"></div>
        <div class="skeleton skeleton-line short"></div>
      </div>
    </section>

    <section aria-labelledby="h-drawer">
      <h2 id="h-drawer">Drawer</h2>
      <a class="btn btn-secondary" href="#order-42">Open order 42</a>
    </section>
  </main>

  <div class="drawer-layer" id="order-42">
    <a class="backdrop" href="#" aria-label="Close order 42"></a>
    <aside class="drawer" aria-labelledby="drawer-title">
      <header class="drawer-header">
        <h2 id="drawer-title">Order 42</h2>
        <a class="btn btn-secondary btn-sm" href="#">Close</a>
      </header>
      <div class="drawer-body"><ol class="items"></ol></div>
      <footer class="drawer-footer">
        <button class="btn btn-danger" type="button">Cancel order</button>
        <button class="btn btn-primary" type="button">Mark ready</button>
      </footer>
    </aside>
  </div>
  <script>
    // Fills the drawer with 40 lines so there is something to scroll (JavaScript starts on Day 7).
    const list = document.querySelector(".items");
    for (let i = 1; i <= 40; i++) {
      const li = document.createElement("li");
      li.textContent = "Line " + i + ": flat white, oat milk";
      list.append(li);
    }
  </script>
</body>
</html>
```

**What to do.** Write the CSS so that:
1. **Buttons:** one base class `.btn`, then four variants (`.btn-primary`, `.btn-secondary` with a border, `.btn-ghost` with no background, `.btn-danger`), a small size (`.btn-sm`) and a square icon button (`.btn-icon`, 36 by 36 px). Every state is styled: hover (darker), pressed (`:active`, moves down 1 px), keyboard focus (a clear ring with `:focus-visible`), disabled (half opacity, a "not allowed" cursor, no hover change), and loading (`aria-busy="true"`, a small spinning circle drawn with `::after`).
2. **Status pills:** four tones, fully rounded, never wrapping, each a tinted background with dark text.
3. **Tabs:** an underline row; the current tab (`aria-current="page"`) has a 2 px brand line sitting exactly on the row's 1 px line; the others turn darker on hover. On a 360 px phone the row scrolls sideways by itself, not the page.
4. **Notices:** four tones, each with a 4 px bar on the left in the text's colour.
5. **The ribbon:** a diagonal "NEW" band across the card's top-right corner, cut off cleanly by the card's edge.
6. **The skeleton:** grey blocks that pulse, and stop for people who ask for reduced motion.
7. **The drawer:** hidden until the "Open order 42" link is followed. It then appears as a panel on the right (full height, at most 28 rem wide, the full width on a phone) over a dimmed page; its title and buttons stay put and only the lines scroll. **No JavaScript:** look up the `:target` pseudo-class.

**How you know you are right.**
- At 1000 px and at 360 px nothing scrolls sideways.
- Every text-and-background pair passes 4.5 : 1 in the DevTools colour picker.
- Tab through the page: every button and link shows your ring; the disabled button cannot be clicked.
- Open the drawer at 1000 by 700 and at 360 by 640: it fills the height, the footer stays visible, the lines scroll.
- With **Reduce motion** on (macOS Accessibility settings, or DevTools Rendering, "Emulate CSS prefers-reduced-motion"), nothing pulses or spins.

**Hints.**
1. Put everything the variants share on `.btn` (display, padding, radius, font, transition); a variant then only sets colours. That is the same idea as AgentDesk's `cva` base string plus variants.
2. A border with no colour (`border-left: 4px solid`) takes the text colour (`currentColor`). For the ribbon: the card needs `position: relative` and `overflow: hidden`; the ribbon is `position: absolute` and `transform: rotate(45deg)`.
3. For the tabs: a scrolling row clips anything outside its box, so draw the row's line *inside* it with `box-shadow: inset 0 -1px 0 ...`. For the drawer: `:target` matches the element whose id is in the address after `#`; the scrolling middle needs `flex: 1` and `min-height: 0` (Session 5).

**Hint 4 (the docs):** MDN on `:target` (https://developer.mozilla.org/en-US/docs/Web/CSS/:target), `:focus-visible` (https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-visible), `:disabled` (https://developer.mozilla.org/en-US/docs/Web/CSS/:disabled), `transform` (https://developer.mozilla.org/en-US/docs/Web/CSS/transform) and `prefers-reduced-motion` (https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion).

**Questions an interviewer might ask next:**
- How do you design a button component so that adding a fifth variant touches one place only?
- Why `:focus-visible` and not `:focus`? Why must a disabled button not react to hover?
- AgentDesk's tabs put the selected line on the row's border with a -1 px margin. When does that trick break?
- How would you make the drawer accessible (focus moves into it, Escape closes it, focus returns)? Which of those needs JavaScript?
- Why is an alert announced with `role="alert"` and a normal message with `role="status"`?

**Extra challenge.** Inspect two real sites in your own Chrome (DevTools, right-click, Inspect): the buttons on fda.gov and the tabs on finance.yahoo.com. For each, write down the selector, the properties that make the shape, and one thing their CSS does that yours does not.

---

## The project - style Corner Cup's four pages

**Your project:** the four pages you built on Day 1, tidied into one site in `d2/start/`. Today they get one shared stylesheet that survives a phone, a tablet and a laptop. You type every line; the lesson's build steps and the exercises above teach each piece, and `SOLUTIONS.md` is behind the solution gate.

### Part A - What I changed in your Day 1 pages, and why
I fixed only what blocks today's work or is a real defect. Your structure, your content and your four pages are kept.

| # | Change | Why |
|---|---|---|
| 1 | One brand name, **Corner Cup**, on every page (you had Coffee Shop, Kitchen Notes and Lab Coffee) | one site, one brand; the header and footer repeat it |
| 2 | One `<h1>` per page (the home and menu pages had two) | one main heading per page is what screen-reader users like Rahul navigate by |
| 3 | The unused `lemon-pasta.jpg` now shows on the recipe page, with alt text, a width and a height | an image with a size reserves its space, so the page does not jump while it loads |
| 4 | `&` in the menu caption written as `&amp;` | a bare `&` can be misread as the start of a character code |
| 5 | The recipe teaser on the home page matches the recipe page | links must not promise something the page does not have |
| 6 | The copyright year is 2026 everywhere | consistency |
| 7 | Every `nav` has an `aria-label` | screen readers announce which navigation it is |
| 8 | The email is `info@cornercup.example` | `.example` is reserved for documentation, so the address can never reach a real person |
| 9 | The login form still posts to `/login`, with no server yet | the server arrives on Day 14; today only its look changes |
| 10 | The recipe article's content is wrapped in `div.recipe-body` | Grid needs two items to place side by side: the figure and the text |

**Your own change (kept):** you moved the stylesheets into `start/css/`. That is how real projects are organised, and the lesson's paths follow it (`css/style.css` from the home page, `../css/style.css` from the pages folder).

### Part B - What you build, session by session
| When | Task | Done when |
|---|---|---|
| Session 1 | The build steps 1 to 8: basics, headings, cards, buttons, page width, nav, and **one stylesheet linked from all four pages** | all four pages share one look; "Place order" is blue only on the home page |
| Session 2 | Fix "Place order" without editing `old.css` and without `!important`; brand colours as custom properties; a visible `:focus-visible` ring | every order button is brown; Tab shows a ring on every link and button |
| Session 3 | `border-box` everywhere; `65ch` reading width; long titles truncated; shadows | no page scrolls sideways at 360 px |
| Session 4 | The header with Flexbox; the gallery with `auto-fit`, equal heights, buttons aligned; the **mix-and-match drill**: header and gallery each built two ways, with two decision records | 1 column at 360 px, 2 at 700, 4 at 1000 and above; the header wraps cleanly |
| Session 5 | The sticky header, a "New" badge, press feedback with reduced motion | the header stays at the top; motion stops with Reduce motion on |
| Saturday lab | **E0** (a page from nothing), **E1** including part 4 (the sign-in card on `pages/login.html`), **M1** (on your home page), **H1** (the staff board, in `h1.html` beside your site), **C1** (the staff UI kit, in `c1.html`: buttons in every state, status pills, tabs, notices, a ribbon, a skeleton, a drawer) | each exercise's "How you know you are right" checks pass |
| Stretch | Style `pages/menu.html` (a readable table: striped rows, right-aligned prices) and `pages/recipe.html` (the figure beside the text from 700 px, stacked below) | both look finished at 360 and 1440 px |

### Done when (check every item yourself)
- [ ] All four pages link `css/style.css` (or `../css/style.css`), and only the home page links `old.css`.
- [ ] `old.css` is unchanged, and no `!important` appears in your `style.css`.
- [ ] No page scrolls sideways at 360 px.
- [ ] Tab reaches every link and button, with a visible ring.
- [ ] Text contrast is at least 4.5 : 1 (check in the DevTools colour picker).
- [ ] The gallery shows 1, 2 and 4 columns at 360, 700 and 1000 px.
- [ ] H1's order list scrolls by itself while the top bar stays, at 1440 and at 360 px.
- [ ] C1: every button state works (hover, pressed, focus, disabled, loading), every colour pair passes 4.5 : 1, the tabs scroll by themselves at 360 px, and the drawer opens from its link with no JavaScript.
- [ ] You can explain every rule in your `style.css` aloud.

### Hand in (in your journal, `cc-course/journal/WEEK_01.md`)
1. A copy of your finished site in `d2/site-done/`.
2. Screenshots of the home page at 360 and 1440 px, `pages/login.html` at 360 px, and `h1.html` at 360 px.
3. Your two decision records from the mix-and-match drill.
4. For every exercise: how long you worked, whether you opened its solution (and when), and what you rewrote from memory the next day.
5. Three things that surprised you, and one thing that still feels shaky.
