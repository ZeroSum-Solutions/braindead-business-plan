"""Capture queue and drain (spec 2.9, SS-033 / ZAB-154). Stdlib only.

One queue, one consumer. The queue is `<evidence>/queue/jobs.jsonl`: append-only events through the evidence
store's own helpers (`append_line`, `read_lines`, `dir_lock`); job state is derived from the events and never stored.

Events (one JSON object per line, field `ev`):
  add      job_id, priority, client|cell, spec, runs, queries, due, consent_ref, first_due
  start    job_id, run, date, run_dir          written BEFORE the runner starts, so a dead drain leaves it open
  done     job_id, run, date                   run N finished; run N+1 is due the next day
  fail     job_id, run, date, reason           run N failed; it is due again the next day; the 2nd failure ends the job
  stopped  job_id, run, date, reason           budget, cool-down or CAPTCHA stop; the job stays queued, due unchanged
  block    job_id, date, reason                a person must look (consent file gone, job larger than the daily cap)

Drain rules (spec 2.9): order paid_audit > care > own_site > prospecting, oldest due date first inside a priority; a job
starts only when the remaining daily budget covers every query of the run (no half runs); run 2 is due the day after
run 1 finished; the drain stops on cap, cool-down, a CAPTCHA, or two failed jobs in a row; a corrupt line stops the
drain and alerts; a job left `started` by a dead drain is marked failed and re-queued for the next day.

Exit codes of `drain`: 0 finished or cap reached, 1 corrupt queue, unreadable budget or two failed jobs in a row,
3 another drain holds the lock, 75 stopped by cool-down, CAPTCHA or a capture stop.

Google runs go through camoufox/google_capture.py, which takes its own grant from zs-google-budget for each query.
Tests inject `runner`, `budget` and `slack`; nothing here reaches Google unless the default runner is used.
"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import uuid
from pathlib import Path

from . import evidence

PRIORITIES = ("paid_audit", "care", "own_site", "prospecting")
SURFACES = ("google_ai_overview", "google_ai_mode")
DEFAULT_RUNS = {"paid_audit": 2, "care": 2, "own_site": 1, "prospecting": 2}
MAX_FAILS = 2
EXIT_OK, EXIT_ERROR, EXIT_LOCKED, EXIT_STOP = 0, 1, 3, 75

HERE = Path(__file__).resolve().parent.parent
CAPTURE = HERE / "camoufox" / "google_capture.py"
CAMOUFOX_PY = Path.home() / ".local/share/uv/tools/camoufox/bin/python"
BUDGET_BIN = "/Users/zerosum1/bin/zs-google-budget"
SLACK_BIN = "/Users/zerosum1/bin/zs-slack"
_REF = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,80}")
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


class QueueError(Exception):
    pass


# ---- dates and care days ----
def _date(s):
    try:
        if not isinstance(s, str) or not _DATE.fullmatch(s):
            raise ValueError
        return datetime.date.fromisoformat(s)
    except ValueError:
        raise QueueError(f"bad date: {s!r}")


def care_day(slug):
    """Fixed day of the month for a care client: 1 + (hash(slug) mod 28). SHA-256, so it is the same on every run."""
    return 1 + int(hashlib.sha256(slug.encode()).hexdigest(), 16) % 28


def _month_date(year, month, day):
    year, month = year + (month - 1) // 12, (month - 1) % 12 + 1
    return datetime.date(year, month, day)


def care_due(slug, today):
    """First care date on or after today."""
    d = care_day(slug)
    this = datetime.date(today.year, today.month, d)
    return this if today <= this else _month_date(today.year, today.month + 1, d)


def next_care_due(slug, first_due):
    """The care date in the month after the job's own first due date."""
    return _month_date(first_due.year, first_due.month + 1, care_day(slug))


# ---- paths and consent ----
def queue_file(root):
    return Path(root) / "queue" / "jobs.jsonl"


def _name(kind, value):
    if not isinstance(value, str) or not evidence._NAME.fullmatch(value):
        raise QueueError(f"bad {kind}: {value!r}")
    return value


