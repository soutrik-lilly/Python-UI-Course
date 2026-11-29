# Day 2 - Research notes (author only)
Date: 29 Nov 2026. Template: Charter Appendix A5. Evidence rule: only what was read this session is listed as read.

## Primary sources
| Source | Version / date | What it settles |
|---|---|---|
| MDN, Specificity (developer.mozilla.org/en-US/docs/Web/CSS/Specificity) | read 29 Nov 2026 | Specificity is written ID-CLASS-TYPE. Classes, attributes and pseudo-classes add 0-1-0; IDs 1-0-0; types and pseudo-elements 0-0-1; combinators and `*` add nothing. `:is()`, `:not()`, `:has()` take the weight of their most specific argument; `:where()` is 0. Specificity is considered after origin and importance |
| web.dev Learn CSS, Specificity (web.dev/learn/css/specificity) | read 29 Nov 2026 | same rules, with `:is()` and `:not()` examples |
| web.dev, 'The large, small, and dynamic viewport units' (Bramus) | read 29 Nov 2026 | `vh` on mobile is the large viewport, so `100vh` is too tall when the toolbar is showing; `svh`, `lvh`, `dvh`; `dvh` adapts between them; support Chrome 108, Safari 15.4, Firefox 101; caveats: scrollbars are not counted by `vw`; dynamic units are throttled; the on-screen keyboard does not change them |
| web.dev Baseline digests and 'What's new in the web' (2026) | May to Jul 2026 | `:has()`, size container queries and subgrid: Newly available Dec 2023, **Widely available June 2026**. CSS nesting Widely available Feb 2026. `<search>` Widely available Apr 2026. Container style queries Newly available May 2026. `lh` and `rlh` units Widely available May 2026 |
| MDN, Mastering margin collapsing | read 29 Nov 2026 | three cases: adjacent siblings; parent and first/last child with nothing between; empty blocks. Margins of floats and absolutely positioned elements never collapse. Only vertical margins collapse. A new block formatting context on the parent prevents it. Negative-margin rules |
| MDN, Stacking context | read 29 Nov 2026 | `z-index` is only meaningful inside its stacking context; `opacity` below 1, `transform`, `filter`, and `position` with `z-index` create contexts; nested contexts are atomic |
| MDN, `flex` shorthand | read 29 Nov 2026 | `flex: 1` is `1 1 0%`; `flex: auto` is `1 1 auto`; `flex: none` is `0 0 auto`; initial is `0 1 auto`; flex items do not shrink below their min-content size by default |
| CSS Flexbox spec section 4.5 (automatic minimum size), via the CSSWG discussion (csswg-drafts #6260, Tab Atkins Jr., spec editor) | read 29 Nov 2026 | The content-based minimum size is the default; for a scroll container (overflow not `visible`) the automatic minimum is zero; setting `min-height: 0` removes it; this was a deliberate trade-off |
| W3C WCAG 2.2 Understanding SC 1.4.3 and 1.4.11, and WebAIM 'Contrast and Color Accessibility' | read 29 Nov 2026 | Normal text 4.5:1; large text 3:1 (18pt/24px, or 14pt/about 18.67px bold); UI components and focus indicators 3:1; ratios are not rounded (4.499 fails); logos are exempt |
| Mozilla Bugzilla 1154269 and 1042887 | read 29 Nov 2026 | Mozilla's layout engineer explains the same trap and the `overflow: auto` on the flex item alternative |

## Articles (3 or more)
| Title | Author | What I took | What I rejected and why |
|---|---|---|---|
| 'The CSS flex property' / 'The Layout Maestro' | Ahmad Shadeed (ishadeed.com) | the messenger-style example: an `input` with `flex: 1` beside a fixed-width send button; the avatar with `flex: 0 0 70px` | nothing |
| '11 things I learned reading the CSS Grid specification' | Ohans Emmanuel (freeCodeCamp) | `auto-fill` makes empty tracks, `auto-fit` collapses them; margins of grid items do not collapse | nothing |
| 'Difference between auto-fit vs auto-fill' (BYU-Idaho course notes) and TutorialsPoint article | course authors | the `minmax(min(150px, 100%), 1fr)` pattern so a track can shrink on very small screens | the TutorialsPoint wording is thin; used only to cross-check |
| 'Contrast and Color Accessibility' | WebAIM | practical contrast examples and the large-text definition in pixels | nothing |
| web.dev Learn CSS | Google | order of explanation for specificity | nothing |

## Open-source projects (2 or more)
| Repo | File | What it shows | Licence note |
|---|---|---|---|
| tailwindlabs/tailwindcss | `preflight.css` | the reset `*, ::after, ::before { box-sizing: border-box; margin: 0; padding: 0; border: 0 solid }`. Its comments record that they stopped setting `box-sizing` on `html` and inheriting it, because it broke elements like `<details>` whose internal wrapper uses `content-box` | MIT. Summarised, no code copied beyond a one-line selector |
| nuxt/ui (docs at ui3.nuxt.com, ChatPalette theme) | chat-palette theme | a real chat component: root `relative flex-1 flex flex-col min-h-0 min-w-0`, scrolling area `overflow-y-auto flex-1 flex flex-col`, fixed prompt area. This is exactly the fix for a chat list that will not scroll | MIT. Summarised |
| MetaState-Prototype-Project/prototype pull request 285 (public) | chat list component | an automated reviewer recommends adding `min-h-0` so a message list can scroll in a flex or grid stack | not copied |

## Real incidents
| What happened | Source | How it became an example |
|---|---|---|
| `100vh` is too tall on phones while the address bar is showing | web.dev viewport units article | the staff board's bottom is hidden on Dev's phone; the classic mistake |
| a flex or grid child with `overflow: auto` still does not scroll because its flex ancestors cannot shrink | public GitHub issue in the openclaw/openclaw project (an AI-agent project): `.sidebar-content { flex: 1; overflow: auto }` with ancestors that never reset the minimum | the planted bug in the staff board and the 'height chain' idea. I did not independently reproduce that project's bug and cite it only as a public report of the pattern |
| Mozilla bug 1154269 and 1042887 | Bugzilla | the trap is old and recurring, and the cure has been `min-height: 0` or `overflow: auto` on the flex item for years |

## Disagreements and how I resolved them
- A GitHub issue claimed Chromium can 'mask' flex minimum-size problems that show in Firefox. I did not verify this and do not teach it.
- A wiki page for a game mod said a row's automatic minimum is already 0. That is wrong in general (it applies to the main axis of any flex container unless the item is a scroll container). I used the spec editor's explanation instead.
- `line-clamp`: I did not verify the current support status of the unprefixed property, so the lesson teaches the long-standing `-webkit-line-clamp` form and says to check MDN for the standard property.

## Candidate real-life examples and interview questions
Used: the blue button (old ID rule beats new class), card overflow on a 320 px phone (content-box arithmetic), `100vh` on a phone, nav that wraps, menu gallery with `auto-fit`, staff board that will not scroll, a popup trapped behind the page by a stacking context, Rahul's missing focus ring. Interview: specificity of `#a .b:hover` vs `div p.b`; why `flex: 1`; why `min-width: 0`; `auto-fit` vs `auto-fill`; centring methods; why `z-index: 9999` fails; `dvh` vs `vh`; margin collapse.
