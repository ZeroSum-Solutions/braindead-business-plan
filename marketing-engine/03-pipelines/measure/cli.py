"""engine measure: import platform numbers, close the windows, check the data. See PIPELINE.md."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

SUMMARY = "import post metrics at 24h, 48h and 7d, keep every reading's source, window and timezone; replay rehearsal data"


def register(parser) -> None:
    sub = parser.add_subparsers(dest="measure_cmd", metavar="<command>")

    p = sub.add_parser("import", help="import a platform export, or replay the rehearsal set")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--replay", action="store_true", help="load the rehearsal replay (24 posts, three snapshots each) into the rehearsal tables")
    g.add_argument("--file", help="a platform export file (needs --kind)")
    p.add_argument("--kind", choices=["ig_graph_insights", "youtube_analytics", "tiktok_studio_csv", "manual_screenshot"], help="export format of --file")
    p.add_argument("--captured-at", help="ISO time the export was taken (CSV exports carry none)")
    p.add_argument("--timezone", help="timezone of the numbers (IANA name or UTC)")
    p.add_argument("--rehearsal", action="store_true", help="write rehearsal rows (always on with --replay)")
    p.set_defaults(func=cmd_import)

    p = sub.add_parser("close-windows", help="write a missed-window row for every closed window with no in-window read")
    p.add_argument("--rehearsal", action="store_true")
    p.add_argument("--now", help="ISO time to use as now (default: the clock)")
    p.set_defaults(func=cmd_close)

    p = sub.add_parser("run", help="the scheduled daily step: close every window that is now due, then report what still needs a platform export")
    p.add_argument("--due", action="store_true", help="only windows that have closed by now (the default and only mode)")
    p.add_argument("--rehearsal", action="store_true")
    p.add_argument("--now", help="ISO time to use as now (default: the clock)")
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("status", help="per post and window: ok, missed, disputed or open")
    p.add_argument("--rehearsal", action="store_true")
    p.add_argument("--now")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("verify", help="the H1 checks on the stored data (exit 1 on any failure)")
    p.add_argument("--rehearsal", action="store_true", help="check the rehearsal tables (the only data before launch)")
    p.add_argument("--now")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_verify)

    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])


def _now(args) -> datetime:
    if getattr(args, "now", None):
        from measure.windows import parse_ts
        try:
            return parse_ts(args.now)
        except ValueError as e:
            raise SystemExit(f"--now: {e} (write it as 2026-11-19T09:00:00Z)")
    return datetime.now(timezone.utc)


def cmd_import(args) -> int:
    from _lib import runlog
    from _lib.data import default_store
    store = default_store()
    if args.replay:
        from measure import replay
        with runlog.run("measure", "import-replay", store=store, rehearsal=True) as h:
            t = replay.run(store, run_id=h.run_id, log=lambda m: print(m, flush=True))
        print(json.dumps({"label": t["label"], "files": t["files"], "readings": t["readings"], "written": t["written"],
                          "deduped": t["deduped"], "disputed": t["disputed"], "stray": t["stray"], "missed_rows": t["placeholders"],
                          "by_window": t["by_window"], "orphans": t["orphans"], "parse_errors": t["errors"]}, indent=1))
        for k in ("dedupe_examples", "dispute_examples", "stray_examples", "placeholder_examples"):
            for e in t.get(k, [])[:2]:
                print(f"  {k[:-9]}: {json.dumps(e)}")
        return 0 if not t["orphans"] and not t["errors"] else 1
    if not args.kind:
        print("--file needs --kind", file=sys.stderr)
        return 2
    from measure import store as mstore
    from measure.parsers import parse_file
    text = Path(args.file).read_text(encoding="utf-8")
    readings, errs = parse_file(args.kind, text, captured_at=args.captured_at, timezone=args.timezone, origin=Path(args.file).name,
                                allow_fixture=args.rehearsal)
    with runlog.run("measure", "import", store=store, rehearsal=args.rehearsal) as h:
        rep = mstore.ingest(store, readings, rehearsal=args.rehearsal, run_id=h.run_id)
    print(json.dumps({k: rep[k] for k in ("readings", "written", "deduped", "disputed", "stray", "by_window", "orphans")}
                     | {"parse_errors": errs}, indent=1))
    return 0 if not errs and not rep["orphans"] else 1


def cmd_close(args) -> int:
    from _lib.data import default_store
    from measure import store as mstore
    r = mstore.close_windows(default_store(), rehearsal=args.rehearsal, now=_now(args))
    print(json.dumps({"missed_rows_written": r["placeholders"], "examples": r["examples"][:3],
                      "invalid_publication_times": r["invalid_posts"]}, indent=1))
    return 0


def cmd_run(args) -> int:
    """Platforms give no numbers to a script (no API key before launch): a person drops an export and runs `measure import`.
    This step does the part a schedule can do: write the missed-window row for every window that closed with no
    in-window reading, and say which windows are open or missed so the Monday review knows what it can trust."""
    from _lib import runlog
    from _lib.data import default_store
    from measure import store as mstore
    store, now = default_store(), _now(args)
    with runlog.run("measure", "run-due", store=store, rehearsal=args.rehearsal):
        r = mstore.close_windows(store, rehearsal=args.rehearsal, now=now)
        s = mstore.snapshots(store, rehearsal=args.rehearsal, now=now)
    counts: dict[str, int] = {}
    for wins in s.values():
        for w in wins.values():
            counts[w["state"]] = counts.get(w["state"], 0) + 1
    print(json.dumps({"missed_rows_written": r["placeholders"], "windows_by_state": counts, "posts": len(s),
                      "needs_export": counts.get("missed", 0) + counts.get("open", 0),
                      "invalid_publication_times": r["invalid_posts"]}, indent=1, sort_keys=True))
    return 0


def cmd_status(args) -> int:
    from _lib.data import default_store
    from measure import store as mstore
    s = mstore.snapshots(default_store(), rehearsal=args.rehearsal, now=_now(args))
    counts: dict[str, int] = {}
    for post, wins in s.items():
        print(post + "  " + "  ".join(f"{w}:{wins[w]['state']}" for w in ("24h", "48h", "7d") if w in wins))
        for w in wins.values():
            counts[w["state"]] = counts.get(w["state"], 0) + 1
    print("totals:", json.dumps(counts, sort_keys=True))
    return 0


def cmd_verify(args) -> int:
    from _lib.data import default_store
    from measure.verify import run_h1
    r = run_h1(default_store(), rehearsal=args.rehearsal, now=_now(args) if args.now else None)
    if args.json:
        print(json.dumps(r, indent=1))
    else:
        for c in r["checks"]:
            print(("PASS " if c["ok"] else "FAIL ") + c["name"] + "\n     " + c["detail"])
        print("H1", "PASS" if r["ok"] else "FAIL")
    return 0 if r["ok"] else 1