def consent_file(root, client, ref):
    """The consent file in clients/<slug>/consent/ that names this reference, or None."""
    if not isinstance(ref, str) or not _REF.fullmatch(ref) or not isinstance(client, str):
        return None
    d = Path(root) / "clients" / client / "consent"
    if not d.is_dir() or d.is_symlink():
        return None
    pat = re.compile(r"\d{4}-\d{2}-\d{2}-" + re.escape(ref) + r"\.pdf")
    for f in sorted(d.iterdir()):
        if f.is_file() and not f.is_symlink() and (f.name == ref or pat.fullmatch(f.name)):
            return f
    return None


# ---- specs ----
def _load_spec(root, client, cell, spec_path):
    if spec_path:
        p = Path(spec_path)
    elif client:
        p = Path(root) / "clients" / client / "config" / "prompts.json"
    else:
        p = Path(root) / "prospects" / cell / "cell.json"
    try:
        data = json.loads(p.read_text())
    except (OSError, ValueError) as e:
        raise QueueError(f"cannot read the job spec {p}: {e}")
    if isinstance(data, list):
        data = {"prompts": data}
    if not isinstance(data, dict) or not isinstance(data.get("prompts"), list) or not data["prompts"]:
        raise QueueError(f"{p}: the spec needs a non-empty prompts list")
    prompts = []
    for i, item in enumerate(data["prompts"], 1):
        if isinstance(item, str):
            item = {"id": f"p{i}", "type": "category", "q": item, "subject": None}
        if not isinstance(item, dict) or not isinstance(item.get("q"), str) or not item["q"].strip() or "id" not in item:
            raise QueueError(f"{p}: prompt {i} needs an id and a q")
        prompts.append(item)
    surfaces = data.get("surfaces", list(SURFACES))
    if (not isinstance(surfaces, list) or not surfaces or len(set(surfaces)) != len(surfaces)
            or any(s not in SURFACES for s in surfaces)):
        raise QueueError(f"{p}: surfaces must be unique and from {', '.join(SURFACES)}")
    cellinfo = data.get("cell") if isinstance(data.get("cell"), dict) else {
        k: data[k] for k in ("kind", "city", "region") if k in data}
    cellinfo = dict(cellinfo, id=cellinfo.get("id") or client or cell)
    cellinfo.setdefault("kind", "maker")
    if cellinfo["kind"] == "local":
        for k in ("city", "region"):
            if not isinstance(cellinfo.get(k), str) or not cellinfo[k].strip():
                raise QueueError(f"{p}: a local cell needs {k}")
    extra = data.get("extra_queries", 0)
    if type(extra) is not int or extra < 0:
        raise QueueError(f"{p}: extra_queries must be a whole number")
    spec = {"prompts": prompts, "surfaces": surfaces, "cell": cellinfo, "extra_queries": extra}
    for k in ("hl", "gl"):
        if isinstance(data.get(k), str) and data[k].strip():
            spec[k] = data[k]
    return spec


def _queries(spec):
    return len(spec["prompts"]) * len(spec["surfaces"]) + spec.get("extra_queries", 0)


