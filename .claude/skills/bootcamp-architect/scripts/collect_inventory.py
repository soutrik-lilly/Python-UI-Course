#!/usr/bin/env python3
"""collect_inventory.py - build inventory.json, the researched 'denominator' of what a thorough self-study path would cover. (stdlib only)

  # official docs kept in a GitHub folder (needs network; read-only page fetches, no API key)
  python3 collect_inventory.py github --repo golang/website --branch master --path _content/doc --recursive --name "Go docs" --url https://go.dev/doc --out inventory.json [--append]

  # a textbook / course / exam-objective table of contents you pasted into a text file (one entry per line; indentation = nesting)
  python3 collect_inventory.py toc --in book_toc.txt --name "The Go Programming Language (book)" --url "..." --out inventory.json [--append]

  # decide what counts: mark units whose id or title matches a regex as advanced or excluded (they are not counted in coverage)
  python3 collect_inventory.py status --inventory inventory.json --source "Go docs" --advanced "cgo|assembly|plugin" --excluded "release|changelog|faq-meta"

  python3 collect_inventory.py show --inventory inventory.json

Rules this tool cannot enforce for you (see references/intake-and-research.md): every source needs a retrieval date; classify status by the OUTCOME the learner
wants, not by taste; record why a unit is excluded; use two or more independent sources; prefer official docs plus one respected book or course outline.
"""
import argparse, datetime as dt, json, os, re, sys, urllib.request


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (inventory-collector)"})
    return urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")


def gh_list(repo, branch, path):
    """List a GitHub folder using the page's embedded JSON, falling back to scanning blob/tree links."""
    html = fetch(f"https://github.com/{repo}/tree/{branch}/{path}".rstrip("/"))
    m = re.search(r'<script type="application/json" data-target="react-app.embeddedData">(.*?)</script>', html, re.S)
    if m:
        try:
            items = json.loads(m.group(1))["payload"]["codeViewTreeRoute"]["tree"]["items"]
            return [(i["name"], "dir" if i["contentType"] == "directory" else "file") for i in items]
        except Exception:
            pass
    base = f"/{repo}/"
    out = []
    for kind, pat in (("file", r'href="' + re.escape(base) + r'blob/' + re.escape(branch) + '/' + re.escape(path.strip('/')) + r'/([^"/?#]+)"'),
                      ("dir", r'href="' + re.escape(base) + r'tree/' + re.escape(branch) + '/' + re.escape(path.strip('/')) + r'/([^"/?#]+)"')):
        out += [(n, kind) for n in sorted(set(re.findall(pat, html)))]
    return out


def load(path):
    return json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {"sources": []}


def save(path, inv):
    json.dump(inv, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def add_source(inv, name, url, units, append):
    if not append: inv = {"sources": []}
    inv["sources"] = [s for s in inv["sources"] if s["name"] != name]
    inv["sources"].append({"name": name, "url": url, "retrieved": dt.date.today().isoformat(), "weight": 1,
                           "units": [{"id": i, "title": t, "status": "mainstream"} for i, t in units]})
    return inv


def cmd_github(a):
    exts = tuple(x.strip() for x in a.ext.split(","))
    units, stack = [], [a.path.strip("/")]
    while stack:
        cur = stack.pop()
        for name, kind in gh_list(a.repo, a.branch, cur):
            full = f"{cur}/{name}".strip("/")
            rel = full[len(a.path.strip("/")):].strip("/")
            if kind == "dir" and a.recursive and not re.search(a.skip_dirs, name): stack.append(full)
            elif kind == "file" and name.lower().endswith(exts) and not re.search(a.exclude, name):
                units.append((re.sub(r"\.(md|mdx|rst|txt)$", "", rel), re.sub(r"[-_]", " ", name.rsplit(".", 1)[0])))
    units.sort()
    inv = add_source(load(a.out), a.name, a.url or f"https://github.com/{a.repo}/tree/{a.branch}/{a.path}", units, a.append)
    save(a.out, inv); print(f"{a.name}: {len(units)} units -> {a.out}")


def cmd_toc(a):
    units, stack = [], []
    for raw in open(a.__dict__["in"], encoding="utf-8"):
        if not raw.strip(): continue
        indent = len(raw) - len(raw.lstrip(" \t")); title = re.sub(r"^[\s#>*\-+\d.)]+", "", raw.strip()).strip()
        if not title: continue
        while stack and stack[-1][0] >= indent: stack.pop()
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:60]
        stack.append((indent, slug))
        units.append(("/".join(s for _, s in stack), title))
    if a.leaves_only:
        ids = [u[0] for u in units]; units = [u for u in units if not any(o.startswith(u[0] + "/") for o in ids)]
    inv = add_source(load(a.out), a.name, a.url, units, a.append)
    save(a.out, inv); print(f"{a.name}: {len(units)} units -> {a.out}")


def cmd_status(a):
    inv = load(a.inventory); n = {"advanced": 0, "excluded": 0}
    for s in inv["sources"]:
        if a.source and s["name"] != a.source: continue
        for u in s["units"]:
            blob = f"{u['id']} {u.get('title', '')}"
            if a.excluded and re.search(a.excluded, blob, re.I): u["status"] = "excluded"; n["excluded"] += 1
            elif a.advanced and re.search(a.advanced, blob, re.I): u["status"] = "advanced"; n["advanced"] += 1
    save(a.inventory, inv); print("marked:", n)


def cmd_show(a):
    for s in load(a.inventory)["sources"]:
        c = {}
        for u in s["units"]: c[u.get("status", "mainstream")] = c.get(u.get("status", "mainstream"), 0) + 1
        print(f"{s['name']:<40} retrieved {s.get('retrieved', '?')}  {c}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = ap.add_subparsers(dest="cmd", required=True)
    g = sp.add_parser("github"); g.add_argument("--repo", required=True); g.add_argument("--branch", default="main"); g.add_argument("--path", default="")
    g.add_argument("--recursive", action="store_true"); g.add_argument("--ext", default=".md,.mdx,.rst"); g.add_argument("--exclude", default=r"^(README|index|_)")
    g.add_argument("--skip-dirs", default=r"^(images|img|assets|public|static|\.github|node_modules)$"); g.add_argument("--name", required=True); g.add_argument("--url", default="")
    g.add_argument("--out", required=True); g.add_argument("--append", action="store_true"); g.set_defaults(fn=cmd_github)
    t = sp.add_parser("toc"); t.add_argument("--in", required=True); t.add_argument("--name", required=True); t.add_argument("--url", default="")
    t.add_argument("--out", required=True); t.add_argument("--append", action="store_true"); t.add_argument("--leaves-only", action="store_true"); t.set_defaults(fn=cmd_toc)
    s = sp.add_parser("status"); s.add_argument("--inventory", required=True); s.add_argument("--source", default=""); s.add_argument("--advanced", default=""); s.add_argument("--excluded", default=""); s.set_defaults(fn=cmd_status)
    w = sp.add_parser("show"); w.add_argument("--inventory", required=True); w.set_defaults(fn=cmd_show)
    a = ap.parse_args(); a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
