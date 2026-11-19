"""engine intel: outlier scan, hooks, signals, trends and keywords (P03). See PIPELINE.md."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

SUMMARY = "scan watchlist creators for outliers, harvest typed hooks, signals, trends and keywords (public data only)"


def register(parser) -> None:
    sub = parser.add_subparsers(dest="intel_cmd", metavar="<command>")

    p = sub.add_parser("run", help="scan, score, harvest and write rows plus observations.jsonl")
    p.add_argument("--out", help="output folder (default 07-outputs/acceptance-01/intel)")
    p.add_argument("--include-proposed", action="store_true",
                   help="also scan creators a person has not approved yet (the manifest says so)")
    p.add_argument("--rehearsal", action="store_true", help="write rehearsal rows, never live rows")
    p.add_argument("--now", help="ISO time to use as now (default: the clock)")
    p.add_argument("--skip-transcripts", action="store_true")
    p.add_argument("--skip-models", action="store_true", help="no Jev or Claude calls; heuristic hook types only")
    p.add_argument("--skip-web", action="store_true", help="creators only: no signals, trends or keywords")
    p.add_argument("--limit-creators", type=int)
    p.add_argument("--max-transcripts", type=int, default=90)
    p.add_argument("--feeds-dir", help="read <channel_id>.xml from this folder instead of YouTube (fixtures)")
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("verify-planted", help="push a planted outlier and planted fakes through the real scan code")
    p.add_argument("--out", help="write the JSON result here (default <out>/planted-test.json)")
    p.set_defaults(func=cmd_planted)

    p = sub.add_parser("stats", help="count live rows and check every row has a source URL and rights note")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_stats)

    p = sub.add_parser("outliers", help="print the top outliers from the last scan")
    p.add_argument("--top", type=int, default=15)
    p.set_defaults(func=cmd_outliers)

    p = sub.add_parser("watchlist", help="list, request or collect a person's approval of the creator watchlist")
    p.add_argument("action", choices=("list", "request", "approve"),
                   help="request posts the card to #agent-inbox; approve reads the Slack thread and applies a person's reply")
    p.add_argument("--handles", help="comma list; default all proposed with a channel id")
    p.set_defaults(func=cmd_watchlist)

    p = sub.add_parser("inbox", help="file items from data/inbox.txt (creators, links, hooks, ideas)")
    p.add_argument("--file")
    p.add_argument("--rehearsal", action="store_true")
    p.set_defaults(func=cmd_inbox)

    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])


def _root() -> Path:
    from _lib import paths
    return paths.engine_root()


def _out(args) -> Path:
    return Path(args.out) if getattr(args, "out", None) else _root() / "07-outputs" / "acceptance-01" / "intel"


def cmd_run(args) -> int:
    from intel import runner
    now = datetime.fromisoformat(args.now.replace("Z", "+00:00")) if args.now else datetime.now(timezone.utc)
    cfg = runner.RunConfig(out_dir=_out(args), now=now, include_proposed=args.include_proposed, rehearsal=args.rehearsal,
                           skip_transcripts=args.skip_transcripts, skip_models=args.skip_models, skip_web=args.skip_web,
                           max_transcripts=args.max_transcripts, limit_creators=args.limit_creators,
                           feeds_dir=Path(args.feeds_dir) if args.feeds_dir else None)
    res = runner.run(cfg, log=lambda m: print(m, flush=True))
    print(json.dumps({"run_id": res["run_id"], "rows_written": res["written"], "outliers": res["outliers"],
                      "uploads": res["uploads"], "notes": res["notes"]}, indent=1))
    return 0


def cmd_planted(args) -> int:
    from intel import planted
    r = planted.run_planted()
    out = Path(args.out) if args.out else _out(args) / "planted-test.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    from _lib.atomic import atomic_write_json
    atomic_write_json(out, r)
    for c in r["cases"]:
        print(f"{'PASS' if c['pass'] else 'FAIL'}  {c['case']:<22} outlier={c['found_as_outlier']!s:<5} tier={c['tier']:<12} "
              f"ratio={c['ratio']}  {c['proves']}")
    for k, v in r["trend_cases"].items():
        print(f"{'PASS' if v['pass'] else 'FAIL'}  trend:{k:<30} {v}")
    print(f"planted outlier found: {r['planted_outlier_found']}; fakes rejected: {r['fakes_rejected']}/{r['fakes_total']}; wrote {out}")
    return 0 if r["all_pass"] else 1


def stats_doc(store=None) -> dict:
    from _lib.data import default_store
    store = store or default_store()
    doc: dict = {}
    for t in ("outliers", "hooks", "signals", "keywords", "trends", "creators", "ideas"):
        rows = store.current(t)
        bad = [r["id"] for r in rows if not r.get("source_url") or not r.get("rights_note")]
        doc[t] = {"rows": len(rows), "missing_source_or_rights": len(bad)}
    o = store.current("outliers")
    doc["outliers"]["snapshots"] = len(o)                       # one row per post per measurement day
    doc["outliers"]["distinct_posts"] = len({r["post_url"] for r in o})
    doc["outliers"]["by_tier"] = {t: sum(1 for r in o if r.get("tier") == t) for t in ("exceptional", "notable")}
    h = store.current("hooks")
    doc["hooks"]["typed"] = sum(1 for r in h if r.get("hook_type"))
    doc["hooks"]["by_type"] = {t: sum(1 for r in h if r.get("hook_type") == t) for t in sorted({r.get("hook_type") for r in h if r.get("hook_type")})}
    doc["hooks"]["distinct_texts"] = len({r["text"] for r in h})
    s = store.current("signals")
    doc["signals"]["distinct_urls"] = len({r["url"] for r in s})
    doc["signals"]["distinct_origins"] = len({r.get("origin_domain") for r in s})
    k = store.current("keywords")
    doc["keywords"]["by_kind"] = {x: sum(1 for r in k if r["kind"] == x) for x in ("question", "rising", "aeo")}
    doc["keywords"]["distinct_terms"] = len({r["term"] for r in k})
    doc["trends"]["promoted"] = sum(1 for r in store.current("trends") if r["status"] == "promoted")
    doc["creators"]["by_status"] = {x: sum(1 for r in store.current("creators") if r["status"] == x) for x in ("proposed", "active", "paused")}
    return doc


def cmd_stats(args) -> int:
    d = stats_doc()
    if args.json:
        print(json.dumps(d, indent=1, sort_keys=True))
    else:
        for t, v in d.items():
            print(f"{t:<9} {json.dumps(v, sort_keys=True)}")
    return 0


def cmd_outliers(args) -> int:
    from _lib.data import default_store
    rows = sorted(default_store().current("outliers"), key=lambda r: -(r.get("outlier_score") or 0))[:args.top]
    for r in rows:
        print(f"{r['outlier_score']:>7}x {r['tier']:<11} {r['views']:>9,} v  {r['data'].get('creator', '?'):<22} {r['hook_text'][:70]}  {r['post_url']}")
    return 0


def cmd_watchlist(args, reader=None, poster=None) -> int:
    from _lib.data import default_store
    from gate import identity
    from intel import approval
    store = default_store()
    rows = [r for r in store.current("creators") if r["platform"] == "youtube"]
    if args.action == "list":
        for r in rows:
            d = r.get("data") or {}
            print(f"{r['status']:<9} {r['handle']:<20} added_by={r['added_by']:<12} approved_by={d.get('approved_by') or '-':<8} {r['url']}")
        print(f"{len(rows)} creators; proposed {sum(1 for r in rows if r['status'] == 'proposed')}")
        return 0
    want = {h.strip() for h in args.handles.split(",")} if args.handles else None
    if args.action == "request":
        entries, missing = approval.proposed_entries(rows, want)
        if not entries:
            print("refused: no proposed creator with a channel id to approve", file=sys.stderr)
            return 2
        digest = approval.list_digest(entries)
        rec = approval.post_request(entries, digest, missing, poster=poster)
        _write_c1_waiting(rec, len(entries), len(missing))
        print(f"posted the approval card (ts {rec['ts']}); a person replies `approve {digest}` in that thread")
        return 0
    path = approval.request_path()
    if not path.exists():
        print("refused: no approval request on record; run `engine intel watchlist request` first", file=sys.stderr)
        return 2
    req = json.loads(path.read_text(encoding="utf-8"))
    people = identity.load()
    got, why = approval.find_approval(req, people, reader=reader)
    if got is None:
        print(f"not approved: {why}", file=sys.stderr)
        return 3
    entries, _missing = approval.proposed_entries(rows, set(req["handles"]))
    if approval.list_digest(entries) != req["digest"] or len(entries) != len(req["handles"]):
        print("refused: the proposed list changed after the card was posted; run `watchlist request` again", file=sys.stderr)
        return 3
    n = approval.apply_approval(store, req, got, rows)
    _write_c1_waiting(req, n, 0, approved_by=got["person"], approval_ts=got["ts"])
    print(f"approved {n} creators by {got['person']} (Slack thread reply ts {got['ts']}, list {req['digest']})")
    return 0


def _write_c1_waiting(req: dict, n: int, missing: int, approved_by: str | None = None, approval_ts: str | None = None) -> None:
    out = _root() / "07-outputs" / "acceptance-01" / "intel"
    if not out.exists():
        return
    doc = {"rubric": "C1", "status": "approved_by_person" if approved_by else "waiting_on_person",
           "human_step": "reply `approve %s` in the Slack #agent-inbox thread (card ts %s)" % (req["digest"], req["ts"]),
           "creators_in_list": n, "creators_without_channel_id": missing, "list_digest": req["digest"],
           "request": {"channel": req["channel"], "ts": req["ts"], "posted_at": req.get("posted_at")},
           "approve_command": "bin/engine intel watchlist approve   (reads the thread; takes no --by and no --ref)",
           "proposal": "07-outputs/acceptance-01/intel/watchlist-proposal.md",
           "note": "A placeholder until a person replies in the thread. No agent writes the approval; a typed name is not accepted.",
           "recorded_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    if approved_by:
        doc["approved_by"], doc["approval_ts"] = approved_by, approval_ts
        doc["note"] = "A person's Slack reply was read back and verified by gate.identity."
    (out / "c1-waiting.json").write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")


def cmd_inbox(args) -> int:
    from _lib import runlog
    from _lib.data import default_store
    from intel import inbox
    f = Path(args.file) if args.file else _root() / "data" / "inbox.txt"
    if not f.exists():
        print(f"{f}: no inbox file; nothing to file")
        return 0
    store = default_store()
    with runlog.run("intel", "inbox", store=store, rehearsal=args.rehearsal) as h:
        from intel import sources
        res = inbox.route(f.read_text(encoding="utf-8").splitlines(), store, handle=h, rehearsal=args.rehearsal, fetch=sources.http_get)
    print(json.dumps(res, indent=1))
    return 0
