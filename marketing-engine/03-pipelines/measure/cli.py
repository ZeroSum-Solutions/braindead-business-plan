"""engine measure: import platform numbers, close the windows, check the data. See PIPELINE.md."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

SUMMARY = ("collect free public post numbers at 24h, 48h and 7d, import platform exports, record a hand-published post, "
           "keep every reading's source, window and timezone; replay rehearsal data")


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

    p = sub.add_parser("run", help="the scheduled step: read the free public numbers of every post with a window open now, "
                                   "write a capture request where a platform blocks the read, close the windows that passed")
    p.add_argument("--due", action="store_true", help="only windows that are open or have closed by now (the default and only mode)")
    p.add_argument("--rehearsal", action="store_true", help="work on the rehearsal tables (never fetches anything)")
    p.add_argument("--no-fetch", action="store_true", help="do not read public pages; only close windows and settle requests")
    p.add_argument("--notify", action="store_true", help="post each new capture request to the internal #agent-inbox channel (zs-slack)")
    p.add_argument("--now", help="ISO time to use as now (default: the clock)")
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("fetch", help="read-only probe: print the public numbers of one post URL, store nothing")
    p.add_argument("url")
    p.set_defaults(func=cmd_fetch)

    p = sub.add_parser("post-receipt", help="record that an approved, handed-off post was published by hand: join it to its approval, "
                                            "files, asset versions, account, URL, time and creative fields")
    p.add_argument("--approval", required=True, help="the consumed approval id (apr_...) or the first 12+ hex of its digest")
    p.add_argument("--url", required=True, help="the public URL of the post (canonical post URL, not a short link)")
    p.add_argument("--posted-at", required=True, help="when it went public, timezone-aware (2026-11-20T18:00:00Z)")
    p.add_argument("--posted-by", required=True, help="the person who published it")
    p.add_argument("--spec-id", help="fallback when the approved bytes do not join to a spec on their own (recorded as person-supplied)")
    p.add_argument("--native-id", action="append", default=[], help="another platform id the post is known by (repeatable)")
    p.add_argument("--rehearsal", action="store_true", help="write to the rehearsal tables")
    p.add_argument("--dry-run", action="store_true", help="check and print the joined record, write nothing")
    p.add_argument("--now", help="ISO time to use as now (default: the clock)")
    p.set_defaults(func=cmd_post_receipt)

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
    """The scheduled step. Run it at least every 4 hours: the 24h and 48h windows accept a reading only 6h wide and the 7d window 12h.
    1. read the free public numbers (yt-dlp metadata) of every live post whose window is open and holds no reading yet;
    2. write ONE capture request for Devin where the platform blocks a script (TikTok, Instagram);
    3. write the missed-window row for every window that closed with no in-window reading, and settle the requests."""
    from _lib import runlog
    from _lib.data import default_store
    from measure import collect, fixtures, store as mstore
    store, now = default_store(), _now(args)
    fetch = not args.no_fetch and not args.rehearsal
    notify = collect.slack_notifier() if args.notify else None
    with runlog.run("measure", "run-due", store=store, rehearsal=args.rehearsal) as h:
        col = (collect.collect_due(store, now, run_id=h.run_id, notify=notify) if fetch
               else {"attempted": 0, "stored": 0, "blocked": [], "failed": [], "capture_requests": [], "skipped": [],
                     "settled_requests": []})
        r = mstore.close_windows(store, rehearsal=args.rehearsal, now=now)
        if not args.rehearsal:
            col["settled_requests"] = col["settled_requests"] + collect.settle_requests(store, now)
        s = mstore.snapshots(store, rehearsal=args.rehearsal, now=now)
    counts: dict[str, int] = {}
    for wins in s.values():
        for w in wins.values():
            counts[w["state"]] = counts.get(w["state"], 0) + 1
    out = {"fetched": fetch, "attempted": col["attempted"], "stored": col["stored"], "blocked": col["blocked"],
           "failed": col["failed"], "skipped": col["skipped"], "settled_requests": col["settled_requests"],
           "capture_requests": [{k: c[k] for k in ("post", "window", "closes_at", "path")} for c in col["capture_requests"]],
           "missed_rows_written": r["placeholders"], "windows_by_state": counts, "posts": len(s),
           "needs_export": counts.get("missed", 0) + counts.get("open", 0),
           "invalid_publication_times": r["invalid_posts"], "cadence": "run every 4 hours or less"}
    if not args.rehearsal:
        out["fixture_rows_left_out"] = {k: len(v) for k, v in fixtures.excluded(store).items()}
    print(json.dumps(out, indent=1, sort_keys=True))
    for c in col["capture_requests"]:
        print("\n" + c["ask"])
    return 0


def cmd_fetch(args) -> int:
    from measure import collect
    from measure.windows import iso
    try:
        parsed = collect.parse_post_url(args.url)
        if parsed is None:
            print(f"{args.url!r} names no single public post", file=sys.stderr)
            return 2
        meta = collect.fetch_metadata(args.url)
    except collect.FetchError as e:
        print(json.dumps({"ok": False, "kind": e.kind, "message": e.message}, indent=1))
        return 1
    r = collect.reading_from_metadata(meta, platform=parsed[0], native_id=parsed[1], captured_at=iso(datetime.now(timezone.utc)))
    print(json.dumps({"ok": True, "platform": r.platform, "native_id": r.native_id, "captured_at": r.captured_at, "source": r.source,
                      "values": r.values, "extra": r.extra, "unavailable": r.unavailable}, indent=1, sort_keys=True, default=str))
    return 0


def cmd_post_receipt(args) -> int:
    from _lib import runlog
    from _lib.data import default_store
    from measure import receipt
    store = default_store()
    kw = dict(approval=args.approval, url=args.url, posted_at=args.posted_at, posted_by=args.posted_by, rehearsal=args.rehearsal,
              spec_id=args.spec_id, extra_native_ids=args.native_id, now=_now(args))
    try:
        if args.dry_run:
            b = receipt.build(store, **kw)
            print(json.dumps({"dry_run": True, "would_write": b["row"], "spec": b["spec"]["id"], "warnings": b["warnings"]}, indent=1, sort_keys=True))
            return 0
        with runlog.run("measure", "post-receipt", store=store, rehearsal=args.rehearsal):
            out = receipt.record(store, **kw)
    except receipt.ReceiptRefused as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 1
    print(json.dumps(out, indent=1, sort_keys=True))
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
