# Day 1 - Networking, the web platform and semantic HTML
**Sat 28 Nov 2026 | 5 h.** Designed from `SYLLABUS_01_DAYS_01-10.md` (Day 1), `TEACHING_CHARTER.md` and `LESSON_DESIGN_MAP.md`. Built and verified as described in `VERIFICATION.md`.

## Order of work
| Step | Do this | Minutes |
|---|---|---|
| 1 | Read `LESSON.md`, layer by layer, running each **Try**, **Predict**, **Observe** and **Break** | 131 |
| 2 | Lab: Part A (annotated request), Part B (build B1), Part C (core pick E1 + M1 + H1) | 120 |
| 3 | Self-test and recall (closed book, at the end of `LESSON.md`) | 15 |
| 4 | Afterwards: compare with `SOLUTIONS.md`; do the Twists; keep E2 and M2 as your interview bank | slack |

## What you need
Python **3.10 or newer** (`python3 --version`), `curl`, `dig`, a terminal and Chrome or Edge. **Install nothing.** Everything uses the operating system and the Python standard library, so no package registry is involved. Everything the lab opens listens on `127.0.0.1` only.

## Folder map
| Path | What it is |
|---|---|
| `LESSON.md` | the lesson: blueprint, six layers, lab, five assignments, coverage map, self-test, sources |
| `SOLUTIONS.md` | reasoning, reference solutions, alternatives, twists and answer sketches (read after attempting) |
| `CHEATSHEET.md` | one page of tables to keep open |
| `VERIFICATION.md` | what was verified, how, what was not, the problems found and fixed, how to re-run |
| `starter/lab/` | `incident_lab.py` (the local broken site), `dnsq.py`, `tlscheck.py`, `peek_hello.py`, `certs/` (throwaway test certificates) |
| `starter/assignments/` | the broken login page and answer-free JSON templates |
| `check/` | `semcheck.py` and one checker per assignment (standard library only) |
| `solutions/` | reference pages and answer files |
| `evidence/` | the real captured outputs (`captures/`), the scripts that produced them, the validator and the sources the lesson is built from |

## Start
```bash
# file: terminal 1 -- the lab (leave it running; Ctrl+C stops it)
cd day-01/starter/lab
python3 incident_lab.py
```
Open a second terminal in the same folder for the commands inside the layers. Run the checks from the `day-01` folder, for example `python3 check/check_e1.py e1_answer.json`.

## Rules for this day
- No CSS and no JavaScript today (they are Days 2 and 7). The checker enforces that for your own pages.
- Personal practice content only; nothing from work in any page you build.
- `curl -k` and `verify=False` are for *diagnosis only*, never a fix.
- The lab's private keys are public test fixtures. Never trust the lab root in your system or browser. If a secret scanner flags `starter/lab/certs/`, exclude that folder.
- macOS tools (`dig`, `lsof`, `ping`, `openssl`) and the DevTools panes are **O** (you run them): their wording differs from the captured Linux output.
