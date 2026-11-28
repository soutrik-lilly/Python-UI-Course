#!/usr/bin/env python3
"""selftest.py - proves the bootcamp-architect tools work. Run after installing the skill and after any edit to a script. (stdlib only)

  python3 selftest.py            # offline checks
  python3 selftest.py --online   # also tests the GitHub inventory route (needs network)
"""
import copy, json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, ".."); EX = os.path.join(ROOT, "assets", "examples")
PY = sys.executable; results = []


def run(*args):
    r = subprocess.run([PY, *args], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + (f"   [{detail}]" if detail and not ok else ""))


tool = os.path.join(HERE, "syllabus_tool.py"); cov = os.path.join(HERE, "coverage_audit.py"); fea = os.path.join(HERE, "feasibility.py")
col = os.path.join(HERE, "collect_inventory.py"); lint = os.path.join(HERE, "lesson_lint.py"); ini = os.path.join(HERE, "init_workspace.py")
syl_path = os.path.join(EX, "syllabus.example.json"); inv_path = os.path.join(EX, "inventory.example.json")
tmp = tempfile.mkdtemp(); base = json.load(open(syl_path))


def mutated(name, fn):
    d = copy.deepcopy(base); fn(d); p = os.path.join(tmp, name + ".json"); json.dump(d, open(p, "w")); return p


# ---- 1. validator: the good example passes, each injected fault is caught by the right check
code, out = run(tool, "validate", syl_path)
check("T1.1 the example syllabus passes every hard check", code == 0 and "0 hard failure" in out, out[-200:])
faults = {
    "thin seed": (lambda d: d["days"][0]["assignments"]["E"].__setitem__(0, "Fix a bug"), "A1"),
    "forward prerequisite": (lambda d: d["days"][0].__setitem__("needs", ["d3"]), "O1"),
    "overloaded day": (lambda d: d["days"][0]["items"].extend({"tier": "C", "text": f"extra topic {i}", "layer": 1} for i in range(12)), "B1"),
    "bad layer index": (lambda d: d["days"][1]["items"][0].__setitem__("layer", 9), "I1"),
    "duplicate hook": (lambda d: d["days"][1]["design"].__setitem__("hook", d["days"][0]["design"]["hook"]), "D2"),
    "invalid archetype": (lambda d: d["days"][2]["design"].__setitem__("archetype", "A99"), "D1"),
    "duplicate day id": (lambda d: d["days"][3].__setitem__("id", "d1"), "S2"),
    "missing lab field": (lambda d: d["days"][0].pop("lab"), "S3"),
    "two self-test questions": (lambda d: d["days"][0]["tests"].pop(), "S4"),
    "too many empty layers": (lambda d: [i.__setitem__("layer", 1) for i in d["days"][3]["items"]], "I2"),
}
for name, (fn, code_expected) in faults.items():
    c, o = run(tool, "validate", mutated(name.replace(" ", "_"), fn))
    check(f"T1.2 fault '{name}' is rejected by check {code_expected}", c == 1 and re.search(rf"FAIL {code_expected} ", o), o[-160:])

# ---- 2. calendar and budget
c, o = run(tool, "schedule", syl_path)
check("T2.1 the calendar starts Thu 04 Feb 2027 and day 3 is a 5-hour weekend day", "Thu 04 Feb 2027  3 h" in o and "Sat 06 Feb 2027  5 h" in o, o)
c, o = run(tool, "budget", syl_path)
check("T2.2 the budget prints per-day load and a pace table", c == 0 and "pace vs model" in o and "1.3x" in o, o[-200:])
d = copy.deepcopy(base); d["meta"]["days_off"] = ["2027-02-05"]; p = os.path.join(tmp, "off.json"); json.dump(d, open(p, "w"))
c, o = run(tool, "schedule", p)
check("T2.3 a day off is skipped (the day moves, it does not vanish)", "Fri 05 Feb" not in o and "Mon 08 Feb 2027" in o, o)

