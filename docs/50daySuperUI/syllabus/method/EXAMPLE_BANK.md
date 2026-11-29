# Example bank

Good real-life examples, reusable across days (`TEACHING_CHARTER.md`, Appendix A6). Before inventing a new example, look here: later days should **build on** these (same shop, same people, new layer). Add every new good example after each day.

The Day 1 story world: **Corner Cup**, a small coffee shop with a new ordering website. People: **Meera** (customer), **Priya** (owner), **Rahul** (a regular who uses a keyboard and screen reader), and **you** (the engineer). Stack hinted at: a FastAPI order service behind nginx, in a container.

| Concept | Scenario | Setting | Numbers | What breaks without it | Day |
|---|---|---|---|---|---|
| Loopback vs all interfaces | uvicorn must listen on `0.0.0.0` inside a Docker container, but on `127.0.0.1` on an office laptop | FastAPI, Docker | - | a colleague on the office network opens your half-finished work | 1 |
| DNS and TTL | Corner Cup moves to a new server and its address changes | hosting move | TTL 3600 s | customers split between old and new server for up to an hour; lower the TTL a day before | 1 |
| Refused vs timeout | the order service crashes at 8:50 vs a firewall rule changed by mistake | operations | instant refusal vs hang | the wrong fix is applied (restart vs fix the firewall) | 1 |
| Certificate chain | the phone trusts a few dozen root authorities; the server shows leaf and intermediate | TLS | root, intermediate, leaf | a missing middle link makes some phones warn | 1 |
| Diagnostic tools | `dig` and `curl -v` against a copy of the shop on your laptop | laptop | five minutes | guessing, or asking Priya to "try again" | 1 |
| Time to first byte | the order page "takes forever" and Priya blames the shop's internet | slow database query | wait before first byte dominates | blaming the network and buying a faster one | 1 |
| Status codes | a mistyped `/mnu` link gives 404; a crash in the order code gives 500 | HTTP | first digit 4 vs 5 | blaming the wrong side | 1 |
| Caching | price raised from 4.00 to 4.50, but phones show 4.00 | `Cache-Control` | `max-age=86400` | stale prices for a day | 1 |
| Cookies | the basket is remembered by a cookie | sessions | `Set-Cookie: basket=abc123` | without `HttpOnly`, an injected script can steal it | 1 |
| HTTP/3 and QUIC | Meera on a train with a patchy signal | mobile network | one lost packet | on HTTP/2 over TCP one drop stalls every image | 1 |
| Landmarks and headings | an order page built only from `<div>` | accessibility | - | a screen-reader user must listen from the top | 1 |
| GET vs POST forms | search is bookmarkable; login must not be in the address | forms | `?q=oat+flat+white` | a password ends up in history and server logs | 1 |
| Open Graph | a pasted link shows a card with title and picture | sharing | - | a bare link gets fewer taps | 1 |
| Real tables | the price list read cell by cell by a screen reader | HTML tables | "Flat white, regular, 4.50" | a grid of `<div>`s reads as unrelated words | 1 |
| Accessibility tree | the Order button is a styled `<div>` | keyboard and screen reader | - | Rahul cannot reach it with Tab | 1 |
| ARIA | the basket panel opens when tapped | custom widgets | `aria-expanded`, `aria-live` | a screen-reader user is not told the basket opened or the total changed | 1 |
| CORS | a React page on port 3000 calls the FastAPI service on port 8000 | front end and API | different ports | developers blame the API, which answered 200; the browser withheld it | 1 |
| Reverse proxy | nginx holds the certificate and forwards plain HTTP to FastAPI | deployment | - | looking in the Python code for a certificate problem | 1 |
| Missing intermediate | only the leaf certificate was installed on nginx | certificates | - | works on the engineer's laptop, warns on Meera's phone; fixed once on the server | 1 |
| System parts (BFF) | a staff loyalty app and the customer site each get a small BFF | architecture | one API, one database | each front end gets data it does not need | 1 |
| WebSocket | a live "your order is being prepared" screen | real-time | - | polling, or a stale screen | 1 |
| Cascade and specificity | the Order button stays blue because an old `#checkout .btn` rule beats the new `.btn` | legacy stylesheet | 1,1,0 against 0,1,0 | a team reaches for `!important`; fix by matching the score or using `@layer` | 2 |
| Contrast | brown on cream passes, light grey and tan fail | brand colours | 8.46 : 1, 2.85 : 1, 2.23 : 1 (computed) | text that people with low vision cannot read | 2 |
| Opacity | a sold-out card dimmed with `opacity: 0.5` fades its text and the button too | menu card | opacity 0.5 | contrast fails and a tappable button looks disabled | 2 |
| Box model | menu cards `width: 340px` plus padding and border are wider than a phone | content-box | 374 px on a 360 px phone | the page scrolls sideways; invisible on a 1440 px laptop | 2 |
| `100vh` on a phone | the staff board's bottom row hides under the browser toolbar | viewport units | `100vh` versus `100dvh` | buttons cannot be tapped until the user scrolls | 2 |
| Visible focus ring | a designer removed `outline` and Rahul cannot see where he is | keyboard users | 3 : 1 for the ring | keyboard users are lost | 2 |
| Flexbox wrap and gap | the header's logo, links and Order button on a narrow phone | nav bar | `flex-wrap`, `gap`, `margin-left: auto` | three messy lines | 2 |
| Flex minimum size | an order row whose name cannot wrap pushes the Done button off screen | order board | text set to `nowrap` | the button cannot be tapped | 2 |
| Grid `auto-fit` and `minmax` | the menu gallery, one column on a phone and four on a laptop, with no breakpoints | gallery | measured on the styled page: 1 at 360, 2 at 700, 4 at 1000 and 1200 | fixed widths overflow on phones and leave gaps on tablets | 2 |
| `1fr` hidden minimum | the staff board's list will not scroll, and its columns stretch wider than the phone | grid shell | `minmax(0, 1fr)` rows and columns | the page scrolls instead of the list, and sideways | 2 |
| Stacking context | the sign-in popup is trapped behind the header by a card's `transform` | popup | `z-index: 9999` against 10 | raising the number never helps | 2 |
| Meaningful elements | a page built from forty nested `div`s named `box1`, `red-box` | old designer's page | 40 `div`s | the name lies after a rebrand; a `div class="nav"` gives no landmark to screen readers | 2 |
| `span` and inline | `<span class="price">` wraps one number inside a sentence | menu card | an inline `span` ignores `width` and `height` | restyling the price means touching the words around it | 2 |
| `class` and `id` | six cards share `.card`; `#checkout` is one unique section | page structure | 6 cards, 1 checkout | an id used for styling cannot be reused for a second card | 2 |
| Stylesheet fails to load | a misspelt `href` returns a 404 and the page falls back to browser defaults | `style.css` | 404 | an unreadable page if the HTML is not meaningful; readable if it is | 2 |
| CSS silently ignores mistakes | `colour: red` and a missing semicolon | typos | measured: bad line skipped, next line survives | a style that never applies and no error message | 2 |
| Quirks mode | `margin: 10` ignored with `<!doctype html>`, accepted without it | page skeleton | 0 px against 10 px | different results on pages that look the same | 2 |
| Browser default styles | with no CSS: 8 px page margin, 32 px bold `h1`, blue underlined links, grey buttons | the unstyled page | measured | forgetting the browser styles things before you do | 2 |
