# Day 1 - How a web page reaches your screen

## What problem are we solving?

Someone on your team writes: **"the website is down."**

That sentence can mean at least five different things: the name does not resolve, nothing is listening, the security check fails, the server returns an error, or the page loads but is unusable. Each has a different fix and a different owner.

By the end of today you will be able to:

1. **Explain, step by step, what happens** between typing a web address and seeing a page.
2. **Find which step is broken** using a few commands you already have (`curl`, `dig`, your browser).
3. **Write a simple HTML page** that also works with a keyboard and a screen reader.

You do not need to install anything. You need: a Mac terminal, Python 3 (check with `python3 --version`), `curl`, `dig` and Chrome or Edge. Everything that runs on your computer only listens on your own machine (`127.0.0.1`), never on your network.

> **A note on the outputs you will see.** The command outputs below were captured on a Linux computer. On your Mac the wording is a little different (dates, version numbers, sometimes the text of an error). The *shape* is the same, and the shape is what matters.

---

## The whole day in one picture

When you type `https://shop.example.com/menu` and press Enter, this happens, in this order:

```
  YOUR BROWSER                                                  THE INTERNET
  ------------                                                  ------------

  1. DNS    "What is the address of shop.example.com?"
            ------------------------------------------>   [ DNS server ]
            <------------------------------------------   "203.0.113.7"

  2. TCP    "Open a connection to 203.0.113.7, port 443"
            ==========================================>
                                                           [ WEB SERVER ]
  3. TLS    "Prove you really are shop.example.com"
            <==========================================   (sends a certificate)

  4. HTTP   "GET /menu, please"
            ==========================================>

  5. HTTP   "200 OK, here is the HTML"
            <==========================================

  6. RENDER  the browser turns the HTML into the page you see
```

And this is where each step goes wrong, and what you notice when it does:

| Step | The question it answers | When it breaks you see | `curl` exit code |
|---|---|---|---|
| 1. DNS | Where is this name? | "could not resolve host" | 6 |
| 2. TCP | Is something listening there? | "connection refused" (at once) or "timed out" (silence) | 7 or 28 |
| 3. TLS | Is it really them, and is it private? | "certificate problem" | 35 or 60 |
| 4-5. HTTP | What did the server answer? | a 4xx or 5xx status, or the wrong page | 0 (the network was fine) |
| 6. Render | Can a person actually use the result? | blank, broken or unusable page | 0 |

**Keep this picture in your head all day.** Every part below is one piece of it.

The six parts of today:

| Part | Topic | About |
|---|---|---|
| 1 | Steps 1-3: addresses, DNS, TCP, TLS | 35 min |
| 2 | The tools for looking at each step | 10 min |
| 3 | Steps 4-5: what HTTP says (status, headers, cache, cookies) | 20 min |
| 4 | Step 6: what the browser does with HTML | 25 min |
| 5 | Why the meaning of HTML matters (accessibility) | 12 min |
| 6 | The bigger picture: origins, proxies, certificates, and a checklist for "the site is down" | 28 min |

Then a hands-on lab (2 hours), a quick self-test, and exercises in `EXERCISES.md`.

---

# Part 1 - Steps 1 to 3: finding the server and connecting safely

## 1.1 Addresses and ports

Every computer on a network has an **IP address**. Think of it as the street address of a building. A **port** is a numbered door inside that building. One program listens at one door.

```
  one computer, address 127.0.0.1
  +--------------------------------------------+
  |  port 8000  <-- your Python web server     |
  |  port 5432  <-- a database                 |
  |  port 9999  <-- nothing here (door closed) |
  +--------------------------------------------+
```

A web address like `http://127.0.0.1:8000` means: *this address, this door*. If you leave the port out, the browser uses 80 for `http` and 443 for `https`.

| Address | What it means | Who can reach it |
|---|---|---|
| `127.0.0.1` | "this computer" (called loopback). Never leaves your machine | only programs on your computer |
| `localhost` | a *name* your computer turns into `127.0.0.1` | same |
| `0.0.0.0` | when a server *listens* on this, it means "every network connection I have" | anyone who can reach your computer |
| `192.168.x.x`, `10.x.x.x` | a private address inside your home or office network (a LAN) | devices on the same network |
| anything else | a public internet address | anyone |

**NAT in one sentence:** your laptop's private address is not visible on the internet; your router swaps it for the network's one public address on the way out and back again on the way in. That is why many devices share one public address.

**Try it.** Make a folder with a web page and serve it with Python's built-in server:

```bash
mkdir -p ~/day1/mysite && cd ~/day1/mysite
cat > index.html <<'EOF'
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Corner Cup</title></head>
<body><h1>Corner Cup</h1><p>Small-batch coffee.</p></body>
</html>
EOF
python3 -m http.server --bind 127.0.0.1 8000
```

Leave it running. Open `http://127.0.0.1:8000` in your browser: you should see your page. Press Ctrl+C in the terminal to stop it.

**Why `--bind 127.0.0.1`?** If you leave it out, Python's server listens on *every* network connection your laptop has (`python3 -m http.server --help` says "default: all interfaces"). On an office network, other people could then open your files. Keep `--bind 127.0.0.1` unless you really want others to connect.

**Try breaking it.** Start the same server twice on port 8000. The second one fails with `OSError: [Errno 98] Address already in use` (on a Mac the number is 48). One door, one program. To see who is using a port on a Mac: `lsof -nP -iTCP:8000 -sTCP:LISTEN`.

> **Where you will meet it:** every dev server (`localhost:3000`), every container port setting, every firewall rule.
> **Trade-off:** `127.0.0.1` is safe but only you can reach it; `0.0.0.0` lets other devices in, which is sometimes needed and often a mistake.
> **When not to:** do not leave a development server open to the whole network.

## 1.2 DNS: turning a name into an address

