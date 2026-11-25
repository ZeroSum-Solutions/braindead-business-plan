"""CLI: python3 -m zs_aeo_fix <plan|llms|bundle|apply|runbook|verify> ..."""
import argparse
import json
import os
import re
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


def _load_facts(ap, path):
    from .facts import FactsError, load
    try:
        return load(path)
    except FactsError as e:
        ap.error(f"facts: {e}")


def _tracks_for(ap, facts, paths):
    from .plan import PlanError, check_tracks
    tracks = []
    for t in paths:
        with open(t) as f:
            tracks.append(json.load(f))
    try:
        check_tracks({"base": facts["url"]}, tracks)
    except PlanError as e:
        ap.error(str(e))
    return tracks


def _measure_cmd(ap, a):
    from .measure import report, summary
    facts = _load_facts(ap, a.facts) if a.facts else None
    tracks = _tracks_for(ap, facts, a.track) if facts else [json.load(open(t)) for t in a.track]
    audits = []
    for p in a.audit:
        with open(p) as f:
            au = json.load(f)
        m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(p))
        au.setdefault("date", m.group(1) if m else "?")   # audits carry no date; the file name does
        audits.append(au)
    s = summary(tracks, facts, audits)
    name = a.name or (facts["name"] if facts else tracks[0].get("brand", ""))
    with open(a.out, "w") as f:
        f.write(report(s, name))
    with open(re.sub(r"\.md$", "", a.out) + ".json", "w") as f:
        json.dump(s, f, indent=1, ensure_ascii=False)
    print(f"{len(s['dates'])} run dates, {len(s['alerts'])} alerts -> {a.out}", file=sys.stderr)
    return 0


def _sources_cmd(ap, a):
    from .sources import facts_check, report, source_map
    from zs_aeo.http import Fetcher
    facts = _load_facts(ap, a.facts)
    tracks = _tracks_for(ap, facts, a.track)
    domain = facts["url"].split("//", 1)[1]
    smap = source_map(tracks, domain)
    checks = facts_check(tracks, facts, fetch=Fetcher() if a.read else None, sources_to_read=a.read, domain=domain)
    with open(a.out, "w") as f:
        f.write(report(smap, checks, facts["name"]))
    with open(re.sub(r"\.md$", "", a.out) + ".json", "w") as f:
        json.dump({"sources": smap, "checks": checks}, f, indent=1, ensure_ascii=False)
    print(f"{len(smap)} sources, {len(checks['answers'])} answers flagged -> {a.out}", file=sys.stderr)
    return 0


def _gaps_cmd(ap, a):
    from .crawl import crawl
    from .gaps import analyse, report
    from .plan import PlanError, check_tracks
    facts = _load_facts(ap, a.facts)
    tracks = []
    for t in a.track:
        with open(t) as f:
            tracks.append(json.load(f))
    try:
        check_tracks({"base": facts["url"]}, tracks)
    except PlanError as e:
        ap.error(str(e))
    audit = None
    if a.audit:
        with open(a.audit) as f:
            audit = json.load(f)
    from zs_aeo.http import Fetcher
    fetch = Fetcher()
    pages, _ = crawl(facts["url"], fetch, audit=audit)
    domain = facts["url"].split("//", 1)[1]
    rows = analyse(tracks, domain, pages, facts, fetch=fetch, winners_per_q=a.winners)
    with open(a.out, "w") as f:
        f.write(report(rows, facts["name"]))
    with open(re.sub(r"\.md$", "", a.out) + ".json", "w") as f:
        json.dump(rows, f, indent=1, ensure_ascii=False)
    print(f"{len(rows)} lost questions -> {a.out}", file=sys.stderr)
    return 0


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
    g = sub.add_parser("gaps", help="answer-gap loop: lost questions become page briefs (ZAB-125)")
    g.add_argument("--facts", required=True)
    g.add_argument("--track", action="append", required=True, help="tracking run JSON (repeatable)")
    g.add_argument("--audit", help="audit JSON: not-live pages are left out")
    g.add_argument("--winners", type=int, default=0, help="fetch the top N winning sites per question (read-only)")
    g.add_argument("--out", required=True, help="report path (.md); the data goes next to it as .json")
    so = sub.add_parser("sources", help="source map and facts check (ZAB-126)")
    so.add_argument("--facts", required=True)
    so.add_argument("--track", action="append", required=True)
    so.add_argument("--read", type=int, default=0, help="read the top N source pages about the business (read-only)")
    so.add_argument("--out", required=True, help="report path (.md); the data goes next to it as .json")
    m = sub.add_parser("measure", help="weekly AI visibility report from tracking runs over time (ZAB-131)")
    m.add_argument("--track", action="append", required=True, help="tracking runs from any dates (repeatable)")
    m.add_argument("--facts", help="approved facts: adds wrong-fact alerts")
    m.add_argument("--audit", action="append", default=[], help="audits over time (repeatable)")
    m.add_argument("--name", default="")
    m.add_argument("--out", required=True, help="report path (.md); the data goes next to it as .json")
    a = ap.parse_args(argv)
    if a.cmd == "measure":
        return _measure_cmd(ap, a)
    if a.cmd == "gaps":
        return _gaps_cmd(ap, a)
    if a.cmd == "sources":
        return _sources_cmd(ap, a)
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
