"""CLI: python3 -m zs_aeo_fix <plan|llms> ..."""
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


def main(argv=None):
    ap = argparse.ArgumentParser(prog="zs_aeo_fix")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan", help="fix sprint work order (markdown) from an audit and tracking runs")
    p.add_argument("--audit", required=True, help="JSON from python3 -m zs_aeo audit")
    p.add_argument("--track", action="append", default=[], help="JSON from zs_aeo track or import-ui (repeatable)")
    p.add_argument("--name", default="", help="business name for the heading")
    p.add_argument("--out", help="write here instead of stdout")
    l = sub.add_parser("llms", help="draft /llms.txt from the live sitemap")
    l.add_argument("--url", required=True)
    l.add_argument("--name", required=True)
    l.add_argument("--audit", help="audit JSON: pages it found not live are left out of the draft")
    l.add_argument("--out", help="write here instead of stdout")
    a = ap.parse_args(argv)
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
            text = work_order(audit, tracks, a.name)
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
