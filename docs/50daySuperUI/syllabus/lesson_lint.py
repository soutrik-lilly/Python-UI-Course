#!/usr/bin/env python3
"""lesson_lint.py - enforces the Teaching Charter on a LESSON.md (Python 3 standard library only).

Usage:  python3 lesson_lint.py path/to/LESSON.md
Exit code 0 = all hard rules pass, 1 = at least one hard rule failed.
Passing the linter is necessary, not sufficient: it checks shape, not truth.
"""
import re, sys

REQUIRED = [  # (heading regex, label) - must appear in this order
    (r"^## 0\. Before you start", "0. Before you start"),
    (r"^## 1\. What you will ship today", "1. What you will ship today"),
    (r"^## 2\. Concepts", "2. Concepts"),
    (r"^## 3\. Guided build", "3. Guided build"),
    (r"^## 4\. Break it on purpose", "4. Break it on purpose"),
    (r"^## 5\. How a senior thinks", "5. How a senior thinks"),
    (r"^## 6\. Exercises", "6. Exercises"),
    (r"^## 7\. Mini-project", "7. Mini-project"),
    (r"^## 8\. Recap card", "8. Recap card"),
    (r"^## 9\. Where the world uses this", "9. Where the world uses this"),
    (r"^## 10\. Sources and verification ledger", "10. Sources and verification ledger"),
]
TIER1 = ("developer.mozilla.org", "react.dev", "nodejs.org", "typescriptlang.org", "expressjs.com", "tailwindcss.com",
         "nextjs.org", "electronjs.org", "electron.build", "vite.dev", "vitejs.dev", "ai-sdk.dev", "web.dev", "docs.docker.com",
         "fastapi.tiangolo.com", "owasp.org", "w3.org", "whatwg.org", "ecma-international.org", "github.com", "reactrouter.com",
         "playwright.dev", "vitest.dev", "zod.dev", "kubernetes.io", "ui.shadcn.com", "radix-ui.com", "swr.vercel.app",
         "tanstack.com", "orm.drizzle.team", "postgresql.org", "langchain.com", "langchain-ai.github.io", "docs.python.org")

def analyse(text):
    lines = text.split("\n")
    in_fence, blocks, cur, prose_paras, para = False, [], None, [], []
    stats = dict(code=0, table=0, listy=0, prose=0, head=0)
    def flush():
        if para: prose_paras.append(" ".join(para)); para.clear()
    for ln in lines:
        s = ln.strip()
        if s.startswith("```"):
            flush()
            if not in_fence: in_fence, cur = True, dict(info=s[3:].strip(), body=[])
            else: in_fence = False; blocks.append(cur); cur = None
            continue
        if in_fence:
            cur["body"].append(ln)
            if s: stats["code"] += 1
            continue
        if not s: flush(); continue
        if s.startswith("#"): flush(); stats["head"] += 1
        elif s.startswith("|"): flush(); stats["table"] += 1
        elif re.match(r"^([-*]|\d+\.)\s", s) or s.startswith(">") or re.match(r"^(Q|A): ", s) or re.match(r"^\*\*[A-Z][^*]*\*\*", s):
            flush(); stats["listy"] += 1   # structured one-liners (flashcards, labelled beats) are not prose paragraphs
        else: stats["prose"] += 1; para.append(s)
    flush()
    return blocks, prose_paras, stats