People type names; computers connect to addresses. **DNS** (Domain Name System) is the phone book that turns one into the other. Nobody has the whole phone book, so your question is passed along a chain, and each helper remembers the answer for a while:

```
  your browser
      |  "address of shop.example.com?"
      v
  your computer's resolver ---- checks its own memory (cache) and the hosts file first
      |
      v
  a recursive resolver ------- run by your company, your ISP, or a public service;
      |                        it does the legwork and remembers answers
      |--> asks a ROOT server:          "who knows about .com?"       --> "ask the .com servers"
      |--> asks a .COM server:          "who knows example.com?"      --> "ask example.com's own server"
      |--> asks example.com's server:   "address of shop.example.com?" --> "203.0.113.7, remember for 300 seconds"
      v
  the answer comes back to you
```

The "remember for 300 seconds" part is called the **TTL** (time to live). If someone changes the address, computers that remembered the old answer keep using it until the TTL runs out. That is why DNS changes can take time to spread.

A DNS answer is made of **records**. The ones you will meet:

| Record | What it holds | Example |
|---|---|---|
| **A** | an IPv4 address | `example.com` is `203.0.113.7` |
| **AAAA** | an IPv6 address | `example.com` is `2001:db8::7` |
| **CNAME** | "this name is an alias for that name" | `www.example.com` is an alias for `example.com` |
| **TXT** | free text (used to prove you own a domain, and for email security) | `"v=spf1 ..."` |

(There are also **MX** records for email and **NS** records that say which servers are in charge of a domain.)

The **hosts file** (`/etc/hosts` on a Mac) is a small list on your own computer that is checked *before* DNS. That is how `localhost` works.

**Try it.** Ask for a real, public name. You are looking for the `ANSWER SECTION` and the number before `IN A`, which is the TTL in seconds:

```bash
dig example.com
```

Now ask for a name that cannot exist. The name ending `.invalid` is reserved so it never resolves, which makes it a safe test:

```bash
curl -sS http://no-such-name.invalid/ ; echo "exit code: $?"
```

```
curl: (6) Could not resolve host: no-such-name.invalid
exit code: 6
```

That is step 1 failing. Exit code 6 always means "DNS".

> **Where you will meet it:** every request that starts with a name; every "it works by IP but not by name" bug; every deployment that changes a record.
> **Trade-off:** names let you move a service to a new address without telling anyone; caching makes it fast but slows down changes (TTL).
> **When not to:** for local experiments you do not need DNS at all. Use `localhost`.

## 1.3 TCP and UDP: opening a connection

Once you have an address, you open a connection. There are two ways to send data:

| | **TCP** | **UDP** |
|---|---|---|
| What it promises | Data arrives, complete and in order | Nothing: single packets, may be lost |
| Starts with | A short "hello" exchange (the *handshake*: SYN, SYN-ACK, ACK) | Nothing, just send |
| Used for | web pages, APIs, SSH | DNS questions, video calls, and QUIC (the base of HTTP/3) |

A **round trip** is one message out and the reply back. The time it takes is the **RTT**. Opening a TCP connection costs one round trip before any data moves.

When you try to connect to a port there are three possible outcomes:

```
  you --> "can I connect to port 9999?"
              |
              +--> "Yes."                     connected: something is listening
              +--> "No." (right away)         REFUSED: the computer is there, nobody listens on that port
              +--> (silence)                  TIMEOUT: a frozen program, or a firewall throwing packets away
```

**Try it.** Nothing listens on port 9999 on your machine:

```bash
curl -sS http://127.0.0.1:9999/ ; echo "exit code: $?"
```

```
curl: (7) Failed to connect to 127.0.0.1 port 9999 after 0 ms: Couldn't connect to server
exit code: 7
```

Exit code 7 is "refused". Notice `after 0 ms`: a closed door answers instantly. A timeout is exit code 28 and takes as long as you let it (`curl -m 3` stops after 3 seconds).

> **This is the first classic mistake.** "The server is down" and "nothing is listening on that port" are different problems. A refused connection means the computer is up but the program is not running (or you have the wrong port). A timeout means you cannot get an answer at all.

**Why delay matters.** Every step above costs at least one round trip. Suppose the round trip to a server is 80 ms. A brand-new HTTPS page needs roughly: DNS (1) + TCP (1) + TLS (1) + the request and first byte (1) = **4 round trips = about 320 ms** before the server has done any work. Real sites are fast because they reuse connections, remember DNS answers and put content close to you.

> **Where you will meet it:** every network call; every port number you type.
> **Trade-off:** TCP gives reliability but costs setup time; UDP is fast but you must handle lost data yourself.
> **When not to:** do not use "ping works" as proof a service is up. It tests something else and many networks block it.

## 1.4 TLS and HTTPS: making it private and checking who you are talking to

Plain HTTP is readable by anyone along the way. **TLS** wraps the connection so that three things are true: the server proves who it is, nobody else can read the data, and nobody can change it without being noticed. **HTTPS** is just HTTP inside TLS. (The current version, TLS 1.3, is defined in RFC 9846, published July 2026.)

```
  browser                                                  server
     |                                                       |
     |-- "Hello. I want shop.example.com. I can speak ... ->|   (this first message is NOT encrypted)
     |                                                       |
     |<-- "Hello. Here is my certificate chain." ------------|   (from here on, everything is encrypted)
     |                                                       |
     |  The browser checks the certificate:                  |
     |    - is it signed by someone I trust?                 |
     |    - does it say shop.example.com?                    |
     |    - is today between its start and end date?         |
     |                                                       |
     |==== encrypted HTTP request and response =============>|
```

A **certificate** says: "this public key belongs to these names, valid from this date to that date", and it is **signed** by someone else. That someone is a **certificate authority (CA)**. Certificates form a chain, and your computer and browser ship with a list of CAs at the top that they trust:

```
  Root CA            <-- already installed in your computer / browser, trusted
     | signs
     v
  Intermediate CA    <-- the SERVER must send this one along
     | signs
     v
  Leaf certificate   <-- the server's own: "shop.example.com"
```

**Where TLS ends.** Sometimes the web application itself decrypts the traffic. Often a server in front of it does (a *reverse proxy*, see Part 6). Whichever one does needs the certificate.

**Try it.** The safest way to see TLS fail is to speak it to a server that does not understand it. Your Python server from earlier only speaks plain HTTP. Start it again, then in another terminal:

```bash
curl -sS https://127.0.0.1:8000/ ; echo "exit code: $?"
```

```
curl: (35) OpenSSL/3.0.13: error:0A00010B:SSL routines::wrong version number
exit code: 35
```

curl started a TLS hello, and the server answered with plain HTTP text. They cannot understand each other. That is step 3 failing. (Real certificate problems give exit code 60; Part 6 shows the four kinds.)

To look at the certificate of a real, public site (this reads public information only):

```bash
curl -vI https://example.com 2>&1 | grep -E "subject:|issuer:|start date|expire date"
```

If that prints nothing on your Mac, do it in Chrome instead: click the padlock next to the address, then **Connection is secure**, then **Certificate is valid**.

> **On a company network,** the "issuer" you see may be your company's own authority, not the site's. Some companies inspect HTTPS and re-sign it. That is normal there. Look, do not assume, and never install a certificate you do not understand.

> **Where you will meet it:** every `https://` address, every login, every API call with a key in it.
> **Trade-off:** privacy and identity for one extra round trip, but certificates expire and must be renewed. Public certificates are being given shorter and shorter lifetimes, stepping down from 398 days to 47 days between March 2026 and March 2029 (CA/Browser Forum ballot SC-081v3), so renewal has to be automatic.
> **When not to:** never switch the check off to "make it work". `curl -k` (ignore certificate errors) is a way to *diagnose*, never a fix.

---

# Part 2 - The tools for looking at each step

You debug in the same order as the picture: **name, connection, security, request, page.** The first step that fails is your answer.

| Question | Command (Mac) | What to look at |
|---|---|---|
| Does the name resolve? | `dig example.com` or `nslookup example.com` | `status: NOERROR`, the `ANSWER SECTION`, the TTL |
| Is anything listening on my port? | `lsof -nP -iTCP:8000 -sTCP:LISTEN` | a line = a listener; no output = nobody |
| Can I connect, and what does the server say? | `curl -v URL` | `Connected to`, then lines starting `>` (what you sent) and `<` (what came back) |
| Just the headers? | `curl -I URL` | the status line and headers, no page |
| Where did the time go? | `curl -s -o /dev/null -w '...' URL` | connect time, first-byte time, total |
| What does the browser see? | Chrome/Edge: DevTools (Cmd+Option+I), **Network** tab | each request as a bar |

The Network tab draws every request as a bar, called the **waterfall**. Click a request and open **Timing** to see where its time went:

```
  |-Queueing-|-DNS Lookup-|-Initial connection-|-SSL-|-Request sent-|-Waiting for server (TTFB)-----|-Content Download-|
   waiting     step 1       step 2              step 3   step 4        the server is working         the page arrives
```

**TTFB** is "time to first byte": how long until the server starts answering. A long TTFB means the server is slow to *start*. A long Content Download means the data is slow to *arrive*. They need different fixes.

Here are two requests measured with `curl`. The first is Python's built-in server (fast). The second is a server that waits 1.5 seconds before answering (you will build it in an exercise):

```bash
curl -s -o /dev/null -w 'connect %{time_connect}s  first byte %{time_starttransfer}s  total %{time_total}s\n' http://127.0.0.1:8000/
```

```
connect 0.000237s  first byte 0.000620s  total 0.000669s     <- fast server
connect 0.000237s  first byte 1.500838s  total 1.500896s     <- slow server: the wait is BEFORE the first byte
```

Connecting took the same time in both. The difference is all in the wait for the first byte: the server was working, not the network.

**Exit codes to remember:**

| curl exit code | Step | Meaning |
|---|---|---|
| 6 | DNS | could not resolve the name |
| 7 | TCP | could not connect (nothing listening, or blocked) |
| 28 | TCP / server | timed out |
| 35, 60 | TLS | the secure handshake or certificate check failed |
| 0, but status 4xx or 5xx | HTTP | the network was fine; the server said no |

> **Where you will meet it:** every incident, every "works on my machine".
> **Trade-off:** a few commands show what a browser hides, but their wording differs by tool and operating system. Learn the *fields*, not the exact sentences.
> **When not to:** do not run scanners or probe machines you do not own. Test your own computer and public sites you only read.

---

# Part 3 - Steps 4 and 5: what HTTP says

An HTTP message is plain text with a fixed shape. Here is a real request and response between `curl` and Python's server (the lines starting `>` are what curl sent, `<` what came back):

```
> GET / HTTP/1.1                                   <- the REQUEST LINE: method, path, version
> Host: 127.0.0.1:8000                             <- headers: extra facts about the request
> User-Agent: curl/8.5.0
> Accept: */*
>                                                  <- a blank line ends the headers
< HTTP/1.0 200 OK                                  <- the STATUS LINE: version, code, meaning
< Server: SimpleHTTP/0.6 Python/3.12.3             <- response headers
< Date: Sun, 29 Nov 2026 07:03:24 GMT
< Content-type: text/html
< Content-Length: 161
< Last-Modified: Sun, 29 Nov 2026 07:03:22 GMT
<                                                  <- a blank line, then the BODY (the HTML)
```

Notice `HTTP/1.0`: Python's simple server answers in an older version of the protocol. The version is negotiated, and a server may only speak an old one.

## 3.1 Methods and status codes

