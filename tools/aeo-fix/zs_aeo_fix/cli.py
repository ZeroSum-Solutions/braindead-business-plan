"""CLI: python3 -m zs_aeo_fix <plan|llms|jsonld|bundle|apply|runbook|verify|gaps|sources|measure|index|feed|profiles|video> ..."""
import argparse
from urllib.parse import urlsplit
import json
import os
import shutil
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


def run_jsonld(ap, a):
    from .jsonld import build
    for src in (a.facts, a.homefacts):
        if src and a.out and same_file(a.out, src):
            ap.error(f"--out {a.out} is the same file as the input {src}; choose another output path")
    if a.out:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "aeo"))
        from zs_aeo.evidence import EvidenceError, _no_git
        try:  # R7: client facts and the block built from them never go into a git checkout
            _no_git(os.path.dirname(os.path.realpath(a.out)))
        except EvidenceError as e:
            ap.error(f"--out refused: {e}")
    try:
        with open(a.facts) as f:
            data = json.load(f)
        if a.homefacts and isinstance(data, dict) and not data.get("homefacts"):
            with open(a.homefacts) as f:
                data["homefacts"] = json.load(f)
        doc, left = build(data)
    except (OSError, ValueError) as e:  # FactsError and bad JSON are both ValueErrors
        ap.error(str(e))
    for field, why in left:
        print(f"left out: {field} ({why})", file=sys.stderr)
    text = json.dumps(doc, indent=2, ensure_ascii=False)
    if a.script:
        text = '<script type="application/ld+json">\n' + text.replace("</", "<\\/") + "\n</script>"
    text += "\n"
    if a.out:
        with open(a.out, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    return 0


def out_ok(ap, path):
    """R7 (tools/aeo evidence rules): client facts and anything built from them never go into a git checkout.
    `apply` is the one exception: it writes into the client's own site files by design."""
    if not path:
        return
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "aeo"))
    from zs_aeo.evidence import EvidenceError, _no_git
    target = path if os.path.isdir(path) else os.path.dirname(os.path.realpath(path)) or "."
    try:
        _no_git(os.path.realpath(target))
    except EvidenceError as e:
        ap.error(f"--out refused: {e}")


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


def _index_cmd(ap, a):
    from . import bundle as bd
    from . import indexing as ix
    if a.action == "key":
        k = ix.new_key()
        print(k)
        print(f"Publish a file named {k}.txt containing only the key at the site root (static sites: add it to the "
              "bundle files), then: index ping --key <key>", file=sys.stderr)
        return 0
    if not a.bundle:
        ap.error("--bundle is required")
    b = bd.read(a.bundle)
    if a.action == "ping":
        if not a.key:
            ap.error("--key is required")
        try:
            payload = ix.indexnow_payload(b, a.key)
        except ValueError as e:
            ap.error(str(e))
        if not payload["urlList"]:
            print("nothing changed since the last build: nothing to send", file=sys.stderr)
            return 0
        if not a.send:
            print(json.dumps(payload, indent=1))
            print("dry run: add --send to submit", file=sys.stderr)
            return 0
        status, meaning = ix.submit(payload)
        print(f"IndexNow {status}: {meaning} ({len(payload['urlList'])} URLs)")
        return 0 if status in (200, 202) else 1
    from zs_aeo.http import Fetcher
    fetch = Fetcher()
    html = {p["url"]: fetch.get(p["url"]).body for p in b["pages"]}
    inbound = ix.internal_links(html, b["site"])

    def fetch_json(u):
        r = fetch.get(u)
        if r.status != 200:
            raise RuntimeError(f"status {r.status}")
        return json.loads(r.body)
    psi_key = os.environ.get("ZS_PSI_KEY")   # e.g. zsvault run --env ZS_PSI_KEY=<id> -- python3 -m zs_aeo_fix index report ...
    speeds = []
    local_ok = shutil.which("npx") is not None
    if a.speed_local and not local_ok:
        ap.error("--speed-local needs npx (Node.js) on PATH; nothing was measured")
    for p in b["pages"][:a.speed]:
        try:
            if a.speed_local:
                raise RuntimeError("local requested")
            speeds.append(ix.pagespeed(p["url"], fetch_json, api_key=psi_key))
        except Exception as e:   # PageSpeed is rate-limited without a key: measure locally with Lighthouse instead
            if local_ok:
                try:
                    speeds.append(ix.lighthouse_local(p["url"]))
                    continue
                except Exception as e2:
                    e = e2
            msg = str(e)[:240] + ("; set ZS_PSI_KEY (a free Google Cloud API key)" if "429" in str(e) and not psi_key else "")
            speeds.append({"url": p["url"], "error": msg})
    text = ix.report(inbound, speeds, b["name"])
    if a.out:
        with open(a.out, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    return 0


def _csv_spec(ap, spec, kind):
    """[name=]path[@YYYY-MM-DD]. The date is the end of the period the export covers; default: from the file name."""
    name, _, rest = spec.rpartition("=") if "=" in spec else ("", "", spec)
    path, _, date = rest.rpartition("@") if re.search(r"@\d{4}-\d{2}-\d{2}$", rest) else (rest, "", "")
    if not date:
        m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(path))
        if not m:
            ap.error(f"--{kind} {path}: add @YYYY-MM-DD (the end of the period the export covers)")
        date = m.group(1)
    return name or ("Bing Webmaster" if "bing" in path.lower() else "Google Search Console"), path, date


