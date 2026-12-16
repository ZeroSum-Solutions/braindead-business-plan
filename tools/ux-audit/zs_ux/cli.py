"""CLI: python3 -m zs_ux audit <capture folder | site address> [--pages URL ...] [--out DIR]"""
import argparse
import json
import os
import sys

from . import audit as au


def main(argv=None):
    ap = argparse.ArgumentParser(prog="zs_ux")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit", help="run the UX checks on a shared capture (one is made if a site address is given)")
    a.add_argument("target", help="a capture folder, or a site address to capture first")
    a.add_argument("--pages", nargs="*", default=[])
    a.add_argument("--out", help="where to write audit.json (default: the capture's ux folder)")
    args = ap.parse_args(argv)
    from zs_capture import Capture, Missing, capture
    from zs_capture.capture import in_git
    try:
        cap = Capture.load(args.target) if os.path.isdir(args.target) else capture([args.target, *args.pages], ["ux"])
        out = args.out or os.path.join(cap.folder, "ux")
        repo = in_git(out if os.path.isdir(out) else os.path.dirname(os.path.abspath(out)) or ".")
        if repo:
            ap.error(f"--out is inside a git checkout ({repo}); audits of a site stay out of git")
        try:
            result = au.run(cap)
        except Missing as e:
            ap.error("the capture is not enough for the UX audit, so nothing was scored: " + "; ".join(e.gaps[:4])
                     + ". Top it up with: python3 -m zs_capture site <pages> --for ux --into " + cap.folder)
    except (ValueError, RuntimeError, OSError) as e:
        ap.error(str(e))
    os.makedirs(out, mode=0o700, exist_ok=True)
    with open(os.path.join(out, "audit.json"), "w") as f:
        json.dump(result, f, indent=1, ensure_ascii=False)
    print(f"{result['site']}: {result['score']}/100 ({result['band']}), {len(result['findings'])} to fix, {len(result['not_checked'])} not checked -> {out}/audit.json", file=sys.stderr)
    print(f"the page a person reads: python3 -m zs_fix report --ux {out} --out {os.path.join(cap.folder, 'report')}   (from tools/fix-engine)", file=sys.stderr)
    return 0
