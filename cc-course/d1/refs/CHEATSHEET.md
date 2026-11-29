# Day 1 - Cheat sheet
One page. Keep it open while you build. Everything here is explained in `LESSON.md`.

## The journey and how it fails
| # | Hop | Question | Symptom | curl exit | First tool |
|---|---|---|---|---|---|
| 1 | DNS | where is the name? | could not resolve host | 6 | `dig NAME` / `python3 dnsq.py NAME` |
| 2 | TCP | anyone listening, reachable? | refused (instant) / timeout (silence) | 7 / 28 | `curl -v URL`, `lsof -nP -iTCP:PORT -sTCP:LISTEN` |
| 3 | TLS | right party, in private? | certificate problem | 60 | `python3 tlscheck.py HOST PORT` |
| 4-5 | HTTP | request and answer | 4xx you, 5xx the server | 0 | `curl -i URL`, `curl -I URL` |
| 6 | Render | what does the browser make of it? | unusable page | 0 | DevTools Elements, Accessibility |

## Addresses
`127.0.0.1` this machine only | `localhost` name for it | `0.0.0.0` bind to every interface (exposes the service) | `192.168.x.x`, `10.x.x.x` private LAN | one port, one listener.
Serve safely: `python3 -m http.server --bind 127.0.0.1 8000`.

## DNS
Chain: your resolver (hosts file, cache) -> recursive resolver -> root -> TLD -> authoritative. Records: **A** IPv4, **AAAA** IPv6, **CNAME** alias, **TXT** text, MX mail, NS name servers. **TTL** = how long others may remember the answer. No admin rights? `curl --resolve NAME:PORT:IP URL`.

## TLS
ClientHello (versions, `h2`/`http/1.1`, **SNI** name, all in the clear) -> ServerHello -> encrypted: certificate chain (**leaf + intermediate**) -> client checks **chain to a trusted root**, **name**, **dates**. Failure classes:
| Verdict | Cause | Owner |
|---|---|---|
| NAME (62, 64) | cert names do not include the host, or no SNI was sent | operator (reissue) / client (connect by name) |
| EXPIRED (10) | end date passed | operator (renew, automate) |
| NOT YET VALID (9) | start date in the future | operator, or fix your clock |
| CHAIN / SELF-SIGNED (20, 21, 18) | intermediate missing or issuer untrusted | operator: send the full chain |
Never `curl -k` as a fix.

## HTTP
Request: line, headers, blank line, body. Methods: GET read, HEAD headers only, POST submit, DELETE remove (405 + `Allow` if not allowed).
| Class | Meaning | Who acts |
|---|---|---|
| 2xx | success (`200`, `201`) | nobody |
| 3xx | go elsewhere (`301` + `Location`, `304` unchanged) | client |
| 4xx | you asked wrongly (`404`, `405`) | caller |
| 5xx | the server failed (`500`) | operator |
Headers: `Host`, `User-Agent`, `Accept` | `Content-Type`, `Content-Length` | `Date` | `Cache-Control`, `ETag`, `Set-Cookie`, `Cookie` | `Location`. Versions: 1.1 text, 2 binary and multiplexed, 3 over QUIC (UDP).

## Cache and cookies
`max-age=N` reuse for N seconds | `no-cache` store but **ask first** | `no-store` never store | `private` / `public`. `ETag` -> `If-None-Match` -> `304`. No `Cache-Control` still caches.
Cookie: `Set-Cookie` -> browser stores -> `Cookie` sent back. `HttpOnly` (scripts cannot read) | `Secure` (https only) | `SameSite=Strict/Lax/None` (`None` needs `Secure`) | `Max-Age` (none = session).

## Origins and proxies
Origin = **scheme + host + port**. A page cannot **read** another origin's response unless that server opts in (CORS, Day 14); the server still receives the request. Forward proxy: in front of clients. Reverse proxy: in front of servers (nginx, load balancer, ingress, CDN); it usually **terminates TLS**, so it holds the certificate.

## HTML skeleton and landmarks
`<!doctype html>`, `<html lang>`, `<meta charset>`, `<meta viewport>`, `<title>`; then `<header>` (direct child of body = banner), `<nav aria-label>`, `<search>`, **one** `<main>`, `<footer>` (contentinfo). `<section>` and `<form>` are landmarks only when **named**. One `<h1>`; never skip a heading level.

## Forms and accessibility
Every field: `<label for="x">` + `id="x"`; right `type`; a `name`; a real `<button type="submit">` (Enter needs it with two or more fields). GET puts `?q=` in the URL, POST in the body. Name sources: label, own text, `alt`, `aria-label` (last). Real controls only are in the Tab order. Native element first, ARIA second.

## Runbook: 'the site is down'
1. `dig NAME` -> no answer: DNS. 2. `curl -v URL` -> exit 7 nothing listening; exit 28 frozen or firewalled. 3. `tlscheck.py HOST 443` -> name, expiry, chain or clock. 4. `curl -I URL` -> 4xx the caller, 5xx the operator. 5. Open it with the keyboard and the accessibility tree.

## Checks (run from the `day-01` folder)
`python3 check/semcheck.py FILE.html` | `check_build.py index.html menu.html` | `check_diagram.py request-diagram.md --url URL` | `check_e1.py`, `check_e2.py`, `check_m1.py`, `check_m2.py`, `check_h1.py` (the lab must be running for E1, M2, H1).
