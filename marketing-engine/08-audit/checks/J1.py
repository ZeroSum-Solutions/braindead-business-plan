"""J1 (CMD): the nine launchd jobs. Lints each plist with plutil here, reads each Label and ProgramArguments, compares every schedule with the
table in the ops PIPELINE.md, asks launchctl whether each label is loaded, reads the persisted state files, reads the `runs` rows of the
Monday dry run, the alert receipts and the quiet inbox runs, and parses every job's structured argv without executing a handler so a job that
names a command that does not exist is found here, not at 06:30."""
import html
import json
import os
import plistlib
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from datetime import datetime
from decimal import Decimal
from pathlib import Path


L = "02-stack/launchd"
JOBS = ["brief", "cut", "inbox", "measure", "intel", "week", "aeo", "digest", "verify"]
# (job -> expected StartCalendarInterval as a set of (weekday|None, hour, minute); None means "not calendar based")
CAL = {"brief": {(None, 6, 30)}, "measure": {(None, 21, 0)}, "intel": {(0, 18, 0)}, "week": {(1, 7, 0)}, "aeo": {(3, 7, 0)},
       "digest": {(5, 15, 0)}, "verify": {(None, 23, 0)}}
INBOX = {(None, h, m) for h in range(7, 22) for m in (0, 30)} | {(None, 22, 0)}
# python weekday of each weekly job's slot date (launchd 0 = Sunday)
SLOT_WD = {"intel": 6, "week": 0, "aeo": 2, "digest": 4}
# ops tests that prove the behaviours the row names; each must run and pass here
NAMED_TESTS = ["test_run_once_then_rerun_is_a_no_op", "test_catch_up_after_sleep_runs_once_and_closes_the_rest",
               "test_quiet_inbox_runs_no_model_step", "test_failure_posts_one_alert_line_with_the_log_path_and_keeps_the_slot_open",
               "test_drill_alerts_tagged_and_never_moves_the_watermark", "test_dry_run_writes_rows_leaves_state_alone_and_repeats_as_a_no_op",
               "test_lost_state_file_is_rebuilt_from_the_runs_table"]


def cal_set(d):
    items = d if isinstance(d, list) else [d] if d else []
    # an entry with any other key (Month, Day) is not the daily/weekly trigger the table names: keep it distinct
    return {(i.get("Weekday"), i.get("Hour"), i.get("Minute")) if isinstance(i, dict) and set(i) <= {"Weekday", "Hour", "Minute"}
            else ("bad entry", json.dumps(i, sort_keys=True, default=str)) for i in items}


def _live_schedule(text, expected):
    """Compare launchd's registered triggers, not the plist currently on disk."""
    block = re.search(r"^\tevent triggers = \{\n(.*?)^\t\}", text, re.M | re.S)
    if not block or expected is None:
        return False
    events = re.findall(r"^\t\t[^\n]+ => \{\n(.*?)^\t\t\}", block.group(1), re.M | re.S)
    calendars, watches = [], []
    for event in events:
        stream = re.search(r"^\t\t\tstream = (.+)$", event, re.M)
        desc = re.search(r"^\t\t\tdescriptor = \{\n(.*?)^\t\t\t\}", event, re.M | re.S)
        if not stream or not desc:
            return False
        body = desc.group(1)
        if stream.group(1) == "com.apple.launchd.calendarinterval":
            fields = re.findall(r'^\t{4}"(Weekday|Hour|Minute)" => (\d+)$', body, re.M)
            if len(fields) != len(body.splitlines()) or len(dict(fields)) != len(fields):
                return False
            calendars.append({k: int(v) for k, v in fields})
        elif stream.group(1) == "com.apple.fsevents.matching":
            paths = re.fullmatch(r'\t{4}"WatchPaths" => \[\n(.*?)\t{4}\]\n', body, re.S)
            if not paths:
                return False
            entries = re.findall(r'^\t{5}\d+ = "([^"\n]+)"$', paths.group(1), re.M)
            if len(entries) != len(paths.group(1).splitlines()):
                return False
            watches.extend(entries)
        else:
            return False
    want = expected.get("StartCalendarInterval", [])
    want = want if isinstance(want, list) else [want]
    interval = re.findall(r"^\trun interval = (.+)$", text, re.M)
    si = expected.get("StartInterval")
    return (bool(events) and len(calendars) == len(want) and cal_set(calendars) == cal_set(want)
            and watches == expected.get("WatchPaths", []) and interval == ([f"{si} seconds"] if si is not None else []))


