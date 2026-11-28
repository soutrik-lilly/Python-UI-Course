#!/usr/bin/env python3
"""syllabus_tool.py - validate, budget, schedule and render a bootcamp syllabus (syllabus.json). Python 3 standard library only.

  python3 syllabus_tool.py validate  syllabus.json            # structure, order, budget, design checks (exit 1 on any hard FAIL)
  python3 syllabus_tool.py budget    syllabus.json            # per-day load, totals, pace sensitivity
  python3 syllabus_tool.py schedule  syllabus.json            # the calendar the days will occupy
  python3 syllabus_tool.py render    syllabus.json OUTDIR [--per-file 10]

The tool checks SHAPE, ARITHMETIC and CONSISTENCY. It cannot judge whether an explanation is good or an order truly flows;
that is the human and red-team review described in references/validation-and-honesty.md.
"""
import argparse, datetime as dt, json, os, sys

ARCH = {"A1": "Journey and protocol", "A2": "Declarative markup and meaning", "A3": "Visual and spatial system", "A4": "Execution model and language mechanics",
        "A5": "Runtime and platform architecture", "A6": "Paradigm and library mental model", "A7": "Pipeline and composition", "A8": "Type and contract system",
        "A9": "Tooling, workflow and operations", "A10": "Craft and judgment", "A11": "Reliability, security and quality", "A12": "Integration and product assembly"}
SPINE = {"S1": "Journey trace", "S2": "Reinvent from pain", "S3": "Failure-driven", "S4": "Case file", "S5": "Predict, run, explain", "S6": "Constraint playground",
         "S7": "Compare and decide", "S8": "Open the black box", "S9": "Before and after critique", "S10": "Pipeline assembly", "S11": "Incident replay", "S12": "Teach-back"}
DEFAULTS = dict(tier_minutes={"C": 9, "D": 10, "W": 4, "A": 1}, lab_minutes={"weekday": 60, "weekend": 120}, test_minutes={"weekday": 10, "weekend": 15},
                weekday_hours=3, weekend_hours=5, pace_factor=1.3, days_off=[], hours_overrides={}, min_seed_chars=40, min_layers=4, max_layers=6,
                max_empty_layers=2, seed_minutes={"E": 10, "M": 20, "H": 40}, extra_archetypes={}, extra_spines={})


def load(path):
    d = json.load(open(path, encoding="utf-8"))
    m = dict(DEFAULTS)
    m.update(d.get("meta", {}))
    d["meta"] = m
    return d


def slots(meta, n):
    """n calendar slots in order, skipping days off; hours by weekday or weekend, with optional per-date overrides."""
    day = dt.date.fromisoformat(meta["start_date"])
    off = set(meta["days_off"])
    ov = meta["hours_overrides"]
    out = []
    while len(out) < n:
        iso = day.isoformat()
        if iso not in off:
            wk = day.weekday() >= 5
            kind = "weekend" if wk else "weekday"
            hrs = ov.get(iso, meta["weekend_hours"] if wk else meta["weekday_hours"])
            out.append(dict(date=day, weekend=wk, hours=hrs, lab=meta["lab_minutes"][kind], test=meta["test_minutes"][kind],
                            avail=int(hrs * 60 - meta["lab_minutes"][kind] - meta["test_minutes"][kind])))
        day += dt.timedelta(1)
    return out


def load_minutes(day, meta):
    tm = meta["tier_minutes"]
    return sum(tm[i["tier"]] for i in day["items"] if i.get("tier") in tm)


