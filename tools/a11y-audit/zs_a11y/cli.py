"""CLI: python3 -m zs_a11y audit <url> [--pages N] [--no-lighthouse] [--out DIR]

Writes pages.json, audit.json, audit.md (with the manual checklist) and fix-kit.md, outside any git checkout
(default ~/zs-evidence/a11y/clients/<host>/<date>/), like the other audit tools.
"""
import argparse
import json
import os
import sys
from datetime import date
from urllib.parse import urlsplit

from .fixkit import fixkit, report, summary
from .scan import scan


def in_git(path):
    p = os.path.realpath(path)
    while True:
        if os.path.exists(os.path.join(p, ".git")):
            return p
        parent = os.path.dirname(p)
        if parent == p:
            return None
        p = parent


def main(argv=None):
    ap = argparse.ArgumentParser(prog="zs_a11y", description="Accessibility (WCAG 2.2 AA) audit and fix kit")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit", help="scan a site and write the report, checklist and fix kit")
    a.add_argument("url")
    a.add_argument("--pages", type=int, default=5, help="same-site pages to add to the start page (default 5, max 25)")
    a.add_argument("--no-lighthouse", action="store_true", help="page checks only (fast; no colour contrast)")
    a.add_argument("--out")
    r = sub.add_parser("rerender", help="rebuild audit.md and fix-kit.md from a saved pages.json (no network)")
    r.add_argument("pages_json")
    args = ap.parse_args(argv)

    if args.cmd == "audit":
        url = args.url if "://" in args.url else "https://" + args.url
        u = urlsplit(url)
        if u.scheme not in ("http", "https") or not u.hostname:
            ap.error(f"not a web address: {args.url!r}")
        if not 0 <= args.pages <= 25:
            ap.error("--pages must be 0 to 25")
        host = u.hostname.lower().removeprefix("www.")
        day = date.today().isoformat()
        out = args.out or os.path.expanduser(f"~/zs-evidence/a11y/clients/{host}/{day}")
    else:
        with open(args.pages_json) as f:
            saved = json.load(f)
        host, day, url = saved["site"], saved["date"], saved.get("start", "")
        out = os.path.dirname(os.path.abspath(args.pages_json))
    repo = in_git(out if os.path.isdir(out) else os.path.dirname(os.path.abspath(out)) or ".")
    if repo:
        ap.error(f"--out is inside a git checkout ({repo}); client audits stay out of git")
    if args.cmd == "audit":
        try:
            result = scan(url, args.pages, lighthouse=not args.no_lighthouse)
        except RuntimeError as e:
            print(f"error: {e}", file=sys.stderr)
            return 1
        saved = {"site": host, "date": day, "start": url, **result}
    os.makedirs(out, mode=0o700, exist_ok=True)
    s = summary({"pages": saved["pages"], "hidden": saved.get("hidden", []), "broken": saved.get("broken", []),
                 "duplicates": saved.get("duplicates", [])})
    files = {"audit.json": json.dumps(s, indent=1, ensure_ascii=False), "audit.md": report(s, host, day), "fix-kit.md": fixkit(s, host)}
    if args.cmd == "audit":
        files["pages.json"] = json.dumps(saved, indent=1, ensure_ascii=False)
    for name, text in files.items():
        with open(os.path.join(out, name), "w") as f:
            f.write(text)
    bs = s["by_severity"]
    lh = f", Lighthouse avg {s['lighthouse_avg']}" if s["lighthouse_avg"] is not None else ""
    shown = f"{s['score']}/100" if s.get("score") is not None else "incomplete (automated checks didn't run; run again)"
    print(f"{host}: {shown} on {len(s['pages'])} public pages ({len(s['hidden'])} hidden or gated){lh}; {bs['critical']} critical, {bs['serious']} serious, "
          f"{bs['moderate']} moderate, {bs['minor']} minor -> {out}", file=sys.stderr)
    return 0
