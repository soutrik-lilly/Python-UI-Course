# Day 2 - Assignment: style Corner Cup's four pages

**Your project:** the four pages you built on Day 1, tidied into one site in `d2/start/`. Today they get one shared stylesheet that survives a phone, a tablet and a laptop. You type every line; the lesson's build steps and `EXERCISES.md` teach each piece, and `SOLUTIONS.md` is behind the solution gate.

## Part A - What I changed in your Day 1 pages, and why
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

## Part B - What you build, session by session
| When | Task | Done when |
|---|---|---|
| Session 1 | The build steps 1 to 8: basics, headings, cards, buttons, page width, nav, and **one stylesheet linked from all four pages** | all four pages share one look; "Place order" is blue only on the home page |
| Session 2 | Fix "Place order" without editing `old.css` and without `!important`; brand colours as custom properties; a visible `:focus-visible` ring | every order button is brown; Tab shows a ring on every link and button |
| Session 3 | `border-box` everywhere; `65ch` reading width; long titles truncated; shadows | no page scrolls sideways at 360 px |
| Session 4 | The header with Flexbox; the gallery with `auto-fit`, equal heights, buttons aligned; the **mix-and-match drill**: header and gallery each built two ways, with two decision records | 1 column at 360 px, 2 at 700, 4 at 1000 and above; the header wraps cleanly |
| Session 5 | The sticky header, a "New" badge, press feedback with reduced motion | the header stays at the top; motion stops with Reduce motion on |
| Saturday lab | **E0** (a page from nothing), **E1** including part 4 (the sign-in card on `pages/login.html`), **M1** (on your home page), **H1** (the staff board, in `h1.html` beside your site), **C1** (the staff UI kit, in `c1.html`: buttons in every state, status pills, tabs, notices, a ribbon, a skeleton, a drawer) | each exercise's "How you know you are right" checks pass |
| Stretch | Style `pages/menu.html` (a readable table: striped rows, right-aligned prices) and `pages/recipe.html` (the figure beside the text from 700 px, stacked below) | both look finished at 360 and 1440 px |

## Done when (check every item yourself)
- [ ] All four pages link `css/style.css` (or `../css/style.css`), and only the home page links `old.css`.
- [ ] `old.css` is unchanged, and no `!important` appears in your `style.css`.
- [ ] No page scrolls sideways at 360 px.
- [ ] Tab reaches every link and button, with a visible ring.
- [ ] Text contrast is at least 4.5 : 1 (check in the DevTools colour picker).
- [ ] The gallery shows 1, 2 and 4 columns at 360, 700 and 1000 px.
- [ ] H1's order list scrolls by itself while the top bar stays, at 1440 and at 360 px.
- [ ] C1: every button state works (hover, pressed, focus, disabled, loading), every colour pair passes 4.5 : 1, the tabs scroll by themselves at 360 px, and the drawer opens from its link with no JavaScript.
- [ ] You can explain every rule in your `style.css` aloud.

## Hand in (in your journal, `cc-course/journal/WEEK_01.md`)
1. A copy of your finished site in `d2/site-done/`.
2. Screenshots of the home page at 360 and 1440 px, `pages/login.html` at 360 px, and `h1.html` at 360 px.
3. Your two decision records from the mix-and-match drill.
4. For every exercise: how long you worked, whether you opened its solution (and when), and what you rewrote from memory the next day.
5. Three things that surprised you, and one thing that still feels shaky.
