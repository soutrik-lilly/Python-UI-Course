# Module B: audit findings

**Who wrote this.** The same assistant that wrote the lesson. This is a **self-review, not an independent audit**, and it gives **no score** (you told me never to self-certify). For an independent audit, open a fresh chat, give the auditor the lesson, the solutions, the evidence folder and `05_AUDITOR_CHARTER_B.md`.

**What I did.** (1) Extracted every `file:` block from the lesson and the solutions, built one project tree per stage (B1 to B9, and S for the solutions), and ran them: **87 checks, all passing** (`evidence/verify_lesson_B.py`, `evidence/run_log_lesson_B.txt`). (2) Re-read the lesson for statements that no check covers, and ran the ones I could.

## Defects found and fixed during the build

| # | Defect | Found by | Fix |
| --- | --- | --- | --- |
| F1 | The first lesson draft (1,968 lines) put the whole app in front of a beginner in block B1, and its claim "every file was extracted and run" had no verifier behind it | Reading it against your request for small steps | Moved to `superseded/`; wrote this simpler lesson |
| F2 | B6 "Break it" said the strip "updates once, then stops" but the steps I wrote would have removed polling from the start | Tried the steps | Rewrote the step; now tested (the strip changes, then no more polls) |
| F3 | B7 "Break it" said a stray paragraph "may be placed in the row". Observed: it lands inside the table body and leaves two elements with the same id | Ran it | Wording now says what happens |
| F4 | B8 said the counter "changes" after adding an entry. It does not (it counts active entries; a new entry is waiting) | Reading my own check, which expected "2 active" | Wording fixed |
| F5 | B4 promised `from:body` would appear in B7. It does not | Cross-reading | Removed the promise |
| F6 | My first "server stopped" test did not fire `htmx:sendError`, because the browser reused an open connection | Debugging | The verifier now closes connections like a real stopped server; the claim holds (event fires, message appears) |
| F7 | Typing load: 714 lines in B1 to B9, with 166 in the 20-minute B8 | Counting | Copy-allowed: stylesheet, bench files, security-lab files. Add only two lines to `main.py` each time. Now about 459 lines to type. B8 now 30 minutes, B10 15 |
| F8 | One test failed because I put it after a check that changes the data | Reading the failure | Reordered (test mistake, not a lesson error) |
| F9 | The exact JSON text FastAPI sends is not something I could run | Thinking about what I can claim | Lesson now says "something like" |

## Open items (the ones that matter)

| # | Item | What I need from you |
| --- | --- | --- |
| **O1** | **Time.** After the copy-allowed rules and the "add two lines to `main.py`" rule, you type about **459 lines**: B1 63, B2 65, B3 41, B4 37, B5 37, B6 44, B7 55, B8 88, B9 29. The minutes are my estimates, not measurements. B1, B2 and B8 are the tightest | Write down the real minutes per block and tell me. I will re-balance |
| **O2** | **Real FastAPI, uvicorn and uv were never run.** The route code ran against my stand-in. Behaviours I assumed from FastAPI's docs and did not run: `Annotated[str, Form()] = ""` with a default; two decorators (`@router.get`, `@router.post`) on one function; `StaticFiles(directory=<Path>)`; `request.headers.items()` lower-case keys; `Response(status_code=204)` has no body; `HTTPException` becomes a 404; the exact JSON text of `/api/hello`; FastAPI's own 422 is JSON when a required form field is missing | Run it in Setup step 7 and the labs. Tell me what differs |
| **O3** | **Download source (R3).** The htmx file comes from the official GitHub tag; its fingerprint equals the one in the official docs. I used no package manager. Whether your company allows that source is not for me to decide | Ask your platform team; or tell me the Artifactory path if there is one |
| **O4** | **`python-multipart`.** New dependency, needs approval. The floor `>=0.0.20` is my choice; PyPI showed a newer version (0.0.33) on the page I read. Not checked against Starlette 1.3's requirement | `uv sync` will tell you; send me the message if it complains |
| **O5** | **Docs-only claims (not run):** HTTP 286 stops polling; `Vary: HX-Request`; `historyRestoreAsHxRequest`; htmx 4's out-of-band order and `hx-delete`; `fetch()` in htmx 4 | Fine as long as they stay marked in the lesson |
| **O6** | **Secondary sources.** "Version 2 will keep being supported" comes from writers about the announcement, not from an official page I read; the lesson says so | None |
| **O7** | **DevTools steps** (Network tab, Preserve log, Console, Elements) follow Chrome as I know it; I tested the behaviours, not the clicks in your Chrome | Tell me if a step does not match your screen |
| **O8** | **Real browser.** I used headless Chromium, not your Chrome. The console message about the inline style may be worded differently | Same |
| **O9** | **Provenance.** Part of this session's earlier work (the integration playground, a first lesson draft, two harnesses) was made before my current notes begin. I read it and re-ran its checks; I did not watch it being made. The first draft is kept in `superseded/` | None |

## What I could not check
Accessibility of the pages (keyboard use, screen readers); behaviour on other browsers; behaviour with a real proxy in front of the server; load with many users.

## What an independent auditor should do first
1. Run Setup steps 1 to 7 on a clean machine and time them.
2. Do blocks B1 to B3 and compare each "You should see" with the screen.
3. Re-run `verify_lesson_B.py` and read what each check really asserts (the stand-in is in the same file).
4. Pick five sentences that state a fact about htmx or FastAPI and find them in the official docs.
