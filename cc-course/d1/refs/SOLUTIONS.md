# Day 1 - Solutions

> **Terms in this file** (DNS, TTL, TLS, SNI, SAN, CORS and so on) are explained, with full forms, in the **Glossary at the end of `LESSON.md`**.

**Do not read this until you have tried the exercise.** For each one: how to think about it, then the answer, then short answers to the interview questions. The answers show *how to reason*; do not memorise them word for word.

---

## E1 - Which of these answers?

**How to think.** Go in the order of the journey: name, connection, security, request. The first step that fails is the answer.

**Answer.**

| Target | What happens | Step | Exit code |
|---|---|---|---|
| `https://example.com` | `dig` returns an `ANSWER SECTION` with an address and a TTL; `curl -I` returns `HTTP/... 200` | all steps fine | 0 |
| `http://127.0.0.1:9999/` | `curl: (7) Failed to connect to 127.0.0.1 port 9999 after 0 ms: Couldn't connect to server`. It is instant: nothing is listening on that port | step 2, connection (refused) | 7 |
| `http://no-such-name.invalid/` | `curl: (6) Could not resolve host: no-such-name.invalid` | step 1, DNS | 6 |
| `http://127.0.0.1:8000/` | `HTTP/1.0 200 OK` and the page | all steps fine | 0 |

Your IP address and TTL for `example.com` will differ from anyone else's. What matters is that you read them from the `ANSWER SECTION` (the address is after `IN A`, and the TTL is the number just before `IN`).

