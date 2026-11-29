"""CLI: python3 -m zs_aeo_fix <plan|llms|jsonld> ..."""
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
    j = sub.add_parser("jsonld", help="schema.org JSON-LD from verified facts; a field without one is left out")
    j.add_argument("--facts", required=True, help='facts JSON: confirmed facts, optionally with a homefacts output under "homefacts"')
    j.add_argument("--homefacts", help='JSON from python3 -m zs_aeo homefacts (used when --facts has no "homefacts")')
    j.add_argument("--script", action="store_true", help='wrap in <script type="application/ld+json"> for pasting into a page')
    j.add_argument("--out", help="write here instead of stdout")
    a = ap.parse_args(argv)
    if a.cmd == "jsonld":
        return run_jsonld(ap, a)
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