# ---- derive state from events ----
def _derive(rows):
    jobs = {}
    for n, r in enumerate(rows, 1):
        ev, jid = r.get("ev"), r.get("job_id")
        try:
            if not isinstance(jid, str) or not jid:
                raise KeyError("job_id")
            if ev == "add":
                if r["priority"] not in PRIORITIES or jid in jobs:
                    raise KeyError("priority or duplicate job")
                spec = r["spec"]
                if not isinstance(spec, dict) or type(r["runs"]) is not int or r["runs"] < 1 or type(r["queries"]) is not int:
                    raise KeyError("shape")
                _date(r["due"])
                jobs[jid] = {"job_id": jid, "priority": r["priority"], "client": r.get("client"), "cell": r.get("cell"),
                             "consent_ref": r.get("consent_ref"), "spec": spec, "runs": r["runs"],
                             "queries": r["queries"], "due": r["due"], "first_due": r.get("first_due", r["due"]),
                             "next_run": 1, "status": "queued", "fails": 0, "last_done": None, "run_dirs": {},
                             "open": None, "seq": n, "added": r.get("at"), "reason": None}
                continue
            j = jobs[jid]
            if ev == "start":
                j.update(status="started", open={"run": r["run"], "date": r["date"]})
                j["run_dirs"][str(r["run"])] = r["run_dir"]
            elif ev == "done":
                j["open"], j["last_done"], j["next_run"] = None, r["date"], r["run"] + 1
                if j["next_run"] > j["runs"]:
                    j["status"] = "complete"
                else:
                    j["status"], j["due"] = "queued", str(_date(r["date"]) + datetime.timedelta(days=1))
            elif ev == "fail":
                j["open"], j["fails"], j["reason"] = None, j["fails"] + 1, r.get("reason")
                if j["fails"] >= MAX_FAILS:
                    j["status"] = "failed"
                else:
                    j["status"], j["due"] = "queued", str(_date(r["date"]) + datetime.timedelta(days=1))
            elif ev == "stopped":
                j["open"], j["status"], j["reason"] = None, "queued", r.get("reason")
            elif ev == "block":
                j["open"], j["status"], j["reason"] = None, "blocked", r.get("reason")
            else:
                raise KeyError(f"event {ev!r}")
        except (KeyError, TypeError, QueueError) as e:
            raise QueueError(f"{queue_file('<queue>').name}: line {n} is not a valid event ({e})")
    return jobs


def load(root):
    """{job_id: job} derived from the queue file. A missing file is an empty queue; a corrupt line raises."""
    try:
        rows = evidence.read_lines(queue_file(root))
    except evidence.EvidenceError as e:
        raise QueueError(str(e))
    return _derive(rows)


def _view(j):
    out = {k: j[k] for k in ("job_id", "priority", "client", "cell", "consent_ref", "status", "runs", "next_run",
                             "due", "queries", "fails", "last_done", "reason")}
    out["runs_done"] = j["next_run"] - 1
    return out


def _ensure_queue_dir(root):
    root = Path(root)
    if not root.is_dir():
        raise QueueError(f"evidence root {root} does not exist; run `python3 -m zs_aeo evidence init`")
    return evidence.safe_dir(root, "queue")


