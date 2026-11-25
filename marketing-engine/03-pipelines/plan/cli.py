"""engine plan: build and check the 66-day calendar (calendar.json, calendar.html, data/calendar.jsonl). See PIPELINE.md."""
from __future__ import annotations

import json
import sys
from pathlib import Path

SUMMARY = "build, check and render the 66-day content calendar (pillar, ZAB milestone, owner, status, weekly hours)"


def register(parser) -> None:
    sub = parser.add_subparsers(dest="plan_cmd", metavar="<command>")
    p = sub.add_parser("build", help="build calendar.json, calendar.html and data/calendar.jsonl")
    p.add_argument("--no-themes", action="store_true", help="skip the Opus theme step (ticket titles fill every later day)")
    p.add_argument("--fresh", action="store_true", help="ask Opus for themes again")
    p.set_defaults(func=cmd_build)
    p = sub.add_parser("check", help="verify calendar.json: 66 rows, key dates, milestones, hours 40/15/15")
    p.add_argument("path", nargs="?", help="calendar.json (default 07-outputs/acceptance-01/calendar.json)")
    p.set_defaults(func=cmd_check)
    p = sub.add_parser("brief", help="write the daily brief for one date (and post it to #agent-inbox with --post-card)")
    p.add_argument("--date", help="YYYY-MM-DD (default today)")
    p.add_argument("--out", help="output file (default 07-outputs/briefs/<date>.md)")
    p.add_argument("--post-card", action="store_true", help="post the brief to the internal #agent-inbox channel")
    p.set_defaults(func=cmd_brief)
    p = sub.add_parser("week", help="write the plan for the 7 days from a date, from the calendar and the unused events")
    p.add_argument("--from", dest="from_date", required=True, help="YYYY-MM-DD, usually a Monday")
    p.add_argument("--out", help="output folder (default 07-outputs/plans/<date>)")
    p.set_defaults(func=cmd_week)
    p = sub.add_parser("html", help="re-render calendar.html from calendar.json")
    p.set_defaults(func=cmd_html)
    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])


def _out(root: Path) -> Path:
    return root / "07-outputs" / "acceptance-01"


def cmd_build(args) -> int:
    from _lib import paths, runlog
    from _lib.data import Store
    from plan import build as B, render, themes
    root = paths.engine_root()
    doc = B.build(root)
    th: dict[int, str] = {}
    if not args.no_themes:
        cache = _out(root) / "week" / "_work" / "calendar-themes.json"
        if args.fresh and cache.exists():
            cache.unlink()
        try:
            with runlog.run("plan", "themes", store=Store(root)) as h:
                th = themes.make(root, doc["rows"], handle=h, cache=cache)
        except Exception as exc:                                    # noqa: BLE001 - themes are optional, say so and go on
            print(f"themes skipped: {type(exc).__name__}: {exc}", file=sys.stderr)
        if th:
            doc = B.build(root, themes=th)
    w = B.write(root, doc)
    render.write(_out(root) / "calendar.html", doc, root / "05-brand" / "brand.json", root / "05-brand" / "fonts")
    print(f"wrote {w['json']}\nwrote {_out(root) / 'calendar.html'}\nwrote {w['jsonl']}\n{len(doc['rows'])} rows, {len(th)} themes from Opus")
    return cmd_check(type("A", (), {"path": str(w["json"])})())


def cmd_check(args) -> int:
    from _lib import paths
    from plan import build as B
    root = paths.engine_root()
    p = Path(args.path) if args.path else _out(root) / "calendar.json"
    if not p.is_file():
        print(f"FAIL no calendar at {p}; run: bin/engine plan build", file=sys.stderr)
        return 1
    doc = json.loads(p.read_text("utf-8"))
    prob, ok = B.check(doc, B.load_keys(root))
    for line in ok:
        print(f"PASS {line}")
    for line in prob:
        print(f"FAIL {line}")
    print(f"calendar check: {'PASS' if not prob else 'FAIL'} ({len(doc.get('rows') or [])} rows in {p})")
    return 0 if not prob else 1


def cmd_html(args) -> int:
    from _lib import paths
    from plan import render
    root = paths.engine_root()
    doc = json.loads((_out(root) / "calendar.json").read_text("utf-8"))
    print(render.write(_out(root) / "calendar.html", doc, root / "05-brand" / "brand.json", root / "05-brand" / "fonts"))
    return 0


def cmd_brief(args) -> int:
    from datetime import date
    from _lib import paths
    from plan import brief
    root = paths.engine_root()
    try:
        d = date.fromisoformat(args.date) if args.date else date.today()
        print(brief.write_brief(root, d, out=Path(args.out) if args.out else None, post_card=args.post_card))
    except (ValueError, brief.BriefError) as exc:
        print(f"plan brief failed: {exc}", file=sys.stderr)
        return 1
    return 0


def cmd_week(args) -> int:
    from datetime import date
    from _lib import paths
    from plan import brief
    root = paths.engine_root()
    try:
        print(brief.write_week(root, date.fromisoformat(args.from_date), Path(args.out) if args.out else None))
    except (ValueError, brief.BriefError) as exc:
        print(f"plan week failed: {exc}", file=sys.stderr)
        return 1
    return 0
