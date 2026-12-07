"""Capture queue and drain (spec 2.9, SS-033 / ZAB-154). Stdlib only.

One queue, one consumer. The queue is `<evidence>/queue/jobs.jsonl`: append-only events through the evidence
store's own helpers (`append_line`, `read_lines`, `dir_lock`); job state is derived from the events and never stored.
Every replay validates every event; any violation is a corrupt queue (the drain stops and alerts).

Events (one JSON object per line, field `ev`):
  add      job_id, priority, client|cell, spec, runs, queries, index_queries, due, first_due, consent_ref
  start    job_id, run, date, run_dir          written BEFORE the work starts, so a dead drain leaves it open
  done     job_id, run, date                   run N sealed and finished; run N+1 is due the day after `date`
  fail     job_id, run, date, reason           run N failed; due again the next day; the 2nd failure ends the job
  stopped  job_id, run, date, reason           budget, cool-down or CAPTCHA stop; the job stays queued
  block    job_id, date, reason                a person must look (consent file gone, job over the hard ceiling)
  alert_pending / alert_sent   key, channel, msg   a Slack post that failed, retried by the next drain

Transitions: add -> queued; start only from queued; done, fail and stopped only from started; block only from queued;
complete, failed and blocked are terminal.

Day = calendar date in America/Los_Angeles, the day zs-google-budget uses. The clock is sampled at each admission
and again when a run finishes.

Exit codes of `drain`: 0 finished or cap reached, 1 corrupt queue, evidence or OS error, unreadable budget or two
failed jobs in a row, 3 another drain holds the lock, 75 stopped by cool-down, CAPTCHA or a capture stop.

Google runs go through camoufox/google_capture.py, which takes its own grant from zs-google-budget for each query.
Tests inject `runner`, `budget`, `slack`, `auditor` and `clock`; nothing here reaches Google unless the defaults run.
"""
import contextlib
import datetime
import hashlib
import importlib.util
import json
import os
import pwd
import re
import signal
import stat
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

from . import evidence

PRIORITIES = ("paid_audit", "care", "own_site", "prospecting")
SURFACES = ("google_ai_overview", "google_ai_mode")
KINDS = ("local", "local_named", "maker")
DEFAULT_RUNS = {"paid_audit": 2, "care": 2, "own_site": 1, "prospecting": 2}
FIXED_RUNS = ("paid_audit", "care")
MAX_FAILS = 2
EXIT_OK, EXIT_ERROR, EXIT_LOCKED, EXIT_STOP = 0, 1, 3, 75
STUDIO_TZ = ZoneInfo("America/Los_Angeles")   # the same clock as zs-google-budget
CHILD_TIMEOUT_S = 45 * 60
AUDIT_MIN_TIMEOUT_S = 15 * 60
AUDIT_MAX_PAGES, AUDIT_CRAWL_DELAY_MAX = 30, 30.0
KILL_GRACE_S = 10.0
DEFAULT_HARD_CEILING = 60

HERE = Path(__file__).resolve().parent.parent
CAPTURE = HERE / "camoufox" / "google_capture.py"
CAMOUFOX_PY = Path.home() / ".local/share/uv/tools/camoufox/bin/python"
BUDGET_BIN = "/Users/zerosum1/bin/zs-google-budget"
SLACK_BIN = "/Users/zerosum1/bin/zs-slack"
_REF = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,80}")
_JOB = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,60}")
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
CHANNELS = ("alerts", "inbox")
_LOCK_FD = None   # the drain lock's fd while a drain runs; children inherit it


class QueueError(Exception):
    pass


class ChildTimeout(Exception):
    pass


# ---- clock ----
def studio_now():
    return datetime.datetime.now(STUDIO_TZ)


def _day(c):
    return c.date() if isinstance(c, datetime.datetime) else c


def studio_today():
    return _day(studio_now())


def _date(s):
    try:
        if not isinstance(s, str) or not _DATE.fullmatch(s):
            raise ValueError
        return datetime.date.fromisoformat(s)
    except (ValueError, OverflowError):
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


def next_care_due(slug, first_due, after):
    """The first care date in a month after the job's own first due date and strictly after `after`."""
    nxt = _month_date(first_due.year, first_due.month + 1, care_day(slug))
    while nxt <= after:
        nxt = _month_date(nxt.year, nxt.month + 1, care_day(slug))
    return nxt


# ---- paths and consent ----
def queue_file(root):
    return Path(root) / "queue" / "jobs.jsonl"


def _name(kind, value):
    if not isinstance(value, str) or not evidence._NAME.fullmatch(value):
        raise QueueError(f"bad {kind}: {value!r}")
    return value


def consent_file(root, client, ref):
    """The consent file `clients/<slug>/consent/<YYYY-MM-DD>-<ref>.pdf` (spec 2.7), or None.

    The path must stay inside <root>/clients/<slug>/consent/ with no symlink on any directory below the root."""
    if (not isinstance(ref, str) or not _REF.fullmatch(ref) or not isinstance(client, str)
            or not evidence._NAME.fullmatch(client)):
        return None
    base = Path(root)
    try:
        for part in ("clients", client, "consent"):
            base = base / part
            if base.is_symlink() or not base.is_dir():
                return None
        real_dir = base.resolve()
        if real_dir != Path(root).resolve() / "clients" / client / "consent":
            return None
        pat = re.compile(r"(\d{4}-\d{2}-\d{2})-" + re.escape(ref) + r"\.pdf")
        for f in sorted(base.iterdir()):
            m = pat.fullmatch(f.name)
            if not m or f.is_symlink() or not f.is_file():
                continue
            try:
                datetime.date.fromisoformat(m.group(1))
            except ValueError:
                continue
            if f.resolve().parent != real_dir:
                continue
            return f.resolve()
    except OSError:
        return None
    return None


def _origin(url):
    u = urlsplit(url)
    if u.scheme != "https" or not u.hostname or u.username is not None or u.password is not None:
        return None
    port = u.port   # ValueError on a bad port
    return f"https://{u.hostname.lower()}" + (f":{port}" if port not in (None, 443) else "")