def _live_execution(text, expected, root):
    """Return the validated live environment, or False, without exposing values."""
    if not isinstance(expected, dict):
        return False
    wanted = expected.get("EnvironmentVariables")
    if not isinstance(wanted, dict) or wanted.get("ZS_ENGINE_ROOT") != str(root) or expected.get("WorkingDirectory") != str(root):
        return False
    blocks = {}
    for name, body in re.findall(r"^\t(inherited environment|default environment|environment) = \{\n(.*?)^\t\}", text, re.M | re.S):
        if name in blocks:
            return False
        values = {}
        for line in body.splitlines():
            entry = re.fullmatch(r"\t\t([A-Za-z_][A-Za-z0-9_]*) => (.*)", line)
            if not entry or entry[1] in values:
                return False
            values[entry[1]] = entry[2]
        if "TZ" in values and values["TZ"] != wanted.get("TZ"):
            return False
        blocks[name] = values
    if "environment" not in blocks or any(blocks["environment"].get(k) != v for k, v in wanted.items()):
        return False
    effective = {}
    for name in ("default environment", "inherited environment", "environment"):
        effective.update(blocks.get(name, {}))
    for key, value in effective.items():
        if (key in wanted or key in {"HOME", "PATH", "LANG", "LC_ALL", "LC_CTYPE", "SHELL", "ENV", "BASH_ENV", "VIRTUAL_ENV"}
                or key.startswith(("ZS_", "PYTHON", "UV_", "DYLD_"))):
            if key not in wanted or value != wanted[key]:
                return False
    for key, field in (("WorkingDirectory", "working directory"), ("RootDirectory", "root directory"),
                       ("StandardOutPath", "stdout path"), ("StandardErrorPath", "stderr path")):
        values = re.findall(r"^\t" + field + r" = (.*)$", text, re.M)
        if values != ([expected[key]] if key in expected else []):
            return False
    return effective


def _iso(s):
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def _when(row):
    dt = _iso(row.get("finished_at") or row.get("started_at"))
    return dt.timestamp() if dt and dt.tzinfo else None


def _alert_when(row, alert):
    """Event time of a validated receipt: Slack's post time, or the suppression time."""
    return (Decimal(alert["detail"].strip().removeprefix("posted ts=")) if alert["sent"]
            else Decimal(str(_when(row))))


def _run_key(row):
    return row.get("run_id"), row.get("step"), row.get("slot_date")


def _slot_ok(job, slot, installed):
    """Require the scheduler's canonical slot key and the job's scheduled day/time."""
    from ops import jobs, slots

    if not isinstance(slot, str):
        return False
    spec = jobs.get(job)
    try:
        dt = slots.parse_slot(spec, slot)
    except ValueError:
        return False
    if slots.slot_key(spec, dt) != slot:
        return False
    if job == "inbox":
        return (None, dt.hour, dt.minute) in INBOX
    return job not in SLOT_WD or dt.weekday() == SLOT_WD[job]


def _completion(rows, job):
    """ops.state.completion_rows recomputed here: end rows that closed a slot, never a dry run, drill or step row."""
    out = []
    for r in rows:
        if r.get("step") != job or r.get("event") != "end":
            continue
        data = r.get("data") or {}
        if data.get("dry_run") or data.get("drill") or data.get("step_done") or data.get("note"):
            continue
        if ("complete" in data and data["complete"]) or ("complete" not in data and r.get("status") == "ok"):
            out.append(r)
    return out


def _baseline_ok(row, job, installed):
    from ops import jobs, slots

    at = installed or _iso(row.get("finished_at") or row.get("started_at"))
    slot = row.get("slot_date")
    return bool(at and at.tzinfo and _slot_ok(job, slot, None)
                and slots.parse_slot(jobs.get(job), slot) <= at.astimezone().replace(tzinfo=None))


