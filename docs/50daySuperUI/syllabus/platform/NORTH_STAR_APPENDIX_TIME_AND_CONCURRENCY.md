# Appendix to the north star: the time reality and the concurrency patterns

**Status:** supporting analysis, 30 Nov 2026. **It does not replace anything.** The canonical planning set is `NORTH_STAR.md` (the product), `PROJECT_SPINE.md` (every day mapped onto it) and `PLATFORM_LEDGER.md` (what exists). Those were written by another session. I wrote a competing master plan in parallel, found the overlap, withdrew it, and kept here only what it adds that those files lack. Nothing here changes their day mapping.

**What this appendix adds, and how it was checked**
1. The real time budget for all 50 days, taken from each day's own "Time plan" line in the syllabus (section 1).
2. A time check of the spine's side-quests against that budget. One of them cannot be done as scheduled (section 2).
3. What the syllabus says Backend Kit v0 provides, which settles part of what the spine marked "to verify" (section 3).
4. Thirteen "many users at once" situations, each tied to the syllabus topic that teaches the pattern, or to the side-quest that has to, or flagged as a gap (section 4).

## 1. The real time budget

Every figure is from the syllabus's "Time plan" line for that day (learn, lab, self-test and slack add up to the day's hours). **Guard** = the most extra minutes a day can honestly afford for a platform step: **at most half the slack, capped at 30, and zero below 15 minutes of slack**. Total slack across the 50 days is **30.2 hours** (31.2 before the AgentDesk additions of 8 Dec 2026, which used 63 minutes on Days 21, 22, 26, 28 and 31). The guards total **11.6 hours**.

| Day | Hours | Project | Slack (min) | Guard | | Day | Hours | Project | Slack (min) | Guard |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | SiteKit | 34 | 15 | | 26 | 3 | Pulse | 10 | 0 |
| 2 | 5 | SiteKit | 52 | 25 | | 27 | 3 | Pulse | 13 | 0 |
| 3 | 3 | SiteKit | 39 | 15 | | 28 | 3 | Pulse | 38 | 15 |
| 4 | 3 | SiteKit | 2 | 0 | | 29 | 5 | Pulse | 3 | 0 |
| 5 | 3 | SiteKit | 0 | 0 | | 30 | 5 | Pulse | 30 | 15 |
| 6 | 3 | SiteKit | 0 | 0 | | 31 | 3 | Pulse | 39 | 15 |
| 7 | 3 | SiteKit | 25 | 10 | | 32 | 3 | Pulse | 1 | 0 |
| 8 | 5 | SiteKit | 98 | 30 | | 33 | 3 | Pulse | 23 | 10 |
| 9 | 5 | SiteKit | 88 | 30 | | 34 | 3 | Atlas | 11 | 0 |
| 10 | 3 | SiteKit | 24 | 10 | | 35 | 3 | Atlas | 2 | 0 |
| 11 | 3 | SiteKit | 25 | 10 | | 36 | 5 | Atlas | 62 | 30 |
| 12 | 3 | SiteKit | 61 | 30 | | 37 | 5 | Desk | 61 | 30 |
| 13 | 3 | SiteKit | 25 | 10 | | 38 | 3 | Desk | 21 | 10 |
| 14 | 3 | Backend Kit | 20 | 10 | | 39 | 3 | Desk | 52 | 25 |
| 15 | 5 | Backend Kit | 56 | 25 | | 40 | 3 | Desk | 46 | 20 |
| 16 | 5 | Backend Kit | 84 | 30 | | 41 | 3 | Agent Console | 29 | 10 |
| 17 | 3 | Backend Kit | 29 | 10 | | 42 | 3 | Agent Console | 34 | 15 |
| 18 | 3 | Backend Kit | 2 | 0 | | 43 | 5 | Pulse | 88 | 30 |
| 19 | 3 | Desk | 37 | 15 | | 44 | 5 | Portfolio | 71 | 30 |
| 20 | 3 | B6-B7 | 7 | 0 | | 45 | 3 | Vue | 15 | 5 |
| 21 | 3 | B6-B7 | 30 | 15 | | 46 | 3 | Vue | 42 | 20 |
| 22 | 5 | Pulse | 34 | 15 | | 47 | 3 | Vue | 7 | 0 |
| 23 | 5 | Pulse | 53 | 25 | | 48 | 3 | Capstone | 51 | 25 |
| 24 | 3 | Backend Kit | 10 | 0 | | 49 | 3 | Capstone | 92 | 30 |
| 25 | 3 | Pulse | 11 | 0 | | 50 | 5 | Capstone | 124 | 30 |

**Fourteen days have a guard of zero** (4, 5, 6, 18, 20, 24, 25, 26, 27, 29, 32, 34, 35, 47). Day 26 joined the list on 8 Dec 2026, when TanStack Router and Decision card 26 were added. On those days nothing can be added: the day's own lab must already be the platform step.

**Day 2 is over budget, and I caused it.** Its slack was 52 minutes. Part 0 (about 45 minutes) and exercise E0 (15 minutes) are my own estimates, unmeasured with a real learner, and together they consume more than the slack. Day 2 therefore has no room for anything else.

## 2. A time check of the spine's side-quests

The spine lists back-end side-quests S1 to S13 and marks some as **required** by a given day. I summed the real slack over each quest's window (from where it "lands" to the day it is required):