def probe_authorized(root, client, ref, site_url):
    """True only when the consent PDF exists AND its sidecar `<date>-<ref>.json` is valid JSON holding a date and an
    `origin` equal to the site_url origin. Anything else: no bot probes. (The PDF alone allows the audit, not probes.)"""
    pdf = consent_file(root, client, ref)
    if pdf is None:
        return False
    side = pdf.with_suffix(".json")
    try:
        if side.is_symlink() or not side.is_file() or side.resolve().parent != pdf.parent:
            return False
        data = json.loads(side.read_text())
        _date(data.get("date"))
        want = _origin(data["origin"])
        return want is not None and want == _origin(site_url) and urlsplit(data["origin"]).path in ("", "/")
    except (OSError, ValueError, KeyError, TypeError, AttributeError, QueueError):
        return False


# ---- the one spec validator (shared by add, replay and the capture contract) ----
_capture = None


def _capture_module():
    global _capture
    if _capture is None:
        spec = importlib.util.spec_from_file_location("zs_aeo_google_capture", CAPTURE)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _capture = mod
    return _capture


def validate_spec(raw, priority, subject, label="spec"):
    """The normalized spec, or QueueError. Builds the job google_capture would get and runs ITS validate_job, so a
    spec that add accepts is one the drain will not reject (prompt ids, duplicates, surfaces, local cells)."""
    if isinstance(raw, list):
        raw = {"prompts": raw}
    if not isinstance(raw, dict) or not isinstance(raw.get("prompts"), list) or not raw["prompts"]:
        raise QueueError(f"{label}: needs a non-empty prompts list")
    prompts = []
    for i, item in enumerate(raw["prompts"], 1):
        if isinstance(item, str):
            item = {"id": f"p{i}", "type": "category", "q": item, "subject": None}
        prompts.append(item)
    if "surfaces" in raw:
        surfaces = raw["surfaces"]
    else:
        surfaces = ["google_ai_mode"] if priority == "own_site" else list(SURFACES)
    if (not isinstance(surfaces, list) or not surfaces or any(not isinstance(s, str) for s in surfaces)
            or any(s not in SURFACES for s in surfaces) or len(set(surfaces)) != len(surfaces)):
        raise QueueError(f"{label}: surfaces must be unique strings from {', '.join(SURFACES)}")
    base = raw.get("cell") if isinstance(raw.get("cell"), dict) else {k: raw[k] for k in ("kind", "city", "region") if k in raw}
    cell = dict(base)
    cell["id"] = cell.get("id") or subject
    cell.setdefault("kind", "maker")
    if cell["kind"] not in KINDS or not isinstance(cell["id"], str) or not cell["id"]:
        raise QueueError(f"{label}: cell.kind must be one of {', '.join(KINDS)} and cell.id a string")
    job = {"job_id": "aeo-validate", "priority": priority, "run": 1, "cell": cell, "surfaces": surfaces,
           "prompts": prompts}
    for k in ("hl", "gl"):
        if k in raw:
            job[k] = raw[k]
    try:
        _capture_module().validate_job(job)
    except (ValueError, TypeError) as e:
        raise QueueError(f"{label}: {e}")
    spec = {"prompts": prompts, "surfaces": surfaces, "cell": cell, "index_queries": raw.get("index_queries", 0)}
    for k in ("hl", "gl"):
        if k in job:
            spec[k] = job[k]
    iq = spec["index_queries"]
    if type(iq) is not int or iq < 0 or (iq and priority != "paid_audit"):
        raise QueueError(f"{label}: index_queries must be a whole number, and only a paid_audit has any")
    if priority == "paid_audit":
        try:
            ok = isinstance(raw.get("site_url"), str) and _origin(raw["site_url"]) is not None
            host = urlsplit(raw["site_url"]).hostname if ok else None
            ok = ok and re.fullmatch(r"[a-z0-9]([a-z0-9.-]*[a-z0-9])?", host or "") is not None
        except ValueError:
            ok = False
        if not ok:
            raise QueueError(f"{label}: a paid_audit spec needs a valid https site_url (host and port)")
        spec["site_url"] = raw["site_url"]
    return spec


def _load_spec(root, priority, client, cell, spec_path):
    if spec_path:
        p = Path(spec_path)
    elif client:
        p = Path(root) / "clients" / client / "config" / "prompts.json"
    else:
        p = Path(root) / "prospects" / cell / "cell.json"
    try:
        raw = json.loads(p.read_text())
    except (OSError, ValueError) as e:
        raise QueueError(f"cannot read the job spec {p}: {e}")
    return validate_spec(raw, priority, client or cell, label=str(p))


def _queries(spec):
    """Capture queries in one run."""
    return len(spec["prompts"]) * len(spec["surfaces"])


def run_queries(j, run_no):
    """Queries a run needs from the budget: its capture queries.

    TODO(SS-031 / ZAB-152): the paid audit's index check (`index_queries`, spec 2.9: +1 on run 1) is not wired in, so
    it is not admitted. When indexcheck runs inside run 1, add `j["index_queries"]` here for run 1 of a paid audit."""
    return j["queries"]


# ---- derive state from events (strict) ----
def _int(x):
    return type(x) is int


