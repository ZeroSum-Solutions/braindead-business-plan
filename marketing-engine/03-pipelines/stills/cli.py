"""engine stills: carousel and cover templates, render and audit, checks, Jev readbacks, the b-roll lane."""
from __future__ import annotations

import json
import sys

SUMMARY = "carousel and cover stills: build, check, Jev readback, and the Higgsfield b-roll lane"


def _print(obj) -> None:
    print(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False))


def cmd_build(a) -> int:
    from stills import build
    try:
        _print(build.build())
    except build.BuildRefused as exc:
        print(f"engine stills build: refused: {exc}", file=sys.stderr)
        return 1
    return 0


def cmd_check(a) -> int:
    from stills import check
    res = check.run_check(jev=not a.no_jev)
    print(json.dumps(res, indent=2) if a.json else check.render_text(res))
    return 0 if res["ok"] else 1


def cmd_jev(a) -> int:
    from stills import jevcheck, build, check
    ev = jevcheck.run()
    _print({"passed": ev["passed"], "covers": {n: {v: {"read": r["read"], "p": r["probability"], "passed": r["passed"]}
                                                  for v, r in c["readback"].items()} for n, c in ev["covers"].items()},
            "control": ev["control"], "alt": {n: a_["probability"] for n, a_ in ev["alt"].items()}})
    return 0 if ev["passed"] else 1


def cmd_manifest(a) -> int:
    from stills import jevcheck
    print(jevcheck.rewrite_manifest())
    return 0


def cmd_broll_cost(a) -> int:
    from stills import broll
    probs = broll.prompt_problems(broll.PROMPT)
    if probs:
        print("\n".join(probs), file=sys.stderr)
        return 1
    c = broll.cost()
    _print({"credits": c["credits"], "output": c["output"], "command": c["command"],
            "budget": broll.budget_mod.summary(broll.default_store())})
    return 0


def cmd_broll_run(a) -> int:
    from stills import broll
    try:
        res = broll.run(name=a.name)
    except broll.BrollError as exc:
        print(f"engine stills broll: {exc}", file=sys.stderr)
        return 1
    _print(res)
    return 0 if res["jev_passed"] else 1


def cmd_broll_status(a) -> int:
    from stills import broll
    try:
        _print(broll.status(name=a.name))
    except broll.BrollError as exc:
        print(f"engine stills broll: {exc}", file=sys.stderr)
        return 1
    return 0


def cmd_broll_reconcile(a) -> int:
    from stills import broll
    try:
        _print(broll.reconcile(name=a.name, retry_create=a.retry_create))
    except broll.BrollError as exc:
        print(f"engine stills broll: {exc}", file=sys.stderr)
        return 1
    return 0


def register(parser) -> None:
    sub = parser.add_subparsers(dest="scmd", metavar="<command>")
    p = sub.add_parser("build", help="story beat -> sources, PNGs, audit, alt.json, manifest")
    p.set_defaults(func=cmd_build)
    p = sub.add_parser("check", help="acceptance gates: words, size, hook, question, title zone, copy, numbers, alt, Jev")
    p.add_argument("--no-jev", action="store_true", help="skip the Jev evidence gate")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_check)
    p = sub.add_parser("jev", help="Jev reads each cover title back at 180x320 and 160 px; Jev judges every alt text")
    p.set_defaults(func=cmd_jev)
    p = sub.add_parser("manifest", help="rewrite manifest.json so it lists jev.json and the readback variants")
    p.set_defaults(func=cmd_manifest)
    p = sub.add_parser("broll", help="Higgsfield b-roll lane: cost, run, status")
    bs = p.add_subparsers(dest="bcmd", metavar="<broll command>")
    q = bs.add_parser("cost", help="run `higgsfield generate cost` (free) and show the caps")
    q.set_defaults(func=cmd_broll_cost)
    q = bs.add_parser("run", help="cost -> reserve credits -> create (no wait) -> bind job id -> wait -> download -> Jev frames + audio check -> manifest")
    q.add_argument("--name", default="broll-01")
    q.set_defaults(func=cmd_broll_run)
    q = bs.add_parser("reconcile", help="after a crash inside create: bind the job Higgsfield holds for this clip (books nothing)")
    q.add_argument("--name", default="broll-01")
    q.add_argument("--retry-create", action="store_true", help="only when Higgsfield lists no job: allow the next run to create it")
    q.set_defaults(func=cmd_broll_reconcile)
    q = bs.add_parser("status", help="what exists for a clip, and the budget")
    q.add_argument("--name", default="broll-01")
    q.set_defaults(func=cmd_broll_status)
    p.set_defaults(func=lambda a: (p.print_help(), 0)[1])
