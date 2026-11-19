"""CLI: python -m zs_aeo <audit|track|import-ui|compare> ..."""
import argparse
import json
import os
import sys

from . import compare as cmp
from . import engines, track
from .audit import audit_site
from .http import Fetcher
from .brand import load_brand
from .uiimport import load_ui_rows

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_BRAND = os.path.join(HERE, "configs", "zerosumsolutions.json")
DEFAULT_PROMPTS = os.path.join(HERE, "configs", "prompts-zerosumsolutions.json")


def _load(path):
    with open(path) as f:
        return json.load(f)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="zs_aeo")
    ap.add_argument("--brand", default=DEFAULT_BRAND, help="brand config JSON")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit", help="site audit (0-100, five categories)")
    a.add_argument("--url", default=None, help="default: https://<brand domain>")
    a.add_argument("--max-pages", type=int, default=30)
    a.add_argument("--allow-private", action="store_true", help="audit a local or private-network site (off by default: SSRF guard)")
    a.add_argument("--out", required=True)
    t = sub.add_parser("track", help="run prompts on engine lanes and score the answers")
    t.add_argument("--prompts", default=DEFAULT_PROMPTS)
    t.add_argument("--lanes", nargs="+", default=["chatgpt", "claude", "gemini"], choices=list(engines.LANES))
    t.add_argument("--workers", type=int, default=4)
    t.add_argument("--out", required=True)
    u = sub.add_parser("import-ui", help="score answers captured from a web UI (EGO Lite)")
    u.add_argument("--engine", required=True, choices=["perplexity", "google_ai_mode"])
    u.add_argument("--raw", required=True, help="raw JSON from ego/*.mjs or a baseline raw file")
    u.add_argument("--prompts", default=DEFAULT_PROMPTS)
    u.add_argument("--out", required=True)
    c = sub.add_parser("compare", help="rescore two run files with the same strict logic and print a table")
    c.add_argument("--baseline", required=True)
    c.add_argument("--new", required=True)
    args = ap.parse_args(argv)
    brand = load_brand(args.brand)

    if args.cmd == "audit":
        res = audit_site(args.url or f"https://{brand.domain}", max_pages=args.max_pages, fetch=Fetcher(allow_private=args.allow_private))
        with open(args.out, "w") as f:
            json.dump(res, f, indent=1)
        print(f"{res['base']}: {res['score']}/100 ({res['grade']}); " + ", ".join(f"{k} {v['earned']}/{v['points']}" for k, v in res["categories"].items()))
        for fx in res["top_fixes"][:5]:
            print(f"  fix (-{fx['points_lost']}): {fx['fix']}")
    elif args.cmd == "track":
        prompts = _load(args.prompts)
        rows = track.run_lanes(prompts, brand, args.lanes, args.workers)
        track.save(args.out, rows, brand)
        for e, d in track.summarize(rows).items():
            print(f"{e}: category visible {d['category']['visible']}/{d['category']['n']}, branded visible {d['branded']['visible']}/{d['branded']['n']}, "
                  f"citations {d['all']['citation']}, denials {d['all']['denial']}, errors {d['all']['errors']}")
    elif args.cmd == "import-ui":
        prompts = {p["id"]: p for p in _load(args.prompts)}
        raw = _load(args.raw)
        rows = track.ui_rows(args.engine, load_ui_rows(args.engine, raw["results"]), prompts, brand)
        track.save(args.out, rows, brand)
        d = track.summarize(rows)[args.engine]
        print(f"{args.engine}: category visible {d['category']['visible']}/{d['category']['n']}, branded visible {d['branded']['visible']}/{d['branded']['n']}")
    elif args.cmd == "compare":
        print(cmp.table(_load(args.baseline)["results"], _load(args.new)["results"], brand))
    return 0


if __name__ == "__main__":
    sys.exit(main())
