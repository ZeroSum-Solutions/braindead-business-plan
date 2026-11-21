"""engine calendar: thin front door for the 66-day calendar. The logic lives in the plan pipeline (03-pipelines/plan).

This folder has no __init__.py on purpose: a package named `calendar` would shadow the standard library.
"""
from __future__ import annotations

SUMMARY = "check or build the 66-day calendar (same as engine plan)"


def register(parser) -> None:
    sub = parser.add_subparsers(dest="calendar_cmd", metavar="<command>")
    from plan import cli as plan_cli
    p = sub.add_parser("check", help="66 rows, Day 1 / Day 53 / Day 66 rows, milestones, hours 40/15/15")
    p.add_argument("path", nargs="?", help="calendar.json (default 07-outputs/acceptance-01/calendar.json)")
    p.set_defaults(func=plan_cli.cmd_check)
    p = sub.add_parser("build", help="build calendar.json, calendar.html and data/calendar.jsonl, then check")
    p.add_argument("--no-themes", action="store_true")
    p.add_argument("--fresh", action="store_true")
    p.set_defaults(func=plan_cli.cmd_build)
    p = sub.add_parser("html", help="re-render calendar.html")
    p.set_defaults(func=plan_cli.cmd_html)
    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
