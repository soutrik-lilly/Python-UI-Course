# Day 1 - Design notes (author only; the learner does not read this)

These are the design decisions behind `cc-course/d1/LESSON.md`. The design vocabulary here (archetype, spine, hook) is allowed in this file and nowhere in the learner's files (Charter rule R1).

## Source
Syllabus block: Day 1 of `SYLLABUS_01_DAYS_01-10.md` (18 items: 13 core, 3 working, 2 aware; 131 learn minutes; lab 120; self-test 15; slack 34). Charter: `TEACHING_CHARTER.md` including section 0A.

## Design
- **Archetype:** A1 journey and protocol. **Spine:** S1 follow one request end to end, S3 learn each step by watching it fail.
- **Core insight:** a web request is a chain of six hand-offs; every report of 'the site is down' is one broken hand-off, and you can find which, in order.
- **The story** (rule R4): Corner Cup, a coffee shop. Characters: Meera (customer), Priya (owner), the engineer (the reader), Rahul (a regular who uses a keyboard and screen reader). Launch morning, 'the site is down'.
- **Mystery thread:** the shop works on the engineer's laptop but Meera's phone shows a certificate warning. It is planted at the end of Part 2, parked in Parts 3 to 5, and solved in Part 6 (a missing intermediate certificate). This is what keeps the parts connected.

## Part map
| Part | Items | Story beat | Question it leaves open |
|---|---|---|---|
| 1 | 1.1 to 1.4 (addresses and ports, DNS, TCP and UDP, TLS) | follow Meera's request through steps 1 to 3 | how do we look at this ourselves? |
| 2 | 1.5 (tools) | run the tools; laptop is fine; phone screenshot shows a warning | what does the server say back? old prices? |
| 3 | 1.6 to 1.8 (HTTP, caching and cookies, HTTP/3) | old prices (cache), basket (cookie) | what does the browser do with the HTML? |
| 4 | 1.9 to 1.12 (skeleton and landmarks, forms, everyday elements, tables and dialogs) | improve the order page; Rahul reports a problem | why can Rahul not press Order? |
| 5 | 1.13 to 1.14 (accessibility tree, ARIA) | Rahul's button is a div | where is the phone warning from? |
| 6 | 1.15 to 1.18 (origins, proxies and certificates, system parts, IPv6 CDN WebSocket) | the missing intermediate certificate; the message to Priya | (end of day) |

## Reader-rule coverage
R2 terms: 40 terms, all expanded at first use, all in the glossary. R3: all 21 concept sections have an 'In real life' example. R4: openers and closers tell the story (checked by reading them alone). R5: at least one diagram in every part. R6: nothing to install; the only helper script (`slow_server.py`) is printed in full in `EXERCISES.md`.

## Known weaknesses (honest)
- At about 11,000 words the lesson is long. Candidates to trim if the learner finds it heavy: the tables in 4.3 and 4.4, and the 'Where the facts come from' list.
- Exercises and solutions use terms the lesson defines; they say so at the top, but they are not linted for term expansion.
- Part timings (the syllabus's 36/9/19/26/13/28 minutes) were estimated, not measured with a real learner.