def _check_add(r, jobs):
    jid = r.get("job_id")
    if not isinstance(jid, str) or not _JOB.fullmatch(jid) or jid in jobs:
        raise QueueError("bad or duplicate job_id")
    pr = r.get("priority")
    if pr not in PRIORITIES:
        raise QueueError("unknown priority")
    client, cell = r.get("client"), r.get("cell")
    if pr == "prospecting":
        if client is not None or cell is None:
            raise QueueError("prospecting needs a cell and no client")
        subject = _name("cell", cell)
    else:
        if cell is not None or client is None:
            raise QueueError(f"{pr} needs a client and no cell")
        subject = _name("client", client)
    spec = validate_spec(r.get("spec"), pr, subject)
    runs = r.get("runs")
    if not _int(runs) or not 1 <= runs <= 4 or (pr in FIXED_RUNS and runs != 2):
        raise QueueError("bad runs")
    q = r.get("queries")
    if not _int(q) or q <= 0 or q != _queries(spec) or r.get("index_queries") != spec["index_queries"]:
        raise QueueError("queries do not match the spec")
    due, first = _date(r.get("due")), _date(r.get("first_due"))
    if due != first:
        raise QueueError("due and first_due differ on add")
    if pr == "care" and first.day != care_day(subject):
        raise QueueError("care due is not the client's care day")
    ref = r.get("consent_ref")
    if ref is not None and (not isinstance(ref, str) or not _REF.fullmatch(ref) or client is None):
        raise QueueError("bad consent_ref")
    if pr == "paid_audit" and not ref:
        raise QueueError("paid_audit without consent_ref")
    return {"job_id": jid, "priority": pr, "client": client, "cell": cell, "consent_ref": ref, "spec": spec,
            "runs": runs, "queries": q, "index_queries": spec["index_queries"], "due": r["due"],
            "first_due": r["first_due"], "next_run": 1, "status": "queued", "fails": 0, "last_done": None,
            "run_dirs": {}, "open": None, "reason": None}


def _derive(rows):
    """(jobs, alerts) from the events; any invalid event or transition raises QueueError."""
    jobs, alerts = {}, {}
    for n, r in enumerate(rows, 1):
        try:
            ev = r.get("ev")
            if ev in ("alert_pending", "alert_sent"):
                key = r.get("key")
                if not isinstance(key, str) or not key:
                    raise QueueError("alert needs a key")
                if ev == "alert_pending":
                    if r.get("channel") not in CHANNELS or not isinstance(r.get("msg"), str) or key in alerts:
                        raise QueueError("bad or repeated alert_pending")
                    alerts[key] = {"channel": r["channel"], "msg": r["msg"], "sent": False}
                else:
                    if key not in alerts or alerts[key]["sent"]:
                        raise QueueError("alert_sent without a pending alert")
                    alerts[key]["sent"] = True
                continue
            if ev == "add":
                job = _check_add(r, jobs)
                job["seq"], job["added"] = n, r.get("at")
                jobs[job["job_id"]] = job
                continue
            if ev not in ("start", "done", "fail", "stopped", "block"):
                raise QueueError(f"unknown event {ev!r}")
            j = jobs.get(r.get("job_id"))
            if j is None:
                raise QueueError("event for an unknown job")
            date = _date(r.get("date"))
            if ev == "block":
                if j["status"] != "queued" or not isinstance(r.get("reason"), str):
                    raise QueueError("block needs a queued job and a reason")
                j["status"], j["reason"] = "blocked", r["reason"]
                continue
            run = r.get("run")
            if not _int(run) or run != j["next_run"]:
                raise QueueError("run number does not match the job")
            if ev == "start":
                if (j["status"] != "queued" or not isinstance(r.get("run_dir"), str) or not r["run_dir"]
                        or str(date) < j["due"]):
                    raise QueueError("start needs a queued job that is due, and a run_dir")
                parts = Path(r["run_dir"]).parts
                scope, subject = ("prospects", j["cell"]) if j["priority"] == "prospecting" else ("clients", j["client"])
                if len(parts) < 5 or parts[-5:-3] != (scope, subject) or parts[-3] != "runs":
                    raise QueueError("run_dir is not this job's own scope/subject/runs folder")
                j["status"], j["open"] = "started", {"run": run, "date": str(date)}
                j["run_dirs"][str(run)] = r["run_dir"]
                continue
            if j["status"] != "started" or not j["open"] or j["open"]["run"] != run:
                raise QueueError(f"{ev} without a prior start")
            if str(date) < j["open"]["date"]:
                raise QueueError(f"{ev} is dated before its start")
            if ev == "done":
                j["open"], j["last_done"], j["next_run"] = None, str(date), run + 1
                if j["next_run"] > j["runs"]:
                    j["status"] = "complete"
                else:
                    j["status"], j["due"] = "queued", str(date + datetime.timedelta(days=1))
            elif ev == "fail":
                if not isinstance(r.get("reason"), str):
                    raise QueueError("fail needs a reason")
                j["open"], j["fails"], j["reason"] = None, j["fails"] + 1, r["reason"]
                if j["fails"] >= MAX_FAILS:
                    j["status"] = "failed"
                else:
                    j["status"], j["due"] = "queued", str(date + datetime.timedelta(days=1))
            else:   # stopped
                if not isinstance(r.get("reason"), str):
                    raise QueueError("stopped needs a reason")
                # exit 75: the job keeps its run number and folder, and waits for the next Studio day
                j["open"], j["status"], j["reason"] = None, "queued", r["reason"]
                j["due"] = str(date + datetime.timedelta(days=1))
        except (QueueError, TypeError, AttributeError, ValueError, OverflowError) as e:
            raise QueueError(f"jobs.jsonl: line {n} is not a valid event ({e})")
    return jobs, alerts


def _check_framing(path):
    """Refuse a jobs.jsonl that is a symlink or not a regular file, or whose last byte is not a newline (a torn write:
    the next append would fuse two records on one line). A missing or empty file is fine."""
    p = Path(path)
    try:
        st = os.lstat(p)
    except FileNotFoundError:
        return
    except OSError as e:
        raise QueueError(f"queue unreadable: {e}")
    if not stat.S_ISREG(st.st_mode):
        raise QueueError(f"{p} is not a regular file; refused")
    if st.st_size:
        try:
            fd = os.open(p, os.O_RDONLY | os.O_NOFOLLOW)
        except OSError as e:
            raise QueueError(f"queue unreadable: {e}")
        try:
            if os.pread(fd, 1, st.st_size - 1) != b"\n":
                raise QueueError(f"{p}: the last record has no newline (torn write); fix it by hand")
        finally:
            os.close(fd)


