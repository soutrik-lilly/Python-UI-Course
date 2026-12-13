#!/usr/bin/env python3
"""lesson_lint.py v6 - checks a learner-facing LESSON.md against the READER RULES in TEACHING_CHARTER.md section 0A.
Python 3 standard library only.
Usage:  python3 lesson_lint.py LESSON.md                      (every rule)
        python3 lesson_lint.py --format-only FILE.md [FILE.md ...]   (rule R10 only, for any markdown file)
Exit code 0 = every rule passes, 1 = at least one failed.

What it checks (each one is a problem the Day 1 review found, measured):
  R1  no internal design words in the lesson (archetype, spine, hook, blueprint, cracks, payoff ...)
  R2  every acronym / technical term is EXPANDED where it first appears, and is listed in the Glossary
  R3  every numbered concept section (## 1.2 ...) has a real-life example ('**In real life:**')
  R4  one story runs through the day: '**Characters:**' line; every Part opens with '**Where we are:**',
      closes with '**What we know now:**' and (except the last) '**Next question:**'; the last Part has '**The whole story:**';
      a character is named at least twice in every Part
  R5  every Part has at least one diagram
  R6  nothing to install; every .py file the lesson names is printed in full in the lesson
  R7  plain, short sentences (average at most 22 words) and paragraphs of at most 4 sentences
  R9  every numbered concept section has the parts of Charter template A1: a hands-on step ('**Try it', or '**Step 1' for a guided build),
      '**Watch out:**', '**Where it is used:**', '**Interview angle:**', and at least one code example or diagram
      (added after the Day 2 review found sections with one snippet and no hands-on step)
  R10 code is always in a fenced block with a language tag (```css, ```html, ```bash, ```text for diagrams ...):
      no fence without a language, and no copy-pastable code written inline in a sentence (a CSS rule, two or more
      declarations, an HTML element with attributes, a shell command). Single names such as `gap` or `style.css` are fine.
      (added 11 Dec 2026, Charter R15)
It cannot judge whether an explanation is clear or an example is good. That is the author's re-read and the learner's feedback.
"""
import re, sys

JARGON = ["archetype", "spine", "blueprint", "core insight", "layer map", "cracks", "payoff", "interview surface", "coverage map", "python bridge",
          "journey trace", "failure-driven", "evidence label", "i ran it", "(v)", "(s)", "(o)", "hook:", "the hook"]
ALLOW_CAPS = {"GET", "POST", "HEAD", "DELETE", "PUT", "PATCH", "OPTIONS", "OK", "NOT"}     # HTTP method words and plain words in capitals
TOKEN = re.compile(r"\b(?:[A-Z]{2,}[A-Za-z0-9]*|IPv[46]|ETag|DevTools|JSON)\b")


CODE_INLINE = re.compile(r"`([^`\n]+)`")
def looks_like_code(s):
    s = s.strip()
    return bool(re.search(r"\{[^}]*:[^}]*\}", s)                                    # a CSS rule
                or (re.match(r"<[a-zA-Z][^>]*=", s))                                # an HTML element with attributes
                or re.search(r"^[a-z-]+\s*:\s*[^;]+;\s*[a-z-]+\s*:", s)           # two or more declarations
                or re.match(r"(python3?|npm|npx|git|cd|curl|pip3?|node|open|uv|docker)\s", s))   # a shell command

