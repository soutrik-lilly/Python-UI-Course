#!/usr/bin/env python3
"""week_check.py - enforces Charter rule R14 (the week design pack comes first).

Usage (from the course root, the folder that holds cc-course/):
    python3 docs/50daySuperUI/syllabus/tools/week_check.py docs/50daySuperUI/syllabus/days/WEEK_01_DESIGN.md
Options:
    --course-root DIR    the folder that holds cc-course/ (default: the current folder)
    --allow-unapproved   report a missing approval as a note instead of a failure

It fails when: a section A to G is missing; the pack is not approved; a syllabus item of the
week is missing from section E; an inventory row in section C has no valid home; a day of the
week has no design in section D, or a design misses one of its eight lines (including the depth plan, R17); a built day lacks
LESSON.md, or lacks an exercise promised in its "Exercises:" line in EXERCISES.md or SOLUTIONS.md; or a built
day lacks REVISION_QA.md with its ten sections and an answer block for every question (Charter R16).
"""
import argparse, glob, os, re, sys

SECTIONS = ["## A. Goal and gate", "## B. Reference survey", "## C. Component and concept inventory",
            "## D. Day designs", "## E. Coverage check", "## F. Time check", "## G. Approval"]
QA_SECTIONS = ["## 1. Definitions", "## 2. Short questions", "## 3. Conceptual questions", "## 4. Long questions",
               "## 5. Application questions", "## 6. Predict the result", "## 7. Debugging questions",
               "## 8. Interview questions", "## 9. Compare and choose", "## 10. Memorise this"]
DAY_LINES = ["Depth plan", "Examples", "Explanation angles", "Exercises", "Assignment", "Theory questions",
             "Interview questions", "Mix and match"]

def section(text, title):
    start = text.find(title)
    if start < 0:
        return ""
    nxt = text.find("\n## ", start + len(title))
    return text[start: nxt if nxt > 0 else len(text)]

