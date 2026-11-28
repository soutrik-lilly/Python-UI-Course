# Module A: audit findings (Agent 2, in-session)
Date: 2026-11-21. Subject: `01_LESSON_MODULE_A.md` and `02_EXERCISES_AND_SOLUTIONS_A.md`, against `00_DOSSIER_MODULE_A.md` and `UI_MASTERY_SYLLABUS_v3_LKIF_3DAY.md`.

**This is a list of findings, not a score.** The same model wrote the lesson and audited it, so this is not an independent certification. Your rule says never self-certify. For certification, run `04_AUDITOR_CHARTER.md` in a fresh chat.

---

## 1. Method

1. Re-read the lesson from top to bottom as a beginner would, looking for undefined terms, forward references, and claims without evidence.
2. Extracted every `file:` code block from the lesson and the solutions file (29 blocks) and ran them (`evidence/verify_lesson_A.py`, log `evidence/run_log_lesson_A.txt`): **99 checks, 99 passed** after fixes (36 + 24 + 26 + 13).
3. Checked the claims about Chrome DevTools against Chrome's own documentation. This changed the lesson (finding F1).
4. Compared the lesson with the syllabus lines, the six v2 objectives, and the nine exit criteria in the dossier.

**Execution labels in the evidence log**
| Label | Meaning | Count of checks |
| --- | --- | --- |
| BROWSER-RUN | Executed in headless Chromium (build 1243, Playwright 1.63). Includes 3 checks against a stand-in server | 36 |
| RUN | Executed in Jinja2 3.1.6 or Python 3.12 (templates, experiment output, TOML parsing, CSP header) | 24 |
| LOGIC-RUN | The lesson's FastAPI route code executed against a **stand-in I wrote**. It models the documented behavior. It is not FastAPI. | 26 |
| COMPILED | `py_compile` only | 13 |

---

## 2. Defects found and fixed

| # | Severity | Finding | Fix |
| --- | --- | --- | --- |
| F1 | Major | The lesson said the **Computed** tab shows the nested-box diagram. Chrome's documentation puts the **Box Model** diagram in the **Styles** tab (button "Show sidebar"). Also, in Computed, `width` for a content-box element is the content width, so it would not show 230. | Rewrote A4: verify widths with `offsetWidth` in the Console (checked in Chromium), then look at the Box Model diagram in Styles. E4 changed the same way. |
| F2 | Major | A5 used `closest`, `dataset`, `typeof` and string escapes without teaching them (a forward reference). | Added four rows to the vocabulary table and a "read `app.js` aloud" walkthrough. |
| F3 | Major | A3 gave a full page skeleton without explaining `<!DOCTYPE html>`, `lang`, `charset`, `<title>` or `href="#entries"`. | Added "Reading the skeleton". |
| F4 | Major | The verification note said the FastAPI files were checked "for syntax and imports only", which understated what I did, and "stand-in" was not mentioned. | Rewrote it: logic run against a stand-in; **real FastAPI was never run**. |
| F5 | Major | The lesson said the Styles pane lists "the winner first". Chrome's docs say only that overridden declarations are crossed out, and that hovering a selector shows its specificity. | Reworded to what the docs support. |
| F6 | Minor | "The Network row has no status" when the server is down is imprecise. | Reworded: "a failure instead of an HTTP status code". I did not see the exact label in a real DevTools window. |
| F7 | Minor | "Pseudo-class" was undefined. `::before` and `::after` in the reset were unexplained. | Defined both. |
| F8 | Minor | "Why HTML is forgiving" was stated as fact without a source. | Relabelled as a common explanation, not history. |
| F9 | Minor | E9 was vague. E4's hint pointed to the wrong tab. | E9 is now a testable `votes_label` macro, with a solution that is run. E4 fixed. |
| F10 | Minor | The "Further reading" MDN forms link was a guessed address. | Replaced with the address that appeared as a live search result. |
| F11 | Verifier bugs (mine, not lesson defects) | Three: an `onclick` test where Playwright called my function; route coroutines run inside Playwright's event loop; a regex that captured the wrong block. | Fixed; every claim was re-run after each fix. |

---

## 3. Open items

