"""engine learn: the Monday review, the dashboard, and the checks on both. See PIPELINE.md."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

SUMMARY = "learn from the numbers: lift, winners and losers, the Monday review, the weekly dashboard, a SQL spot check"
REH_RIGHTS = "internal_rehearsal: computed from synthetic rehearsal rows; no third-party material, nothing is publishable"


def register(parser) -> None:
    sub = parser.add_subparsers(dest="learn_cmd", metavar="<command>")

    def common(p, out=True):
        p.add_argument("--now", help="ISO time to use as now (default: the clock)")
        if out:
            p.add_argument("--out", help="output folder (default: 07-outputs/acceptance-01/learning with --rehearsal, else 07-outputs/learning/<week>)")

    p = sub.add_parser("review", help="write monday.md: winners, losers, one experiment with a stop rule, three proposed changes")
    p.add_argument("--rehearsal", action="store_true", help="review the rehearsal posts (the only data before launch)")
    p.add_argument("--no-record", action="store_true", help="do not write the experiments and reviews rows")
    common(p)
    p.set_defaults(func=cmd_review)

    p = sub.add_parser("dashboard", help="write dashboard.html and dashboard.json (business measures first, rehearsal view labelled)")
    common(p)
    p.set_defaults(func=cmd_dashboard)

    p = sub.add_parser("spotcheck", help="rebuild engine.sqlite and compare every dashboard figure with its SQL")
    p.add_argument("--no-rebuild", action="store_true")
    common(p)
    p.set_defaults(func=cmd_spot)

    p = sub.add_parser("verify", help="the H2 checks on the written files (exit 1 on any failure)")
    p.add_argument("--no-spot", action="store_true")
    p.add_argument("--json", action="store_true")
    common(p)
    p.set_defaults(func=cmd_verify)

    p = sub.add_parser("build", help="review, dashboard and verify in one run, with a manifest and rights file")
    p.add_argument("--rehearsal", action="store_true")
    common(p)
    p.set_defaults(func=cmd_build)
    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])


def _now(a) -> datetime:
    if getattr(a, "now", None):
        from measure.windows import parse_ts
        try:
            return parse_ts(a.now)
        except ValueError as e:
            raise SystemExit(f"--now: {e} (write it as 2026-11-19T09:00:00Z)")
    return datetime.now(timezone.utc)


def _out(a, store, now) -> Path:
    if a.out:
        return Path(a.out).resolve()
    if getattr(a, "rehearsal", True):
        return store.root / "07-outputs" / "acceptance-01" / "learning"
    from learn.review import iso_week
    return store.root / "07-outputs" / "learning" / iso_week(now)


def _code_root() -> Path:
    from _lib import paths
    return paths.DEFAULT_ROOT


def cmd_review(a) -> int:
    from _lib import runlog
    from _lib.data import default_store
    from learn import review
    store, now = default_store(), _now(a)
    with runlog.run("learn", "review", store=store, rehearsal=a.rehearsal) as h:
        r = review.write(store, _out(a, store, now), rehearsal=a.rehearsal, now=now, source_url="engine:learn.review",
                         rights_note=REH_RIGHTS if a.rehearsal else "derived from the engine's own rows; no third-party material", record=not a.no_record)
    f = r["facts"]
    print(json.dumps({"path": r["path"], "week": f["week"], "label": f["label"], "posts": f["posts"], "winners": len(f["winners"]), "losers": len(f["losers"]),
                      "experiment": f["experiment"]["variable"], "stop_rule": f["experiment"]["stop_rule"], "changes": len(f["changes"]),
                      "calibration": f["calibration"]["line"], "rows": r["rows"], "run": h.run_id}, indent=1))
    return 0


def cmd_dashboard(a) -> int:
    from _lib.data import default_store
    from learn import dashboard
    store, now = default_store(), _now(a)
    r = dashboard.build(store, _code_root(), _out(a, store, now), now=now)
    print(json.dumps(r, indent=1))
    return 0


def cmd_spot(a) -> int:
    from _lib.data import default_store
    from learn import spotcheck
    store, now = default_store(), _now(a)
    out = _out(a, store, now)
    r = spotcheck.run(store, out, rebuild=not a.no_rebuild)
    (out / "spotcheck.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: r[k] for k in ("ok", "figures_checked", "by_kind", "sql_figures_checked", "monday_cells_checked")} | {"mismatches": len(r["mismatches"])}, indent=1))
    for s in r["sample_10"]:
        print(f"  {'MATCH' if s['match'] else 'DIFF '} {s['id']}: page {s['page']}  sql {s['sql']}")
    return 0 if r["ok"] else 1


def cmd_verify(a) -> int:
    from _lib.data import default_store
    from learn.verify import run_h2
    store, now = default_store(), _now(a)
    r = run_h2(store, _out(a, store, now), spot=not a.no_spot)
    if a.json:
        print(json.dumps(r, indent=1))
    else:
        for c in r["checks"]:
            print(("PASS " if c["ok"] else "FAIL ") + c["name"] + "\n     " + c["detail"])
        print("H2 CMD", "PASS" if r["ok"] else "FAIL", "(the Monday read-through is HUMAN)")
    return 0 if r["ok"] else 1


# Every file the review, the dashboard and the spot check read. The review reads one store (rehearsal or live); the dashboard
# reads the rehearsal tables for its rehearsal view and the live tables for the business, content and production sections.
REVIEW_TABLES = ("metrics", "posts", "specs", "scripts", "judgements", "experiments", "reviews")
DASH_LIVE_TABLES = ("posts", "metrics", "scripts", "renders", "assets", "judgements", "aeo_checks")


def input_files(store, rehearsal: bool) -> list[Path]:
    """The input files that exist, store tables then the business export, in a fixed order."""
    from measure import business
    seen, out = set(), []
    cands = [store.table_path(t, rehearsal=rehearsal) for t in REVIEW_TABLES]
    cands += [store.table_path(t, rehearsal=True) for t in ("metrics", "posts", "specs", "scripts")]      # the dashboard's rehearsal view
    cands += [store.table_path(t, rehearsal=False) for t in DASH_LIVE_TABLES]
    cands.append(business.export_path(store.root))
    for c in cands:
        if c not in seen and c.is_file():
            seen.add(c)
            out.append(c)
    return out


def cmd_build(a) -> int:
    from _lib import manifest as mf, runlog
    from _lib.data import default_store
    from learn import VERSION, dashboard, review
    from learn.verify import run_h2
    from measure.verify import run_h1
    from _lib.atomic import atomic_write_json
    store, now = default_store(), _now(a)
    out = _out(a, store, now)
    rights_note = REH_RIGHTS if a.rehearsal else "derived from the engine's own rows; no third-party material"
    with runlog.run("learn", "build", store=store, rehearsal=a.rehearsal) as h:
        review.write(store, out, rehearsal=a.rehearsal, now=now, source_url="engine:learn.build", rights_note=rights_note)
        dashboard.build(store, _code_root(), out, now=now)
        h2 = run_h2(store, out)
        h1 = run_h1(store, rehearsal=a.rehearsal, now=now)
        (out / "checks").mkdir(exist_ok=True)
        atomic_write_json(out / "checks" / "H1.json", h1)
        atomic_write_json(out / "checks" / "H2.json", h2)
        inputs = input_files(store, a.rehearsal)
        rel = [str(x.resolve().relative_to(store.root.resolve())) for x in inputs]
        rights = mf.rights_line(inputs=rel,
                                source="the engine's own rehearsal rows (review and rehearsal view) and its live counts (dashboard)" if a.rehearsal
                                else "the engine's own live rows, the zs-business read-only export and AEO observations (no third-party material)",
                                licence="owned by ZeroSum Solutions", scope="internal review only",
                                ai_disclosure="none: every figure is computed by code; no model wrote a number", internal_rehearsal=a.rehearsal)
        mf.write_rights_json(out / "rights.json", rights)
        mb = mf.ManifestBuilder("learn", out, run_id=h.run_id, rights=rights, internal_rehearsal=a.rehearsal)
        for x in inputs:          # a change to any source row or the export changes a hash here, so the manifest stops verifying
            mb.add_input(x, "business-export" if x.name == "business_export.json" else "source-rows")
        names = ["dashboard.html", "dashboard.json", "monday.md", "review.facts.json", "spotcheck.json", "rights.json", "checks/H1.json", "checks/H2.json"]
        names += sorted(x.name for x in out.glob("monday.*.md")) + sorted(x.name for x in out.glob("review.facts.*.json"))      # versioned reviews
        for n in names:
            if (out / n).exists():
                mb.add_output(out / n, "learning-file")
        mb.prompt_versions = {"analyst": VERSION}
        mb.extra = {"h1_ok": h1["ok"], "h2_cmd_ok": h2["ok"], "analyst": VERSION}
        mb.write()
    print(json.dumps({"out": str(out), "H1": h1["ok"], "H2_cmd": h2["ok"], "failed": h1["failed"] + h2["failed"]}, indent=1))
    return 0 if h1["ok"] and h2["ok"] else 1