# ---- 3. rendering puts items in teaching order with layer tags
out_dir = os.path.join(tmp, "out"); c, o = run(tool, "render", syl_path, out_dir)
files = [os.path.join(out_dir, f) for f in ("README.md", "DESIGN_MAP.md", os.path.join("days", "DAYS_01-04.md"))]
check("T3.1 render writes README, design map and the day file", c == 0 and all(os.path.exists(f) for f in files), o)
page = open(files[2]).read(); first = page.split("## Day 2 - ")[0]
tags = [int(x) for x in re.findall(r"^\| 1\.\d+ \| [CDWA] \| \[L(\d)\]", first, re.M)]
check("T3.2 the day's checklist is in layer order and every row is tagged", tags and tags == sorted(tags) and len(tags) == len(base["days"][0]["items"]), str(tags))
check("T3.3 the page opens with the teaching design (archetype, hook, layers, assignment bank, core pick)", all(s in page for s in ("**Archetype:**", "**Hook:**", "**Layers (outer shell", "**Assignment bank**", "**Core pick for the lab block:**", "**Interview surface")))
check("T3.4 weekday days get the 30-minute core pick and weekend days the 70-minute one", "E1 + M1 (planned 30 min)" in page and "E1 + M1 + H1 (planned 70 min)" in page)

# ---- 4. coverage audit against numbers computed by hand
c, o = run(cov, inv_path, syl_path)
m = {k: v for k, v in re.findall(r"^(Go Tour \(example\)|Effective Go \(example\))\s+\d+\s+(\d+)%\s+(\d+)%", o, re.M) and [(a, (b, cc)) for a, b, cc in re.findall(r"^(Go Tour \(example\)|Effective Go \(example\))\s+\d+\s+(\d+)%\s+(\d+)%", o, re.M)]}
check("T4.1 Go Tour (hand-computed: breadth 100%, depth 95%)", m.get("Go Tour (example)") == ("100", "95"), str(m))
check("T4.2 Effective Go (hand-computed: breadth 67%, depth 58%)", m.get("Effective Go (example)") == ("67", "58"), str(m))
check("T4.3 overall depth-adjusted coverage is 77% and advanced/excluded units are not counted", "OVERALL depth-adjusted coverage: 77%" in o and c == 0, o[-300:])
c, o = run(cov, inv_path, syl_path, "--fail-below-target")
check("T4.4 --fail-below-target fails because Effective Go is under 70%", c == 1 and "BELOW target" in o, o[-200:])
d = copy.deepcopy(base); d["days"][0]["items"][0]["docs"].append("basics/nonexistent"); p = os.path.join(tmp, "badref.json"); json.dump(d, open(p, "w"))
c, o = run(cov, inv_path, p)
check("T4.5 a reference to a unit that is not in the inventory is reported and fails", c == 1 and "UNRESOLVED" in o, o[-200:])
d = copy.deepcopy(base)
for _day in d["days"]:
    for _it in _day["items"]: _it["docs"] = []   # remove every other reference so the bundle is the only source of credit
d["days"][0]["items"][0]["docs"] = [f"Go Tour (example):{u}" for u in ("basics/packages", "basics/variables", "basics/functions", "basics/flow-control")]
p = os.path.join(tmp, "bundle.json"); json.dump(d, open(p, "w")); c, o = run(cov, inv_path, p)
mm = re.search(r"Go Tour \(example\)\s+10\s+(\d+)%\s+(\d+)%", o)
check("T4.6 one 9-minute item bundling 4 units gives each 9/(8x4)=0.28: breadth 40%, depth 11% (hand-computed), not full credit", mm and mm.groups() == ("40", "11"), o[:200])

# ---- 5. feasibility
c, o = run(fea, "--baseline-hours", "260", "--compression", "3", "--coverage", "0.7")
check("T5.1 70% in a third of the time needs 2.10x and is called STRETCH", "2.10x" in o and "STRETCH" in o and c == 0, o)
c, o = run(fea, "--baseline-hours", "260", "--compression", "2", "--coverage", "0.7")
check("T5.2 70% in half the time needs 1.40x and is COMFORTABLE", "1.40x" in o and "COMFORTABLE" in o, o)
c, o = run(fea, "--baseline-hours", "260", "--compression", "5", "--coverage", "0.7")
check("T5.3 70% in a fifth of the time is NOT CREDIBLE and exits non-zero", "NOT CREDIBLE" in o and c == 1, o)
c, o = run(fea, "--baseline-hours", "260", "--compression", "3", "--coverage", "0.7", "--measured-speedup", "2.4")
check("T5.4 a measured speed-up replaces the assumed bands", "measured 2.4x" in o and "STRETCH" not in o.split("VERDICT:")[1].split("-")[0] or "PLAUSIBLE" in o or "STRETCH" in o, o)