def validate(syl):
    meta, days, res = syl["meta"], syl["days"], []
    arch, spine = {**ARCH, **meta["extra_archetypes"]}, {**SPINE, **meta["extra_spines"]}

    def chk(name, ok, detail=""):
        res.append((name, bool(ok), detail))

    chk("S1 meta has a title and start_date, and the day list is not empty", bool(meta.get("title")) and bool(meta.get("start_date")) and len(days) > 0)
    ids = [d.get("id") for d in days]
    chk("S2 day ids are present and unique", all(ids) and len(set(ids)) == len(ids))
    miss = [(d.get("id"), f) for d in days for f in ("title", "why", "outcomes", "design", "items", "assignments", "probes", "lab", "deliverable", "tests", "pitfalls") if not d.get(f)]
    chk("S3 every day has all required fields", not miss, str(miss[:4]))
    chk("S4 every day has 3 or more outcomes, exactly 3 self-test questions and 2 or more pitfalls",
        all(len(d.get("outcomes", [])) >= 3 and len(d.get("tests", [])) == 3 and len(d.get("pitfalls", [])) >= 2 for d in days))
    bad = []
    for d in days:
        g = d.get("design", {})
        L = g.get("layers", [])
        if g.get("archetype") not in arch or not g.get("spines") or any(s not in spine for s in g.get("spines", [])) or len(g.get("hook", "")) < 25:
            bad.append((d.get("id"), "archetype, spine or hook"))
        if not meta["min_layers"] <= len(L) <= meta["max_layers"] or len(set(L)) != len(L):
            bad.append((d.get("id"), f"{len(L)} layers, or duplicate layer questions"))
    chk("D1 every day has a valid archetype and spine, a real hook, and a sensible set of distinct layers", not bad, str(bad[:4]))
    chk("D2 hooks are all different", len({d.get("design", {}).get("hook") for d in days}) == len(days))
    ibad, empty_over = [], []
    for d in days:
        L = len(d.get("design", {}).get("layers", []))
        items = d.get("items", [])
        if not items or any(i.get("tier") not in meta["tier_minutes"] or not i.get("text") for i in items):
            ibad.append((d.get("id"), "item tier or text"))
        elif any(not isinstance(i.get("layer"), int) or not 1 <= i["layer"] <= L for i in items):
            ibad.append((d.get("id"), "layer index out of range"))
        else:
            per = [sum(1 for i in items if i["layer"] == j) for j in range(1, L + 1)]
            if sum(1 for c in per if c == 0) > meta["max_empty_layers"]:
                empty_over.append((d.get("id"), per))
    chk("I1 every item has a tier and text and is placed in one of the day's layers", not ibad, str(ibad[:4]))
    chk(f"I2 no day leaves more than {meta['max_empty_layers']} layers without an item", not empty_over, str(empty_over[:3]))
    abad = []
    for d in days:
        a = d.get("assignments", {})
        E, M, H = a.get("E", []), a.get("M", []), a.get("H", "")
        if len(E) != 2 or len(M) != 2 or not H or any(len(s) < meta["min_seed_chars"] for s in E + M + [H]):
            abad.append(d.get("id"))
        if len(d.get("probes", [])) < 4:
            abad.append((d.get("id"), "probes"))
    chk(f"A1 every day has 2 easy, 2 medium and 1 hard scenario seed of at least {meta['min_seed_chars']} characters, and 4 or more interview probes", not abad, str(abad[:4]))
    pos = {d.get("id"): i for i, d in enumerate(days)}
    pbad = []
    for d in days:
        for n in d.get("needs", []):
            if n not in pos:
                pbad.append((d.get("id"), n, "unknown day"))
            elif pos[n] >= pos[d.get("id")]:
                pbad.append((d.get("id"), n, "comes later"))
    chk("O1 no day depends on a day that is missing or comes later", not pbad, str(pbad[:4]))
    try:
        sl = slots(meta, len(days))
        over, cp, model = [], [], 0
        for d, s in zip(days, sl):
            ld = load_minutes(d, meta)
            if ld > s["avail"]:
                over.append((d.get("id"), s["date"].isoformat(), ld, s["avail"]))
            model += ld + s["lab"] + s["test"]
            need = meta["seed_minutes"]["E"] + meta["seed_minutes"]["M"] + (meta["seed_minutes"]["H"] if s["weekend"] else 0)
            if need > s["lab"]:
                cp.append((d.get("id"), need, s["lab"]))
        chk("B1 every day's learning load fits its calendar slot", not over, str(over[:4]))
        chk("B2 the core assignment pick of every day fits its lab block", not cp, str(cp[:3]))
        avail = sum(s["hours"] for s in sl)
        mh = model / 60
        util = mh * meta["pace_factor"] / avail if avail else 9
        chk("B3 (advisory) the whole plan fits the available hours at the stated pace factor", util <= 1.0,
            f"{mh:.1f} model h x {meta['pace_factor']} = {mh * meta['pace_factor']:.0f} h of {avail:.0f} h ({util:.0%})")
    except Exception as e:  # noqa
        chk("B0 the calendar could be computed", False, repr(e))
    return res