def _slack_history(oldest, latest):
    """Fetch raw #agent-alerts messages independently of ops readback; keep the credential in memory."""
    env = {k: v for k, v in os.environ.items() if k in ("HOME", "PATH", "USER", "LOGNAME", "TMPDIR", "SHELL")}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        cp = subprocess.run(["zsvault", "get", "slack_zs_agents_bot"], capture_output=True, text=True,
                            timeout=30, stdin=subprocess.DEVNULL, env=env)
    except (OSError, subprocess.SubprocessError):
        return {}, "Slack credential unavailable"
    token = cp.stdout.strip() if cp.returncode == 0 else ""
    if not token or "\n" in token or "\r" in token:
        return {}, "Slack credential unavailable"
    found, cursor = {}, ""
    for _ in range(50):
        params = {"channel": "C0CGG0R476G", "oldest": oldest, "latest": latest, "inclusive": "true", "limit": "200"}
        if cursor:
            params["cursor"] = cursor
        req = urllib.request.Request("https://slack.com/api/conversations.history?" + urllib.parse.urlencode(params),
                                     headers={"Authorization": "Bearer " + token}, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=20) as response:
                doc = json.load(response)
        except (OSError, ValueError):
            return {}, "Slack history request failed"
        if not isinstance(doc, dict) or doc.get("ok") is not True or not isinstance(doc.get("messages"), list):
            return {}, "Slack history did not return messages"
        for message in doc["messages"]:
            if not isinstance(message, dict) or not isinstance(message.get("ts"), str) or not isinstance(message.get("text"), str):
                return {}, "Slack history contains a malformed message"
            found[message["ts"]] = message["text"]
        if doc.get("has_more") is not True:
            return found, None
        meta = doc.get("response_metadata")
        next_cursor = meta.get("next_cursor") if isinstance(meta, dict) else None
        if not isinstance(next_cursor, str) or not next_cursor or next_cursor == cursor:
            return {}, "Slack history pagination incomplete"
        cursor = next_cursor
    return {}, "Slack history pagination limit reached"


def _slack_text(text):
    return re.sub(r"<([a-z][a-z0-9+.-]*://[^|>]+)(\|[^>]*)?>", r"\1", html.unescape(text))


def _model_calls(rows, parent):
    """Count explicit descendants; an overlapping call without ancestry cannot prove zero."""
    start, end = _iso(parent.get("started_at")), _iso(parent.get("finished_at"))
    if not parent.get("run_id") or not start or not end or not start.tzinfo or not end.tzinfo or start > end:
        return None
    starts = [i for i, r in enumerate(rows) if r.get("pipeline") == "ops" and r.get("event") == "start"
              and _run_key(r) == _run_key(parent)]
    stop = next(i for i, r in enumerate(rows) if r is parent)
    if len(starts) > 1 or (starts and starts[0] >= stop):
        return None
    ops_ids = {r.get("run_id") for r in rows if r.get("pipeline") == "ops" and r.get("step") in JOBS
               and r.get("event") in ("start", "end")}
    parents = {}
    for r in rows:
        for source in (r, r.get("data") or {}):
            if "parent_run_id" in source:
                parents.setdefault(r.get("run_id"), []).append(source["parent_run_id"])
    count = 0
    for i, r in enumerate(rows):
        if r.get("event") != "model_call":
            continue
        rid, visited, related = r.get("run_id"), set(), None
        while isinstance(rid, str) and rid and rid not in visited:
            if rid == parent["run_id"]:
                related = True
                break
            visited.add(rid)
            refs = parents.get(rid, [])
            if not refs:
                if rid in ops_ids:
                    related = False
                break
            if any(ref != refs[0] for ref in refs):
                break
            rid = refs[0]
            if rid is None:                    # explicitly recorded standalone root
                related = False
                break
        if related is True:
            count += 1
        elif related is None:
            if starts and starts[0] < i < stop:
                return None
            at = _iso(r.get("created_at") or r.get("finished_at") or r.get("started_at"))
            if not at or not at.tzinfo:
                return None
            if start <= at <= end:
                return None
    return count