**Interview answers.**
- *Why lower the TTL an hour before a migration?* Computers keep the old answer for as long as the old TTL said. If you lower it at least one old TTL ahead of the change, then at cutover everyone asks again within a minute and moves together. Raise it again afterwards, because a very low TTL means more lookups.
- *Refused vs timeout?* Refused: the computer is reachable and replied "nobody listens on that port" at once. Look at whether the program is running, its port and its address. Timeout: no reply at all. The program is frozen, or a firewall throws packets away. Look at logs, firewalls and the route.
- *HEAD?* It returns the status line and headers a `GET` would, with no body. Use it for cheap health checks, link checkers and "has it changed?" tests (`curl -I`).
- *Listening on a port, and `0.0.0.0` vs `127.0.0.1`?* On a Mac: `lsof -nP -iTCP:PORT -sTCP:LISTEN`. A server on `127.0.0.1` can only be reached from this computer. On `0.0.0.0` it can be reached from anything that can reach any of your network addresses (Python's server does this by default), which on an office network is usually not what you want.

---

## E2 - A recipe page that works for everyone

**How to think.** Structure first, content second. Decide the regions (banner, navigation, search, main, footer), then the headings (one `<h1>`), then fill each region with the element that *means* what it holds: a list for ingredients, an ordered list for steps, a label for the search box.

**Answer.**

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Lemon Pasta - Kitchen Notes</title>
  <meta property="og:title" content="Lemon pasta - Kitchen Notes">
</head>
<body>
  <header>
    <p>Kitchen Notes</p>
    <nav aria-label="Main">
      <ul><li><a href="/">All recipes</a></li><li><a href="/about">About</a></li></ul>
    </nav>
    <search>
      <form action="/search" method="get">
        <label for="recipe-search">Search recipes</label>
        <input id="recipe-search" name="q" type="search">
        <button type="submit">Search</button>
      </form>
    </search>
  </header>
  <main>
    <article>
      <h1>Lemon pasta</h1>
      <p>Serves two. Twenty minutes.</p>
      <img src="lemon-pasta.jpg" alt="A bowl of spaghetti with lemon zest and black pepper">
      <h2>Ingredients</h2>
      <ul>
        <li>200 g spaghetti</li>
        <li>1 lemon, zested and juiced</li>
        <li>30 g butter</li>
      </ul>
      <h2>Method</h2>
      <ol>
        <li>Boil the spaghetti until just tender.</li>
        <li>Melt the butter, add the lemon zest and juice.</li>
        <li>Toss the pasta in the sauce with a splash of the cooking water.</li>
      </ol>
    </article>
  </main>
  <footer><p>&copy; 2026 Kitchen Notes</p></footer>
</body>
</html>
```

(The image will show as broken unless you put a photo called `lemon-pasta.jpg` next to the page. That is fine for this exercise. Use your own photo, never one from work.)

**A different way.** `<form role="search">` instead of `<search>` works in older browsers, and gives the same search landmark.

**Interview answers.**
- *One `<h1>`; skipped levels?* The `<h1>` is the title of the page in the outline that screen-reader users navigate by. Jumping from `<h2>` to `<h4>` leaves a hole in that outline. How big the text looks is CSS's job.
- *Why is a `<header>` inside `<article>` not the banner?* The banner is the page-level region. A `<header>` inside `<article>`, `<section>`, `<main>`, `<nav>` or `<aside>` is just that part's own header.
- *GET vs POST?* GET puts `?q=latte` in the web address (you can bookmark it, it appears in logs). POST puts the data in the body (for changes or private data; not bookmarkable).
- *When is `alt=""` correct?* For purely decorative images, or ones that only repeat the text next to them, so screen readers skip them instead of reading noise.

---

## M1 - The login form

**How to think.** Group the problems. (1) **Names**: the fields have placeholders, not labels. (2) **Controls**: the "button" is a `<div>`, so it has no role, cannot be reached with Tab, and is not inside a form, so Enter cannot submit. (3) **Structure**: no `lang`, no `<main>`, no `<h1>`, no landmarks. Fix one family at a time and re-test.

**Answer.**

```html
<!doctype html>
<!-- Faults fixed: (1) fields had only placeholders, now real labels;
     (2) the "button" was a div, now a real button inside a form;
     (3) no lang, main or h1, now added -->
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sign in - Lab Coffee</title>
</head>
<body>
  <header>
    <p>Lab Coffee</p>
  </header>
  <main>
    <h1>Sign in to see your orders</h1>
    <form action="/login" method="post">
      <label for="email">Email</label>
      <input id="email" name="email" type="email" autocomplete="email">
      <label for="password">Password</label>
      <input id="password" name="password" type="password" autocomplete="current-password">
      <button type="submit">Log in</button>
    </form>
  </main>
  <footer>
    <p>&copy; 2026 Lab Coffee</p>
  </footer>
</body>
</html>
```

**A different way.** Keep the `<div>` and add `role="button"`, `tabindex="0"` and key handling in JavaScript. It can be made to work, but you need code you have not learned yet, it is still not inside a form (so Enter still does not submit), and you must rebuild everything `<button>` gives you for free. That is why the first rule of ARIA is "use the real element".

**Extra challenge answer.**

```
# HttpOnly: page scripts cannot read it, which limits what an injected script can steal
# Secure: the browser only sends it over https
# SameSite=Lax: not sent on most requests started from other sites (Strict is stricter)
Set-Cookie: session=abc123; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=3600
```

**Interview answers.**
- *What would a screen reader say?* For the broken page: roughly an unlabelled edit box for each field (Chrome names them from the placeholder), then plain text "Log in" that cannot be reached. For the fixed page: the banner, the main region, a heading, "Email, edit text", "Password, protected edit text", and "Log in, button". (Exact speech varies by screen reader; the accessibility pane shows names and roles.)
- *Why `<button>` and not a `<div role="button">`?* The real element brings focus, Enter and Space activation, the button role and form submission for free. The div needs all of it rebuilt by hand.
- *Why is a placeholder not a label?* It vanishes when you type, it is not a visible label (the W3C requires labels on inputs), and Chrome only uses it as a fallback name.
- *What do the input types give you?* The right keyboard on phones, built-in checking, a masked password box, and password managers recognise the fields.

---

## M2 - The page that takes forever

**How to think.** "Slow" hides which step is slow. Measure each step for the slow page and for a fast page, and compare. If connecting is quick but the first byte is late, the server is slow to *start* answering. If the first byte is quick but the total is long, the data is slow to *arrive*. The fast page is your comparison.

**Answer.** Measured with `curl -w` (real output):

```
connect 0.000237s  first byte 0.000620s  total 0.000669s     <- the fast server
connect 0.000237s  first byte 1.500838s  total 1.500896s     <- the slow server
```

Connecting took the same time. The wait is entirely before the first byte, so **the server spends about 1.5 seconds working before it sends anything.** In DevTools, the long bar is "Waiting for server response (TTFB)"; "DNS Lookup" and "Initial connection" are tiny.

Your five lines might read: *Slowest step: waiting for the server's first byte (1.5 s vs 0.0006 s on the fast server). Ruled out: DNS (not involved, connected by address), connecting (0.0002 s), TLS (plain http), download (almost no time after the first byte). Change: find out why the server needs 1.5 seconds (the code path or a slow query), then speed it up or remember the answer (cache it). A faster network would not help.*

**Extra challenge answer.** `http://127.0.0.1:8000` and `http://127.0.0.1:8001` have the same scheme and host but **different ports**, so they are different origins. The server will still receive and answer the request, but the **browser** will not hand the response to the page unless the server agrees (CORS, Day 14).

**Interview answers.**
- *What is TTFB?* Time to first byte: from sending the request to the first byte of the answer. It includes one round trip plus however long the server spends producing the answer.
- *Would HTTP/2 or HTTP/3 fix this?* No. They reduce connection and multiplexing costs. Here, connecting already takes 0.0002 s and the delay is the server's work.
- *If DNS were slow? If the download were?* Slow DNS shows as a long "DNS Lookup" bar (`time_namelookup` in curl). A slow download shows as a long "Content Download" bar (total minus first byte).
- *Which cache headers would help, and the risk?* `Cache-Control: max-age=N` (or `no-cache` with an `ETag` for cheap checks) lets repeat visitors skip the wait. The risk is stale content, and personal pages ending up in a shared cache (use `private` or `no-store`).

---

## H1 - Staging works on my laptop, phones show a certificate warning

**How to think.** Do not guess. A certificate check has three parts: is the **chain** complete, does the **name** match, are the **dates** valid. Plus: did you even ask by **name** (SNI)? For each case, find which one fails, point at the line that proves it, and decide who must act. Almost always the server operator does, unless the evidence points at *your* clock or the way *you* connected.

**Answer.**

| Case | Cause | The line that proves it | Fix, and who |
|---|---|---|---|
| **A** | **Chain**: the server sent only its own certificate and forgot the intermediate | "unable to get local issuer certificate", and the chain listing shows only **one** certificate (number 0), not two | **Operator**: configure the server to send the full chain (leaf plus intermediate) |
| **B** | **Dates**: the certificate is not valid yet | "certificate is not yet valid", and `notBefore` is the year 2036 while `date` says 2026 | **Operator** if the certificate was issued with a wrong start date (re-issue it). **You**, if it were instead *your own clock* that was wrong. Check `date` first |
| **C** | **Name (SAN)**: the certificate lists the wrong names | "no alternative certificate subject name matches", and the SAN list is only `other.example.com`, with the chain itself fine | **Operator**: re-issue a certificate whose names include the host |
| **D** | **SNI**: the server gives the right certificate only when you ask by name | by IP it fails with a name mismatch, but with `--resolve ... https://staging-d.example.com/` (which sends the name) it works | **You**: connect by name, not by IP. **Operator**: set a sensible default certificate |

The difference between **C and D** is the point. Both say "no alternative subject name matches". In C the name really is not in the certificate, so asking differently does not help. In D the server has the right certificate but only sends it if you ask by name.

**The proxy note.** Staging sits behind a reverse proxy that ends TLS, so **the reverse proxy is the component that must hold the certificate** (the full chain, for the staging name). The application behind it can speak plain HTTP on the private network. A certificate problem is therefore a proxy setup problem, not an application bug.

**A message she could forward.** *"There are four separate causes. A: the server is missing its intermediate certificate, so devices that do not already hold it fail. B: the certificate on this one starts in 2036, so it needs re-issuing. C: the certificate is for other.example.com, so it needs re-issuing with the right name. D: the right certificate is only sent when the name is requested, so use the hostname, and set a default certificate. All four fixes are on the server side, and the certificate lives on the reverse proxy."*

**Extra challenge answer.** With public lifetimes shrinking toward 47 days, a calendar reminder will not survive. Issuance and renewal must be **automatic** (a managed certificate service, or an automated client on the proxy), with **monitoring of days left** and an alert long before the date.

**Interview answers.**
- *Why does the same server pass on a laptop and fail on a phone?* The laptop already has, or can fetch, the missing intermediate, so it completes the chain itself. A client that trusts only the root and is sent only the leaf cannot. Fix the server once, not every device.
- *What is in the first message of a TLS handshake, and why does a proxy need the name?* The TLS versions it speaks, the protocols it wants (`h2`, `http/1.1`) and the server name (SNI), all readable on the wire. A proxy hosting many sites on one address needs the name before anything is encrypted so it can choose the right certificate and the right back end.
- *Root, intermediate, leaf?* The root is the trusted anchor already installed in the client. An intermediate is signed by the root and signs leaf certificates. The leaf is the server's own certificate. The server must send the leaf and its intermediates; the client supplies the root.
- *What does the server see when a client rejects the certificate?* Only an alert message from the client (for example "unknown ca"), after the fact. The client decides, and the server is told afterwards.

---

## The lab

**Lab 1: the annotated request.** A good `request-diagram.md` has the five steps and one line for each header. For `curl -v` against Python's server, those are:

- **Request headers:** `Host` (which site: one address can host many), `User-Agent` (which program is asking), `Accept` (which formats it can take).
- **Response headers:** `Server` (the software answering), `Date` (when the answer was made), `Content-type` (what kind of data is in the body), `Content-Length` (how many bytes), `Last-Modified` (when the file last changed, so a browser can ask later whether its copy is stale).
- **The steps:** DNS (`127.0.0.1` is an address already, so no lookup), TCP (connect to port 8000), TLS (none: the address starts with `http://`), HTTP (the request and `200 OK`), server (Python reads `index.html` and sends it).

**Lab 2: the two pages.** Compare structure, not wording: a banner with a named navigation and a labelled search, one `<h1>` per page, a recipe card as an `<article>`, a real table with `<caption>` and `<th scope>`, and `aria-current="page"` on the current link. Checking by Tab and by the Accessibility pane is what proves it works.
