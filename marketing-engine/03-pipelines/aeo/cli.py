"""engine aeo: AEO tracker, gap picker, answer pages, lint, evidence and claim checks (P09). See PIPELINE.md."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ORG_HELP = ("Organization JSON to use instead of the org.json beside pagebuild.py. Needs an explicit --out that is outside "
            "any git checkout, so client identity never lands in tracked files")
SUMMARY = "track AI answer visibility, pick gaps, build answer pages with evidence, lint them and check claims"


def register(parser) -> None:
    sub = parser.add_subparsers(dest="aeo_cmd", metavar="<command>")

    p = sub.add_parser("track", help="replay the 2026-11-19 baseline, or observe engines now")
    p.add_argument("--replay-baseline", action="store_true",
                   help="re-score the raw baseline captures; must reproduce 5/16 9/20 (Google AI Mode) and 0/16 1/20 (Perplexity)")
    p.add_argument("--drop", action="append", default=[], metavar="ENGINE",
                   help="replay without this engine (shows that a missing engine stays missing)")
    p.add_argument("--engines", default="chatgpt,claude,gemini,google_ai_mode",
                   help="live run: comma list of chatgpt,claude,gemini,google_ai_mode,perplexity")
    p.add_argument("--ui", action="append", default=[], metavar="ENGINE=FILE",
                   help="browser capture (raw JSON like the baseline) for a UI engine; without one the engine is recorded missing")
    p.add_argument("--prompts", help="comma list of prompt ids (default all 20)")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--record", action="store_true", help="append rows to the aeo_checks table (idempotent)")
    p.add_argument("--rehearsal", action="store_true", help="record to the rehearsal store only")
    p.add_argument("--out", help="output folder (default 07-outputs/acceptance-01/aeo)")
    p.add_argument("--now", help="ISO time to stamp the run (default: the clock)")
    p.add_argument("--run-id", help="stable id for the live run (default: from the time)")
    p.add_argument("--google-queue", action="store_true",
                   help="import google_ai_mode from the newest sealed own-site run in the evidence store (7 days before "
                        "--now); never waits for a drain; not with --ui google_ai_mode=FILE")
    p.set_defaults(func=cmd_track)

    p = sub.add_parser("own-site-enqueue",
                       help="queue one own-site Google AI Mode job (20 prompts) when <evidence root>/config/own-site-queue.json allows it")
    p.add_argument("--dry-run", action="store_true", help="print the gate state and the action; write nothing")
    p.add_argument("--today", help="Studio date YYYY-MM-DD, with --dry-run only (default: today in America/Los_Angeles)")
    p.set_defaults(func=cmd_own_site_enqueue)

    p = sub.add_parser("gaps", help="rank prompts by visibility gap and public evidence; pick pages (17 first)")
    p.add_argument("--out", help="folder for gaps.json")
    p.add_argument("--count", type=int, default=3)
    p.set_defaults(func=cmd_gaps)

    p = sub.add_parser("build", help="build index.html and schema.jsonld for every page, plus the local preview site")
    p.add_argument("--out", help="aeo output folder")
    p.add_argument("--preview-origin", default="http://aeo-preview.example:8099",
                   help="origin written into the local preview files (aeo.js refuses loopback names, so preview-check maps this name to 127.0.0.1)")
    p.add_argument("--org", help=ORG_HELP)
    p.set_defaults(func=cmd_build)

    p = sub.add_parser("lint", help="check pages: question headings, 40-60 word answers, JSON-LD, claims, banned words")
    p.add_argument("pages", nargs="*", help="page folders (default: every page under the output folder)")
    p.add_argument("--out", help="aeo output folder")
    p.add_argument("--require-tick", action="store_true", help="also fail while a person's tick is missing")
    p.add_argument("--json", action="store_true")
    p.add_argument("--org", help=ORG_HELP)
    p.set_defaults(func=cmd_lint)

    p = sub.add_parser("evidence-check", help="re-find every evidence quote in its stored snapshot and check the SHA-256")
    p.add_argument("--out", help="aeo output folder")
    p.set_defaults(func=cmd_evidence)

    p = sub.add_parser("claim-check", help="second-model claim check (Sol), and merge a Jev check from a file")
    p.add_argument("--out", help="aeo output folder")
    p.add_argument("--sol", action="store_true", help="run GPT-6.1 Sol through codex exec")
    p.add_argument("--jev-file", help="merge Jev verdicts (JSON written from the jev_evaluate calls)")
    p.add_argument("--write-jev-requests", action="store_true", help="write the Jev request file (claims with no answer yet) and stop")
    p.add_argument("--ingest-jev", help="raw Jev answers {slug: {claim_id: p}}; saved into --jev-file by claim fingerprint, then stop")
    p.add_argument("--rehearsal", action="store_true")
    p.set_defaults(func=cmd_claims)

    p = sub.add_parser("preview-check", help="serve the local preview and run `npx aeo.js@latest check`")
    p.add_argument("--out", help="aeo output folder")
    p.add_argument("--port", type=int, default=8099)
    p.add_argument("--min-score", type=int, default=90)
    p.set_defaults(func=cmd_preview)

    p = sub.add_parser("site-fixes", help="write the site-wide fixes (llms.txt, RSS, sitemap lastmod, entity text) with real URLs")
    p.add_argument("--out", help="aeo output folder")
    p.add_argument("--org", help=ORG_HELP)
    p.set_defaults(func=cmd_site_fixes)

    p = sub.add_parser("package", help="write review.json, rights.json, HUMAN-needed.json and manifest.json for the aeo output folder")
    p.add_argument("--out", help="aeo output folder")
    p.add_argument("--org", help=ORG_HELP)
    p.set_defaults(func=cmd_package)

    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])


def _root() -> Path:
    from _lib import paths
    return paths.engine_root()


def _out(args) -> Path:
    return Path(args.out) if getattr(args, "out", None) else _root() / "07-outputs" / "acceptance-01" / "aeo"


def _now(args) -> datetime:
    s = getattr(args, "now", None)
    if not s:
        return datetime.now(timezone.utc)
    t = datetime.fromisoformat(s.replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)   # a time with no zone is UTC, never a naive compare


def _write_jsonl(path: Path, rows: list[dict]) -> None:
    from _lib.atomic import atomic_write_text
    atomic_write_text(path, "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in rows))


# ---- track -------------------------------------------------------------------------------------
def _google_queue_usage(args) -> str | None:
    """A usage problem with --google-queue, or None."""
    if not args.google_queue:
        return None
    if args.replay_baseline:
        return "--google-queue is for a live run, not --replay-baseline"
    if any(item.partition("=")[0].strip() == "google_ai_mode" for item in args.ui):
        return "--google-queue imports google_ai_mode from the evidence store; do not also pass --ui google_ai_mode=FILE"
    if "google_ai_mode" not in [e.strip() for e in args.engines.split(",")]:
        return "--google-queue needs google_ai_mode in --engines"
    return None


def cmd_track(args) -> int:
    from _lib.atomic import atomic_write_json
    from aeo import tracker
    problem = _google_queue_usage(args)
    if problem:
        print(f"usage error: {problem}", file=sys.stderr)
        return 2
    out = _out(args)
    out.mkdir(parents=True, exist_ok=True)
    if args.replay_baseline:
        return _replay(args, out, tracker, atomic_write_json)
    return _live(args, out, tracker, atomic_write_json)


def _replay(args, out: Path, tracker, atomic_write_json) -> int:
    res = tracker.replay_baseline()
    obs = [o for o in res["observations"] if o["engine"] not in args.drop]
    summary = {k: v for k, v in res["summary"].items() if k not in args.drop}
    checks = tracker.check_expected(summary)
    demo_engines = list(tracker.EXPECTED) + ["chatgpt"]          # chatgpt was not part of the UI replay: stays missing
    observed = tracker.summarize_observations(obs, demo_engines)
    print("baseline replay (raw captures of 2026-11-19, strict scorer)")
    for c in checks:
        print(f"  {'PASS' if c['pass'] else 'FAIL'}  {c['engine']:<15} {c['metric']:<16} expected {c['expected']:<6} observed {c['observed']}")
    for eng in demo_engines:
        s = observed[eng]
        if s["state"] == "observed":
            print(f"  {eng:<15} observed {s['observed']} answers; category visible {s['category_visible']}; "
                  f"visible {s['visible']} cited {s['citation']} denial {s['denial']}")
        else:
            print(f"  {eng:<15} MISSING (observed 0): {s['note']}")
    ok = all(c["pass"] for c in checks)
    doc = {"kind": "baseline_replay", "baseline_date": "2026-11-19", "dropped": args.drop, "checks": checks,
           "summary_by_engine": observed, "all_pass": ok, "scorer": "tools/aeo zs_aeo.citation.score_answer (strict hostname match)"}
    name = "replay-baseline.json" if not args.drop else f"replay-baseline-drop-{'-'.join(args.drop)}.json"
    atomic_write_json(out / name, doc)
    if not args.drop:
        _write_jsonl(out / "observations-baseline.jsonl", obs)
        if args.record:
            print("recorded:", tracker.write_rows(obs, run_id="baseline-2026-11-19", rehearsal=args.rehearsal))
    print(f"wrote {out / name}")
    return 0 if ok else 1


def _live(args, out: Path, tracker, atomic_write_json) -> int:
    now = _now(args)
    run_id = args.run_id or now.strftime("run-%Y%m%dT%H%M%SZ")
    engines = [e.strip() for e in args.engines.split(",") if e.strip()]
    ui = {}
    for item in args.ui:
        eng, _, f = item.partition("=")
        ui[eng] = Path(f)
    ids = [int(x) for x in args.prompts.split(",")] if args.prompts else None
    obs = tracker.run_live(engines, now=now, ui_files=ui, prompt_ids=ids, workers=args.workers,
                           log=lambda m: print(m, flush=True), rehearsal=args.rehearsal,
                           google_queue=args.google_queue)
    summ = tracker.summarize_observations(obs, engines)
    for eng, s in summ.items():
        if s["state"] == "observed":
            print(f"  {eng:<15} observed {s['observed']}; category visible {s['category_visible']}; mentioned {s['mentioned']} "
                  f"linked {s['linked']} cited {s['citation']} denial {s['denial']}; not observed {s['not_observed']}")
        else:
            print(f"  {eng:<15} {s['state'].upper()} (observed 0): {s['note']}")
    _write_jsonl(out / "observations.jsonl", obs)
    atomic_write_json(out / "track-summary.json", {"run_id": run_id, "at": now.isoformat(), "engines": engines,
                                                    "summary": summ, "note": "ratios are over observed answers only"})
    if args.record:
        print("recorded:", tracker.write_rows(obs, run_id=run_id, rehearsal=args.rehearsal))
    print(f"wrote {out / 'observations.jsonl'} and track-summary.json")
    return 0


# ---- own site through the queue -----------------------------------------------------------------
def cmd_own_site_enqueue(args) -> int:
    from aeo import tracker
    if args.today:
        if not args.dry_run:                          # a real enqueue always uses the Studio clock: --today cannot open the gate
            print("usage error: --today needs --dry-run", file=sys.stderr)
            return 2
        today = tracker.strict_date(args.today)
        if today is None:
            print(f"usage error: --today must be YYYY-MM-DD, got {args.today!r}", file=sys.stderr)
            return 2
    else:
        today = tracker.studio_today()
    try:
        root = tracker.evidence_root()
    except Exception as exc:                          # a refused root (git repo, symlink): report, do not guess
        print(f"error: evidence root refused: {tracker._scrub(exc)}")
        return 1
    return tracker.own_site_enqueue(root, today=today, dry_run=args.dry_run, log=lambda m: print(m, flush=True))


# ---- gaps --------------------------------------------------------------------------------------
def cmd_gaps(args) -> int:
    from _lib.atomic import atomic_write_json
    from aeo import gaps
    r = gaps.rank()
    picks = r["picks"][:args.count]
    ids = [x["prompt_id"] for x in picks]
    print("rank  prompt  gap  strength  score  eligible  engines showing the brand")
    for i, row in enumerate(r["ranked"], 1):
        mark = "  <- page" if row["prompt_id"] in ids else ""
        print(f"{i:>4}  {row['prompt_id']:>6}  {row['gap']:>3}  {row['evidence_strength']:>8}  {row['score']:>5}  "
              f"{str(row['eligible']):<8}  {','.join(row['visible_on']) or '-'}{mark}")
    print(f"pages: {ids}")
    out = _out(args)
    out.mkdir(parents=True, exist_ok=True)
    atomic_write_json(out / "gaps.json", {**r, "picks": picks})
    return 0


# ---- build / lint / evidence / claims / preview / fixes ----------------------------------------
def _inside_checkout(path: Path) -> bool:
    p = path.resolve()
    return any((q / ".git").exists() for q in (p, *p.parents))


def _org(args) -> dict | None:
    """The Organization for this command: None means the shipped default. A custom one is loaded here and
    passed on explicitly; nothing is kept in the process afterwards."""
    from aeo import pagebuild
    given = getattr(args, "org", None)
    if given is None:
        return None
    if not getattr(args, "out", None):
        raise SystemExit("error: --org needs an explicit --out folder outside any git checkout")
    if _inside_checkout(Path(args.out)):
        raise SystemExit(f"error: --out {args.out} is inside a git checkout; --org output must not be tracked")
    try:
        return pagebuild.load_org(given)
    except pagebuild.PageError as exc:
        raise SystemExit(f"error: {exc}")


def cmd_build(args) -> int:
    org = _org(args)
    from aeo import build
    res = build.build_all(_out(args), preview_origin=args.preview_origin, org=org)
    for p in res["pages"]:
        print(f"built {p}")
    print(f"preview site: {res['preview']} ({res['files']} files)")
    return 0


def cmd_lint(args) -> int:
    org = _org(args)
    from aeo import lint
    out = _out(args)
    dirs = [Path(p) for p in args.pages] or lint.page_dirs(out)
    if not dirs:
        print("no pages found", file=sys.stderr)
        return 2
    results = [lint.lint_page(d, out_root=out, require_tick=args.require_tick, org=org) for d in dirs]
    if args.json:
        print(json.dumps(results, indent=1))
    else:
        for r in results:
            print(f"{'PASS' if r['pass'] else 'FAIL'}  {r['page']}  ({r['passed']}/{r['total']} checks; pending person ticks: {r['pending_ticks']})")
            for c in r["checks"]:
                if not c["pass"]:
                    print(f"      fail {c['check']}: {c['detail']}")
    from _lib.atomic import atomic_write_json
    if not args.pages:
        atomic_write_json(out / "lint.json", {"pages": results, "all_pass": all(r["pass"] for r in results)})
    return 0 if all(r["pass"] for r in results) else 1


def cmd_evidence(args) -> int:
    from aeo import lint
    out = _out(args)
    bad = 0
    for d in lint.page_dirs(out):
        res = lint.check_evidence(d, out)
        for e in res["entries"]:
            print(f"{'ok  ' if e['ok'] else 'FAIL'}  {d.name} {e['id']}  {e['url']}  {e['problem'] or ''}")
            bad += 0 if e["ok"] else 1
    print(f"evidence problems: {bad}")
    return 1 if bad else 0


def cmd_claims(args) -> int:
    from aeo import claimcheck
    if args.ingest_jev:
        import json
        n = claimcheck.ingest(_out(args), args.jev_file, json.loads(open(args.ingest_jev, encoding="utf-8").read()))
        print(f"saved {n} Jev answers into {args.jev_file}")
        return 0
    return claimcheck.run(_out(args), sol=args.sol, jev_file=args.jev_file, write_requests=args.write_jev_requests,
                          rehearsal=args.rehearsal)


def cmd_preview(args) -> int:
    from aeo import previewcheck
    res = previewcheck.run(_out(args), port=args.port, min_score=args.min_score)
    print(json.dumps({k: v for k, v in res.items() if k != "raw"}, indent=1))
    return 0 if res["pass"] else 1


def cmd_site_fixes(args) -> int:
    org = _org(args)
    from aeo import build
    res = build.site_fixes(_out(args), org=org)
    for f in res:
        print(f"wrote {f}")
    return 0


def cmd_package(a) -> int:
    from aeo import package
    _org(a)  # same guard: a custom org needs an --out outside any checkout
    out = Path(a.out) if getattr(a, "out", None) else _root() / "07-outputs" / "acceptance-01" / "aeo"
    print(json.dumps(package.run(_root(), out, org_file=Path(a.org) if getattr(a, "org", None) else None), indent=2))
    return 0
