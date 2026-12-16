"""CLI: python3 -m zs_ui audit <capture folder | site address> [--pages URL ...] [--out DIR]"""
import argparse
import json
import os
import sys

from . import audit as au


def main(argv=None):
    ap = argparse.ArgumentParser(prog="zs_ui")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit", help="run the UI checks on a shared capture (one is made if a site address is given)")
    a.add_argument("target", help="a capture folder, or a site address to capture first")
    a.add_argument("--pages", nargs="*", default=[], help="more page addresses to capture with the site")
    a.add_argument("--out", help="where to write audit.json (default: the capture's ui folder)")
    args = ap.parse_args(argv)
    from zs_capture import Capture, Missing, capture
    from zs_capture.capture import in_git
    try:
        if os.path.isdir(args.target):
            cap = Capture.load(args.target)
        else:
            cap = capture([args.target, *args.pages], ["ui"])
        out = args.out or os.path.join(cap.folder, "ui")
        repo = in_git(out if os.path.isdir(out) else os.path.dirname(os.path.abspath(out)) or ".")
        if repo:
            ap.error(f"--out is inside a git checkout ({repo}); audits of a site stay out of git")
        try:
            result = au.run(cap)
        except Missing as e:
            ap.error("the capture is not enough for the UI audit, so nothing was scored: " + "; ".join(e.gaps[:4])
                     + (f"; and {len(e.gaps) - 4} more" if len(e.gaps) > 4 else "") + ". Top it up with: python3 -m zs_capture site <pages> --for ui --into "
                     + cap.folder)
    except (ValueError, RuntimeError, OSError) as e:
        ap.error(str(e))
    os.makedirs(out, mode=0o700, exist_ok=True)
    with open(os.path.join(out, "audit.json"), "w") as f:
        json.dump(result, f, indent=1, ensure_ascii=False)
    print(f"{result['site']}: {result['score']}/100 ({result['band']}), {len(result['findings'])} to fix, "
          f"{len(result['not_checked'])} not checked -> {out}/audit.json", file=sys.stderr)
    print(f"the page a person reads: python3 -m zs_fix report --ui {out} --out {os.path.join(cap.folder, 'report')}   (from tools/fix-engine)", file=sys.stderr)
    return 0
