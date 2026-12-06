"""engine storyboard: one 15-second ad storyboard -> job plan, captions, render plan, rights, manifest; Higgsfield jobs
only through the spend gate (Devin SPEND approval per job)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

SUMMARY = "storyboard -> job plan, captions, render plan, rights and manifest; Higgsfield jobs only behind the spend gate"


def _print(obj) -> None:
    print(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False))


def _err(cmd: str, msg: str) -> None:
    print(f"engine storyboard {cmd}: {msg}", file=sys.stderr)


def _client(a):
    from storyboard import hfclient
    if getattr(a, "mock", None):
        return hfclient.FakeClient(Path(a.mock)), True
    return hfclient.CliClient(), False


def cmd_validate(a) -> int:
    from storyboard import board
    p = Path(a.storyboard)
    try:
        doc, _ = board.load(p)
        found = board.problems(doc, p.resolve().parent)
    except (OSError, board.StoryboardError) as exc:
        found = getattr(exc, "problems", None) or [{"code": "schema", "where": str(p), "detail": str(exc)}]
    _print({"storyboard": str(p), "ok": not found, "problems": found})
    return 0 if not found else 1


def cmd_plan(a) -> int:
    from storyboard import board, planner
    try:
        res = planner.plan(a.storyboard, a.out, force=a.force)
    except board.StoryboardError as exc:
        _print({"ok": False, "problems": exc.problems})
        _err("plan", "the storyboard is refused; nothing was written")
        return 1
    except (OSError, planner.PlanError) as exc:
        _err("plan", f"refused: {exc}")
        return 1
    _print(res)
    if not res["changed"]:
        _err("plan", res["note"])
        return 0 if res.get("same_storyboard") else 1
    return 0


def _jobs_call(cmd: str, fn) -> int:
    from storyboard import hfclient, jobs, planner
    try:
        _print(fn())
        return 0
    except jobs.NeedsSpend as exc:
        _print({"spend_request": exc.request})
        _err(cmd, f"{exc}. Nothing was booked or created. Register the request above and ask Devin.")
        return jobs.NEEDS_APPROVAL
    except (jobs.JobError, planner.PlanError, hfclient.HFError, OSError, ValueError) as exc:
        _err(cmd, f"refused: {exc}")
        return 1


def cmd_cost(a) -> int:
    from storyboard import jobs
    try:
        client, mock = _client(a)
    except Exception as exc:  # noqa: BLE001  (a bad --mock file or table is a plain refusal)
        _err("cost", f"refused: {exc}")
        return 1
    return _jobs_call("cost", lambda: jobs.cost(Path(a.plan_dir), client, mock=mock))


def cmd_run(a) -> int:
    from storyboard import jobs
    try:
        client, mock = _client(a)
    except Exception as exc:  # noqa: BLE001
        _err("run", f"refused: {exc}")
        return 1
    return _jobs_call("run", lambda: jobs.run(Path(a.plan_dir), a.job, client, mock=mock))


def cmd_fetch(a) -> int:
    from storyboard import jobs
    try:
        client, mock = _client(a)
    except Exception as exc:  # noqa: BLE001
        _err("fetch", f"refused: {exc}")
        return 1
    return _jobs_call("fetch", lambda: jobs.fetch(Path(a.plan_dir), a.job, client, mock=mock))


def cmd_status(a) -> int:
    from storyboard import jobs, planner
    try:
        st = jobs.status(Path(a.plan_dir))
    except (planner.PlanError, OSError, ValueError) as exc:
        _err("status", f"refused: {exc}")
        return 1
    if a.json:
        _print(st)
    else:
        print(jobs.status_text(st))
    return 0


def register(parser) -> None:
    sub = parser.add_subparsers(dest="sbcmd", metavar="<command>")
    p = sub.add_parser("validate", help="check a zs.storyboard/1 file; every refusal has a named code")
    p.add_argument("storyboard")
    p.set_defaults(func=cmd_validate)
    p = sub.add_parser("plan", help="write job-plan, captions, render plan, rights and manifest into <out>/<storyboard id>/")
    p.add_argument("storyboard")
    p.add_argument("--out", required=True, help="a folder outside git, 07-outputs and assets/generated; not a symlink")
    p.add_argument("--force", action="store_true", help="replace an existing plan whose jobs are all planned or probed")
    p.set_defaults(func=cmd_plan)
    p = sub.add_parser("cost", help="`higgsfield generate cost` per job (free); probe files are never overwritten")
    p.add_argument("plan_dir")
    p.add_argument("--mock", metavar="RESPONSES", help="use the fake client with this responses file (rehearsal ledger)")
    p.set_defaults(func=cmd_cost)
    p = sub.add_parser("run", help="one job: spend gate -> reserve -> create once -> bind -> wait -> download (exit 3: needs Devin's SPEND approval)")
    p.add_argument("plan_dir")
    p.add_argument("--job", required=True, help="job key, for example s1-frame")
    p.add_argument("--mock", metavar="RESPONSES")
    p.set_defaults(func=cmd_run)
    p = sub.add_parser("fetch", help="wait for a created job and download it (never creates)")
    p.add_argument("plan_dir")
    p.add_argument("--job", required=True)
    p.add_argument("--mock", metavar="RESPONSES")
    p.set_defaults(func=cmd_fetch)
    p = sub.add_parser("status", help="one line per job: state, credits, job id; and the totals")
    p.add_argument("plan_dir")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_status)
    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])
