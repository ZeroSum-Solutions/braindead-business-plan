"""CLI: python -m zs_aeo <audit|homefacts|track|import-ui|compare|evidence|outreach|retention|indexcheck> ..."""
import argparse
import json
import os
import shutil
import sys

from . import compare as cmp
from . import engines, evidence, indexcheck, outreach, retention, track
from . import queue as jobqueue
from .audit import RENDER_LIMIT, audit_site, homefacts
from .render import CamoufoxRenderer
from .http import Fetcher
from .brand import load_brand
from .uiimport import load_ui_rows

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_BRAND = os.path.join(HERE, "configs", "zerosumsolutions.json")
DEFAULT_PROMPTS = os.path.join(HERE, "configs", "prompts-zerosumsolutions.json")


def _load(path):
    with open(path) as f:
        return json.load(f)


def _cap(text):
    from .audit import check_cap
    try:
        return check_cap(text)
    except ValueError as e:
        raise argparse.ArgumentTypeError(str(e))


def _pos(text):
    try:
        n = int(text)
    except ValueError:
        n = 0
    if n < 1:
        raise argparse.ArgumentTypeError("must be a whole number of 1 or more")
    return n


def _evidence(args):
    try:
        if args.action == "init":
            print(evidence.init())
        elif args.action == "path":
            print(evidence.root())
        else:
            if not args.run_dir:
                print("error: verify needs a run dir", file=sys.stderr)
                return 2
            bad = evidence.verify(args.run_dir)
            for b in bad:
                print(f"MISMATCH {b}")
            print("OK" if not bad else f"{len(bad)} mismatch(es)")
            return 1 if bad else 0
    except evidence.EvidenceError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="zs_aeo")
    ap.add_argument("--brand", default=DEFAULT_BRAND, help="brand config JSON")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit", help="site audit (0-100, five categories)", allow_abbrev=False)
    a.add_argument("--url", default=None, help="default: https://<brand domain>")
    a.add_argument("--max-pages", type=int, default=30)
    a.add_argument("--allow-private", action="store_true", help="allow the --url origin (scheme, host, port) even when it is private, e.g. a local dev server; every other private target stays blocked")
    a.add_argument("--bot-probe-with-written-consent", action="store_true", dest="bot_probe",
                   help="also fetch the home page once per AI bot user agent (14 requests that claim to be GPTBot, Googlebot and others); only with the site owner's written consent")
    a.add_argument("--crawl-delay-max", type=_cap, default=30.0,
                   help="cap on the robots.txt Crawl-delay this audit honours, in seconds (default 30); a capped delay is a warning")
    a.add_argument("--render", action="store_true",
                   help="also render each live page in headless Camoufox and open its built-in views (tabs, expanders, view toggles, hover menus); the score still reads the raw HTML, and content that only appears after scripts run is reported as such, not as missing")
    a.add_argument("--render-limit", type=_pos, default=RENDER_LIMIT, help="most pages to render (default %(default)s)")
    a.add_argument("--out", required=True)
    h = sub.add_parser("homefacts", help="home-page facts for one site: fetches robots.txt and the home page only", allow_abbrev=False)
    h.add_argument("--url", required=True)
    h.add_argument("--allow-private", action="store_true", help="allow the --url origin even when it is private (local dev server)")
    h.add_argument("--crawl-delay-max", type=_cap, default=30.0, help="cap on the robots.txt Crawl-delay honoured, in seconds (default 30)")
    h.add_argument("--out", required=True)
    t = sub.add_parser("track", help="run prompts on engine lanes and score the answers")
    t.add_argument("--prompts", default=DEFAULT_PROMPTS)
    t.add_argument("--lanes", nargs="+", default=["chatgpt", "claude", "gemini"], choices=list(engines.LANES))
    t.add_argument("--workers", type=int, default=4)
    t.add_argument("--out", required=True)
    u = sub.add_parser("import-ui", help="score answers captured from a web UI (EGO Lite)")
    u.add_argument("--engine", required=True, choices=["perplexity", "google_ai_mode", "google_ai_overview"])
    u.add_argument("--raw", required=True, help="raw JSON from ego/*.mjs or a baseline raw file")
    u.add_argument("--prompts", default=DEFAULT_PROMPTS)
    u.add_argument("--out", required=True)
    c = sub.add_parser("compare", help="rescore two run files with the same strict logic and print a table")
    c.add_argument("--baseline", required=True)
    c.add_argument("--new", required=True)
    ev = sub.add_parser("evidence", help="evidence store: init | verify <run dir> | path")
    ev.add_argument("action", choices=["init", "verify", "path"])
    ev.add_argument("run_dir", nargs="?")
    ol = sub.add_parser("outreach", help="outreach log (records only; never sends mail)")
    outreach.add_arguments(ol)
    rt = sub.add_parser("retention", allow_abbrev=False, help="move prospect runs sealed over 90 days ago to trash (not cells with a reply or a client)")
    retention.add_arguments(rt)
    ic = sub.add_parser("indexcheck", allow_abbrev=False, help="is the domain indexed on Google and Bing (one site: query each)")
    indexcheck.add_arguments(ic)
    qu = sub.add_parser("queue", help="capture queue: add | list | drain")
    jobqueue.add_arguments(qu)
    args = ap.parse_args(argv)
    if args.cmd == "queue":
        return jobqueue.main(args)
    if args.cmd == "retention":
        return retention.main(args)
    if args.cmd == "evidence":
        return _evidence(args)
    if args.cmd == "outreach":
        return outreach.run(args)
    if args.cmd == "indexcheck":
        return indexcheck.run(args)
    brand = load_brand(args.brand) if args.cmd != "homefacts" else None  # homefacts needs no brand file

    if args.cmd == "audit":
        res = audit_site(args.url or f"https://{brand.domain}", max_pages=args.max_pages, bot_probe=args.bot_probe, crawl_delay_max=args.crawl_delay_max, fetch=Fetcher(allow_private_origin=(args.url or f"https://{brand.domain}") if args.allow_private else None),
                         renderer=CamoufoxRenderer() if args.render else None, render_limit=args.render_limit)
        with open(args.out, "w") as f:
            json.dump(res, f, indent=1)
        print(f"{res['base']}: {res['score']}/100 ({res['grade']}); " + ", ".join(f"{k} {v['earned']}/{v['points']}" for k, v in res["categories"].items()))
        for w in res.get("warnings", []):
            print(f"  WARNING: {w}")
        rd = res["rendering"]
        if rd["requested"]:
            print(f"  rendered {rd['pages_explored']} page(s); explored {len(rd['explored'])} view(s); pages not explored: {rd['pages_not_explored']}; controls not explored: {len(rd['not_explored'])}; only after scripts run: {', '.join(rd['rendered_only']) or 'none'}")
        for fx in res["top_fixes"][:5]:
            print(f"  fix (-{fx['points_lost']}): {fx['fix']}")
        if not res.get("pages_ok"):
            print("error: no page returned 200; the score is not meaningful", file=sys.stderr)
            return 2
    elif args.cmd == "homefacts":
        try:
            res = homefacts(args.url, fetch=Fetcher(allow_private_origin=args.url if args.allow_private else None), crawl_delay_max=args.crawl_delay_max)
        except ValueError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        with open(args.out, "w") as f:
            json.dump(res, f, indent=1)
        print(f"{res['url']}: {res['state']}" + (f" ({res['reason']})" if res.get("reason") else ""))
        for w in res.get("warnings", []):
            print(f"  WARNING: {w}")
        if res["state"] not in ("ok", "disallowed"):
            print(f"error: no home page facts: {res.get('facts_skipped')}", file=sys.stderr)
            return 2
    elif args.cmd == "track":
        prompts = _load(args.prompts)
        if "chatgpt" in args.lanes:
            try:
                engines.ensure_codex()
            except engines.LaneError:
                print("chatgpt lane refused: the dedicated CODEX_HOME has no ChatGPT login (an API-key login would bill "
                      f"api.openai.com). Run once: CODEX_HOME={engines.CODEX_HOME} codex login", file=sys.stderr)
                return 3
        if "gemini" in args.lanes and not shutil.which("agy"):
            print("gemini lane refused: the agy CLI is not on PATH (install Antigravity CLI and log in once)", file=sys.stderr)
            return 3
        rows = track.run_lanes(prompts, brand, args.lanes, args.workers)
        track.save(args.out, rows, brand)
        dead = []
        for e, d in track.summarize(rows).items():
            print(f"{e}: category visible {d['category']['visible']}/{d['category']['n']}, branded visible {d['branded']['visible']}/{d['branded']['n']}, "
                  f"citations {d['all']['citation']}, denials {d['all']['denial']}, errors {d['all']['errors']}")
            if d["all"]["n"] and d["all"]["errors"] >= d["all"]["n"]:
                dead.append(e)
        if dead:
            print(f"error: every prompt failed on {', '.join(dead)}; those counts are not measurements", file=sys.stderr)
            return 4
    elif args.cmd == "import-ui":
        prompts = {p["id"]: p for p in _load(args.prompts)}
        raw = _load(args.raw)
        if raw.get("engine") not in (None, args.engine) and args.engine in ("google_ai_overview", "google_ai_mode"):
            print(f"error: {args.raw} holds engine {raw.get('engine')!r}, not --engine {args.engine!r}", file=sys.stderr)
            return 2
        raw_path = os.path.abspath(args.raw)
        base = os.path.dirname(raw_path)
        if os.path.basename(base) == "raw":   # capture layout: raw/<surface>-run<n>.json, pages at raw/<surface>-run<n>/<id>.html
            base = os.path.dirname(base)      # relative to the evidence run root
        cell = (raw.get("capture") or {}).get("cell") if isinstance(raw.get("capture"), dict) else None
        rows = track.ui_rows(args.engine, load_ui_rows(args.engine, raw["results"], base=base, cell=cell), prompts, brand)
        track.save(args.out, rows, brand)
        d = track.summarize(rows)[args.engine]
        print(f"{args.engine}: category visible {d['category']['visible']}/{d['category']['n']}, branded visible {d['branded']['visible']}/{d['branded']['n']}")
        if any("surface_state" in r for r in rows):
            print(f"{args.engine}: answers {d['all']['n']}, no AI Overview {d['all']['no_ai_overview']} (reported apart), "
                  f"incomplete {d['all']['incomplete']}, citations shown {d['all']['n_shown']}")
    elif args.cmd == "compare":
        print(cmp.table(_load(args.baseline)["results"], _load(args.new)["results"], brand))
    return 0


if __name__ == "__main__":
    sys.exit(main())
