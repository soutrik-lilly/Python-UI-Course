# Day 1 - How a web page reaches your screen

## The story we will follow

**Characters:** Meera (a customer), Priya (the owner of the coffee shop Corner Cup), and you (the engineer who built Corner Cup's new ordering website).

It is launch morning. At 9:05 Priya messages you: *"Meera says our new ordering website is down. There is a queue at the counter. Please help!"*

"Down" tells you nothing. It could mean the address does not work, the server is switched off, the security check fails, the server returns an error, or the page opens but nobody can use it. Each one has a different cause and a different person who must fix it.

So today we will do what a good engineer does: **follow Meera's request from her phone to the server, one step at a time, like tracking a parcel.** At every step we will learn what that step is, how to look at it yourself, and how it can break. By the end of the day we will know why Meera could not order, and Priya will get a clear answer.

## What problem are we solving?

When someone says "the website is down", you want to find out *which step is broken* in minutes, not guess for hours. By the end of today you will be able to:

1. **Explain, step by step, what happens** from typing a web address to seeing a page.
2. **Find which step is broken** with a few commands you already have (`curl`, `dig`, your browser).
3. **Write a simple web page** that works with a keyboard and a screen reader.

**What you need:** a Mac terminal, Python 3 (check with `python3 --version`), `curl`, `dig` and Chrome or Edge. You install nothing. Anything that runs on your computer listens only on your own machine, never on your network.

> **About the outputs.** Command outputs below were captured on a Linux computer. On your Mac the wording differs a little (dates, versions, some error text). The *shape* is the same, and the shape is what matters.

## The whole parcel journey in one picture

Meera types `https://corner-cup.example.com/order` on her phone and presses Go. Here are the six steps, each with its full name. You will see these short names all day, so here they are once, in plain words:

- **URL (Uniform Resource Locator)**: the web address you type, like a postal address for a page.
- **DNS (Domain Name System)**: the internet's phone book. It turns a name like `corner-cup.example.com` into a number a computer can connect to.
- **TCP (Transmission Control Protocol)**: a careful way to connect two computers, like a phone call where both sides confirm they can hear each other.
- **TLS (Transport Layer Security)**: the lock. It proves the server is really Corner Cup and scrambles the conversation so nobody can read it.
- **HTTP (Hypertext Transfer Protocol)**: the language browsers and servers speak: "please give me this page" and "here it is". **HTTPS (HTTP Secure)** is HTTP inside the TLS lock.
- **HTML (HyperText Markup Language)**: the text the server sends back, which describes what is on the page.

```
  MEERA'S PHONE (the browser)                                      THE INTERNET
  ---------------------------                                      ------------

  1. DNS    "What is the address of corner-cup.example.com?"
            -------------------------------------------->   [ DNS server ]
            <--------------------------------------------   "203.0.113.7"

  2. TCP    "Open a connection to 203.0.113.7, door 443"
            ============================================>
                                                             [ CORNER CUP'S SERVER ]
  3. TLS    "Prove you really are corner-cup.example.com"
            <============================================   (it shows a certificate)

  4. HTTP   "GET /order, please"
            ============================================>

  5. HTTP   "200 OK. Here is the HTML of the order page"
            <============================================

  6. RENDER  the phone draws the order page from the HTML
```

*Key: `203.0.113.7` is a made-up example address. "Door 443" is the standard door for HTTPS; Part 1 explains doors.*

When a step breaks, you notice a different symptom:

| Step | Question it answers | When it breaks you see | `curl` exit code |
|---|---|---|---|
| 1. DNS | Where is this name? | "could not resolve host" | 6 |
| 2. TCP | Is anything listening there? | "connection refused" (at once) or "timed out" (silence) | 7 or 28 |
| 3. TLS | Is it really them, and is it private? | "certificate problem" | 35 or 60 |
| 4-5. HTTP | What did the server answer? | an error status, or the wrong page | 0 (the network was fine) |
| 6. Render | Can a person actually use the result? | a blank, broken or unusable page | 0 |

(An *exit code* is the number a command leaves behind to say how it ended. 0 means success.)

**Keep this picture in your head all day.** Every part is one piece of it, and the story will walk through all six steps.

| Part | What happens in the story | About |
|---|---|---|
| 1 | We follow steps 1 to 3: finding the server and connecting safely | 35 min |
| 2 | We learn the tools to look at each step ourselves | 10 min |
| 3 | We read what the server says back (steps 4 and 5) | 20 min |
| 4 | We see what the browser does with the HTML (step 6) | 25 min |
| 5 | A regular customer cannot use the page: why meaning matters | 12 min |
| 6 | We solve the mystery and learn the bigger picture | 28 min |

Then a hands-on lab (2 hours), a self-test, and the exercises in `EXERCISES.md`.

---

# Part 1 - Following the parcel: finding the server and connecting safely

**Where we are:** Priya's message just arrived and we only know "the site is down". We have a map of six steps. We start at the beginning of Meera's request: how her phone finds Corner Cup's server and connects to it safely.

## 1.1 Addresses and ports

Every computer on a network has an **IP (Internet Protocol) address**. Think of it as the street address of a building. A **port** is a numbered door inside that building. One program waits at one door.

```
  one computer, address 127.0.0.1
  +--------------------------------------------+
  |  door 8000  <-- your Python web server     |
  |  door 5432  <-- a database                 |
  |  door 9999  <-- nothing here (door closed) |
  +--------------------------------------------+
```

A web address like `http://127.0.0.1:8000` means "this address, this door". If you leave the door out, a browser uses door 80 for HTTP and door 443 for HTTPS. That is why Meera's address needs no number.

| Address | What it means | Who can reach it |
|---|---|---|
| `127.0.0.1` | "this computer" (called *loopback*). It never leaves your machine | only programs on your computer |
| `localhost` | a *name* your computer turns into `127.0.0.1` | same |
| `0.0.0.0` | when a server *listens* on it, it means "every network connection I have" | anyone who can reach your computer |
| `192.168.x.x`, `10.x.x.x` | a private address inside a home or office **LAN (local area network)** | devices on the same network |
| anything else | a public internet address | anyone |

**NAT (Network Address Translation)** in one sentence: your phone's private address is invisible on the internet, because your router swaps it for the network's one public address on the way out and back on the way in. That is how a whole household shares one public address.

**In real life:** You build the Corner Cup order service in FastAPI and start it with `uvicorn`. Inside a Docker container it must listen on `0.0.0.0`, otherwise nothing outside the container can reach it. On your office laptop it should listen on `127.0.0.1` only, or a colleague on the same office network could open your half-finished work just by typing your address.

**Try it.** Make a folder with a page and serve it with Python's built-in server:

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

Leave it running and open `http://127.0.0.1:8000` in your browser. This is a pretend copy of Corner Cup's page on your own laptop, so you can experiment without touching the real shop. Press Ctrl+C to stop it.

**Why `--bind 127.0.0.1`?** Without it, Python's server listens on *every* network connection your laptop has (`python3 -m http.server --help` says "default: all interfaces"). Start the same server twice on port 8000 and the second one fails with `Address already in use`. One door, one program. On a Mac, `lsof -nP -iTCP:8000 -sTCP:LISTEN` shows who has a door.

## 1.2 DNS (Domain Name System): turning a name into an address

People type names; computers connect to numbers. DNS is the phone book that turns one into the other. Nobody holds the whole phone book, so a question is passed along a chain of helpers, and each one remembers the answer for a while:

```
  Meera's phone
      |  "address of corner-cup.example.com?"
      v
  her phone's resolver ---- looks in its own memory (the cache) and in the hosts file first
      |
      v
  a recursive resolver ---- run by her phone company or a public service; it does the legwork
      |
      |--> asks a ROOT server:      "who knows about .com?"          --> "ask the .com servers"
      |--> asks a .COM server:      "who knows example.com?"         --> "ask example.com's own server"
      |--> asks example.com's own:  "address of corner-cup.example.com?" --> "203.0.113.7, remember for 300 seconds"
      v
  the answer comes back to the phone
```

*Key: a **resolver** is a helper program that looks names up for you. The **hosts file** (`/etc/hosts` on a Mac) is a small list on your own computer that is checked before DNS; that is how `localhost` works.*

The "remember for 300 seconds" part is the **TTL (time to live)**. If the address changes, computers that remembered the old answer keep using it until the TTL runs out. DNS changes therefore spread slowly.

A DNS answer is made of **records**. The ones you will meet:

| Record | What it holds | Example |
|---|---|---|
| **A** | an **IPv4 (Internet Protocol version 4)** address, the familiar four-number kind | `corner-cup.example.com` is `203.0.113.7` |
| **AAAA** | an **IPv6 (Internet Protocol version 6)** address, the newer, longer kind. AAAA (say "quad-A") is just the record's name | `2001:db8::7` |
| **CNAME** | a **CNAME (canonical name)** record: "this name is an alias for that name" | `www.corner-cup.example.com` is an alias for `corner-cup.example.com` |
| **TXT** | a **TXT (a text record)** holding free text, used to prove you own a domain and for email security | `"v=spf1 ..."` |

Two more to recognise: **MX (mail exchange)** records say where a domain's email goes, and **NS (name server)** records say which servers are in charge of the domain.

**In real life:** Last Friday you moved Corner Cup from a cheap hosting plan to a new server, so its address changed. The old record had a TTL of 3600 seconds (one hour). For up to an hour afterwards, some customers kept going to the old server, while others already reached the new one. The fix for next time is to lower the TTL a day *before* a move, so everyone switches within minutes.

**Try it.** Ask for a real public name. Look for the `ANSWER SECTION`; the number just before `IN A` is the TTL in seconds:

```bash
dig example.com
```

Now ask for a name that cannot exist. The ending `.invalid` is reserved so it never resolves, which makes it a safe test:

```bash
curl -sS http://no-such-name.invalid/ ; echo "exit code: $?"
```

```
curl: (6) Could not resolve host: no-such-name.invalid
exit code: 6
```

That is step 1 failing. Exit code 6 always means "DNS".

## 1.3 TCP and UDP: opening a connection

With an address in hand, the phone must open a connection. There are two ways to send data:

| | **TCP (Transmission Control Protocol)** | **UDP (User Datagram Protocol)** |
|---|---|---|
| Promise | Data arrives complete and in order | None: single packets that may get lost |
| How it starts | A short greeting: **SYN (synchronize)** "can we talk?", **SYN-ACK** "yes, can you hear me?", **ACK (acknowledge)** "yes" | Nothing, it just sends |
| Used for | web pages, **APIs (application programming interfaces, the services that programs call)**, **SSH (Secure Shell, a way to log in to another computer)** | DNS questions, video calls, and **QUIC (a modern transport protocol that runs on UDP)** |

A **round trip** is one message out and its reply back. The time it takes is the **RTT (round-trip time)**. Opening a TCP connection costs one round trip before any data moves.

When you try to connect to a door, there are three outcomes:

```
  you --> "can I connect to door 9999?"
              |
              +--> "Yes."                  connected: something is listening
              +--> "No." (right away)      REFUSED: the computer is there but nobody listens at that door
              +--> (silence)               TIMEOUT: a frozen program, or a firewall throwing packets away
```

**Try it.** Nothing listens on door 9999 on your machine:

```bash
curl -sS http://127.0.0.1:9999/ ; echo "exit code: $?"
```

```
curl: (7) Failed to connect to 127.0.0.1 port 9999 after 0 ms: Couldn't connect to server
exit code: 7
```

Exit code 7 means "refused". Notice `after 0 ms`: a closed door answers instantly. A timeout is exit code 28 and takes as long as you let it (`curl -m 3` gives up after 3 seconds).

**In real life:** At 8:50 the Corner Cup order service crashed on the server. The machine itself is fine, so connecting gets an instant "refused" (exit code 7). If instead a firewall rule had been changed by mistake, the connection would just hang and end in a timeout (exit code 28). Both are described as "the site is down", but the first needs "restart the program" and the second needs "fix the firewall".

> **The first classic mistake:** "the server is down" and "nothing is listening at that door" are different problems. Check which one before you act.

**Why delay matters.** Every step above costs at least one round trip. If the round trip from Meera's phone to the server is 80 milliseconds, a brand-new HTTPS page needs roughly: DNS (1) + TCP (1) + TLS (1) + the request and first byte (1) = **4 round trips = about 320 ms** before the server has done any work. Real sites are fast because they reuse connections, remember DNS answers and keep content close to users.

## 1.4 TLS (Transport Layer Security) and HTTPS: the lock and the identity check

Plain HTTP can be read by anyone along the way, like a postcard. TLS wraps the connection so that three things are true: the server proves who it is, nobody else can read the data, and nobody can change it without being noticed. **HTTPS** is simply HTTP inside TLS. (The current version, TLS 1.3, is defined in an **RFC (Request for Comments)**, the numbered documents that define internet standards: RFC 9846, published July 2026.)

```
  Meera's phone                                           Corner Cup's server
     |                                                       |
     |-- "Hello. I want corner-cup.example.com. I speak ..." ->|   (this first message is NOT scrambled)
     |                                                       |
     |<-- "Hello. Here is my certificate chain." ------------|   (from here on, everything is scrambled)
     |                                                       |
     |  The phone checks the certificate:                    |
     |    - is it signed by someone I trust?                 |
     |    - does it say corner-cup.example.com?              |
     |    - is today between its start and end date?         |
     |                                                       |
     |==== scrambled HTTP request and response ============>|
```

A **certificate** says: "this key belongs to these names, valid from this date to that date", and it is **signed** by someone else, like a passport stamped by an official. That official is a **certificate authority (CA)**. Certificates form a chain, with an authority your phone already trusts at the top:

```
  Root CA            <-- already installed in your phone or computer, trusted
     | signs
     v
  Intermediate CA    <-- the SERVER must send this one along
     | signs
     v
  Leaf certificate   <-- the server's own: "corner-cup.example.com"
```

**In real life:** Meera's phone does not know Corner Cup, but it does know a few dozen root authorities. When the server shows a certificate signed by an intermediate that a root has signed, the phone can walk the chain up to a name it trusts and show the padlock. If the server forgets to send the middle link, some phones cannot complete the chain and show a warning instead. Hold that thought: it comes back at the end of our story.

**Try it.** The safest way to see TLS fail is to speak it to a server that does not understand it. Your Python server only speaks plain HTTP. Start it again, then in another terminal:

```bash
curl -sS https://127.0.0.1:8000/ ; echo "exit code: $?"
```

```
curl: (35) OpenSSL/3.0.13: error:0A00010B:SSL routines::wrong version number
exit code: 35
```

That is the message on Linux. On a Mac you will see different words for the same failure. This is what a real Mac printed when this exact command was run:

```
curl: (35) LibreSSL/3.3.6: error:1404B42E:SSL routines:ST_CONNECT:tlsv1 alert protocol version
exit code: 35
```

The wording differs because the two computers use different security libraries inside `curl`. What stays the same is **exit code 35**: the lock step failed. This is why the lesson keeps telling you to learn the exit code and the step, and not to memorise error sentences.

curl started a TLS greeting and the server answered in plain text; they could not understand each other. That is step 3 failing. Real certificate problems give exit code 60, and Part 6 shows the four kinds.

To look at the certificate of a real, public site (this only reads public information):

```bash
curl -vI https://example.com 2>&1 | grep -E "subject:|issuer:|start date|expire date"
```

If that prints nothing on your Mac, do it in Chrome instead: click the padlock next to the address, then **Connection is secure**, then **Certificate is valid**.

> **On a company network,** the "issuer" you see may be your company's own authority. Some companies inspect HTTPS and re-sign it. That is normal there. Look, do not assume, and never install a certificate you do not understand.

> **Never** switch the check off to "make it work". `curl -k` (ignore certificate errors) is a way to *diagnose*, never a fix. Public certificates are being given shorter lifetimes, stepping down from 398 days to 47 days between March 2026 and March 2029 (CA/Browser Forum ballot SC-081v3), so renewal has to be automatic.

**What we know now:** Meera's request needs three things before any page can arrive: a name turned into an address (DNS), a connection to the right door (TCP), and a lock that proves it is really Corner Cup (TLS). Each can fail in its own way, and each failure message points at a different step.

**Next question:** It is one thing to read about these steps and another to see them. Priya is waiting. How do we look at each step on a real machine, instead of guessing?

---

# Part 2 - The tools for looking at each step

**Where we are:** We know the six steps and how each one can break, but so far it is theory. Priya needs a real answer, so we need tools that show us what happens at each step for Corner Cup.

## 2.1 The diagnostic toolbox

You debug in the same order as the journey: **name, connection, lock, request, page.** The first step that fails is your answer. We practise on the pretend copy of Corner Cup running on your laptop.

| Question | Command (Mac) | What to look at |
|---|---|---|
| Does the name resolve? | `dig example.com` or `nslookup example.com` | `status: NOERROR`, the `ANSWER SECTION`, the TTL |
| Is anything listening at this door? | `lsof -nP -iTCP:8000 -sTCP:LISTEN` | a line = a listener; no output = nobody |
| Can I connect, and what does the server say? | `curl -v URL` | `Connected to`, then lines starting `>` (what you sent) and `<` (what came back) |
| Just the headers? | `curl -I URL` | the status line and headers, no page |
| Where did the time go? | `curl -s -o /dev/null -w '...' URL` | connect time, first-byte time, total |
| What does the browser see? | Chrome or Edge: **DevTools (the developer tools built into the browser)**, opened with Cmd+Option+I, **Network** tab | each request drawn as a bar |

**Exit codes to remember** (this is the same table as in the opening, now as a tool):

| curl exit code | Step | Meaning |
|---|---|---|
| 6 | DNS | could not resolve the name |
| 7 | TCP | could not connect (nothing listening, or blocked) |
| 28 | TCP or the server | timed out |
| 35, 60 | TLS | the lock handshake or the certificate check failed |
| 0, but a 4xx or 5xx status | HTTP | the network was fine; the server said no |

**In real life:** Priya forwards the address. You run `dig` and it answers; you run `curl -v` against your pretend copy and it connects and returns the page. In five minutes you have ruled out DNS and the connection on your own laptop. Without these commands you would still be guessing, or asking Priya to "try again".

> **Careful:** do not run scanners or probe machines you do not own. Test your own laptop and public sites you only read. And do not treat `ping` as "is the site up": many networks block it, and it never touches the door you care about.

## 2.2 Reading a waterfall

The Network tab draws every request as a bar, called the **waterfall**. Click a request and open **Timing** to see where its time went:

```
  |-Queueing-|-DNS Lookup-|-Initial connection-|-SSL-|-Request sent-|-Waiting for server (TTFB)-----|-Content Download-|
   waiting     step 1       step 2              step 3   step 4        the server is working         the page arrives
```

*Key: **TTFB (time to first byte)** is how long until the server starts answering. **SSL (Secure Sockets Layer)** is the older name for TLS, which Chrome still uses on its labels.*

A long TTFB means the server is slow to *start*. A long Content Download means the data is slow to *arrive*. They need different fixes. Here are two requests measured with `curl`: Python's built-in server (fast), and a server that waits 1.5 seconds before answering (you will build it in an exercise):

```
connect 0.000237s  first byte 0.000620s  total 0.000669s     <- fast server
connect 0.000237s  first byte 1.500838s  total 1.500896s     <- slow server: the wait is BEFORE the first byte
```

Connecting took the same time. The whole difference is in the wait for the first byte: the server was busy, not the network.

**In real life:** Meera complains the order page "takes forever", and Priya assumes the shop's internet is slow. The waterfall shows a tiny connection bar and a huge "Waiting for server" bar. The real cause is a slow database query in your order service, and a faster network would not have helped at all.

**What we know now:** We have the tools: `dig` for names, `curl -v` for connections, `curl -I` for answers, the waterfall for time. On our laptop, the pretend Corner Cup works perfectly at every step. That is strange, because Priya has just sent a screenshot from Meera's phone showing a **certificate warning**.

**Next question:** Why would the same shop work on your laptop but warn on a phone? We will come back to that, because we do not yet understand enough. First, once a connection works, what does the server actually *say* back? Priya also says Meera sees yesterday's prices.

---

# Part 3 - What the server says back

**Where we are:** We can inspect each step with real tools. Our laptop shows no problem, but Meera's phone shows a warning, and now Priya adds that old prices are showing too. We move to steps 4 and 5: the question the browser asks, and the answer the server gives.

## 3.1 HTTP messages: methods and status codes

An **HTTP (Hypertext Transfer Protocol)** message is plain text with a fixed shape. Here is a real request and response between `curl` and Python's server (lines starting `>` were sent, `<` came back):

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

The **method** says what you want: `GET` reads something, `HEAD` asks for the headers only (that is what `curl -I` sends), `POST` sends something (a form), `DELETE` removes. A server that does not allow a method answers `405` and lists what it does allow.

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

**Headers you will see every day:** `Host` (which site; one address can host many), `User-Agent` and `Server` (who is asking, what is answering), `Content-Type` and `Content-Length` (what kind of data and how many bytes), `Date` and `Last-Modified` (time), `Cache-Control`, `ETag`, `Set-Cookie` and `Cookie` (remembering, next section), `Location` (moving).

**Versions.** HTTP/1.1 is text with no multiplexing, so browsers open several connections to load a page in parallel. HTTP/2 is binary and sends many requests at once over one connection. HTTP/3 does the same over QUIC (see 3.3).

**In real life:** A customer taps the "Menu" link in Meera's order page, but you typed the link as `/mnu`. The server replies `404`, a fault in the *request*, so the fix is yours to make in the page, not the server's. Later, a bug in your order code crashes and the server replies `500`: that is the *server's* fault, so the operator (you) must fix the code. The first digit tells you who to blame before you read a line of logs.

> **Never** return `200` with an error message in the body. Tools in between (caches, monitors, browsers) read only the code and would think everything worked.

## 3.2 Caching and cookies

**Caching.** The fastest request is the one never made. The server tells the browser how long a copy stays fresh:

| `Cache-Control` says | Meaning |
|---|---|
| `max-age=60` | reuse it for 60 seconds without asking |
| `no-cache` | keep a copy, but **ask the server every time before using it** (it does *not* mean "do not store") |
| `no-store` | do not keep a copy at all |
| `private` / `public` | only the browser may keep it / any cache (even a shared one) may keep it |

If you leave `Cache-Control` out, browsers still cache, using their own guess. When a copy is old, the browser asks a cheap question using the **ETag (entity tag, a fingerprint of the page)**:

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

**Cookies.** HTTP forgets you between requests. A **cookie** is a small note the server asks the browser to keep, so it recognises you next time:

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

Browsers differ on what a missing `SameSite` means (many treat it as `Lax`). Check **MDN (Mozilla Developer Network, a free web reference)** rather than guessing. The cookie standard is still RFC 6265; its replacement is waiting to be published.

**In real life:** *Caching.* On Friday Priya raised the price of a flat white from 4.00 to 4.50. Meera's phone keeps showing 4.00, because your server told browsers `max-age=86400` (one day) on the menu page. The fix is `no-cache` plus an ETag for the menu, so the phone always asks first but still gets a fast "304, unchanged" when nothing moved.

*Cookies.* When Meera adds two cakes to her basket, the server sends `Set-Cookie: basket=abc123`. Every later request carries it back, so the server knows whose basket this is. If you forget `HttpOnly`, a script injected by an attacker could read that cookie and impersonate her.

**Think about it.** What `Cache-Control` would you put on (a) a page that changes every minute, (b) a file whose name contains a version number and never changes, (c) a page showing someone's account balance?

(a) `no-cache` with an `ETag`, or a short `max-age`. (b) a very long `max-age`: one year, 31536000 seconds, is the maximum. (c) `no-store`.

## 3.3 HTTP/3 and QUIC (just be aware)

HTTP/3 carries the same HTTP over QUIC, which runs on UDP and has TLS built in. It exists because with HTTP/2 over TCP, one lost packet delays *every* request on the connection, whereas with QUIC only the affected one waits. If UDP is blocked, clients fall back to TCP. You will not write any of this: servers and browsers negotiate it for you.

**In real life:** Meera is on a train with a patchy signal. On HTTP/2 over TCP, one dropped packet can stall every image on the page at once. On HTTP/3 over QUIC, only the one affected image waits.

**What we know now:** The server answers every request with a status code and headers, and the first digit of the status tells us who must act. We also found two small mysteries: yesterday's prices are a caching setting, and the basket remembering Meera is a cookie. Neither explains the phone's certificate warning.

**Next question:** The answer to a request is usually a page of HTML. What does Meera's phone actually *do* with that text to draw the order page, and does it work for everyone?

---

# Part 4 - What the browser does with HTML

**Where we are:** Priya's old-price complaint is explained by caching, and the basket by a cookie. We are now at step 6 of the parcel journey: the server has sent a page of HTML, and the phone has to turn it into the order page Meera sees. Priya also asks you to improve the page.

The browser reads the text and builds a **tree** called the **DOM (Document Object Model)**, then draws the tree with its own built-in default styling. That is why an HTML page with no styling still has headings, bullets and clickable links. (**CSS (Cascading Style Sheets)**, tomorrow's topic, changes how it looks.)

```
  the HTML text                     the tree the browser builds              what you see
  -----------------                 ---------------------------              ------------
  <body>                            body
    <h1>Corner Cup</h1>               |-- h1 --- "Corner Cup"                 Corner Cup   (big, bold)
    <p>Small-batch coffee.</p>        |-- p  --- "Small-batch coffee."        Small-batch coffee.
  </body>
```

Today's question is: **what does each tag *mean*?** Browsers, search engines and assistive technology (screen readers and voice control) all act on the meaning, not on the look.

## 4.1 The page skeleton and landmarks

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Corner Cup - order</title>
</head>
<body>
  <header>site name, navigation, search</header>
  <main>
    <h1>Order</h1>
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
| `<meta name="viewport">` | makes pages behave on phones |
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

Some rules surprise people (from the W3C and MDN, and checked in a real browser):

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

**In real life:** You build Corner Cup's order page with `<div>` for everything because it looks right. A visually impaired regular, using a screen reader, cannot jump to the menu or find the order form: the page has no landmarks and no headings, so she has to listen to the whole page from the top. With `<header>`, `<nav>`, `<main>` and headings, she skips straight to the part she wants, the way you glance at a page.

## 4.2 Forms

A form is how a person sends you data, such as Meera's order. It needs four things:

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

**In real life:** Meera types "oat flat white" in the order page's search box and presses Enter. A GET form puts it in the address (`/menu?q=oat+flat+white`), so she can bookmark the result. A login form must use POST, so her password travels in the request body and not in a web address that ends up in browser history and server logs.

## 4.3 Everyday elements (keep this table open while you build)

| You need | Use | Note |
|---|---|---|
| a paragraph, emphasis | `<p>`, `<em>`, `<strong>` | pick by meaning, not by look |
| a list | `<ul>` (bullets), `<ol>` (numbered steps), `<li>` | a menu is a list of links |
| a link | `<a href="menu.html">Menu</a>` | link text must make sense alone: "Menu", never "click here" |
| an image | `<img src="..." alt="...">` | `alt` describes the picture to someone who cannot see it; `alt=""` for pure decoration |
| a share preview | `<meta property="og:title" content="...">` (Open Graph) | chat apps read it to build a preview card |

**In real life:** Priya pastes Corner Cup's address into a messaging app and a neat card appears with a title and a picture. That is the Open Graph tags doing their job. Without them, the app shows a bare link, and fewer people tap it.

## 4.4 Tables, expanders, dialogs, custom data

| You need | Use | Note |
|---|---|---|
| a table of data | `<table>` with `<caption>`, `<thead>`, `<th scope="col">` and `<th scope="row">` | tables are for data, never for layout |
| show and hide | `<details><summary>Question</summary>Answer</details>` | built in, works with the keyboard |
| a pop-up window | `<dialog>` | the browser handles focus; controlling it with code comes on Day 9 |
| your own labels on an element | `data-price="450"` | custom attributes for scripts and tests later |

**In real life:** Corner Cup's price list is a table: drink, size, price. A real `<table>` with headers lets a screen reader say "Flat white, regular, 4.50" for each cell. If you built the same grid from `<div>`s, it would read as a pile of unrelated words.

**What we know now:** The server's HTML becomes a tree in the browser, and the meaning of each tag matters: landmarks, headings, labelled forms and real tables all help people and tools understand the page. The order page now loads for Meera, but Priya has just heard back from one more customer.

**Next question:** Rahul, a regular who uses a keyboard and a screen reader, says he cannot press the Order button at all. Why would a page that looks perfect be unusable for him?

---

# Part 5 - Why the meaning of HTML matters

**Where we are:** We improved the order page's structure. Rahul still cannot press the Order button. To understand why, we need to see the page the way his tools see it.

## 5.1 The accessibility tree, names, roles and the keyboard

The browser builds a **second tree** from your HTML, just for assistive tools: the **accessibility tree**. Every item in it has a **role** (what is it: a button, a heading), a **name** (what is it called: "Email", "Log in") and sometimes a state (checked, expanded). Screen readers, voice control and keyboard navigation use this tree, not the pixels.

```
  your HTML  ---------->  the page you SEE
      |
      +--------------->  the accessibility tree  --->  a screen reader reads it out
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

In the quick version the "button" is a `<div>`. It looks like a button but has no role, can never be reached with Tab, and is not inside a form, so Enter does nothing. A real `<button>` inside a `<form>` gives you the role, the focus and the submit for free. Three things a plain `<div>` lacks: a **name**, a **role** and **keyboard focus**.

**In real life:** This is exactly Rahul's problem. Corner Cup's "Order" button is a styled `<div>`. Meera taps it with her finger and it works, so you never noticed. Rahul uses the Tab key to move through the page and Enter to press things; Tab skips straight over a `<div>`, so for him the button does not exist. Changing one tag to `<button>` inside the `<form>` fixes it.

**One correction to a common claim.** People say "a placeholder gives an input no name". In Chrome it does (it falls back to the placeholder, as the quick version's tree shows). You should still use a real, visible `<label>`: a placeholder vanishes the moment you start typing, is not a visible label (the W3C requires labels on inputs), and not every tool treats it as a name.

**To see it yourself:** in Chrome open DevTools, **Elements**, then the **Accessibility** pane.

## 5.2 ARIA (working knowledge)

**ARIA (Accessible Rich Internet Applications)** is a set of extra attributes for when plain HTML has no element for what you are building. The first rule: **use the real element if there is one** (a `<button>`, not `<div role="button">`). You will meet these when you build custom widgets:

| Attribute | What it tells assistive tools |
|---|---|
| `aria-label="Main"` | "this has this name" (used to tell two `<nav>`s apart) |
| `aria-expanded="true"` and `aria-controls="menu"` | "this button opens that panel, and it is open now" |
| `aria-live="polite"` | "announce changes in this area" (status messages) |
| `aria-current="page"` | "this link is the page you are on" |

**In real life:** Corner Cup's order page has a basket that slides open when you tap "Basket (2)". A sighted user sees it open. For Rahul, the button needs `aria-expanded="true"` so his screen reader announces "Basket, expanded", and `aria-live="polite"` on the total so a change to "Total 9.00" is read aloud without him hunting for it.

**What we know now:** A page has two lives: the one people see and the accessibility tree that tools read. A `<div>` that only looks like a button is missing a name, a role and keyboard focus, which is why Rahul could not order. One small change fixed it, and the page now works for him. We have now covered everything on the *customer's side* of the parcel journey.

**Next question:** We have solved the old prices, the basket and Rahul's button, but we have not yet explained Meera's certificate warning, which is what Priya first asked about. For that, we must look at the bigger picture: more pieces sit between a phone and a server than we have met so far. What are they, and which one broke?

---

# Part 6 - Solving the mystery, and the bigger picture

**Where we are:** Meera's original problem is still unsolved. We have everything we need now: names, connections, the lock, the answer, the page and who can use it. This part adds the pieces in between and shows how they explain the certificate warning.

## 6.1 Origins, and why the browser blocks some requests

An **origin** is three things together: **scheme, host and port**. Two addresses are the "same origin" only if all three match:

| Compared with `https://corner-cup.example.com/menu` | Same origin? |
|---|---|
| `https://corner-cup.example.com/cart` | yes (only the path differs) |
| `https://corner-cup.example.com:443/` | yes (443 is the default door for https) |
| `http://corner-cup.example.com/menu` | **no** (scheme differs) |
| `https://api.corner-cup.example.com/menu` | **no** (host differs) |
| `https://corner-cup.example.com:8443/menu` | **no** (port differs) |

Your browser holds your logged-in cookies for many sites. If any page could read any other site's answers using your cookies, every page you open could read your bank. So the **browser** stops a page from one origin from **reading** answers from another origin, unless that other server agrees. The agreement is called **CORS (Cross-Origin Resource Sharing)**. Today is only the idea; the details come on Day 14.

**Try it.** You need two Python servers on two different doors. Door 8000 is your page; door 8002 is "someone else's" data:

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

Doors 8000 and 8002 are different origins. This is what a real Chrome did in exactly this setup:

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

**In real life:** Corner Cup's order page is a React app on `http://localhost:3000` while your FastAPI order service is on `http://localhost:8000`. Different ports mean different origins, so the browser blocks the page from reading the API's answers until the API says it agrees. Developers often think the API is broken, when the API answered `200` and the browser withheld it. CORS also does nothing to protect your API from `curl`, so authorisation is still the server's job.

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

*Key: a **load balancer** is a reverse proxy that spreads requests across several servers. A **CDN (content delivery network)** keeps copies of your files on servers near your users. An **ingress** is the reverse proxy at the door of a Kubernetes cluster (many containers managed together).*

The certificate has to live wherever the lock **ends**. Very often that is the reverse proxy, and the traffic behind it to your FastAPI is plain HTTP on a private network.

**How one address serves many sites.** A proxy can host hundreds of websites on one address. It learns *which* site you want from the name in the very first message of the TLS greeting (the "Hello" in the diagram in 1.4), before any scrambling starts. That field is the **SNI (Server Name Indication)**. In ordinary TLS that message is readable plain bytes. This was checked by catching a curl greeting and reading the name straight out of it. Browsers normally do the same, and newer options exist that can hide it. Connecting by raw IP address sends no name, so a server hosting many sites may hand you the wrong certificate.

**In real life:** Corner Cup's FastAPI service runs in a container, and in front of it sits nginx. Meera's phone talks only to nginx. nginx holds the certificate, ends the lock, and forwards plain HTTP to FastAPI inside the private network. So when the lock fails, you look at nginx's certificate setup first, not at your Python code.

## 6.3 The four ways a certificate check fails

Remember: the browser checks **the chain**, **the name** and **the dates**. A fourth problem, SNI, is about asking by name at all. Each has its own fix and its own owner. These are real messages from `curl`:

```
curl: (60) SSL certificate problem: unable to get local issuer certificate
curl: (60) SSL certificate problem: certificate has expired
curl: (60) SSL certificate problem: self-signed certificate
curl: (60) SSL: no alternative certificate subject name matches target host name 'corner-cup.example.com'
```

(The wording is curl's on Linux, and the host name in the last line will be whichever name you asked for. Mac curl words these a little differently.)

| What went wrong | What it means | Who fixes it |
|---|---|---|
| **Chain**: "unable to get local issuer certificate" | The server did not send its intermediate certificate (or the root is not trusted) | The **server operator**: send the full chain, leaf plus intermediate |
| **Name**: "no alternative subject name matches" | The certificate is for a different name than the one you asked for. Its **SAN (Subject Alternative Name)** list, the names inside it, is wrong | The **operator**: issue a certificate with the right names |
| **Dates**: "has expired" or "not yet valid" | Today is outside the certificate's dates (or **your computer's clock is wrong**) | The operator, or you (fix your clock) |
| **SNI**: right certificate only if you ask by name | The server picks the certificate by the name you send. By IP address you get a default one | You: connect by name. Operator: set a sensible default |

**"It works on my laptop but phones show a warning."** The classic cause is a server that sends only its own certificate and forgets the intermediate. A laptop that has seen the intermediate before, or can fetch it, completes the chain itself. A phone that only trusts the root cannot. The fix is on the **server**, not on every device. In general, some clients repair a missing intermediate and others do not, so one mistake can look random.

**In real life:** This is Meera's warning. Last week you installed Corner Cup's certificate on nginx, but copied only the leaf certificate and not the intermediate. Your own laptop had seen that intermediate before, so everything looked fine to you. Meera's phone had not, so it refused. You fix it once on the server by installing the full chain, and every phone is fixed at the same time.

You will practise reading these in exercise H1.

## 6.4 The names for the parts of a system

You will hear these four words constantly:

```
  BROWSER  ---->  BFF  ---->  API  ---->  DATABASE
  what the        a small     your        where the
  user sees       server      FastAPI     data lives
                  built for   service
                  one front
                  end
```

| Part | What it is | Where it runs |
|---|---|---|
| **Browser** | the client that draws your pages | the user's computer or phone |
| **BFF (backend for frontend)** | a thin server made for one front end: it holds secrets and shapes data (Day 24) | a server or container |
| **API (application programming interface)** | the service with the business logic, here your FastAPI | a container, cluster or serverless |
| **Database** | where the data lives | a managed service or container |

"Where it runs" means one of: your **laptop** (development), a **container** (a packaged program), a **cluster** (many containers managed together) or the **edge** (servers near the user, like a CDN).

**In real life:** Corner Cup grows a loyalty app for staff as well as the customer site. You give each front end its own small BFF so that each only gets the data it needs, while both talk to the same FastAPI order service and the same database. Priya never sees any of this, but it explains why "the site is down" might be a problem in any of four places.

## 6.5 Three more words (just be aware)

**IPv6** is the newer kind of address (`::1` is its loopback). A **CDN** keeps copies of your files near your users. A **WebSocket** starts as an ordinary HTTP request that asks to "upgrade", gets `101 Switching Protocols`, then becomes a two-way channel (Day 15).

**In real life:** A live "your order is being prepared" screen needs updates pushed to Meera's phone without her refreshing. That is what a WebSocket is for, and you will build it later in the course.

## 6.6 Back to "the site is down": a checklist, and the answer for Priya

Work down the list. Stop at the first step that fails.

```
  START: "the site is down"
     |
     v
  1. Does the name resolve?            dig NAME
     |  no --> DNS problem. Wrong or missing record. Owner: whoever runs DNS.
     v  yes
  2. Can I connect?                    curl -v URL
     |  exit 7 (refused)  --> nothing is listening at that door. Owner: start the program.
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

**In real life:** Here is the message you send back to Priya, because it names the step, the cause and the owner. *"DNS and the connection are fine. The certificate on Corner Cup's server is missing its intermediate, so some phones, including Meera's, reject it. The fix is on our server: install the full chain. It is not an app bug, and it will be fixed within minutes."*

**What we know now:** The certificate warning was the third step of the journey failing for some phones only, because the server forgot to send the middle link of its certificate chain. Every other problem we found (old prices, the basket, Rahul's button) came from a different step, and each had a different owner.

**The whole story:** Priya said "the site is down". We followed Meera's request like a parcel: her phone asked DNS for an address (1.2), connected to a door (1.3), checked the lock (1.4), sent an HTTP request and read the answer (3.1), and drew the page from HTML (4.1). Along the way we learned the tools to look at each step (2.1), why prices got stuck (3.2), and why Rahul could not order (5.1). Finally we found the real cause of Meera's problem: a missing intermediate certificate, which only some phones notice. "Down" turned out to be one broken step among six, and now you can find it yourself.

---

# Hands-on lab (about 2 hours)

Do this in a new folder, for example `~/day1/mysite`. Use personal practice content only, nothing from work. The story continues: Priya wants a proper website for Corner Cup.

## Lab 1 - Watch one real request and explain every line (about 20 minutes)

1. Put an `index.html` in `~/day1/mysite` (the one from 1.1 is fine). Start the server: `python3 -m http.server --bind 127.0.0.1 8000`.
2. In another terminal run `curl -v -o /dev/null http://127.0.0.1:8000/` and then `curl -i http://127.0.0.1:8000/`.
3. Open `http://127.0.0.1:8000/` in Chrome with DevTools open on the **Network** tab. Click the request and read **Headers** and **Timing**.
4. Write a file `request-diagram.md`: one page, with the five steps (DNS, TCP, TLS, HTTP, server) and **every header you saw, request and response, with one sentence on what it is for**. For a step that does not happen (TLS on `http://`), say so and why.

## Lab 2 - Build the first two pages of Corner Cup's site (about 30 minutes)

HTML only (no styling, no scripting yet). These two pages are the start of a site you will keep building all course.

- `index.html`: the page skeleton; a `<header>` with the site name, a `<nav>` with a name, and a labelled search form; a `<main>` with one `<h1>`, an "Opening hours" section, a **recipe card** (an `<article>` with ingredients in a `<ul>` and steps in an `<ol>`), and a "Visit us" section; a `<footer>`; and an Open Graph title.
- `menu.html`: a real table (`<caption>`, `<thead>`, `<th scope>`) of drinks and prices. Link the two pages to each other and mark the current page with `aria-current="page"`.

Check yourself: open both pages and use **Tab only** (no mouse). Open DevTools, **Elements**, **Accessibility**: do you see a banner, navigation, main and footer? Does every form field have a name?

## Lab 3 - The exercises (about 70 minutes)

Do exercises **E1, M1 and H1** from `EXERCISES.md`. E2 and M2 are extra practice for later.

---

# Check yourself (closed book, 15 minutes)

Say the answer out loud first, then check.

**1. What happens between typing a URL and the first byte arriving?**
The name is looked up (DNS). A connection is opened (TCP). For https, a TLS greeting checks the certificate and agrees on keys. The browser sends the HTTP request. The server starts answering: that first byte is the TTFB.

**2. Why is `https://localhost:3000` a different origin from `http://localhost:3000`?**
An origin is scheme + host + port. The scheme differs (https vs http), so they are different origins even though the host and port match.

**3. What does a reverse proxy do that a forward proxy does not?**
A reverse proxy sits in front of servers and acts for them (ends TLS, spreads load, caches, routes). Clients do not know it is there. A forward proxy sits in front of clients and acts for them (a company proxy).

**4. A `curl` ends with exit code 7 and another with 28. What is the difference?**
7: refused instantly, nothing is listening at that door. 28: no answer in time: a frozen program or a firewall dropping packets.

**5. Which `Cache-Control` means "keep a copy, but ask the server before every use"?**
`no-cache`. (`no-store` means do not keep a copy at all.)

**6. When is a `<section>` a landmark, and when is a `<header>` the page banner?**
A `<section>` only if it has a name. A `<header>` only when it sits directly inside `<body>`, not inside `<main>`, `<article>`, `<section>`, `<nav>` or `<aside>`.

**7. In the CORS experiment, what did the server do and what did the browser do?**
The server received the request and answered. The browser refused to give the answer to the page, because the origins differ and the server did not agree.

## The two classic mistakes

- **Mixing up "the server is down" with "nothing is listening at that door".** Refused is instant (exit 7); frozen or blocked is a timeout (exit 28). They have different fixes.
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
- Shorter certificate lifetimes: https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/

The outputs marked "real example" were captured by running the commands on a Linux computer in November 2026. Mac output will differ slightly.

---

# Glossary

Every term this lesson introduced, in alphabetical order.

- **AAAA** (quad-A record): a DNS record holding an IPv6 address. First met in 1.2.
- **API** (application programming interface): a service other programs call to get things done, like your FastAPI order service. First met in 6.4.
- **ARIA** (Accessible Rich Internet Applications): extra attributes that tell assistive tools what a custom control is. First met in 5.2.
- **BFF** (backend for frontend): a small server built for one front end. First met in 6.4.
- **CA** (certificate authority): an organisation trusted to sign certificates. First met in 1.4.
- **CDN** (content delivery network): servers near users that keep copies of your files. First met in 6.2.
- **CNAME** (canonical name): a DNS record saying one name is an alias for another. First met in 1.2.
- **CORS** (Cross-Origin Resource Sharing): the way a server agrees that pages from another origin may read its answers. First met in 6.1.
- **CSS** (Cascading Style Sheets): the language for how a page looks. First met in 4.
- **DevTools** (developer tools): the inspection tools built into Chrome and Edge. First met in 2.1.
- **DNS** (Domain Name System): the internet's phone book, turning names into addresses. First met in the opening.
- **DOM** (Document Object Model): the tree the browser builds from HTML. First met in 4.
- **ETag** (entity tag): a fingerprint of a page used to check whether it changed. First met in 3.2.
- **HTML** (HyperText Markup Language): the text that describes what is on a page. First met in the opening.
- **HTTP** (Hypertext Transfer Protocol): the language browsers and servers speak. First met in the opening.
- **HTTPS** (HTTP over TLS): HTTP inside the TLS lock. First met in the opening.
- **IP** (Internet Protocol): the system of numbered addresses that machines use. First met in 1.1.
- **IPv4** (Internet Protocol version 4): the older, four-number kind of address. First met in 1.2.
- **IPv6** (Internet Protocol version 6): the newer, longer kind of address. First met in 1.2.
- **LAN** (local area network): the private network in a home or office. First met in 1.1.
- **MDN** (Mozilla Developer Network): a free reference for web technologies. First met in 3.2.
- **MX** (mail exchange): a DNS record saying where a domain's email goes. First met in 1.2.
- **NAT** (Network Address Translation): a router sharing one public address among many devices. First met in 1.1.
- **NS** (name server): a DNS record saying which servers are in charge of a domain. First met in 1.2.
- **QUIC** (a modern transport protocol on UDP): the base of HTTP/3. First met in 1.3.
- **RFC** (Request for Comments): a numbered internet standards document. First met in 1.4.
- **RTT** (round-trip time): how long one message out and its reply back takes. First met in 1.3.
- **SAN** (Subject Alternative Name): the list of names inside a certificate. First met in 6.3.
- **SNI** (Server Name Indication): the server name sent in the first TLS message. First met in 6.2.
- **SSL** (Secure Sockets Layer): the older name for TLS. First met in 2.2.
- **SSH** (Secure Shell): a way to log in to another computer. First met in 1.3.
- **SYN** (synchronize): the first message of a TCP connection. First met in 1.3.
- **ACK** (acknowledge): the confirming message in a TCP connection. First met in 1.3.
- **TCP** (Transmission Control Protocol): a careful way to connect two computers. First met in the opening.
- **TLS** (Transport Layer Security): the lock that proves identity and scrambles traffic. First met in the opening.
- **TTFB** (time to first byte): how long until the server starts answering. First met in 2.2.
- **TTL** (time to live): how long a DNS answer may be remembered. First met in 1.2.
- **TXT** (text): a DNS record holding free text. First met in 1.2.
- **UDP** (User Datagram Protocol): a fast way to send packets with no promises. First met in 1.3.
- **URL** (Uniform Resource Locator): the web address you type. First met in the opening.

Other words, in plain terms: **browser** (the program that shows web pages), **server** (a computer that answers requests), **cache** (a saved copy kept for speed), **cookie** (a small note the server asks the browser to keep), **landmark** (a named region of a page), **origin** (scheme + host + port), **proxy** (a middleman that forwards requests), **resolver** (a helper that looks names up), **certificate** (a signed statement that a key belongs to a name), **exit code** (the number a command leaves to say how it ended).
