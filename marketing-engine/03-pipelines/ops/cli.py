"""engine ops: the nine scheduled jobs (launchd), their slot and watermark logic, and the failure alert."""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

SUMMARY = "scheduled jobs: list, plan, run, render, install, status, and the failure-alert drill"


def _root() -> Path:
    from _lib import paths
    return paths.engine_root()


def _jobs(names):
    from ops import jobs
    if not names or names == ["all"]:
        return list(jobs.JOBS)
    return [jobs.get(n) for n in names]


def _out(obj) -> None:
    print(json.dumps(obj, indent=2, sort_keys=True, default=str))


def _now(a) -> datetime:
    return datetime.fromisoformat(a.now) if getattr(a, "now", None) else datetime.now()


def _jobs_cmd(a) -> int:
    from ops import jobs
    rows = [{"job": j.name, "label": j.label, "schedule": j.schedule_text(), "catch_up_h": j.catch_up_h,
             "quiet_check": j.quiet, "steps": [" ".join(["engine", *s.argv]) for s in j.steps], "summary": j.summary}
            for j in jobs.JOBS]
    if a.json:
        _out(rows)
    else:
        for r in rows:
            print(f"{r['job']:<8} {r['schedule']:<34} catch-up {r['catch_up_h']:>4}h  {r['summary']}")
    return 0


def _plan_cmd(a) -> int:
    from ops import slots, state
    root, now = _root(), _now(a)
    rows = []
    for j in _jobs(a.jobs):
        s = state.load(root, j.name)
        p = slots.plan_catch_up(j, now, s.get("watermark")) if j.kind != "watch" else {"action": "watch"}
        nxt = slots.next_slot(j, now) if j.kind != "watch" else None
        rows.append({"job": j.name, "watermark": s.get("watermark"), "plan": p, "next_slot": nxt.isoformat() if nxt else None})
    _out(rows)
    return 0


def _run_cmd(a) -> int:
    from ops import runner
    root, now = _root(), _now(a)
    code = 0
    for j in _jobs(a.jobs):
        if a.force_fail:
            o = runner.run_job(j, root, now=now, drill=True, slot=a.slot)
        else:
            o = runner.run_job(j, root, now=now, dry_run=a.dry_run, slot=a.slot, force=a.force)
        rec = {"job": o.job, "action": o.action, "status": o.status, "slot": o.slot, "exit_code": o.exit_code, "detail": o.detail}
        if a.json:
            _out(rec)
        else:
            print(json.dumps(rec, sort_keys=True, default=str))
        # a drill exits 1 on purpose (it proves the failure path); a failed real run exits 1; everything else 0
        code = max(code, o.exit_code)
    return code


def _render_cmd(a) -> int:
    from ops import plist
    root = _root()
    paths = plist.write_templates(root, tuple(_jobs(a.jobs)))
    res = []
    for p in paths:
        ok, msg = plist.lint(p)
        res.append({"plist": str(p), "lint_ok": ok, "lint": msg})
    _out(res)
    return 0 if all(r["lint_ok"] for r in res) else 1


def _install_cmd(a) -> int:
    from ops import plist, runner, state
    root, home = _root(), Path.home()
    results = []
    plist.write_templates(root)
    for j in _jobs(a.jobs):
        if not a.no_baseline and not state.load(root, j.name).get("installed_at"):
            runner.baseline(j, root, _now(a))
        results.append(plist.install(j, root, home, state.log_dir(root), load=not a.no_load))
    _out(results)
    bad = [r for r in results if not r.get("installed") or r.get("bootstrap", {}).get("returncode", 0) != 0]
    return 1 if bad else 0


def _uninstall_cmd(a) -> int:
    from ops import plist
    _out([plist.uninstall(j, Path.home()) for j in _jobs(a.jobs)])
    return 0