The **method** says what you want: `GET` reads something, `HEAD` asks for the headers only (that is what `curl -I` sends), `POST` sends something (a form), `DELETE` removes. A server that does not allow a method answers `405` and lists what it does allow in an `Allow` header.

The **status code** says how it went. Its first digit tells you **who has to act**:

| Starts with | Meaning | Who acts | Examples |
|---|---|---|---|
| 2 | success | nobody | `200 OK`, `201 Created` |
| 3 | go somewhere else | the client follows | `301` with a `Location` header, `304 Not Modified` |
| 4 | **you** asked wrongly | the caller | `404 Not Found`, `405 Method Not Allowed` |
| 5 | **the server** failed | the operator | `500 Internal Server Error` |

Ask Python's server for a page that does not exist:

```bash
curl -s -i http://127.0.0.1:8000/nope | head -4
```

```
HTTP/1.0 404 File not found
Server: SimpleHTTP/0.6 Python/3.12.3
Date: Sun, 29 Nov 2026 07:03:24 GMT
Connection: close
```

**Headers you will see every day:**

| Purpose | Headers |
|---|---|
| Who is asking, what is answering | `Host` (which site: one address can host many), `User-Agent`, `Server` |
| Describing the page | `Content-Type` (what kind of data), `Content-Length` (how many bytes) |
| Time | `Date`, `Last-Modified` |
| Remembering things | `Cache-Control`, `ETag`, `Set-Cookie`, `Cookie` |
| Moving | `Location` |

**Versions.** HTTP/1.1 is text and handles one request at a time per connection, so browsers open several connections. HTTP/2 is binary and sends many requests at once over one connection. HTTP/3 does the same over a newer transport called QUIC (see 3.3).

> **Where you will meet it:** every API you write (FastAPI returns these codes), every browser request, every log.
> **Trade-off:** a simple, readable protocol; but "simple" means you must handle odd cases that frameworks usually hide.
> **When not to:** never return `200` with an error message in the body. Tools in between (caches, monitors, browsers) only read the code.

## 3.2 Caching and cookies

**Caching.** The fastest request is the one never made. The server tells the browser how long a copy stays fresh:

| `Cache-Control` says | Meaning |
|---|---|
| `max-age=60` | reuse it for 60 seconds without asking |
| `no-cache` | keep a copy, but **ask the server every time before using it** (it does *not* mean "do not store") |
| `no-store` | do not keep a copy at all |
| `private` / `public` | only the browser may keep it / any cache (even a shared one) may keep it |

If you leave `Cache-Control` out, browsers still cache, using their own guess. When a copy is old, the browser asks a cheap question using the **ETag** (a fingerprint of the page):

```
  browser                                                 server
     |-- GET /menu  (I have a copy with ETag "v1") ------->|
     |<-- 304 Not Modified (no body: keep using yours) ----|     <- fast and tiny
     |
     |   if it HAD changed:
     |<-- 200 OK + the new page + ETag "v2" ---------------|
```

A real example of that 304 from a small test server (you will see the same shape in DevTools on real sites):

```
HTTP/1.1 304 Not Modified
ETag: "lab-v1"
Cache-Control: no-cache
```

**Cookies.** HTTP forgets you between requests. A **cookie** is how a server recognises you again:

```
  browser                                                 server
     |-- GET /  -------------------------------------------->|
     |<-- 200 OK    Set-Cookie: visit=1; HttpOnly; ... ------|     "remember this"
     |                                                        |
     |-- GET /menu   Cookie: visit=1 ------------------------>|     the browser sends it back automatically
```

The attributes matter:

| Attribute | What it does |
|---|---|
| `HttpOnly` | page scripts cannot read the cookie (limits damage from injected scripts) |
| `Secure` | only sent over HTTPS |
| `SameSite=Strict` / `Lax` / `None` | whether the cookie is sent when a request starts on *another* website. `None` requires `Secure` |
| `Max-Age` | how long it lives; with none, it disappears when you close the browser |

Browsers differ on what a missing `SameSite` means (many treat it as `Lax`). Check MDN's compatibility table rather than guessing. The cookie standard is still RFC 6265; its replacement is waiting to be published.

**Think about it.** What `Cache-Control` would you put on (a) a page that changes every minute, (b) a file whose name contains a version number and never changes, (c) a page showing someone's account balance?

(a) `no-cache` with an `ETag`, or a short `max-age`. (b) a very long `max-age`: one year, 31536000 seconds, is the maximum. (c) `no-store`.

> **Where you will meet it:** every browser and every CDN (content delivery network: servers near users that keep copies of your files); every login session; every "why do I still see the old version?".
> **Trade-off:** caching removes whole round trips; cookies are the simplest way to keep a session. But stale pages and cookie scope bugs are subtle, and cookies are sent automatically, which attackers take advantage of.
> **When not to:** never allow a page with personal data to be stored in a shared cache without `private` or `no-store`. Never put a session token in a cookie without `HttpOnly` and `Secure`.

## 3.3 HTTP/3 and QUIC (just be aware)

HTTP/3 carries the same HTTP over **QUIC**, which runs on UDP and has TLS built in. It exists because with HTTP/2 over TCP, one lost packet delays *every* request on the connection; with QUIC only the affected one waits. If UDP is blocked, clients fall back to TCP. You will not write any of this. Servers and browsers negotiate it for you.

---

# Part 4 - Step 6: what the browser does with HTML

The browser receives text. It reads it and builds a **tree** called the **DOM** (document object model), then draws the tree using its own built-in default styling. That is why an HTML page with no styling still has headings, bullets and clickable links. (CSS, tomorrow, changes how it looks.)

```
  the HTML text                     the tree the browser builds              what you see
  -----------------                 ---------------------------              ------------
  <body>                            body
    <h1>Corner Cup</h1>               |-- h1 --- "Corner Cup"                 Corner Cup   (big, bold)
    <p>Small-batch coffee.</p>        |-- p  --- "Small-batch coffee."        Small-batch coffee.
  </body>
```