def _parse_unlocked(path):
    """Same rules as evidence.read_lines, for use while this process already holds the lock, plus the file type and
    framing checks of _check_framing."""
    p = Path(path)
    _check_framing(p)
    if not p.exists():
        return []
    try:
        fd = os.open(p, os.O_RDONLY | os.O_NOFOLLOW)
        try:
            data = b""
            while True:
                chunk = os.read(fd, 1 << 20)
                if not chunk:
                    break
                data += chunk
        finally:
            os.close(fd)
    except OSError as e:
        raise QueueError(f"queue unreadable: {e}")
    out = []
    for n, raw in enumerate(data.split(b"\n"), 1):
        if raw.strip():
            try:
                row = json.loads(raw)
            except ValueError:
                row = None
            if not isinstance(row, dict):
                raise QueueError(f"{p}: corrupt line {n}")
            out.append(row)
    return out


def load_all(root):
    """(jobs, alerts). A missing file is an empty queue; a corrupt or invalid line, a symlink or a torn last record
    raises. Same directory checks and shared lock as every other reader."""
    qdir = _ensure_queue_dir(root)
    try:
        with evidence.dir_lock(qdir, shared=True, optional=True):
            rows = _parse_unlocked(queue_file(root))
    except evidence.EvidenceError as e:
        raise QueueError(str(e))
    except OSError as e:
        raise QueueError(f"queue unreadable: {e}")
    return _derive(rows)


def load(root):
    return load_all(root)[0]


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


def _stamp(row):
    return dict(row, at=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))


def _append(root, row):
    qdir = _ensure_queue_dir(root)
    try:
        with evidence.dir_lock(qdir):
            _check_framing(queue_file(root))
            evidence._append_unlocked(queue_file(root), _stamp(row))
    except evidence.EvidenceError as e:
        raise QueueError(str(e))


class _Txn:
    def __init__(self, root):
        self.path = queue_file(root)

    def state(self):
        return _derive(_parse_unlocked(self.path))

    def append(self, row):
        try:
            _check_framing(self.path)
            evidence._append_unlocked(self.path, _stamp(row))
        except evidence.EvidenceError as e:
            raise QueueError(str(e))


@contextlib.contextmanager
def _txn(root):
    """Read-check-append under ONE exclusive lock (the evidence store's queue/.lock)."""
    qdir = _ensure_queue_dir(root)
    try:
        lock = evidence.dir_lock(qdir)
        lock.__enter__()
    except evidence.EvidenceError as e:
        raise QueueError(str(e))
    try:
        yield _Txn(root)
    finally:
        lock.__exit__(None, None, None)


# ---- add ----
def add_job(*args, **kw):
    try:
        return _add_job(*args, **kw)
    except (ValueError, OverflowError) as e:   # date maths, URL parsing
        raise QueueError(f"bad value: {e}")


def _add_job(root, priority, client=None, cell=None, spec_path=None, consent_ref=None, due=None, runs=None,
             today=None):
    """Append an `add` event and return the job id. Refuses a paid audit without a consent file (R5)."""
    today = today or studio_today()
    if priority not in PRIORITIES:
        raise QueueError(f"priority must be one of {', '.join(PRIORITIES)}")
    if priority == "prospecting":
        if client or not cell:
            raise QueueError("a prospecting job takes --cell and no --client")
        if consent_ref:
            raise QueueError("a prospecting job has no consent reference")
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
        raise QueueError(f"consent reference {consent_ref!r} names no <date>-<ref>.pdf in clients/{client}/consent/; "
                         "refused (R5)")
    if priority in FIXED_RUNS:
        if runs not in (None, 2):
            raise QueueError(f"a {priority} job has exactly 2 runs")
        runs = 2
    else:
        runs = DEFAULT_RUNS[priority] if runs is None else runs
    if type(runs) is not int or not 1 <= runs <= 4:
        raise QueueError("runs must be 1 to 4")
    if due:
        due_d = _date(due)
        if priority == "care" and due_d.day != care_day(subject):
            raise QueueError(f"a care job is due on the client's care day ({care_day(subject)}), not {due}")
    elif priority == "care":
        due_d = care_due(subject, today)
    else:
        due_d = today
    spec = _load_spec(root, priority, client, cell, spec_path)
    jid = f"aeo-{uuid.uuid4().hex[:12]}"
    with _txn(root) as t:
        jobs, _ = t.state()
        for j in jobs.values():
            if j["priority"] != priority or (j["client"] or j["cell"]) != subject:
                continue
            if j["status"] in ("queued", "started"):
                raise QueueError(f"job {j['job_id']} is already open for {subject} ({priority})")
            if j["first_due"] == str(due_d):
                raise QueueError(f"job {j['job_id']} already covers {subject} ({priority}) on {due_d}")
        t.append({"ev": "add", "job_id": jid, "priority": priority, "client": client, "cell": cell, "spec": spec,
                  "runs": runs, "queries": _queries(spec), "index_queries": spec["index_queries"],
                  "due": str(due_d), "first_due": str(due_d), "consent_ref": consent_ref})
    return jid