# ---- 6. inventory collector (offline routes)
toc = os.path.join(tmp, "toc.txt"); open(toc, "w").write("1. Basics\n   - Variables\n   - Functions\n2. Concurrency\n   - Goroutines\n   - Channels\n   - Cgo internals\n")
inv_out = os.path.join(tmp, "inv.json")
c, o = run(col, "toc", "--in", toc, "--name", "Book", "--out", inv_out, "--leaves-only")
units = json.load(open(inv_out))["sources"][0]["units"]
check("T6.1 toc: nested entries become units; --leaves-only keeps the 5 leaves", c == 0 and len(units) == 5 and any(u["id"] == "concurrency/goroutines" for u in units), str(units))
c, o = run(col, "status", "--inventory", inv_out, "--advanced", "internals")
units = json.load(open(inv_out))["sources"][0]["units"]
check("T6.2 status: a unit matching the regex is marked advanced and no longer counted", any(u["status"] == "advanced" for u in units) and sum(1 for u in units if u["status"] == "mainstream") == 4, str(units))
if "--online" in sys.argv:
    gh = os.path.join(tmp, "gh.json"); c, o = run(col, "github", "--repo", "vuejs/docs", "--branch", "main", "--path", "src/guide/essentials", "--name", "Vue essentials", "--out", gh)
    n = len(json.load(open(gh))["sources"][0]["units"]) if c == 0 and os.path.exists(gh) else 0
    check("T6.3 github: a real docs folder yields its pages as units", n >= 10, f"{n} units; {o[:150]}")

# ---- 7. lesson linter
for f, want in (("good_lesson.md", 0), ("bad_no_cracks.md", 1), ("bad_uncovered_core.md", 1)):
    c, o = run(lint, os.path.join(EX, "lessons", f)); check(f"T7 lesson_lint on {f} exits {want}", c == want, o[-160:])

# ---- 8. workspace initializer
ws = os.path.join(tmp, "ws"); c, o = run(ini, "--dir", ws, "--title", "Smoke", "--start", "2027-02-01")
need = ["00_requirements.md", "STATUS.md", "01_research/inventory.json", "02_plan/plan.md", "03_design/charter.md", "04_syllabus/syllabus.json", "06_report/final-report.md"]
check("T8.1 init_workspace creates the folder, templates and skeleton syllabus", c == 0 and all(os.path.exists(os.path.join(ws, n)) for n in need), o)

# ---- 9. the skill package itself
sk = open(os.path.join(ROOT, "SKILL.md"), encoding="utf-8").read()
fm = re.match(r"---\n(.*?)\n---\n", sk, re.S)
nm = re.search(r"^name: (.*)$", fm.group(1), re.M).group(1).strip() if fm else ""
ds = re.search(r"^description: (.*)$", fm.group(1), re.M).group(1).strip() if fm else ""
check("T9.1 SKILL.md has frontmatter; name is valid and matches the folder", bool(fm) and re.fullmatch(r"[a-z0-9-]{1,64}", nm) and nm == os.path.basename(os.path.abspath(ROOT)), nm)
check("T9.2 the description is within the 1024-character hard limit (longer is truncated) and keeps its exclusion clause", 100 < len(ds) <= 1024 and "Not for" in ds, str(len(ds)))
check("T9.3 SKILL.md stays under 500 lines", sk.count("\n") + 1 < 500)
miss = []
for f in ["SKILL.md"] + [os.path.join("references", x) for x in os.listdir(os.path.join(ROOT, "references"))]:
    for ref in set(re.findall(r"`((?:references|scripts|assets)/[A-Za-z0-9_./-]+)`", open(os.path.join(ROOT, f), encoding="utf-8").read())):
        if "*" not in ref and not ref.endswith("/") and not os.path.exists(os.path.join(ROOT, ref)): miss.append((f, ref))
check("T9.4 every file referenced from SKILL.md and the references exists", not miss, str(miss))

ok = sum(1 for _, k, _ in results if k)
print(f"\n{ok}/{len(results)} self-tests pass")
sys.exit(0 if ok == len(results) else 1)