def main(path):
    text = open(path, encoding="utf-8").read()
    blocks, paras, st = analyse(text)
    hard, soft = [], []
    # 1. required sections in order
    pos = -1
    for rx, label in REQUIRED:
        m = re.search(rx, text, re.M)
        if not m: hard.append(f"missing section: '{label}'")
        elif m.start() < pos: hard.append(f"section out of order: '{label}'")
        else: pos = m.start()
    # 2. less prose, more code/examples
    body_lines = st["code"] + st["table"] + st["listy"] + st["prose"]
    ratio = st["prose"] / body_lines if body_lines else 1
    if ratio > 0.40: hard.append(f"too much prose: {ratio:.0%} of content lines (max 40%)")
    # 3. paragraph length
    long_ = [p[:60] for p in paras if len(re.findall(r"[.!?](\s|$)", p)) > 4]
    if long_: hard.append(f"{len(long_)} paragraph(s) longer than 4 sentences, e.g. '{long_[0]}...'")
    # 4. code blocks: count, language tag, file marker
    if len(blocks) < 6: hard.append(f"only {len(blocks)} code blocks (min 6)")
    untagged = [b for b in blocks if not b["info"]]
    if untagged: hard.append(f"{len(untagged)} code block(s) have no language tag")
    runnable = [b for b in blocks if b["info"].split(" ")[0] in ("html", "js", "javascript", "ts", "typescript", "css", "python", "py", "bash", "sh", "tsx", "jsx")]
    nofile = [b for b in runnable if not any("file:" in l for l in b["body"][:2])]
    if runnable and len(nofile) / len(runnable) > 0.2: hard.append(f"{len(nofile)}/{len(runnable)} runnable blocks lack a 'file:' marker in their first two lines")
    # 5. pedagogy components
    n_concepts = len(re.findall(r"^### Concept \d+", text, re.M))
    if n_concepts < 2: hard.append(f"only {n_concepts} '### Concept N' sections (min 2)")
    for beat in ("Show", "Predict", "Explain", "Apply", "Break", "Build", "Recall"):
        c = len(re.findall(rf"^\*\*{beat}\b", text, re.M))
        if c < max(n_concepts, 1): hard.append(f"beat '{beat}' appears {c}x, needs one per concept ({n_concepts})")
    if len(re.findall(r"^\*\*Python bridge\b", text, re.M)) < max(n_concepts, 1): hard.append("each concept needs a '**Python bridge**' box")
    for label, msg in (("Where it is used", "'**Where it is used:**' (real examples)"), ("Pros and cons", "'**Pros and cons:**'"), ("When NOT to use it", "'**When NOT to use it:**'")):
        c = len(re.findall(rf"^\*\*{label}\b", text, re.M))
        if c < max(n_concepts, 1): hard.append(f"the Apply card needs {msg} once per concept ({c}/{max(n_concepts, 1)})")
    n_ex = len(re.findall(r"^### Exercise \d+ \[(Predict|Fix|Modify|Build|Explain)\]", text, re.M))
    if n_ex < 8: hard.append(f"{n_ex} tagged exercises (min 8, tags: Predict/Fix/Modify/Build/Explain)")
    if len(re.findall(r"^Q: ", text, re.M)) < 5: hard.append("fewer than 5 recall flashcards ('Q: ' lines)")
    if len(re.findall(r"^\*\*Read this error\b", text, re.M)) < 1: hard.append("no '**Read this error**' debugging item")
    # 6. honesty: ledger + sources + pins
    ledger = re.findall(r"^\|.*\|\s*(V|S|O)\s*\|", text, re.M)
    if not ledger: hard.append("verification ledger has no rows with status V, S or O")
    if not re.search(r"Pinned versions:.*\d+\.\d+", text): hard.append("no 'Pinned versions:' line with version numbers")
    urls = re.findall(r"https?://([^/\s)]+)", text)
    t1 = {u for u in urls if any(u.endswith(d) for d in TIER1)}
    if len(t1) < 3: hard.append(f"only {len(t1)} distinct primary-source domains cited (min 3)")
    if re.search(r"\b(TODO|TBD|FIXME|lorem ipsum)\b", text, re.I): hard.append("contains TODO/TBD/FIXME/lorem")
    if any(re.search(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", "\n".join(b["body"])) for b in blocks): hard.append("emoji inside a code block")
    # soft advisories
    if st["code"] / max(body_lines, 1) < 0.30: soft.append("code lines are under 30% of content; consider more examples")
    if not re.search(r"^## 10\..*\n(.|\n)*Evidence key", text, re.M): soft.append("ledger lacks an 'Evidence key' legend")

    print(f"{path}: {len(blocks)} code blocks | prose {ratio:.0%} | concepts {n_concepts} | exercises {n_ex} | ledger rows {len(ledger)}")
    for h in hard: print("  FAIL:", h)
    for s in soft: print("  note:", s)
    print("RESULT:", "PASS" if not hard else f"FAIL ({len(hard)} hard rule(s))")
    return 1 if hard else 0

if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit("usage: lesson_lint.py LESSON.md")
    sys.exit(main(sys.argv[1]))