def budget(syl):
    meta, days = syl["meta"], syl["days"]
    sl = slots(meta, len(days))
    lines = [f"{'#':>3} {'id':<12} {'date':<11} {'h':>3} {'learn':>5}/{'avail':<5} {'slack':>5}  title"]
    model = avail = 0
    for i, (d, s) in enumerate(zip(days, sl), 1):
        ld = load_minutes(d, meta)
        model += ld + s["lab"] + s["test"]
        avail += s["hours"]
        lines.append(f"{i:>3} {d['id']:<12} {s['date'].isoformat():<11} {s['hours']:>3} {ld:>5}/{s['avail']:<5} {s['avail'] - ld:>5}  {d['title'][:48]}")
    mh = model / 60
    lines += [f"\ntotal available {avail:.0f} h | model effort {mh:.1f} h", "pace vs model | hours needed | share of available | result"]
    for p in (1.0, 1.1, 1.2, 1.3, 1.5):
        need = mh * p
        lines.append(f"{p:>4.1f}x         | {need:>7.0f} h   | {need / avail:>8.0%}           | {'fits' if need <= avail else 'OVER by %.0f h' % (need - avail)}")
    return "\n".join(lines)


def render(syl, out, per_file):
    meta, days = syl["meta"], syl["days"]
    sl = slots(meta, len(days))
    arch, spine = {**ARCH, **meta["extra_archetypes"]}, {**SPINE, **meta["extra_spines"]}
    os.makedirs(os.path.join(out, "days"), exist_ok=True)

    def design_block(d, s):
        g, a = d["design"], d["assignments"]
        core = "E1 + M1 + H1 (planned 70 min)" if s["weekend"] else "E1 + M1 (planned 30 min)"
        L = ["**How this day is taught**",
             f"**Archetype:** {g['archetype']} {arch[g['archetype']]} | **Spine:** " + " + ".join(f"{x} {spine[x]}" for x in g["spines"]),
             f"**Hook:** {g['hook']}", "", "**Layers (outer shell to core; each answers one question and its cracks lead to the next):**"]
        L += [f"{k}. {q}" for k, q in enumerate(g["layers"], 1)]
        L += ["", "**Assignment bank** (scenario seeds; each is written in full when the lesson is written):", f"- E1: {a['E'][0]}", f"- E2: {a['E'][1]}",
              f"- M1: {a['M'][0]}", f"- M2: {a['M'][1]}", f"- H1: {a['H']}", f"**Core pick for the lab block:** {core}. The rest is your interview bank.",
              "**Interview surface (what an interviewer can probe):** " + "; ".join(d["probes"]) + "."]
        return "\n".join(L)

    def page(i, d, s):
        ld = load_minutes(d, meta)
        order = sorted(range(len(d["items"])), key=lambda k: (d["items"][k]["layer"], k))
        n = len(d["design"]["layers"])
        per = [sum(1 for it in d["items"] if it["layer"] == j) for j in range(1, n + 1)]
        empty = [f"L{j}" for j, c in enumerate(per, 1) if c == 0]
        L = [f"## Day {i} - {d['title']}",
             f"**{s['date']:%a %d %b %Y}{' (weekend)' if s['weekend'] else ''} | {s['hours']} h | Phase: {d.get('phase', '-')} | Project: {d.get('project', '-')}**", "",
             f"**Time plan:** Learn {ld} min of {s['avail']} | Lab {s['lab']} min | Self-test and retrieval {s['test']} min | Slack {s['avail'] - ld} min",
             f"**Why today:** {d['why']}", "**Needs first:** " + (", ".join(d.get("needs", [])) or "none"), "", "**You will be able to:**"]
        L += [f"- {o}" for o in d["outcomes"]]
        L += ["", design_block(d, s), "", "**Coverage checklist, in teaching order** (each row carries the layer that teaches it; C = master it, D = decision card, W = working knowledge, A = aware it exists)",
              "", "| # | Tier | Topic |", "|---|---|---|"]
        for k, idx in enumerate(order, 1):
            it = d["items"][idx]
            L.append(f"| {i}.{k} | {it['tier']} | [L{it['layer']}] {it['text']} |")
        L += ["", "**Items per layer:** " + ", ".join(f"L{j} {c}" for j, c in enumerate(per, 1)) + (f" ({', '.join(empty)}: taught through the lab and assignments)" if empty else ""),
              "", f"**Lab:** {d['lab']}", f"**Deliverable / done-when:** {d['deliverable']}", "", "**Self-test (closed book):**"]
        L += [f"{k}. {q}" for k, q in enumerate(d["tests"], 1)]
        L += ["", "**Classic mistakes:**"] + [f"- {p}" for p in d["pitfalls"]] + ["", "---", ""]
        return "\n".join(L)

    pages = [page(i, d, s) for i, (d, s) in enumerate(zip(days, sl), 1)]
    files = []
    for a in range(0, len(pages), per_file):
        name = f"DAYS_{a + 1:02d}-{min(a + per_file, len(pages)):02d}.md"
        files.append(name)
        open(os.path.join(out, "days", name), "w", encoding="utf-8").write(f"# {meta['title']}: Days {a + 1}-{min(a + per_file, len(pages))}\n\nRead README.md first.\n\n---\n\n" + "\n".join(pages[a:a + per_file]))
    open(os.path.join(out, "DESIGN_MAP.md"), "w", encoding="utf-8").write(
        f"# Design map: {meta['title']}\n\n" + "\n".join(f"## Day {i} - {d['title']}\n*{s['date']:%a %d %b}, {s['hours']} h*\n\n{design_block(d, s)}\n\n---\n" for i, (d, s) in enumerate(zip(days, sl), 1)))
    cnt = lambda d, t: sum(1 for it in d["items"] if it["tier"] == t)
    idx = "\n".join(f"| {i} | {s['date']:%a %d %b} | {s['hours']} h | {d['title']} | {d.get('project', '-')} | {cnt(d, 'C')} / {cnt(d, 'D')} / {cnt(d, 'W')} / {cnt(d, 'A')} |" for i, (d, s) in enumerate(zip(days, sl), 1))
    open(os.path.join(out, "README.md"), "w", encoding="utf-8").write(
        f"# {meta['title']}\n\nFiles: {', '.join('days/' + f for f in files)}, DESIGN_MAP.md\n\n## Budget\n```\n{budget(syl)}\n```\n\n## Day index\n"
        f"| Day | Date | Hours | Topic | Project | Core / Decision / Working / Aware |\n|---|---|---|---|---|---|\n{idx}\n")
    return files


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["validate", "budget", "schedule", "render"])
    ap.add_argument("syllabus")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--per-file", type=int, default=10)
    a = ap.parse_args()
    syl = load(a.syllabus)
    if a.cmd == "validate":
        res = validate(syl)
        for n, ok, d in res:
            show = d and (not ok or n.startswith("B3"))
            print(("PASS " if ok else ("WARN " if n.startswith("B3") else "FAIL ")) + n + (f"   [{d}]" if show else ""))
        hard = [r for r in res if not r[1] and not r[0].startswith("B3")]
        print(f"\n{sum(1 for r in res if r[1])}/{len(res)} checks pass; {len(hard)} hard failure(s)")
        return 1 if hard else 0
    if a.cmd == "budget":
        print(budget(syl))
        return 0
    if a.cmd == "schedule":
        for i, s in enumerate(slots(syl["meta"], len(syl["days"])), 1):
            print(f"day {i:>3}  {s['date']:%a %d %b %Y}  {s['hours']} h")
        return 0
    if not a.out:
        sys.exit("render needs an output directory")
    print("rendered:", render(syl, a.out, a.per_file))
    return 0


if __name__ == "__main__":
    sys.exit(main())
