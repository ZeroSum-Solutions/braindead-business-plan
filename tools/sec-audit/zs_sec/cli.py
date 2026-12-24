"""CLI: python3 -m zs_sec audit <domain> [--out DIR] [--report-to ADDR] [--contact ADDR]

Writes facts.json, audit.json, audit.md and fix-kit.md. Findings show how someone could attack a business, so they
never go into a git checkout: the default folder is ~/zs-evidence/sec/clients/<domain>/<date>/.
"""
import argparse
import json
import os
import sys

from .checks import run_checks
from .collect import clean_domain, collect
from .fixkit import fixkit, report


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
    ap = argparse.ArgumentParser(prog="zs_sec", description="Security basics audit and fix kit (passive checks only)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit", help="check a domain and write the report and fix kit")
    a.add_argument("domain")
    a.add_argument("--out", help="output folder (default ~/zs-evidence/sec/clients/<domain>/<date>)")
    a.add_argument("--report-to", default="dmarc-reports@REPLACE.example", help="address for DMARC reports in the fix kit")
    a.add_argument("--contact", default="security@REPLACE.example", help="contact address for security.txt")
    r = sub.add_parser("rerender", help="rebuild audit.md and fix-kit.md from a saved facts.json (no network)")
    r.add_argument("facts")
    r.add_argument("--report-to", default="dmarc-reports@REPLACE.example")
    r.add_argument("--contact", default="security@REPLACE.example")
    args = ap.parse_args(argv)

    if args.cmd == "audit":
        try:
            domain = clean_domain(args.domain)
        except ValueError as e:
            ap.error(str(e))
        if args.out:   # refuse a folder inside git before any network call
            repo = in_git(args.out if os.path.isdir(args.out) else os.path.dirname(os.path.abspath(args.out)) or ".")
            if repo:
                ap.error(f"--out is inside a git checkout ({repo}); security findings stay out of git")
        facts = collect(domain)
        out = args.out or os.path.expanduser(f"~/zs-evidence/sec/clients/{domain}/{facts['collected_on']}")
    else:
        with open(args.facts) as f:
            facts = json.load(f)
        out = os.path.dirname(os.path.abspath(args.facts))
    repo = in_git(out if os.path.isdir(out) else os.path.dirname(os.path.abspath(out)) or ".")
    if repo:
        ap.error(f"--out is inside a git checkout ({repo}); security findings stay out of git")
    os.makedirs(out, mode=0o700, exist_ok=True)
    res = run_checks(facts)
    files = {"facts.json": json.dumps(facts, indent=1, ensure_ascii=False), "audit.json": json.dumps(res, indent=1, ensure_ascii=False),
             "audit.md": report(res, facts), "fix-kit.md": fixkit(res, facts, args.report_to, args.contact)}
    for name, text in files.items():
        if name == "facts.json" and args.cmd == "rerender":
            continue
        with open(os.path.join(out, name), "w") as f:
            f.write(text)
    fails = sum(1 for x in res["findings"] if not x["ok"] and x["severity"] != "info")
    shown = f"{res['score']}/100" if res.get("score") is not None else "incomplete (the website didn't answer; run again)"
    print(f"{res['domain']}: {shown}, {fails} to fix -> {out}", file=sys.stderr)
    return 0