Today's question is: **what does each tag *mean*?** Because browsers, search engines and assistive technology (screen readers, voice control) all act on the meaning, not the look.

## 4.1 The page skeleton and landmarks

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Corner Cup - menu</title>
</head>
<body>
  <header>site name, navigation, search</header>
  <main>
    <h1>Menu</h1>
    ...what this page is about...
  </main>
  <footer>copyright, contact</footer>
</body>
</html>
```

| Part | Why it is there |
|---|---|
| `<!doctype html>` | tells the browser to use modern rules |
| `lang="en"` | screen readers pick the right voice; translation tools need it |
| `<meta charset>` | how to read the bytes as text |
| `<meta name="viewport">` | makes pages behave on phones (you will need it soon) |
| `<title>` | the tab name, the bookmark name, the search result title |

The parts of a page have names. These are called **landmarks**, and people who use screen readers can jump straight between them, the way you glance at a layout:

```
  +--------------------------------------------------------+
  |  <header>   banner: site name, logo                     |
  |    <nav>    navigation: the main links                  |
  |    <search> the site search                             |
  +--------------------------------------------------------+
  |                                                          |
  |  <main>     the one thing this page is about            |
  |     <h1>  page title                                    |
  |     <h2>  a section                                     |
  |                                                          |
  +--------------------------------------------------------+
  |  <footer>   contentinfo: copyright, contact             |
  +--------------------------------------------------------+
```

Some rules that surprise people (from the W3C and MDN, and checked in a real browser):

| Element | Becomes a landmark | But only when |
|---|---|---|
| `<header>` | banner | it sits directly inside `<body>`. Inside `<main>` or `<article>` it is *not* the page banner |
| `<footer>` | contentinfo | same rule |
| `<main>` | main | always. Use **one** per page |
| `<nav>` | navigation | always. Give each a name (`aria-label`) if there are several |
| `<section>` | region | it has a name (for example `aria-labelledby` pointing at its heading) |
| `<form>` | form | it has a name |
| `<search>` | search | always (very old browsers may need `role="search"` on the form instead) |

**Headings** are the page's table of contents. Use one `<h1>`, then `<h2>` for sections, `<h3>` inside those, and **never skip a level** because of how it looks. Size is CSS's job.

> **Where you will meet it:** every page you will ever write; every framework template ends up producing this skeleton.
> **Trade-off:** free navigation, free accessibility and better search understanding, in return for learning which element means what and resisting `<div>` for everything.
> **When not to:** do not pick a tag for how it looks (a heading because it is big). One `<main>` only.

## 4.2 Forms

A form is how a person sends you data. It needs four things:

| You need | How |
|---|---|
| a **label** for every field | `<label for="email">Email</label>` and `<input id="email" ...>`. The `for` must match the `id` exactly |
| the right **type** | `type="email"`, `"password"`, `"search"`, `"text"`, `"number"` (phones show the right keyboard) |
| a **name** | `name="q"`. A field without a name is not sent at all |
| a **submit button** | `<button type="submit">` inside the `<form>` |

```html
<form action="menu.html" method="get">
  <label for="site-search">Search the menu</label>
  <input id="site-search" name="q" type="search">
  <button type="submit">Search</button>
</form>
```

When you submit, the browser builds an HTTP request from the `name=value` pairs. With `GET` they go in the web address; with `POST` they go in the body. This is what a server received when a real browser submitted a search form and a login form:

```
GET /menu.html?q=latte
POST /login   body: email=ana%40example.com&password=******
```

(The `@` became `%40`: values are *URL-encoded*.)

**A common surprise.** Pressing Enter in a form with two or more fields only submits if the form has a real submit button. Tested in Chrome:

```
two fields, no submit button   -> Enter pressed -> nothing happened
two fields + a <button>        -> Enter pressed -> the form was submitted
```

> **Where you will meet it:** every login, search, checkout and settings page, and every tool that posts to your FastAPI.
> **Trade-off:** native forms work with no JavaScript, with the keyboard and with password managers; but you must still check the data on the server, because the browser's checks can be bypassed.
> **When not to:** do not use a `<form>` for something that is not sending data (a menu toggle).

## 4.3 Everyday elements (keep this table open while you build)

| You need | Use | Note |
|---|---|---|
| a paragraph, emphasis | `<p>`, `<em>`, `<strong>` | pick by meaning, not by look |
| a list | `<ul>` (bullets), `<ol>` (numbered steps), `<li>` | a menu is a list of links |
| a link | `<a href="menu.html">Menu</a>` | link text must make sense alone: "Menu", never "click here". `rel` states how the link relates to the target (look it up when you need it) |
| an image | `<img src="..." alt="...">` | `alt` describes the picture to someone who cannot see it; `alt=""` for pure decoration |
| a share preview | `<meta property="og:title" content="...">` (Open Graph) | chat apps read it to build a preview card |

## 4.4 Tables, expanders, dialogs, custom data

| You need | Use | Note |
|---|---|---|
| a table of data | `<table>` with `<caption>`, `<thead>`, `<th scope="col">` and `<th scope="row">` | tables are for data, never for layout |
| show and hide | `<details><summary>Question</summary>Answer</details>` | built in, works with the keyboard |
| a pop-up window | `<dialog>` | the browser handles focus; controlling it with code comes on Day 9 |
| your own labels on an element | `data-price="450"` | custom attributes for scripts and tests later |

---

# Part 5 - Why the meaning of HTML matters

## 5.1 The accessibility tree, names, roles and the keyboard

The browser builds a **second tree** from your HTML, just for assistive tools: the **accessibility tree**. Every item in it has a **role** (what is it: a button, a heading), a **name** (what is it called: "Email", "Log in") and sometimes a state (checked, expanded). Screen readers, voice control and keyboard navigation use this tree, not the pixels.

```
  your HTML  ---------->  the page you SEE
      |
      +--------------->  the accessibility tree  --->  screen reader reads it out
                          (roles and names)             voice control clicks by name
                                                        keyboard users move through it
