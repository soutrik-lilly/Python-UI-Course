#!/usr/bin/env python3
"""init_workspace.py - create the bootcamp working folder with templates and a skeleton syllabus.json. (stdlib only)

  python3 init_workspace.py --dir bootcamp --title "Go for backend services" --start 2027-02-01 --weekday-hours 3 --weekend-hours 5
"""
import argparse, json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(HERE, "..", "assets", "templates")
LAYOUT = {"00_requirements.md": "requirements-brief.md", "01_research/research-dossier.md": "research-dossier.md", "02_plan/plan.md": "plan.md",
          "03_design/charter.md": "charter-customisation.md", "06_report/final-report.md": "final-report.md"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", default="bootcamp"); ap.add_argument("--title", required=True); ap.add_argument("--start", required=True)
    ap.add_argument("--weekday-hours", type=float, default=3); ap.add_argument("--weekend-hours", type=float, default=5); ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    if os.path.exists(a.dir) and os.listdir(a.dir) and not a.force: sys.exit(f"{a.dir} exists and is not empty; use --force to add missing files only")
    for sub in ("01_research", "02_plan", "03_design", "04_syllabus", "05_validation", "06_report"): os.makedirs(os.path.join(a.dir, sub), exist_ok=True)
    for dest, src in LAYOUT.items():
        d = os.path.join(a.dir, dest)
        if not os.path.exists(d): shutil.copy(os.path.join(T, src), d)
    syl = os.path.join(a.dir, "04_syllabus", "syllabus.json")
    if not os.path.exists(syl):
        json.dump({"meta": {"title": a.title, "start_date": a.start, "weekday_hours": a.weekday_hours, "weekend_hours": a.weekend_hours, "pace_factor": 1.3, "days_off": []}, "days": []}, open(syl, "w"), indent=1)
    inv = os.path.join(a.dir, "01_research", "inventory.json")
    if not os.path.exists(inv): json.dump({"sources": []}, open(inv, "w"))
    open(os.path.join(a.dir, "STATUS.md"), "w").write(f"# {a.title}: phase status\n\n| Phase | Gate | Status |\n|---|---|---|\n| 0 Intake | brief confirmed by the learner | open |\n| 1 Research | dossier and inventory complete, two or more independent sources | open |\n"
                                                      "| 2 Plan | feasibility, budget and cuts accepted | open |\n| 3 Design | charter customised, every day designed | open |\n| 4 Evaluate | red-team report written, every finding triaged | open |\n| 5 Build | syllabus rendered, validators pass | open |\n| 6 Check | independent review and final report | open |\n")
    print("workspace ready:", a.dir)


if __name__ == "__main__":
    main()
