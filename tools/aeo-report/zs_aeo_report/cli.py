"""python3 -m zs_aeo_report check --subject <subject.json> --runs <derived run 1> <derived run 2> --out <dir> [--pdf]"""
import argparse

from . import check


def main(argv=None):
    ap = argparse.ArgumentParser(prog="zs_aeo_report", description="Build the free AI Visibility Check.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="build check.json, check.html and (with --pdf) check.pdf from two derived runs")
    c.add_argument("--subject", required=True, help="the subject file (<cell dir>/subjects/<subject>.json)")
    c.add_argument("--runs", nargs=2, required=True, metavar="DERIVED_RUN", help="the two derived run folders")
    c.add_argument("--out", required=True, help="the output folder, outside any git work tree")
    c.add_argument("--pdf", action="store_true", help="render check.pdf with agent-browser and require one page")
    c.add_argument("--named-homefacts", nargs="+", default=[], metavar="FILE",
                   help="up to 2 zs_aeo homefacts files, each with a `name`, for businesses the answers named")
    c.add_argument("--force", action="store_true", help="replace an existing check in --out")
    a = ap.parse_args(argv)
    return check.run(a.subject, a.runs, a.out, pdf=a.pdf, named_homefacts=a.named_homefacts, force=a.force)