```

The **accessible name** is the text a screen reader reads for something: "Email", "Log in". It comes from a `<label>`, from the element's own text (buttons, links), from `alt` on images, and only as a last resort from `aria-label`.

Here is the *same* login page written two ways. The first is how it often gets written in a hurry; the second is the fix. This is what Chrome's accessibility tree shows for each:

```html
<!-- the quick version -->
<div class="top">Lab Coffee</div>
<div class="box">
  <div>Sign in to see your orders</div>
  <input type="text" placeholder="Email">
  <input type="password" placeholder="Password">
  <div class="button" onclick="login()">Log in</div>
</div>
```

```
THE QUICK VERSION                           THE FIXED VERSION
- text: Lab Coffee Sign in to see ...       - banner: Lab Coffee
- textbox "Email"                           - main:
- textbox "Password"                          - heading "Sign in to see your orders" [level 1]
- text: Log in         <-- not a button        - textbox "Email"
                                               - textbox "Password"
                                               - button "Log in"          <-- a real button
                                            - contentinfo: (c) 2026 Lab Coffee
```

Now try the keyboard. These are the results when Tab was pressed five times, then Enter in the password box:

```
quick version  Tab order: email box -> password box -> (nothing: leaves the page) -> email box -> ...
quick version  Enter in the password box -> nothing was sent
fixed version  Tab order: email box -> password box -> the Log in BUTTON -> (leaves the page) -> ...
fixed version  Enter in the password box -> the browser sent POST /login
```

In the quick version the "button" is a `<div>`. It looks like a button but it has no role, can never be reached with Tab, and is not inside a form, so Enter does nothing. A real `<button>` inside a `<form>` gives you the role, the focus and the submit for free.

Three things a plain `<div>` lacks: a **name**, a **role** and **keyboard focus**.

**One correction to a common claim.** People say "a placeholder gives an input no name". In Chrome it does (it falls back to the placeholder, as the "quick version" tree shows). But you should still use a real, visible `<label>`: a placeholder vanishes the moment you start typing, is not a visible label (the W3C requires labels on inputs), and not every tool treats it as a name.

**To see it yourself:** in Chrome open DevTools, **Elements**, then the **Accessibility** pane.

> **Where you will meet it:** every public site and internal tool. It is also how automated tests later find things on the page (by role and name), and a staple of interviews.
> **Trade-off:** correct HTML gives keyboard support, screen-reader support and testability for free; in return you must choose real elements and write real labels.
> **When not to:** do not "fix" accessibility by adding ARIA to the wrong element, do not hide a label because the design looks cleaner.

## 5.2 ARIA (working knowledge)

**ARIA** is a set of extra attributes for when plain HTML has no element for what you are building. The first rule: **use the real element if there is one** (a `<button>`, not `<div role="button">`). You will meet these when you build custom widgets:

| Attribute | What it tells assistive tools |
|---|---|
| `aria-label="Main"` | "this has this name" (used to tell two `<nav>`s apart) |
| `aria-expanded="true"` and `aria-controls="menu"` | "this button opens that panel, and it is open now" |
| `aria-live="polite"` | "announce changes in this area" (status messages) |
| `aria-current="page"` | "this link is the page you are on" |

---

# Part 6 - The bigger picture

Everything so far was one browser talking to one server. Real systems have more pieces in between. Three ideas change the story: origins, proxies, and where the certificate lives.

## 6.1 Origins, and why the browser blocks some requests

An **origin** is three things together: **scheme, host and port**. Two addresses are the "same origin" only if all three match:

| Compared with `https://shop.example.com/menu` | Same origin? |
|---|---|
| `https://shop.example.com/cart` | yes (only the path differs) |
| `https://shop.example.com:443/` | yes (443 is the default port for https) |
| `http://shop.example.com/menu` | **no** (scheme differs) |
| `https://api.example.com/menu` | **no** (host differs) |
| `https://shop.example.com:8443/menu` | **no** (port differs) |

Your browser holds your logged-in cookies for many sites. If any page could read any other site's answers using your cookies, every page you open could read your bank. So the **browser** stops a page from one origin from **reading** answers from another origin, unless that other server agrees. The agreement is called **CORS**. Today is only the idea; the details are on Day 14.

**Try it.** You need two Python servers on two different ports. Port 8000 is your page; port 8002 is "someone else's" data:

```bash
# terminal 1: your page (the index.html from 1.1)
cd ~/day1/mysite && python3 -m http.server --bind 127.0.0.1 8000

# terminal 2: another server with different content
mkdir -p ~/day1/other && cd ~/day1/other && echo 'data from the other server' > index.html
python3 -m http.server --bind 127.0.0.1 8002
```

Open `http://127.0.0.1:8000/` in Chrome, open DevTools, go to the **Console** tab and type:

```js
fetch('http://127.0.0.1:8002/')
```

Port 8000 and port 8002 are different origins (the port differs). This is what a real Chrome did in exactly this setup:

```
in the page:      FAILED: Failed to fetch
browser console:  Access to fetch at 'http://127.0.0.1:8002/' from origin 'http://127.0.0.1:8000'
                  has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is
                  present on the requested resource.

terminal 2 (the server on 8002) printed:
127.0.0.1 - - [29/Nov/2026 07:06:39] "GET / HTTP/1.1" 200 -     <-- the server RECEIVED the request and answered

Control: fetching 'http://127.0.0.1:8000/' from the same page (same origin) works: status 200.
```

Look at the line from terminal 2. **The request arrived. The server answered. It was the browser that refused to hand the answer to the page.** A "CORS error" is not a server that was unreachable. It is the browser protecting you.

