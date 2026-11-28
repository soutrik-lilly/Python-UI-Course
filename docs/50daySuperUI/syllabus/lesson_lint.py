#!/usr/bin/env python3
"""lesson_lint.py v3 - enforces the Teaching Charter v3 on a LESSON.md (Python 3 standard library only).

Usage:  python3 lesson_lint.py path/to/LESSON.md
Exit code 0 = all hard rules pass, 1 = at least one failed.
v3 checks the PRINCIPLES (a justified layer order, proof in layers, judgment content, assignments that cover the
interview surface), not a fixed heading template. Passing is necessary, not sufficient: it checks shape, not truth.
"""
import re, sys, math

TIER1 = ("developer.mozilla.org", "react.dev", "nodejs.org", "typescriptlang.org", "expressjs.com", "tailwindcss.com", "nextjs.org", "electronjs.org", "electron.build",
         "vite.dev", "vitejs.dev", "ai-sdk.dev", "web.dev", "docs.docker.com", "fastapi.tiangolo.com", "owasp.org", "w3.org", "whatwg.org", "ecma-international.org", "github.com",
         "reactrouter.com", "playwright.dev", "vitest.dev", "zod.dev", "kubernetes.io", "ui.shadcn.com", "radix-ui.com", "swr.vercel.app", "tanstack.com", "vuejs.org", "docs.python.org",
         "postgresql.org", "langchain.com", "langchain-ai.github.io", "datatracker.ietf.org", "rfc-editor.org")
PROOF = re.compile(r"^\*\*(Predict|Trace|Try|Break|Build|Decide|Run|Observe|Fix)\b", re.M)

def split_sections(text):
    marks = [(m.start(), len(m.group(1)), m.group(2).strip()) for m in re.finditer(r"^(#{2,3}) (.*)$", text, re.M)]
    out = []
    for i, (pos, lvl, title) in enumerate(marks):
        end = len(text)
        for pos2, lvl2, _ in marks[i + 1:]:
            if lvl2 <= lvl: end = pos2; break
        out.append(dict(level=lvl, title=title, body=text[pos:end]))
    return out

def prose_stats(text):
    in_fence, para, paras, prose, total = False, [], [], 0, 0
    def flush():
        if para: paras.append(" ".join(para)); para.clear()
    for ln in text.split("\n"):
        s = ln.strip()
        if s.startswith("```"): flush(); in_fence = not in_fence; continue
        if in_fence:
            if s: total += 1
            continue
        if not s: flush(); continue
        if s.startswith("#") or s.startswith("|") or re.match(r"^([-*]|\d+\.)\s", s) or s.startswith(">") or re.match(r"^(Q|A): ", s) or re.match(r"^\*\*[A-Z][^*]*\*\*", s):
            flush(); total += 1; continue
        prose += 1; total += 1; para.append(s)
    flush()
    return prose / total if total else 1.0, paras