| Side-quest (from `PROJECT_SPINE.md`) | Window | Slack in the window | Slack on the required day | Verdict |
|---|---|---|---|---|
| S1 Data model and migrations | Day 14 to 25 | 373 min over 12 days | 11 | enough in total, but scattered: **schedule it onto the big-slack days** |
| S2 Order correctness | Day 14 to 24 | 362 min over 11 days | 10 | same as S1 |
| **S3 Auth and roles** | **Day 24 to 24** | **10 min over 1 day** | **10** | **cannot be done as scheduled.** Day 24's lesson is 100 of 110 minutes. Move it earlier |
| S4 Payments (mock) | Day 44 to 48 | 186 min over 5 days | 51 | feasible |
| S6 Reporting views | Day 27 to 42 | 465 min over 16 days | 34 | feasible |
| S13 Load test | Day 48 to 50 | 267 min over 3 days | 124 | feasible (matches the spine's "about 4.5 hours") |

**Suggested fix for S3:** land its server half (hashing, sessions the BFF can validate, role checks, per-shop scoping) on **Days 21 to 23**, which have 30, 34 and 53 minutes of slack (117 in all, after the 8 Dec 2026 additions), and keep only the "user A cannot see user B" test for Day 24, where the lab already asks for it.
**Where the big slack is** (for any side-quest that needs a long stretch): Days 8 (98), 9 (88), 12 (61), 16 (84), 36 (62), 37 (61), 43 (88), 44 (71), 49 (92) and 50 (124).
**The quests are not sized.** The spine says "a short brief", but no brief exists yet, so these windows show only that the time exists in total. Each brief needs an honest minute estimate before anyone relies on it.

## 3. What the syllabus says Backend Kit v0 provides

Read from Day 14 (item 14.9), Day 15 (15.9), Day 17, and Day 24 (24.10). I read the syllabus descriptions only. **The kit's own code is not in the folder, so none of this is checked against the real thing.**

| Backend Kit v0 offers (per the syllabus) | In Corner Cup terms |
|---|---|
| `/health` | the health and readiness check |
| `/items` with create, read, update, delete | the menu items |
| `/jobs` (start and status) | placing and reading an order |
| `/jobs/{id}/events` as server-sent events | the live order status |
| job events `queued, running, log, done, failed` | order events (the spine uses `queued, brewing, note, ready, cancelled, failed`) |
| `/ws` with a broadcast manager | live updates to every connected staff screen |
| `/auth/login` stub | real sign-in (a day-24 concern) |
| CORS configuration | the Day 14 CORS lab |

The mapping is sound on paper. The one thing to confirm on Day 14 is whether `/jobs` accepts a body rich enough to carry an order's lines and options. If it does not, that is the point where S2 (order correctness) starts.

## 4. Thirteen "many users at once" situations

These are what turn a demo into a full-scale application. Each row says where the syllabus teaches the pattern, or what in the spine has to.

| # | Situation | Pattern | Taught in the syllabus | Otherwise |
|---|---|---|---|---|
| 1 | A customer taps *Place order* twice | disable the button, plus a server idempotency key | 14.8 (prevent double submit), 14.5 (idempotency) | server side: **S2** |
| 2 | Two baristas claim one order | a state machine and a version check | not taught | **S2** |
| 3 | A price changes while someone pays | the order stores a price snapshot, in integer cents | not taught | **S2** |
| 4 | An item sells out after it is in a cart | re-check stock at checkout | Day 8 (pure cart and stock functions) | **S7** (optional) |
| 5 | Hundreds watch one order board | SSE per client; pub/sub when the API has several machines | 15.8 (SSE vs WebSocket), 30.9 (pub/sub for WebSockets) | none |
| 6 | The morning rush | cache the menu, queue work, rate limit | 30.6 (HTTP caching), 30.9 (queues and workers), 24.11 (rate limiting) | **S8** (optional) |
| 7 | Payment succeeded but the order was lost | webhook replay protection, an outbox | not taught | **S4**, **S12** (optional) |
| 8 | The shop's network drops | an offline queue and replay | 30.7 (offline queues), Day 40 (offline banner) | **S11** (optional) |
| 9 | A phone loses signal mid-stream | reconnect with backoff and `Last-Event-ID` | 15.7, 15.13 | none |
| 10 | The API is down | timeouts, retries, a circuit breaker, a kill switch | 30.7, 30.8 | none |
| 11 | Several shops, different hours and time zones | a `shop_id` on every row | not taught | **S1** |
| 12 | A bot hammers the login | rate limiting, no user enumeration | 24.11, 24.2 | **S3**, **S8** |
| 13 | "Delete my data" | export and delete flows, logs without personal data | 24.11 (logging without personal data) | **no side-quest covers export and delete.** `NORTH_STAR.md` lists it under C6 |

**Gap found:** situation 13 is in the product vision and in no side-quest. It fits naturally inside S3 (auth and roles), or as its own small quest.

## 5. Changes I suggest to the canonical files (not applied, for the learner to decide)
1. Add a **time guard** column to `PROJECT_SPINE.md`, using section 1, so every increment is sized against the day.
2. **Move S3** to Days 21 to 23 (section 2).
3. Add "export and delete my data" to S3, or give it its own quest.
4. Write a short minute estimate into each side-quest brief before any of them is marked required.

## 6. What I did not verify
- The slack figures are copied from each syllabus block's "Time plan" line. I did not recompute them.
- The Day 2 overrun (Part 0, E0) uses my own time estimates.
- Backend Kit v0's code was not available, so section 3 is the syllabus's description, not an inspection.
- I did not check `PROJECT_SPINE.md`'s day mappings against each day's full block (only against its lab, as the spine itself states).