> **Where you will meet it:** your future React page on one port talking to FastAPI on another is exactly this.
> **Trade-off:** it protects users, but surprises developers who think the server is blocking them. It also does **nothing** to protect your server from tools like `curl`.
> **When not to:** do not "fix" CORS by allowing every origin on an API that uses cookies. CORS is not your API's security; checking who is allowed to do what is still the server's job.

## 6.2 Proxies, and where the certificate lives

A **proxy** is a middleman that forwards requests. What matters is which side it is on:

```
  FORWARD proxy (on the client's side)

  your laptop --> [ company proxy ] --> the internet
  The client KNOWS about it and is set up to use it. Used for filtering, logging, caching.


  REVERSE proxy (on the server's side)

  the internet --> [ reverse proxy ] --> web server A
                   (nginx, a load        web server B
                    balancer, a CDN,     your FastAPI
                    a Kubernetes ingress)
  The client does NOT know it is there. Used for TLS, spreading load, caching, routing.
```

A **load balancer** is a reverse proxy that spreads requests across several servers. An **ingress** is the reverse proxy at the door of a Kubernetes cluster.

The certificate has to live wherever the secure connection **ends**. Very often that is the reverse proxy, and the traffic behind it to your FastAPI is plain HTTP on a private network. So "the certificate is wrong" is usually a proxy setup problem, not an application bug.

**How one address serves many sites.** A proxy can host hundreds of websites on one address. It learns *which* site you want from the name you put in the very first message of the TLS handshake (the "Hello" in the diagram in 1.4), before any encryption starts. That field is called the **server name** (**SNI**). In ordinary TLS that message is sent as plain, readable bytes (this was checked by catching a curl handshake and reading the name straight out of it; browsers normally do the same, and newer options exist that can hide it). Connecting by raw IP address sends no name, so a server hosting many sites may hand you the wrong certificate.

## 6.3 The four ways a certificate check fails

Remember: the browser checks **the chain**, **the name** and **the dates**. A fourth problem, SNI, is about asking by name at all. Each has its own fix and its own owner. These are real messages from `curl`:

```
curl: (60) SSL certificate problem: unable to get local issuer certificate
curl: (60) SSL certificate problem: certificate has expired
curl: (60) SSL certificate problem: self-signed certificate
curl: (60) SSL: no alternative certificate subject name matches target host name 'shop.example.com'
```

(The wording is curl's on Linux. The host name in the last line will be whichever name you asked for. Mac curl words these a little differently.)

| What went wrong | What it means | Who fixes it |
|---|---|---|
| **Chain**: "unable to get local issuer certificate" | The server did not send its intermediate certificate (or the root is not trusted) | The **server operator**: send the full chain, leaf plus intermediate |
| **Name**: "no alternative subject name matches" | The certificate is for a different name than the one you asked for (its *SAN* list, the names inside it, is wrong) | The **operator**: issue a certificate with the right names |
| **Dates**: "has expired" or "not yet valid" | Today is outside the certificate's dates (or **your computer's clock is wrong**) | The operator, or you (fix your clock) |
| **SNI**: right certificate only if you ask by name | The server picks the certificate by the name you send. By IP address you get a default one | You: connect by name. Operator: set a sensible default |

**"It works on my laptop but phones show a warning."** The classic cause is a server that sends only its own certificate and forgets the intermediate. A laptop that has seen the intermediate before (or can fetch it) fixes the gap itself. A phone that only trusts the root cannot. The fix is on the **server**, not on every device. In general, some clients repair a missing intermediate and others do not, so one mistake can look random.

You will practise reading these in exercise H1.

> **Where you will meet it:** every production deployment, every "works on my machine" certificate problem.
> **Trade-off:** a reverse proxy gathers TLS, routing and caching in one place so your app stays simple; but it is one more step that can be set up wrongly and it can hide the client's real address.
> **When not to:** do not put a proxy in front of a small local experiment. Never solve a certificate error by switching off checking in real code.

## 6.4 The names for the parts of a system

You will hear these four words constantly:

```
  BROWSER  ---->  BFF  ---->  API  ---->  DATABASE
  the UI the      a small     your        the data
  user sees       server      FastAPI
                  built for   service
                  one UI
```

| Part | What it is | Where it runs |
|---|---|---|
| **Browser** | the client that draws your UI | the user's computer |
| **BFF** (backend for frontend) | a thin server made for one UI: holds secrets, shapes data (Day 24) | a server or container |
| **API** | the service with the business logic | a container, cluster or serverless |
| **Database** | where the data lives | a managed service or container |

"Where it runs" means one of: your **laptop** (development), a **container** (a packaged program), a **cluster** (many containers managed together) or the **edge** (servers near the user, like a CDN). Your FastAPI under `uvicorn` is the "listening program" from 1.1; in production it normally sits behind a reverse proxy that handles TLS.

> **Where you will meet it:** every "draw the architecture" question in an interview.
> **Trade-off:** names let you say *where* a problem lives; but diagrams hide the network steps you just learned.
> **When not to:** do not add a BFF, cluster or CDN to something one server can handle. Add each when a real problem forces you to.

## 6.5 Three more words (just be aware)

**IPv6** is the newer kind of address (`::1` is its loopback; its DNS record is AAAA). A **CDN** keeps copies of your files on servers near your users. A **WebSocket** starts as an ordinary HTTP request that asks to "upgrade", gets `101 Switching Protocols`, then becomes a two-way channel (Day 15).

## 6.6 Back to "the site is down": a checklist

Work down the list. Stop at the first step that fails.