def _status_cmd(a) -> int:
    from ops import plist, slots, state
    root, now = _root(), _now(a)
    rows = []
    for j in _jobs(a.jobs):
        s = state.load(root, j.name)
        ok_loaded, text = plist.loaded(j)
        inst = plist.installed_path(j)
        lint_ok, lint_msg = plist.lint(inst) if inst.exists() else (False, "not installed")
        nxt = slots.next_slot(j, now) if j.kind != "watch" else None
        info = plist.print_summary(text) if ok_loaded else {}
        points_here = False
        if inst.exists():
            try:
                points_here = str(root) in inst.read_text(encoding="utf-8")
            except OSError:
                pass
        rows.append({"job": j.name, "label": j.label, "loaded": ok_loaded, "plist_lint": lint_ok, "plist_lint_msg": lint_msg,
                     "points_at_this_root": points_here, "launchd": info, "watermark": s.get("watermark"),
                     "last_success_at": s.get("last_success_at"), "last_status": s.get("last_status"),
                     "next_slot": nxt.isoformat() if nxt else None})
    good = all(r["loaded"] and r["plist_lint"] for r in rows)
    if a.json:
        _out({"ok": good, "jobs": rows})
    else:
        for r in rows:
            print(f"{r['label']:<28} loaded={str(r['loaded']):<5} lint={str(r['plist_lint']):<5} "
                  f"watermark={r['watermark']} last_ok={r['last_success_at']} next={r['next_slot']}")
    return 0 if good else 1


def _alert_test(a) -> int:
    from ops import alert, state
    root = _root()
    log = state.log_dir(root) / "alert-test.log"
    log.write_text("alert test: no job ran\n", encoding="utf-8")
    msg = alert.format_alert("alert-test", datetime.now().strftime("%Y-%m-%d"), "alert path test, no real failure", log, drill=True)
    res = alert.send(msg, key=f"zab-engine:alert-test:{datetime.now():%Y%m%d%H%M%S}", every=1)
    _out({"line": msg, **res})
    return 0 if res.get("sent") else 1


def _readback_cmd(a) -> int:
    from ops import slack_read
    res = slack_read.readback(_root() / "data" / "runs.jsonl")
    if a.json:
        _out(res)
    else:
        print(f"{res['matched']} of {res['receipts']} sent alert receipts found in Slack #{res['channel']} with the same text")
        for p in res["problems"]:
            print("  problem:", p)
    return 0 if res["verified"] else 1


def register(parser) -> None:
    sub = parser.add_subparsers(dest="ops_cmd", metavar="<ops command>")

    def jobs_arg(p):
        p.add_argument("jobs", nargs="*", help="job names (default: all nine)")
        p.add_argument("--now", help="pretend it is this local time (ISO), for tests and drills")

    p = sub.add_parser("jobs", help="list the nine jobs and their schedules")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=_jobs_cmd)

    p = sub.add_parser("plan", help="show what each job would do now (read-only)")
    jobs_arg(p)
    p.set_defaults(func=_plan_cmd)

    p = sub.add_parser("run", help="run one job for its due slot; a finished slot exits 0 without work")
    jobs_arg(p)
    p.add_argument("--dry-run", action="store_true", help="write runs rows, run no child, leave the watermark alone")
    p.add_argument("--force-fail", action="store_true", help="drill: fail on purpose and post the alert line (tagged [drill])")
    p.add_argument("--slot", help="run this slot key instead of the due one")
    p.add_argument("--force", action="store_true", help="repeat a dry run for a slot that already has one")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=_run_cmd)

    p = sub.add_parser("render", help="write the plist templates into 02-stack/launchd/ and lint them")
    jobs_arg(p)
    p.set_defaults(func=_render_cmd)

    p = sub.add_parser("install", help="write the plists to ~/Library/LaunchAgents and load them")
    jobs_arg(p)
    p.add_argument("--no-load", action="store_true")
    p.add_argument("--no-baseline", action="store_true", help="do not seed the watermark (a catch-up run may fire at once)")
    p.set_defaults(func=_install_cmd)

    p = sub.add_parser("uninstall", help="unload and delete the plists")
    jobs_arg(p)
    p.set_defaults(func=_uninstall_cmd)

    p = sub.add_parser("status", help="loaded, lint, watermark and next slot per job; exit 1 if any is not loaded")
    jobs_arg(p)
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=_status_cmd)

    p = sub.add_parser("readback", help="read every sent alert receipt back from #agent-alerts (Slack history, read only); exit 1 unless all match")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=_readback_cmd)

    p = sub.add_parser("alert-test", help="post one [drill] line to #agent-alerts")
    p.set_defaults(func=_alert_test)

    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])
