# Day 1 - Exercises

> **Terms in this file** (DNS, TTL, TLS, SNI, SAN, CORS and so on) are explained, with full forms, in the **Glossary at the end of `LESSON.md`**. Look them up there if you are unsure.

Five exercises, easy to hard. Do **E1, M1 and H1** during the lab (about 70 minutes). **E2 and M2** are extra practice: they are also the kind of thing an interviewer asks about, so keep them.

How to work: try it yourself first. If you are stuck, read **one hint at a time**. When you think you are done, check against `SOLUTIONS.md`. Then do the **extra challenge** without looking. Finally, say your answer out loud in about a minute, as if explaining it to a colleague.

Everything below uses only your terminal, Python, `curl`, `dig` and Chrome. Nothing to install.

---

## E1 - Which of these answers? (10 to 15 minutes)

**The situation.** A teammate asks: "Is `example.com` working? And what about the thing on my laptop at port 9999? And can you check `no-such-name.invalid`?" She wants one line per target: *what worked, what failed, at which step.*

**What to do.**
1. Start your Python server: `cd ~/day1/mysite && python3 -m http.server --bind 127.0.0.1 8000` (leave it running).
2. For each target, find out which step works and which fails, and note the `curl` exit code:
   - `https://example.com` (use `dig example.com` first, then `curl -I https://example.com`)
   - `http://127.0.0.1:9999/`
   - `http://no-such-name.invalid/`
   - `http://127.0.0.1:8000/` (your own server: should be fine)
3. Write four lines, for example: `127.0.0.1:8000 - name not needed, connected, 200 OK, all steps fine`.
4. For `example.com`, write down its IP address and its TTL from `dig`.

**How you know you are right.** Your exit codes should be 0, 7 and 6 for the three that do not work out of the box, and 0 for the others. The reasons you give should name the step (DNS, connection, security, HTTP).

**Hints.**
1. `dig` shows a line `status: ...` and an `ANSWER SECTION`. A name that does not exist has `NXDOMAIN` and no answer.
2. `curl -sS URL; echo "exit code: $?"` prints the error and the exit code.
3. Refused is instant. If a connection hangs, add `-m 3` to give up after 3 seconds.

**Questions an interviewer might ask next** (answer each in a sentence or two):
- You lower a DNS record's TTL from 3600 to 60 an hour before a migration. Why?
- How do you tell "connection refused" from a timeout, and what does each tell you?
- What does the `HEAD` method do, and when would you use it instead of `GET`?
- How would you check what is listening on a port on your Mac? Why does it matter whether a server listens on `0.0.0.0` or `127.0.0.1`?

---

## E2 - A recipe page that works for everyone (10 minutes, extra practice)

**The situation.** A cooking blog's recipe page was rebuilt, and a screen-reader user complained she could not find the search box or tell where the recipe starts. Write the page properly.

**What to do.** Create `recipe.html` with the page skeleton and these landmark regions: a `<header>` containing the site name, a `<nav>` with a name, and a labelled search form that uses `method="get"`; a `<main>` containing one `<article>` (one `<h1>`, an image with a meaningful `alt`, the ingredients in a `<ul>`, the steps in an `<ol>`); and a `<footer>`. Also add the viewport `<meta>` and an Open Graph title.

**How you know you are right.**
- Open it in Chrome. Press Tab: you reach the search box and the links in a sensible order.
- DevTools, **Elements**, **Accessibility** pane: you see banner, navigation, search, main and contentinfo. The search box is named "Search recipes" (or whatever your label says).
- There is exactly one `<h1>` and the headings never skip a level.

**Hints.**
1. Start from the skeleton in Part 4 of the lesson. Add one region at a time.
2. The search box needs `<label for="...">` matching the input's `id`, and a `name` so it gets sent.
3. The `alt` describes the dish ("A bowl of spaghetti with lemon"), not the file name.

