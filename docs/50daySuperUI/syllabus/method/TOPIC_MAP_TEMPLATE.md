# Topic map - template (Charter R19)

**Purpose:** define what *complete* means for one topic **before** any lesson text is written. Copy this file to `cc-course/dN/design_notes/topics/<TOPIC>_MAP.md` (for example `FLEXBOX_MAP.md`). It is the author's working file, never part of the learner's four files. The lesson is done only when every subtopic below is covered; `tools/topic_check.py` checks it.

---

# Topic map - <topic name>
**Day:** <N>  **Weight (R17):** heavy | light  **Why this weight:** <daily use on the front end and the back end; how often it causes bugs; how often it is asked in interviews; how hard it is>

## 1. Sources (at least three, the official ones first)
| # | Source | Kind | Link | Read on |
|---|---|---|---|---|
| S1 | <the specification or official documentation> | official | <link> | <date> |
| S2 | <the official guide set, for example MDN's guides for this topic> | official guide | <link> | <date> |
| S3 | <a respected in-depth guide or course> | expert guide | <link> | <date> |
| S4 | <real products, the learner's own code (AgentDesk, Apopax), real incidents and bug reports> | practice | <link or file> | <date> |

## 2. Subtopics (the complete list)
Every subtopic any source above covers, plus what practice adds. One row each; ids are stable (`FX-01`, `FX-02` ...) and the lesson cites them.

| Id | Subtopic | From sources | Heavy or light | Lesson section |
|---|---|---|---|---|
| XX-01 | <subtopic> | S1, S2 | heavy | <section number, filled in when written> |

## 3. What every subtopic gets in the lesson
For each id above, the lesson has all of these (the checker looks for the id next to each):
1. **The problem** it solves, from the story or a real product.
2. **How it works and why** (the theory, why it was designed that way, the alternatives).
3. **A minimal example** (code in a fenced block, R15).
4. **An applied example** from a real product or Corner Cup.
5. **Pitfalls** (the classic mistakes and how they show up).
6. **Answered questions** (conceptual and interview, behind click-to-reveal blocks).

## 4. Comparison with the best source
After the chapter is written: list every heading of the best source (S2 or S3) and the lesson section that covers it. Anything not covered is either added or written here with the reason (for example, "historical syntax, deliberately left out").

## 5. Coverage result
- Subtopics in the map: <n>   covered: <n>   (must be 100%)
- `topic_check.py` result: <PASS or FAIL, date>
