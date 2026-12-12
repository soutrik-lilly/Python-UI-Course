# Day 2 assignment - Style the whole Corner Cup site

**Project:** SiteKit, the Corner Cup coffee-shop site (build ladder B1 to B2). **Step:** 2 of the project.
**North star:** the Corner Cup Platform (`docs/50daySuperUI/syllabus/NORTH_STAR.md`). Today is part of release **R0**, the static storefront.
**Builds on:** your Day 1 site (the four pages in `d1/assignments`). **Continues in:** Day 3, which finishes SiteKit v0.1.
**Where to work:** `d2/start/` (a tidied copy of your Day 1 site). Your finished work goes in a folder you name `d2/site-done/`.

## Part A - What I changed in your Day 1 pages, and why

Your four pages already link together, share a navigation list, and use real semantic elements. They disagreed with each other in small ways, so I made the starter consistent. Compare it with your own files, and make these same changes in your own copy if you prefer to work from yours.

| # | In your Day 1 pages | In the starter | Why it matters |
|---|---|---|---|
| 1 | Three brand names: "Coffee Shop", "Kitchen Notes", "Lab Coffee" | "Corner Cup" in every header, title and footer | A site has one name; a stylesheet and a screen reader both rely on consistency |
| 2 | `index.html` and `menu.html` had **two `<h1>`** (the brand and the page title) | the brand is a link with `class="logo"`; each page has exactly one `<h1>` | One main heading per page gives screen-reader users a clear outline |
| 3 | `lemon-pasta.jpg` existed but no page used it | `recipe.html` shows it in a `<figure>` with a real `alt`, `width` and `height` | An unused file is dead weight; an image needs a text description |
| 4 | `Beverages & Pricing` | `Beverages &amp; Pricing` | An ampersand in HTML text should be written as an entity |
| 5 | The home page featured an espresso method; the recipe page was lemon pasta | the home page says "How we make our espresso" and links to the recipe page | A teaser should not contradict the page it points at |
| 6 | Copyright 2024 on two pages, 2026 on two | 2026 everywhere | Small inconsistencies make a site look unmaintained |
| 7 | Only one page labelled its `<nav>` | every page has `aria-label="Main"` | A page with two navigation areas needs labels to tell them apart |
| 8 | `info@coffeeshop.com` | `info@cornercup.example` | Practice content should use a reserved `.example` domain, never a real one |
| 9 | The login form posts to `/login` | unchanged | There is no server yet. On Day 14 you build one with FastAPI, and this form will finally have somewhere to go |
| 10 | The recipe page's image, headings and lists were all direct children of one `<article>` | the image and the text are wrapped in `div.recipe-body` (a `figure` and a `div.recipe-text`) | CSS can only arrange boxes that exist: Grid needs two items to place side by side, and a wrapper gives it two |

I also added what Day 2 needs: the same header and footer on every page, the six drink cards, a "Your order" section, and `old.css`, the leftover stylesheet that causes the blue button.

**Do first (10 minutes):** copy `lemon-pasta.jpg` from `d1/assignments/images` into `d2/start/images/`, open each of the four pages, and click every link.

## Part B - Build (this is the lab in `LESSON.md`)

1. **One stylesheet for four pages.** Link `style.css` from every page, using the right relative path for each (`style.css` from the home page, `../style.css` from the others). (Part 0, Steps 2 to 8.)
2. **The navigation bar** (Flexbox): logo, links and Order button in one row that wraps on a phone. It must look the same on all four pages. (Layout 1.)
3. **The sign-in card** (centring and Grid) on `pages/login.html`. (Layout 2, with exercise E1.)
4. **The drink gallery** (Grid with `auto-fit`) on the home page: equal-height cards, buttons aligned. (Layout 3, with exercise M1.)
5. **The staff order board** (Grid shell, the scroll bug) in its own file `h1.html`. (Layout 4.)
6. **Pages tour (stretch):** a striped, right-aligned menu table; a two-column recipe page.

## Done when

- [ ] All four pages use **one** `style.css`. There are no inline styles, no `!important`, and no id selectors in your CSS.
- [ ] At **360 px** and **1440 px** wide, no page scrolls sideways.
- [ ] The header looks identical on all four pages.
- [ ] The "Place order" button is brown without editing `old.css` (Part 1 shows how).
- [ ] Normal text has a contrast ratio of at least 4.5 : 1 (check one pair in the DevTools colour picker).
- [ ] Pressing Tab shows a visible focus ring on every link and button.
- [ ] The staff board's order list scrolls by itself while the top bar stays put.
- [ ] You can say, for every region you built, which layout tool you used and why.

## Hand in

- The folder `d2/site-done/` with all four pages, `style.css`, `old.css` (untouched) and `h1.html` (the staff board).
- Eight screenshots: each of the four pages at 360 px and at 1440 px.
- A file `NOTES.md` with one sentence per region: the tool and the reason.

## What happens next

Day 3 takes this same site and finishes **SiteKit v0.1**: mobile-first, a dark theme using custom properties, an accessibility pass, and your first Git history with a pull request. Keep your work tidy, because tomorrow you will commit it.