# ---- child processes ----
def _group_alive(pgid):
    try:
        os.killpg(pgid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


def _kill_group(p, grace=KILL_GRACE_S):
    """SIGTERM the child's process group, wait up to `grace` seconds (sleeping, on the monotonic clock), then SIGKILL
    what is left and wait for it to be gone."""
    pgid = p.pid
    with contextlib.suppress(ProcessLookupError, PermissionError):
        os.killpg(pgid, signal.SIGTERM)
    deadline = time.monotonic() + grace
    with contextlib.suppress(subprocess.TimeoutExpired):
        p.wait(timeout=grace)   # the leader is reaped here, so the group check below sees only the rest
    while _group_alive(pgid) and time.monotonic() < deadline:
        time.sleep(0.05)
    if _group_alive(pgid):
        with contextlib.suppress(ProcessLookupError, PermissionError):
            os.killpg(pgid, signal.SIGKILL)
        with contextlib.suppress(subprocess.TimeoutExpired):
            p.wait(timeout=5)   # reap the leader first: a zombie leader keeps the group looking alive
        end = time.monotonic() + 5
        while _group_alive(pgid) and time.monotonic() < end:
            time.sleep(0.05)
    p.wait()


def run_child(argv, timeout=CHILD_TIMEOUT_S, cwd=None, grace=KILL_GRACE_S):
    """Run a command in its own session. On a timeout or any exception (including a signal that ends the drain) the
    whole process group is terminated before this returns or raises, so the drain lock outlives the child. The child
    also inherits the drain lock's fd: if the drain is SIGKILLed, the lock stays held until the whole group exits."""
    fds = (_LOCK_FD,) if _LOCK_FD is not None else ()
    p = subprocess.Popen([str(a) for a in argv], start_new_session=True, cwd=cwd, pass_fds=fds)
    try:
        return p.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        _kill_group(p, grace)
        raise ChildTimeout(f"timed out after {timeout:g}s; process group terminated")
    except BaseException:
        _kill_group(p, grace)
        raise


# ---- default collaborators ----
def budget_config_path():
    """Where zs-google-budget reads its config: ZS_GOOGLE_BUDGET_CONFIG, else <passwd home>/.config/..., not $HOME."""
    v = os.environ.get("ZS_GOOGLE_BUDGET_CONFIG")
    if v:
        return Path(v)
    return Path(pwd.getpwuid(os.getuid()).pw_dir) / ".config/zs-google-budget/config.json"


def default_budget():
    """The zs-google-budget status as a dict, plus reserve_paid and hard_ceiling from its config (the status JSON
    does not carry them). Any failure raises QueueError (the drain then refuses and alerts)."""
    try:
        p = subprocess.run([BUDGET_BIN, "status", "--json"], capture_output=True, text=True, timeout=60)
        data = json.loads(p.stdout)
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        raise QueueError(f"budget status unreadable: {e}")
    if p.returncode != 0 or not isinstance(data, dict):
        raise QueueError(f"budget status failed (exit {p.returncode})")
    cfg_path = budget_config_path()
    if cfg_path.exists():
        try:
            cfg = json.loads(cfg_path.read_text())
        except (OSError, ValueError) as e:
            raise QueueError(f"budget config unreadable: {e}")
        for k in ("reserve_paid", "hard_ceiling"):
            if type(cfg.get(k)) is int:
                data[k] = cfg[k]
    return data


def default_runner(job_path, run_dir):
    return run_child([CAMOUFOX_PY, CAPTURE, "--job", job_path, "--run-dir", run_dir])


def audit_timeout():
    """Seconds an audit may run: its page cap plus about 60 other requests (robots, sitemaps, bot matrix), each paced by
    the Crawl-delay cap, plus 10 minutes of slack; never under 15 minutes."""
    return max(AUDIT_MIN_TIMEOUT_S, (AUDIT_MAX_PAGES + 60) * AUDIT_CRAWL_DELAY_MAX + 600)


def default_auditor(site_url, out_path, bot_probe):
    """The existing `python3 -m zs_aeo audit`; the bot-probe flag only when the caller proved written consent."""
    argv = [sys.executable, "-m", "zs_aeo", "audit", "--url", site_url, "--out", out_path]
    if bot_probe:
        argv.append("--bot-probe-with-written-consent")
    return run_child(argv, timeout=audit_timeout(), cwd=HERE)


def default_slack(channel, msg):
    """zs-slack's exit code (0 sent)."""
    try:
        return subprocess.run([SLACK_BIN, channel, msg], capture_output=True, timeout=60).returncode
    except (OSError, subprocess.SubprocessError):
        return 1


def _status(budget):
    try:
        st = budget()
    except QueueError:
        raise
    except Exception as e:
        raise QueueError(f"budget status unreadable: {e}")
    ints = ("remaining", "cap")
    if not isinstance(st, dict) or any(type(st.get(k)) is not int for k in ints):
        raise QueueError("budget status has no remaining or cap")
    for k, default in (("reserve_paid", 0), ("hard_ceiling", DEFAULT_HARD_CEILING)):
        if k in st and (type(st[k]) is not int or st[k] < 0):
            raise QueueError(f"budget status has a bad {k}")
        st.setdefault(k, default)
    return st


# ---- alerts ----
def _send(slack, channel, msg):
    try:
        rc = slack(channel, msg)
    except Exception:
        return False
    return rc is None or rc is True or (type(rc) is int and rc == 0)   # zs-slack exit code 0 means sent


def _notify(root, slack, channel, msg, key):
    """Record the alert as pending FIRST, then post it, then record it sent. A crash or a failed post leaves a pending
    record that the next drain resends. A key already sent is not sent twice."""
    recorded = False
    try:
        with _txn(root) as t:
            _, alerts = t.state()
            if key in alerts:
                if alerts[key]["sent"]:
                    return True
            else:
                t.append({"ev": "alert_pending", "key": key, "channel": channel, "msg": msg})
        recorded = True
    except (QueueError, evidence.EvidenceError, OSError):
        pass   # a corrupt or unwritable queue cannot hold the record; stderr has it
    if _send(slack, channel, msg):
        if recorded:
            with contextlib.suppress(QueueError, evidence.EvidenceError, OSError):
                _append(root, {"ev": "alert_sent", "key": key})
        return True
    print(f"warning: zs-slack {channel} failed; will retry: {msg}", file=sys.stderr)
    return False


def _retry_alerts(root, slack):
    _, alerts = load_all(root)
    for key, a in alerts.items():
        if not a["sent"] and _send(slack, a["channel"], a["msg"]):
            _append(root, {"ev": "alert_sent", "key": key})


# ---- drain ----
def _order(j):
    return (PRIORITIES.index(j["priority"]), j["due"], j["seq"])


@contextlib.contextmanager
def _signals():
    """SIGTERM and SIGINT end the drain with an exception, so run_child terminates its group before the lock drops.
    After the first one both are ignored until the drain has finished unwinding."""
    if threading.current_thread() is not threading.main_thread():
        yield
        return

    def stop(signum, frame):
        for sig in (signal.SIGTERM, signal.SIGINT):   # once shutting down, a repeat signal must not cut the group kill short
            signal.signal(sig, signal.SIG_IGN)
        raise SystemExit(128 + signum)
    old = {s: signal.signal(s, stop) for s in (signal.SIGTERM, signal.SIGINT)}
    try:
        yield
    finally:
        for s, h in old.items():
            signal.signal(s, h)


def drain(root, runner=None, budget=None, slack=None, clock=None, auditor=None, out=None):
    """Run due jobs through the capture lane. Returns the exit code."""
    runner, budget = runner or default_runner, budget or default_budget
    slack, clock = slack or default_slack, clock or studio_now
    auditor = auditor or default_auditor
    out = out or (lambda s: print(s))
    root = Path(root)

    def fatal(e):
        out(f"error: {e}")
        _notify(root, slack, "alerts", f"AEO queue drain stopped: {e}", f"drain:{_day(clock())}:{type(e).__name__}")
        return EXIT_ERROR
    try:
        qdir = _ensure_queue_dir(root)
    except (QueueError, evidence.EvidenceError, OSError) as e:
        return fatal(e)
    with _signals():
        global _LOCK_FD
        lock = evidence.dir_lock(qdir, name=".drain.lock", timeout=1.0)
        try:
            fd = lock.__enter__()
        except evidence.EvidenceError as e:   # contention only: dir_lock raises this when the lock is not taken in time
            out(f"drain not started: another drain holds the lock ({e})")
            return EXIT_LOCKED
        except OSError as e:
            return fatal(e)
        old_fd, _LOCK_FD = _LOCK_FD, fd
        try:
            return _drain_locked(root, runner, budget, slack, clock, auditor, out)
        except (QueueError, evidence.EvidenceError, OSError) as e:
            return fatal(e)
        finally:
            _LOCK_FD = old_fd
            lock.__exit__(None, None, None)


def _drain_locked(root, runner, budget, slack, clock, auditor, out):
    today = _day(clock())
    jobs, _ = load_all(root)
    _retry_alerts(root, slack)
    recovered = _recover(root, jobs, slack, clock, out)
    _repair(root, slack, clock, out)
    consecutive, code = recovered, EXIT_OK
    if consecutive >= 2:
        out("stop: two failed jobs in a row")
        _notify(root, slack, "alerts", "AEO drain stopped: two failed jobs in a row", f"consecutive:{today}")
        return EXIT_ERROR
    stale = 0
    while True:
        today = _day(clock())    # refreshed before every admission
        st = _status(budget)
        if st.get("date") not in (None, str(today)):   # the budget's Studio day must be the due list's day
            stale += 1
            if stale > 3:
                raise QueueError(f"budget status is for {st.get('date')}, the Studio day is {today}")
            continue
        stale = 0
        if st.get("cooldown_until"):
            out(f"stop: cool-down until {st['cooldown_until']}")
            code = EXIT_STOP
            break
        if st["remaining"] <= 0:
            out("stop: daily cap reached")
            break
        job, run, blocked, due = _claim(root, st, today, out)
        for jid in blocked:
            _post_terminal(root, jid, slack, clock, out)
        if blocked:
            continue
        if job is None:
            out("stop: no job due that fits the budget left today" if due else "stop: nothing due")
            break
        outcome = _run_job(root, job, run, runner, auditor, slack, clock, out)
        if outcome == "done":
            consecutive = 0
        elif outcome == "fail":
            consecutive += 1
            if consecutive >= 2:
                out("stop: two failed jobs in a row")
                _notify(root, slack, "alerts", "AEO drain stopped: two failed jobs in a row", f"consecutive:{today}")
                code = EXIT_ERROR
                break
        else:   # stopped by the capture lane (budget, CAPTCHA, block, sign-in)
            code = EXIT_STOP
            break
    return code


def _claim(root, st, today, out):
    """Pick the next job and claim it (run folder, job file, `start` event) inside ONE enqueue-lock transaction, so a
    job added meanwhile cannot lose its slots to a lower priority. Returns (job, run, ids blocked, due list)."""
    blocked, job, run = [], None, None
    with _txn(root) as t:
        jobs, _ = t.state()
        due = sorted((j for j in jobs.values() if j["status"] == "queued" and j["due"] <= str(today)), key=_order)
        for j in due:
            need = run_queries(j, j["next_run"])
            if need > st["hard_ceiling"]:
                t.append({"ev": "block", "job_id": j["job_id"], "date": str(today),
                          "reason": f"needs {need} queries; the hard ceiling is {st['hard_ceiling']}"})
                blocked.append(j["job_id"])
                break
            if need > st["cap"]:
                out(f"defer {j['job_id']}: needs {need} queries, today's cap is {st['cap']}")
                continue
            if j["priority"] == "paid_audit" and consent_file(root, j["client"], j["consent_ref"]) is None:
                t.append({"ev": "block", "job_id": j["job_id"], "date": str(today),
                          "reason": "consent file missing; refused (R5)"})
                blocked.append(j["job_id"])
                break
            avail = st["remaining"] if j["priority"] == "paid_audit" else st["remaining"] - st["reserve_paid"]
            if need <= avail:
                job = j
                break
            out(f"skip {j['job_id']}: needs {need} queries, {avail} usable today")
        if job is not None:
            run_no = job["next_run"]
            run = _open_run(root, job, run_no, today)
            run.write(f"out/job-run{run_no}.json", json.dumps(_job_json(job, run_no), indent=1).encode())
            t.append({"ev": "start", "job_id": job["job_id"], "run": run_no, "date": str(today),
                      "run_dir": str(run.path)})
    return job, run, blocked, due


def _scope_subject(j):
    return ("prospects", j["cell"]) if j["priority"] == "prospecting" else ("clients", j["client"])


def _owned_run(root, j, run_no, rd):
    """The Run at `rd`, only when it is this job's own: inside the evidence root, a manifest that names the job's scope
    and subject, and a job file that names this job id and run. Anything else raises QueueError (fail closed)."""
    if not Path(rd).exists():
        raise evidence.EvidenceError(f"run folder {rd} is missing")
    run = evidence.Run(rd, root)
    scope, subject = _scope_subject(j)
    try:
        m = evidence._load_manifest(run.path)
        jf = json.loads((run.path / "out" / f"job-run{run_no}.json").read_text())
        ok = m["scope"] == scope and m["name"] == subject and jf.get("job_id") == f"{j['job_id']}-r{run_no}"
    except (evidence.EvidenceError, OSError, ValueError, AttributeError):
        ok = False
    if not ok:
        raise QueueError(f"run folder {rd} does not belong to job {j['job_id']} run {run_no}")
    return run


def _event_day(root, jid, clock):
    """Today (Studio), but never before the open run's start date: a clock that stepped back must not write an event
    that replay rejects."""
    d = _day(clock())
    j = load(root)[jid]
    if j["open"] and str(d) < j["open"]["date"]:
        d = _date(j["open"]["date"])
    return d


def _recover(root, jobs, slack, clock, out):
    """Under the drain lock no other drain is alive, so a job still `started` belongs to a dead one. A run that was
    sealed (and verifies, and is this job's own) before the drain died is completed with `done`; any other is failed.
    Returns how many jobs it failed."""
    n = 0
    for j in list(jobs.values()):
        if j["status"] != "started":
            continue
        jid, run_no = j["job_id"], j["open"]["run"]
        rd = j["run_dirs"][str(run_no)]
        try:
            sealed = _owned_run(root, j, run_no, rd).sealed and not evidence.verify(rd, root)
        except evidence.EvidenceError:
            sealed = False
        if sealed:
            _append(root, {"ev": "done", "job_id": jid, "run": run_no, "date": str(_event_day(root, jid, clock))})
            out(f"recovered {jid} run {run_no}: sealed before the drain died; recorded done")
            _finish_job(root, jid, slack, clock, out)
            continue
        _fail(root, jid, run_no, "the drain died mid-job", slack, clock, out)
        n += 1
    return n


def _fail(root, jid, run_no, reason, slack, clock, out):
    _append(root, {"ev": "fail", "job_id": jid, "run": run_no, "date": str(_event_day(root, jid, clock)),
                   "reason": reason})
    out(f"failed {jid} run {run_no}: {reason}")
    _post_terminal(root, jid, slack, clock, out)


def _terminal_alert(j):
    """(channel, key, message) of the alert a job's terminal state owes, or None."""
    who = j["client"] or j["cell"]
    if j["status"] == "failed":
        return "alerts", f"fail2:{j['job_id']}", f"AEO job {j['job_id']} ({j['priority']}, {who}) failed twice; a person must look"
    if j["status"] == "blocked":
        return "alerts", f"block:{j['job_id']}", f"AEO job {j['job_id']} ({j['priority']}, {who}) blocked: {j['reason']}"
    if j["status"] == "complete" and j["priority"] in ("paid_audit", "care"):
        return "inbox", f"inbox:{j['job_id']}", f"AEO {j['priority']} capture finished; draft build needed for {j['client']}"
    return None


def _post_terminal(root, jid, slack, clock, out):
    """After a fail or a block: a job that ended gets its alert, its run folder finalized as failed and, for care, next
    month's job."""
    j = load(root)[jid]
    alert = _terminal_alert(j)
    if alert:
        _notify(root, slack, alert[0], alert[2], alert[1])
    if j["status"] == "failed":
        _finalize_failed(root, j, slack, out)
    if j["status"] in ("failed", "blocked") and j["priority"] == "care":
        _schedule_next_care(root, j, _day(clock()), out)


def _finalize_failed(root, j, slack, out):
    """Seal the last run folder of a terminally failed job (with a failure note) so retention can expire it."""
    rd = j["run_dirs"].get(str(j["next_run"]))
    if not rd:
        return
    try:
        run = _owned_run(root, j, j["next_run"], rd)
        if run.sealed:
            return
        run.write("out/failed.json", json.dumps({"state": "failed", "reason": j["reason"]}).encode())
        run.seal()
    except (evidence.EvidenceError, OSError) as e:
        _notify(root, slack, "alerts", f"AEO failed run of {j['job_id']} could not be sealed: {e}", f"seal:{j['job_id']}")


def _repair(root, slack, clock, out):
    """Idempotent repair on every drain start: complete runs sealed, failed runs finalized, care recurrence present,
    and any terminal alert whose intent was never recorded (a crash right after the event) recorded and sent."""
    jobs, alerts = load_all(root)
    for j in jobs.values():
        alert = _terminal_alert(j)
        if alert and alert[1] not in alerts:
            _notify(root, slack, alert[0], alert[2], alert[1])
        if j["status"] == "complete":
            for run_no, rd in j["run_dirs"].items():
                try:
                    run = _owned_run(root, j, int(run_no), rd)
                    if not run.sealed:
                        run.seal()
                        out(f"repair: sealed {rd}")
                except (evidence.EvidenceError, OSError) as e:
                    _notify(root, slack, "alerts", f"AEO complete run {rd} is not sealed: {e}", f"seal:{rd}")
        elif j["status"] == "failed":
            _finalize_failed(root, j, slack, out)
        if j["priority"] == "care" and j["status"] in ("complete", "failed", "blocked"):
            _schedule_next_care(root, j, _day(clock()), out)


def _schedule_next_care(root, j, today, out):
    """Queue the client's next care job unless one already follows this job or sits in the target month."""
    with _txn(root) as t:
        jobs, _ = t.state()
        mine = [k for k in jobs.values() if k["priority"] == "care" and k["client"] == j["client"]]
        if any(k["first_due"] > j["first_due"] for k in mine):
            return
        done_d = _date(j["last_done"]) if j["last_done"] else today
        try:
            nxt = next_care_due(j["client"], _date(j["first_due"]), max(today, done_d))
        except (ValueError, OverflowError) as e:
            raise QueueError(f"next care date out of range: {e}")
        if any(k["first_due"][:7] == str(nxt)[:7] for k in mine):
            return
        t.append({"ev": "add", "job_id": f"aeo-{uuid.uuid4().hex[:12]}", "priority": "care", "client": j["client"],
                  "cell": None, "spec": j["spec"], "runs": j["runs"], "queries": j["queries"],
                  "index_queries": j["index_queries"], "due": str(nxt), "first_due": str(nxt),
                  "consent_ref": j["consent_ref"]})
    out(f"care: {j['client']} next job due {nxt}")


def _job_json(j, run_no):
    spec = j["spec"]
    job = {"job_id": f"{j['job_id']}-r{run_no}", "priority": j["priority"], "cell": spec["cell"], "run": run_no,
           "surfaces": spec["surfaces"], "prompts": spec["prompts"]}
    for k in ("hl", "gl"):
        if k in spec:
            job[k] = spec[k]
    return job


def _open_run(root, j, run_no, today):
    scope, name = ("prospects", j["cell"]) if j["priority"] == "prospecting" else ("clients", j["client"])
    prev = j["run_dirs"].get(str(run_no))
    if prev:   # a retry of the same run resumes in its folder, if it is this job's own
        try:
            run = _owned_run(root, j, run_no, prev)
            if not run.sealed:
                return run
        except evidence.EvidenceError:
            pass   # the folder is gone: start a new one
    return evidence.open_run(scope, name, str(today), {evidence.ENV_ROOT: str(root)})


def _site_audit(root, j, run, auditor):
    """Paid audit, run 1: the site audit through the injectable collaborator. The bot-probe flag only with the consent
    file, re-checked now. Returns an error text or None."""
    if (run.path / "out" / "audit.json").exists():
        return None   # a resumed run already has it
    bot = probe_authorized(root, j["client"], j["consent_ref"], j["spec"]["site_url"])
    with tempfile.TemporaryDirectory() as d:
        target = Path(d) / "audit.json"
        rc = auditor(j["spec"]["site_url"], str(target), bot)
        if rc != 0:
            return f"site audit exit {rc}"
        try:
            run.write("out/audit.json", target.read_bytes())
        except OSError as e:
            return f"site audit wrote no output: {e}"
    return None


def _run_job(root, j, run, runner, auditor, slack, clock, out):
    run_no = j["next_run"]
    name = j["cell"] if j["priority"] == "prospecting" else j["client"]
    out(f"start {j['job_id']} ({j['priority']}, {name}) run {run_no}")
    try:
        if j["priority"] == "paid_audit" and run_no == 1:
            err = _site_audit(root, j, run, auditor)
            if err:
                _fail(root, j["job_id"], run_no, err, slack, clock, out)
                return "fail"
        rc = runner(run.path / "out" / f"job-run{run_no}.json", run.path)
    except Exception as e:   # a BaseException (a killed drain) is not caught: the job stays `started`
        rc = f"{type(e).__name__}: {e}"
    if rc == 0:
        try:
            run.seal()   # seal first, then `done`, then the next care job
        except (evidence.EvidenceError, OSError) as e:
            _fail(root, j["job_id"], run_no, f"seal failed: {e}", slack, clock, out)
            return "fail"
        # sampled at completion: a run that crossed midnight is due the day after this
        _append(root, {"ev": "done", "job_id": j["job_id"], "run": run_no,
                       "date": str(_event_day(root, j["job_id"], clock))})
        out(f"done {j['job_id']} run {run_no}")
        _finish_job(root, j["job_id"], slack, clock, out)
        return "done"
    if rc == EXIT_STOP:
        _append(root, {"ev": "stopped", "job_id": j["job_id"], "run": run_no,
                       "date": str(_event_day(root, j["job_id"], clock)),
                       "reason": "capture stopped (exit 75): budget, CAPTCHA, block or sign-in"})
        out(f"stopped {j['job_id']} run {run_no}: capture exit 75")
        return "stopped"
    _fail(root, j["job_id"], run_no, rc if isinstance(rc, str) else f"capture exit {rc}", slack, clock, out)
    return "fail"


def _finish_job(root, jid, slack, clock, out):
    """After `done`: when the last run is complete, tell the inbox and queue the next care job."""
    j = load(root)[jid]
    if j["status"] != "complete":
        return
    alert = _terminal_alert(j)
    if alert:
        _notify(root, slack, alert[0], alert[2], alert[1])
    if j["priority"] == "care":
        _schedule_next_care(root, j, _day(clock()), out)


# ---- CLI ----
def add_arguments(ap):
    sub = ap.add_subparsers(dest="qcmd", required=True)
    a = sub.add_parser("add", allow_abbrev=False, help="queue a job: one client or cell, several runs")
    a.add_argument("--priority", required=True, choices=PRIORITIES)
    a.add_argument("--client", help="client slug (paid_audit, care, own_site)")
    a.add_argument("--cell", help="prospect cell (prospecting)")
    a.add_argument("--spec", help="job spec file; default clients/<slug>/config/prompts.json or prospects/<cell>/cell.json")
    a.add_argument("--consent-ref", help="consent reference naming <date>-<ref>.pdf in clients/<slug>/consent/ (paid_audit needs it)")
    a.add_argument("--due", help="YYYY-MM-DD; default today, or the client's care day")
    a.add_argument("--runs", type=int, help="runs in the job (default 2; own_site 1; paid_audit and care are always 2)")
    ls = sub.add_parser("list", allow_abbrev=False, help="list jobs with derived state")
    ls.add_argument("--json", action="store_true")
    ls.add_argument("--open", action="store_true", help="hide complete and failed jobs (queued, started and blocked stay)")
    sub.add_parser("drain", allow_abbrev=False, help="run due jobs through the capture lane (stops on cap, cool-down, CAPTCHA)")


def main(args):
    try:
        try:
            root = evidence.root()
        except evidence.EvidenceError as e:
            if args.qcmd == "drain":   # no ledger to drain, but the stop must still reach #agent-alerts
                default_slack("alerts", f"AEO queue drain stopped: {e}")
            raise
        if args.qcmd == "add":
            jid = add_job(root, args.priority, args.client, args.cell, args.spec, args.consent_ref, args.due, args.runs)
            print(jid)
            return 0
        if args.qcmd == "list":
            views = sorted((_view(j) for j in load(root).values()), key=lambda v: (v["due"], v["job_id"]))
            if args.open:
                views = [v for v in views if v["status"] in ("queued", "started", "blocked")]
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