def run(ctx):
    parts = []
    plists, bad_lint, bad_label, bad_args, bad_sched = {}, [], [], [], []
    for j in JOBS:
        rel = f"{L}/com.zs.zab.engine.{j}.plist"
        if not ctx.exists(rel):
            bad_lint.append(f"{j} missing")
            continue
        lint = ctx.sh(["plutil", "-lint", str(ctx.path(rel))], timeout=30, cache=False)
        if not lint.ok:
            bad_lint.append(j)
        js = ctx.sh(["plutil", "-convert", "json", "-o", "-", str(ctx.path(rel))], timeout=30, cache=False)
        try:
            d = json.loads(js.out)
        except ValueError:
            bad_lint.append(f"{j} unreadable")
            continue
        plists[j] = d
        if d.get("Label") != f"com.zs.zab.engine.{j}":
            bad_label.append(j)
        pa = d.get("ProgramArguments", [])
        if pa != ["{{ENGINE_ROOT}}/bin/engine", "ops", "run", j]:
            bad_args.append(j)
        c = d.get("StartCalendarInterval")
        if j != "cut" and ("WatchPaths" in d or "StartInterval" in d):
            bad_sched.append(f"{j}: has WatchPaths/StartInterval")
        if d.get("Disabled"):
            bad_sched.append(f"{j}: Disabled")
        if j in CAL:
            if cal_set(c) != CAL[j]:
                bad_sched.append(f"{j}: {sorted(cal_set(c), key=str)[:2]}")
        elif j == "inbox":
            if cal_set(c) != INBOX or not isinstance(c, list) or len(c) != 31:
                bad_sched.append(f"inbox: {len(c or [])} triggers")
        elif j == "cut":
            si = d.get("StartInterval")
            if d.get("WatchPaths") != ["{{ENGINE_ROOT}}/assets/raw"] or c is not None or not (isinstance(si, int) and not isinstance(si, bool) and si > 0):
                bad_sched.append(f"cut: WatchPaths {d.get('WatchPaths')}; StartInterval {si}")
    parts.append(("the nine plists com.zs.zab.engine.<job>.plist exist in 02-stack/launchd/ and each passes plutil -lint run here", len(plists) == 9 and not bad_lint, f"{len(plists)} read; problems {bad_lint}"))
    parts.append(("each Label equals its file name and each runs `bin/engine ops run <job>` for its own job", len(plists) == 9 and not bad_label and not bad_args, f"label {bad_label}; args {bad_args}"))
    parts.append(("each schedule equals the ops PIPELINE.md table (brief 06:30, cut on a drop in assets/raw, inbox every 30 min 07:00-22:00 as 31 triggers, measure 21:00, intel Sun 18:00, week Mon 07:00, aeo Wed 07:00, digest Fri 15:00, verify 23:00)", len(plists) == 9 and not bad_sched, f"{bad_sched}"))

    # installed and loaded
    from ops import state as opstate                 # root_id only: state_dir()/log_dir() create directories
    uid = os.getuid()
    notloaded, wrongroot, badinst, state_paths = [], [], [], {}
    home = Path(os.path.expanduser("~"))
    root = Path(ctx.root).resolve()
    rid = opstate.root_id(root)
    log_dir = os.environ.get("ZS_OPS_LOG_DIR") or str(home / "Library" / "Logs" / "zs-agent-business" / "ops" / rid)
    engine_bin = str(root / "bin" / "engine")
    for j in JOBS:
        label = f"com.zs.zab.engine.{j}"
        inst = home / "Library/LaunchAgents" / f"{label}.plist"
        expected = None
        try:
            text = ctx.path(f"{L}/{label}.plist").read_bytes().decode("utf-8")
            for tok, val in (("{{ENGINE_ROOT}}", str(root)), ("{{HOME}}", str(home)), ("{{LOG_DIR}}", log_dir)):
                text = text.replace(tok, val)
            expected = plistlib.loads(text.encode("utf-8"))
        except (OSError, ValueError, plistlib.InvalidFileException):
            badinst.append(f"{j} template unreadable")
        lc = ctx.sh(["launchctl", "print", f"gui/{uid}/{label}"], timeout=30, cache=False)
        facts = {}
        for line in lc.out.splitlines():
            m = re.match(r"^\t(path|program|state) = (.*)$", line)
            if m:
                facts.setdefault(m.group(1), m.group(2).strip())
        am = re.search(r"^\targuments = \{\n(.*?)^\t\}", lc.out, re.M | re.S)
        lc_args = [a.strip() for a in am.group(1).splitlines() if a.strip()] if am else None
        live_env = _live_execution(lc.out, expected, root)
        if not lc.ok or "state" not in facts:
            notloaded.append(j)
        elif facts.get("path") != str(inst) or facts.get("program") != engine_bin or lc_args != [engine_bin, "ops", "run", j]:
            notloaded.append(f"{j} loaded from {facts.get('path')} running {facts.get('program')} {lc_args}")
        elif not _live_schedule(lc.out, expected):
            notloaded.append(f"{j} live triggers differ from its expected schedule")
        elif not live_env:
            notloaded.append(f"{j} live execution environment or paths differ from its rendered plist")
        else:
            override = live_env.get("ZS_OPS_STATE_DIR")
            sd = Path(override) if override else Path(live_env.get("HOME") or home) / ".local/state/zs-agent-business/ops" / rid
            state_paths[j] = root / sd / f"{j}.json"
        if not inst.is_file():
            badinst.append(j)
            continue
        if not ctx.sh(["plutil", "-lint", str(inst)], timeout=30, cache=False).ok:
            badinst.append(f"{j} lint")
        try:
            d = plistlib.loads(inst.read_bytes())
        except (OSError, ValueError, plistlib.InvalidFileException):
            badinst.append(f"{j} unreadable")
            continue
        if d.get("ProgramArguments") != [engine_bin, "ops", "run", j]:
            wrongroot.append(j)
        elif expected is not None and d != expected:
            diff = sorted(k for k in set(d) | set(expected) if d.get(k) != expected.get(k))
            badinst.append(f"{j} differs from its 02-stack/launchd template in {diff[:4]}")
    parts.append(("launchctl print (run here) shows all nine labels loaded in gui/<uid>, each from its ~/Library/LaunchAgents plist, running `<this root>/bin/engine ops run <job>` with the expected live triggers, environment and execution paths", not notloaded, f"not loaded or differs from rendered plist {notloaded[:3]}"))
    parts.append(("the installed plists in ~/Library/LaunchAgents lint, run `<this root>/bin/engine ops run <job>` and equal the 02-stack/launchd template filled for this root (same schedule, no Disabled)", not badinst and not wrongroot, f"missing or bad {badinst[:3]}; wrong argv {wrongroot}"))

    # persisted state (path derived here without creating it)
    all_runs = ctx.jsonl("data/runs.jsonl")
    runs = [r for r in all_runs if r.get("pipeline") == "ops"]
    st, nowm = {}, []
    for j in JOBS:
        if j not in state_paths:
            nowm.append(f"{j} has no validated live state path")
            continue
        p = state_paths[j]
        try:
            st[j] = json.loads(p.read_text())
        except (OSError, ValueError):
            nowm.append(j)
            continue
        if not isinstance(st[j], dict):
            nowm.append(f"{j} not an object")
            st.pop(j)
            continue
        inst_at = _iso(st[j].get("installed_at"))
        closed = _completion(runs, j)
        if not inst_at:
            durable = [r for r in closed if r.get("run_id") and r.get("status") in ("ok", "skipped") and _when(r) is not None]
            backed = (bool(durable) and st[j].get("seen") == {k: True for r in durable for k in (r.get("data") or {}).get("seen_add", [])}
                      if j == "cut" else any(r.get("slot_date") == st[j].get("watermark") for r in durable))
            if st[j].get("installed_at") is not None or not backed:
                nowm.append(f"{j} has no install time or durable recovery evidence")
        if j == "cut":
            if not isinstance(st[j].get("seen", {}), dict):
                nowm.append("cut seen is not a per-drop key map")
            elif st[j].get("seen", {}) != {k: True for r in closed for k in (r.get("data") or {}).get("seen_add", [])}:
                nowm.append("cut seen differs from durable completion keys")
            continue
        if any(not _baseline_ok(r, j, inst_at) for r in closed if (r.get("data") or {}).get("baseline")):
            nowm.append(f"{j} baseline is invalid or later than installation/its durable record")
        wm = st[j].get("watermark")
        if not wm or not _slot_ok(j, wm, inst_at):
            nowm.append(f"{j} watermark {wm!r} is not a {j} slot key")
            continue
        comp = {r.get("slot_date") for r in closed if r.get("slot_date")}
        if wm != max(comp, default=None):
            nowm.append(f"{j} watermark {wm} is not the newest durable baseline/completion slot {max(comp, default=None)}")
    parts.append(("each job has a persisted state file with an installed_at time or durable recovery evidence, and a watermark that is a real slot key of that job and either the install baseline or the newest slot a real run closed in the runs table (cut keeps per-drop keys)", len(st) == 9 and not nowm, f"{len(state_paths)} validated live state paths; problems {nowm[:4]}"))

    # runs rows
    wk = [r for r in runs if r.get("step") == "week" and (r.get("data") or {}).get("dry_run") and not (r.get("data") or {}).get("note")]
    pairs = []
    for r in wk:
        if r.get("event") != "end":
            continue
        rid_ = r.get("run_id")
        s0 = [x for x in wk if x.get("event") == "start" and x.get("run_id") == rid_ and x.get("slot_date") == r.get("slot_date")]
        if (rid_ and s0 and r.get("status") == "ok" and (r.get("data") or {}).get("model_calls") == 0 and _model_calls(all_runs, r) == 0
                and _slot_ok("week", r.get("slot_date"), None)):
            pairs.append(rid_)
    wm = (st.get("week") or {}).get("watermark")
    parts.append(("the Monday job's dry run wrote runs rows (a start and an end under one run id, same Monday slot, status ok, dry_run true, zero model calls and no model_call row)", bool(pairs),
                  f"{len(pairs)} complete dry runs of {len([r for r in wk if r.get('event') == 'end'])} dry end rows; slots {sorted({r.get('slot_date') for r in wk})}"))
    # Baselines are durable completion rows too; state timestamps cannot excuse an unrecorded advance.
    week_comp = {r.get("slot_date") for r in _completion(runs, "week") if r.get("slot_date")}
    parts.append(("a dry run left the week watermark alone (the watermark is the install baseline or the newest slot a real run closed, never a dry-run slot alone)",
                  bool(wm) and _slot_ok("week", wm, None) and wm == max(week_comp, default=None),
                  f"week watermark {wm}; durable baseline/completion slots {sorted(week_comp)[-2:]}"))
    receipts = [(r, (r.get("data") or {}).get("alert")) for r in runs if (r.get("data") or {}).get("note") == "alert receipt"]
    alert_src = ctx.text("03-pipelines/ops/alert.py")
    to_alerts = bool(re.search(r'"--every", str\(every\), "alerts", message\]', alert_src))
    failures = {_run_key(r): r for r in runs if r.get("event") == "end" and r.get("status") == "failed"
                and not any((r.get("data") or {}).get(k) for k in ("dry_run", "step_done", "note", "baseline"))}
    badrec, nolog, sent, skips, covered, posted_stamps = [], [], [], [], set(), set()
    for r, a in receipts:
        line = a.get("line") if isinstance(a, dict) else None
        if not isinstance(line, str) or not line.strip() or "\n" in line or "\r" in line:
            badrec.append(f"{r.get('run_id')}: no single-line text")
            continue
        detail = str(a.get("detail", ""))
        posted = a.get("sent") is True and re.fullmatch(r"posted ts=\d+\.\d+", detail.strip())
        suppressed = a.get("sent") is False and detail.strip() == "skipped (sent within 21600s)"
        if not posted and not suppressed:
            badrec.append(f"{r.get('run_id')}: sent {a.get('sent')} {detail[:40]}")
            continue
        _, delimiter, log_path = line.rpartition(" | log ")
        lp = Path(log_path) if delimiter and log_path.startswith("/") and log_path.endswith(".log") else None
        gone = not lp or not lp.is_file() or lp.stat().st_size == 0
        key, when = _run_key(r), _when(r)
        failure = failures.get(key)
        drill = bool(((failure or {}).get("data") or {}).get("drill"))
        prefix = ("[drill] " if drill else "") + f"ZAB engine job {r.get('step')} failed for slot {r.get('slot_date')}: "
        if gone:
            nolog.append(f"{r.get('run_id')}: log missing or empty")
        if (not all(key) or not failure or key in covered or not line.startswith(prefix) or gone
                or str(lp) != failure.get("log_path") or when is None):
            badrec.append(f"{r.get('run_id')}: receipt does not validate a unique failed run and its log")
            continue
        if posted:
            ts, failure_at = Decimal(detail.strip().removeprefix("posted ts=")), _when(failure)
            if ts in posted_stamps or failure_at is None or ts < Decimal(str(failure_at)):
                badrec.append(f"{r.get('run_id')}: post timestamp is reused or does not follow its failure")
                continue
            posted_stamps.add(ts)
        if suppressed and (drill or not any(
                _run_key(prev)[1:] == key[1:] and not a0["line"].startswith("[drill]")
                and 0 <= _alert_when(r, a) - _alert_when(prev, a0) < 21600 for prev, a0 in sent)):
            badrec.append(f"{r.get('run_id')}: suppression has no prior same-slot post within the window")
            continue
        (sent if posted else skips).append((r, a))
        covered.add(key)
    missing_alerts = sorted(str(k[0]) for k in failures.keys() - covered)
    parts.append(("failure alerts go to #agent-alerts (alert.py sends to the alerts channel) and every failed run has a matching validated posted receipt or a suppression justified by a prior same-slot post; every receipt is a single line naming its job, slot and matching non-empty log file",
                  to_alerts and bool(sent) and not nolog and not badrec and not missing_alerts,
                  f"{len(receipts)} receipts, {len(sent)} sent with ts, {len(skips)} justified skips; bad receipts {badrec[:2]}; missing logs {nolog[:2]}; failures without receipts {missing_alerts[:3]}; alerts channel in alert.py {to_alerts}"))
    # P13-J1-7: both the CLI and its receipt summaries need independent Slack evidence.
    rb = ctx.engine("ops", "readback", "--json", timeout=120, cache=False)
    try:
        rbd = json.loads(rb.stdout)
        rbd = rbd if isinstance(rbd, dict) else {}
    except ValueError:
        rbd = {}
    stamps = [a["detail"].strip().removeprefix("posted ts=") for _, a in sent]
    messages, slack_error = _slack_history(min(stamps), max(stamps)) if stamps else ({}, "no sent receipts")
    matched = sum(_slack_text(messages[ts]) == a["line"]
                  for ts, (_, a) in zip(stamps, sent) if ts in messages)
    parts.append(("every sent alert receipt is read back from Slack #agent-alerts (conversations.history by ts, run here with the bot token from ZS Vault): the message exists and carries the receipt's line",
                  rb.ok and rbd.get("verified") is True and rbd.get("matched") == rbd.get("receipts") == len(sent)
                  and rbd.get("problems") == [] and len(sent) > 0 and not slack_error and matched == len(sent),
                  f"readback rc {rb.rc}; independent Slack matches {matched}/{len(sent)}; problems {slack_error or 'none'}"))
    drills = [a for _, a in sent if a.get("line", "").startswith("[drill]")]
    parts.append(("at least one alert came from the forced-failure drill (tagged [drill]), proving the path without a real failure", bool(drills), f"{len(drills)} drill lines"))
    # Retries inside the window of the last post must be suppressed; later failures may post again.
    by_slot = {}
    for r, a in sent + skips:
        if a.get("line", "").startswith("[drill]"):
            continue
        by_slot.setdefault((r.get("step"), r.get("slot_date")), []).append((r, a))
    dup, repeated = [], 0
    for k, rows in by_slot.items():
        last_post = None
        for r, a in sorted(rows, key=lambda pair: _alert_when(*pair)):
            when = _alert_when(r, a)
            if last_post is not None and when - last_post < 21600:
                repeated += 1
                if a.get("sent") is not False:
                    dup.append(f"{k[0]} {k[1]}")
            if a.get("sent") is True:
                last_post = when
    parts.append(("a repeated failure of the same slot is rate-limited: no real slot posted twice within six hours, and every retry within that window has a justified 'skipped (sent within ...)' receipt",
                  not dup and repeated == len(skips), f"{len(skips)} suppressed; {repeated} retries within the window; posted twice {dup[:3]}"))
    quiet = [r for r in runs if r.get("step") == "inbox" and r.get("event") == "end"
             and any(s.get("status") == "quiet_skip" for s in (r.get("data") or {}).get("steps", []))]
    qbad = []
    for r in quiet:
        calls = _model_calls(all_runs, r)
        if calls != 0:
            qbad.append(f"{r.get('run_id')}: recounted {calls if calls is not None else 'unresolved ancestry/interval'}")
    parts.append(("quiet inbox scans are recorded (the model step is quiet_skip) with zero model_call rows attributed to each scan's parent and child run IDs", bool(quiet) and not qbad, f"{len(quiet)} quiet runs; bad {qbad[:2]}"))

    # steps resolve against the real parser
    from ops import jobs as opjobs
    parser_src = ctx.path("03-pipelines").resolve().parent / "bin/engine.py"
    ctx.sha(parser_src)
    ctx.sha(opjobs.__file__)
    spec = [{"job": jb.name, "steps": [s.argv for s in jb.steps]} for jb in opjobs.JOBS]
    names = [jb.get("job") for jb in spec]
    parser_code = """import argparse, contextlib, importlib.util, io, json, sys
loader = importlib.util.spec_from_file_location("j1_engine_parser", sys.argv[1])
eng = importlib.util.module_from_spec(loader)
loader.loader.exec_module(eng)
def require_commands(parser, fallbacks):
    for action in parser._actions:
        if isinstance(action, argparse._SubParsersAction):
            action.required = True
            fallbacks.append(parser.get_default("func"))
            for child in action.choices.values():
                require_commands(child, fallbacks)
unknown = []
for jb in json.loads(sys.argv[2]):
    if not jb["steps"]:
        unknown.append(f"{jb['job']}: no steps")
    for step in jb["steps"]:
        if not step or not all(isinstance(t, str) for t in step) or not step[0] or step[0].startswith("-"):
            unknown.append(f"{jb['job']}: not a pipeline argv array")
            continue
        toks = [t.replace("{slot}", "2026-11-16").replace("{day}", "01") for t in step]
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            try:
                parser = eng.build_parser(toks[0])
                fallbacks = []
                require_commands(parser, fallbacks)
                args = parser.parse_args(toks)
            except SystemExit as exc:
                unknown.append(f"{jb['job']}: argv rejected or exited before dispatch (exit {exc.code})")
                continue
        if not callable(getattr(args, "func", None)) or args.func is eng._no_cli or args.func in fallbacks:
            unknown.append(f"{jb['job']}: no implemented command handler")
print(json.dumps(unknown))
"""
    parsed = ctx.sh([sys.executable, "-B", "-c", parser_code, str(parser_src), json.dumps(spec)], timeout=60, cache=False)
    try:
        unknown = json.loads(parsed.out)
    except ValueError:
        unknown = ["parser probe returned no JSON result"]
    parts.append(("every step of every job names a command and flags that the real parser accepts (structured scheduler argv parsed here without executing handlers; no missing subcommands, help fallbacks, missing values, unknown flags or stray arguments)",
                  parsed.ok and sorted(n for n in names if n) == sorted(JOBS) and len(spec) == 9 and unknown == [],
                  f"{len(spec)} jobs; parser exit {parsed.rc}; {str(unknown)[:300]}"))
    # last real run of each job, recomputed from the runs table
    failing = []
    for j in JOBS:
        ends = [r for r in runs if r.get("step") == j and r.get("event") == "end"
                and not any((r.get("data") or {}).get(k) for k in ("dry_run", "drill", "step_done", "note", "baseline"))]
        last = ends[-1] if ends else None
        if last and last.get("status") not in ("ok", "skipped"):
            failing.append(f"{j} ({last.get('status')})")
    # The status CLI's state.load normally mkdirs via _path; substitute a read-only path before calling it.
    status_code = """import sys
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, str(Path(sys.argv[1]) / "03-pipelines"))
from ops import cli, state
import json
paths = json.loads(sys.argv[2])
state._path = lambda root, job: Path(paths[job])
raise SystemExit(cli._status_cmd(SimpleNamespace(jobs=[], now=None, json=True)))
"""
    stat = ctx.sh([sys.executable, "-B", "-c", status_code, str(root), json.dumps({j: str(p) for j, p in state_paths.items()})], timeout=60, cache=False)
    try:
        sj = {j["job"]: j for j in json.loads(stat.out).get("jobs", []) if isinstance(j, dict)}
    except (ValueError, KeyError, AttributeError):
        sj = {}
    parts.append(("no job's latest real run (recomputed from data/runs.jsonl) ends in anything but ok or skipped (a job that fails every time is alerting correctly but is not a working job)", not failing, f"failing now: {failing}"))
    parts.append(("`engine ops status` with read-only state paths exits 0 (all nine loaded, linted, pointing at this root)", stat.ok and set(sj) == set(JOBS) and all(v.get("loaded") and v.get("plist_lint") and v.get("points_at_this_root") for v in sj.values()), f"exit {stat.rc}"))
    tv = ctx.engine("test", "--only", "ops", "-v", timeout=900)
    mt = re.search(r"Ran (\d+) tests?", tv.out)
    nt = int(mt.group(1)) if mt else 0
    missing = [t for t in NAMED_TESTS if not re.search(rf"^{t} \(.*\) \.\.\. ok$", tv.out, re.M)]
    skipped = re.search(r"skipped=(\d+)", tv.out)
    parts.append(("engine test --only ops -v: at least 30 tests, none skipped, and the named idempotence, catch-up-once, quiet-scan, alert, drill, dry-run and lost-state tests each ran and passed here",
                  tv.ok and nt >= 30 and not skipped and not missing, f"ran {nt} tests; exit {tv.rc}; skipped {skipped.group(1) if skipped else 0}; named tests not passing {missing[:3]}"))
    probe = Path(__file__).resolve().parents[1] / "gate-tests/fixes/test_j1_sol_findings.py"
    ctx.sha(probe)
    catchup = ctx.sh([sys.executable, "-B", "-c",
                     "import runpy, sys; p = sys.argv.pop(1); runpy.run_path(p, run_name='__main__')",
                     str(probe), "JobCatchUp", "-v"], timeout=120, cache=False)
    missing = [j for j in JOBS if not re.search(rf"^test_{j}_catches_up_once \(.*\) \.\.\. ok$", catchup.out, re.M)]
    parts.append(("each of the nine jobs catches up once within its configured window (cut consumes settled drops), persists its completion and repeats without steps or rows in an isolated temporary root; no child, alert or network call is allowed",
                  catchup.ok and not missing and not re.search(r"skipped=|\.\.\. skipped", catchup.out),
                  f"exit {catchup.rc}; per-job tests not passing {missing}"))
    return ctx.all_of(parts)