**Questions an interviewer might ask next:**
- Why one `<h1>`, and what goes wrong if you jump from `<h2>` to `<h4>`?
- Why is a `<header>` inside an `<article>` not the page banner?
- What does a GET search form put in the web address? What would POST do differently?
- When is `alt=""` correct?

---

## M1 - The login form that only works with a mouse (20 minutes)

**The situation.** Support forwards a complaint: "A customer using a screen reader says the sign-in form on our site is unusable, and a keyboard-only user cannot log in at all." Here is the page. Save it as `login-broken.html`:

```html
<!doctype html>
<html>
<head>
<title>Sign in</title>
</head>
<body>
<div class="top">Lab Coffee</div>
<div class="box">
  <div>Sign in to see your orders</div>
  <input type="text" placeholder="Email">
  <input type="password" placeholder="Password">
  <div class="button" onclick="login()">Log in</div>
</div>
</body>
</html>
```

**What to do.** Find the **three problems**, fix them in a copy called `login.html`, and write one comment at the top naming each problem. Keep the original words.

**How you know you are right.**
- Tab goes: email, password, **the Log in button**.
- Click into the password box and press Enter. If you open the page from your Python server (`http://127.0.0.1:8000/login.html`, with `login.html` saved in your `mysite` folder), the browser sends the form and Python's server answers with an error page saying **`Unsupported method ('POST')`** (error 501). That error is the *good* result: it proves the browser sent the form. (If you open the file directly from disk instead, you will probably see a "file not found" page for `/login`; I did not test that case.) On the broken page, nothing happens at all.
- DevTools Accessibility pane: a banner, a main, a heading level 1, the two fields named "Email" and "Password", and a **button** named "Log in".

**Hints.**
1. Ask: what is a `<div class="button">` to a keyboard? And what must wrap the fields so Enter can submit them?
2. Every field needs a visible label, and a page needs `lang`, a `<main>` and an `<h1>`.
3. Three families of problem: **names** (labels), **controls** (a real button inside a real form), **structure** (`lang`, `main`, heading, landmarks).

**Questions an interviewer might ask next:**
- Walk me through what a screen reader would say for the broken page, and for yours.
- Why `<button>` and not `<div role="button" tabindex="0">`?
- Why is a placeholder not a label?
- What do `type="email"` and `type="password"` give you?

**Extra challenge.** After a correct login the server sends back a session cookie. Write the one-line `Set-Cookie` header for a cookie named `session` that: page scripts cannot read; is only sent over HTTPS; and is not sent on requests started from other websites. Add a comment line explaining each part.

---

## M2 - The page that takes forever (20 minutes, extra practice)

**The situation.** A customer says the page "takes forever". Your manager wants to know which step is slow and what to change. "Buy faster internet" is not an answer she will accept without evidence.

**Set-up.** Save this as `slow_server.py` and run it with `python3 slow_server.py` (it answers every request after 1.5 seconds). Keep your normal server running on 8000 as the "fast" comparison.

```python
# slow_server.py - answers every request after 1.5 seconds
import http.server, time

class Slow(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        time.sleep(1.5)                      # the server "thinks" before answering
        body = b"hello\n"
        self.send_response(200)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

http.server.HTTPServer(("127.0.0.1", 8001), Slow).serve_forever()
```

**What to do.**
1. Measure both servers with `curl -s -o /dev/null -w 'connect %{time_connect}s  first byte %{time_starttransfer}s  total %{time_total}s\n' URL` (ports 8000 and 8001).
2. Then open `http://127.0.0.1:8001/` in Chrome, DevTools, **Network**, click the request, **Timing**, and read the waterfall.
3. Write five lines: the slowest step; the two numbers that prove it; which steps you can rule out and why; and what you would change.

**How you know you are right.** Connecting takes about the same for both. The difference is a large *first byte* time for the slow one, and a tiny difference after that. Your conclusion should be "the server is slow to start answering", not "the network is slow".