def main(path):
    text = open(path, encoding="utf-8").read(); hard, soft = [], []
    secs = split_sections(text)
    # ---------- blueprint ----------
    bp = next((s for s in secs if s["level"] == 2 and s["title"].lower().startswith("blueprint")), None)
    n_map = 0
    if not bp: hard.append("missing '## Blueprint' section")
    else:
        b = bp["body"]
        a = re.search(r"\*\*Archetype:\*\*[^\n]*\bA(\d+)\b", b)
        if not a or not 1 <= int(a.group(1)) <= 12: hard.append("Blueprint needs '**Archetype:**' with an id A1..A12")
        s = re.search(r"\*\*Spine:\*\*([^\n]*)", b)
        if not s or not re.search(r"\bS(\d+)\b", s.group(1)) or any(not 1 <= int(x) <= 12 for x in re.findall(r"\bS(\d+)\b", s.group(1))): hard.append("Blueprint needs '**Spine:**' with ids S1..S12")
        if not re.search(r"\*\*Core insight:\*\*\s*\S.{14,}", b): hard.append("Blueprint needs a one-sentence '**Core insight:**'")
        if not re.search(r"\*\*Hook:\*\*\s*\S.{24,}", b): hard.append("Blueprint needs a real-scenario '**Hook:**'")
        m = re.search(r"\*\*Layer map:\*\*(.*)", b, re.S)
        n_map = len(re.findall(r"^\s*\d+\.\s", m.group(1), re.M)) if m else 0
        if n_map == 0: hard.append("Blueprint needs a '**Layer map:**' as a numbered list of the layer questions")
    # ---------- layers ----------
    layers = [s for s in secs if s["level"] == 3 and re.match(r"Layer \d+", s["title"])]
    if not any(s["level"] == 2 and s["title"].lower().startswith("layers") for s in secs): hard.append("missing '## Layers' section")
    n = len(layers)
    if not 3 <= n <= 6: hard.append(f"{n} layers (needs 3 to 6)")
    if bp and n_map and n_map != n: hard.append(f"layer map lists {n_map} layers but the lesson has {n}")
    apply_layers = 0
    for i, L in enumerate(layers, 1):
        b = L["body"]; name = L["title"][:50]
        if not re.search(r"^\*\*Payoff:\*\*\s*\S", b, re.M): hard.append(f"{name}: missing '**Payoff:**'")
        if i < n and not re.search(r"^\*\*Cracks:\*\*\s*\S", b, re.M): hard.append(f"{name}: missing '**Cracks:**' (what this layer cannot explain, which motivates the next)")
        if not ("```" in b or "|" in b or PROOF.search(b)): hard.append(f"{name}: no proof element (code, table, or a Predict/Trace/Try/Break/Build/Decide step)")
        if all(re.search(rf"^\*\*{k}", b, re.M) for k in ("Where it is used", "Pros and cons", "When NOT to use it")): apply_layers += 1
    if n and apply_layers < math.ceil(n / 2): hard.append(f"Apply content (Where it is used / Pros and cons / When NOT to use it) in {apply_layers} layers; needs at least {math.ceil(n/2)}")
    # ---------- assignments ----------
    asg = [s for s in secs if s["level"] == 3 and re.match(r"Assignment [EMH]\d+", s["title"])]
    if not any(s["level"] == 2 and s["title"].lower().startswith("assignments") for s in secs): hard.append("missing '## Assignments' section")
    ids = {}; covers = {}
    for A in asg:
        m = re.match(r"Assignment ([EMH])(\d+)", A["title"]); aid = m.group(1) + m.group(2); lvl = m.group(1); ids[aid] = lvl; b = A["body"]
        for field in ("Scenario", "Task", "Acceptance", "Hints", "Covers"):
            if not re.search(rf"^\*\*{field}:\*\*", b, re.M): hard.append(f"{aid}: missing '**{field}:**'")
        if len(re.findall(r"^\s*[123]\.\s", b.split("**Hints:**")[1].split("**")[0] if "**Hints:**" in b else "", re.M)) < 3 and "**Hints:**" in b: hard.append(f"{aid}: hints must be three numbered levels")
        fu = b.split("**Interviewer follow-ups:**")[1] if "**Interviewer follow-ups:**" in b else None
        if fu is None: hard.append(f"{aid}: missing '**Interviewer follow-ups:**'")
        elif len(re.findall(r"^\s*-\s", re.split(r"\n\*\*[A-Z]", fu)[0], re.M)) < 3: hard.append(f"{aid}: needs three or more interviewer follow-ups")
        if lvl in "MH" and not re.search(r"^\*\*Twist:\*\*\s*\S", b, re.M): hard.append(f"{aid}: M and H assignments need a '**Twist:**'")
        cv = re.search(r"^\*\*Covers:\*\*(.*)$", b, re.M); covers[aid] = re.findall(r"\ba\d+\b", cv.group(1)) if cv else []
    cnt = {k: sum(1 for v in ids.values() if v == k) for k in "EMH"}
    if cnt["E"] < 2 or cnt["M"] < 2 or cnt["H"] < 1: hard.append(f"assignment bank has E={cnt['E']} M={cnt['M']} H={cnt['H']} (needs at least 2, 2, 1)")
    # ---------- coverage map ----------
    cm = next((s for s in secs if s["level"] == 2 and s["title"].lower().startswith("coverage map")), None)
    atoms = {}
    if not cm: hard.append("missing '## Coverage map'")
    else:
        for row in re.findall(r"^\|\s*(a\d+)\s*\|(.*)\|\s*(core|working)\s*\|(.*)\|\s*$", cm["body"], re.M | re.I):
            atoms[row[0]] = dict(tier=row[2].lower(), by=re.findall(r"\b[EMH]\d+\b", row[3]))
        if not atoms: hard.append("coverage map has no atom rows ('| a1 | probe | core | E1, M1 |')")
        core = [a for a, v in atoms.items() if v["tier"] == "core"]; work = [a for a, v in atoms.items() if v["tier"] == "working"]
        for a in core:
            if not [x for x in atoms[a]["by"] if x in ids]: hard.append(f"core atom {a} is not covered by any assignment")
        if work:
            cov = sum(1 for a in work if [x for x in atoms[a]["by"] if x in ids]) / len(work)
            if cov < 0.8: hard.append(f"only {cov:.0%} of working atoms are covered (needs 80%)")
        for aid, cl in covers.items():
            for a in cl:
                if a not in atoms: hard.append(f"{aid} claims to cover unknown atom {a}")
                elif aid not in atoms[a]["by"]: soft.append(f"{aid} lists {a} but the coverage map does not list {aid} for it")
    # ---------- recap, sources, ledger ----------
    if len(re.findall(r"^Q: ", text, re.M)) < 5: hard.append("fewer than 5 recall flashcards ('Q: ' lines)")
    if not re.search(r"Pinned versions:.*\d+\.\d+", text): hard.append("no 'Pinned versions:' line with version numbers")
    if not re.findall(r"^\|.*\|\s*(V|S|O)\s*\|", text, re.M): hard.append("verification ledger has no rows with status V, S or O")
    t1 = {u for u in re.findall(r"https?://([^/\s)]+)", text) if any(u.endswith(d) for d in TIER1)}
    if len(t1) < 3: hard.append(f"only {len(t1)} distinct primary-source domains cited (min 3)")
    if re.search(r"\b(TODO|TBD|FIXME|lorem ipsum)\b", text, re.I): hard.append("contains TODO/TBD/FIXME/lorem")
    # ---------- shape: code and prose ----------
    blocks = re.findall(r"```(\S*)[^\n]*\n(.*?)```", text, re.S)
    if len(blocks) < 6: hard.append(f"only {len(blocks)} code blocks (min 6)")
    if any(not lang for lang, _ in blocks): hard.append("a code block has no language tag")
    run = [(l, b) for l, b in blocks if l in ("html", "js", "javascript", "ts", "typescript", "css", "python", "py", "bash", "sh", "tsx", "jsx")]
    if run and sum(1 for _, b in run if "file:" not in "\n".join(b.split("\n")[:2])) / len(run) > 0.2: hard.append("more than 20% of runnable blocks lack a 'file:' marker in their first two lines")
    ratio, paras = prose_stats(text)
    if ratio > 0.40: hard.append(f"too much prose: {ratio:.0%} of content lines (max 40%)")
    long_ = [p[:60] for p in paras if len(re.findall(r"[.!?](\s|$)", p)) > 4]
    if long_: hard.append(f"{len(long_)} paragraph(s) longer than 4 sentences, e.g. '{long_[0]}...'")
    print(f"{path}: layers {n} | assignments E{cnt['E']} M{cnt['M']} H{cnt['H']} | atoms {len(atoms)} | code blocks {len(blocks)} | prose {ratio:.0%}")
    for h in hard: print("  FAIL:", h)
    for s in soft: print("  note:", s)
    print("RESULT:", "PASS" if not hard else f"FAIL ({len(hard)} hard rule(s))")
    return 1 if hard else 0

if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit("usage: lesson_lint.py LESSON.md")
    sys.exit(main(sys.argv[1]))