```
  START: "the site is down"
     |
     v
  1. Does the name resolve?            dig NAME
     |  no --> DNS problem. Wrong or missing record. Owner: whoever runs DNS.
     v  yes
  2. Can I connect?                    curl -v URL
     |  exit 7 (refused)  --> nothing is listening on that port. Owner: start the program.
     |  exit 28 (timeout) --> program frozen, or a firewall drops packets.
     v  connected
  3. Is the certificate fine?          curl -v https://...   (look at the error text)
     |  failed --> chain, name, dates, or SNI (table in 6.3). Owner: usually the operator.
     v  fine
  4. What status does it return?       curl -I URL
     |  4xx --> the request or permission is wrong. Owner: the caller.
     |  5xx --> the application failed. Owner: the operator.
     v  2xx
  5. Does the page work for everyone?  Tab through it; look at the accessibility tree
        no --> missing names, roles or focus. Owner: whoever wrote the page.
```

A good message back to the teammate names the step, the cause **and** the owner. For example: *"DNS and the connection are fine. The certificate on staging is missing its intermediate, so some devices reject it. The fix is on our server: send the full chain. It is not an app bug."* That is what "finding out the way professionals do" means.

---

# Hands-on lab (about 2 hours)

Do this in a new folder, for example `~/day1/mysite`. Use personal practice content only, nothing from work.

## Lab 1 - Watch one real request and explain every line (about 20 minutes)

1. Put an `index.html` in `~/day1/mysite` (the one from 1.1 is fine). Start the server: `python3 -m http.server --bind 127.0.0.1 8000`.
2. In another terminal run `curl -v -o /dev/null http://127.0.0.1:8000/` and then `curl -i http://127.0.0.1:8000/`.
3. Open `http://127.0.0.1:8000/` in Chrome with DevTools open on the **Network** tab. Click the request and read **Headers** and **Timing**.
4. Write a file `request-diagram.md`: one page, with the five steps (DNS, TCP, TLS, HTTP, server) and **every header you saw, request and response, with one sentence on what it is for**. For a step that does not happen (TLS on `http://`), say so and why.

## Lab 2 - Build the first two pages of a small website (about 30 minutes)

A small coffee shop, HTML only (no styling, no scripting yet). These two pages are the start of a site you will keep building all course.

- `index.html`: the page skeleton; a `<header>` with the site name, a `<nav>` with a name, and a labelled search form; a `<main>` with one `<h1>`, an "Opening hours" section, a **recipe card** (an `<article>` with ingredients in a `<ul>` and steps in an `<ol>`), and a "Visit us" section; a `<footer>`; and an Open Graph title.
- `menu.html`: a real table (`<caption>`, `<thead>`, `<th scope>`) of drinks and prices. Link the two pages to each other and mark the current page with `aria-current="page"`.

Check yourself: open both pages and use **Tab only** (no mouse). Open DevTools, **Elements**, **Accessibility**: do you see a banner, navigation, main and footer? Does every form field have a name?

## Lab 3 - The exercises (about 70 minutes)

Do exercises **E1, M1 and H1** from `EXERCISES.md`. E2 and M2 are extra practice for later.

---

# Check yourself (closed book, 15 minutes)

Say the answer out loud first, then check.

**1. What happens between typing a URL and the first byte arriving?**
The name is looked up (DNS). A connection is opened (TCP). For https, a TLS handshake checks the certificate and agrees on keys. The browser sends the HTTP request. The server starts answering: that first byte is the TTFB.

**2. Why is `https://localhost:3000` a different origin from `http://localhost:3000`?**
An origin is scheme + host + port. The scheme differs (https vs http), so they are different origins even though the host and port match.

**3. What does a reverse proxy do that a forward proxy does not?**
A reverse proxy sits in front of servers and acts for them (ends TLS, spreads load, caches, routes). Clients do not know it is there. A forward proxy sits in front of clients and acts for them (a company proxy).

**4. A `curl` ends with exit code 7 and another with 28. What is the difference?**
7: refused instantly, nothing is listening on that port. 28: no answer in time: a frozen program or a firewall dropping packets.

**5. Which `Cache-Control` means "keep a copy, but ask the server before every use"?**
`no-cache`. (`no-store` means do not keep a copy at all.)

**6. When is a `<section>` a landmark, and when is a `<header>` the page banner?**
A `<section>` only if it has a name. A `<header>` only when it sits directly inside `<body>`, not inside `<main>`, `<article>`, `<section>`, `<nav>` or `<aside>`.

**7. In the CORS experiment, what did the server do and what did the browser do?**
The server received the request and answered. The browser refused to give the answer to the page, because the origins differ and the server did not agree.

## The two classic mistakes

- **Mixing up "the server is down" with "nothing is listening on that port".** Refused is instant (exit 7); frozen or blocked is a timeout (exit 28). They have different fixes.
- **Using placeholder text instead of a real label.** It vanishes as you type and is not a reliable name.

And three more worth knowing: using `curl -k` or "ignore certificate errors" as a *fix*; treating a `<header>` inside `<main>` as the page banner; and leaving a development server open on all network connections.

---

# Where the facts come from

- Python's web server: `python3 -m http.server --help` and https://docs.python.org/3/library/http.server.html
- TLS 1.3: RFC 9846 (July 2026, replaces RFC 8446) - https://www.rfc-editor.org/rfc/rfc9846.html
- HTTP/3 and QUIC: RFC 9114 - https://www.rfc-editor.org/rfc/rfc9114
- DNS: RFC 1034 - https://rfc-editor.org/rfc/rfc1034
- Caching: https://web.dev/articles/http-cache
- Cookies: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie
- Landmarks: https://www.w3.org/WAI/ARIA/apg/practices/landmark-regions/
- Labels: https://www.w3.org/WAI/WCAG21/Techniques/html/H44.html
- DevTools timing names: Chromium's DevTools source (Request Timing View)
- Shorter certificate lifetimes: CA/Browser Forum ballot SC-081v3 - https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/

The exact lines in the diagrams marked "real example" were captured by running the commands on a Linux computer in November 2026. Mac output will differ slightly.
