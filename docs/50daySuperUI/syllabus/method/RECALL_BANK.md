# Recall bank

**How to use it** (`RUNBOOK.md`, section 8): every weekday hour opens with 3 to 5 questions that are due. **Cover the answer column**, answer aloud or in writing, then check. Right: the next due date moves out (1, 3, 7, 14, then 30 days). Wrong or partly: due again tomorrow. New questions are added at the end of every session (1 or 2 per session).

| # | Question | Answer | From | Next due | Interval (days) |
|---|---|---|---|---|---|
| 1 | Name the steps between typing a web address and seeing the page. | DNS lookup, TCP connection, TLS handshake, the HTTP request, the response, then the browser renders it. | Day 1 | Mon 14 Dec | 1 |
| 2 | `curl` exits with 6, 7 or 28. What does each tell you? | 6: the name could not be resolved (DNS). 7: nothing accepted the connection (refused). 28: it timed out. | Day 1 | Mon 14 Dec | 1 |
| 3 | What does a 404 mean, and what does a 500 mean? Who has to fix each? | 404: the thing asked for does not exist (the request or a link is wrong). 500: the server failed while answering (the server's code must be fixed). | Day 1 | Tue 15 Dec | 1 |
| 4 | Why `<button>` and not a `<div>` with a click handler? | A button gets keyboard focus, works with Enter and Space, and is announced as a button by screen readers. A div gets none of that. | Day 1 | Tue 15 Dec | 1 |
| 5 | A form searches the menu, and another logs you in. GET or POST for each, and why? | Search: GET, so the query is in the URL and can be bookmarked. Login: POST, so the password travels in the body, not the URL, history or server logs. | Day 1 | Wed 16 Dec | 1 |
| 6 | What is a landmark, and who uses it? | A region with a role (`header`, `nav`, `main`, `footer`). Screen-reader users jump between them instead of listening from the top. | Day 1 | Wed 16 Dec | 1 |
| 7 | A site works on a laptop but a phone warns about its certificate. What is the most likely cause? | The server sends only its own certificate, not the intermediate one; the laptop had it cached, the phone did not. | Day 1 | Thu 17 Dec | 1 |
| 8 | Specificity of `#a .b:hover` and of `div p.b`. Which wins? | `#a .b:hover` is (1, 2, 0); `div p.b` is (0, 1, 2). The first wins: one id beats any number of classes. | Day 2 | after the session that teaches it | 1 |
| 9 | `width: 340px`, padding 16 px on each side, border 1 px on each side, default `box-sizing`. How wide is the box? | 374 px. In `content-box` padding and border are added; `border-box` would make it 340. | Day 2 | after the session that teaches it | 1 |
| 10 | A heading's bottom margin is 24 px and the paragraph's top margin is 16 px. How big is the gap? | 24 px. Vertical margins collapse into the larger one. | Day 2 | after the session that teaches it | 1 |
| 11 | When Flexbox, and when Grid? | One axis (a row or a column of items sharing space): Flexbox. Rows and columns that must line up: Grid. Nest them: Grid for the page, Flexbox inside components. | Day 2 | after the session that teaches it | 1 |
| 12 | Why does a flex child refuse to scroll until it gets `min-height: 0`? | A flex item's minimum size is, by default, its content's size, so it never gets smaller than its content and never needs to scroll. `min-height: 0` removes that minimum. | Day 2 | after the session that teaches it | 1 |
| 13 | Why is `height: 100vh` wrong on a phone, and what replaces it? | `vh` assumes the browser's toolbars are hidden, so the element is taller than what you can see. `100dvh` follows the real visible height. | Day 2 | after the session that teaches it | 1 |
| 14 | Name three things that create a stacking context. | `position` with a `z-index`; `opacity` below 1; `transform` (also `filter`). | Day 2 | after the session that teaches it | 1 |
| 15 | What does `flex: 1` mean in full? | `flex: 1 1 0%`: it may grow and shrink, and starts from zero, so spare space is shared equally. | Day 2 | after the session that teaches it | 1 |
| 16 | `auto-fit` vs `auto-fill` with fewer items than columns? | Both make as many columns as fit. `auto-fill` keeps the empty columns; `auto-fit` collapses them, so the items stretch. | Day 2 | after the session that teaches it | 1 |
| 17 | From `pages/menu.html`, how do you link `style.css`, which sits one folder up? | `<link rel="stylesheet" href="../style.css">`. `..` means the folder above. | Day 2 | after the session that teaches it | 1 |