| # | Severity | Item | Why it is open |
| --- | --- | --- | --- |
| O1 | **Major, unmeasured** | **Time.** The module asks you to type roughly 330 lines and read a lot, in 150 minutes. For a true beginner this is probably tight, and A6 the tightest (new project, `uv sync` waiting on the network, six files). | I cannot time you. Mitigations already in the lesson: copy `pyproject.toml`, edit instead of retype in A7 and A8, a time warning in A6, and a request to log real timings. Please log how long each block takes; Module B will use your numbers. |
| O2 | Major, only you can close it | **Real FastAPI, Starlette 1.3.x, uvicorn and `uv` were never run.** | Not installed where I work, and I did not install (ruling R2). What is checked: the signature `TemplateResponse(request, name, context)` and the `select_autoescape()` default come from FastAPI's current reference page; the route logic ran against the stand-in. What is only assumed: a required query parameter that is missing returns 422 with a `detail`; an unknown path returns 404 JSON; `text/html` content type. You confirm all of these in A6 and A8. |
| O3 | Minor | **DevTools steps were taken from Chrome's documentation, not from a live DevTools window** (headless Chromium has no DevTools UI). Confirmed in the docs: right-click Inspect; Elements, Styles, Computed, Console, Network; Show sidebar and Box Model in Styles; crossed-out overridden declarations; specificity tooltip on hover; Payload, Headers, Response, Preview, Timing tabs; Preserve log; Edit and resend as fetch. | Cannot be tested here. |
| O4 | Minor | The `curl` output in A2 came from Python 3.12.3's `http.server` in my sandbox. Your dates and version will differ; the lesson says so. | By design. |
| O5 | Minor | MDN pages for specificity and `box-sizing` were fetched earlier in this session, not re-fetched by this audit. The behavior they describe was re-verified in Chromium. | The independent audit should re-fetch them. |
| O6 | Minor | `curl` may behave differently on your machine if Python's `http.server` flags differ (`--bind` needs Python 3.4 or later). | Low risk; flagged for completeness. |

---

## 4. Conformance

| Check | Result |
| --- | --- |
| Hours | 8 blocks sum to 150 minutes, as scheduled. Whether a beginner fits in them is O1. |
| Syllabus "keep" (six v2 objectives) | All six covered: nested HTML and block/inline (A3), the DOM (A5), selectors, specificity, cascade (A4), box model and `border-box` (A4), events (A5), DevTools Elements and Network (A3 to A8). |
| Syllabus "start with a 20-minute skip test" | A1: 14 questions, answer key at the end, mapped to blocks. |
| Syllabus "add DevTools (Elements and Network)" | Elements from A3 on; Network in A8, on your own app. |
| Syllabus "cut the long form" | No deep HTML, CSS or JavaScript. `!important`, `@layer`, margin collapse, `inline-block` only named. |
| Ruling R1 additions | Forms and query strings (A7, 15 min) and Jinja2 minimum with project setup (A6, 20 min) are in. |
| Nothing from Module B or later taught early | HTMX, Alpine, Tailwind, daisyUI are only named as forward links. |
| Policy | Packages via the Lilly Artifactory index; credentials only in environment variables; no Lilly data sent to a public site. `jinja2` flagged as a new dependency. Example data is invented. |

**Exit criteria map**
| # | Exit criterion | Taught | Practiced | Executed in evidence |
| --- | --- | --- | --- | --- |
| 1 | Valid nested HTML, block vs inline | A3 | E1 to E3 | page, broken page, table |
| 2 | URL to pixels | A2 | A2 lab | `curl` capture, served page |
| 3 | Which rule wins | A4 | E5, E6 | cascade files |
| 4 | Box widths | A4 | E4 | `offsetWidth` 230, 200, 350 |
| 5 | Read a script; unsafe `innerHTML` | A5 | E7, E8 | events lab, CSP demo |
| 6 | DevTools | A3 to A8 | E11 | documentation only (O3) |
| 7 | GET vs POST | A7 | E10 | browser against stand-in |
| 8 | Jinja2 reading and writing | A6 | E9 | templates rendered |
| 9 | `uv` project and a running route | A6 | A6 steps | **not run (O2)** |

---

## 5. What I would check next if I were independent
1. Re-fetch every link and every source claim (the trivia, the W3C quote length, the Chrome and MDN statements).
2. Time yourself on A6 and A7 for real.
3. Run A6 and A8 with real FastAPI and report any difference from the stand-in.
4. Look for a better example than the invented entries, once the real LKIF shapes are in use (Module B).

## 6. Status for you
- Critical open: none known.
- Major open: O1 (time) and O2 (real FastAPI never run). Neither blocks starting Day 1. Both need your feedback.
- Ready for you to read and use.