def _append(root, row, today):
    row = dict(row, at=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    try:
        evidence.append_line(queue_file(root), row)
    except evidence.EvidenceError as e:
        raise QueueError(str(e))


# ---- add ----
def add_job(root, priority, client=None, cell=None, spec_path=None, consent_ref=None, due=None, runs=None,
            today=None):
    """Append an `add` event and return the job id. Refuses a paid audit without a consent file (R5)."""
    today = today or datetime.date.today()
    if priority not in PRIORITIES:
        raise QueueError(f"priority must be one of {', '.join(PRIORITIES)}")
    if priority == "prospecting":
        if client or not cell:
            raise QueueError("a prospecting job takes --cell and no --client")
        subject = _name("cell", cell)
    else:
        if cell or not client:
            raise QueueError(f"a {priority} job takes --client and no --cell")
        subject = _name("client", client)
    if consent_ref is not None and not _REF.fullmatch(consent_ref):
        raise QueueError(f"bad consent reference: {consent_ref!r}")
    if priority == "paid_audit" and not consent_ref:
        raise QueueError("a paid_audit job needs --consent-ref that names a file in clients/<slug>/consent/ (R5)")
    if consent_ref and consent_file(root, client, consent_ref) is None:
        raise QueueError(f"consent reference {consent_ref!r} names no file in clients/{client}/consent/; refused (R5)")
    runs = DEFAULT_RUNS[priority] if runs is None else runs
    if type(runs) is not int or not 1 <= runs <= 4:
        raise QueueError("runs must be 1 to 4")
    if due:
        due_d = _date(due)
    elif priority == "care":
        due_d = care_due(subject, today)
    else:
        due_d = today
    spec = _load_spec(root, client, cell, spec_path)
    _ensure_queue_dir(root)
    for j in load(root).values():     # one open job per subject, priority and due date
        if (j["priority"], j["client"] or j["cell"], j["due"]) == (priority, subject, str(due_d)) and j["status"] in (
                "queued", "started"):
            raise QueueError(f"job {j['job_id']} already queued for {subject} on {due_d}")
    jid = f"aeo-{uuid.uuid4().hex[:12]}"
    _append(root, {"ev": "add", "job_id": jid, "priority": priority, "client": client, "cell": cell, "spec": spec,
                   "runs": runs, "queries": _queries(spec), "due": str(due_d), "first_due": str(due_d),
                   "consent_ref": consent_ref}, today)
    return jid


# ---- default collaborators ----
def default_budget():
    """The zs-google-budget status as a dict. Any failure raises QueueError (the drain then refuses and alerts)."""
    try:
        p = subprocess.run([BUDGET_BIN, "status", "--json"], capture_output=True, text=True, timeout=60)
        data = json.loads(p.stdout)
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        raise QueueError(f"budget status unreadable: {e}")
    if p.returncode != 0 or not isinstance(data, dict):
        raise QueueError(f"budget status failed (exit {p.returncode})")
    return data


def default_runner(job_path, run_dir):
    return subprocess.run([str(CAMOUFOX_PY), str(CAPTURE), "--job", str(job_path), "--run-dir", str(run_dir)]).returncode


def default_slack(channel, msg):
    try:
        subprocess.run([SLACK_BIN, channel, msg], capture_output=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        print(f"warning: zs-slack {channel} failed: {msg}", file=sys.stderr)


def _status(budget):
    try:
        st = budget()
    except QueueError:
        raise
    except Exception as e:
        raise QueueError(f"budget status unreadable: {e}")
    if (not isinstance(st, dict) or type(st.get("remaining")) is not int or type(st.get("cap")) is not int):
        raise QueueError("budget status has no remaining or cap")
    return st


# ---- drain ----
def _order(j):
    return (PRIORITIES.index(j["priority"]), j["due"], j["seq"])


def drain(root, runner=None, budget=None, slack=None, today=None, out=None):
    """Run due jobs through the capture lane. Returns the exit code."""
    runner, budget = runner or default_runner, budget or default_budget
    slack = slack or default_slack
    today = today or datetime.date.today()
    out = out or (lambda s: print(s))
    root = Path(root)
    try:
        qdir = _ensure_queue_dir(root)
        with evidence.dir_lock(qdir, name=".drain.lock", timeout=1.0):
            return _drain_locked(root, runner, budget, slack, today, out)
    except evidence.EvidenceError as e:
        out(f"drain not started: another drain holds the lock ({e})")
        return EXIT_LOCKED
    except QueueError as e:
        out(f"error: {e}")
        slack("alerts", f"AEO queue drain stopped: {e}")
        return EXIT_ERROR


def _recover(root, jobs, slack, today, out):
    """Under the drain lock no other drain is alive, so a job still `started` belongs to a dead one."""
    for j in list(jobs.values()):
        if j["status"] == "started":
            run = j["open"]["run"]
            _append(root, {"ev": "fail", "job_id": j["job_id"], "run": run, "date": str(today),
                           "reason": "the drain died mid-job"}, today)
            out(f"{j['job_id']}: left started by a dead drain; marked failed")
            _after_fail(j, slack)
    return load(root)


def _after_fail(j, slack):
    if j["fails"] + 1 >= MAX_FAILS:   # j is the state before the fail event
        slack("alerts", f"AEO job {j['job_id']} ({j['priority']}, {j['client'] or j['cell']}) failed twice; a person must look")


def _drain_locked(root, runner, budget, slack, today, out):
    jobs = _recover(root, load(root), slack, today, out)
    consecutive = 0
    done_final = []
    code = EXIT_OK
    while True:
        st = _status(budget)
        if st.get("cooldown_until"):
            out(f"stop: cool-down until {st['cooldown_until']}")
            code = EXIT_STOP
            break
        remaining = st["remaining"]
        if remaining <= 0:
            out("stop: daily cap reached")
            break
        due = sorted((j for j in jobs.values() if j["status"] == "queued" and j["due"] <= str(today)), key=_order)
        job = None
        for j in due:
            if j["queries"] > st["cap"]:
                _append(root, {"ev": "block", "job_id": j["job_id"], "date": str(today),
                               "reason": f"needs {j['queries']} queries; the daily cap is {st['cap']}"}, today)
                slack("alerts", f"AEO job {j['job_id']} needs {j['queries']} queries, over the daily cap of {st['cap']}; blocked")
                jobs = load(root)
                job = False
                break
            if j["priority"] == "paid_audit" and consent_file(root, j["client"], j["consent_ref"]) is None:
                _append(root, {"ev": "block", "job_id": j["job_id"], "date": str(today),
                               "reason": "consent file missing; refused (R5)"}, today)
                slack("alerts", f"AEO paid audit {j['job_id']} ({j['client']}) has no consent file; blocked")
                jobs = load(root)
                job = False
                break
            if j["queries"] <= remaining:
                job = j
                break
            out(f"skip {j['job_id']}: needs {j['queries']} queries, {remaining} left today")
        if job is False:
            continue
        if job is None:
            out("stop: no job due that fits the budget left today" if due else "stop: nothing due")
            break
        outcome = _run_job(root, job, runner, slack, today, out)
        jobs = load(root)
        if outcome == "done":
            consecutive = 0
            j = jobs[job["job_id"]]
            if j["status"] == "complete":
                done_final.append(j)
                _finish_job(root, j, slack, today, out)
                jobs = load(root)
        elif outcome == "fail":
            consecutive += 1
            if consecutive >= 2:
                out("stop: two failed jobs in a row")
                slack("alerts", "AEO drain stopped: two failed jobs in a row")
                code = EXIT_ERROR
                break
        else:   # stopped by the capture lane (budget, CAPTCHA, block, sign-in)
            code = EXIT_STOP
            break
    return code


def _finish_job(root, j, slack, today, out):
    """A job's last run is done: tell the inbox a draft waits (paid audit, care); a care client gets next month's job."""
    if j["priority"] in ("paid_audit", "care"):
        slack("inbox", f"AEO {j['priority']} capture finished for {j['client']}; the draft waits for a person")
    if j["priority"] == "care":
        nxt = next_care_due(j["client"], _date(j["first_due"]))
        _append(root, {"ev": "add", "job_id": f"aeo-{uuid.uuid4().hex[:12]}", "priority": "care", "client": j["client"],
                       "cell": None, "spec": j["spec"], "runs": j["runs"], "queries": j["queries"], "due": str(nxt),
                       "first_due": str(nxt), "consent_ref": j["consent_ref"]}, today)
        out(f"care: {j['client']} next job due {nxt}")


def _job_json(root, j, run_no):
    spec = j["spec"]
    job = {"job_id": f"{j['job_id']}-r{run_no}", "priority": j["priority"], "cell": spec["cell"], "run": run_no,
           "surfaces": spec["surfaces"], "prompts": spec["prompts"]}
    for k in ("hl", "gl"):
        if k in spec:
            job[k] = spec[k]
    if j["client"] and j["consent_ref"] and consent_file(root, j["client"], j["consent_ref"]):
        job["bot_probe_with_written_consent"] = True   # for the site audit inside the job; only with the consent file
    return job


def _run_job(root, j, runner, slack, today, out):
    run_no = j["next_run"]
    scope, name = ("prospects", j["cell"]) if j["priority"] == "prospecting" else ("clients", j["client"])
    prev = j["run_dirs"].get(str(run_no))
    run = None
    if prev:   # a retry of the same run resumes in its folder
        try:
            run = evidence.Run(prev, root)
            if run.sealed:
                run = None
        except evidence.EvidenceError:
            run = None
    if run is None:
        run = evidence.open_run(scope, name, str(today), {evidence.ENV_ROOT: str(root)})
    run.write(f"out/job-run{run_no}.json", json.dumps(_job_json(root, j, run_no), indent=1).encode())
    _append(root, {"ev": "start", "job_id": j["job_id"], "run": run_no, "date": str(today), "run_dir": str(run.path)}, today)
    out(f"start {j['job_id']} ({j['priority']}, {name}) run {run_no}")
    try:
        rc = runner(run.path / "out" / f"job-run{run_no}.json", run.path)
    except Exception as e:   # a BaseException (a killed drain) is not caught: the job stays `started`
        rc = f"runner raised {type(e).__name__}: {e}"
    if rc == 0:
        _append(root, {"ev": "done", "job_id": j["job_id"], "run": run_no, "date": str(today)}, today)
        try:
            run.seal()
        except evidence.EvidenceError as e:
            slack("alerts", f"AEO run {j['job_id']} run {run_no} done but not sealed: {e}")
        out(f"done {j['job_id']} run {run_no}")
        return "done"
    if rc == EXIT_STOP:
        _append(root, {"ev": "stopped", "job_id": j["job_id"], "run": run_no, "date": str(today),
                       "reason": "capture stopped (exit 75): budget, CAPTCHA, block or sign-in"}, today)
        out(f"stopped {j['job_id']} run {run_no}: capture exit 75")
        return "stopped"
    reason = rc if isinstance(rc, str) else f"capture exit {rc}"
    _append(root, {"ev": "fail", "job_id": j["job_id"], "run": run_no, "date": str(today), "reason": reason}, today)
    _after_fail(j, slack)
    out(f"failed {j['job_id']} run {run_no}: {reason}")
    return "fail"


# ---- CLI ----
def add_arguments(ap):
    sub = ap.add_subparsers(dest="qcmd", required=True)
    a = sub.add_parser("add", allow_abbrev=False, help="queue a job: one client or cell, several runs")
    a.add_argument("--priority", required=True, choices=PRIORITIES)
    a.add_argument("--client", help="client slug (paid_audit, care, own_site)")
    a.add_argument("--cell", help="prospect cell (prospecting)")
    a.add_argument("--spec", help="job spec file; default clients/<slug>/config/prompts.json or prospects/<cell>/cell.json")
    a.add_argument("--consent-ref", help="consent reference naming a file in clients/<slug>/consent/ (paid_audit needs it)")
    a.add_argument("--due", help="YYYY-MM-DD; default today, or the client's care day")
    a.add_argument("--runs", type=int, help="runs in the job (default 2; own_site 1)")
    ls = sub.add_parser("list", allow_abbrev=False, help="list jobs with derived state")
    ls.add_argument("--json", action="store_true")
    ls.add_argument("--open", action="store_true", help="hide complete and failed jobs")
    sub.add_parser("drain", allow_abbrev=False, help="run due jobs through the capture lane (stops on cap, cool-down, CAPTCHA)")


def main(args):
    try:
        root = evidence.root()
        if args.qcmd == "add":
            jid = add_job(root, args.priority, args.client, args.cell, args.spec, args.consent_ref, args.due, args.runs)
            print(jid)
            return 0
        if args.qcmd == "list":
            views = sorted((_view(j) for j in load(root).values()), key=lambda v: (v["due"], v["job_id"]))
            if args.open:
                views = [v for v in views if v["status"] in ("queued", "started")]
            if args.json:
                print(json.dumps(views, indent=1))
            else:
                for v in views:
                    print(f"{v['job_id']}  {v['priority']:<11} {v['client'] or v['cell']:<24} {v['status']:<9} "
                          f"run {min(v['next_run'], v['runs'])}/{v['runs']}  due {v['due']}  {v['queries']}q")
            return 0
        return drain(root)
    except (QueueError, evidence.EvidenceError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2 if args.qcmd == "add" else 1