def _measure_cmd(ap, a):
    from .measure import ai_referrals, read_csv, report, search_totals, summary
    facts = _load_facts(ap, a.facts) if a.facts else None
    if facts:
        tracks = _tracks_for(ap, facts, a.track)
    else:
        tracks = []
        for t in a.track:
            with open(t) as f:
                tracks.append(json.load(f))
    audits = []
    for p in a.audit:
        with open(p) as f:
            au = json.load(f)
        m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(p))
        au.setdefault("date", m.group(1) if m else "?")   # audits carry no date; the file name does
        audits.append(au)
    search, referrals = [], []
    for spec in a.search:
        name, path, date = _csv_spec(ap, spec, "search")
        try:
            search.append(dict(search_totals(*read_csv(path)), name=name, date=date))
        except (OSError, ValueError) as e:
            ap.error(f"--search {path}: {e}")
    for spec in a.referrals:
        _, path, date = _csv_spec(ap, spec, "referrals")
        try:
            referrals.append({"date": date, "by_engine": ai_referrals(*read_csv(path))})
        except (OSError, ValueError) as e:
            ap.error(f"--referrals {path}: {e}")
    s = summary(tracks, facts, audits, search, referrals)
    name = a.name or (facts["name"] if facts else tracks[0].get("brand") or tracks[0].get("domain") or "the site")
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
    domain = urlsplit(facts["url"]).hostname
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
    domain = urlsplit(facts["url"]).hostname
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
        if not a.previous and os.path.exists(os.path.join(a.out, "bundle.json")):
            # A rebuild without --previous forgets which site files are ours, and they would be left as the client's.
            ap.error(f"{a.out} already holds a bundle: pass --previous (it can be this same folder) to rebuild")
        prev = bd.read(a.previous) if a.previous else None
        pages, skipped = crawl(facts["url"], audit=audit)
        for u, why in skipped:
            print(f"skipped {u}: {why}", file=sys.stderr)
        try:
            org = None
            if a.org_jsonld:
                with open(a.org_jsonld) as f:
                    org = json.load(f)
            b = bd.build(facts, pages, audit=audit, previous=prev, org_jsonld=org)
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
        from .adapters.static import apply, incomplete
        try:
            actions = apply(b, a.root, write=a.write)
        except ValueError as e:
            ap.error(str(e))
        for act, path, _, note in actions:
            print(f"{act:8} {path}  ({note})")
        if not a.write:
            print("dry run: add --write to change the files", file=sys.stderr)
        if incomplete(actions):
            print("not complete: some pages were skipped or missing (see above)", file=sys.stderr)
            return 1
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
    j = sub.add_parser("jsonld", help="schema.org JSON-LD from verified facts; a field without one is left out")
    j.add_argument("--facts", required=True, help='facts JSON: confirmed facts, optionally with a homefacts output under "homefacts"')
    j.add_argument("--homefacts", help='JSON from python3 -m zs_aeo homefacts (used when --facts has no "homefacts")')
    j.add_argument("--script", action="store_true", help='wrap in <script type="application/ld+json"> for pasting into a page')
    j.add_argument("--out", help="write here instead of stdout")
    b = sub.add_parser("bundle", help="build the fix bundle from the facts file and the live pages")
    b.add_argument("--facts", required=True, help="the client's approved facts (see examples/facts.example.json)")
    b.add_argument("--org-jsonld", help="Organization block from `zs_aeo_fix jsonld` (verified facts); added only when the site has none")
    b.add_argument("--audit", help="audit JSON: not-live pages are left out; robots.txt only when it failed")
    b.add_argument("--previous", help="the earlier bundle dir of this site: keeps unchanged page dates, and lets apply refresh the files we wrote")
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
    so.add_argument("--read", type=lambda x: max(0, int(x)), default=0, help="read the top N source pages about the business (read-only)")
    so.add_argument("--out", required=True, help="report path (.md); the data goes next to it as .json")
    m = sub.add_parser("measure", help="weekly AI visibility report from tracking runs over time (ZAB-131)")
    m.add_argument("--track", action="append", required=True, help="tracking runs from any dates (repeatable)")
    m.add_argument("--facts", help="approved facts: adds wrong-fact alerts")
    m.add_argument("--audit", action="append", default=[], help="audits over time (repeatable)")
    m.add_argument("--name", default="")
    m.add_argument("--search", action="append", default=[], metavar="[NAME=]CSV[@DATE]",
                   help="Search Console or Bing Webmaster performance export (repeatable)")
    m.add_argument("--referrals", action="append", default=[], metavar="CSV[@DATE]",
                   help="analytics export with a source or referrer column: visits from AI assistants (repeatable)")
    m.add_argument("--out", required=True, help="report path (.md); the data goes next to it as .json")
    ix = sub.add_parser("index", help="IndexNow, internal links, speed and search consoles (ZAB-129)")
    ix.add_argument("action", choices=["key", "ping", "report"])
    ix.add_argument("--bundle", help="bundle dir (ping, report)")
    ix.add_argument("--key", help="the site's IndexNow key (ping)")
    ix.add_argument("--send", action="store_true", help="ping: submit (default: print the request)")
    ix.add_argument("--speed", type=int, default=3, help="report: PageSpeed checks for the first N pages")
    ix.add_argument("--speed-local", action="store_true",
                    help="report: measure speed on this machine with Lighthouse (no key); used anyway when PageSpeed refuses")
    ix.add_argument("--out", help="report path")
    fd = sub.add_parser("feed", help="Google Merchant / AI shopping product feed (ZAB-128)")
    fd.add_argument("--facts", required=True)
    fd.add_argument("--products", required=True, help="products.json the owner approved")
    fd.add_argument("--out", required=True)
    pf = sub.add_parser("profiles", help="Google, Bing and Apple local profile kit (ZAB-127)")
    pf.add_argument("--facts", required=True)
    pf.add_argument("--out", required=True)
    vd = sub.add_parser("video", help="YouTube metadata and VideoObject markup for one video (ZAB-130)")
    vd.add_argument("--facts", required=True)
    vd.add_argument("--video", required=True, help="video.json the owner approved")
    vd.add_argument("--out", required=True, help="output JSON")
    a = ap.parse_args(argv)
    if a.cmd == "jsonld":
        return run_jsonld(ap, a)
    if a.cmd in ("bundle", "gaps", "sources", "measure", "profiles", "video", "feed", "runbook", "index"):
        out_ok(ap, a.out)
    if a.cmd == "profiles":
        from .profiles import kit, report as profile_report
        facts = _load_facts(ap, a.facts)
        k = kit(facts)
        with open(a.out, "w") as f:
            f.write(profile_report(k, facts["name"]))
        print(f"{k['location_type']}; {len(k['missing'])} facts missing -> {a.out}", file=sys.stderr)
        return 0
    if a.cmd == "video":
        from .video import VideoError, build as video_build
        facts = _load_facts(ap, a.facts)
        with open(a.video) as f:
            v = json.load(f)
        try:
            out = video_build(v, facts)
        except VideoError as e:
            ap.error(f"video: {e}")
        with open(a.out, "w") as f:
            json.dump(out, f, indent=1, ensure_ascii=False)
        for n in out["notes"]:
            print("note: " + n, file=sys.stderr)
        return 0
    if a.cmd == "index":
        return _index_cmd(ap, a)
    if a.cmd == "feed":
        from .products import FeedError, google_feed
        facts = _load_facts(ap, a.facts)
        with open(a.products) as f:
            products = json.load(f)
        try:
            text = google_feed(products, facts)
        except FeedError as e:
            ap.error(f"products: {e}")
        with open(a.out, "w") as f:
            f.write(text)
        print(f"{len(products)} products -> {a.out}", file=sys.stderr)
        return 0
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
