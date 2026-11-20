"""J1 (CMD): the nine launchd jobs. Lints each plist with plutil here, reads each Label and ProgramArguments, compares every schedule with the
table in the ops PIPELINE.md, asks launchctl whether each label is loaded, reads the persisted state files, reads the `runs` rows of the
Monday dry run, the alert receipts and the quiet inbox runs, and runs every job's steps through the real parser (`--help`) so a job that
names a command that does not exist is found here, not at 06:30."""
import json
import os
import plistlib
import re
import shlex
from datetime import date, datetime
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


def _iso(s):
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def _slot_ok(job, slot, installed):
    """The watermark parses as this job's slot key and is not after the install day (a baseline) or is a real slot."""
    try:
        if job == "inbox":
            dt = datetime.strptime(str(slot), "%Y-%m-%dT%H:%M")
            return (None, dt.hour, dt.minute) in INBOX
        d = date.fromisoformat(str(slot))
    except ValueError:
        return False
    return job not in SLOT_WD or d.weekday() == SLOT_WD[job]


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
    notloaded, wrongroot, badinst = [], [], []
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
        if not lc.ok or "state" not in facts:
            notloaded.append(j)
        elif facts.get("path") != str(inst) or facts.get("program") != engine_bin or lc_args != [engine_bin, "ops", "run", j]:
            notloaded.append(f"{j} loaded from {facts.get('path')} running {facts.get('program')} {lc_args}")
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
    parts.append(("launchctl print (run here) shows all nine labels loaded in gui/<uid>, each from its ~/Library/LaunchAgents plist, running `<this root>/bin/engine ops run <job>`", not notloaded, f"not loaded or loaded from elsewhere {notloaded[:3]}"))
    parts.append(("the installed plists in ~/Library/LaunchAgents lint, run `<this root>/bin/engine ops run <job>` and equal the 02-stack/launchd template filled for this root (same schedule, no Disabled)", not badinst and not wrongroot, f"missing or bad {badinst[:3]}; wrong argv {wrongroot}"))

    # persisted state (path derived here without creating it)
    sd = Path(os.environ["ZS_OPS_STATE_DIR"]) if os.environ.get("ZS_OPS_STATE_DIR") else home / ".local" / "state" / "zs-agent-business" / "ops" / rid
    runs = [r for r in ctx.jsonl("data/runs.jsonl") if r.get("pipeline") == "ops"]
    st, nowm = {}, []
    for j in JOBS:
        p = sd / f"{j}.json"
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
        if not inst_at:
            nowm.append(f"{j} installed_at {st[j].get('installed_at')!r}")
        if j == "cut":
            if not isinstance(st[j].get("seen", {}), dict):
                nowm.append("cut seen is not a per-drop key map")
            continue
        wm = st[j].get("watermark")
        if not wm or not _slot_ok(j, wm, inst_at):
            nowm.append(f"{j} watermark {wm!r} is not a {j} slot key")
            continue
        comp = {r.get("slot_date") for r in _completion(runs, j) if r.get("slot_date")}
        if st[j].get("watermark_at") or st[j].get("last_success_at"):
            # a run moved the watermark: it must be the newest slot a real (not dry, not drill) run closed
            if wm != max(comp, default=None):
                nowm.append(f"{j} watermark {wm} is not the newest closed slot {max(comp, default=None)}")
        elif inst_at and str(wm)[:10] > inst_at.date().isoformat():
            nowm.append(f"{j} install-baseline watermark {wm} is after the install day")
    parts.append(("each job has a persisted state file with an installed_at time and a watermark that is a real slot key of that job and either the install baseline or the newest slot a real run closed in the runs table (cut keeps per-drop keys)", len(st) == 9 and not nowm, f"state dir {sd.name}; problems {nowm[:4]}"))

    # runs rows
    mcalls = {r.get("run_id") for r in ctx.jsonl("data/runs.jsonl") if r.get("event") == "model_call"}
    wk = [r for r in runs if r.get("step") == "week" and (r.get("data") or {}).get("dry_run") and not (r.get("data") or {}).get("note")]
    pairs = []
    for r in wk:
        if r.get("event") != "end":
            continue
        rid_ = r.get("run_id")
        s0 = [x for x in wk if x.get("event") == "start" and x.get("run_id") == rid_ and x.get("slot_date") == r.get("slot_date")]
        if (rid_ and s0 and r.get("status") == "ok" and (r.get("data") or {}).get("model_calls") == 0 and rid_ not in mcalls
                and _slot_ok("week", r.get("slot_date"), None)):
            pairs.append(rid_)
    wm = (st.get("week") or {}).get("watermark")
    parts.append(("the Monday job's dry run wrote runs rows (a start and an end under one run id, same Monday slot, status ok, dry_run true, zero model calls and no model_call row)", bool(pairs),
                  f"{len(pairs)} complete dry runs of {len([r for r in wk if r.get('event') == 'end'])} dry end rows; slots {sorted({r.get('slot_date') for r in wk})}"))
    # the dry run must not have moved the watermark: the week watermark is either the install baseline (no run wrote it)
    # or the newest slot a real run closed (checked above); a later real success may move it
    wkst = st.get("week") or {}
    wm_by_run = bool(wkst.get("watermark_at") or wkst.get("last_success_at"))
    week_comp = {r.get("slot_date") for r in _completion(runs, "week") if r.get("slot_date")}
    parts.append(("a dry run left the week watermark alone (the watermark is the install baseline or the newest slot a real run closed, never a dry-run slot alone)",
                  bool(wm) and _slot_ok("week", wm, None) and (not wm_by_run or wm == max(week_comp, default=None)),
                  f"week watermark {wm}; written by a run {wm_by_run}; real closed slots {sorted(week_comp)[-2:]}"))
    receipts = [(r, (r.get("data") or {}).get("alert")) for r in runs if (r.get("data") or {}).get("note") == "alert receipt"]
    alert_src = ctx.text("03-pipelines/ops/alert.py")
    to_alerts = bool(re.search(r'"--every", str\(every\), "alerts", message\]', alert_src))
    badrec, nolog, sent, skips = [], [], [], []
    newest_drill = None
    for r, a in receipts:
        line = a.get("line") if isinstance(a, dict) else None
        if not isinstance(line, str) or not line.strip() or "\n" in line or "\r" in line:
            badrec.append(f"{r.get('run_id')}: no single-line text")
            continue
        detail = str(a.get("detail", ""))
        if a.get("sent") is True and re.fullmatch(r"posted ts=\d+\.\d+", detail.strip()):
            sent.append((r, a))
        elif a.get("sent") is False and re.fullmatch(r"skipped \(sent within \d+s\)", detail.strip()):
            skips.append((r, a))
            continue
        else:
            badrec.append(f"{r.get('run_id')}: sent {a.get('sent')} {detail[:40]}")
            continue
        m = re.search(r"\| log (/\S+\.log)$", line)
        lp = Path(m.group(1)) if m else None
        gone = not lp or not lp.is_file() or lp.stat().st_size == 0
        names_job = f"job {r.get('step')} failed for slot {r.get('slot_date')}:" in line
        if line.startswith("[drill]"):
            newest_drill = (r, gone or not names_job)    # rows are in time order: the last one wins
        elif gone or not names_job:
            nolog.append(line[:60])
    if newest_drill and newest_drill[1]:
        nolog.append("newest drill log missing or empty")
    parts.append(("failure alerts go to #agent-alerts (alert.py sends to the alerts channel) and every receipt either posted (sent true, a Slack ts) or was a rate-limit skip; each is a single line that names its job, slot and a non-empty log file that exists",
                  to_alerts and bool(sent) and not nolog and not badrec, f"{len(receipts)} receipts, {len(sent)} sent with ts, {len(skips)} rate-limit skips; bad receipts {badrec[:2]}; missing logs {nolog[:2]}; alerts channel in alert.py {to_alerts}"))
    # P13-J1-7: a receipt is a claim; Slack is the proof. `ops readback` asks conversations.history (read only) for each sent ts.
    rb = ctx.engine("ops", "readback", "--json", timeout=120, cache=False)
    try:
        rbd = json.loads(rb.stdout)
        rbd = rbd if isinstance(rbd, dict) else {}
    except ValueError:
        rbd = {}
    parts.append(("every sent alert receipt is read back from Slack #agent-alerts (conversations.history by ts, run here with the bot token from ZS Vault): the message exists and carries the receipt's line",
                  rbd.get("verified") is True and rbd.get("matched") == len(sent) and len(sent) > 0,
                  f"readback rc {rb.rc}; {rbd.get('matched')} of {rbd.get('receipts')} receipts matched in Slack; receipts here {len(sent)}; problems {str(rbd.get('problems'))[:160]}"))
    drills = [a for _, a in sent if a.get("line", "").startswith("[drill]")]
    parts.append(("at least one alert came from the forced-failure drill (tagged [drill]), proving the path without a real failure", bool(drills), f"{len(drills)} drill lines"))
    # one alert per slot: a real slot that failed more than once posted once and then was skipped within the window
    by_slot = {}
    for r, a in sent + skips:
        if a.get("line", "").startswith("[drill]"):
            continue
        by_slot.setdefault((r.get("step"), r.get("slot_date")), []).append((r, a))
    dup, repeated = [], 0
    for k, rows in by_slot.items():
        if len(rows) > 1:
            repeated += 1
        posted = sorted(_iso(r.get("finished_at") or r.get("started_at")) or datetime.min for r, a in rows if a.get("sent") is True)
        if any((b - a_).total_seconds() < 21600 for a_, b in zip(posted, posted[1:])):
            dup.append(f"{k[0]} {k[1]}")
    parts.append(("a repeated failure of the same slot is rate-limited: no real slot posted twice within the window, and a slot that failed again has a 'skipped (sent within ...)' receipt",
                  not dup and (bool(skips) or repeated == 0), f"{len(skips)} suppressed; {repeated} real slots failed more than once; posted twice {dup[:3]}"))
    quiet = [r for r in runs if r.get("step") == "inbox" and r.get("event") == "end"
             and any(s.get("status") == "quiet_skip" for s in (r.get("data") or {}).get("steps", []))]
    qbad = [r.get("run_id") for r in quiet if (r.get("data") or {}).get("model_calls") != 0 or r.get("run_id") in mcalls]
    parts.append(("quiet inbox scans are recorded (the model step is quiet_skip) with model_calls 0 and no model_call row under the same run id", bool(quiet) and not qbad, f"{len(quiet)} quiet runs; bad {qbad[:2]}"))

    # steps resolve against the real parser
    jobs = ctx.engine("ops", "jobs", "--json", timeout=60)
    try:
        spec = json.loads(jobs.out)
        spec = [jb for jb in spec if isinstance(jb, dict)] if isinstance(spec, list) else []
    except ValueError:
        spec = []
    unknown = []
    names = [jb.get("job") for jb in spec]
    for jb in spec:
        steps = jb.get("steps")
        if not isinstance(steps, list) or not steps:
            unknown.append(f"{jb.get('job')}: no steps")
            continue
        for step in steps:
            try:
                toks = shlex.split(str(step).replace("{slot}", "2026-11-16"))
            except ValueError:
                unknown.append(f"{jb.get('job')}: `{step}` does not split")
                continue
            if not toks or toks[0] != "engine" or len(toks) < 2 or toks[1].startswith("-"):
                unknown.append(f"{jb.get('job')}: `{step}` is not `engine <pipeline> ...`")
                continue
            path = [toks[1]] + ([toks[2]] if len(toks) > 2 and not toks[2].startswith("-") else [])
            hlp = ctx.engine(*path, "--help", timeout=60)
            # options the parser lists, and whether each takes a value (`--from FROM_DATE`)
            takes = {}
            for fm in re.finditer(r"(?<![\w-])(--?[A-Za-z][\w-]*)(?:[ =]([A-Z][A-Z0-9_]*|\[[A-Z]))?", hlp.out):
                takes[fm.group(1)] = takes.get(fm.group(1), False) or bool(fm.group(2))
            positional_ok = "positional arguments:" in hlp.out
            bad, i, rest = [], 0, toks[1 + len(path):]
            while i < len(rest):
                t = rest[i]
                if t.startswith("-"):
                    flag = t.split("=", 1)[0]
                    if flag not in takes:
                        bad.append(flag)
                    elif takes[flag] and "=" not in t:
                        i += 1                       # skip the option's value
                elif not positional_ok:
                    bad.append(f"extra {t!r}")
                i += 1
            if not hlp.ok or bad:
                unknown.append(f"{jb.get('job')}: `{step}` (exit {hlp.rc}; {bad[:2] or (hlp.out.strip().splitlines()[-1][:90] if hlp.out.strip() else '')})")
    parts.append(("every step of every job names a command and flags that the real parser accepts (`engine <pipeline> <command> --help` run here; every flag a whole option of that command, no stray arguments)",
                  sorted(n for n in names if n) == sorted(JOBS) and len(spec) == 9 and not unknown, f"{len(spec)} jobs; {unknown[:3]}"))
    # last real run of each job, recomputed from the runs table
    failing = []
    for j in JOBS:
        ends = [r for r in runs if r.get("step") == j and r.get("event") == "end"
                and not any((r.get("data") or {}).get(k) for k in ("dry_run", "drill", "step_done", "note", "baseline"))]
        last = ends[-1] if ends else None
        if last and last.get("status") not in ("ok", "skipped"):
            failing.append(f"{j} ({last.get('status')})")
    stat = ctx.engine("ops", "status", "--json", timeout=60)
    try:
        sj = {j["job"]: j for j in json.loads(stat.out).get("jobs", []) if isinstance(j, dict)}
    except (ValueError, KeyError, AttributeError):
        sj = {}
    parts.append(("no job's latest real run (recomputed from data/runs.jsonl) ends in anything but ok or skipped (a job that fails every time is alerting correctly but is not a working job)", not failing, f"failing now: {failing}"))
    parts.append(("`engine ops status` exits 0 (all nine loaded, linted, pointing at this root)", stat.ok and set(sj) == set(JOBS) and all(v.get("loaded") and v.get("plist_lint") and v.get("points_at_this_root") for v in sj.values()), f"exit {stat.rc}"))
    tv = ctx.engine("test", "--only", "ops", "-v", timeout=900)
    mt = re.search(r"Ran (\d+) tests?", tv.out)
    nt = int(mt.group(1)) if mt else 0
    missing = [t for t in NAMED_TESTS if not re.search(rf"^{t} \(.*\) \.\.\. ok$", tv.out, re.M)]
    skipped = re.search(r"skipped=(\d+)", tv.out)
    parts.append(("engine test --only ops -v: at least 30 tests, none skipped, and the named idempotence, catch-up-once, quiet-scan, alert, drill, dry-run and lost-state tests each ran and passed here",
                  tv.ok and nt >= 30 and not skipped and not missing, f"ran {nt} tests; exit {tv.rc}; skipped {skipped.group(1) if skipped else 0}; named tests not passing {missing[:3]}"))
    return ctx.all_of(parts)