def syllabus_items(days_dir, first, last):
    items = {}
    for path in sorted(glob.glob(os.path.join(days_dir, "SYLLABUS_*.md"))):
        text = open(path, encoding="utf-8").read()
        for block in re.split(r"(?m)^(?=## Day \d+ - )", text):
            m = re.match(r"## Day (\d+) - ", block)
            if m and first <= int(m.group(1)) <= last:
                items[int(m.group(1))] = re.findall(r"(?m)^\| (\d+\.\d+) \| [CDWA] \|", block)
    return items

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pack"); ap.add_argument("--course-root", default=".")
    ap.add_argument("--allow-unapproved", action="store_true")
    a = ap.parse_args()
    text = open(a.pack, encoding="utf-8").read()
    fails, notes = [], []

    for s in SECTIONS:
        if s not in text:
            fails.append(f"section missing: '{s}'")
    m = re.search(r"\*\*Days:\*\*\s*(\d+)\s*-\s*(\d+)", text)
    if not m:
        fails.append("no '**Days:** first-last' line"); first = last = 0
    else:
        first, last = int(m.group(1)), int(m.group(2))

    appr = re.search(r"(?m)^Approved:\s*(.+)$", section(text, "## G. Approval"))
    if not appr:
        fails.append("no 'Approved:' line in section G")
    elif appr.group(1).strip().lower().startswith("not yet"):
        (notes if a.allow_unapproved else fails).append("the pack is NOT APPROVED yet (Charter R14: no day is built before approval)")

    cov = section(text, "## E. Coverage check")
    covered = set(re.findall(r"(?m)^\| (\d+\.\d+) \|", cov))
    items = syllabus_items(os.path.dirname(os.path.abspath(a.pack)), first, last)
    for d in range(first, last + 1):
        if d not in items:
            fails.append(f"Day {d} not found in the syllabus files")
            continue
        missing = [i for i in items[d] if i not in covered]
        if missing:
            fails.append(f"Day {d}: syllabus items missing from section E: {missing}")
    total = sum(len(v) for v in items.values())

    inv = section(text, "## C. Component and concept inventory")
    rows = [r for r in re.findall(r"(?m)^\|(.+)\|$", inv) if not re.match(r"\s*-+\s*\|", r) and "Component or concept" not in r]
    for r in rows:
        cells = [c.strip() for c in r.split("|")]
        home = cells[2] if len(cells) > 2 else ""
        hm = re.match(r"(?:later: )?Day (\d+)", home)
        if not hm:
            fails.append(f"inventory row without a valid home: '{cells[0]}' -> '{home}'")
        elif not home.startswith("later:") and not (first <= int(hm.group(1)) <= last):
            fails.append(f"inventory row homed outside this week without 'later:': '{cells[0]}' -> '{home}'")

    des = section(text, "## D. Day designs")
    exercises = {}
    for d in range(first, last + 1):
        dm = re.search(rf"(?ms)^### Day {d} - .*?(?=^### Day |\Z)", des)
        if not dm:
            fails.append(f"Day {d}: no design in section D"); continue
        for line in DAY_LINES:
            if not re.search(rf"(?m)^- \*\*{re.escape(line)}:\*\*\s*\S", dm.group(0)):
                fails.append(f"Day {d}: design misses the line '{line}'")
        em = re.search(r"(?m)^- \*\*Exercises:\*\*\s*(.+)$", dm.group(0))
        if em and re.fullmatch(r"\s*[EMHC]\d+(\s*,\s*[EMHC]\d+)*\s*", em.group(1)):
            exercises[d] = re.findall(r"[EMHC]\d+", em.group(1))   # a clean list of ids: these are promises

    bm = re.search(r"\*\*Built days:\*\*\s*(.+)", text)
    built = re.findall(r"(\d+)\s*\(([^)]+)\)", bm.group(1)) if bm else []
    for day, folder in built:
        d = int(day); base = os.path.join(a.course_root, folder.strip())
        for f in ("LESSON.md", "EXERCISES.md", "SOLUTIONS.md", "REVISION_QA.md"):
            if not os.path.exists(os.path.join(base, f)):
                fails.append(f"built Day {d}: {f} missing in {base}")
        qa_path = os.path.join(base, "REVISION_QA.md")
        if os.path.exists(qa_path):
            qa = open(qa_path, encoding="utf-8").read()
            missing_qa = [h for h in QA_SECTIONS if h not in qa]
            if missing_qa: fails.append(f"built Day {d}: REVISION_QA.md misses sections {missing_qa}")
            questions = len(re.findall(r"(?m)^\*\*\d+\. ", qa))
            if qa.count("<details>") != qa.count("</details>") or qa.count("<details>") != questions:
                fails.append(f"built Day {d}: REVISION_QA.md needs one closed answer block per question ({questions} questions, {qa.count('<details>')} opened, {qa.count('</details>')} closed)")
        ex = open(os.path.join(base, "EXERCISES.md"), encoding="utf-8").read() if os.path.exists(os.path.join(base, "EXERCISES.md")) else ""
        so = open(os.path.join(base, "SOLUTIONS.md"), encoding="utf-8").read() if os.path.exists(os.path.join(base, "SOLUTIONS.md")) else ""
        for e in exercises.get(d, []):
            if not re.search(rf"(?m)^## {e} - ", ex): fails.append(f"built Day {d}: exercise {e} promised but missing from EXERCISES.md")
            if not re.search(rf"(?m)^## {e} - ", so): fails.append(f"built Day {d}: exercise {e} promised but missing from SOLUTIONS.md")

    print(f"{os.path.basename(a.pack)}: Days {first}-{last} | {total} syllabus items, {len(covered)} rows in section E | "
          f"{len(rows)} inventory rows | built days: {[int(x) for x, _ in built] or 'none'} | promised exercises: {exercises}")
    for n in notes: print("  note:", n)
    for f in fails: print("  FAIL:", f)
    print("RESULT:", "PASS" if not fails else f"FAIL ({len(fails)})")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
