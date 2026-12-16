"""CLI: python3 -m zs_capture <site|plan|show> ..."""
import argparse
import json
import sys

from .capture import AUDIT_NEEDS, Capture, Missing, capture, ensure, plan


def main(argv=None):
    ap = argparse.ArgumentParser(prog="zs_capture")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("site", help="capture pages once for the audits named")
    s.add_argument("pages", nargs="+", help="page addresses (the first is the site)")
    s.add_argument("--for", dest="audits", required=True, help="audits, comma separated: " + ", ".join(sorted(AUDIT_NEEDS)))
    s.add_argument("--out", help="capture folder (default: ~/zs-evidence/capture/<host>/<time>)")
    s.add_argument("--into", help="an existing capture folder to top up: only what it lacks is loaded")
    p = sub.add_parser("plan", help="what the audits named need, and the page loads a shared capture saves")
    p.add_argument("--for", dest="audits", required=True)
    w = sub.add_parser("show", help="what a capture holds, its age and its cost")
    w.add_argument("folder")
    w.add_argument("--check", help="audits, comma separated: say whether the capture is enough for each")
    a = ap.parse_args(argv)
    if a.cmd == "plan":
        try:
            print(json.dumps(plan(a.audits.split(",")), indent=1))
        except ValueError as e:
            ap.error(str(e))
        return 0
    if a.cmd == "site":
        try:
            cap = capture(a.pages, a.audits.split(","), out=a.out, into=Capture.load(a.into) if a.into else None)
        except (ValueError, RuntimeError, OSError) as e:
            ap.error(str(e))
        failed = [(u, n, v["error"]) for u, pg in cap.pages.items() for n, v in pg["views"].items() if v.get("error")]
        for u, n, why in failed:
            print(f"did not load: {u} at {n} ({why})", file=sys.stderr)
        run = cap.data["runs"][-1] if cap.data["runs"] else {}
        saved = run.get("loads_saved")
        print(f"{len(cap.pages)} pages, {run.get('page_loads', 0)} page loads" + (f" ({saved} saved by sharing)" if saved else "")
              + f", {run.get('seconds', 0)} s -> {cap.folder}", file=sys.stderr)
        return 1 if failed else 0
    cap = Capture.load(a.folder)
    print(f"{cap.data['site']}: {len(cap.pages)} pages, {', '.join(cap.data['collected'])}; {int(cap.age() // 60)} minutes old")
    for r in cap.data["runs"]:
        print(f"  run for {', '.join(r['audits'])}: {r['page_loads']} loads, {r['requests']} requests, {r['seconds']} s"
              + (f", {r['loads_saved']} loads saved" if r.get("loads_saved") else "") + (" (top-up)" if r.get("top_up") else ""))
    ok = True
    for audit in (a.check.split(",") if a.check else []):
        try:
            ensure(cap, audit)
            print(f"  {audit}: enough")
        except Missing as e:
            ok = False
            print(f"  {audit}: not enough. " + "; ".join(e.gaps[:5]) + (f"; and {len(e.gaps) - 5} more" if len(e.gaps) > 5 else ""))
        except KeyError:
            ap.error(f"unknown audit: {audit}")
    return 0 if ok else 1