def code_format_fails(text):
    fails = []
    fences = re.findall(r"(?m)^\s*```(.*)$", text)
    untagged = [i // 2 + 1 for i, lang in enumerate(fences) if i % 2 == 0 and not lang.strip()]
    if len(fences) % 2: fails.append("R10 a code fence is opened and never closed")
    if untagged: fails.append(f"R10 {len(untagged)} code block(s) without a language tag (block numbers {untagged[:10]}); write ```css, ```html, ```bash, ```text ...")
    prose = re.sub(r"(?ms)^\s*```.*?^\s*```", "", text)
    inline = [s for s in CODE_INLINE.findall(prose) if looks_like_code(s)]
    if inline: fails.append(f"R10 {len(inline)} piece(s) of code written inline in a sentence; put each in a fenced block: {inline[:5]}")
    return fails


def strip_code(t):
    return re.sub(r"```.*?```", "", t, flags=re.S)


def main(path):
    L = open(path, encoding="utf-8").read()
    prose = strip_code(L)
    prose_nolinks = re.sub(r"https?://\S+", "", prose)
    prose_nolinks = re.sub(r"`[^`\n]+`", "", prose_nolinks)                       # inline commands and code are literal, not terms
    prose_nolinks = re.sub(r"\b[\w\-]+\.(?:md|py|json|html)\b", "", prose_nolinks)   # file names
    prose_nolinks = re.sub(r"\bSC-\w+", "", prose_nolinks)                         # ballot ids
    fails, notes = [], []

    # ---------------- R1
    low = L.lower()
    bad = sorted({w for w in JARGON if w in low})
    if bad: fails.append(f"R1 internal design words appear in the lesson: {bad}")

    # ---------------- R2 terms expanded at first use, and in the glossary
    gl = re.search(r"^# Glossary\s*\n(.*)", L, re.S | re.M)
    glossary = gl.group(1) if gl else ""
    if not gl: fails.append("R2 there is no '# Glossary' section at the end")
    body = prose_nolinks.split("# Glossary")[0]
    seen, unexpanded, missing_gloss = {}, [], []
    for m in TOKEN.finditer(body):
        t = m.group(0)
        if t.endswith("s") and t[:-1].isupper() and len(t) > 3: t = t[:-1]          # APIs -> API
        if t in ALLOW_CAPS or t in seen: continue
        seen[t] = m.start()
    for t, pos in seen.items():
        ctx = body[max(0, pos - 170): pos + 230]
        a = re.search(rf"\b{re.escape(t)}s?\b\**\s*\(\**[A-Za-z][^)]{{5,}}\)", ctx)
        b = re.search(rf"[A-Za-z][^()\n]{{5,}}\(\**{re.escape(t)}s?\**\)", ctx)
        if not (a or b): unexpanded.append(t)
        if f"**{t}**" not in glossary: missing_gloss.append(t)
    if unexpanded: fails.append(f"R2 {len(unexpanded)} term(s) not expanded where they first appear (write 'DNS (Domain Name System)' or 'Domain Name System (DNS)'): {unexpanded}")
    if missing_gloss: fails.append(f"R2 {len(missing_gloss)} term(s) missing from the Glossary (as '**TERM**'): {missing_gloss}")

    # ---------------- R3 real-life example in every numbered concept section
    secs = re.split(r"^(## \d+\.\d+ .*)$", L, flags=re.M)
    no_ex = []
    for i in range(1, len(secs), 2):
        if "**In real life:**" not in secs[i + 1]: no_ex.append(secs[i][:50])
    if not any(re.match(r"## \d+\.\d+ ", s) for s in secs[1::2]): fails.append("R3 no numbered concept sections (## 1.1 ...) found")
    if no_ex: fails.append(f"R3 {len(no_ex)} concept section(s) without '**In real life:**': {no_ex}")

    # ---------------- R9 template parts in every numbered concept section
    incomplete = []
    for i in range(1, len(secs), 2):
        body = secs[i + 1].split("\n---")[0]
        miss = []
        if "**Try it" not in body and not re.search(r"\*\*Step 1", body): miss.append("hands-on step")
        if "**Watch out:**" not in body: miss.append("Watch out")
        if "**Where it is used:**" not in body and "is used in real life" not in body: miss.append("Where it is used")
        if "**Interview angle:**" not in body: miss.append("Interview angle")
        if body.count("```") < 2: miss.append("code example or diagram")
        if miss: incomplete.append(f"{secs[i][3:40]}: {', '.join(miss)}")
    if incomplete: fails.append(f"R9 {len(incomplete)} concept section(s) missing template parts: {incomplete}")

    # ---------------- R4 story
    ch = re.search(r"^\*\*Characters:\*\*\s*(.+)$", L, re.M)
    names = re.findall(r"[A-Z][a-z]{2,}", ch.group(1)) if ch else []
    if not ch: fails.append("R4 no '**Characters:**' line near the top (name the people in the story)")
    parts = re.split(r"^# (Part \d+.*)$", L, flags=re.M)
    heads, bodies = parts[1::2], parts[2::2]
    if len(heads) < 2: fails.append("R4 fewer than two '# Part N' sections")
    for i, (h, b) in enumerate(zip(heads, bodies)):
        last = i == len(heads) - 1; b_clean = b.split("# Glossary")[0]
        if "**Where we are:**" not in b_clean[:900]: fails.append(f"R4 {h[:30]}: does not open with '**Where we are:**'")
        if "**What we know now:**" not in b_clean: fails.append(f"R4 {h[:30]}: no '**What we know now:**'")
        if not last and "**Next question:**" not in b_clean: fails.append(f"R4 {h[:30]}: no '**Next question:**' leading into the next part")
        if last and "**The whole story:**" not in b_clean: fails.append(f"R4 {h[:30]}: the last part needs '**The whole story:**'")
        if names and sum(len(re.findall(rf"\b{n}\b", b_clean)) for n in names) < 2: fails.append(f"R4 {h[:30]}: the story characters {names} are named fewer than twice")
        # ---------------- R5 diagram per part
        diagrams = [d for d in re.findall(r"```(?:text)?\n(.*?)```", b_clean, re.S) if re.search(r"-->|==>|\|--|\+--|<--|\+-{2,}|\|\s*$", d, re.M)]
        if not diagrams: fails.append(f"R5 {h[:30]}: no diagram")

    # ---------------- R10 code formatting
    fails += code_format_fails(L)

    # ---------------- R6
    if re.search(r"\b(pip|pip3|npm|brew|apt|apt-get)\s+install\b", L): fails.append("R6 the lesson tells the learner to install something")
    named = set(re.findall(r"\b([A-Za-z0-9_\-]+\.py)\b", prose))
    code_text = " ".join(re.findall(r"```[a-z]*\n(.*?)```", L, re.S))
    not_inline = [n for n in named if f"# {n}" not in code_text and f"cat > {n}" not in code_text]
    if not_inline: fails.append(f"R6 the lesson names files it does not print in full: {not_inline}")

    # ---------------- R7
    plain = re.sub(r"^\s*[|>].*$", "", prose, flags=re.M)
    plain = re.sub(r"[`*#]", "", plain)
    sents = [s for s in re.split(r"(?<=[.!?])\s+", plain) if len(s.split()) > 2]
    avg = sum(len(s.split()) for s in sents) / max(1, len(sents))
    if avg > 22: fails.append(f"R7 sentences are too long on average ({avg:.1f} words; limit 22)")
    long_paras = [p[:50] for p in re.split(r"\n\s*\n", plain) if len(re.findall(r"[.!?](\s|$)", p)) > 4 and not p.strip().startswith(("-", "1."))]
    if long_paras: notes.append(f"R7 note: {len(long_paras)} paragraph(s) over 4 sentences, e.g. '{long_paras[0]}...'")

    print(f"{path}: {len(L.split())} words | terms used {len(seen)} (unexpanded {len(unexpanded)}) | concept sections {len(secs)//2} (without example {len(no_ex)}) | parts {len(heads)} | avg sentence {avg:.1f} words")
    for f in fails: print("  FAIL:", f[:400])
    for n in notes: print("  note:", n)
    print("RESULT:", "PASS" if not fails else f"FAIL ({len(fails)} rule(s))")
    return 1 if fails else 0


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--format-only":
        bad = 0
        for f in sys.argv[2:]:
            fs = code_format_fails(open(f, encoding="utf-8").read())
            print(f"{f}: " + ("PASS" if not fs else "FAIL")); [print("  FAIL:", x) for x in fs]; bad += bool(fs)
        sys.exit(1 if bad else 0)
    if len(sys.argv) != 2: sys.exit("usage: lesson_lint.py LESSON.md   or   lesson_lint.py --format-only FILE.md [FILE.md ...]")
    sys.exit(main(sys.argv[1]))