**Hints.**
1. Compare `connect` with `first byte`. Which one grew?
2. A long wait *before* the first byte is the server working. A long wait *after* it is the data arriving.
3. Your fix has to be about what the server does (work it does, or answers it could remember), not about the connection.

**Questions an interviewer might ask next:**
- What is TTFB and what does it measure?
- Would HTTP/2 or HTTP/3 fix this page? Why or why not?
- What would the timing look like if DNS were the slow part? If the download were?
- Which cache headers could remove the wait for repeat visitors, and what is the risk?

**Extra challenge.** A teammate's page at `http://127.0.0.1:8000` wants to show data from `http://127.0.0.1:8001`. Will the browser let the page read it? Say why, and who enforces it.

---

## H1 - Staging works on my laptop, phones show a certificate warning (40 minutes)

**The situation.** The QA lead reports that the staging site opens fine on your laptop but phones show a certificate warning. The release is tomorrow. She has collected the evidence for four different staging addresses and pasted it into chat. (These are real command outputs from test servers, with the host names changed.) She wants a written diagnosis she can forward.

**Case A**
```
$ curl https://staging-a.example.com/
curl: (60) SSL certificate problem: unable to get local issuer certificate

$ openssl s_client -connect staging-a.example.com:443 -servername staging-a.example.com
Certificate chain
 0 s:O = Example, CN = staging-a.example.com
   i:O = Example, CN = Example Intermediate CA
Verify return code: 21 (unable to verify the first certificate)
```

**Case B**
```
$ curl https://staging-b.example.com/
curl: (60) SSL certificate problem: certificate is not yet valid

$ echo | openssl s_client -connect staging-b.example.com:443 2>/dev/null | openssl x509 -noout -dates
notBefore=Jan  1 00:00:00 2036 GMT
notAfter=Jan  1 00:00:00 2037 GMT

$ date
Sun Nov 29 2026
```

**Case C**
```
$ curl https://staging-c.example.com/
curl: (60) SSL: no alternative certificate subject name matches target host name 'staging-c.example.com'

$ echo | openssl s_client -connect staging-c.example.com:443 -servername staging-c.example.com 2>/dev/null | openssl x509 -noout -ext subjectAltName
X509v3 Subject Alternative Name:
    DNS:other.example.com
```
(The same output shows the certificate chain itself verifies fine.)

**Case D**
```
$ curl https://203.0.113.20/
curl: (60) SSL: no alternative certificate subject name matches target host name '203.0.113.20'

$ curl --resolve staging-d.example.com:443:203.0.113.20 https://staging-d.example.com/
(HTTP 200 OK - works, certificate accepted)
```

**What to do.** For each case write:
1. **The cause**, in one of these families: *chain*, *name* (the certificate's list of names, called the SAN), *dates* (including a wrong clock), or *SNI*.
2. **The line of evidence** that proves it.
3. **The fix, and who has to make it** (the server operator, or you).

Then add a **short note**: staging sits behind a reverse proxy that ends TLS. Which component must hold the certificate?

**How you know you are right.** Cases A to D map to four *different* families, one each, and you can point at a specific line for each. Your note names the reverse proxy.

**Hints.**
1. For each case, ask the three checks the browser does: is the *chain* complete, does the *name* match, is today inside the *dates*? Exactly one fails, except D, which is about *how you asked*.
2. Cases C and D both say "no alternative subject name matches". What is different about *what you typed* in each? Try the same address with and without a name.
3. In case A, count the certificates in the chain `openssl` printed. Should there be more?

**Questions an interviewer might ask next:**
- Why would the same server pass on a laptop and fail on a phone?
- What is sent in the very first message of a TLS handshake, and why does a proxy need the server name in it?
- What are a root, an intermediate and a leaf certificate, and which must the server send?
- When a client rejects the certificate, what does the server see?

**Extra challenge.** Public certificate lifetimes are being cut in steps toward 47 days. What must change in how staging certificates are issued so a missed renewal never becomes an incident?
