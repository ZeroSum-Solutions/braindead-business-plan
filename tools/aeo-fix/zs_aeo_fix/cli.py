"""CLI: python3 -m zs_aeo_fix <plan|llms|bundle|apply|runbook|verify> ..."""
import argparse
import json
import os
import sys

from .plan import PlanError, work_order


def same_file(a, b):
    """True when two paths name one file: the resolved paths match, or both exist and are the same file."""
    if os.path.realpath(a) == os.path.realpath(b):
        return True
    try:
        return os.path.samefile(a, b)
    except OSError:
        return False


def _fix_cmd(ap, a):
    from . import bundle as bd
    if a.cmd == "bundle":
        from .crawl import crawl
        from .facts import FactsError, load
        try:
            facts = load(a.facts)
        except FactsError as e:
            ap.error(f"facts: {e}")
        audit = None
        if a.audit:
            with open(a.audit) as f:
                audit = json.load(f)
        prev = bd.read(a.previous)["dates"] if a.previous else None
        pages, skipped = crawl(facts["url"], audit=audit)
        for u, why in skipped:
            print(f"skipped {u}: {why}", file=sys.stderr)
        try:
            b = bd.build(facts, pages, audit=audit, previous_dates=prev)
        except ValueError as e:
            ap.error(str(e))
        bd.write(b, a.out)
        n = sum(len(p["jsonld"]) for p in b["pages"]) + len(b["site_jsonld"])
        print(f"{len(pages)} pages, {n} JSON-LD nodes, {len(b['files'])} site files -> {a.out}", file=sys.stderr)
        for note in b["notes"]:
            print("note: " + note, file=sys.stderr)
        return 0
    b = bd.read(a.bundle)
    if a.cmd == "apply":
        from .adapters.static import apply
        for act, path, _, note in apply(b, a.root, write=a.write):
            print(f"{act:8} {path}  ({note})")
        if not a.write:
            print("dry run: add --write to change the files", file=sys.stderr)
        return 0
    if a.cmd == "runbook":
        from .adapters import hosted
        rb = hosted.runbook(b, a.platform)
        hosted.write(rb, a.out, hosted.shopify_files(b) if a.platform == "shopify" else None)
        print(f"{len(rb['steps'])} steps -> {a.out}/runbook-{a.platform}.md", file=sys.stderr)
        return 0
    from .verify import check, report
    text, ok = report(check(b, a.platform, base=a.base))
    sys.stdout.write(text)
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(prog="zs_aeo_fix")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan", help="fix sprint work order (markdown) from an audit and tracking runs")
    p.add_argument("--audit", required=True, help="JSON from python3 -m zs_aeo audit")
    p.add_argument("--track", action="append", default=[], help="JSON from zs_aeo track or import-ui (repeatable)")
    p.add_argument("--name", default="", help="business name for the heading")
    p.add_argument("--out", help="write here instead of stdout")
    p.add_argument("--platform", choices=["static", "shopify", "wix", "squarespace"],
                   help="score on what this platform allows and list what it blocks")
    l = sub.add_parser("llms", help="draft /llms.txt from the live sitemap")
    l.add_argument("--url", required=True)
    l.add_argument("--name", required=True)
    l.add_argument("--audit", help="audit JSON: pages it found not live are left out of the draft")
    l.add_argument("--out", help="write here instead of stdout")
    b = sub.add_parser("bundle", help="build the fix bundle from the facts file and the live pages")
    b.add_argument("--facts", required=True, help="the client's approved facts (see examples/facts.example.json)")
    b.add_argument("--audit", help="audit JSON: not-live pages are left out; robots.txt only when it failed")
    b.add_argument("--previous", help="an earlier bundle dir: keeps the page dates that have not changed")
    b.add_argument("--out", required=True, help="bundle directory")
    s = sub.add_parser("apply", help="static sites: patch the HTML and write the site files (dry run without --write)")
    s.add_argument("--bundle", required=True)
    s.add_argument("--root", required=True, help="the site's files (repo or export)")
    s.add_argument("--write", action="store_true")
    r = sub.add_parser("runbook", help="Wix, Squarespace or Shopify: the steps our browser agent carries out")
    r.add_argument("--bundle", required=True)
    r.add_argument("--platform", required=True, choices=["wix", "squarespace", "shopify"])
    r.add_argument("--out", required=True)
    v = sub.add_parser("verify", help="check the live site (or a preview) against the bundle")
    v.add_argument("--bundle", required=True)
    v.add_argument("--platform", default="static", choices=["static", "wix", "squarespace", "shopify"])
    v.add_argument("--base", help="check this address instead of the live site (a preview)")
    a = ap.parse_args(argv)
    if a.cmd in ("bundle", "apply", "runbook", "verify"):
        return _fix_cmd(ap, a)
    if a.cmd == "plan":
        for src in [a.audit] + a.track:
            if a.out and same_file(a.out, src):
                ap.error(f"--out {a.out} is the same file as the input {src}; choose another output path")
        with open(a.audit) as f:
            audit = json.load(f)
        tracks = []
        for t in a.track:
            with open(t) as f:
                tracks.append(json.load(f))
        try:
            text = work_order(audit, tracks, a.name, platform=a.platform)
        except PlanError as e:
            ap.error(str(e))
    else:
        from .llms import draft
        audit = None
        if a.audit:
            if a.out and same_file(a.out, a.audit):
                ap.error(f"--out {a.out} is the same file as the input {a.audit}; choose another output path")
            with open(a.audit) as f:
                audit = json.load(f)
        text, kept = draft(a.url, a.name, audit=audit)
        print(f"{kept} pages", file=sys.stderr)
    if a.out:
        with open(a.out, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    return 0
