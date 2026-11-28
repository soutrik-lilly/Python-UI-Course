#!/usr/bin/env python3
"""coverage_audit.py - how much of a researched reference baseline does the syllabus really cover? (Python 3 standard library only)

  python3 coverage_audit.py inventory.json syllabus.json [--target 0.70] [--base-minutes 8] [--fail-below-target] [--gaps 15]

inventory.json  {"sources":[{"name":"Go Tour","url":"...","retrieved":"2026-11-28","weight":1,
                  "units":[{"id":"basics/variables","title":"Variables","status":"mainstream"}]}]}
                status: "mainstream" (counted), "advanced" or "excluded" (not counted).
syllabus.json   items may carry  "docs": ["basics/variables", "Go Tour:basics/types"]   (unit ids, optionally prefixed "Source name:").

WHY DEPTH-ADJUSTED: a keyword or link match says a unit is *mentioned*. One item that lists ten units cannot teach each of them in nine minutes.
So an item's tier minutes are shared across the units it claims:  weight = min(1, tier_minutes / (base_minutes x units_in_item)).
A unit's weight is the best weight any item gives it. Breadth = share of units with weight > 0. Depth-adjusted = mean weight.
Unresolved references (typos, ids that are not in the inventory) are reported and fail the audit: they usually mean a wrong claim.
This is still a heuristic; report both numbers and never present breadth as coverage.
"""
import argparse, json, sys


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inventory"); ap.add_argument("syllabus")
    ap.add_argument("--target", type=float, default=0.70); ap.add_argument("--base-minutes", type=float, default=8.0)
    ap.add_argument("--fail-below-target", action="store_true"); ap.add_argument("--gaps", type=int, default=15)
    a = ap.parse_args()
    inv = json.load(open(a.inventory, encoding="utf-8")); syl = json.load(open(a.syllabus, encoding="utf-8"))
    tm = {"C": 9, "D": 10, "W": 4, "A": 1}; tm.update(syl.get("meta", {}).get("tier_minutes", {}))
    index, bare = {}, {}
    for s in inv["sources"]:
        for u in s["units"]:
            key = f"{s['name']}:{u['id']}"; index[key] = (s["name"], u)
            bare.setdefault(u["id"], []).append(key)
    weights, unresolved = {}, []
    for d in syl["days"]:
        for it in d["items"]:
            refs = []
            for r in it.get("docs", []):
                if r in index: refs.append(r)
                elif r in bare and len(bare[r]) == 1: refs.append(bare[r][0])
                else: unresolved.append((d["id"], r, "ambiguous: prefix with the source name" if r in bare else "not in inventory"))
            refs = sorted(set(refs))
            for r in refs:
                w = min(1.0, tm[it["tier"]] / (a.base_minutes * len(refs)))
                weights[r] = max(weights.get(r, 0.0), w)
    overall_num = overall_den = 0.0; below = []
    print(f"{'source':<34} {'units':>5} {'breadth':>8} {'depth-adj':>9}  verdict")
    for s in inv["sources"]:
        counted = [u for u in s["units"] if u.get("status", "mainstream") == "mainstream"]
        if not counted: continue
        ws = [weights.get(f"{s['name']}:{u['id']}", 0.0) for u in counted]
        breadth = sum(1 for w in ws if w > 0) / len(counted); depth = sum(ws) / len(counted); wt = s.get("weight", 1)
        overall_num += depth * wt; overall_den += wt
        ok = depth >= a.target
        if not ok: below.append(s["name"])
        print(f"{s['name'][:34]:<34} {len(counted):>5} {breadth:>8.0%} {depth:>9.0%}  {'ok' if ok else 'BELOW target ' + format(a.target, '.0%')}")
    overall = overall_num / overall_den if overall_den else 0.0
    print(f"\nOVERALL depth-adjusted coverage: {overall:.0%} (target {a.target:.0%})")
    if unresolved:
        print(f"\nUNRESOLVED references ({len(unresolved)}):")
        for x in unresolved[:20]: print("  ", x)
    gaps = []
    for s in inv["sources"]:
        for u in s["units"]:
            if u.get("status", "mainstream") != "mainstream": continue
            w = weights.get(f"{s['name']}:{u['id']}", 0.0)
            if w < 0.5: gaps.append((w, s["name"], u["id"], u.get("title", "")))
    gaps.sort()
    print(f"\nWEAKEST units (weight below 0.5; {len(gaps)} in total, showing {min(a.gaps, len(gaps))}):")
    for w, sn, uid, t in gaps[:a.gaps]: print(f"  {w:.2f}  {sn}:{uid}  {t}")
    bad = bool(unresolved) or (a.fail_below_target and (below or overall < a.target))
    print("\nRESULT:", "FAIL" if bad else "PASS", "| below-target sources:", below or "none")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
