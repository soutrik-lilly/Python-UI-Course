#!/usr/bin/env python3
"""feasibility.py - is 'learn it in a fraction of the usual time, covering most of it' credible? (Python 3 standard library only)

  python3 feasibility.py --baseline-weeks 26 --baseline-hours-per-week 10 --compression 3 --coverage 0.70
  python3 feasibility.py --baseline-hours 260 --compression 3 --coverage 0.70 --available-hours 87 --measured-speedup 1.8

The arithmetic (no magic):
  baseline path   covers 100% of the mainstream material in B hours (what textbooks, videos and courses would take you).
  your plan       has T = B / compression hours and must cover `coverage` of that material.
  required speed-up over the baseline's pace  S = coverage x compression      (70% in a third of the time = 2.1x)
  achievable speed-up is NOT measured here: the three efficiency bands below are ASSUMPTIONS, labelled as such.
  Replace them with a MEASURED number after week 1 (--measured-speedup) and re-plan.
"""
import argparse, sys

# Assumed speed-up bands of a guided, project-led, retrieval-based bootcamp over passive self-study (assumptions, not measurements).
BANDS = [("conservative", 1.5), ("plausible", 2.0), ("stretch", 2.5)]


def verdict(s, bands):
    c, p, st = (b[1] for b in bands)
    if s <= c: return "COMFORTABLE", "within the conservative band; spend the slack on practice and assignments"
    if s <= p: return "PLAUSIBLE", "needs the compression levers (outcome-first pruning, project spine, retrieval, scaffolds) and a calibrated pace"
    if s <= st: return "STRETCH", "only with strong prior knowledge, tight scope and no slippage; plan the valves (cuts, extra days) now"
    return "NOT CREDIBLE", "cut the coverage target, extend the time, or narrow the outcome; do not promise this"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--baseline-hours", type=float); ap.add_argument("--baseline-weeks", type=float); ap.add_argument("--baseline-hours-per-week", type=float)
    ap.add_argument("--compression", type=float, default=3.0); ap.add_argument("--coverage", type=float, default=0.70)
    ap.add_argument("--available-hours", type=float, help="hours the learner can really give (overrides baseline/compression)")
    ap.add_argument("--measured-speedup", type=float, help="speed-up you measured after week 1 (replaces the assumed bands)")
    ap.add_argument("--units", type=int, help="mainstream units in the researched inventory (adds a units-per-hour figure)")
    a = ap.parse_args()
    B = a.baseline_hours or ((a.baseline_weeks or 0) * (a.baseline_hours_per_week or 0))
    if not B: sys.exit("give --baseline-hours or both --baseline-weeks and --baseline-hours-per-week")
    T = a.available_hours or B / a.compression
    comp = B / T
    S = a.coverage * comp
    bands = BANDS if not a.measured_speedup else [("measured", a.measured_speedup)] * 3
    v, why = verdict(S, bands)
    print(f"baseline path: {B:.0f} h for 100% of the mainstream material")
    print(f"your plan:     {T:.0f} h (compression {comp:.2f}x) to cover {a.coverage:.0%}")
    print(f"required speed-up over the baseline's pace: {S:.2f}x")
    print("assumed bands (ASSUMPTIONS):", ", ".join(f"{n} {x}x" for n, x in BANDS) if not a.measured_speedup else f"measured {a.measured_speedup}x")
    print(f"VERDICT: {v} - {why}")
    if a.units:
        print(f"units: {a.coverage * a.units:.0f} of {a.units} must be learned = {a.coverage * a.units / T:.2f} units per hour of plan time")
    print("\nWhat coverage the plan can honestly promise at each speed-up:")
    for n, x in BANDS: print(f"  {n:<13} {x}x -> {min(1.0, T * x / B):.0%} of the baseline in {T:.0f} h")
    print("\nIf the verdict is STRETCH or worse, the valves are (in this order): narrow the outcome, defer advanced topics to a parking lot, extend days,")
    print("drop the coverage target, then drop the compression ratio. State the chosen valve to the learner; never hide it.")
    return 0 if v != "NOT CREDIBLE" else 1


if __name__ == "__main__":
    sys.exit(main())
