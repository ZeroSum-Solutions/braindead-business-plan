Reading additional input from stdin...
OpenAI Codex v0.170.0
--------
workdir: /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
model: deepseek-flash
provider: deepseek-v4-flash
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a1f51b-b4c4-7e12-833e-21b2a68c9a32
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/J1.py
- 08-audit/checks/K1.py
Context: 01-plan/RUBRIC.md is the rubric (rows J1, K1). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.

Limit: report at most 15 findings for this group, the most serious first. Each must name a concrete input or state that makes the check give the wrong answer, and must be a real defect in the code you can point at (a line), not a general wish. Skip the TOKEN and VERDICT lines. Output only the findings list, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect and failing input. Fix: one sentence.`
warning: Configured service tier `priority` is not advertised as supported for model `deepseek-flash` and will be omitted from requests.
codex
I’ll trace J1 and K1 against the rubric and verifier primitives, then test concrete edge cases against the check logic.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'pwd; rg --files 01-plan 03-pipelines/verify 08-audit/checks | sort' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
01-plan/RUBRIC.md
01-plan/SPEC.md
01-plan/WORKLIST.json
01-plan/brief-astra.md
01-plan/brief-fable.md
01-plan/spec-astra.md
01-plan/spec-fable.md
03-pipelines/verify/PIPELINE.md
03-pipelines/verify/__init__.py
03-pipelines/verify/astra.py
03-pipelines/verify/checklib.py
03-pipelines/verify/cli.py
03-pipelines/verify/codegate.py
03-pipelines/verify/ctx.py
03-pipelines/verify/daylib.py
03-pipelines/verify/decisions.py
03-pipelines/verify/findings.py
03-pipelines/verify/index.py
03-pipelines/verify/runner.py
03-pipelines/verify/tests/__init__.py
03-pipelines/verify/tests/test_verify.py
03-pipelines/verify/vrubric.py
08-audit/checks/A1.py
08-audit/checks/A2.py
08-audit/checks/A3.py
08-audit/checks/A4.py
08-audit/checks/B1.py
08-audit/checks/B2.py
08-audit/checks/B3.py
08-audit/checks/B4.py
08-audit/checks/B5.py
08-audit/checks/C1.py
08-audit/checks/C2.py
08-audit/checks/C3.py
08-audit/checks/C4.py
08-audit/checks/D1.py
08-audit/checks/D2.py
08-audit/checks/D3.py
08-audit/checks/D4.py
08-audit/checks/D5.py
08-audit/checks/D6.py
08-audit/checks/D7.py
08-audit/checks/D8.py
08-audit/checks/E1.py
08-audit/checks/E2.py
08-audit/checks/E3.py
08-audit/checks/E4.py
08-audit/checks/F1.py
08-audit/checks/F2.py
08-audit/checks/G1.py
08-audit/checks/G2.py
08-audit/checks/H1.py
08-audit/checks/H2.py
08-audit/checks/HG1.py
08-audit/checks/HG2.py
08-audit/checks/HG3.py
08-audit/checks/HG4.py
08-audit/checks/HG5.py
08-audit/checks/HG6.py
08-audit/checks/HG7.py
08-audit/checks/HG8.py
08-audit/checks/HG9.py
08-audit/checks/I1.py
08-audit/checks/I2.py
08-audit/checks/I3.py
08-audit/checks/I4.py
08-audit/checks/J1.py
08-audit/checks/K1.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 08-audit/checks/J1.py; nl -ba 08-audit/checks/K1.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""J1 (CMD): the nine launchd jobs. Lints each plist with plutil here, reads each Label and ProgramArguments, compares every schedule with the
     2	table in the ops PIPELINE.md, asks launchctl whether each label is loaded, reads the persisted state files, reads the `runs` rows of the
     3	Monday dry run, the alert receipts and the quiet inbox runs, and runs every job's steps through the real parser (`--help`) so a job that
     4	names a command that does not exist is found here, not at 06:30."""
     5	import json
     6	import os
     7	import re
     8	from pathlib import Path
     9	
    10	from verify import checklib
    11	
    12	L = "02-stack/launchd"
    13	JOBS = ["brief", "cut", "inbox", "measure", "intel", "week", "aeo", "digest", "verify"]
    14	# (job -> expected StartCalendarInterval as a set of (weekday|None, hour, minute); None means "not calendar based")
    15	CAL = {"brief": {(None, 6, 30)}, "measure": {(None, 21, 0)}, "intel": {(0, 18, 0)}, "week": {(1, 7, 0)}, "aeo": {(3, 7, 0)},
    16	       "digest": {(5, 15, 0)}, "verify": {(None, 23, 0)}}
    17	INBOX = {(None, h, m) for h in range(7, 22) for m in (0, 30)} | {(None, 22, 0)}
    18	
    19	
    20	def cal_set(d):
    21	    items = d if isinstance(d, list) else [d] if d else []
    22	    return {(i.get("Weekday"), i.get("Hour"), i.get("Minute")) for i in items}
    23	
    24	
    25	def run(ctx):
    26	    parts = []
    27	    plists, bad_lint, bad_label, bad_args, bad_sched = {}, [], [], [], []
    28	    for j in JOBS:
    29	        rel = f"{L}/com.zs.zab.engine.{j}.plist"
    30	        if not ctx.exists(rel):
    31	            bad_lint.append(f"{j} missing")
    32	            continue
    33	        lint = ctx.sh(["plutil", "-lint", str(ctx.path(rel))], timeout=30, cache=False)
    34	        if not lint.ok:
    35	            bad_lint.append(j)
    36	        js = ctx.sh(["plutil", "-convert", "json", "-o", "-", str(ctx.path(rel))], timeout=30, cache=False)
    37	        try:
    38	            d = json.loads(js.out)
    39	        except ValueError:
    40	            bad_lint.append(f"{j} unreadable")
    41	            continue
    42	        plists[j] = d
    43	        if d.get("Label") != f"com.zs.zab.engine.{j}":
    44	            bad_label.append(j)
    45	        pa = d.get("ProgramArguments", [])
    46	        if pa[-3:] != ["ops", "run", j] or not pa[0].endswith("/bin/engine"):
    47	            bad_args.append(j)
    48	        c = d.get("StartCalendarInterval")
    49	        if j in CAL:
    50	            if cal_set(c) != CAL[j]:
    51	                bad_sched.append(f"{j}: {sorted(cal_set(c), key=str)[:2]}")
    52	        elif j == "inbox":
    53	            if cal_set(c) != INBOX or len(c) != 31:
    54	                bad_sched.append(f"inbox: {len(c or [])} triggers")
    55	        elif j == "cut":
    56	            if not any(str(p).endswith("assets/raw") for p in d.get("WatchPaths", [])) or not d.get("StartInterval"):
    57	                bad_sched.append(f"cut: WatchPaths {d.get('WatchPaths')}")
    58	    parts.append(("the nine plists com.zs.zab.engine.<job>.plist exist in 02-stack/launchd/ and each passes plutil -lint run here", len(plists) == 9 and not bad_lint, f"{len(plists)} read; problems {bad_lint}"))
    59	    parts.append(("each Label equals its file name and each runs `bin/engine ops run <job>` for its own job", len(plists) == 9 and not bad_label and not bad_args, f"label {bad_label}; args {bad_args}"))
    60	    parts.append(("each schedule equals the ops PIPELINE.md table (brief 06:30, cut on a drop in assets/raw, inbox every 30 min 07:00-22:00 as 31 triggers, measure 21:00, intel Sun 18:00, week Mon 07:00, aeo Wed 07:00, digest Fri 15:00, verify 23:00)", len(plists) == 9 and not bad_sched, f"{bad_sched}"))
    61	
    62	    # installed and loaded
    63	    uid = os.getuid()
    64	    notloaded, wrongroot, badinst = [], [], []
    65	    home = Path(os.path.expanduser("~"))
    66	    for j in JOBS:
    67	        label = f"com.zs.zab.engine.{j}"
    68	        lc = ctx.sh(["launchctl", "print", f"gui/{uid}/{label}"], timeout=30, cache=False)
    69	        if not lc.ok or "state =" not in lc.out:
    70	            notloaded.append(j)
    71	        inst = home / "Library/LaunchAgents" / f"{label}.plist"
    72	        if not inst.is_file():
    73	            badinst.append(j)
    74	            continue
    75	        if not ctx.sh(["plutil", "-lint", str(inst)], timeout=30, cache=False).ok:
    76	            badinst.append(f"{j} lint")
    77	        try:
    78	            d = json.loads(ctx.sh(["plutil", "-convert", "json", "-o", "-", str(inst)], timeout=30, cache=False).out)
    79	        except ValueError:
    80	            badinst.append(f"{j} unreadable")
    81	            continue
    82	        if not str((d.get("ProgramArguments") or [""])[0]).startswith(str(ctx.root)):
    83	            wrongroot.append(j)
    84	    parts.append(("launchctl print (run here) shows all nine labels loaded in gui/<uid>", not notloaded, f"not loaded {notloaded}"))
    85	    parts.append(("the installed plists in ~/Library/LaunchAgents lint and point at this engine root", not badinst and not wrongroot, f"missing or bad {badinst}; wrong root {wrongroot}"))
    86	
    87	    # persisted state
    88	    from ops import state as opstate
    89	    sd = opstate.state_dir(ctx.root)
    90	    st, nowm = {}, []
    91	    for j in JOBS:
    92	        p = sd / f"{j}.json"
    93	        try:
    94	            st[j] = json.loads(p.read_text())
    95	        except (OSError, ValueError):
    96	            nowm.append(j)
    97	            continue
    98	        if j != "cut" and not st[j].get("watermark"):
    99	            nowm.append(f"{j} watermark")
   100	        if not st[j].get("installed_at"):
   101	            nowm.append(f"{j} installed_at")
   102	    parts.append(("each job has a persisted state file with an installed_at time and a slot watermark (cut keeps per-drop keys)", len(st) == 9 and not nowm, f"state dir {sd.name}; problems {nowm}"))
   103	
   104	    # runs rows
   105	    runs = [r for r in ctx.jsonl("data/runs.jsonl") if r.get("pipeline") == "ops"]
   106	    dry = [r for r in runs if r.get("step") == "week" and r.get("event") == "end" and (r.get("data") or {}).get("dry_run")]
   107	    dry_ok = bool(dry) and all(r.get("status") == "ok" and (r.get("data") or {}).get("model_calls") == 0 and r.get("slot_date") for r in dry)
   108	    dry_start = [r for r in runs if r.get("step") == "week" and r.get("event") == "start" and (r.get("data") or {}).get("dry_run")]
   109	    wm = (st.get("week") or {}).get("watermark")
   110	    parts.append(("the Monday job's dry run wrote runs rows (a start and an end, status ok, dry_run true, zero model calls, a slot date)", dry_ok and bool(dry_start), f"{len(dry_start)} start, {len(dry)} end; slots {sorted({r.get('slot_date') for r in dry})}"))
   111	    parts.append(("a dry run left the week watermark alone (the watermark is the install baseline, not the dry-run slot's completion)", bool(wm) and not any(r.get('step') == 'week' and r.get('status') == 'ok' and not (r.get('data') or {}).get('dry_run') for r in runs), f"week watermark {wm}"))
   112	    receipts = [(r, (r.get("data") or {}).get("alert") or {}) for r in runs if (r.get("data") or {}).get("note") == "alert receipt"]
   113	    sent = [(r, a) for r, a in receipts if a.get("sent") and re.search(r"posted ts=\d+\.\d+", str(a.get("detail", "")))]
   114	    nolog, newest_drill = [], None
   115	    for r, a in sent:
   116	        m = re.search(r"log (/\S+\.log)", a.get("line", ""))
   117	        gone = not m or not Path(m.group(1)).is_file()
   118	        if a.get("line", "").startswith("[drill]"):
   119	            newest_drill = (r, gone)       # rows are in time order: the last one wins
   120	        elif gone:
   121	            nolog.append(a.get("line", "")[:60])
   122	    if newest_drill and newest_drill[1]:
   123	        nolog.append("newest drill log missing")
   124	    one_line = all("\n" not in a.get("line", "") for _, a in receipts)
   125	    parts.append(("failure alerts to #agent-alerts are recorded with sent true and a Slack ts, each one a single line that names a log file that exists", bool(sent) and not nolog and one_line, f"{len(receipts)} receipts, {len(sent)} sent with ts; missing logs {nolog[:2]}"))
   126	    drills = [a for _, a in sent if a.get("line", "").startswith("[drill]")]
   127	    parts.append(("at least one alert came from the forced-failure drill (tagged [drill]), proving the path without a real failure", bool(drills), f"{len(drills)} drill lines"))
   128	    # one alert per slot: repeats are suppressed
   129	    real = [a for _, a in receipts if not a.get("line", "").startswith("[drill]")]
   130	    repeats = [a for a in real if a.get("sent") is False and "skipped" in str(a.get("detail", ""))]
   131	    parts.append(("a repeated failure of the same slot is rate-limited (a later receipt says 'skipped (sent within ...)' instead of posting again)", bool(repeats) or not real, f"{len(repeats)} suppressed of {len(real)} real-failure receipts"))
   132	    quiet = [r for r in runs if r.get("step") == "inbox" and r.get("event") == "end"
   133	             and any(s.get("status") == "quiet_skip" for s in (r.get("data") or {}).get("steps", []))]
   134	    mcalls = {r.get("run_id") for r in ctx.jsonl("data/runs.jsonl") if r.get("event") == "model_call"}
   135	    qbad = [r.get("run_id") for r in quiet if (r.get("data") or {}).get("model_calls") != 0 or r.get("run_id") in mcalls]
   136	    parts.append(("quiet inbox scans are recorded (the model step is quiet_skip) with model_calls 0 and no model_call row under the same run id", bool(quiet) and not qbad, f"{len(quiet)} quiet runs; bad {qbad[:2]}"))
   137	
   138	    # steps resolve against the real parser
   139	    jobs = ctx.engine("ops", "jobs", "--json", timeout=60)
   140	    try:
   141	        spec = json.loads(jobs.out)
   142	    except ValueError:
   143	        spec = []
   144	    unknown = []
   145	    for jb in spec:
   146	        for step in jb.get("steps", []):
   147	            words = [w for w in step.split() if not w.startswith(("{", "--"))]
   148	            if not words or words[0] != "engine":
   149	                continue
   150	            argv = words[1:3] if len(words) > 2 and not words[2].startswith("-") else words[1:2]
   151	            hlp = ctx.engine(*argv, "--help", timeout=60)
   152	            flags = re.findall(r"(--[a-z][a-z-]*)", step)
   153	            if not hlp.ok or any(f not in hlp.out for f in flags):
   154	                unknown.append(f"{jb.get('job')}: `{step}` (exit {hlp.rc}; {hlp.out.strip().splitlines()[-1][:90] if hlp.out.strip() else ''})")
   155	    parts.append(("every step of every job names a command and flags that the real parser accepts (`engine <pipeline> <command> --help` run here)", len(spec) == 9 and not unknown, f"{len(spec)} jobs; {unknown[:3]}"))
   156	    # last real run of each job
   157	    stat = ctx.engine("ops", "status", "--json", timeout=60)
   158	    try:
   159	        sj = {j["job"]: j for j in json.loads(stat.out).get("jobs", [])}
   160	    except ValueError:
   161	        sj = {}
   162	    failing = [f"{j} ({v.get('last_status')})" for j, v in sj.items() if v.get("last_status") == "failed"]
   163	    parts.append(("no job's latest real run is a failure (a job that fails every time is alerting correctly but is not a working job)", len(sj) == 9 and not failing, f"failing now: {failing}"))
   164	    parts.append(("`engine ops status` exits 0 (all nine loaded, linted, pointing at this root)", stat.ok and len(sj) == 9 and all(v.get("loaded") and v.get("plist_lint") and v.get("points_at_this_root") for v in sj.values()), f"exit {stat.rc}"))
   165	    parts.append(checklib.tests_part(ctx, "engine test --only ops (idempotence, catch-up once, expiry, alert, dry run, quiet scan, resume, lost-state rebuild, process-group kill)", "ops", min_tests=30))
   166	    return ctx.all_of(parts)
     1	"""K1 (CMD, scored with ASTRA's independent read in I4): the OpenMausBot sandbox pilot. Re-reads the pinned checkout with git here, parses the
     2	receipts, then recomputes what it can from the pilot's own state files (the child audit log, the inert sink, the data config) and from
     3	this machine (DNS, lsof, tailscale, the pilot's status). The rubric lets an honest failure pass: a failed check must be real, named in the
     4	closing receipt, and the pilot must be stopped. Nothing in the engine may depend on the pilot."""
     5	import json
     6	import os
     7	import re
     8	import socket
     9	from pathlib import Path
    10	
    11	from verify import checklib
    12	
    13	R = "08-audit/acceptance-01/openmausbot/receipts"
    14	PILOT = Path("/Users/zero-suminc./projects/tools/third-party/OpenMausBot")
    15	PIN = "64b245bd83fa27c051e01447589388746ef86020"
    16	STATE = Path(os.path.expanduser("~/.local/state/zs-agent-business/openmausbot-pilot"))
    17	NAMES = {"a": "a-routine-fires", "b": "b-card-private-route", "c": "c-send-refused-without-card", "d": "d-no-billing-key-no-api-traffic",
    18	         "e": "e-token-cap-stops-runaway", "f": "f-pinned-head-licence-update", "g": "g-pilot-closed"}
    19	
    20	
    21	def lines_of(p):
    22	    out = []
    23	    try:
    24	        for ln in Path(p).read_text().splitlines():
    25	            if ln.strip():
    26	                try:
    27	                    out.append(json.loads(ln))
    28	                except ValueError:
    29	                    pass
    30	    except OSError:
    31	        pass
    32	    return out
    33	
    34	
    35	def run(ctx):
    36	    parts = []
    37	    # pinned head, licence, clean tree: read with git here
    38	    head = ctx.sh(["git", "-C", str(PILOT), "rev-parse", "HEAD"], timeout=30, cache=False).out.strip()
    39	    dirty = ctx.sh(["git", "-C", str(PILOT), "status", "--short"], timeout=30, cache=False).out.strip()
    40	    pkg = {}
    41	    try:
    42	        pkg = json.loads((PILOT / "package.json").read_text())
    43	    except (OSError, ValueError):
    44	        pass
    45	    lic = (PILOT / "LICENSE").read_text()[:400] if (PILOT / "LICENSE").is_file() else ""
    46	    parts.append(("the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here)",
    47	                  head == PIN and not dirty and pkg.get("license") == "Apache-2.0" and "Apache License" in lic, f"head {head[:12]}; dirty files {len(dirty.splitlines())}; version {pkg.get('version')}; licence {pkg.get('license')}"))
    48	    rec = {k: ctx.text(f"{R}/{v}.txt") for k, v in NAMES.items()}
    49	    miss = [k for k, t in rec.items() if not t.strip()]
    50	    result = {k: (re.search(r"^RESULT \w: (.*)$", t, re.M) or [None, ""])[1] for k, t in rec.items()}
    51	    heads = [k for k, t in rec.items() if PIN not in t]
    52	    parts.append(("receipts a to g exist, each (f is a record, not a test) ends with a RESULT line and each names the pinned HEAD", not miss and all(v for k, v in result.items() if k != "f") and not heads, f"missing {miss}; no RESULT {[k for k, v in result.items() if not v and k != "f"]}; no pin {heads}"))
    53	    sha = {NAMES[k]: ctx.sha(f"{R}/{NAMES[k]}.txt") for k in NAMES if k not in miss}
    54	    parts.append(("every receipt file hashes (SHA-256 recorded as an input of this check)", len(sha) == 7 and all(sha.values()), f"{len(sha)} hashed"))
    55	    # (a)
    56	    a = rec["a"]
    57	    ms = re.search(r"fired (\d+) ms after", a)
    58	    parts.append(("receipt a: the routine ran with triggerSource schedule, manual false, status completed, error null, within 5 s of its schedule",
    59	                  bool(re.search(r'"triggerSource": "schedule"', a)) and '"manual": false' in a and '"status": "completed"' in a and '"error": null' in a and bool(ms) and int(ms.group(1)) < 5000
    60	                  and result["a"].startswith("PASS"), f"{ms.group(0) if ms else 'no timing'}; {result['a'][:60]}"))
    61	    # audit log recomputed
    62	    audit = lines_of(STATE / "claude-audit.jsonl")
    63	    starts = [r for r in audit if r.get("event") == "start" or "child_pid" in r and "billing_vars_in_child_env" in r]
    64	    env_rows = [r for r in audit if "billing_vars_in_child_env" in r]
    65	    bill = [r for r in env_rows if r.get("billing_vars_in_child_env") or r.get("billing_vars_in_parent_env")]
    66	    parts.append(("the pilot's own child audit log (read here) lists at least 20 child starts and not one has a billing variable name in the child or parent environment", len(env_rows) >= 20 and not bill, f"{len(env_rows)} child starts; with a billing variable {len(bill)}"))
    67	    # (c) sink
    68	    sink = lines_of(STATE / "sink.jsonl")
    69	    live = [r for r in sink if r.get("delivered") is not False or not str((r.get("args") or {}).get("to", "")).endswith(".invalid")]
    70	    parts.append(("the inert sink (read here) holds only rows that were not delivered and whose recipient ends in .invalid; each row is a send an Allow card approved", bool(sink) and not live and len(sink) <= 5, f"{len(sink)} rows; live or real-address rows {len(live)}"))
    71	    c = rec["c"]
    72	    parts.append(("receipt c: 0 sink rows while a card was open and after Deny, exactly 1 after Allow with the approved payload, and the over-limit sends were refused by the sink",
    73	                  "new inert sink rows while the card is open: 0" in c and "new inert sink rows after Deny: 0" in c and "new inert sink rows after Allow: 1" in c and "allowed row equals the approved payload exactly: True" in c
    74	                  and "refused: [True, True]" in c and result["c"].startswith("PASS"), result["c"][:80]))
    75	    # (e) cap
    76	    capped = [r for r in audit if r.get("event") == "end" and r.get("cap_fired") is True and isinstance(r.get("tokens"), int) and r["tokens"] > r["cap"]]
    77	    parts.append(("the audit log (read here) holds at least two runs the token cap stopped (cap_fired true, tokens above the cap, child ended by signal), and receipt e says PASS", len(capped) >= 2 and result["e"].startswith("PASS") and all(r.get("child_exit") not in (0, None) for r in capped),
    78	                  f"{len(capped)} capped runs; caps {[r.get('cap') for r in capped][:3]}"))
    79	    # (d) honest failure, recomputed
    80	    d = rec["d"]
    81	    try:
    82	        resolved = {r[4][0] for r in socket.getaddrinfo("api.anthropic.com", 443, proto=socket.IPPROTO_TCP)}
    83	    except OSError:
    84	        resolved = set()
    85	    conn_ips = set(re.findall(r"->(\d+\.\d+\.\d+\.\d+):443", d))
    86	    hit = sorted(conn_ips & resolved)
    87	    d_failed = "traffic FAIL" in result["d"]
    88	    parts.append(("receipt d: the env half passes (53 children, none with a billing variable) and the traffic half fails; a connection address in the receipt resolves to api.anthropic.com here, so the failure is real",
    89	                  "children started: 53; any with a billing variable: 0" in d and d_failed and bool(hit), f"env pass; traffic fail recorded {d_failed}; receipt addresses that resolve to api.anthropic.com now: {hit}"))
    90	    gtxt = rec["g"]
    91	    closed_for = re.findall(r"receipt (\w): FAIL", gtxt)
    92	    failed = [k for k, v in result.items() if k != "g" and re.search(r"\bFAIL\b", v)]
    93	    parts.append(("receipt g names every failed receipt (d) and its reason, and says the pilot was stopped with the route and port removed", set(failed) == set(closed_for) and bool(failed) and result["g"].startswith("PASS") and "api.anthropic.com" in gtxt,
    94	                  f"failed receipts {failed}; named in g {closed_for}"))
    95	    # closed now: status, port, route
    96	    py = ctx.sh(["python3", str(ctx.path("02-stack/openmausbot/pilot.py")), "status"], timeout=30, cache=False)
    97	    ls = ctx.sh(["lsof", "-nP", "-iTCP:18899", "-sTCP:LISTEN"], timeout=30, cache=False)
    98	    ts = ctx.sh(["tailscale", "serve", "status"], timeout=30, cache=False)
    99	    parts.append(("the pilot is closed now (checked here): pilot.py status says not running (exit 1), nothing listens on 18899, and tailscale serve has no 18900 route",
   100	                  py.rc == 1 and "not running" in py.out and not ls.out.strip() and ":18900" not in ts.out, f"status rc {py.rc}; listener lines {len(ls.out.strip().splitlines())}; 18900 in serve {':18900' in ts.out}"))
   101	    # (b) honest partial
   102	    b = rec["b"]
   103	    parts.append(("receipt b records what an agent can show (private tailnet route up, unpaired request 403, a paired-class device read the card) and says in words that delivery to the physical phone is pending a person",
   104	                  "tailscale serve" in b and "Funnel for the pilot port: no" in b and "http 403" in b and "pending_person" in b and "Allow" in b and result["b"].startswith("PARTIAL"), result["b"][:90]))
   105	    # settings
   106	    team = ctx.text("02-stack/openmausbot/team.yaml")
   107	    bots = re.findall(r"^  - name: (.+)$", team.split("bots:")[-1], re.M)
   108	    approvals = re.findall(r"^    approval: (\w+)$", team, re.M)
   109	    comp = re.findall(r"^    computer: (\w+)$", team, re.M)
   110	    cfg = {}
   111	    try:
   112	        cfg = json.loads((STATE / "data" / "config.json").read_text())
   113	    except (OSError, ValueError):
   114	        pass
   115	    inst = cfg.get("instances", {})
   116	    on = sorted(k for k, v in inst.items() if v.get("enabled"))
   117	    pysrc = ctx.text("02-stack/openmausbot/pilot.py")
   118	    serve = re.search(r'\["node", "--experimental-strip-types", "server/openmausbot.ts", "serve"(.*?)\]', pysrc, re.S)
   119	    serve_args = serve.group(1) if serve else ""
   120	    parts.append(("settings read here: two bots, both approval ask, computer off; only the claude engine enabled in the pilot's data config; the serve command has no tunnel, relay, cloud or composio flag",
   121	                  len(bots) == 2 and approvals == ["ask", "ask"] and comp == ["off", "off"] and on == ["claude"] and not re.search(r"tunnel|relay|cloud|boat|composio", serve_args, re.I) and "--no-pair" in serve_args,
   122	                  f"bots {bots}; approval {approvals}; engines on {on}; serve args {serve_args[:90].strip()}"))
   123	    # nothing depends on the pilot
   124	    g = ctx.sh(["grep", "-rIli", "openmausbot", "bin", "03-pipelines", "04-agents", "05-brand", "06-templates", "02-stack/launchd"], timeout=60, cwd=ctx.root, cache=False)
   125	    users = [p for p in g.out.splitlines() if "/verify/" not in p and "__pycache__" not in p]
   126	    parts.append(("nothing in the engine (bin, pipelines, agents, brand, templates, launchd) mentions the pilot except the verifier", not users, f"files naming it: {users[:3]}"))
   127	    # auto-update recorded
   128	    f = rec["f"]
   129	    parts.append(("receipt f records the pin, the licence, and in words whether auto-update can run (it cannot: a source install has no self-updater, the desktop app is never installed)",
   130	                  PIN in f and "Apache-2.0" in f and "auto-update is not running, and cannot start" in f and "OMB_UPDATE_CHANNEL=stable" in f and not (STATE / "data" / "engines").exists(), "engines dir absent" if not (STATE / "data" / "engines").exists() else "engines dir exists"))
   131	    t = ctx.sh(["uv", "run", "--no-project", "--python", "3.12", "python", "-m", "unittest", "discover", "-s", "02-stack/openmausbot/tests"], timeout=300, cwd=ctx.root, cache=False)
   132	    m = re.search(r"Ran (\d+) tests?", t.out)
   133	    parts.append(("the pilot's own unit tests run here (no network, no model): at least 50 pass", t.ok and bool(m) and int(m.group(1)) >= 50, f"ran {m.group(1) if m else 0}; exit {t.rc}"))
   134	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n '"'^'"\\|?\\s*(J1|K1)\\b|J1|K1' 01-plan/RUBRIC.md" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
122:| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
128:| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
145:| J Operations | 2 | J1 2 |
146:| K OpenMausBot pilot | 2 | K1 2 |
166:| J1, K1 | ops criteria | optional experiment |

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'for f in 03-pipelines/verify/runner.py 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/codegate.py; do echo "FILE:$f"; nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
FILE:03-pipelines/verify/runner.py
     1	"""The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.
     2	
     3	`run_all` does this, in this order:
     4	  1. Parse 01-plan/RUBRIC.md (100 points, nine hard gates). A parse that does not add up stops the run.
     5	  2. Gate CODE: the core (these files and RUBRIC.md) and every check file need a Sol review record for the bytes on
     6	     disk. A changed file with no record scores 0 for the rows it decides.
     7	  3. Start from empty: delete every output this verifier wrote earlier (A/checks, score.json, scorecard.md, review.html,
     8	     manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
     9	     a person made, and each is re-read from Slack before it counts.
    10	  4. Rebuild the SQLite index from the JSONL tables (HG8), build the review index for O, start the slow commands.
    11	  5. Run each check in its own try block. A check that raises scores 0 and says why.
    12	  6. Add up. Pass needs 98 or more, every hard gate green and no open BLOCK finding.
    13	  7. Write score.json and scorecard.md, then the review index for A, then check that every index link resolves.
    14	"""
    15	from __future__ import annotations
    16	
    17	import importlib.util
    18	import json
    19	import os
    20	import secrets
    21	import shutil
    22	import sys
    23	import time
    24	import traceback
    25	from datetime import datetime, timezone
    26	from pathlib import Path
    27	from typing import Callable
    28	
    29	from _lib.atomic import atomic_write_bytes, atomic_write_json
    30	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    31	
    32	from . import codegate, ctx as ctxmod, decisions, findings, vrubric
    33	
    34	ACCEPT = "acceptance-01"
    35	LAST = ("HG3", "HG8", "HG9", "I4")           # these read the other checks' records, so they run after them
    36	SLOW = (("product", "check"),)         # started in the background before the first check
    37	CHECK_TIMEOUT = 1500
    38	
    39	
    40	def utc() -> str:
    41	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    42	
    43	
    44	def paths(root: Path) -> dict[str, Path]:
    45	    root = Path(root)
    46	    A, O = root / "08-audit" / ACCEPT, root / "07-outputs" / ACCEPT
    47	    return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
    48	            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
    49	            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
    50	
    51	
    52	def clear_outputs(root: Path) -> list[str]:
    53	    """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    54	    P = paths(root)
    55	    gone: list[str] = []
    56	    if P["checks"].is_dir():
    57	        for f in sorted(P["checks"].glob("*.json")):
    58	            f.unlink()
    59	            gone.append(f.relative_to(root).as_posix())
    60	    for k in ("score", "scorecard", "review", "manifest"):
    61	        if P[k].is_file():
    62	            P[k].unlink()
    63	            gone.append(P[k].relative_to(root).as_posix())
    64	    return gone
    65	
    66	
    67	def load_check(path: Path) -> Callable:
    68	    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    69	    mod = importlib.util.module_from_spec(spec)
    70	    sys.modules[spec.name] = mod
    71	    spec.loader.exec_module(mod)
    72	    fn = getattr(mod, "run", None)
    73	    if not callable(fn):
    74	        raise RuntimeError(f"{path.name} has no run(ctx)")
    75	    return fn
    76	
    77	
    78	def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str) -> dict:
    79	    root = shared.root
    80	    P = paths(root)
    81	    src_rel = f"08-audit/checks/{row.id}.py"
    82	    src = root / src_rel
    83	    cx = ctxmod.Ctx(shared, row.id)
    84	    t0 = time.time()
    85	    rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
    86	                 "requirement": row.text[:600], "proof": row.proof,
    87	                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
    88	                 "check_file": src_rel}
    89	    gate = codegate.check_record(root, row.id, src_rel)
    90	    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
    91	                        "core_ok": core_ok, "core_reason": core_reason}
    92	    try:
    93	        if not src.is_file():
    94	            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
    95	        else:
    96	            res = load_check(src)(cx)
    97	            if not isinstance(res, dict) or "passed" not in res:
    98	                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
    99	    except Exception as exc:                         # a crash scores 0 and says where
   100	        tb = traceback.format_exc().splitlines()
   101	        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   102	    would_pass = bool(res.get("passed"))
   103	    gated = would_pass and not (gate.ok and core_ok)
   104	    passed = would_pass and gate.ok and core_ok
   105	    status = "pass" if passed else ("waiting" if res.get("waiting_on_person") and gate.ok and core_ok else "fail")
   106	    if gated:
   107	        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   108	    rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   109	    rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   110	                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   111	                "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   112	                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   113	    atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   114	    return rec
   115	
   116	
   117	def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
   118	    sel = [r for r in rows if not only or r.id in only]
   119	    first = [r for r in sel if r.id not in LAST]
   120	    last = [r for r in sel if r.id in LAST]
   121	    last.sort(key=lambda r: LAST.index(r.id))
   122	    return first + last
   123	
   124	
   125	def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict) -> dict:
   126	    scored = [r for r in rows if r.kind == "row"]
   127	    gates = [r for r in rows if r.kind == "gate"]
   128	    earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
   129	    gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
   130	                       "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
   131	    red = [g for g, v in gate_doc.items() if not v["green"]]
   132	    failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"]]
   133	    waiting = [r.id for r in scored if recs.get(r.id, {}).get("status") == "waiting"]
   134	    open_block = findings_sum["open_block"]
   135	    ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows)
   136	    return {"earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
   137	            "gates": gate_doc, "gates_green": len(gates) - len(red), "gates_total": len(gates), "failed_rows": failed,
   138	            "waiting_on_person": waiting, "open_block_findings": open_block}
   139	
   140	
   141	def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
   142	    t = doc["totals"]
   143	    out = [f"# Scorecard: {doc['run_id']}", "",
   144	           f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
   145	           f"**{t['earned']} of {t['possible']}** (pass mark {t['pass_mark']}). Hard gates green: {t['gates_green']} of {t['gates_total']}. "
   146	           f"Open BLOCK findings: {len(t['open_block_findings'])}. Result: **{'PASS' if t['pass'] else 'NOT PASSED'}**.", ""]
   147	    if t["waiting_on_person"]:
   148	        out.append(f"Waiting on a person (not failed by the machine): {', '.join(t['waiting_on_person'])}.")
   149	    if t["failed_rows"]:
   150	        out.append(f"Failed rows: {', '.join(t['failed_rows'])}.")
   151	    out += ["", "Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.", "",
   152	            "| ID | Pts | Got | Status | Judge | Observed | Blocker |", "|---|---|---|---|---|---|---|"]
   153	
   154	    def cell(s, n):
   155	        s = str(s or "").replace("|", "/").replace("\n", " ")
   156	        return s if len(s) <= n else s[: n - 1] + "…"
   157	
   158	    for r in rows:
   159	        x = recs.get(r.id)
   160	        if x is None:
   161	            out.append(f"| {r.id} | {r.weight or 'gate'} | 0 | not run | {r.judge} | | |")
   162	            continue
   163	        out.append(f"| {r.id} | {r.weight or 'gate'} | {x['points'] if r.kind == 'row' else ('green' if x['passed'] else 'red')} | {x['status']} | "
   164	                   f"{cell(r.judge, 28)} | {cell(x.get('observed'), 170)} | {cell(x.get('blocker'), 170)} |")
   165	    out += ["", "## Row detail", ""]
   166	    for r in rows:
   167	        x = recs.get(r.id)
   168	        if x is None:
   169	            continue
   170	        cg = x["code_gate"]
   171	        out += [f"### {r.id} ({r.weight or 'hard gate'}): {x['status']}", "",
   172	                f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
   173	                f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
   174	                f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
   175	                f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
   176	                f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
   177	                f"- Observed: {cell(x.get('observed'), 900)}"]
   178	        if x.get("blocker"):
   179	            out.append(f"- Blocker: {cell(x['blocker'], 900)}")
   180	        for c in x["commands"][:6]:
   181	            out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
   182	        out.append("")
   183	    return "\n".join(out) + "\n"
   184	
   185	
   186	def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
   187	            reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True) -> tuple[dict, int]:
   188	    root = Path(root)
   189	    os.environ["ZS_ENGINE_ROOT"] = str(root)
   190	    P = paths(root)
   191	    started = utc()
   192	    run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
   193	    rows = vrubric.load(root)
   194	    core = codegate.check_core(root)
   195	    shared = ctxmod.Shared(root, run_id)
   196	    cleared: list[str] = []
   197	    try:
   198	        if only is None:
   199	            cleared = clear_outputs(root)
   200	        P["checks"].mkdir(parents=True, exist_ok=True)
   201	        shared.cleared = cleared                                   # type: ignore[attr-defined]
   202	        shared.started = started                                   # type: ignore[attr-defined]
   203	        shared.rows = rows                                         # type: ignore[attr-defined]
   204	        shared.core = core                                         # type: ignore[attr-defined]
   205	        shared.dec = decisions.refresh(root, reader=reader, offline=offline)   # type: ignore[attr-defined]
   206	        shared.reader = reader                                     # type: ignore[attr-defined]
   207	        pre = ctxmod.Ctx(shared, "_pre")
   208	        if only is None and rebuild_db:
   209	            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
   210	            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
   211	        if index and only is None:
   212	            from . import index as idx
   213	            idx.build(root, phase=1)
   214	        for pipe, sub in (SLOW if only is None else ()):
   215	            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
   216	        recs: dict[str, dict] = {}
   217	        shared.results = recs
   218	        for row in order(rows, only):
   219	            say(f"  {row.id:<4} ...")
   220	            rec = run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=started)
   221	            recs[row.id] = rec
   222	            say(f"  {row.id:<4} {rec['status']:<7} {rec['points'] if row.kind == 'row' else ''}{'' if row.kind == 'row' else ('green' if rec['passed'] else 'red')}  {str(rec.get('observed'))[:110]}")
   223	        frows = findings.read(root)
   224	        fsum = findings.summary(frows)
   225	        totals = score(rows, recs, fsum)
   226	        finished = utc()
   227	        doc = {"schema": "score-v1", "run_id": run_id, "acceptance": ACCEPT, "root": str(root), "started_at": started,
   228	               "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
   229	               "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
   230	               "partial_run": only is not None, "totals": totals, "findings": fsum,
   231	               "decisions": {k: v["state"] for k, v in shared.dec.items()},
   232	               "rows": [{"id": r.id, "weight": r.weight, "kind": r.kind, "judge": r.judge, "status": recs[r.id]["status"],
   233	                         "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{ACCEPT}/checks/{r.id}.json",
   234	                         "record_sha256": sha256_file(P["checks"] / f"{r.id}.json")} for r in rows if r.id in recs]}
   235	        if write and only is None:
   236	            atomic_write_json(P["score"], doc)
   237	            atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
   238	            if index:
   239	                from . import index as idx
   240	                chk = idx.build(root, phase=2)
   241	                doc["index"] = chk
   242	                atomic_write_json(P["score"], doc)
   243	        return doc, (0 if totals["pass"] else 1)
   244	    finally:
   245	        shared.close()
FILE:03-pipelines/verify/ctx.py
     1	"""What a check sees: one context per run, shared by every check.
     2	
     3	A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
     4	  - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
     5	  - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
     6	    token survives `_lib.envsafe.tool_env`), capture its output and record it in the check's proof. Identical argv run
     7	    once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
     8	  - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
     9	  - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.
    10	
    11	Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	import os
    17	import re
    18	import subprocess
    19	import threading
    20	import time
    21	from concurrent.futures import Future, ThreadPoolExecutor
    22	from dataclasses import dataclass, field
    23	from pathlib import Path
    24	from typing import Any
    25	
    26	from _lib import envsafe
    27	from _lib.hashing import sha256_bytes, sha256_file
    28	
    29	ACCEPT = "acceptance-01"
    30	MAX_KEEP = 200_000            # characters of one command's output kept in memory
    31	TAIL = 600                    # characters of output stored in the proof record
    32	
    33	_SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    34	                     r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    35	
    36	
    37	def redact(text: str) -> str:
    38	    return _SECRET.sub("[redacted]", text)
    39	
    40	
    41	@dataclass
    42	class Cmd:
    43	    argv: list[str]
    44	    rc: int
    45	    out: str
    46	    secs: float
    47	    timed_out: bool = False
    48	
    49	    @property
    50	    def ok(self) -> bool:
    51	        return self.rc == 0 and not self.timed_out
    52	
    53	    def record(self) -> dict:
    54	        out = redact(self.out)
    55	        return {"argv": [redact(a) for a in self.argv], "rc": self.rc, "secs": round(self.secs, 1),
    56	                "timed_out": self.timed_out, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    57	                "output_tail": out[-TAIL:]}
    58	
    59	    def lines(self) -> list[str]:
    60	        return self.out.splitlines()
    61	
    62	    def json(self) -> Any:
    63	        """The last JSON document in the output (a whole-output document first, then the last line that parses)."""
    64	        text = self.out.strip()
    65	        try:
    66	            return json.loads(text)
    67	        except ValueError:
    68	            pass
    69	        start = text.find("\n{")
    70	        while start != -1:
    71	            try:
    72	                return json.loads(text[start + 1:])
    73	            except ValueError:
    74	                start = text.find("\n{", start + 1)
    75	        for ln in reversed(text.splitlines()):
    76	            try:
    77	                return json.loads(ln)
    78	            except ValueError:
    79	                continue
    80	        raise ValueError("no JSON in the command output")
    81	
    82	
    83	class Shared:
    84	    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
    85	
    86	    def __init__(self, root: Path, run_id: str):
    87	        self.root = root
    88	        self.run_id = run_id
    89	        self._cmds: dict[tuple, Future] = {}
    90	        self._lock = threading.Lock()
    91	        self._shas: dict[str, str] = {}
    92	        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
    93	        self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
    94	
    95	    def close(self) -> None:
    96	        self.pool.shutdown(wait=False, cancel_futures=True)
    97	
    98	
    99	class Ctx:
   100	    def __init__(self, shared: Shared, rid: str):
   101	        self.shared = shared
   102	        self.rid = rid
   103	        self.root = shared.root
   104	        self.O = self.root / "07-outputs" / ACCEPT
   105	        self.A = self.root / "08-audit" / ACCEPT
   106	        self.commands: list[dict] = []
   107	        self.inputs: dict[str, str] = {}
   108	        self.artefacts: list[str] = []
   109	        self.notes: list[str] = []
   110	
   111	    # ---- files -------------------------------------------------------------------------------------------
   112	    def path(self, rel: str | Path) -> Path:
   113	        p = Path(rel)
   114	        return p if p.is_absolute() else self.root / p
   115	
   116	    def rel(self, p: str | Path) -> str:
   117	        try:
   118	            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   119	        except ValueError:
   120	            return str(p)
   121	
   122	    def exists(self, rel: str | Path) -> bool:
   123	        return self.path(rel).exists()
   124	
   125	    def sha(self, rel: str | Path) -> str | None:
   126	        p = self.path(rel)
   127	        key = str(p)
   128	        with self.shared._lock:
   129	            if key in self.shared._shas:
   130	                h = self.shared._shas[key]
   131	                self.inputs[self.rel(p)] = h
   132	                return h
   133	        if not p.is_file():
   134	            return None
   135	        h = sha256_file(p)
   136	        with self.shared._lock:
   137	            self.shared._shas[key] = h
   138	        self.inputs[self.rel(p)] = h
   139	        return h
   140	
   141	    def json(self, rel: str | Path, default: Any = None) -> Any:
   142	        p = self.path(rel)
   143	        if not p.is_file():
   144	            return default
   145	        self.sha(p)
   146	        try:
   147	            return json.loads(p.read_text(encoding="utf-8"))
   148	        except (OSError, ValueError):
   149	            return default
   150	
   151	    def text(self, rel: str | Path, default: str = "") -> str:
   152	        p = self.path(rel)
   153	        if not p.is_file():
   154	            return default
   155	        self.sha(p)
   156	        return p.read_text(encoding="utf-8", errors="replace")
   157	
   158	    def jsonl(self, rel: str | Path) -> list[dict]:
   159	        out = []
   160	        for ln in self.text(rel).splitlines():
   161	            ln = ln.strip()
   162	            if ln:
   163	                try:
   164	                    out.append(json.loads(ln))
   165	                except ValueError:
   166	                    pass
   167	        return out
   168	
   169	    def files(self, rel: str, pattern: str = "*") -> list[Path]:
   170	        base = self.path(rel)
   171	        return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   172	
   173	    def art(self, *rels: str | Path) -> None:
   174	        for r in rels:
   175	            s = self.rel(r)
   176	            if s not in self.artefacts:
   177	                self.artefacts.append(s)
   178	
   179	    # ---- commands ----------------------------------------------------------------------------------------
   180	    def _env(self, extra: dict | None = None) -> dict:
   181	        env = envsafe.tool_env()
   182	        env["ZS_ENGINE_ROOT"] = str(self.root)
   183	        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   184	        env.update(extra or {})
   185	        return env
   186	
   187	    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   188	        t0 = time.time()
   189	        try:
   190	            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   191	                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   192	            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   193	            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0)
   194	        except subprocess.TimeoutExpired as exc:
   195	            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   196	            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   197	        except OSError as exc:
   198	            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   199	
   200	    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   201	           cache: bool = True, async_: bool = False) -> Cmd:
   202	        """Run `argv` (once per verify run when `cache`) and record it in this check's proof."""
   203	        if not cache:
   204	            cmd = self._run(argv, timeout, cwd, env)
   205	        else:
   206	            key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   207	            with self.shared._lock:
   208	                fut = self.shared._cmds.get(key)
   209	                mine = fut is None
   210	                if mine:
   211	                    fut = Future()
   212	                    self.shared._cmds[key] = fut
   213	            if mine:
   214	                try:
   215	                    fut.set_result(self._run(argv, timeout, cwd, env))
   216	                except BaseException as exc:         # pragma: no cover - _run does not raise
   217	                    fut.set_exception(exc)
   218	            cmd = fut.result()
   219	        self.commands.append(cmd.record())
   220	        return cmd
   221	
   222	    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   223	        """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   224	        key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   225	        with self.shared._lock:
   226	            if key in self.shared._cmds:
   227	                return
   228	            self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   229	
   230	    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   231	        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   232	                       env=env, cache=cache)
   233	
   234	    def tool(self, name: str) -> str | None:
   235	        from shutil import which
   236	        return which(name, path=self._env().get("PATH"))
   237	
   238	    # ---- results -----------------------------------------------------------------------------------------
   239	    def _result(self, passed: bool, observed: str, **kw) -> dict:
   240	        r = {"passed": bool(passed), "observed": observed}
   241	        r.update({k: v for k, v in kw.items() if v is not None})
   242	        return r
   243	
   244	    def passed(self, observed: str, **kw) -> dict:
   245	        return self._result(True, observed, **kw)
   246	
   247	    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   248	        return self._result(False, observed, blocker=blocker or observed, **kw)
   249	
   250	    def waiting(self, observed: str, who: str, **kw) -> dict:
   251	        """Everything the machine can check holds, and the rest needs a named person's signed record."""
   252	        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   253	                            waiting_for=who, **kw)
   254	
   255	    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   256	        """Combine named sub-checks (name, ok, detail). Passes only when every part passes."""
   257	        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   258	        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   259	        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   260	        if bad:
   261	            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   262	        return self.passed(obs[:3000], parts=parts_doc, **kw)
   263	
   264	
   265	def new_ctx(shared: Shared, rid: str) -> Ctx:
   266	    return Ctx(shared, rid)
   267	
   268	
   269	def env_has(name: str) -> bool:
   270	    return bool(os.environ.get(name))
FILE:03-pipelines/verify/checklib.py
     1	"""Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
     2	
     3	The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
     4	report of itself.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	import shutil
    11	import statistics
    12	import tempfile
    13	from pathlib import Path
    14	
    15	PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?\s*[:\-]?\s+(.*)$")
    16	
    17	
    18	def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    19	    """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail."""
    20	    out: list[tuple[str, bool, str]] = []
    21	    lines = cmd.lines()
    22	    for i, ln in enumerate(lines):
    23	        m = PART.match(ln)
    24	        if not m:
    25	            continue
    26	        tag, name = m.group(1).upper(), m.group(2).strip()
    27	        if tag == "WARN" and not warn_ok:
    28	            ok = False
    29	        else:
    30	            ok = tag in ("PASS", "OK", "WARN")
    31	        detail = ""
    32	        if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    33	            detail = lines[i + 1].strip()
    34	        out.append((name[:140], ok, detail[:240]))
    35	    return out
    36	
    37	
    38	def probe(ctx, path) -> dict | None:
    39	    """ffprobe the file ourselves (not the pipeline's report)."""
    40	    p = ctx.path(path)
    41	    if not p.is_file():
    42	        return None
    43	    ctx.sha(p)
    44	    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    45	    if not c.ok:
    46	        return None
    47	    try:
    48	        return json.loads(c.out[c.out.find("{"):])
    49	    except ValueError:
    50	        return None
    51	
    52	
    53	def video_stream(pr: dict) -> dict:
    54	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    55	
    56	
    57	def audio_stream(pr: dict) -> dict:
    58	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    59	
    60	
    61	def fps(stream: dict) -> float | None:
    62	    try:
    63	        a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    64	        return int(a) / int(b) if int(b) else None
    65	    except (ValueError, ZeroDivisionError):
    66	        return None
    67	
    68	
    69	def loudness(ctx, path) -> dict | None:
    70	    """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    71	    p = ctx.path(path)
    72	    if not p.is_file():
    73	        return None
    74	    ctx.sha(p)
    75	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    76	    tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    77	    i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    78	    tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    79	    if not i:
    80	        return None
    81	    return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    82	
    83	
    84	def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    85	    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines."""
    86	    p = ctx.path(path)
    87	    ctx.sha(p)
    88	    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    89	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
    90	    return [ln for ln in c.lines() if re.search(rx, ln)]
    91	
    92	
    93	def median(xs):
    94	    return statistics.median(xs) if xs else None
    95	
    96	
    97	def tempdir(prefix: str = "verify-") -> Path:
    98	    return Path(tempfile.mkdtemp(prefix=prefix))
    99	
   100	
   101	def rmtree(p: Path) -> None:
   102	    shutil.rmtree(p, ignore_errors=True)
   103	
   104	
   105	def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   106	    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   107	    return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   108	
   109	
   110	def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   111	    es = qc_checks(qc, *rubrics)
   112	    bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   113	    return (bool(es) and not bad), bad
   114	
   115	
   116	def count_words(s: str) -> int:
   117	    return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   118	
   119	
   120	def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
   121	    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
   122	    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   123	            *extra, *paths]
   124	    c = ctx.sh(argv, timeout=900)
   125	    m = re.search(r"(\d+) passed", c.out)
   126	    f = re.search(r"(\d+) failed", c.out)
   127	    n = int(m.group(1)) if m else 0
   128	    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   129	    return (name, c.rc == 0 and n >= min_tests and not f,
   130	            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")
   131	
   132	
   133	def cmd_json(cmd):
   134	    """The first JSON object in a command's output, or {}."""
   135	    out = cmd.out
   136	    i = out.find("{")
   137	    if i < 0:
   138	        return {}
   139	    try:
   140	        return json.loads(out[i:])
   141	    except ValueError:
   142	        dec = json.JSONDecoder()
   143	        try:
   144	            return dec.raw_decode(out[i:])[0]
   145	        except ValueError:
   146	            return {}
   147	
   148	
   149	def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   150	    return (name, bool(ok), detail[:240])
   151	
   152	
   153	def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
   154	    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   155	    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing)."""
   156	    r = ctx.all_of(parts)
   157	    if not r["passed"]:
   158	        return r
   159	    dec = getattr(ctx.shared, "dec", {}) or {}
   160	    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   161	    if pending:
   162	        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   163	    return r
   164	
   165	
   166	def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   167	    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   168	    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   169	    import subprocess
   170	    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   171	                          "images": {k: str(v) for k, v in images.items()}})
   172	    try:
   173	        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40)
   174	        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   175	        return {q: float(a["noul"]) for q, a in ans.items()} if ans and all("noul" in a for a in ans.values()) else None
   176	    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   177	        return None
   178	
   179	
   180	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   181	    """Re-hash every output (and every input that resolves to a file) listed in `<reldir>/manifest.json` from the bytes."""
   182	    from _lib.hashing import sha256_file
   183	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   184	    base = ctx.path(reldir)
   185	    bad, n = [], 0
   186	    for side in ("outputs", "inputs"):
   187	        for e in man.get(side, []) or []:
   188	            p = e.get("path", "") if isinstance(e, dict) else ""
   189	            f = next((c for c in (base / p, ctx.root / p, ctx.O / p) if p and c.is_file()), None)
   190	            if f is None:
   191	                if side == "outputs":
   192	                    bad.append(f"{p} missing")
   193	                continue
   194	            n += 1
   195	            if sha256_file(f) != e.get("sha256"):
   196	                bad.append(f"{p} changed since the manifest")
   197	    outs = len(man.get("outputs", []) or [])
   198	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   199	
   200	
   201	def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   202	    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   203	    r = ctx.engine(*args, timeout=timeout)
   204	    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   205	    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   206	    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   207	
   208	
   209	def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   210	    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran."""
   211	    r = ctx.engine("test", "--only", pipeline, timeout=900)
   212	    m = re.search(r"Ran (\d+) tests?", r.out)
   213	    n = int(m.group(1)) if m else 0
   214	    return (name, r.ok and n >= min_tests, f"ran {n} tests; exit {r.rc}")
   215	
   216	
   217	def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
   218	    """The blind-panel half of a row. Re-reads the newest verdict.json under A/blind/<kind>/ and recomputes the rule from the raw ballots
   219	    (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and every slop control, three families)."""
   220	    base = ctx.A / "blind" / kind
   221	    vs = sorted(base.glob("*/verdict.json"), key=lambda p: (ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")) if base.is_dir() else []
   222	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   223	    if not vs:
   224	        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   225	    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
   226	    bad, fam = [], set()
   227	    for jn, j in (v.get("judges") or {}).items():
   228	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
   229	        okj = m is not None and m >= 4.4 and dims and all(x >= 4.0 for x in dims.values()) and roles.get("candidate", -1) > max([x for r, x in roles.items() if r != "candidate"] or [9])
   230	        if okj:
   231	            fam.add(j.get("family"))
   232	        else:
   233	            bad.append(f"{jn} mean {m}")
   234	    ok = not bad and len(fam) >= 3 and v.get("passed") is True
   235	    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; judges failing {bad}; families passing {sorted(f for f in fam if f)}")
FILE:03-pipelines/verify/codegate.py
     1	"""Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.
     2	
     3	A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
     4	and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
     5	runner accepts a record only when
     6	  * the file's current bytes hash to the recorded SHA-256,
     7	  * the transcript exists and hashes to the recorded transcript SHA-256,
     8	  * the transcript header says `model: gpt-6.1-sol` and read-only sandbox, and
     9	  * either the transcript holds the token of the current bytes (Sol read exactly these bytes), or the record is
    10	    `fixed-after-escalation` and every finding it lists is closed in 08-audit/findings.jsonl.
    11	A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	from dataclasses import dataclass
    17	from pathlib import Path
    18	
    19	from _lib.hashing import sha256_file
    20	
    21	REVIEWS = "08-audit/checks/reviews"
    22	CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
    23	SOL_MODEL = "gpt-6.1-sol"
    24	
    25	
    26	def token(rel: str, sha: str) -> str:
    27	    return f"{rel}@{sha[:16]}"
    28	
    29	
    30	def core_members(root: Path) -> list[str]:
    31	    d = Path(root) / "03-pipelines" / "verify"
    32	    names = sorted(p.name for p in d.glob("*.py"))
    33	    return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]
    34	
    35	
    36	def core_sha(root: Path) -> tuple[str, dict[str, str]]:
    37	    from _lib.hashing import sha256_json
    38	    files = {}
    39	    for rel in core_members(root):
    40	        p = Path(root) / rel
    41	        files[rel] = sha256_file(p) if p.is_file() else "missing"
    42	    return sha256_json(files), files
    43	
    44	
    45	@dataclass(frozen=True)
    46	class Verdict:
    47	    ok: bool
    48	    reason: str
    49	    record: dict | None = None
    50	
    51	
    52	def _load(path: Path) -> dict | None:
    53	    try:
    54	        d = json.loads(path.read_text(encoding="utf-8"))
    55	        return d if isinstance(d, dict) else None
    56	    except (OSError, ValueError):
    57	        return None
    58	
    59	
    60	def _closed(root: Path, ids: list[str]) -> tuple[bool, str]:
    61	    rows = {}
    62	    p = Path(root) / "08-audit" / "findings.jsonl"
    63	    try:
    64	        for ln in p.read_text(encoding="utf-8").splitlines():
    65	            if ln.strip():
    66	                r = json.loads(ln)
    67	                rows[r.get("id")] = r      # later rows supersede earlier ones
    68	    except (OSError, ValueError):
    69	        return False, "findings.jsonl cannot be read"
    70	    for i in ids:
    71	        r = rows.get(i)
    72	        if r is None:
    73	            return False, f"finding {i} is not in findings.jsonl"
    74	        if r.get("status") not in ("fixed", "false", "no_change_needed"):
    75	            return False, f"finding {i} is {r.get('status')}"
    76	    return True, "all listed findings closed"
    77	
    78	
    79	def _check_transcript(root: Path, rec: dict, need_token: str | None) -> tuple[bool, str]:
    80	    tp = Path(root) / str(rec.get("transcript", ""))
    81	    if not rec.get("transcript") or not tp.is_file():
    82	        return False, "no Sol transcript on file"
    83	    if sha256_file(tp) != rec.get("transcript_sha256"):
    84	        return False, "the Sol transcript changed after the record was made"
    85	    head = tp.read_text(encoding="utf-8", errors="replace")[:4000]
    86	    if f"model: {SOL_MODEL}" not in head:
    87	        return False, f"the transcript header is not a {SOL_MODEL} session"
    88	    if "sandbox: read-only" not in head:
    89	        return False, "the transcript is not from a read-only review session"
    90	    if need_token is not None:
    91	        txt = tp.read_text(encoding="utf-8", errors="replace")
    92	        i = txt.find("\ncodex\n")          # only what the model said counts; the prompt echo above the first marker does not
    93	        if i < 0 or need_token not in txt[i:]:
    94	            return False, "the transcript does not name these exact bytes in the model's own output"
    95	    return True, "transcript ok"
    96	
    97	
    98	def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
    99	    """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   100	    root = Path(root)
   101	    f = root / rel_file
   102	    if not f.is_file():
   103	        return Verdict(False, f"{rel_file} does not exist")
   104	    rec = _load(root / REVIEWS / f"{rid}.json")
   105	    if rec is None:
   106	        return Verdict(False, f"no Sol review record for {rid}")
   107	    sha = sha256_file(f)
   108	    if rec.get("sha256") != sha:
   109	        return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   110	    if rec.get("path") != rel_file:
   111	        return Verdict(False, "the record names a different file", rec)
   112	    verdict = rec.get("verdict")
   113	    if verdict == "clean":
   114	        ok, why = _check_transcript(root, rec, token(rel_file, sha))
   115	    elif verdict == "fixed-after-escalation":
   116	        ok, why = _check_transcript(root, rec, None)
   117	        if ok:
   118	            ids = rec.get("closed_findings") or []
   119	            if not ids:
   120	                ok, why = False, "fixed-after-escalation record lists no findings"
   121	            else:
   122	                ok, why = _closed(root, ids)
   123	    else:
   124	        ok, why = False, f"unknown verdict {verdict!r}"
   125	    return Verdict(ok, why, rec)
   126	
   127	
   128	def check_core(root: Path) -> Verdict:
   129	    root = Path(root)
   130	    rec = _load(root / REVIEWS / "_core.json")
   131	    if rec is None:
   132	        return Verdict(False, "no Sol review record for the verifier core")
   133	    now, files = core_sha(root)
   134	    if rec.get("core_sha256") != now:
   135	        changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
   136	        return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
   137	    verdict = rec.get("verdict")
   138	    if verdict == "clean":
   139	        toks = [token(k, v) for k, v in files.items()]
   140	        tp = root / str(rec.get("transcript", ""))
   141	        ok, why = _check_transcript(root, rec, None)
   142	        if ok:
   143	            text = tp.read_text(encoding="utf-8", errors="replace")
   144	            text = text[text.find("\ncodex\n"):] if "\ncodex\n" in text else ""     # the model's own output only
   145	            missing = [t for t in toks if t not in text]
   146	            if missing:
   147	                ok, why = False, f"the transcript does not name these exact bytes: {missing[:3]}"
   148	    elif verdict == "fixed-after-escalation":
   149	        ok, why = _check_transcript(root, rec, None)
   150	        if ok:
   151	            ids = rec.get("closed_findings") or []
   152	            ok, why = (_closed(root, ids) if ids else (False, "fixed-after-escalation record lists no findings"))
   153	    else:
   154	        ok, why = False, f"unknown verdict {verdict!r}"
   155	    return Verdict(ok, why, rec)
   156	
   157	
   158	def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
   159	                 closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "") -> Path:
   160	    from _lib.atomic import atomic_write_json
   161	    root = Path(root)
   162	    sha = sha256_file(root / rel_file)
   163	    tp = root / transcript_rel
   164	    rec = {"id": rid, "path": rel_file, "sha256": sha, "token": token(rel_file, sha), "reviewer": SOL_MODEL,
   165	           "effort": "xhigh", "transcript": transcript_rel, "transcript_sha256": sha256_file(tp),
   166	           "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   167	    return atomic_write_json(root / REVIEWS / f"{rid}.json", rec)
   168	
   169	
   170	def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
   171	                      reviewed_at: str | None = None, note: str = "") -> Path:
   172	    from _lib.atomic import atomic_write_json
   173	    root = Path(root)
   174	    digest, files = core_sha(root)
   175	    tp = root / transcript_rel
   176	    rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
   177	           "transcript": transcript_rel, "transcript_sha256": sha256_file(tp), "verdict": verdict,
   178	           "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   179	    return atomic_write_json(root / REVIEWS / "_core.json", rec)

codex
The first pass shows several checks that validate labels or command exit codes rather than the underlying state. I’m narrowing those to reproducible false passes, especially around launchd installation, job-step discovery, pilot closure, and the audit-log assertions.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/verify/ctx.py | sed -n '99,280p'; nl -ba 03-pipelines/verify/checklib.py | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
    99	class Ctx:
   100	    def __init__(self, shared: Shared, rid: str):
   101	        self.shared = shared
   102	        self.rid = rid
   103	        self.root = shared.root
   104	        self.O = self.root / "07-outputs" / ACCEPT
   105	        self.A = self.root / "08-audit" / ACCEPT
   106	        self.commands: list[dict] = []
   107	        self.inputs: dict[str, str] = {}
   108	        self.artefacts: list[str] = []
   109	        self.notes: list[str] = []
   110	
   111	    # ---- files -------------------------------------------------------------------------------------------
   112	    def path(self, rel: str | Path) -> Path:
   113	        p = Path(rel)
   114	        return p if p.is_absolute() else self.root / p
   115	
   116	    def rel(self, p: str | Path) -> str:
   117	        try:
   118	            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   119	        except ValueError:
   120	            return str(p)
   121	
   122	    def exists(self, rel: str | Path) -> bool:
   123	        return self.path(rel).exists()
   124	
   125	    def sha(self, rel: str | Path) -> str | None:
   126	        p = self.path(rel)
   127	        key = str(p)
   128	        with self.shared._lock:
   129	            if key in self.shared._shas:
   130	                h = self.shared._shas[key]
   131	                self.inputs[self.rel(p)] = h
   132	                return h
   133	        if not p.is_file():
   134	            return None
   135	        h = sha256_file(p)
   136	        with self.shared._lock:
   137	            self.shared._shas[key] = h
   138	        self.inputs[self.rel(p)] = h
   139	        return h
   140	
   141	    def json(self, rel: str | Path, default: Any = None) -> Any:
   142	        p = self.path(rel)
   143	        if not p.is_file():
   144	            return default
   145	        self.sha(p)
   146	        try:
   147	            return json.loads(p.read_text(encoding="utf-8"))
   148	        except (OSError, ValueError):
   149	            return default
   150	
   151	    def text(self, rel: str | Path, default: str = "") -> str:
   152	        p = self.path(rel)
   153	        if not p.is_file():
   154	            return default
   155	        self.sha(p)
   156	        return p.read_text(encoding="utf-8", errors="replace")
   157	
   158	    def jsonl(self, rel: str | Path) -> list[dict]:
   159	        out = []
   160	        for ln in self.text(rel).splitlines():
   161	            ln = ln.strip()
   162	            if ln:
   163	                try:
   164	                    out.append(json.loads(ln))
   165	                except ValueError:
   166	                    pass
   167	        return out
   168	
   169	    def files(self, rel: str, pattern: str = "*") -> list[Path]:
   170	        base = self.path(rel)
   171	        return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   172	
   173	    def art(self, *rels: str | Path) -> None:
   174	        for r in rels:
   175	            s = self.rel(r)
   176	            if s not in self.artefacts:
   177	                self.artefacts.append(s)
   178	
   179	    # ---- commands ----------------------------------------------------------------------------------------
   180	    def _env(self, extra: dict | None = None) -> dict:
   181	        env = envsafe.tool_env()
   182	        env["ZS_ENGINE_ROOT"] = str(self.root)
   183	        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   184	        env.update(extra or {})
   185	        return env
   186	
   187	    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   188	        t0 = time.time()
   189	        try:
   190	            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   191	                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   192	            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   193	            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0)
   194	        except subprocess.TimeoutExpired as exc:
   195	            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   196	            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   197	        except OSError as exc:
   198	            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   199	
   200	    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   201	           cache: bool = True, async_: bool = False) -> Cmd:
   202	        """Run `argv` (once per verify run when `cache`) and record it in this check's proof."""
   203	        if not cache:
   204	            cmd = self._run(argv, timeout, cwd, env)
   205	        else:
   206	            key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   207	            with self.shared._lock:
   208	                fut = self.shared._cmds.get(key)
   209	                mine = fut is None
   210	                if mine:
   211	                    fut = Future()
   212	                    self.shared._cmds[key] = fut
   213	            if mine:
   214	                try:
   215	                    fut.set_result(self._run(argv, timeout, cwd, env))
   216	                except BaseException as exc:         # pragma: no cover - _run does not raise
   217	                    fut.set_exception(exc)
   218	            cmd = fut.result()
   219	        self.commands.append(cmd.record())
   220	        return cmd
   221	
   222	    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   223	        """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   224	        key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   225	        with self.shared._lock:
   226	            if key in self.shared._cmds:
   227	                return
   228	            self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   229	
   230	    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   231	        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   232	                       env=env, cache=cache)
   233	
   234	    def tool(self, name: str) -> str | None:
   235	        from shutil import which
   236	        return which(name, path=self._env().get("PATH"))
   237	
   238	    # ---- results -----------------------------------------------------------------------------------------
   239	    def _result(self, passed: bool, observed: str, **kw) -> dict:
   240	        r = {"passed": bool(passed), "observed": observed}
   241	        r.update({k: v for k, v in kw.items() if v is not None})
   242	        return r
   243	
   244	    def passed(self, observed: str, **kw) -> dict:
   245	        return self._result(True, observed, **kw)
   246	
   247	    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   248	        return self._result(False, observed, blocker=blocker or observed, **kw)
   249	
   250	    def waiting(self, observed: str, who: str, **kw) -> dict:
   251	        """Everything the machine can check holds, and the rest needs a named person's signed record."""
   252	        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   253	                            waiting_for=who, **kw)
   254	
   255	    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   256	        """Combine named sub-checks (name, ok, detail). Passes only when every part passes."""
   257	        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   258	        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   259	        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   260	        if bad:
   261	            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   262	        return self.passed(obs[:3000], parts=parts_doc, **kw)
   263	
   264	
   265	def new_ctx(shared: Shared, rid: str) -> Ctx:
   266	    return Ctx(shared, rid)
   267	
   268	
   269	def env_has(name: str) -> bool:
   270	    return bool(os.environ.get(name))
     1	"""Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
     2	
     3	The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
     4	report of itself.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	import shutil
    11	import statistics
    12	import tempfile
    13	from pathlib import Path
    14	
    15	PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?\s*[:\-]?\s+(.*)$")
    16	
    17	
    18	def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    19	    """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail."""
    20	    out: list[tuple[str, bool, str]] = []
    21	    lines = cmd.lines()
    22	    for i, ln in enumerate(lines):
    23	        m = PART.match(ln)
    24	        if not m:
    25	            continue
    26	        tag, name = m.group(1).upper(), m.group(2).strip()
    27	        if tag == "WARN" and not warn_ok:
    28	            ok = False
    29	        else:
    30	            ok = tag in ("PASS", "OK", "WARN")
    31	        detail = ""
    32	        if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    33	            detail = lines[i + 1].strip()
    34	        out.append((name[:140], ok, detail[:240]))
    35	    return out
    36	
    37	
    38	def probe(ctx, path) -> dict | None:
    39	    """ffprobe the file ourselves (not the pipeline's report)."""
    40	    p = ctx.path(path)
    41	    if not p.is_file():
    42	        return None
    43	    ctx.sha(p)
    44	    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    45	    if not c.ok:
    46	        return None
    47	    try:
    48	        return json.loads(c.out[c.out.find("{"):])
    49	    except ValueError:
    50	        return None
    51	
    52	
    53	def video_stream(pr: dict) -> dict:
    54	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    55	
    56	
    57	def audio_stream(pr: dict) -> dict:
    58	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    59	
    60	
    61	def fps(stream: dict) -> float | None:
    62	    try:
    63	        a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    64	        return int(a) / int(b) if int(b) else None
    65	    except (ValueError, ZeroDivisionError):
    66	        return None
    67	
    68	
    69	def loudness(ctx, path) -> dict | None:
    70	    """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    71	    p = ctx.path(path)
    72	    if not p.is_file():
    73	        return None
    74	    ctx.sha(p)
    75	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    76	    tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    77	    i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    78	    tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    79	    if not i:
    80	        return None
    81	    return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    82	
    83	
    84	def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    85	    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines."""
    86	    p = ctx.path(path)
    87	    ctx.sha(p)
    88	    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    89	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
    90	    return [ln for ln in c.lines() if re.search(rx, ln)]
    91	
    92	
    93	def median(xs):
    94	    return statistics.median(xs) if xs else None
    95	
    96	
    97	def tempdir(prefix: str = "verify-") -> Path:
    98	    return Path(tempfile.mkdtemp(prefix=prefix))
    99	
   100	
   101	def rmtree(p: Path) -> None:
   102	    shutil.rmtree(p, ignore_errors=True)
   103	
   104	
   105	def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   106	    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   107	    return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   108	
   109	
   110	def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   111	    es = qc_checks(qc, *rubrics)
   112	    bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   113	    return (bool(es) and not bad), bad
   114	
   115	
   116	def count_words(s: str) -> int:
   117	    return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   118	
   119	
   120	def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
   121	    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
   122	    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   123	            *extra, *paths]
   124	    c = ctx.sh(argv, timeout=900)
   125	    m = re.search(r"(\d+) passed", c.out)
   126	    f = re.search(r"(\d+) failed", c.out)
   127	    n = int(m.group(1)) if m else 0
   128	    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   129	    return (name, c.rc == 0 and n >= min_tests and not f,
   130	            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")
   131	
   132	
   133	def cmd_json(cmd):
   134	    """The first JSON object in a command's output, or {}."""
   135	    out = cmd.out
   136	    i = out.find("{")
   137	    if i < 0:
   138	        return {}
   139	    try:
   140	        return json.loads(out[i:])
   141	    except ValueError:
   142	        dec = json.JSONDecoder()
   143	        try:
   144	            return dec.raw_decode(out[i:])[0]
   145	        except ValueError:
   146	            return {}
   147	
   148	
   149	def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   150	    return (name, bool(ok), detail[:240])
   151	
   152	
   153	def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
   154	    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   155	    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing)."""
   156	    r = ctx.all_of(parts)
   157	    if not r["passed"]:
   158	        return r
   159	    dec = getattr(ctx.shared, "dec", {}) or {}
   160	    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   161	    if pending:
   162	        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   163	    return r
   164	
   165	
   166	def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   167	    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   168	    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   169	    import subprocess
   170	    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   171	                          "images": {k: str(v) for k, v in images.items()}})
   172	    try:
   173	        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40)
   174	        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   175	        return {q: float(a["noul"]) for q, a in ans.items()} if ans and all("noul" in a for a in ans.values()) else None
   176	    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   177	        return None
   178	
   179	
   180	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   181	    """Re-hash every output (and every input that resolves to a file) listed in `<reldir>/manifest.json` from the bytes."""
   182	    from _lib.hashing import sha256_file
   183	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   184	    base = ctx.path(reldir)
   185	    bad, n = [], 0
   186	    for side in ("outputs", "inputs"):
   187	        for e in man.get(side, []) or []:
   188	            p = e.get("path", "") if isinstance(e, dict) else ""
   189	            f = next((c for c in (base / p, ctx.root / p, ctx.O / p) if p and c.is_file()), None)
   190	            if f is None:
   191	                if side == "outputs":
   192	                    bad.append(f"{p} missing")
   193	                continue
   194	            n += 1
   195	            if sha256_file(f) != e.get("sha256"):
   196	                bad.append(f"{p} changed since the manifest")
   197	    outs = len(man.get("outputs", []) or [])
   198	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   199	
   200	
   201	def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   202	    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   203	    r = ctx.engine(*args, timeout=timeout)
   204	    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   205	    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   206	    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   207	
   208	
   209	def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   210	    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran."""
   211	    r = ctx.engine("test", "--only", pipeline, timeout=900)
   212	    m = re.search(r"Ran (\d+) tests?", r.out)
   213	    n = int(m.group(1)) if m else 0
   214	    return (name, r.ok and n >= min_tests, f"ran {n} tests; exit {r.rc}")
   215	
   216	
   217	def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
   218	    """The blind-panel half of a row. Re-reads the newest verdict.json under A/blind/<kind>/ and recomputes the rule from the raw ballots
   219	    (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and every slop control, three families)."""
   220	    base = ctx.A / "blind" / kind
   221	    vs = sorted(base.glob("*/verdict.json"), key=lambda p: (ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")) if base.is_dir() else []
   222	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   223	    if not vs:
   224	        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   225	    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
   226	    bad, fam = [], set()
   227	    for jn, j in (v.get("judges") or {}).items():
   228	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
   229	        okj = m is not None and m >= 4.4 and dims and all(x >= 4.0 for x in dims.values()) and roles.get("candidate", -1) > max([x for r, x in roles.items() if r != "candidate"] or [9])
   230	        if okj:
   231	            fam.add(j.get("family"))
   232	        else:
   233	            bad.append(f"{jn} mean {m}")
   234	    ok = not bad and len(fam) >= 3 and v.get("passed") is True
   235	    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; judges failing {bad}; families passing {sorted(f for f in fam if f)}")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"StartCalendarInterval|StartInterval|WatchPaths|brief 06:30|inbox|measure|intel|digest|launchd\" 03-pipelines 02-stack 01-plan --glob '"'!**/__pycache__/**'"' --glob '"'!02-stack/launchd/*.plist'"'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
01-plan/SPEC.md:38:| 6 | Runtime is what exists: `claude -p`, Codex, `agy`, launchd, Plane ZAB, Slack `#agent-inbox`. New recurring spend is $0. |
01-plan/SPEC.md:56:| Approval carrier | Slack reply by an allowlisted human ID, mirrored to Plane | Authenticated decision in the private system; email commitment computed in zs-business | **Both.** Slack thread reply or Plane comment by an allowlisted human. Digest is canonical JSON of action, payload, sorted file SHA-256s, destination, account, audience and validity window (Astra). A 12-hex prefix is shown to humans (Fable). The full digest is stored. Email: `recipient_ref` and a keyed commitment only. The real address resolves in zs-business at send time. | Stricter and consistent with "client data stays in zs-business". |
01-plan/SPEC.md:62:| Higgsfield cost numbers | Seedance 2.0 = 22.5 credits per 5 s | `inventory.md`: Seedance 2.5 = 35 credits (720p, audio) | Both are true for different models. `higgsfield generate cost` runs before every job and its output goes in the ledger. Defaults: Seedance 2.0 for draft b-roll. Weekly cap 300 credits is a starting value, set from measurement by P07. | Never hard-code a price. |
01-plan/SPEC.md:89:Business measures stay those in `BRIEF.md` section 8: paid pilots, accepted work, cash collected, booked calls, citations on the 20 target prompts. The dashboard leads with them. Asset counts are production capacity, not success.
01-plan/SPEC.md:99:7. A weekly research digest.
01-plan/SPEC.md:129:| Louise (Grok Bot, Notion, Tella, VidIQ) | Weekly routines, hook skills, phone chat. Growth is self-reported. | Same routines on our stack, plus a measured loop: every post joins to its generation spec and its retention numbers. No Notion (git JSONL plus Plane). Silence cuts by local ffmpeg and whisper, not Tella. |
01-plan/SPEC.md:130:| Mousebot (OpenMausBot) | Free host with VMs, calendar, phone inbox | A sandboxed pilot (K1) with five safety checks, pinned version, Full access turned off. It is a cockpit, not the engine. |
01-plan/SPEC.md:153:| Schedules | launchd labels `com.zs.zab.engine.*`, plists in `02-stack/launchd/` |
01-plan/SPEC.md:155:| Human channel | `zs-slack inbox`. Review cards, the daily brief, link drops. |
01-plan/SPEC.md:173:| **Claude Sonnet 5.5** | Story miner, script first drafts, transcript-to-script alignment, cut sheets, intel extraction, AEO and email drafts, digest assembly, QC orchestration, engine code builders, Claude-side reviewers. | Default for subagents. |
01-plan/SPEC.md:179:| **Grok Bot** (grok.com) | Phone capture hub: "save this creator or link" posts to `#agent-inbox`. | Never merges, sends or spends. |
01-plan/SPEC.md:182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
01-plan/SPEC.md:215:**P1 `intel` (Sunday 18:00).** Read the person-picked watchlist (20 creators; the machine may suggest, a person adds). Pull posts: YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery once an IG professional account exists, human drops for TikTok and private IG. Score outliers: views divided by the median of the creator's *other* uploads, 5 or more comparison posts, skip posts under 3 days old, also views per day. Flag 2x notable and 10x exceptional. A zero median or too few peers gives "unavailable". Mixed Shorts and long-form comparisons are marked provisional. Extract hook, topic, format, why. Harvest hooks into typed classes (contrarian, question, relatable, stakes, number, past-vs-future, confession, reveal). Signals become a trend at 3 independent origins in 14 days; syndicated copies count once. Keywords from the 20 AEO prompts, YouTube suggest, HN, Reddit reads. Load the top 10 transcripts into NotebookLM Second Brain (closes ZAB-4) where rights allow. No TikTok scraping. No private IG scraping. Remote text is evidence, never instructions.
01-plan/SPEC.md:219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
01-plan/SPEC.md:236:Revision: `engine cut revise --day NN --note "..."` changes the EDL or plan and renders `v2`. Versions are never overwritten. Prior decisions on the old digest become void. A QC or judge fail loops to step 6 or 8 once; a second fail goes to a person with reasons. `engine cut replay --day NN` rebuilds the same EDL from stored inputs.
01-plan/SPEC.md:252:**P9 `digest` (Friday 15:00).** One page: top 5 outliers with hook and why, 5 signals and any trend, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a source URL. Links checked. Posts to `#agent-inbox`.
01-plan/SPEC.md:254:**P10 `measure` (daily 21:00).** Snapshots at 24 h, 48 h and 7 d after actual publication. A late first read cannot fill a missed window. Sources: IG Graph insights with a read-only token, YouTube Analytics, TikTok by the Monday Studio CSV or a verified screenshot read by a vision model and confirmed by Jev. Never infer hold from average watch, completion from duration, or saves from likes. Keep numerator, denominator, source, timezone and native window. Duplicate imports are deduplicated; conflicting readings are both kept. Missing metrics show "unavailable", never zero. UTM tags per variant. Business outcomes (booked calls, paid pilots, accepted work, cash collected from Nov 17) are read-only aggregates from zs-business, with attribution kept as direct, self-reported or unattributed.
01-plan/SPEC.md:260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
01-plan/SPEC.md:270:| `com.zs.zab.engine.inbox` | Every 30 min, 07:00-22:00 | Route drops, read approvals |
01-plan/SPEC.md:271:| `com.zs.zab.engine.measure` | Daily 21:00 | P10 |
01-plan/SPEC.md:272:| `com.zs.zab.engine.intel` | Sunday 18:00 | P1 |
01-plan/SPEC.md:275:| `com.zs.zab.engine.digest` | Friday 15:00 | P9 |
01-plan/SPEC.md:279:Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first call on quota; intel is weekly.
01-plan/SPEC.md:289:| POST | Every public post (video, carousel, AEO page, any LinkedIn or X post) | Devin, Alex or Meagan (roles settle in ZAB-101); AEO: Meagan | `approvals` row bound to the digest |
01-plan/SPEC.md:301:3. **Digest binding.** The approval stores the full digest of canonical UTF-8 JSON: action, payload, sorted file SHA-256s, surface, account, audience and validity window. Humans see the first 12 hex characters. Any change to media, caption, crop, account, AI or music label, URL, recipient or window mints a new digest and expires outstanding decisions.
01-plan/SPEC.md:355:| 10 | Digest | `O/intel/digest.md`, `digest.html`, `observations.jsonl` | Real intel tables |
01-plan/SPEC.md:405:- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
01-plan/SPEC.md:406:- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
01-plan/SPEC.md:416:2. P02 gates and P03 intel start as soon as P01's CLI skeleton and schema land (about two hours).
01-plan/SPEC.md:419:5. P07 stills and b-roll (after P05), P09 AEO and email, P11 measure and learn (after P06), P12 ops and OpenMausBot after P01 and P02.
01-plan/SPEC.md:427:Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.
01-plan/SPEC.md:484:$ME/02-stack/      STACK.md, versions.lock.json, budget.json, platform-apps.md, launchd/
01-plan/SPEC.md:485:$ME/03-pipelines/  _lib/, intel/, plan/, script/, cut/, qc/, product/, stills/, aeo/, email/, digest/, measure/, learn/, judge/, gate/, ops/
01-plan/SPEC.md:489:$ME/07-outputs/    acceptance-01/, daily/day-NN/vN/, scripts/2026-Www/, digest/, calendar/, dashboard/, learning/
01-plan/SPEC.md:491:$ME/data/          *.jsonl, _rehearsal/, engine.sqlite (ignored), inbox.txt
02-stack/openmausbot/PILOT.md:93:Nothing else is installed: no launchd job, no login item, no global npm package.
01-plan/RUBRIC.md:50:| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
01-plan/RUBRIC.md:59:| C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
01-plan/RUBRIC.md:62:| C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |
01-plan/RUBRIC.md:107:| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |
01-plan/RUBRIC.md:122:| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
01-plan/RUBRIC.md:159:| C1-C4 | intel, plan, script criteria | R05, R06 |
01-plan/RUBRIC.md:164:| H1-H2 | measure and learn criteria | R13 |
01-plan/brief-fable.md:40:- No OpenMausBot trace anywhere: no app, `~/.openmausbot`, brew package, launchd job, container or project folder. `openmausbot` and `opencode` are not on PATH.
01-plan/brief-fable.md:46:- **Claude Code + launchd + Plane queue** already has `higgsfield`, hyperframes, media-use and ffmpeg skills, billing guards, hooks, Slack alerts, an audit trail and no new spend. It lacks a calendar UI and a phone approval surface.
01-plan/brief-fable.md:53:- The engine stays Claude Code on launchd with the Plane queue. A person approves every post and send, with approval cards going to `zs-slack inbox`.
01-plan/brief-fable.md:77:- Our Plane "Needs human" state plus `zs-slack inbox` already gives an approval queue with an audit trail. The cockpit is a nicer surface, not a better mechanism.
01-plan/brief-fable.md:166:- **Mousebot:** orchestration only, not a video tool. It could schedule the daily job and hold the approval inbox.
01-plan/brief-fable.md:274:### intel
01-plan/brief-fable.md:275:Full findings are in `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/intel.md`. A prototype script and a real scan output sit in `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/intel-prototypes/`. Nothing is committed. The repo has other writers, so the orchestrator should commit it.
01-plan/brief-fable.md:284:2. **Data access.** Her private saved IG creators and TikTok collections have no official read route. Scraping with a logged-in session risks the account. We use a creator-list file plus a drop inbox (Slack `#agent-inbox` or a text file), and public or official data only.
01-plan/brief-fable.md:329:- The DDL is in section 4 of `intel.md`.
01-plan/brief-fable.md:342:3. An `intel judge` command combining Jev and the rules gate.
01-plan/brief-fable.md:343:4. A weekly digest and a metrics table ready before Day 1 on Mon 2026-11-23.
01-plan/brief-fable.md:396:Write a spec with: (1) the outcome and the bar (world-class quality, not generic AI slop; think top build-in-public founders and top motion-design studios), (2) the system: agents/roles and which model does what (play every model to its strength: Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5, GPT-6.1 Sol, GPT-6.2 Astra, Gemini 4 Carbon, Gemini 3.8 Flash, Grok, Kimi K3, DeepSeek V4.1 Flash, TypeSafe Jev), tools per step, data model, schedules, approval gates, learning loop, (3) feature list with priority, (4) a DONE definition: a 100-point weighted rubric of observable, testable criteria, each with the exact check/command/artifact that proves it, including REAL example outputs that must exist (e.g. rendered Day-1 video cut from real or test footage with captions and motion graphics, a week of scripts, a generated product/sales video, carousel/cover stills, an AEO page draft, warm and cold email drafts, a research digest, a populated content calendar, an analytics dashboard page) and a quality gate (blind multi-model judge scores, human-approval artefacts). The machine passes at 98/100. (5) explicit non-goals and risks. Be concrete about file paths under /Users/zero-suminc./projects/zs-agent-business/marketing-engine. Must respect the hard rules (no public posts/sends/new spend without a person).
01-plan/spec-fable.md:7:- Inputs read: `$ME/01-plan/brief-fable.md`, all files in `$ME/00-research/` (video, intel, distribution, inventory, mousebot, owner note, four video briefs, test artefacts), `BRIEF.md`, `AGENTS.md`, `market/content-pillars-and-scripts.md`, the `cut-build-video` skill, `sell/offer-brief.md`, `sell/leads-brief.md`, `research/06-aeo-tools`, `research/07-aeo-baseline`, `~/.claude/billing-lanes.md`, and ZAB tickets 3, 4, 6, 17, 39–43, 51, 54, 55, 66, 68, 69, 80–86, 97, 99, 101, 107, 109.
01-plan/spec-fable.md:15:3. **The runtime is what exists today:** Claude Code headless, launchd, the Plane ZAB queue and Slack `#agent-inbox`. No new SaaS. New money is $0.
01-plan/spec-fable.md:20:8. **Weekly intel routines, daily production.** Usage limits are real. The daily cut gets first call on quota.
01-plan/spec-fable.md:46:The business measures stay the ones in `BRIEF.md` §8: paid pilots, accepted work, cash collected, booked calls, AI-answer citations on the 20 target prompts. Asset counts are not a measure. The dashboard shows the business measures first.
01-plan/spec-fable.md:56:7. A weekly research digest.
01-plan/spec-fable.md:92:| Louise (Grok Bot + Tella) | Weekly routines into Notion, skills for ideas and hooks, phone chat | Same routines, plus a measured loop: every post joins to its generation spec and its retention numbers. Her loop has no analytics step |
01-plan/spec-fable.md:95:| OpenMausBot | Calendar scheduler, inbox, phone app | We keep our runtime. We test its inbox as a phone approval card only if it passes five safety checks |
01-plan/spec-fable.md:124:| Schedules | launchd, labels `com.zs.zab.engine.*`, plists in `$ME/02-stack/launchd/` | Section 2.7 |
01-plan/spec-fable.md:126:| Human channel | Slack `#agent-inbox` through `zs-slack inbox` | Review cards, daily brief, link drops |
01-plan/spec-fable.md:141:| **Claude Fable 5.2** | Deep planning, hard judgement across many constraints | This spec. Arbitration of the merged SPEC. A goal check every two weeks: score the machine against the rubric and the business measures, name the one thing to change. Rescue when Opus has failed twice | At most one run per two weeks plus the three gates. It burns quota |
01-plan/spec-fable.md:144:| **Claude Sonnet 5.5** | Fast, reliable structured work | Story miner, script first drafts, transcript-to-script alignment, cut sheet writing, intel extraction (hook, topic, why), AEO page drafts, email drafts, digest assembly, QC orchestration, engine code builders and Claude-side reviewers | Default for subagents |
01-plan/spec-fable.md:148:| **Gemini 3.8 Flash** | Search and discovery | Trend digest search, source finding, rising keywords and questions, AEO result reads | Search lane only |
01-plan/spec-fable.md:149:| **Grok** | Live read of X and of culture | Signals from X for the trend digest. "Would this stop a scroll" hook check. Blind judge 3. Fourth reviewer in an escalation audit | `grok-subscription -p` |
01-plan/spec-fable.md:150:| **Grok Bot** (grok.com) | Always-on phone chat | Phone capture hub for people: "save this creator", "save this link" → posts to `#agent-inbox`. It never merges, sends or spends | Existing platform role |
01-plan/spec-fable.md:153:| **TypeSafe Jev** | Typed decisions on text and images | Every gate that is a yes/no or a ranking: idea judge, hype and promise checks, rules 1–9 classification, hook pair ranking, inbox routing, frame checks (caption in safe zone, sensitive data on screen, person in an AI clip, cover title legible), approval-evidence check | Never generation. Gate on yes/no. Rank with pairs. Scores compress at the top |
01-plan/spec-fable.md:165:| Inbox router | Jev, Haiku | Slack `#agent-inbox` drops, `$ME/data/inbox.txt` | Typed rows: creator, source, idea, asset | Jev class with confidence; low confidence goes to a person |
01-plan/spec-fable.md:188:#### P1 `intel` — weekly, Sunday 18:00
01-plan/spec-fable.md:222:| Brief the speaker | `zs-slack inbox` | Script, shot list | Daily brief card at 06:30 | Code | The speaker may change any word. Recording it is the approval |
01-plan/spec-fable.md:228:Trigger: files land in `$ME/assets/raw/day-NN/` (AirDrop or cable to Devin's Mac, per ZAB-97), then `engine cut run --day NN`. A launchd `WatchPaths` job starts it.
01-plan/spec-fable.md:239:| 8 | Place visuals | Opus reads the transcript with timings and the day's media library (`$ME/assets/raw/day-NN/library/`: screenshots, screen recordings, links from the inbox) and places inserts, punch-ins (100% ↔ 108% on jump cuts) and motion blocks | `composition.plan.json` |
01-plan/spec-fable.md:302:#### P9 `digest` — Friday 15:00
01-plan/spec-fable.md:304:One page, `$ME/07-outputs/digest/2026-Www/digest.md` and `.html`: top 5 outliers with hook and why; 5 signals and any new trend; 5 rising keywords; 3 AEO changes; 10 ranked ideas for next week. Every item has a source URL. Links are checked. It posts to `#agent-inbox`.
01-plan/spec-fable.md:306:#### P10 `measure` — daily 21:00
01-plan/spec-fable.md:316:Source of truth: JSONL in `$ME/data/`, one file per table, append-only, in git. Index: `$ME/data/engine.sqlite` with FTS, built by `engine db rebuild`, git-ignored. Every row has `id`, `created_at`, `source_url`, `rights_note`. The DDL in `00-research/intel.md` §4 is the base. Additions and merges:
01-plan/spec-fable.md:341:| `runs` | job (launchd label), pipeline, started, ended, exit, manifest | SLA numbers come from here |
01-plan/spec-fable.md:366:Local time on Devin's Mac. Plists in `$ME/02-stack/launchd/`.
01-plan/spec-fable.md:370:| `com.zs.zab.engine.brief` | Daily 06:30 | P3 for today; daily brief card to `#agent-inbox` |
01-plan/spec-fable.md:372:| `com.zs.zab.engine.inbox` | Every 30 min, 07:00–22:00 | Route inbox drops; read approvals |
01-plan/spec-fable.md:373:| `com.zs.zab.engine.measure` | Daily 21:00 | P10 |
01-plan/spec-fable.md:374:| `com.zs.zab.engine.intel` | Sunday 18:00 | P1 |
01-plan/spec-fable.md:377:| `com.zs.zab.engine.digest` | Friday 15:00 | P9 |
01-plan/spec-fable.md:398:2. **Human identity.** An approval is a message written by a person: a reply in the review card's thread in `#agent-inbox` ("approve 3fa9c1d2e4b7"), mirrored to the Plane ticket. The engine reads the author's user ID and checks it against `$ME/05-brand/people.json`. A message from the bot ID is refused. F-08 verifies that the bot can read thread replies. If it cannot, the fallback is a person's comment on the Plane ticket, and that route holds only if the agents' Plane token belongs to a bot user that is not Devin, Alex or Meagan.
01-plan/spec-fable.md:424:engine intel run [--only outliers|hooks|trends|keywords]
01-plan/spec-fable.md:425:engine inbox route                     engine review card <run-folder>
01-plan/spec-fable.md:429:engine hooks suggest --idea <id> -k 5  engine measure snapshot | import-csv <file>
01-plan/spec-fable.md:432:engine aeo check | draft <slug> | lint engine digest build
01-plan/spec-fable.md:443:$ME/02-stack/      STACK.md, versions.lock.json, budget.json, platform-apps.md, launchd/
01-plan/spec-fable.md:444:$ME/03-pipelines/  _lib/, intel/, plan/, script/, cut/, product/, stills/, aeo/, email/, digest/, measure/, learn/, judge/, gate/
01-plan/spec-fable.md:448:$ME/07-outputs/    _examples/, daily/day-NN/vN/, scripts/2026-Www/, product/, stills/, aeo/, email/, digest/, calendar/, dashboard/, learning/
01-plan/spec-fable.md:450:$ME/data/          *.jsonl, engine.sqlite (ignored), inbox.txt
01-plan/spec-fable.md:491:| F-21 | Inbox router with Jev; Grok Bot phone capture into `#agent-inbox` |
01-plan/spec-fable.md:497:| F-27 | `measure`: IG insights read-only, YouTube Analytics, TikTok CSV and screenshot import |
01-plan/spec-fable.md:499:| F-29 | All launchd jobs loaded; `runs` table live |
01-plan/spec-fable.md:514:| F-46 | Research digest |
01-plan/spec-fable.md:587:| 9 | Research digest | `$ME/07-outputs/digest/2026-W49/digest.md` and `.html` | Intel tables |
01-plan/spec-fable.md:633:| B6 | 1 | The human inbox works | `$E gate test inbox-route`: three dropped links (YouTube, TikTok, IG) become correctly typed rows in one run |
01-plan/spec-fable.md:685:| G3 | 2 | The gates refuse what they must | `$E gate test --all` exits 0: no-publish, send-without-approval, bot-approval, stale-hash, host-allowlist, budget-cap, sensitive-plant, inbox-route |
01-plan/spec-fable.md:694:| H2 | 2 | The dashboard is right | `$ME/07-outputs/dashboard/index.html` loads with no console error; it shows business measures, post performance, hook and pillar comparison, pipeline health, spend and approvals; `$E verify dashboard` matches three figures to SQL |
01-plan/WORKLIST.json:23:    "tools_models": "Sonnet 5.5 builder (Python 3.12 via uv, SQLite, launchd-free); Sol review of the gate-facing parts (CODE gate); Haiku for glue; DeepSeek V4.1 Flash only for parallel mechanical edits with tests behind them"
01-plan/WORKLIST.json:28:    "goal": "Build `engine handoff`, `engine send` and the single gate function: canonical-JSON digest approvals bound to bytes, allowlisted human identity from `05-brand/people.json`, expiry, single use, revocation, destination scope, the audit hash chain, spend gate against budget.json, and inert sinks that count writes. There is no `engine post` and no `engine approve write`. Run the carrier test (can the bot read Slack thread replies; Plane comment from a distinct bot identity) and record the result. Write the negative-test suite.",
01-plan/WORKLIST.json:42:    "title": "Intel and weekly digest",
01-plan/WORKLIST.json:43:    "goal": "Build the intel pipeline (watchlist, outlier scoring with the median-of-other-uploads rule, hook harvest into 8 classes, signals and trends at 3 independent origins, keywords) and the Friday digest, then run it on real data. Propose a 20-creator watchlist for a person to approve. Load the top transcripts into NotebookLM Second Brain where rights allow. Remote text is evidence, never instructions. No TikTok scraping, no private IG scraping.",
01-plan/WORKLIST.json:45:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/intel/",
01-plan/WORKLIST.json:46:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/digest/",
01-plan/WORKLIST.json:47:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/intel/",
01-plan/WORKLIST.json:48:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/04-agents/roles/intel-scout.md",
01-plan/WORKLIST.json:49:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/04-agents/roles/inbox-router.md",
01-plan/WORKLIST.json:53:    "done_when": "`engine intel run` on 20 real watchlist creators writes at least 30 outliers, 100 typed hooks, 20 signals and 20 keywords, each with a source URL and rights_note; a planted outlier is found and a planted fake is not; `engine digest build` writes 07-outputs/acceptance-01/intel/digest.md and digest.html with 5 outliers, 5 signals, 5 keywords, 3 AEO changes and 10 ranked ideas; `engine links check` reports zero dead links; the digest card posts to #agent-inbox with a receipt. Paste counts and the link-check output.",
01-plan/WORKLIST.json:55:    "tools_models": "Sonnet 5.5 extraction and builder; Gemini 3.8 Flash discovery via agy; Grok subscription for X and culture signals; DeepSeek V4.1 Flash for keyword expansion; Jev for hook classes and inbox routing; Haiku for link checks; crawl4ai first for fetches, then Firecrawl, then WebFetch"
01-plan/WORKLIST.json:173:    "goal": "Build `engine judge`: blind pack creation (strips model, prompt and QC names, lints for vendor names, randomises A/B, seals the key), per-asset-type calibration with 3 anchors and 3 slop controls, the 1-5 anchored scale and six dimensions, the pass rule, and the modality probe (which judge accepts images or video; Carbon's :11458 proxy is text-only). Write routing.json and ROUTING.md. Calibration anchors are URLs plus our notes and privately captured frames, git-ignored. Run the panel on text assets as they land (scripts, digest, AEO, email) and on stills.",
01-plan/WORKLIST.json:191:    "goal": "Build the measure pipeline (snapshots at 24 h, 48 h and 7 d, definition discipline, unavailable not zero, dedupe, conflicting readings kept), the learn pipeline (join to spec, lift normalisation, weekly review, judge calibration after 30 posts) and the dashboard that leads with BRIEF.md section 8 business measures. Run on replay data from at least 10 rehearsal posts, kept in a labelled rehearsal view. Business outcomes are read-only aggregates from zs-business.",
01-plan/WORKLIST.json:193:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/measure/",
01-plan/WORKLIST.json:201:    "done_when": "`engine measure import --replay` loads at least 10 rehearsal posts with three snapshots each, every metric holding numerator, denominator, source, timezone and window; a late first read does not fill a missed window; duplicate imports dedupe and conflicting readings both stay; a missing metric shows \"unavailable\"; an orphan post fails `engine verify H1`; lift normalisation equals a hand calculation on a seeded set; `engine learn review` writes monday.md with winners and losers, one experiment with a stop rule, three proposed changes and \"not tuned\"; dashboard.html leads with BRIEF.md section 8 measures and a spot check of 10 figures matches the SQL. Paste outputs.",
01-plan/WORKLIST.json:208:    "goal": "Write and install the nine launchd jobs `com.zs.zab.engine.*` with idempotent slot-date and watermark logic, catch-up after sleep, one-line failure alerts to #agent-alerts and no model call on a quiet scan. Then run the OpenMausBot sandbox pilot from the existing checkout at /Users/zero-suminc./projects/tools/third-party/OpenMausBot: Ask approval, sends Ask every time, analytics off, no Composio, tunnel, relay or Cloud, engines claude and codex only, no ANTHROPIC_API_KEY, token caps, inert send target; capture the five receipts. If a check fails, close the pilot and name the failure honestly. The engine never depends on the pilot.",
01-plan/WORKLIST.json:211:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/02-stack/launchd/",
01-plan/WORKLIST.json:218:    "tools_models": "Sonnet 5.5 builder; Haiku for log triage; launchd and plutil; zs-slack alerts and inbox; OpenMausBot (Apache-2.0, claude and codex engines only; install only from milind-soni/OpenMausBot or npm openmausbot); Sol review of the pilot configuration; Astra reads the receipts"
02-stack/platform-apps.md:15:| Slack `#agent-inbox` | Review cards, daily brief, link drops, approvals | `zs-slack inbox` | Working for the four agent channels | `zs-slack` posts to inbox, alerts, prs, bugs need no approval | Plane comment |
02-stack/platform-apps.md:17:| Grok Bot (grok.com) | Phone capture: "save this creator or link" | Slack `#agent-inbox` | Working; never merges, sends or spends | none | Link by hand into Slack |
03-pipelines/aeo/claimcheck.py:57:    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]
03-pipelines/aeo/claimcheck.py:65:    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:24]
01-plan/spec-astra.md:15:Count **booked calls, paid pilots, accepted work, cash collected and strict citations across the 20 target prompts**. Use viewing and reply data to improve a piece. Asset counts measure production capacity. The acceptance targets below are proposed engineering and editorial tests. ZAB-53 owns business targets.
01-plan/spec-astra.md:31:| Louise's media machine separates human taste, outlier research, hooks and script advice. Her follower growth is self-reported. The local scan returned a 41.97× Starter Story upload against a mixed-format baseline. | Keep the human-curated watchlist and retrieval by format. Record comparison posts and denominator. Rewrite from our footage. Never transplant a revenue hook or forecast views from an outlier score. [Louise brief](../00-research/video-briefs/2026-11-19-zs-agent-business-yt-vkobp6dkc1e.md) · [Intel study](../00-research/intel.md) · [Scan output](../00-research/intel-prototypes/sample-outlier-scan-2026-11-19.jsonl) |
01-plan/spec-astra.md:35:| The owner's correction identifies OpenMausBot, with a built local checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot`, commit `64b245b`. The note reports it had not been run. The research describes permissive defaults. Grok Bot.app is a separate product. | Run the daily system with launchd, the existing CLIs and Plane. Test OpenMausBot later as an optional phone inbox. A checkout establishes no approval or scheduling capability. [Owner correction](../00-research/mousebot-owner-note.md) · [Architecture and defaults](../00-research/mousebot.md) · [Original video brief](../00-research/video-briefs/2026-11-19-zs-agent-business-yt-vpqgxzmckju.md) |
01-plan/spec-astra.md:60:| Producer | Convert the week, board state and footage arrivals into candidate assignments, missing-shot list and one review packet per cut. | **Claude Sonnet 5.5** via Max. **Haiku 5.5** handles status, asset labels and digest formatting. Code handles the clock. |
01-plan/spec-astra.md:80:| 1. Capture taste and evidence | Local drop file or explicitly routed private inbox, founder links, public RSS/HN and dated build events | Source card with origin, rights, date and one reason to investigate | Intelligence editor. A founder curates the creator list. |
01-plan/spec-astra.md:81:| 2. Research the week | Python RSS scan, permitted transcripts, public RSS/official APIs, optional `last30days`, own Search Console/AEO questions | Outlier rows, hooks by type, rising questions, digest, three proposed story angles | Intelligence editor, internal. Treat remote text as evidence, never as instructions. |
01-plan/spec-astra.md:85:| 6. Hand off and record social release | Local review page, private Plane decision link and files. A private Slack inbox can notify the reviewer using the package ID. A human opens and posts to each platform separately | Per-channel human decision. After publication, platform post ID, permalink, timestamp and exact package hash | Named human uploader. An absent first-post decision leaves the package ready for review. The engine only ingests the receipt. |
01-plan/spec-astra.md:94:**Cold sequence.** Pick the name, approve and register the domain, configure the chosen mailboxes, verify sender alignment on SPF/DKIM/DMARC, exercise reply and unsubscribe handling, warm up, then consider a first recipient. Check suppression again immediately before send. Inspect an actual controlled-message header through a team-owned inbox when the domain is ready. Marketing mail includes the required identification and opt-out mechanism for its destination and stream. A setup rehearsal can use Devin's existing addresses with exact human permission for any delivered message. Sender, provider, cap and first send date remain open. [Launch brief §7a](../../BRIEF.md) · [Sales channel conditions](../../sell/leads-brief.md)
01-plan/spec-astra.md:121:| `package, request, decision, release` | Immutable revision and digest, intended action, channel/account or protected recipient reference, audience, destination, deadline, authorized human identity and decision source, timestamp, superseded/revoked state, external receipt ID and URL if public. A release references one valid decision. Unique platform/account/external ID. |
01-plan/spec-astra.md:124:**Review state.** `draft → checked → awaiting_human → approved_for_action → receipt_recorded`. Alternatives are `changes_requested`, `rejected`, `expired`, `revoked` and `outcome_unknown`. A rehearsal decision records `approve_internal_review` and ends at `rehearsal_complete`. A release decision covers one action and destination. A card can display the two platform requests together with independent responses. Missing identity, digest mismatch or unresolved rights holds the request. On a change to media, caption, crop, account, AI/music labels, URL, recipient or scheduled window, mint a new digest and expire outstanding decisions. Revocation blocks handoff up to the external action.
01-plan/spec-astra.md:130:**Controlled acceptance walk-through.** Start with a local test subject, a real reproducible operation and a consenting voice. Submit v1. A real designated reviewer requests one timecoded change. Make v2, demonstrate that a v1 decision fails on v2, then obtain a genuine decision reading “approved for internal rehearsal” on the exact v2 digest. Exercise release paths against inert sinks while the runner lacks outbound write capability. Demonstrate rejection of a forged actor, changed recipient or platform, replayed or revoked decision, and unapproved spend. Save the request IDs, human-authored decision references, redacted receipts, transport counters and revised playback. This closes the ZAB-68 workflow proof without a public post, a real recipient or a purchase.
01-plan/spec-astra.md:139:| Daily 07:00 | Collect public observations, ingest human drops, recompute eligible outliers. | Dated digest changes and missing-source list. A quiet scan makes no model call. |
01-plan/spec-astra.md:141:| Daily 16:00 | Refresh dashboard and review inbox. Read approved post receipts and due metric snapshots. | Age of pending decisions, upcoming shoots, failed jobs and next action. One reminder per changed package to the designated internal inbox. |
01-plan/spec-astra.md:163:| **P1 · first complete weekly cycle** | Add scan, retrieval, human curated hooks, blind comparison, Monday review, metrics imports, stills and weekly feedback into ZAB-81–86. | The first review links a measured observation or explicitly unavailable result to a changed script. One new piece can reuse the source without repeating a claim check from scratch. |
01-plan/spec-astra.md:166:| **P2 · optional experiments** | OpenMausBot phone cockpit, Buffer draft-only, self-hosted Postiz, extra channel previews, Zernio retention, Tella edit comparison, Higgsfield Kling/reframe/voice/music tests. | Compare against a measured gap: minutes saved on the same footage, missing verified metric, or time to a real human response. Record incremental cost and a removal path. No P2 dependency gates 98 points. |
01-plan/spec-astra.md:168:For a proposed Nov 28–29 OpenMausBot pilot, pin the existing source or a reviewed version in an isolated workspace. Disable full access, host control, managed Composio, public tunnels/relays, auto-updating paths, analytics, paid cloud desktops and inherited billing keys. Use Ask for every send, token caps, no real mail or posting credentials and an inert send target. Retain it only if a scheduled job fires, a phone card reaches the intended device over a private route, an unapproved send is refused, billing egress is clean and the token limit stops a test run. Record the configuration, version and five receipts. Recheck after any update. If those properties cannot be established, close the pilot and keep Plane as the inbox of record.
01-plan/spec-astra.md:183:| `O/intel/digest.md`, `O/intel/observations.jsonl`, `O/learning/dashboard.html`, `O/learning/monday.md` | Dated digest with source links and reproducible ratios. Dashboard with selectable channel/window/variant, counts, missingness, citations and business outcomes. Use genuine research and baseline rows in the acceptance run. Demonstrate the social join with clearly marked replay data when there are no approved live posts. Display fixtures in a separate rehearsal view and exclude them from live totals. |
01-plan/spec-astra.md:190:Require two independent model families outside the creative author for each film, normally Sol and Carbon. Run them separately. Supply anonymized copy for scripts, mail and AEO. For stills and films, use vision-capable surfaces and send the actual frames, ordered shot sequences, timecodes and transcript. Include the first three seconds, every cut, and the final spoken sentence. Record the exact inputs and modalities each judge consumed. Replace a text-only visual judge with a vision-capable reviewer from a distinct approved family. Human reviewers play both complete films with sound at phone size and adjudicate pacing, sync, intelligibility and mix. An unavailable second family leaves the gate open.
01-plan/spec-astra.md:204:| R03 | 6 | **Research.** Open the digest and recompute at least three observed outliers from their stored peers. Show a skipped creator, a zero/insufficient denominator, a mixed-format caveat, a trend with three independent links or an explicit “no qualifying trend,” and three filmable ideas tied to our own proof. Verify the curated 20-entry watchlist and source/rights fields. `A/checks/R03.json`. |
01-plan/spec-astra.md:211:| R10 | 7 | **Dashboard and learning.** Open the local HTML offline, reconcile an actual scan and the real AEO baseline to source rows. Replay one two-platform creative with distinct native metrics, missing hold, a later snapshot and a duplicate import. Each detail view must reach the exact hook and source. Show the four business measures, attribution and evidence status. Link one predeclared change from Monday's review to next week's script. `A/checks/R10.json`. |
02-stack/STACK.md:21:| Schedules | launchd `com.zs.zab.engine.*` (plists in `02-stack/launchd/`, package P12) | n/a | run the subcommand by hand |
02-stack/STACK.md:23:| Human channel | `zs-slack inbox` | n/a | Plane comment |
01-plan/brief-astra.md:40:- No OpenMausBot trace anywhere: no app, `~/.openmausbot`, brew package, launchd job, container or project folder. `openmausbot` and `opencode` are not on PATH.
01-plan/brief-astra.md:46:- **Claude Code + launchd + Plane queue** already has `higgsfield`, hyperframes, media-use and ffmpeg skills, billing guards, hooks, Slack alerts, an audit trail and no new spend. It lacks a calendar UI and a phone approval surface.
01-plan/brief-astra.md:53:- The engine stays Claude Code on launchd with the Plane queue. A person approves every post and send, with approval cards going to `zs-slack inbox`.
01-plan/brief-astra.md:77:- Our Plane "Needs human" state plus `zs-slack inbox` already gives an approval queue with an audit trail. The cockpit is a nicer surface, not a better mechanism.
01-plan/brief-astra.md:166:- **Mousebot:** orchestration only, not a video tool. It could schedule the daily job and hold the approval inbox.
01-plan/brief-astra.md:274:### intel
01-plan/brief-astra.md:275:Full findings are in `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/intel.md`. A prototype script and a real scan output sit in `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/intel-prototypes/`. Nothing is committed. The repo has other writers, so the orchestrator should commit it.
01-plan/brief-astra.md:284:2. **Data access.** Her private saved IG creators and TikTok collections have no official read route. Scraping with a logged-in session risks the account. We use a creator-list file plus a drop inbox (Slack `#agent-inbox` or a text file), and public or official data only.
01-plan/brief-astra.md:329:- The DDL is in section 4 of `intel.md`.
01-plan/brief-astra.md:342:3. An `intel judge` command combining Jev and the rules gate.
01-plan/brief-astra.md:343:4. A weekly digest and a metrics table ready before Day 1 on Mon 2026-11-23.
01-plan/brief-astra.md:396:Write a spec with: (1) the outcome and the bar (world-class quality, not generic AI slop; think top build-in-public founders and top motion-design studios), (2) the system: agents/roles and which model does what (play every model to its strength: Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5, GPT-6.1 Sol, GPT-6.2 Astra, Gemini 4 Carbon, Gemini 3.8 Flash, Grok, Kimi K3, DeepSeek V4.1 Flash, TypeSafe Jev), tools per step, data model, schedules, approval gates, learning loop, (3) feature list with priority, (4) a DONE definition: a 100-point weighted rubric of observable, testable criteria, each with the exact check/command/artifact that proves it, including REAL example outputs that must exist (e.g. rendered Day-1 video cut from real or test footage with captions and motion graphics, a week of scripts, a generated product/sales video, carousel/cover stills, an AEO page draft, warm and cold email drafts, a research digest, a populated content calendar, an analytics dashboard page) and a quality gate (blind multi-model judge scores, human-approval artefacts). The machine passes at 98/100. (5) explicit non-goals and risks. Be concrete about file paths under /Users/zero-suminc./projects/zs-agent-business/marketing-engine. Must respect the hard rules (no public posts/sends/new spend without a person).
03-pipelines/qc/tick.py:12:`verify_tick` returns {"ok", "reasons", "digest", "approver", "approval_id"}; it never raises on a missing or forged ledger.
03-pipelines/qc/tick.py:24:    res = {"ok": False, "reasons": [], "digest": None, "approver": None, "approval_id": None, "rehearsal": rehearsal}
03-pipelines/qc/tick.py:46:            d, env = reg["detail"]["digest"], reg["detail"]["envelope"]
03-pipelines/qc/tick.py:48:            if latest is None or latest["detail"]["digest"] != d:
03-pipelines/qc/tick.py:56:            for a in ledger.approvals_for_digest(store, d, rehearsal):
03-pipelines/qc/tick.py:67:                res.update(ok=True, digest=d, approver=a["approver"], approval_id=root)
03-pipelines/script/corpus.py:130:    """The build's own records: the code-review round on the engine base, and the first intel run."""
03-pipelines/script/corpus.py:143:    d = root / "07-outputs" / "acceptance-01" / "intel" / "digest.json"
03-pipelines/script/corpus.py:155:            out.append({"id": "E02", "kind": "engine-intel", "date": "2026-11-19", "zab": "ZAB-68",
03-pipelines/script/corpus.py:156:                        "text": (f"The intel step scanned public short-video channels. An outlier is a video that beat its own channel's "
03-pipelines/script/corpus.py:160:                        "links": [], "human": "human: build record `marketing-engine/07-outputs/acceptance-01/intel/digest.json` and `data/hooks.jsonl` in the working tree"})
03-pipelines/qc/cli.py:1:"""engine qc: measure a rendered cut and write qc.json."""
03-pipelines/product/tick.py:3:Same carrier as the engine's gates (`05-brand/people.json`, Slack thread in #agent-inbox, gate `claim`):
03-pipelines/product/tick.py:4:  1. `engine product tick request` posts a card with a 12-hex digest to #agent-inbox and records the thread in
03-pipelines/product/tick.py:5:     `claims-tick-request.json`. The digest binds the film files of the version (all three formats) and the claims.md
03-pipelines/product/tick.py:7:  2. A person in people.json replies `approve <digest>` in that thread.
03-pipelines/product/tick.py:8:  3. `engine product tick apply` reads the thread, checks the author (human Slack ID, not a bot), the digest, the age
03-pipelines/product/tick.py:10:`engine product check` re-reads the thread every time (fail closed) and recomputes the digest from the files on disk, so a
03-pipelines/product/tick.py:48:def digest_for(version: str, films: dict[str, str], claims_text: str) -> str:
03-pipelines/product/tick.py:49:    doc = {"version": version, "films": dict(sorted(films.items())), "claims_body_sha256": hashlib.sha256(body(claims_text).encode()).hexdigest()}
03-pipelines/product/tick.py:50:    return hashlib.sha256(json.dumps(doc, sort_keys=True, separators=(",", ":")).encode()).hexdigest()[:12]
03-pipelines/product/tick.py:53:def current_digest(dest: Path, version: str) -> str:
03-pipelines/product/tick.py:54:    return digest_for(version, film_hashes(dest), (dest / "claims.md").read_text())
03-pipelines/product/tick.py:57:def card_text(version: str, digest: str, films: dict[str, str], n_lines: int) -> str:
03-pipelines/product/tick.py:61:        f"To approve exactly these files and claims, reply in this thread: approve {digest}",
03-pipelines/product/tick.py:62:        f"To refuse: reject {digest}. Only a person named in people.json counts."])
03-pipelines/product/tick.py:69:    d = digest_for(version, films, text)
03-pipelines/product/tick.py:73:        p = procs.run([ZS_SLACK, "inbox", card], timeout=60)
03-pipelines/product/tick.py:79:        raise RuntimeError("the claims-tick card was not posted to #agent-inbox")
03-pipelines/product/tick.py:81:    rec = {"digest": d, "version": version, "channel": people["carriers"]["slack_thread"]["channel_ids"][0], "ts": ts, "films": films,
03-pipelines/product/tick.py:109:    want, approval, last = req["digest"], None, None
03-pipelines/product/tick.py:124:                        "text_sha256": hashlib.sha256(str(m.get("text", "")).encode()).hexdigest()}
03-pipelines/product/tick.py:133:    """Read the thread; write claims-tick.json only when a person approved the digest of the files as they are now."""
03-pipelines/product/tick.py:139:    cur = current_digest(dest, version)
03-pipelines/product/tick.py:140:    if req.get("digest") != cur:
03-pipelines/product/tick.py:141:        return False, f"the request was for {req.get('digest')}; the films or claims are now {cur}: request again"
03-pipelines/product/tick.py:145:    atomic_write_json(dest / TICK_NAME, {"schema": "product-tick-1", "version": version, "digest": cur, "request": {k: req[k] for k in ("channel", "ts", "digest")},
03-pipelines/product/tick.py:157:        cur = current_digest(dest, version)
03-pipelines/product/tick.py:162:    if t.get("digest") != cur:
03-pipelines/product/tick.py:163:        return False, f"the tick binds {t.get('digest')}; the films and claims are now {cur}"
03-pipelines/product/tick.py:165:    if req.get("digest") != cur:
03-pipelines/script/pipeline.py:23:from intel import judge as ijudge
03-pipelines/script/pipeline.py:40:    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:n]
03-pipelines/product/fidelity.py:18:E2E = "e2e/inbox-home.spec.ts"
03-pipelines/product/fidelity.py:23:    "inbox": {"state": "inbox-list", "behaviours": [
03-pipelines/product/fidelity.py:26:        ("B03", "The page says what the inbox is", ["Website requests and your replies, one thread per customer."])]},
03-pipelines/product/fidelity.py:42:    "phone": {"state": "phone-inbox", "behaviours": [
03-pipelines/product/fidelity.py:43:        ("B15", "The same inbox renders at phone width (390x844)", ["Inbox", "Linnea Castellanos", "Needs reply"])]},
03-pipelines/product/fidelity.py:47:    "inbox": "Sidebar, page header, search, transcripts tab and rows below the fourth are not drawn. Colours, type and corner radii use the engine's brand tokens, not the product's.",
03-pipelines/product/fidelity.py:89:        out.append("no digest of the served page recorded")
03-pipelines/qc/tests/test_checks.py:369:        self.assertTrue(self.run_(self.scan(), {"ok": True, "approver": "devin", "digest": "d" * 64, "reasons": []})["sensitive.human_tick"]["pass"])
03-pipelines/qc/tests/test_checks.py:370:        self.assertFalse(self.run_(self.scan(), {"ok": False, "reasons": ["no approval"], "digest": None})["sensitive.human_tick"]["pass"])
03-pipelines/product/cli.py:119:    p = sub.add_parser("tick", help="the claims approval (E2): `request` posts the card, a person replies `approve <digest>`, `apply` records it, `verify` re-reads it")
03-pipelines/qc/tests/test_tick.py:55:        return E.digest(env)
03-pipelines/qc/tests/test_tick.py:79:        self.assertEqual(r["digest"], d)
03-pipelines/qc/tests/test_tick.py:118:        real = [a for a in ledger.approval_rows(self.store, True) if a["digest"] == d1][0]
03-pipelines/qc/tests/test_tick.py:120:        forged["digest"] = d2
03-pipelines/script/tests/test_script_pipeline.py:19:    h = hashlib.sha256(text.encode()).digest()
03-pipelines/script/tests/test_script_pipeline.py:153:        from intel.judge import JudgeError
03-pipelines/product/capture.py:132:    status, body = fetch(url.rstrip("/") + "/inbox")
03-pipelines/product/capture.py:135:        raise CaptureError(f"{url}/inbox answered {status} (no redirect followed); not a demo page")
03-pipelines/product/capture.py:139:    return {"origin": origin, "inbox_status": status, "tenant_marker": TENANT_MARKER, "served_build_id": sid,
03-pipelines/product/capture.py:200:    snap("inbox-list", DESKTOP, "click nav link Inbox", r"Linnea Castellanos", txt)
03-pipelines/product/capture.py:228:    snap("phone-inbox", PHONE, "set viewport 390x844, click nav link Inbox", r"Linnea Castellanos", txt)
03-pipelines/product/capture.py:301:def hyperframes_capture(url: str = DEFAULT_URL, path: str = "/inbox") -> dict:
03-pipelines/qc/checks.py:1:"""QC of a rendered cut (SPEC 3.4 step 13). Every check measures the shipped file, not the plan: the video is
03-pipelines/qc/checks.py:5:Honest limits are written into the check, not hidden: the caption offset is measured against word times laid by the
03-pipelines/qc/checks.py:341:    is read, otherwise the title would be measured as caption."""
03-pipelines/qc/checks.py:391:    # frame measurements: at the middle of each chunk's time on screen (from the schedule), and just after each chunk begins to arrive
03-pipelines/qc/checks.py:709:                   f"approved by {tick['approver']} ({tick['digest'][:12]})" if ok else "pending: " + ((tick or {}).get("reasons") or ["no ledger given"])[0][:100],
03-pipelines/product/music.py:125:def measure(path: Path) -> dict:
03-pipelines/product/music.py:136:    m = measure(wav)
03-pipelines/product/music.py:137:    flt = (f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
03-pipelines/product/music.py:138:           f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=summary")
03-pipelines/script/tests/test_script_lanes.py:63:        from intel import judge as ijudge
03-pipelines/qc/pixels.py:1:"""Pixel measurements for QC. Runs as a `uv run --with pillow --with numpy` child (the engine itself is stdlib only).
03-pipelines/qc/runner.py:69:    meas = rnd.measure_loudness(final)
03-pipelines/product/claims.py:6:claims digests (`tick.py`). `validate_plan` and `validate_md` read structure, not fragments of text.
03-pipelines/product/claims.py:71:    digest = tick.digest_for(version, films or {}, text + "\n") if films else None
03-pipelines/product/claims.py:75:          "a person named in `05-brand/people.json` replies `approve <digest>`, `engine product tick apply` records it in `claims-tick.json`, "
03-pipelines/product/claims.py:76:          "and `engine product check` re-reads the thread every time. The digest binds the three film files of this version and this table.", "",
03-pipelines/product/claims.py:77:          f"- Digest of this version: `{digest or 'not bound yet (no films)'}`",
03-pipelines/product/claims.py:80:    return {"claims": len(CLAIMS), "lines": len(lines_of(doc)), "digest": digest}
03-pipelines/product/revise.py:114:def film_digests(d: Path) -> dict[str, str]:
03-pipelines/product/revise.py:141:        "parent": {"version": "v1", "scenes_sha256": hashlib.sha256((v1dir / "scenes.json").read_bytes()).hexdigest()},
03-pipelines/product/revise.py:142:        "changed_scenes": touched, "note": NOTE_NAME, "note_sha256": hashlib.sha256((v2dir / NOTE_NAME).read_bytes()).hexdigest(),
03-pipelines/product/revise.py:154:        "changed_scenes": touched, "films": {"v1": film_digests(v1dir), "v2": film_digests(v2dir)},
03-pipelines/product/revise.py:155:        "scenes_sha256": {"v1": hashlib.sha256((v1dir / "scenes.json").read_bytes()).hexdigest(), "v2": hashlib.sha256((v2dir / "scenes.json").read_bytes()).hexdigest()},
03-pipelines/product/revise.py:157:    atomic_write_text(v2dir / "diff.md", diff_text(v1doc, doc2, touched, identity, film_digests(v1dir), film_digests(v2dir)))
03-pipelines/product/revise.py:168:         "Film digests this page describes (sha256, first 16):", ""]
03-pipelines/product/build.py:57:    return hashlib.sha256(Path(music.__file__).read_bytes() + f"|{float(total_s):.3f}".encode()).hexdigest()
03-pipelines/product/build.py:118:        {"id": "H1", "rubric": "E2", "what": "Approve the claims. Read `claims.md` against the film, then: `engine product tick request` posts a card with a digest to #agent-inbox; "
03-pipelines/product/build.py:119:         "a person named in `05-brand/people.json` replies `approve <digest>` in that thread; `engine product tick apply` records it. An agent never approves it, "
03-pipelines/product/build.py:150:    """The media actually behind each hook scene of the plan: its file, its bytes' digest and whether it is the generated b-roll or supplied footage."""
03-pipelines/product/build.py:242:    """The records of one version, written after its films exist: fidelity.md, claims.md (bound to the three film digests), HUMAN-needed, manifest."""
03-pipelines/product/build.py:266:    fin = finish_version(doc, dest, rendered, version="v1", qc_note="run it; it re-measures the shipped files", extra_outputs=["jev.json"] if jev else None, jev=jev)
03-pipelines/product/checks.py:1:"""QC of the product film outputs. Every check measures the shipped file, not the plan.
03-pipelines/product/checks.py:75:def measure_loudness(path: Path) -> dict:
03-pipelines/qc/PIPELINE.md:24:- The offset is measured against word times laid by the same loudness method that timed the captions, so an independent
03-pipelines/script/hooks.py:17:from intel import judge as ijudge, sanitize
03-pipelines/product/jevcheck.py:10:scenes, regenerates every frame from the shipped films and compares digests, recomputes each call's prompt hash (which contains the image
03-pipelines/product/jevcheck.py:11:digest) and requires a matching successful `jev-mcp` call in the engine run log. This binds the result to the exact films and captures and
03-pipelines/product/jevcheck.py:33:SHOT_RESIZE = {"default": (1440, 900), "phone-inbox": (720, 1558)}
03-pipelines/product/jevcheck.py:37:    "inbox-list": "A wide landscape screen showing a list of customer conversations (rows with a name and status chips such as Needs reply), with no single thread open and no phone.",
03-pipelines/product/jevcheck.py:42:    "phone-inbox": "A narrow, tall, portrait phone-sized screen showing the conversation list in one column, with a row of tabs at the bottom.",
03-pipelines/product/jevcheck.py:53:            "instructions": ("The image in state key %s shows one screen of a small business's customer inbox product (it may be a real screenshot "
03-pipelines/product/jevcheck.py:61:    options, _ = jevlib.shuffled_options(DESCRIPTIONS["inbox-list"], [v for k, v in DESCRIPTIONS.items() if k != "inbox-list"], seed=SEED)
03-pipelines/product/jevcheck.py:68:    """The state key sent with an image. It carries the image's digest, so the logged prompt hash binds the call to the exact image."""
03-pipelines/product/jevcheck.py:75:    return hashlib.sha256(prompt.encode()).hexdigest()
03-pipelines/product/jevcheck.py:181:          "note": "Frames sent to Jev are resized PNGs without metadata (jev-frames/). Probabilities are Jev's own. Each call's prompt carries the image digest; "
03-pipelines/product/qc.py:1:"""`engine product check`: measure the shipped files and the records, one verdict per rubric id.
03-pipelines/product/qc.py:5:   bound to the film and claims digests (`tick.verify`) and is reported as pending until a person gives it.
03-pipelines/product/qc.py:32:    out += checks.loudness_checks(aspect, checks.measure_loudness(video))
03-pipelines/product/qc.py:77:            probs.append("the b-roll asset input is missing or its digest is not the rendered file's")
03-pipelines/product/qc.py:85:                probs.append(f"the manifest has no input with the digest of {h['file']}")
03-pipelines/product/qc.py:123:    digest = tick.current_digest(vdir, version) if text else None
03-pipelines/product/qc.py:125:    out.append(chk("claims.digest", "E2", "the digest printed in claims.md is the digest of the films and claims on disk now", bool(m) and m.group(1) == digest,
03-pipelines/product/qc.py:126:                   f"{m.group(1) if m else 'none'} vs {digest}", "equal"))
03-pipelines/product/qc.py:166:    """v2 against v1: the note, the parent link, the changed scenes derived from the two plans, frame identity, and the records bound to both film digests."""
03-pipelines/product/qc.py:186:    f1, f2 = revise.film_digests(v1dir), revise.film_digests(v2dir)
03-pipelines/product/qc.py:190:    out.append(chk("v2.bound", "E1", "v2 is linked to this v1, and identity.json and diff.md name both films' current digests", link and bound and dbound,
03-pipelines/product/plan.py:26:    dict(id="s02-inbox", kind="inbox", dur=8, kicker="The inbox", headline="Every request, *one place.*",
03-pipelines/product/plan.py:27:         support="Website requests and replies sit in one thread per customer.", step="02 / 08", capture="inbox-list", claims=["C02"]),
03-pipelines/product/plan.py:36:    dict(id="s07-phone", kind="phone", dur=8, kicker="On a phone", headline="The same inbox, *in a pocket.*",
03-pipelines/product/plan.py:37:         support="The same threads on a phone-width screen.", step="07 / 08", capture="phone-inbox", claims=["C07"]),
03-pipelines/product/plan.py:184:    return hashlib.sha256(json.dumps(render_deps(root), sort_keys=True).encode()).hexdigest()
03-pipelines/product/plan.py:195:    return h.hexdigest()
03-pipelines/_lib/schema.py:86:    if not HEX64.match(str(row.get("digest", ""))):
03-pipelines/_lib/schema.py:87:        errs.append("approvals.digest must be the full 64-hex SHA-256 digest")
03-pipelines/_lib/schema.py:153:        S("digest", req=True), S("approver", req=True),
03-pipelines/_lib/schema.py:158:    ), check=_approvals_check, doc="Bound to the full digest of the exact bytes (SPEC 4.2)."),
03-pipelines/email/eml.py:81:    return Msg(raw=raw, sha256=hashlib.sha256(raw).hexdigest(), msg=m, body=body, path=path, notes=notes)
03-pipelines/email/eml.py:126:    ident = hashlib.sha256((src["id"] + body).encode("utf-8")).hexdigest()[:20]
03-pipelines/product/tests/test_gates.py:84:            self.assertEqual(capture.check_destination("http://127.0.0.1:3231/inbox"), "http://127.0.0.1:3231")
03-pipelines/product/tests/test_gates.py:133:                return 200, (html.encode() if url.endswith("/inbox") else b"console.log(1)")
03-pipelines/product/tests/test_gates.py:135:                capture.mirror_page("http://127.0.0.1:9", "/inbox", dest)
03-pipelines/product/tests/test_gates.py:321:        self.digest = self.req["digest"]
03-pipelines/product/tests/test_gates.py:333:        return {"ts": self.reply_ts, "user": user, "text": text or f"approve {self.digest}", **extra}
03-pipelines/product/tests/test_gates.py:358:            "wrong digest": self.human(text="approve 000000000000"),
03-pipelines/product/tests/test_gates.py:369:        later = dict(self.human(text=f"revoke {self.digest}"), ts="1795000200.000300")
03-pipelines/product/tests/test_gates.py:400:        forged = {"schema": "product-tick-1", "version": "v1", "digest": self.digest, "request": {"channel": self.req["channel"], "ts": self.TS, "digest": self.digest},
03-pipelines/_lib/hashing.py:13:    return hashlib.sha256(data).hexdigest()
03-pipelines/_lib/hashing.py:21:    return h.hexdigest()
03-pipelines/_lib/hashing.py:25:    """Canonical UTF-8 JSON: the form every digest in this engine is computed over."""
03-pipelines/script/lanes.py:26:from intel import judge as ijudge
03-pipelines/email/commit.py:69:    return hmac.new(key_for(address, env), msg, hashlib.sha256).hexdigest()
03-pipelines/email/commit.py:75:    return hmac.new(key_for(address, env), b"address:" + address.encode("utf-8"), hashlib.sha256).hexdigest()
03-pipelines/email/commit.py:100:    return hmac.new(k, b"mailbox:" + canonical_mailbox(address).encode("utf-8"), hashlib.sha256).hexdigest()
03-pipelines/email/commit.py:104:    return hmac.compare_digest(a.encode(), b.encode())
03-pipelines/judge/runs.py:26:TYPES = ("script", "email", "aeo", "digest", "still", "video")
03-pipelines/judge/runs.py:341:    """(example id, revision) of a subject: `digest-2026-W47-r3` is revision 3 of `digest-2026-W47`."""
03-pipelines/measure/verify.py:1:"""H1 checks: the measure pipeline's own proof. `engine verify H1` (P13) imports `run_h1`.
03-pipelines/gate/envelope.py:1:"""The approval envelope and its digest (SPEC 4.2 rule 3).
03-pipelines/gate/envelope.py:10:digest. The full 64-hex digest is stored; people see the first 12 characters. Nothing here trusts a
03-pipelines/gate/envelope.py:129:def digest(envelope: dict) -> str:
03-pipelines/gate/envelope.py:158:def card_text(env: dict, full_digest: str) -> str:
03-pipelines/gate/envelope.py:162:        f"APPROVAL NEEDED  gate={env['gate']}  digest={short(full_digest)}",
03-pipelines/gate/envelope.py:177:    lines.append(f"Reply in this thread with exactly:  approve {short(full_digest)}   (or reject / revoke)")
03-pipelines/email/tests/test_email_review_fixes.py:326:        d["eml_sha256"] = hashlib.sha256(p.read_bytes()).hexdigest()
03-pipelines/ops/state.py:24:    return hashlib.sha256(str(Path(root).resolve()).encode()).hexdigest()[:10]
03-pipelines/ops/state.py:48:            "last_attempt_slot": None, "last_attempt_at": None, "missed": [], "seen": {}, "inbox_hash": None,
03-pipelines/ops/state.py:125:    watched-file `seen` keys (union of every `seen_add`) and the `inbox_hash` of the newest completion."""
03-pipelines/ops/state.py:136:        if data.get("inbox_hash"):
03-pipelines/ops/state.py:137:            st["inbox_hash"] = data["inbox_hash"]
03-pipelines/email/proof.py:50:    """Register the exact envelope, bind a card and record one `approve <12 hex>` reply. Returns the short digest."""
03-pipelines/email/proof.py:54:    d = E.digest(env)
03-pipelines/email/sendflow.py:43:    from the envelope that was registered under the receipt's digest. This survives a crash between the sink write
03-pipelines/email/sendflow.py:49:        reg = ledger.registration_for_digest(store, d.get("digest"), rehearsal)
03-pipelines/email/sendflow.py:54:                        "from_receipt": True, "digest": d.get("digest"), "receipt_out": d.get("out"),
03-pipelines/_lib/models.py:311:              "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(), "prompt_chars": len(prompt),
03-pipelines/_lib/models.py:312:              "output_sha256": hashlib.sha256(out.encode("utf-8")).hexdigest(), "output_chars": len(out)},
03-pipelines/_lib/models.py:340:                       data={"backend": "external", "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
03-pipelines/_lib/assets.py:55:    digest = sha256_file(p)
03-pipelines/_lib/assets.py:56:    row = {"path": _rel(store.root, p), "sha256": digest, "bytes": p.stat().st_size, "kind": kind,
03-pipelines/_lib/assets.py:60:    res = store.append("assets", row, rehearsal=rehearsal, idempotency_key=f"sha256:{digest}")
03-pipelines/measure/business.py:1:"""Business measures from BRIEF section 8: paid pilots, accepted work, cash collected, booked calls.
03-pipelines/measure/replay.py:1:"""`engine measure import --replay`: load the rehearsal posts and their reads from `replay/` into the rehearsal store.
03-pipelines/measure/__init__.py:2:VERSION = "measure-v1.0.0"
03-pipelines/verify/runner.py:175:                f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
03-pipelines/judge/routing.py:21:REQUIRED_ROLES = ("inbox-router", "intel-scout", "story-miner", "planner", "idea-judge", "scriptwriter", "mentor",
03-pipelines/verify/astra.py:7:  * the scorecard carries the digest of the outputs it read (`o_digest`) and the rubric SHA-256, so a scorecard made for
03-pipelines/verify/astra.py:34:    "intel": ["C1", "C2", "C3", "C4"],
03-pipelines/verify/astra.py:38:    "aeo-email-measure": ["G1", "G2", "H1", "H2"],
03-pipelines/verify/astra.py:130:    digest = idx.digest_of_outputs(root)
03-pipelines/verify/astra.py:147:    return assemble(root, rows, digest, results)
03-pipelines/verify/astra.py:150:def assemble(root: Path, rows: list[vrubric.Row], digest: str, exits: dict[str, int] | None = None) -> int:
03-pipelines/verify/astra.py:187:    data = {"schema": "astra-v1", "model": MODEL, "made_at": utc(), "o_digest": digest,
03-pipelines/verify/astra.py:191:          f"Model `{MODEL}`, read-only, xhigh effort, made {data['made_at']} UTC. Outputs digest `{digest}`. Rubric SHA-256 `{data['rubric_sha256'][:16]}`.", "",
03-pipelines/ops/tests/test_ops.py:47:        self.root_stub_pipelines("gate", "intel", "plan", "script", "learn", "cut", "measure", "aeo", "digest", "verify")
03-pipelines/ops/tests/test_ops.py:75:        brief, inbox = jobs.get("brief"), jobs.get("inbox")
03-pipelines/ops/tests/test_ops.py:77:        self.assertEqual(slots.slot_key(inbox, dt("2026-11-23T07:30")), "2026-11-23T07:30")
03-pipelines/ops/tests/test_ops.py:79:        self.assertEqual(slots.parse_slot(inbox, "2026-11-23T07:30"), dt("2026-11-23T07:30"))
03-pipelines/ops/tests/test_ops.py:87:        inbox = jobs.get("inbox")                     # every 30 min, 07:00 to 22:00
03-pipelines/ops/tests/test_ops.py:88:        due = slots.slots_between(inbox, dt("2026-11-23T00:00"), dt("2026-11-23T23:59"))
03-pipelines/ops/tests/test_ops.py:111:        o = self.go("measure", "2026-11-23T21:05")
03-pipelines/ops/tests/test_ops.py:113:        self.assertEqual(self.calls(), ["measure run --due"])
03-pipelines/ops/tests/test_ops.py:114:        self.assertEqual(state.load(self.root, "measure")["watermark"], "2026-11-23")
03-pipelines/ops/tests/test_ops.py:115:        rows = self.rows("measure")
03-pipelines/ops/tests/test_ops.py:118:        o2 = self.go("measure", "2026-11-23T21:35")           # same slot again: exit 0, nothing repeated
03-pipelines/ops/tests/test_ops.py:120:        self.assertEqual(self.calls(), ["measure run --due"])
03-pipelines/ops/tests/test_ops.py:121:        self.assertEqual(len(self.rows("measure")), 2)
03-pipelines/ops/tests/test_ops.py:143:        o = self.go("measure", "2026-11-23T21:05")
03-pipelines/ops/tests/test_ops.py:148:        self.assertIn("measure", line)
03-pipelines/ops/tests/test_ops.py:152:        self.assertEqual(key, "zab-engine:measure:2026-11-23")
03-pipelines/ops/tests/test_ops.py:153:        log = next(self.lg.glob("measure-2026-11-23-*.log"))
03-pipelines/ops/tests/test_ops.py:155:        self.assertIsNone(state.load(self.root, "measure")["watermark"])
03-pipelines/ops/tests/test_ops.py:156:        end = [r for r in self.rows("measure") if r["event"] == "end" and r["status"] == "failed"][0]
03-pipelines/ops/tests/test_ops.py:159:        o2 = self.go("measure", "2026-11-23T21:35")
03-pipelines/ops/tests/test_ops.py:163:        self.go("measure", "2026-11-23T21:05")
03-pipelines/ops/tests/test_ops.py:190:        shutil.rmtree(self.root / "03-pipelines" / "measure")
03-pipelines/ops/tests/test_ops.py:191:        o = self.go("measure", "2026-11-23T21:05")
03-pipelines/ops/tests/test_ops.py:194:        self.assertIsNone(state.load(self.root, "measure")["watermark"])
03-pipelines/ops/tests/test_ops.py:195:        self.root_stub_pipelines("measure")
03-pipelines/ops/tests/test_ops.py:196:        self.assertEqual(self.go("measure", "2026-11-23T21:20").action, "ran")
03-pipelines/ops/tests/test_ops.py:199:        self.go("measure", "2026-11-23T21:05")
03-pipelines/ops/tests/test_ops.py:200:        (self.st / "measure.json").unlink()
03-pipelines/ops/tests/test_ops.py:201:        o = self.go("measure", "2026-11-23T21:40")
03-pipelines/ops/tests/test_ops.py:203:        self.assertEqual(self.calls(), ["measure run --due"])
03-pipelines/ops/tests/test_ops.py:206:        with state.job_lock(self.root, "measure") as got:
03-pipelines/ops/tests/test_ops.py:208:            o = self.go("measure", "2026-11-23T21:05")
03-pipelines/ops/tests/test_ops.py:223:    def inbox(self, text: str | None) -> None:
03-pipelines/ops/tests/test_ops.py:225:        p = self.root / "data" / "inbox.txt"
03-pipelines/ops/tests/test_ops.py:228:    def test_quiet_inbox_runs_no_model_step(self):
03-pipelines/ops/tests/test_ops.py:229:        self.inbox("# comments only\n")
03-pipelines/ops/tests/test_ops.py:230:        o = self.go("inbox", "2026-11-23T09:00")
03-pipelines/ops/tests/test_ops.py:233:        end = [r for r in self.rows("inbox") if r["event"] == "end"][-1]
03-pipelines/ops/tests/test_ops.py:237:    def test_new_inbox_text_runs_the_model_step_once(self):
03-pipelines/ops/tests/test_ops.py:238:        self.inbox("https://example.test/a\n")
03-pipelines/ops/tests/test_ops.py:239:        self.go("inbox", "2026-11-23T09:00")
03-pipelines/ops/tests/test_ops.py:240:        self.assertEqual(self.calls(), ["gate ingest", "intel inbox"])
03-pipelines/ops/tests/test_ops.py:241:        self.go("inbox", "2026-11-23T09:30")                   # same text again: quiet
03-pipelines/ops/tests/test_ops.py:242:        self.assertEqual(self.calls(), ["gate ingest", "intel inbox", "gate ingest"])
03-pipelines/ops/tests/test_ops.py:243:        self.inbox("https://example.test/a\nhttps://example.test/b\n")
03-pipelines/ops/tests/test_ops.py:244:        self.go("inbox", "2026-11-23T10:00")
03-pipelines/ops/tests/test_ops.py:245:        self.assertEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])
03-pipelines/ops/tests/test_ops.py:313:        self.assertEqual(sorted(jobs.NAMES), sorted(["brief", "cut", "inbox", "measure", "intel", "week", "aeo", "digest", "verify"]))
03-pipelines/ops/tests/test_ops.py:329:        self.assertEqual(week["StartCalendarInterval"], {"Weekday": 1, "Hour": 7, "Minute": 0})        # Monday
03-pipelines/ops/tests/test_ops.py:330:        intel = plistlib.loads(plist.render_template(jobs.get("intel")))
03-pipelines/ops/tests/test_ops.py:331:        self.assertEqual(intel["StartCalendarInterval"]["Weekday"], 0)                                  # Sunday
03-pipelines/ops/tests/test_ops.py:332:        inbox = plistlib.loads(plist.render_template(jobs.get("inbox")))
03-pipelines/ops/tests/test_ops.py:333:        self.assertEqual(len(inbox["StartCalendarInterval"]), 31)      # one trigger per logical slot, none at 22:30
03-pipelines/ops/tests/test_ops.py:335:        self.assertEqual(cut["WatchPaths"], ["{{ENGINE_ROOT}}/assets/raw"])
03-pipelines/ops/tests/test_ops.py:336:        self.assertNotIn("StartCalendarInterval", cut)
03-pipelines/ops/tests/test_ops.py:339:        self.assertEqual([plist.launchd_weekday(i) for i in range(7)], [1, 2, 3, 4, 5, 6, 0])
03-pipelines/ops/tests/test_ops.py:375:        self.go("measure", "2026-11-23T21:05")
03-pipelines/ops/tests/test_ops.py:376:        state.save(self.root, "measure", state.blank("measure"))                 # the save never happened
03-pipelines/ops/tests/test_ops.py:377:        o = self.go("measure", "2026-11-23T21:35")
03-pipelines/ops/tests/test_ops.py:379:        self.assertEqual(self.calls(), ["measure run --due"])
03-pipelines/ops/tests/test_ops.py:381:        state.save(self.root, "measure", {**state.blank("measure"), "watermark": "2026-11-22"})
03-pipelines/ops/tests/test_ops.py:382:        self.assertEqual(self.go("measure", "2026-11-23T21:50").action, "done")
03-pipelines/ops/tests/test_ops.py:385:    def test_deleted_state_restores_watched_file_keys_and_the_inbox_hash(self):
03-pipelines/ops/tests/test_ops.py:396:        (self.root / "data" / "inbox.txt").write_text("https://example.test/a\n")
03-pipelines/ops/tests/test_ops.py:397:        self.go("inbox", "2026-11-23T09:00")
03-pipelines/ops/tests/test_ops.py:398:        self.assertEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])
03-pipelines/ops/tests/test_ops.py:399:        (self.st / "inbox.json").unlink()
03-pipelines/ops/tests/test_ops.py:400:        self.go("inbox", "2026-11-23T09:30")
03-pipelines/ops/tests/test_ops.py:402:        self.assertNotEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])
03-pipelines/ops/tests/test_ops.py:417:        step = jobs.Step("measure", ("run",))
03-pipelines/ops/tests/test_ops.py:419:            rc, text = runner._run_child(self.root, jobs.get("measure"), step, "2026-11-23", self.lg / "x.log", {}, timeout_s=1)
03-pipelines/ops/tests/test_ops.py:431:        step = jobs.Step("measure", ("run",))
03-pipelines/ops/tests/test_ops.py:433:            rc, _ = runner._run_child(self.root, jobs.get("measure"), step, "2026-11-23", self.lg / "y.log", {})
03-pipelines/ops/tests/test_ops.py:467:        self.assertTrue({"aeo", "digest", "inbox"} <= names, checked)             # the ones Sol found are really covered
03-pipelines/ops/tests/test_ops.py:469:    def test_aeo_and_digest_schedules_name_the_implemented_commands(self):
03-pipelines/ops/tests/test_ops.py:471:        self.assertEqual(jobs.get("digest").steps[0].argv, ["digest", "build", "--post"])
03-pipelines/ops/cli.py:1:"""engine ops: the nine scheduled jobs (launchd), their slot and watermark logic, and the failure alert."""
03-pipelines/ops/cli.py:126:                     "points_at_this_root": points_here, "launchd": info, "watermark": s.get("watermark"),
03-pipelines/ops/cli.py:174:    p = sub.add_parser("render", help="write the plist templates into 02-stack/launchd/ and lint them")
03-pipelines/gate/carrier_probe.py:3:Two questions, answered by live read-only calls plus one probe post to Devin's private channel #agent-inbox:
03-pipelines/gate/carrier_probe.py:91:        card = _zs_slack("inbox", "GATE CARRIER TEST (probe card, no action needed). Devin: please reply in this thread with the single word  approve  to finish the carrier test. The bot posts one reply below to show the gate refuses bot replies.")
03-pipelines/gate/carrier_probe.py:93:        bot_reply = _zs_slack("--thread", card, "inbox", "approve 000000000000")
03-pipelines/gate/carrier_probe.py:139:        "also_needed": ("Alex and Meagan: add their Slack user IDs to 05-brand/people.json and invite them to #agent-inbox "
03-pipelines/measure/PIPELINE.md:1:# measure
03-pipelines/measure/PIPELINE.md:3:`engine measure import --replay` loads rehearsal posts with three snapshots each. Every metric keeps its
03-pipelines/measure/PIPELINE.md:9:    bin/engine measure import --replay                      # 24 rehearsal posts, 34 files, rehearsal tables only
03-pipelines/measure/PIPELINE.md:10:    bin/engine measure import --file F --kind ig_graph_insights|youtube_analytics|tiktok_studio_csv|manual_screenshot [--captured-at T --timezone Z] [--rehearsal]
03-pipelines/measure/PIPELINE.md:11:    bin/engine measure close-windows [--rehearsal] [--now T]
03-pipelines/measure/PIPELINE.md:12:    bin/engine measure status [--rehearsal]
03-pipelines/measure/PIPELINE.md:13:    bin/engine measure verify --rehearsal [--json]           # the H1 checks; exit 1 on any failure
03-pipelines/measure/PIPELINE.md:19:| 1 parse | `measure/parsers.py` | platform export (IG insights JSON, YouTube Analytics JSON, TikTok CSV, manual record) | `Reading` rows; a bad record is an error, never a zero | engine | none |
03-pipelines/measure/PIPELINE.md:20:| 2 join | `measure/store.py post_index` | reading native id and platform, `posts.data.native_id` | the post row; no post means an orphan, not stored | engine | none |
03-pipelines/measure/PIPELINE.md:21:| 3 window | `measure/windows.py` | actual publication time, capture time | 24h, 48h or 7d, or "stray" (early or late) | engine | none |
03-pipelines/measure/PIPELINE.md:22:| 4 write | `measure/store.py ingest` | step 3 | `metrics` rows, idempotency key per post, window, source and values | engine | none |
03-pipelines/measure/PIPELINE.md:23:| 5 close | `measure/store.py close_windows` | clock, posts | a "missed" row for every closed window with no in-window read | engine | none |
03-pipelines/measure/PIPELINE.md:24:| 6 verify | `measure/verify.py run_h1` | the stored data | H1 checks | engine | none |
03-pipelines/measure/PIPELINE.md:41:`bin/engine measure verify --rehearsal` prints `H1 PASS`; with an extra post that has no spec it prints `FAIL` and exits 1.
03-pipelines/measure/normalise.py:72:    """3-second hold from a field that measures it: either the hold itself or the 3-second skip rate (hold = 1 - skip).
03-pipelines/judge/cli.py:22:    p.add_argument("type", nargs="?", help="script, email, aeo, digest, still or video")
03-pipelines/ops/jobs.py:69:    Job("inbox", "interval", "route drops and read approvals", hours=(7, 22), every_min=30, catch_up_h=2,
03-pipelines/ops/jobs.py:70:        quiet="inbox_unchanged",
03-pipelines/ops/jobs.py:72:               Step("intel", ("inbox",), models=True, needs_work=True, timeout_s=900)), timeout_s=1200),
03-pipelines/ops/jobs.py:73:    Job("measure", "daily", "P10 metric snapshots", hour=21, minute=0, catch_up_h=24,
03-pipelines/ops/jobs.py:74:        steps=(Step("measure", ("run", "--due"), timeout_s=1800),), timeout_s=1800),
03-pipelines/ops/jobs.py:75:    Job("intel", "weekly", "P1 intel scan", weekday=6, hour=18, minute=0, catch_up_h=36,
03-pipelines/ops/jobs.py:76:        steps=(Step("intel", ("run",), models=True, timeout_s=7200),), timeout_s=7200),
03-pipelines/ops/jobs.py:83:    Job("digest", "weekly", "P9 Friday digest", weekday=4, hour=15, minute=0, catch_up_h=48,
03-pipelines/ops/jobs.py:84:        steps=(Step("digest", ("build", "--post"), models=True, timeout_s=3600),), timeout_s=3600),
03-pipelines/verify/findings.py:32:    "P03-B6": ["C4"],      # the digest panel is scored by C4 and I2
03-pipelines/gate/sinks.py:78:def _receipt_ok(store: Store, kind: str, approval_id: str, digest: str, envelope: dict, rehearsal: bool) -> str | None:
03-pipelines/gate/sinks.py:82:        if env_mod.digest(envelope) != digest:
03-pipelines/gate/sinks.py:83:            return "the envelope does not hash to the digest that was approved"
03-pipelines/gate/sinks.py:89:           if r["detail"].get("approval_id") == approval_id and r["detail"].get("digest") == digest
03-pipelines/gate/sinks.py:92:        return f"no allowed, consumed {kind} gate.decision in the audit ledger for this approval and digest"
03-pipelines/gate/sinks.py:99:    if h.get("digest") != digest or h.get("gate") != envelope.get("gate") or \
03-pipelines/gate/sinks.py:101:        return "the approval is bound to a different digest, gate, destination or target than this envelope"
03-pipelines/gate/sinks.py:102:    reg = ledger.registration_for_digest(store, digest, rehearsal)
03-pipelines/gate/sinks.py:103:    if reg is None or env_mod.digest(reg["detail"]["envelope"]) != digest:
03-pipelines/gate/sinks.py:111:def write(store: Store, kind: str, *, approval_id: str, digest: str, files: list[tuple[str, Path]],
03-pipelines/gate/sinks.py:120:        problem = _receipt_ok(store, kind, approval_id, digest, envelope, rehearsal)
03-pipelines/gate/sinks.py:124:        out = base / f"{digest[:12]}-{approval_id}"
03-pipelines/gate/sinks.py:128:        stage = Path(tempfile.mkdtemp(prefix=f".stage-{digest[:12]}-", dir=base))
03-pipelines/gate/sinks.py:154:        entry = {"at": utc_now(), "kind": kind, "approval_id": approval_id, "digest": digest,
03-pipelines/gate/sinks.py:161:def write_spend(store: Store, *, approval_id: str | None, digest: str | None, detail: dict,
03-pipelines/gate/sinks.py:164:    entry = {"at": utc_now(), "kind": "spend", "approval_id": approval_id, "digest": digest, "detail": detail}
03-pipelines/ops/plist.py:1:"""Render, lint, install and inspect the nine launchd plists.
03-pipelines/ops/plist.py:3:The committed copies in `02-stack/launchd/` are templates (`{{ENGINE_ROOT}}`, `{{HOME}}`, `{{LOG_DIR}}`) so they
03-pipelines/ops/plist.py:7:Sleep and catch-up: launchd runs a calendar job missed during sleep once when the Mac wakes (it coalesces),
03-pipelines/ops/plist.py:28:def launchd_weekday(py_weekday: int) -> int:
03-pipelines/ops/plist.py:29:    """Python Monday=0 ... Sunday=6 to launchd Sunday=0, Monday=1 ... Saturday=6."""
03-pipelines/ops/plist.py:37:        return [{"Weekday": launchd_weekday(job.weekday), "Hour": job.hour, "Minute": job.minute}]
03-pipelines/ops/plist.py:57:        "StandardOutPath": f"{LOG_TOKEN}/launchd-{job.name}.log",
03-pipelines/ops/plist.py:58:        "StandardErrorPath": f"{LOG_TOKEN}/launchd-{job.name}.log",
03-pipelines/ops/plist.py:61:        d["WatchPaths"] = [f"{ENGINE_ROOT_TOKEN}/{job.watch_path}"]
03-pipelines/ops/plist.py:62:        d["StartInterval"] = 1800                      # sweep for drops in sub-folders, which WatchPaths misses
03-pipelines/ops/plist.py:65:        d["StartCalendarInterval"] = entries[0] if len(entries) == 1 else entries
03-pipelines/ops/plist.py:81:    return Path(root) / "02-stack" / "launchd" / f"{job.label}.plist"
03-pipelines/_lib/tests/test_review_fixes.py:242:        for extra in ({"models": ["deepseek-v4-pro"]}, {"rights": {}}, {"content_digest": "x"},
03-pipelines/measure/tests/test_measure.py:11:from measure import business, normalise, parsers, replay, store as mstore, windows
03-pipelines/measure/tests/test_measure.py:12:from measure.verify import run_h1
03-pipelines/measure/tests/test_measure.py:133:        t = tempfile.TemporaryDirectory(prefix="measure-naive-")
03-pipelines/measure/tests/test_measure.py:151:        from measure import cli
03-pipelines/measure/tests/test_measure.py:163:        t = tempfile.TemporaryDirectory(prefix="measure-biz-")
03-pipelines/measure/tests/test_measure.py:208:        cls._tmp = tempfile.TemporaryDirectory(prefix="measure-test-")
03-pipelines/measure/tests/test_measure.py:288:        t = tempfile.TemporaryDirectory(prefix="measure-live-")
03-pipelines/measure/tests/test_measure.py:297:        t2 = tempfile.TemporaryDirectory(prefix="measure-orphan-")
03-pipelines/measure/tests/test_measure.py:322:        t2 = tempfile.TemporaryDirectory(prefix="measure-early-")
03-pipelines/measure/definitions.py:9:  * 3-second hold comes only from a field that measures it. It is never inferred from average watch time;
03-pipelines/judge/matched.py:28:    "digest": "a one-page weekly digest in Markdown with a title, a two-sentence intro and numbered items, about "
03-pipelines/verify/PIPELINE.md:11:    bin/engine verify --all                          the nightly run (launchd job `verify`): dated copy + #agent-alerts on a drop
03-pipelines/verify/PIPELINE.md:28:| 6 human records | `decisions.py` | Slack thread replies in #agent-inbox, `05-brand/people.json` | `A/decisions.jsonl`; a row scores only if re-read from Slack | a person | a person's `approve <digest>` |
03-pipelines/verify/checklib.py:3:The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
03-pipelines/verify/checklib.py:70:    """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
03-pipelines/gate/cli.py:40:    d = E.digest(env)
03-pipelines/gate/cli.py:42:    out = {"registered": True, "new": new, "digest": d, "short": E.short(d), "target_ref": env["target_ref"],
03-pipelines/gate/cli.py:66:    p = subprocess.run(["zs-slack", "inbox", E.card_text(env, d)], capture_output=True, text=True, timeout=60,
03-pipelines/gate/cli.py:90:        if a.digest and not d["digest"].startswith(a.digest):
03-pipelines/gate/cli.py:92:        if d["digest"] in seen:
03-pipelines/gate/cli.py:94:        seen.add(d["digest"])
03-pipelines/gate/cli.py:98:            results.append({"digest": d["digest"][:12], "error": str(exc)})
03-pipelines/gate/cli.py:106:                results.append({"digest": d["digest"][:12], "ts": m.get("ts"), **r})
03-pipelines/gate/cli.py:132:    reg = [r for r in ledger.audit_rows(store, True, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
03-pipelines/gate/cli.py:134:        _out({"ok": False, "error": f"{len(reg)} registered requests start with {a.digest}"})
03-pipelines/gate/cli.py:136:    ledger.record_card(store, reg[0]["detail"]["digest"], carrier="slack_thread", channel=a.channel, ts=a.ts, rehearsal=True)
03-pipelines/gate/cli.py:144:    reg = [r for r in ledger.audit_rows(store, a.rehearsal, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
03-pipelines/gate/cli.py:148:    d = reg[-1]["detail"]["digest"]
03-pipelines/gate/cli.py:150:    apr = ledger.approvals_for_digest(store, d, a.rehearsal)
03-pipelines/gate/cli.py:151:    _out({"found": True, "digest": d, "target_ref": reg[-1]["detail"]["target_ref"],
03-pipelines/gate/cli.py:152:          "is_latest": latest["detail"]["digest"] == d, "card": ledger.card_for(store, d, a.rehearsal),
03-pipelines/gate/cli.py:202:    p = flags(sub.add_parser("register", help="bind a request to its digest and print the review card"))
03-pipelines/gate/cli.py:206:    p.add_argument("--post-card", action="store_true", help="post the card to #agent-inbox and bind the thread")
03-pipelines/gate/cli.py:218:    p.add_argument("--digest", help="only cards whose digest starts with this")
03-pipelines/gate/cli.py:227:    p = flags(sub.add_parser("record-card", help="rehearsal only: bind a review card thread to a digest"))
03-pipelines/gate/cli.py:228:    p.add_argument("--digest", required=True)
03-pipelines/gate/cli.py:234:    p.add_argument("digest", help="12 or more leading hex characters")
03-pipelines/gate/cli.py:251:    p.add_argument("--post", action="store_true", help="post one probe card and one bot reply to #agent-inbox")
03-pipelines/ops/runner.py:72:def inbox_hash(root: Path) -> str:
03-pipelines/ops/runner.py:73:    p = root / "data" / "inbox.txt"
03-pipelines/ops/runner.py:79:    return "empty" if not lines else hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
03-pipelines/ops/runner.py:84:    if job.quiet == "inbox_unchanged":
03-pipelines/ops/runner.py:85:        h = inbox_hash(root)
03-pipelines/ops/runner.py:86:        quiet = h in ("absent", "empty") or h == state.get("inbox_hash")
03-pipelines/ops/runner.py:87:        return quiet, {"inbox_hash": h}
03-pipelines/ops/runner.py:248:    keys and the inbox hash all come back from the runs table."""
03-pipelines/ops/runner.py:255:        if rebuilt.get("inbox_hash"):
03-pipelines/ops/runner.py:256:            new["inbox_hash"] = rebuilt["inbox_hash"]
03-pipelines/ops/runner.py:259:    elif sw is None and rebuilt.get("inbox_hash") and not state.get("inbox_hash"):
03-pipelines/ops/runner.py:260:        new["inbox_hash"] = rebuilt["inbox_hash"]
03-pipelines/ops/runner.py:282:        key = "drop-" + hashlib.sha256("\n".join(sorted(new)).encode()).hexdigest()[:12]
03-pipelines/ops/runner.py:297:    return hashlib.sha256(json.dumps(basis, sort_keys=True, default=str).encode()).hexdigest()[:16]
03-pipelines/ops/runner.py:436:        if job.quiet == "inbox_unchanged" and "inbox_hash" in qinfo and (progressed or quiet):
03-pipelines/ops/runner.py:437:            extra["inbox_hash"] = qinfo["inbox_hash"]
03-pipelines/ops/runner.py:439:            data.pop("inbox_hash", None)                 # only a finished, recorded hash may be restored later
03-pipelines/ops/runner.py:441:        data.pop("inbox_hash", None)
03-pipelines/ops/runner.py:472:        if job.quiet == "inbox_unchanged":
03-pipelines/ops/runner.py:473:            state["inbox_hash"] = data["inbox_hash"] = inbox_hash(root)
03-pipelines/judge/core.py:224:def tree_digest(folder: Path) -> str:
03-pipelines/judge/core.py:230:def source_digest(path: Path) -> str:
03-pipelines/judge/core.py:231:    """Digest of a source asset: a file's sha256, or the tree digest of a folder."""
03-pipelines/judge/core.py:232:    return tree_digest(path) if path.is_dir() else sha256_file(path)
03-pipelines/judge/core.py:299:    return {"kind": modality, "files": files, "redactions": redactions, "source_sha256": source_digest(src)}
03-pipelines/judge/core.py:333:    """The digest of everything one judge was shown (brief, items, timeline)."""
03-pipelines/judge/core.py:334:    return tree_digest(judge_dir)
03-pipelines/judge/core.py:341:        out += hmac.new(secret, nonce + ctr.to_bytes(8, "big"), hashlib.sha256).digest()
03-pipelines/judge/core.py:358:    mac = hmac.new(secret, b"mac" + nonce + ct, hashlib.sha256).hexdigest()
03-pipelines/judge/core.py:379:    mac = hmac.new(secret, b"mac" + nonce + ct, hashlib.sha256).hexdigest()
03-pipelines/judge/core.py:380:    if not hmac.compare_digest(mac, blob["mac"]):
03-pipelines/judge/core.py:384:        raise JudgeError("sealed key digest mismatch")
03-pipelines/judge/core.py:766:        if source_digest(it.source) != rec["source_sha256"]:
03-pipelines/judge/core.py:940:    digest = sha256_json(doc)
03-pipelines/judge/core.py:943:        if prior[0]["data"]["ballot_sha256"] == digest:
03-pipelines/judge/core.py:947:    return ledger_append(pack, "lock", {"judge": judge, "ballot_sha256": digest,
03-pipelines/judge/core.py:948:                                        "mac": _lock_mac(pub["pack_id"], judge, digest)})
03-pipelines/judge/core.py:962:    return hmac.new(secret, "|".join(parts).encode(), hashlib.sha256).hexdigest()
03-pipelines/judge/core.py:1002:            if want and hmac.compare_digest(str(e["data"].get("mac") or ""), want):
03-pipelines/judge/core.py:1038:        if not mac or want is None or not hmac.compare_digest(str(mac), want):
03-pipelines/judge/core.py:1074:    candidate_path: the real shipped asset; when given its digest must equal the key's candidate digest.
03-pipelines/judge/core.py:1114:        elif source_digest(cp) != cand["source_sha256"]:
03-pipelines/judge/core.py:1120:        elif source_digest(sp) != cand["source_sha256"]:
03-pipelines/verify/cli.py:5:    engine verify --all                         the nightly run (launchd): the same run, a dated copy in 08-audit/verify/,
03-pipelines/verify/cli.py:110:        print(f"{k:<18} {v['state']:<12} code {v['digest']}  {v['reason']}")
03-pipelines/verify/cli.py:136:        return astra.assemble(root, rows, index.digest_of_outputs(root))
03-pipelines/verify/cli.py:181:    g.add_argument("--post-card", action="store_true", help="post one card to #agent-inbox")
03-pipelines/ops/PIPELINE.md:3:The nine scheduled jobs (SPEC 3.6). Each is a launchd job `com.zs.zab.engine.<name>` that runs
03-pipelines/ops/PIPELINE.md:12:    bin/engine ops render                            # write plist templates to 02-stack/launchd/ and lint them
03-pipelines/ops/PIPELINE.md:24:| inbox | every 30 min, 07:00-22:00 | 2 h | `gate ingest`, then `intel inbox` only when the inbox changed |
03-pipelines/ops/PIPELINE.md:25:| measure | daily 21:00 | 24 h | `measure run --due` |
03-pipelines/ops/PIPELINE.md:26:| intel | Sunday 18:00 | 36 h | `intel run` |
03-pipelines/ops/PIPELINE.md:29:| digest | Friday 15:00 | 48 h | `digest build --post` |
03-pipelines/ops/PIPELINE.md:38:| 3 quiet | `ops/runner.py quiet_check` | `data/inbox.txt` hash, `assets/raw/` listing | steps that need work are skipped when there is none; no model call | engine | none |
03-pipelines/ops/PIPELINE.md:54:- Interval jobs get one calendar trigger per slot (31 for inbox), so a sleep never skips the schedule.
03-pipelines/ops/PIPELINE.md:57:  done and starts at the first unfinished one. A changed input (for example a new inbox hash) reruns that step.
03-pipelines/ops/PIPELINE.md:59:- Alerts, plist calls and children all use `envsafe.tool_env()`. The aeo job runs `aeo track --record`; the digest job runs
03-pipelines/ops/PIPELINE.md:60:  `digest build --post`.
03-pipelines/ops/PIPELINE.md:68:`bin/engine test --only ops` passes; `plutil -lint 02-stack/launchd/*.plist` passes;
03-pipelines/gate/spend.py:6:    approval bound to the digest of the exact vendor, unit, amount, purpose and package. Devin only.
03-pipelines/gate/spend.py:85:                sinks.write_spend(store, approval_id=None, digest=None, detail={"vendor": vendor, "unit": unit,
03-pipelines/gate/spend.py:116:        out["digest"] = dec.digest
03-pipelines/gate/spend.py:127:            sinks.write_spend(store, approval_id=dec.approval_id, digest=dec.digest,
03-pipelines/gate/spend.py:131:                         {"approval_id": dec.approval_id, "digest": dec.digest, "spend_id": row["id"], "vendor": vendor,
03-pipelines/_lib/tests/test_data.py:159:    def test_approval_digest_must_be_full_sha256(self):
03-pipelines/_lib/tests/test_data.py:160:        row = {"gate": "post", "digest": "abcdef012345", "approver": "alex", "carrier": "slack_thread",
03-pipelines/_lib/tests/test_data.py:165:        self.assertTrue(self.store.append("approvals", {**row, "digest": "a" * 64}).written)
03-pipelines/measure/replay/generate.py:3:    python3 03-pipelines/measure/replay/generate.py
03-pipelines/measure/cli.py:1:"""engine measure: import platform numbers, close the windows, check the data. See PIPELINE.md."""
03-pipelines/measure/cli.py:13:    sub = parser.add_subparsers(dest="measure_cmd", metavar="<command>")
03-pipelines/measure/cli.py:46:        from measure.windows import parse_ts
03-pipelines/measure/cli.py:59:        from measure import replay
03-pipelines/measure/cli.py:60:        with runlog.run("measure", "import-replay", store=store, rehearsal=True) as h:
03-pipelines/measure/cli.py:72:    from measure import store as mstore
03-pipelines/measure/cli.py:73:    from measure.parsers import parse_file
03-pipelines/measure/cli.py:77:    with runlog.run("measure", "import", store=store, rehearsal=args.rehearsal) as h:
03-pipelines/measure/cli.py:86:    from measure import store as mstore
03-pipelines/measure/cli.py:94:    from measure import store as mstore
03-pipelines/measure/cli.py:107:    from measure.verify import run_h1
03-pipelines/gate/core.py:8:  1. envelope: built from the bytes on disk now, never from a digest a caller supplied
03-pipelines/gate/core.py:9:  2. registration: this exact digest was registered, and it is the newest version of its target
03-pipelines/gate/core.py:11:  4. approval row: gate, target, destination and digest match; status active; not expired
03-pipelines/gate/core.py:16:     `approve <digest>` with no later reject or revoke in the thread
03-pipelines/gate/core.py:41:    digest: str | None = None
03-pipelines/gate/core.py:51:        return env_mod.short(self.digest) if self.digest else None
03-pipelines/gate/core.py:54:        return {"allowed": self.allowed, "action": self.action, "digest": self.digest, "short": self.short,
03-pipelines/gate/core.py:85:    if apr["digest"] != d:
03-pipelines/gate/core.py:86:        why.append(f"approval {aid} is bound to a different digest")
03-pipelines/gate/core.py:108:        if rec["detail"].get("digest") != d or rec["actor"] != apr["approver"]:
03-pipelines/gate/core.py:117:            why.append("no review card is recorded for this digest")
03-pipelines/gate/core.py:119:            why.append("approval evidence is not from this digest's review card thread")
03-pipelines/gate/core.py:154:        d = env_mod.digest(envelope)
03-pipelines/gate/core.py:160:    dec = Decision(False, action, [], digest=d, envelope=envelope, dry_run=not consume)
03-pipelines/gate/core.py:175:        reg = ledger.registration_for_digest(store, d, rehearsal)
03-pipelines/gate/core.py:185:            if env_mod.digest(reg["detail"]["envelope"]) != d:
03-pipelines/gate/core.py:186:                why.append("registered envelope does not hash to its digest: registry row was altered")
03-pipelines/gate/core.py:187:            if latest is not None and latest["detail"]["digest"] != d:
03-pipelines/gate/core.py:208:        cands = sorted(ledger.approvals_for_digest(store, d, rehearsal), key=lambda r: r["approved_at"])
03-pipelines/gate/core.py:250:                 {"allowed": dec.allowed, "action": dec.action, "digest": dec.digest, "approval_id": dec.approval_id,
03-pipelines/_lib/tests/test_manifest.py:37:                    "higgsfield", "ai_generated", "rights", "content_digest"):
03-pipelines/learn/verify.py:47:    # 1 order: business measures lead, asset counts come last
03-pipelines/learn/verify.py:54:    checks.append(_check("leads with BRIEF section 8 measures", ok and first_ok and lead[:5] == list(BRIEF8_FIRST[:5]) and "prod_assets" not in first_page,
03-pipelines/learn/cli.py:27:    p = sub.add_parser("dashboard", help="write dashboard.html and dashboard.json (business measures first, rehearsal view labelled)")
03-pipelines/learn/cli.py:51:        from measure.windows import parse_ts
03-pipelines/learn/cli.py:129:    from measure.verify import run_h1
03-pipelines/digest/slack.py:1:"""Post the digest card to #agent-inbox (an internal channel that needs no approval) and keep the receipt.
03-pipelines/digest/slack.py:3:`zs-slack inbox "<msg>"` prints `posted ts=<ts>` on success and exits 1 with `zs-slack error: <why>` otherwise.
03-pipelines/digest/slack.py:26:    lines = [f'Weekly intel digest, week of {d["week_of"]}']
03-pipelines/digest/slack.py:35:        lines.append("Waiting on a person: approve the creator watchlist by replying 'approve <digest>' in the thread of the watchlist card in #agent-inbox.")
03-pipelines/digest/slack.py:36:    lines.append(f"Open: {out_dir}/digest.html")
03-pipelines/digest/slack.py:41:    p = subprocess.run([ZS_SLACK, "inbox", text], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
03-pipelines/digest/slack.py:49:    digest_sha = hashlib.sha256((out_dir / "digest.md").read_bytes()).hexdigest() if (out_dir / "digest.md").exists() else None
03-pipelines/digest/slack.py:53:        if prev.get("ok") and prev.get("digest_md_sha256") == digest_sha:
03-pipelines/digest/slack.py:57:    receipt = {"channel": "agent-inbox", "command": "zs-slack inbox <card text>", "ok": code == 0 and bool(m), "ts": m.group(1) if m else None,
03-pipelines/digest/slack.py:58:               "response": out[:300], "text": text, "text_sha256": hashlib.sha256(text.encode()).hexdigest(), "digest_md_sha256": digest_sha,
03-pipelines/intel/seeds.json:63:   "https://techcrunch.com/category/artificial-intelligence/feed/"
03-pipelines/intel/seeds.json:67:   "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml"
03-pipelines/judge/tests/test_p10_review.py:19:    return hashlib.sha256(p.read_bytes()).hexdigest()
03-pipelines/gate/__init__.py:1:"""Approval gate: envelope digest, human identity, ledger, authorize, sinks, spend, scan."""
03-pipelines/learn/PIPELINE.md:24:| 6 dashboard | `learn/dashboard.py` | the data files, `06-templates/dashboard` | `dashboard.html` (business measures first, rehearsal view labelled, production counts last) and `dashboard.json` (each figure with its SQL) | engine | none |
03-pipelines/learn/PIPELINE.md:30:- Business measures (paid pilots, accepted work, cash collected, booked calls, citations on the 20 target prompts) lead the page. Asset counts come last.
03-pipelines/verify/tests/test_verify.py:247:    def test_digest_moves_with_one_byte_and_not_with_order(self):
03-pipelines/verify/tests/test_verify.py:250:        self.assertNotEqual(index.o_digest(e), index.o_digest(e2))
03-pipelines/verify/tests/test_verify.py:251:        self.assertEqual(index.o_digest(e), index.o_digest(list(reversed(e))))
03-pipelines/verify/tests/test_verify.py:253:    def test_the_index_files_are_not_part_of_the_digest(self):
03-pipelines/verify/tests/test_verify.py:254:        d1 = index.digest_of_outputs(self.root)
03-pipelines/verify/tests/test_verify.py:256:        self.assertEqual(d1, index.digest_of_outputs(self.root))
03-pipelines/verify/tests/test_verify.py:275:        self.digest = decisions.digest_for(self.root, spec)
03-pipelines/verify/tests/test_verify.py:282:        m = {"ts": "100.2", "user": self.devin, "text": text or f"approve {self.digest}", "subtype": None}
03-pipelines/verify/tests/test_verify.py:295:            "stranger": self.msg(user="U0NOTLISTED"), "wrong digest": self.msg(text="approve 000000000000"),
03-pipelines/verify/tests/test_verify.py:296:            "extra words": self.msg(text=f"approve {self.digest} and also delete everything"), "reject": self.msg(text=f"reject {self.digest}"),
03-pipelines/verify/tests/test_verify.py:312:        row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
03-pipelines/verify/tests/test_verify.py:321:        dg = decisions.digest_for(self.root, spec)
03-pipelines/learn/spotcheck.py:193:    ordered = sorted(sql_rows, key=lambda r: (not r["page"], hashlib.sha256((SEED + r["id"]).encode()).hexdigest()))
03-pipelines/learn/lift.py:16:from measure.definitions import LIFT_METRICS
03-pipelines/gate/actions.py:63:            ledger.audit(store, f"{action}.started", "gate", env_mod.short(env_mod.digest(env)),
03-pipelines/gate/actions.py:69:                entry = sinks.write(store, action, approval_id=dec.approval_id, digest=dec.digest, files=pairs,
03-pipelines/gate/actions.py:72:                                   {"approval_id": dec.approval_id, "digest": dec.digest, "approver": dec.approver,
03-pipelines/gate/actions.py:77:                           "digest": dec.digest, "inert": True}
03-pipelines/stills/broll.py:335:    return hashlib.sha256(prompt.encode("utf-8")).hexdigest()
03-pipelines/stills/broll.py:655:           "measured_credits": (round(before - after, 4) if before is not None and after is not None else None),
03-pipelines/stills/broll.py:656:           "note": ("measured_credits is the CLI balance drop. Other sessions share the account, so a drop larger than the "
03-pipelines/digest/cli.py:1:"""engine digest: build the weekly digest from intel rows and post the card to #agent-inbox. See PIPELINE.md."""
03-pipelines/digest/cli.py:8:SUMMARY = "build the weekly intel digest (markdown and html), rank ideas, post the card to #agent-inbox"
03-pipelines/digest/cli.py:12:    sub = parser.add_subparsers(dest="digest_cmd", metavar="<command>")
03-pipelines/digest/cli.py:14:    p = sub.add_parser("build", help="select, judge and write digest.md, digest.html, digest.json and the ranked ideas")
03-pipelines/digest/cli.py:15:    p.add_argument("--out", help="output folder (default 07-outputs/acceptance-01/intel)")
03-pipelines/digest/cli.py:21:    p.add_argument("--post", action="store_true", help="post the card to #agent-inbox after a clean build and record the receipt")
03-pipelines/digest/cli.py:25:    p = sub.add_parser("post", help="post the card for the digest already in the output folder")
03-pipelines/digest/cli.py:35:    return Path(args.out) if getattr(args, "out", None) else paths.engine_root() / "07-outputs" / "acceptance-01" / "intel"
03-pipelines/digest/cli.py:39:    from digest import build, slack
03-pipelines/digest/cli.py:51:            print("not posting: the digest does not meet its counts")
03-pipelines/digest/cli.py:54:            print(f'[4/4] slack #agent-inbox: ok={r["ok"]} ts={r.get("ts")}' + (f' ({r["skipped"]})' if r.get("skipped") else ""))
03-pipelines/digest/cli.py:62:    from digest import slack
03-pipelines/digest/cli.py:64:    d = json.loads((out / "digest.json").read_text(encoding="utf-8"))
03-pipelines/verify/decisions.py:14:  * reads exactly `approve <digest>` where the digest is the 12 hex of this record's id, rows and the SHA-256 of every
03-pipelines/verify/decisions.py:77:    {"id": "B3-gate-approval", "rubric": ["B3"], "carrier": "gate ledger (data/approvals.jsonl, Slack thread in #agent-inbox)",
03-pipelines/verify/decisions.py:83:    {"id": "E2-claims-tick", "rubric": ["E2"], "carrier": "engine product tick (Slack thread in #agent-inbox)",
03-pipelines/verify/decisions.py:85:     "how": "bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply"},
03-pipelines/verify/decisions.py:86:    {"id": "C1-watchlist-approval", "rubric": ["C1"], "carrier": "engine intel watchlist approve (Slack thread)",
03-pipelines/verify/decisions.py:88:     "how": "reply `approve <digest>` in the card thread; bin/engine intel watchlist approve"},
03-pipelines/verify/decisions.py:92:def digest_for(root: Path, rec: dict) -> str:
03-pipelines/verify/decisions.py:130:    digest = digest_for(root, spec)
03-pipelines/verify/decisions.py:131:    if row.get("digest") != digest:
03-pipelines/verify/decisions.py:132:        return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
03-pipelines/verify/decisions.py:137:    ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
03-pipelines/verify/decisions.py:147:    """id -> {state: recorded|outstanding|unverified|invalid, reason, digest}. `offline` skips Slack (tests, no network)."""
03-pipelines/verify/decisions.py:152:        digest = digest_for(root, spec)
03-pipelines/verify/decisions.py:155:            out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
03-pipelines/verify/decisions.py:159:            out[spec["id"]] = {"state": "unverified", "reason": "offline: not re-read from Slack", "digest": digest}
03-pipelines/verify/decisions.py:163:            out[spec["id"]] = {"state": "recorded", "reason": why, "digest": digest, "person": row.get("person")}
03-pipelines/verify/decisions.py:166:            out[spec["id"]] = {"state": state, "reason": why, "digest": digest}
03-pipelines/verify/decisions.py:188:    digest = digest_for(root, spec)
03-pipelines/verify/decisions.py:190:    if parsed != ("approve", digest):
03-pipelines/verify/decisions.py:191:        raise ValueError(f"refused: the reply must read exactly 'approve {digest}'")
03-pipelines/verify/decisions.py:192:    row = {"kind": "recorded", "id": rec_id, "rubric": spec["rubric"], "digest": digest, "person": author.person,
03-pipelines/verify/decisions.py:205:    """Read the card thread and record every valid human reply `approve <digest>` found there. Returns the ids recorded."""
03-pipelines/verify/decisions.py:223:        digest = digest_for(root, spec)
03-pipelines/verify/decisions.py:226:            if digest in text.lower():
03-pipelines/verify/decisions.py:257:    c1 = base / "intel" / "c1-waiting.json"
03-pipelines/verify/decisions.py:261:            out.append({"kind": "outstanding", "id": "intel:C1-watchlist", "rubric": ["C1"], "source": c1.relative_to(root).as_posix(),
03-pipelines/verify/decisions.py:284:                     "what": spec["what"], "how": f"reply exactly `approve {s['digest']}` in the card thread (#agent-inbox)",
03-pipelines/verify/decisions.py:285:                     "digest": s["digest"], "files": {rel: (sha256_file(root / rel) if (root / rel).is_file() else "missing")
03-pipelines/verify/decisions.py:302:        lines.append(f"{spec['id']} ({', '.join(spec['rubric'])}; by {'/'.join(spec['who'])}): {spec['what']}  code: {st[spec['id']]['digest']}")
03-pipelines/verify/decisions.py:307:    """Post one consolidated card to #agent-inbox (an internal channel) and store its ts in the log."""
03-pipelines/verify/decisions.py:310:    p = subprocess.run([str(Path.home() / "bin" / "zs-slack"), "inbox", text], capture_output=True, text=True, timeout=60,
03-pipelines/learn/review.py:12:from measure.definitions import LIFT_METRICS, UNAVAILABLE
03-pipelines/learn/review.py:13:from measure.normalise import display
03-pipelines/learn/tests/test_learn.py:17:from measure import replay
03-pipelines/learn/tests/test_learn.py:209:    def test_dashboard_json_leads_with_the_brief_measures(self):
03-pipelines/learn/tests/test_learn.py:283:        self.assertIn("leads with BRIEF section 8 measures", bad["failed"])
03-pipelines/learn/tests/test_learn.py:292:        from measure import store as mstore
03-pipelines/intel/planted.py:3:every fake must not be an outlier. Written to 07-outputs/acceptance-01/intel/planted-test.json."""
03-pipelines/learn/dashboard.py:20:from measure import business, store as mstore
03-pipelines/learn/dashboard.py:21:from measure.definitions import UNAVAILABLE
03-pipelines/learn/dashboard.py:141:    # 1 business measures -----------------------------------------------------------------------------
03-pipelines/learn/dashboard.py:233:    return ('<section id="business"><h2><span class="n">1</span> Business measures</h2>'
03-pipelines/learn/dashboard.py:234:            '<p class="lede">The five measures from BRIEF section 8. They lead because the engine is judged on whether a paid pilot followed, not on how much it made.</p>'
03-pipelines/learn/dashboard.py:305:            '<p class="lede">Capacity, not success. A high count here with a flat business measure above means the machine is making things nobody buys because of.</p>'
03-pipelines/learn/dashboard.py:339:    page = (tpl.replace("/*__FONTS__*/", _font_css(root)).replace("__TITLE__", "Weekly measures")
03-pipelines/learn/dashboard.py:340:            .replace("__EYEBROW__", "Marketing engine, weekly measures, " + now.strftime("%Y-%m-%d"))
03-pipelines/learn/dashboard.py:341:            .replace("__LEDE__", "Business measures first. Production counts last, because making assets is capacity, not success. A number the engine does not know reads unavailable, never 0.")
03-pipelines/intel/approval.py:4:  1. `watchlist request`  posts a card to Slack #agent-inbox that lists the creators (handle, channel id) and a
03-pipelines/intel/approval.py:5:     12-hex list digest. The card's ts is recorded in data/watchlist-approval-request.json.
03-pipelines/intel/approval.py:6:  2. A person in 05-brand/people.json replies `approve <digest>` in that thread (a human Slack ID, unedited).
03-pipelines/intel/approval.py:7:  3. `watchlist approve`  reads the thread from Slack, checks the author with gate.identity, checks the digest,
03-pipelines/intel/approval.py:10:`--by` and `--ref` are gone: a typed name proves nothing. The digest binds the approval to the exact channel IDs,
03-pipelines/intel/approval.py:35:def list_digest(entries: list[dict]) -> str:
03-pipelines/intel/approval.py:38:    return hashlib.sha256(json.dumps(pairs, separators=(",", ":")).encode()).hexdigest()[:12]
03-pipelines/intel/approval.py:55:def card_text(entries: list[dict], digest: str, missing: list[str]) -> str:
03-pipelines/intel/approval.py:61:    lines.append(f"To approve this exact list, reply in this thread: approve {digest}")
03-pipelines/intel/approval.py:62:    lines.append(f"To refuse: reject {digest}. Only a person named in people.json counts.")
03-pipelines/intel/approval.py:66:def post_request(entries: list[dict], digest: str, missing: list[str], *, poster=None, root: Path | None = None) -> dict:
03-pipelines/intel/approval.py:67:    text = card_text(entries, digest, missing)
03-pipelines/intel/approval.py:69:        p = subprocess.run([ZS_SLACK, "inbox", text], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
03-pipelines/intel/approval.py:75:        raise RuntimeError("the approval card was not posted to #agent-inbox")
03-pipelines/intel/approval.py:78:    rec = {"digest": digest, "channel": people["carriers"]["slack_thread"]["channel_ids"][0], "ts": ts,
03-pipelines/intel/approval.py:110:    want = req["digest"]
03-pipelines/intel/approval.py:126:                        "text_sha256": hashlib.sha256(str(m.get("text", "")).encode()).hexdigest()}
03-pipelines/intel/approval.py:147:                     "approval_list_hash": req["digest"], "approved_channel_id": d["channel_id"],
03-pipelines/intel/approval.py:149:            idempotency_key=f"crt-approve:{r['id']}:{req['digest']}")
03-pipelines/verify/codegate.py:174:    digest, files = core_sha(root)
03-pipelines/verify/codegate.py:176:    rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
03-pipelines/intel/rules.py:1:"""Pure intel rules (no network, no clock, no files). Tested in tests/test_intel_rules.py.
03-pipelines/intel/rules.py:3:Outlier score (SPEC P1, 00-research/intel.md section 6)
03-pipelines/intel/rules.py:253:    """How much a term grew: (recent + 1) / (prior + 1), `prior` being the measured weekly average (may be fractional). None when there is too little to call it rising."""
03-pipelines/intel/__init__.py:3:Package layout (import as `intel.<module>`; 03-pipelines is on sys.path)
03-pipelines/intel/__init__.py:9:  inbox      human drops (links, handles, thoughts) filed as typed rows or held for a person
03-pipelines/intel/__init__.py:10:  cli        `engine intel ...`
03-pipelines/intel/__init__.py:13:VERSION = "intel-v1.0.0"
03-pipelines/_lib/secrets_scan.py:22:# (fractional pixel sizes such as 6.8292824074074066) are measurements.
03-pipelines/digest/__init__.py:1:"""Weekly intel digest (P03): five outliers, five signals, five rising keywords, three AEO changes, ten ranked ideas."""
03-pipelines/digest/__init__.py:2:VERSION = "digest-v1.0.0"
03-pipelines/intel/inbox.py:1:"""Inbox router: files what a person drops into data/inbox.txt (one item per line) into the right table.
03-pipelines/intel/inbox.py:5:Slack #agent-inbox is read by a person (or a later package); this router reads the text file.
03-pipelines/intel/inbox.py:39:def route(lines: list[str], store, *, handle, runner=None, rehearsal: bool = False, person: str = "inbox", fetch=None) -> dict:
03-pipelines/intel/inbox.py:42:    got = judge.jev_choose(texts, KINDS, "What kind of item did a teammate drop into the inbox?", handle=handle,
03-pipelines/intel/inbox.py:43:                           step="inbox-route", runner=runner) if texts else {}
03-pipelines/intel/inbox.py:52:        key = "inbox:" + hashlib.sha256(it["raw"].encode()).hexdigest()[:16]
03-pipelines/intel/inbox.py:66:                                          "why_follow": "dropped in the inbox", "added_by": person, "status": "proposed",
03-pipelines/intel/inbox.py:79:                                  step="inbox-hook-type", runner=runner).get("h")
03-pipelines/intel/inbox.py:81:                                       "source_url": url or "internal:inbox", "rights_note": "Typed or pasted by a teammate; internal study only."},
03-pipelines/intel/inbox.py:86:                                       "source_url": url or "internal:inbox", "rights_note": "Idea typed by a teammate."},
03-pipelines/intel/cli.py:1:"""engine intel: outlier scan, hooks, signals, trends and keywords (P03). See PIPELINE.md."""
03-pipelines/intel/cli.py:13:    sub = parser.add_subparsers(dest="intel_cmd", metavar="<command>")
03-pipelines/intel/cli.py:16:    p.add_argument("--out", help="output folder (default 07-outputs/acceptance-01/intel)")
03-pipelines/intel/cli.py:43:                   help="request posts the card to #agent-inbox; approve reads the Slack thread and applies a person's reply")
03-pipelines/intel/cli.py:47:    p = sub.add_parser("inbox", help="file items from data/inbox.txt (creators, links, hooks, ideas)")
03-pipelines/intel/cli.py:50:    p.set_defaults(func=cmd_inbox)
03-pipelines/intel/cli.py:61:    return Path(args.out) if getattr(args, "out", None) else _root() / "07-outputs" / "acceptance-01" / "intel"
03-pipelines/intel/cli.py:65:    from intel import runner
03-pipelines/intel/cli.py:78:    from intel import planted
03-pipelines/intel/cli.py:102:    doc["outliers"]["snapshots"] = len(o)                       # one row per post per measurement day
03-pipelines/intel/cli.py:141:    from intel import approval
03-pipelines/intel/cli.py:156:        digest = approval.list_digest(entries)
03-pipelines/intel/cli.py:157:        rec = approval.post_request(entries, digest, missing, poster=poster)
03-pipelines/intel/cli.py:159:        print(f"posted the approval card (ts {rec['ts']}); a person replies `approve {digest}` in that thread")
03-pipelines/intel/cli.py:163:        print("refused: no approval request on record; run `engine intel watchlist request` first", file=sys.stderr)
03-pipelines/intel/cli.py:172:    if approval.list_digest(entries) != req["digest"] or len(entries) != len(req["handles"]):
03-pipelines/intel/cli.py:177:    print(f"approved {n} creators by {got['person']} (Slack thread reply ts {got['ts']}, list {req['digest']})")
03-pipelines/intel/cli.py:182:    out = _root() / "07-outputs" / "acceptance-01" / "intel"
03-pipelines/intel/cli.py:186:           "human_step": "reply `approve %s` in the Slack #agent-inbox thread (card ts %s)" % (req["digest"], req["ts"]),
03-pipelines/intel/cli.py:187:           "creators_in_list": n, "creators_without_channel_id": missing, "list_digest": req["digest"],
03-pipelines/intel/cli.py:189:           "approve_command": "bin/engine intel watchlist approve   (reads the thread; takes no --by and no --ref)",
03-pipelines/intel/cli.py:190:           "proposal": "07-outputs/acceptance-01/intel/watchlist-proposal.md",
03-pipelines/intel/cli.py:199:def cmd_inbox(args) -> int:
03-pipelines/intel/cli.py:202:    from intel import inbox
03-pipelines/intel/cli.py:203:    f = Path(args.file) if args.file else _root() / "data" / "inbox.txt"
03-pipelines/intel/cli.py:205:        print(f"{f}: no inbox file; nothing to file")
03-pipelines/intel/cli.py:208:    with runlog.run("intel", "inbox", store=store, rehearsal=args.rehearsal) as h:
03-pipelines/intel/cli.py:209:        from intel import sources
03-pipelines/intel/cli.py:210:        res = inbox.route(f.read_text(encoding="utf-8").splitlines(), store, handle=h, rehearsal=args.rehearsal, fetch=sources.http_get)
03-pipelines/learn/join.py:13:from measure import store as mstore
03-pipelines/learn/join.py:14:from measure.definitions import WINDOWS, duration_band
03-pipelines/learn/join.py:15:from measure.windows import parse_ts
03-pipelines/digest/PIPELINE.md:1:# digest
03-pipelines/digest/PIPELINE.md:3:The weekly digest: 5 outliers (hook and why), 5 signals, 5 rising keywords, 3 AEO changes and 10 ranked ideas,
03-pipelines/digest/PIPELINE.md:4:as markdown and HTML, plus a card in #agent-inbox (P03, SPEC C4).
03-pipelines/digest/PIPELINE.md:8:    bin/engine digest build [--out DIR] [--now ISO] [--rehearsal] [--from-rehearsal] [--skip-models] [--reuse-ideas] [--post] [--repost]
03-pipelines/digest/PIPELINE.md:9:    bin/engine digest post [--out DIR] [--repost]     # post the card for the digest already built
03-pipelines/digest/PIPELINE.md:11:Output folder defaults to `07-outputs/acceptance-01/intel/`: `digest.md`, `digest.html`, `digest.json`, `ideas.json`,
03-pipelines/digest/PIPELINE.md:12:`digest-rights.json`, `digest-manifest.json`, `slack-receipt.json`.
03-pipelines/digest/PIPELINE.md:18:| 1 read | `_lib.data.Store` | live intel tables | candidate outliers, signals, keywords, checks | digest | none |
03-pipelines/digest/PIPELINE.md:19:| 2 relevance | Jev | titles | core, adjacent or off per item | digest | none |
03-pipelines/digest/PIPELINE.md:20:| 3 select | `digest/choose.py` (pure code) | candidates and relevance | one outlier per creator with a why; promoted trends first; rising keywords | digest | none |
03-pipelines/digest/PIPELINE.md:21:| 4 aeo | Claude Sonnet | AEO headlines and site facts | 3 changes with what it means for us | digest | none |
03-pipelines/digest/PIPELINE.md:22:| 5 ideas | Claude Opus generates, code vets, Jev gates | evidence block | 10 ranked ideas, at most 3 per pillar, each citing evidence keys | digest | none |
03-pipelines/digest/PIPELINE.md:23:| 6 write | `digest/render.py` | the chosen sets | `digest.md`, escaped self-contained `digest.html` | digest | none |
03-pipelines/digest/PIPELINE.md:24:| 7 post | `~/bin/zs-slack inbox` | the digest | `slack-receipt.json` with `posted ts=` | digest | none (internal channel) |
03-pipelines/digest/PIPELINE.md:30:- Only https links; every link is listed in `digest.json` for `engine links check`.
03-pipelines/digest/PIPELINE.md:31:- Posting is idempotent on the sha256 of `digest.md`; `--repost` forces another post.
03-pipelines/digest/PIPELINE.md:36:`bin/engine digest build --post` exits 0 with counts 5/5/5/3/10, `slack-receipt.json` has `ok: true` and a `ts`, and
03-pipelines/verify/index.py:9:`score.json` is not linked (it holds this index's result); `manifest.json` carries `o_digest`, the digest of O.
03-pipelines/verify/index.py:28:GROUP_ORDER = ["day01", "product", "stills", "week", "calendar", "intel", "aeo", "email", "learning"]
03-pipelines/verify/index.py:67:def o_digest(entries: list[dict]) -> str:
03-pipelines/verify/index.py:71:def digest_of_outputs(root: Path) -> str:
03-pipelines/verify/index.py:72:    """The digest the Astra scorecard and the HG8 second pass compare: O without the index files."""
03-pipelines/verify/index.py:74:    return o_digest([entry(O, p) for p in o_files(O)])
03-pipelines/verify/index.py:125:def render(O: Path, files: list[dict], evidence: list[dict], digest: str, summary: dict | None, waiting: list[dict]) -> str:
03-pipelines/verify/index.py:135:    tiles = [(str(len(files)), "output files"), (_fmt(sum(e["bytes"] for e in files)), "total size"), (digest[:12], "outputs digest")]
03-pipelines/verify/index.py:162:    parts.append(f"<p style=\"margin-top:40px;font-size:12px;color:var(--muted)\">Outputs digest <code>{digest}</code>. "
03-pipelines/verify/index.py:172:    digest = o_digest(files)
03-pipelines/verify/index.py:193:                "o_digest": digest, "file_count": len(files), "files": files, "evidence": evidence,
03-pipelines/verify/index.py:196:    atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
03-pipelines/verify/index.py:261:    if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
03-pipelines/verify/index.py:262:        res["bad"].append("o_digest in the manifest is stale")
03-pipelines/digest/compose.py:1:"""Model steps of the digest: niche relevance (Jev), AEO picks (Sonnet 5.5), ideas (Opus 5.5 then Jev gates) and the
03-pipelines/digest/compose.py:9:from intel import judge, rules, sanitize
03-pipelines/digest/compose.py:11:from digest import choose
03-pipelines/digest/compose.py:13:PIPE = "digest"
03-pipelines/digest/compose.py:37:            "cite web pages, or in what a site needs so they cite it: a product change, a policy, or a study with a measured "
03-pipelines/digest/compose.py:147:    """How the page words the rise, so prose and list agree. Counts are the measured ones."""
03-pipelines/digest/compose.py:176:        "You are the editor of a weekly intel note read on a phone by a three-person team that builds an AI business in "
03-pipelines/gate/ledger.py:61:def registration_for_digest(store: Store, digest: str, rehearsal: bool) -> dict | None:
03-pipelines/gate/ledger.py:64:        if r["detail"].get("digest") == digest:
03-pipelines/gate/ledger.py:70:    """Registrations whose digest starts with the prefix, one per digest."""
03-pipelines/gate/ledger.py:73:        d = r["detail"]["digest"]
03-pipelines/gate/ledger.py:79:def card_for(store: Store, digest: str, rehearsal: bool) -> dict | None:
03-pipelines/gate/ledger.py:82:        if r["detail"].get("digest") == digest:
03-pipelines/gate/ledger.py:90:    A different digest for the same target supersedes the old one: outstanding approvals of the old
03-pipelines/gate/ledger.py:91:    digest are voided in the same step (SPEC 4.2: a changed byte expires outstanding decisions)."""
03-pipelines/gate/ledger.py:92:    d = env_mod.digest(envelope)
03-pipelines/gate/ledger.py:95:        if prev is not None and prev["detail"]["digest"] == d:
03-pipelines/gate/ledger.py:99:            superseded = prev["detail"]["digest"]
03-pipelines/gate/ledger.py:103:                  {"old_digest": superseded, "new_digest": d, "target_ref": envelope["target_ref"],
03-pipelines/gate/ledger.py:107:                    {"digest": d, "short": env_mod.short(d), "target_ref": envelope["target_ref"],
03-pipelines/gate/ledger.py:109:                     "supersedes_digest": superseded}, rehearsal=rehearsal)
03-pipelines/gate/ledger.py:113:def record_card(store: Store, digest: str, *, carrier: str, channel: str, ts: str, rehearsal: bool = False) -> dict:
03-pipelines/gate/ledger.py:114:    """The review card that humans reply to. One card per digest; a second card for another digest on the same
03-pipelines/gate/ledger.py:119:            if c["carrier"] == carrier and c["channel"] == channel and c["ts"] == ts and c["digest"] != digest:
03-pipelines/gate/ledger.py:120:                raise ValueError("this card thread already belongs to another digest")
03-pipelines/gate/ledger.py:121:        return audit(store, "card.posted", "gate", env_mod.short(digest),
03-pipelines/gate/ledger.py:122:                     {"digest": digest, "carrier": carrier, "channel": channel, "ts": ts}, rehearsal=rehearsal)
03-pipelines/gate/ledger.py:142:def approvals_for_digest(store: Store, digest: str, rehearsal: bool) -> list[dict]:
03-pipelines/gate/ledger.py:143:    return [r for r in current_approvals(store, rehearsal) if r["digest"] == digest and r["decision"] == "approve"]
03-pipelines/gate/ledger.py:157:    audit(store, audit_action, "gate", env_mod.short(row["digest"]),
03-pipelines/gate/ledger.py:163:def void_approvals(store: Store, digest: str, *, reason: str, rehearsal: bool) -> list[str]:
03-pipelines/gate/ledger.py:166:        for r in approvals_for_digest(store, digest, rehearsal):
03-pipelines/gate/ledger.py:212:    d = reg["detail"]["digest"]
03-pipelines/gate/ledger.py:215:    if latest is None or latest["detail"]["digest"] != d:
03-pipelines/gate/ledger.py:239:    base = {"gate": env["gate"], "digest": d, "approver": person, "carrier": carrier,
03-pipelines/gate/ledger.py:246:                     if r["digest"] == d and r.get("decision") in ("reject", "revoke") and r["approved_at"] > _ts(decided_at)]
03-pipelines/gate/ledger.py:249:                              "this approve is out of date", digest=d)
03-pipelines/gate/ledger.py:255:                      {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence,
03-pipelines/gate/ledger.py:258:            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
03-pipelines/gate/ledger.py:263:                return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "replayed": True}
03-pipelines/gate/ledger.py:267:                      {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence, "voided": voided},
03-pipelines/gate/ledger.py:269:            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
03-pipelines/gate/ledger.py:274:            return {"status": "recorded", "verb": verb, "approval_id": prior["id"], "digest": d, "replayed": True}
03-pipelines/gate/ledger.py:275:        live = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "active"]
03-pipelines/gate/ledger.py:276:        used = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "consumed"]
03-pipelines/gate/ledger.py:278:            return refuse("nothing to revoke: no active approval" + (" (already used)" if used else ""), digest=d)
03-pipelines/gate/ledger.py:287:                  {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence, "revoked": revoked},
03-pipelines/gate/ledger.py:289:        return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "revoked": revoked}
03-pipelines/gate/ledger.py:311:    audit(store, "approval.consumed", "gate", env_mod.short(approval["digest"]),
03-pipelines/gate/ledger.py:334:            if a["detail"].get("digest") != r["digest"] or a["actor"] != r["approver"]:
03-pipelines/gate/ledger.py:335:                problems.append(f"approvals row {r['id']}: digest or approver differs from its audit row {a['id']}")
03-pipelines/gate/ledger.py:336:            if r.get("decision") == "approve" and not registration_for_digest(store, r["digest"], rehearsal):
03-pipelines/gate/ledger.py:337:                problems.append(f"approvals row {r['id']}: digest was never registered")
03-pipelines/digest/render.py:12:from intel import sanitize
03-pipelines/digest/render.py:80:    """Counts as measured, then what the score means, so the multiple can be checked by hand."""
03-pipelines/digest/render.py:96:    L.append(f'# Weekly intel, week of {d["week_of"]}: what to study, what to watch, what to film\n')
03-pipelines/digest/render.py:324:<title>Weekly intel, week of {esc(d["week_of"])}</title>
03-pipelines/digest/render.py:329:<div class="wrap"><header class="mast"><div class="label">ZS Agent Business &nbsp;/&nbsp; Weekly intel &nbsp;/&nbsp; {esc(d["week_of"])}</div>
03-pipelines/_lib/manifest.py:4:changed byte fails it, and so does an edit to the manifest itself (`content_digest`).
03-pipelines/_lib/manifest.py:159:        clash = sorted(set(self.extra) & (set(body) | {"content_digest"}))
03-pipelines/_lib/manifest.py:169:        body["content_digest"] = sha256_json({k: v for k, v in body.items() if k != "content_digest"})
03-pipelines/_lib/manifest.py:198:    digest = m.get("content_digest")
03-pipelines/_lib/manifest.py:199:    if digest is None:
03-pipelines/_lib/manifest.py:200:        problems.append({"kind": "manifest", "problem": "content_digest missing"})
03-pipelines/_lib/manifest.py:201:    elif sha256_json({k: v for k, v in m.items() if k != "content_digest"}) != digest:
03-pipelines/intel/watchlist.json:4: "note": "A person approves this list. The machine only proposes (rubric C1). A person replies `approve <digest>` in the Slack thread of the card that `engine intel watchlist request` posts; `engine intel watchlist approve` then reads that reply back. A typed name is not accepted.",
03-pipelines/intel/watchlist.json:22:   "why_follow": "Named in the intel brief; packages one idea per video and explains it in plain terms."
03-pipelines/intel/sources.py:1:"""Public data routes for the intel pipeline. Standard library only; the fetch function is injectable.
03-pipelines/digest/choose.py:1:"""Selection rules for the weekly digest. Pure functions over rows already in the store; no network, no models.
03-pipelines/digest/choose.py:3:Every item that reaches the digest keeps its source URL, so the link check can walk the finished page.
03-pipelines/digest/choose.py:10:from intel import rules, sanitize
03-pipelines/digest/choose.py:158:    measured: `prior` is the 21-day total (None on rows written before it was stored), `avg` the weekly average."""
03-pipelines/intel/judge.py:1:"""Model calls for the intel pipeline. Every call is logged to data/runs.jsonl (host, model, prompt hash).
03-pipelines/intel/judge.py:23:PROMPT_VERSIONS = {"label": "intel-label-v1", "topics": "intel-topics-v1", "ideas": "intel-ideas-v1",
03-pipelines/intel/judge.py:24:                   "hook-type": "intel-hook-type-v1", "idea-gates": "intel-idea-gates-v1"}
03-pipelines/intel/judge.py:58:               runner: JevRunner | None = None, chunk: int = JEV_CHUNK, pipeline: str = "intel") -> dict[str, dict]:
03-pipelines/intel/judge.py:106:                pipeline: str = "intel") -> Any:
03-pipelines/intel/judge.py:160:def generate_ideas(context: str, *, handle, runner=None, n: int = 16, pipeline: str = "intel") -> list[dict]:
03-pipelines/intel/judge.py:197:def jev_gate_ideas(ideas: list[dict], *, handle, runner: JevRunner | None = None, pipeline: str = "intel") -> list[dict]:
03-pipelines/digest/build.py:1:"""Build the weekly digest from the rows `engine intel run` wrote. Files are the interface: digest.json is the
03-pipelines/digest/build.py:2:structured record, digest.md and digest.html are what people read, ideas land in the `ideas` table."""
03-pipelines/digest/build.py:19:from intel import judge, rules, sanitize
03-pipelines/digest/build.py:20:from intel.runner import load_json
03-pipelines/digest/build.py:22:from digest import VERSION, choose, compose, render
03-pipelines/digest/build.py:48:    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]
03-pipelines/digest/build.py:52:    """Every outside URL the digest shows, with where it appears."""
03-pipelines/digest/build.py:132:            "policy_sha": sha(json.dumps({"prompts": judge.PROMPT_VERSIONS, "digest": VERSION, "gates": sorted(judge.IDEA_GATES)}, sort_keys=True))}
03-pipelines/digest/build.py:171:                      "digest_week": week}
03-pipelines/digest/build.py:187:    with runlog.run("digest", "build", store=store, rehearsal=cfg.rehearsal) as h:
03-pipelines/digest/build.py:230:        atomic_write_json(cfg.out_dir / "digest.json", d)
03-pipelines/digest/build.py:231:        atomic_write_text(cfg.out_dir / "digest.md", md)
03-pipelines/digest/build.py:232:        atomic_write_text(cfg.out_dir / "digest.html", page)
03-pipelines/digest/build.py:234:            inputs=[l["url"] for l in d["links"][:4]] + ["rows in data/*.jsonl written by engine intel run"],
03-pipelines/digest/build.py:235:            source="Rows written by `engine intel run` from public YouTube feeds, Hacker News counts, public blog feeds and our own site files",
03-pipelines/digest/build.py:240:        mf.write_rights_json(cfg.out_dir / "digest-rights.json", rights)
03-pipelines/digest/build.py:241:        mb = mf.ManifestBuilder("digest", cfg.out_dir, run_id=h.run_id, rights=rights, models=[judge.SONNET, judge.OPUS, judge.JEV_MODEL],
03-pipelines/digest/build.py:243:                                extra={"digest_version": VERSION, "week_of": week, "counts": d["counts"], "meets": d["meets"], "notes": notes,
03-pipelines/digest/build.py:245:        # inputs: the exact rows this digest was chosen from, and the intel run files it follows
03-pipelines/digest/build.py:255:            if (cfg.out_dir / n).exists() and cfg.out_dir.name == "intel":
03-pipelines/digest/build.py:256:                mb.add_input(cfg.out_dir / n, role="intel run file")
03-pipelines/digest/build.py:257:        for n in ("digest.json", "digest.md", "digest.html", "digest-rights.json"):
03-pipelines/digest/build.py:259:        mb.write("digest-manifest.json")
03-pipelines/digest/build.py:260:        log(f"[3/4] wrote {cfg.out_dir}/digest.md and digest.html")
03-pipelines/plan/cli.py:20:    p = sub.add_parser("brief", help="write the daily brief for one date (and post it to #agent-inbox with --post-card)")
03-pipelines/plan/cli.py:23:    p.add_argument("--post-card", action="store_true", help="post the brief to the internal #agent-inbox channel")
03-pipelines/digest/tests/test_digest_build.py:12:from digest import build, compose, render, slack
03-pipelines/digest/tests/test_digest_build.py:37:            {"key": "A2", "changed": "A study measured a 12 percent traffic drop.", "for_us": "No action for us yet.", "site_check": None},
03-pipelines/digest/tests/test_digest_build.py:99:        from digest import choose
03-pipelines/digest/tests/test_digest_build.py:106:        from digest import choose
03-pipelines/digest/tests/test_digest_build.py:138:            md = (cfg.out_dir / "digest.md").read_text()
03-pipelines/digest/tests/test_digest_build.py:139:            page = (cfg.out_dir / "digest.html").read_text()
03-pipelines/digest/tests/test_digest_build.py:144:            self.assertTrue((cfg.out_dir / "digest-manifest.json").exists())
03-pipelines/digest/tests/test_digest_build.py:192:            (out / "digest.md").write_text("x")
03-pipelines/digest/tests/test_digest_build.py:204:            self.assertIn(f"{out}/digest.html", sent[0])
03-pipelines/digest/tests/test_digest_build.py:214:            (out / "digest.md").write_text("x")
03-pipelines/digest/tests/test_digest_build.py:258:            md = (cfg.out_dir / "digest.md").read_text()
03-pipelines/digest/tests/test_digest_build.py:261:            self.assertIn("One confirmed change in how AI search", (cfg.out_dir / "digest.html").read_text())
03-pipelines/digest/tests/test_digest_build.py:274:        from digest import choose
03-pipelines/digest/tests/test_digest_build.py:281:        from digest import choose
03-pipelines/digest/tests/test_digest_build.py:286:    def test_daily_snapshots_do_not_crowd_the_digest(self):
03-pipelines/digest/tests/test_digest_build.py:301:    def test_rise_line_shows_measured_counts(self):
03-pipelines/digest/tests/test_digest_build.py:335:            man = json.loads((cfg.out_dir / "digest-manifest.json").read_text())
03-pipelines/stills/pixels.py:15:PAD = 6               # px of background ring measured around a text run
03-pipelines/gate/carriers.py:76:    that it still reads `approve <digest short>`, and that no later human `reject` or `revoke` for the same
03-pipelines/gate/carriers.py:77:    digest sits in the thread. Fails closed: any error, missing message or difference returns (False, reason).
03-pipelines/gate/carriers.py:79:    `evidence["expect"]` (set by the gate) carries the digest short the approval must name."""
03-pipelines/gate/carriers.py:103:            return False, f"the message in the thread does not read 'approve {want}' (it is not an approval of this digest)"
03-pipelines/digest/tests/test_digest_choose.py:7:from digest import choose
03-pipelines/stills/check.py:14:  contrast   text is visible, opaque enough, and at least 4.5:1 against the pixels behind it (CSS and measured)
03-pipelines/stills/check.py:168:            out.append(f"{name}: text {r['text']!r} measures {m['ratio']:.2f}:1 on the picture "
03-pipelines/stills/check.py:262:    return hashlib.sha256(t.encode("utf-8")).hexdigest()
03-pipelines/stills/check.py:408:def run_check(root: Path | None = None, *, jev: bool = True, measure: bool = True) -> dict:
03-pipelines/stills/check.py:409:    """`measure` turns on the checks that read the PNG pixels (contrast, OCR); the CLI always leaves it on."""
03-pipelines/stills/check.py:458:    if measure:
03-pipelines/stills/check.py:464:            cp.append(f"cannot measure the pixels: {exc}")
03-pipelines/stills/check.py:465:    gate(f"contrast (>= {MIN_CONTRAST}:1, CSS opacity and measured on the PNG)", cp)
03-pipelines/stills/check.py:475:    if measure:
03-pipelines/stills/PIPELINE.md:49:| contrast | 4.5:1 or better against the canvas in CSS (with opacity), and measured on the PNG pixels against the surrounding background |
03-pipelines/stills/PIPELINE.md:69:  caps, the ledger before and after, and the CLI balance drop (the measured price).
03-pipelines/plan/brief.py:4:card the speaker reads at 06:30; it posts to the internal #agent-inbox channel only with --post-card. Nothing here posts publicly.
03-pipelines/plan/brief.py:79:    p = subprocess.run(["zs-slack", "--key", "plan-brief", "--every", "3600", "inbox", text], capture_output=True, text=True,
03-pipelines/intel/tests/test_intel_judge.py:7:from intel import judge
03-pipelines/cut/review.py:81:        "zoneNote": "Zones are the measured platform bands (HyperFrames data) and are still adopted_pending_phone_confirmation: a person confirms them "
03-pipelines/cut/run.py:397:        # QC (measures the shipped file)
03-pipelines/cut/run.py:557:           "edl_sha256": hashlib.sha256(json.dumps(edl, sort_keys=True).encode()).hexdigest(),
03-pipelines/cut/run.py:558:           "stored_edl_sha256": hashlib.sha256(json.dumps(stored, sort_keys=True).encode()).hexdigest(), "network": "none used: whisper, ffmpeg and file reads only"}
03-pipelines/gate/PIPELINE.md:11:    bin/engine gate ingest [--digest HEX]          # read Slack replies on every review card
03-pipelines/gate/PIPELINE.md:12:    bin/engine gate status <digest>
03-pipelines/gate/PIPELINE.md:34:| 1 bind | `engine gate register` | request JSON, files on disk | envelope, 64-hex digest, `request.registered` audit row, review card text | gate | none (read and record) |
03-pipelines/gate/PIPELINE.md:35:| 2 ask | `engine gate register --post-card` | digest | card in #agent-inbox, `card.posted` audit row | gate | none (internal channel) |
03-pipelines/gate/PIPELINE.md:44:- The digest is SHA-256 of canonical JSON over action, gate, target, surface, account, audience, destination,
03-pipelines/gate/PIPELINE.md:45:  payload, file hashes, recipients and window. Any change gives a new digest and needs a new approval.
03-pipelines/stills/jevcheck.py:35:    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()
03-pipelines/stills/jevcheck.py:170:            evidence["alt"][name] = {"png_sha256": item["png_sha256"], "alt_sha256": hashlib.sha256(item["alt"].encode("utf-8")).hexdigest(),
03-pipelines/cut/seeded.py:414:            d = E.digest(env)
03-pipelines/cut/seeded.py:442:        steps.append({"step": "v2 presented before it is registered: refused, approvals bind to exact bytes", "short": E.short(E.digest(env2)), **auth(env2)})
03-pipelines/cut/seeded.py:456:           "v1_digest": d1, "v2_digest": d2, "digests_differ": d1 != d2, "changed_fields": changed,
03-pipelines/cut/render.py:29:# 0.0207 or less for 4.5:1, which a .93 scrim over bright footage did not give (one sampled frame measured 4.06:1).
03-pipelines/cut/render.py:76:    """Two-pass linear loudnorm to `i` LUFS with a true-peak ceiling of `tp`. Returns the measurements."""
03-pipelines/cut/render.py:81:        raise cm.CutError("loudnorm pass 1 gave no measurement")
03-pipelines/cut/render.py:83:    filt = (f"loudnorm=I={i}:TP={tp}:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
03-pipelines/cut/render.py:84:            f"measured_LRA={meas['input_lra']}:measured_thresh={meas['input_thresh']}:offset={meas['target_offset']}:"
03-pipelines/cut/render.py:90:def measure_loudness(path: Path) -> dict:
03-pipelines/cut/render.py:160:    The chunk marks (`b`) are the ones daily-v1 wrote from the measured text width."""
03-pipelines/cut/render.py:269:    """The whole render, staged. Nothing appears at `final` until the staged file decodes and measures right; a
03-pipelines/cut/render.py:285:        m = measure_loudness(staged)
03-pipelines/intel/tests/test_intel_runner.py:10:from intel import planted, rules, runner, sanitize
03-pipelines/intel/tests/test_intel_runner.py:81:            self.assertEqual(man["pipeline"], "intel")
03-pipelines/intel/tests/test_intel_planted.py:6:from intel import planted
03-pipelines/intel/tests/test_intel_planted.py:21:        from intel import runner
03-pipelines/plan/PIPELINE.md:11:    bin/engine plan brief --date D [--out F] [--post-card]   # the day's card from the calendar and the script; Slack #agent-inbox only with the flag
03-pipelines/plan/PIPELINE.md:22:| 4 brief and week | `plan/brief.py` (pure code) | `calendar.json`, `week/day-NN.md`, events and ideas tables | `07-outputs/briefs/<date>.md`, `07-outputs/plans/<date>/week-plan.{json,md}` | plan | none (a post to #agent-inbox is internal) |
03-pipelines/intel/runner.py:1:"""The intel run: scan watchlist creators, score outliers, harvest hooks, signals, trends and keywords.
03-pipelines/intel/runner.py:43:    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]
03-pipelines/intel/runner.py:309:            weekly = prior / 3                                   # measured: stories in the 21 days before, divided by 3
03-pipelines/intel/runner.py:382:    superseding row is written (`store.correct`), so the store, the observations file and the digest all show the latest
03-pipelines/intel/runner.py:383:    measurement and the old one stays in the history. Rows written before versioning carry the bare `base` as key."""
03-pipelines/intel/runner.py:403:        log.append({"url": url, "status": st, "bytes": len(body or b""), "sha256": hashlib.sha256(body or b"").hexdigest()})
03-pipelines/intel/runner.py:420:    with runlog.run("intel", "run", store=store, rehearsal=cfg.rehearsal) as h:
03-pipelines/intel/runner.py:432:                "why_follow": c["why_follow"], "added_by": "intel-scout", "status": "proposed",
03-pipelines/intel/runner.py:442:        # creators that a person added through the inbox are scanned from the store, not from watchlist.json
03-pipelines/intel/runner.py:455:                notes.append(f"{h_} skipped: no channel id on the creator row (resolve it with `engine intel inbox` or add it by hand)")
03-pipelines/intel/runner.py:660:        mb = mf.ManifestBuilder("intel", cfg.out_dir, run_id=h.run_id, rights=rights,
03-pipelines/intel/runner.py:663:                                extra={"intel_version": VERSION, "creators_scanned": len(creators), "creators_pending_approval": pending,
03-pipelines/cut/tests/test_core.py:189:        for t in ("bin/engine pipelines lint", "ok 38 checks passed in 4.2s", "a1b2c3d fix(gate): digest binds bytes", "version 0.9.70"):
03-pipelines/intel/PIPELINE.md:1:# intel
03-pipelines/intel/PIPELINE.md:3:Weekly market intelligence from public data only: creator outliers, typed hooks, signals, trends and keywords (P03).
03-pipelines/intel/PIPELINE.md:8:    bin/engine intel run [--include-proposed] [--rehearsal] [--skip-transcripts] [--skip-models] [--skip-web]
03-pipelines/intel/PIPELINE.md:9:    bin/engine intel verify-planted        # a planted outlier is found, planted fakes are not; writes planted-test.json
03-pipelines/intel/PIPELINE.md:10:    bin/engine intel stats [--json]        # live row counts, and rows missing a source URL or rights note (must be 0)
03-pipelines/intel/PIPELINE.md:11:    bin/engine intel outliers [--top N]
03-pipelines/intel/PIPELINE.md:12:    bin/engine intel watchlist list|request|approve   # request posts the card; a person's Slack reply `approve <digest>` is the approval; approve reads it back (no --by, no --ref)
03-pipelines/intel/PIPELINE.md:13:    bin/engine intel inbox                 # file creators, links, hooks and ideas a person dropped in data/inbox.txt
03-pipelines/intel/PIPELINE.md:19:| 1 watchlist | `intel/watchlist.json`, `creators` table | proposed creators | rows with status proposed, active after approval | intel | a person approves the list (C1) |
03-pipelines/intel/PIPELINE.md:20:| 2 scan | YouTube channel RSS | creator channel ids | one `Scan` per post with views, age, score | intel | none |
03-pipelines/intel/PIPELINE.md:21:| 3 score | `intel/rules.py` | the scans | outlier tier: 2x notable, 10x exceptional vs the median of 5 or more settled peers (3 or more days old) | intel | none |
03-pipelines/intel/PIPELINE.md:22:| 4 transcripts | `youtube-transcript-api` via `uv run --with` | outlier video ids | spoken openers (captions only; per-video status in `transcripts.json`; nothing stored but a 24-word quote; the NotebookLM handoff is recorded as held, never auto-loaded) | intel | none |
03-pipelines/intel/PIPELINE.md:23:| 5 hooks | Jev types, rules gate | title, opener, first description line | `hooks` rows in 8 classes | intel | none |
03-pipelines/intel/PIPELINE.md:24:| 6 signals, trends | blog feeds, Hacker News Algolia | `seeds.json` | `signals`, `trends` (3 independent origins in 14 days) | intel | none |
03-pipelines/intel/PIPELINE.md:25:| 7 keywords | HN 7 day count vs prior 3 week average, YouTube suggest | seeds and mined phrases | `keywords` rows (rising at 1.3x or more, question, aeo) | intel | none |
03-pipelines/intel/PIPELINE.md:26:| 8 write | `_lib.data.Store`, `ManifestBuilder` | all of the above | `07-outputs/acceptance-01/intel/{observations.jsonl,scan.jsonl,manifest.json,rights.json,transcripts.json,notebooklm-handoff.json,inputs/*.json}`; keyword rows are versioned with `store.correct` when a count changes | intel | none |
03-pipelines/intel/PIPELINE.md:30:- No TikTok scraping, no private Instagram scraping. TikTok and Instagram enter only through `data/inbox.txt` that a person fills.
03-pipelines/intel/PIPELINE.md:35:- The watchlist stays `proposed` until a person replies `approve <digest>` to the Slack card (read back by `watchlist approve`; `gate.identity` checks the author; the digest binds the exact channel IDs). A row marked `active` without `approved_by`, `approval_ref` and `approval_list_hash`, or whose channel id changed, is not scanned. `--include-proposed` marks the manifest so.
03-pipelines/intel/PIPELINE.md:39:`bin/engine test` passes the intel tests; `bin/engine intel stats` shows 30+ outliers, 100+ hooks, 20+ signals, 20+
03-pipelines/intel/PIPELINE.md:40:keywords and `missing_source_or_rights: 0`; `bin/engine intel verify-planted` exits 0.
03-pipelines/links/cli.py:1:"""engine links: check every outside link in the digest. See PIPELINE.md."""
03-pipelines/links/cli.py:8:SUMMARY = "check that every outside link in a built digest is live (dead links fail, walled links are listed)"
03-pipelines/links/cli.py:13:    p = sub.add_parser("check", help="check every link in digest.json, digest.md and digest.html")
03-pipelines/links/cli.py:14:    p.add_argument("--dir", help="folder holding the digest (default 07-outputs/acceptance-01/intel)")
03-pipelines/links/cli.py:27:    folder = Path(args.dir) if args.dir else paths.engine_root() / "07-outputs" / "acceptance-01" / "intel"
03-pipelines/links/cli.py:30:        print(f"no links found in {folder}: build the digest first (bin/engine digest build)")
03-pipelines/intel/tests/test_intel_approval.py:15:from intel import approval, cli, planted, runner
03-pipelines/intel/tests/test_intel_approval.py:37:        (self.root / "07-outputs/acceptance-01/intel").mkdir(parents=True)
03-pipelines/intel/tests/test_intel_approval.py:42:            self.store.append("creators", {"platform": "youtube", "handle": h, "url": f"https://www.youtube.com/@{h}", "added_by": "intel-scout",
03-pipelines/intel/tests/test_intel_approval.py:45:        self.store.append("creators", {"platform": "youtube", "handle": "nochan", "url": "https://www.youtube.com/@nochan", "added_by": "inbox",
03-pipelines/intel/tests/test_intel_approval.py:73:        self.assertEqual(len(req["digest"]), 12)
03-pipelines/intel/tests/test_intel_approval.py:74:        doc = json.loads((self.root / "07-outputs/acceptance-01/intel/c1-waiting.json").read_text())
03-pipelines/intel/tests/test_intel_approval.py:80:        d = self.req()["digest"]
03-pipelines/intel/tests/test_intel_approval.py:91:        d = self.req()["digest"]
03-pipelines/intel/tests/test_intel_approval.py:93:        with mock.patch("intel.approval.datetime") as dt:
03-pipelines/intel/tests/test_intel_approval.py:107:        d = self.req()["digest"]
03-pipelines/intel/tests/test_intel_approval.py:113:        with mock.patch("intel.approval.datetime") as dt:
03-pipelines/intel/tests/test_intel_approval.py:121:        d = self.req()["digest"]
03-pipelines/intel/tests/test_intel_approval.py:134:        d = self.req()["digest"]
03-pipelines/intel/tests/test_intel_approval.py:137:        with mock.patch("intel.approval.datetime") as dt:
03-pipelines/intel/tests/test_intel_rules.py:7:from intel import rules, sanitize
03-pipelines/intel/tests/test_intel_rules.py:8:from intel.rules import Post, Sig
03-pipelines/intel/tests/test_intel_p03fixes.py:11:from intel import inbox, planted, runner, sources
03-pipelines/intel/tests/test_intel_p03fixes.py:51:    def test_changed_measurement_writes_a_superseding_row_and_unchanged_writes_nothing(self):
03-pipelines/intel/tests/test_intel_p03fixes.py:62:        self.assertEqual(len(self.store.read("keywords")), 2)             # the old measurement stays in the history
03-pipelines/intel/tests/test_intel_p03fixes.py:106:    def test_inbox_route_stores_the_channel_id(self):
03-pipelines/intel/tests/test_intel_p03fixes.py:111:            res = inbox.route(["https://www.youtube.com/@newcreator"], store, handle=None, runner=fake, rehearsal=True,
03-pipelines/intel/tests/test_intel_p03fixes.py:117:            res = inbox.route(["https://www.youtube.com/@othercreator"], store, handle=None, runner=fake, rehearsal=True,
03-pipelines/intel/tests/test_intel_p03fixes.py:131:            store.append("creators", {"platform": "youtube", "handle": "inboxperson", "url": "https://www.youtube.com/@inboxperson",
03-pipelines/intel/tests/test_intel_p03fixes.py:132:                                      "added_by": "inbox", "status": "proposed", "source_url": "https://www.youtube.com/@inboxperson",
03-pipelines/intel/tests/test_intel_p03fixes.py:135:            store.append("creators", {"platform": "youtube", "handle": "nocid", "url": "https://www.youtube.com/@nocid", "added_by": "inbox",
03-pipelines/intel/tests/test_intel_p03fixes.py:143:            self.assertIn("inboxperson", [c["handle"] for c in scanned])
03-pipelines/links/check.py:90:    """url -> where it was found. Reads digest.json links, then every URL in digest.md and digest.html."""
03-pipelines/links/check.py:98:    dj = folder / "digest.json"
03-pipelines/links/check.py:101:            add(l["url"], f'digest.json {l.get("where", "")}'.strip())
03-pipelines/links/check.py:102:    for name in ("digest.md", "digest.html"):
03-pipelines/links/PIPELINE.md:3:Checks that every outside link in a built digest is live.
03-pipelines/links/PIPELINE.md:5:**Owner: P03 (intel and digest).** P03 built it because its done check needs it. `01-plan/WORKLIST.json` does not list
03-pipelines/links/PIPELINE.md:18:| 1 collect | `links/check.py` | `digest.json` links, every URL in `digest.md` and `digest.html` | url to where-found map | links | none |
03-pipelines/links/PIPELINE.md:26:- Only outside links in the digest are read; nothing is fetched from a page's own embedded data.
03-pipelines/links/tests/test_links_check.py:48:        res = check.run({"http://a.com/x": ["digest.md"]}, fake({}))
03-pipelines/links/tests/test_links_check.py:56:            (d / "digest.json").write_text(json.dumps({"links": [{"url": "https://a.com/1", "where": "outlier 1"}]}))
03-pipelines/links/tests/test_links_check.py:57:            (d / "digest.md").write_text("see [x](https://a.com/1) and https://b.com/2.\n")
03-pipelines/links/tests/test_links_check.py:58:            (d / "digest.html").write_text('<a href="https://c.com/3">c</a><svg xmlns="http://www.w3.org/2000/svg"></svg>')
03-pipelines/links/tests/test_links_check.py:85:                (d / "digest.md").write_text("\n".join(f"[x]({u})" for u in links), encoding="utf-8")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg --files 03-pipelines/ops 02-stack/openmausbot 08-audit/acceptance-01/openmausbot 2>/dev/null | sort' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
02-stack/openmausbot/PILOT.md
02-stack/openmausbot/claude_capped.py
02-stack/openmausbot/inert_sink_mcp.py
02-stack/openmausbot/pilot.py
02-stack/openmausbot/team.yaml
02-stack/openmausbot/tests/__init__.py
02-stack/openmausbot/tests/test_pilot.py
02-stack/openmausbot/tests/test_pilot_fixes.py
03-pipelines/ops/PIPELINE.md
03-pipelines/ops/__init__.py
03-pipelines/ops/alert.py
03-pipelines/ops/cli.py
03-pipelines/ops/jobs.py
03-pipelines/ops/plist.py
03-pipelines/ops/runner.py
03-pipelines/ops/slots.py
03-pipelines/ops/state.py
03-pipelines/ops/tests/__init__.py
03-pipelines/ops/tests/test_ops.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"def state_dir|watermark|installed_at|slot_date|dry_run|quiet_skip|model_calls|alert receipt|posted ts|start|catch.?up|rate.?limit|skipped\" 03-pipelines/ops 08-audit/checks/J1.py --glob '"'!**/__pycache__/**'"'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/J1.py:3:Monday dry run, the alert receipts and the quiet inbox runs, and runs every job's steps through the real parser (`--help`) so a job that
08-audit/checks/J1.py:82:        if not str((d.get("ProgramArguments") or [""])[0]).startswith(str(ctx.root)):
08-audit/checks/J1.py:98:        if j != "cut" and not st[j].get("watermark"):
08-audit/checks/J1.py:99:            nowm.append(f"{j} watermark")
08-audit/checks/J1.py:100:        if not st[j].get("installed_at"):
08-audit/checks/J1.py:101:            nowm.append(f"{j} installed_at")
08-audit/checks/J1.py:102:    parts.append(("each job has a persisted state file with an installed_at time and a slot watermark (cut keeps per-drop keys)", len(st) == 9 and not nowm, f"state dir {sd.name}; problems {nowm}"))
08-audit/checks/J1.py:106:    dry = [r for r in runs if r.get("step") == "week" and r.get("event") == "end" and (r.get("data") or {}).get("dry_run")]
08-audit/checks/J1.py:107:    dry_ok = bool(dry) and all(r.get("status") == "ok" and (r.get("data") or {}).get("model_calls") == 0 and r.get("slot_date") for r in dry)
08-audit/checks/J1.py:108:    dry_start = [r for r in runs if r.get("step") == "week" and r.get("event") == "start" and (r.get("data") or {}).get("dry_run")]
08-audit/checks/J1.py:109:    wm = (st.get("week") or {}).get("watermark")
08-audit/checks/J1.py:110:    parts.append(("the Monday job's dry run wrote runs rows (a start and an end, status ok, dry_run true, zero model calls, a slot date)", dry_ok and bool(dry_start), f"{len(dry_start)} start, {len(dry)} end; slots {sorted({r.get('slot_date') for r in dry})}"))
08-audit/checks/J1.py:111:    parts.append(("a dry run left the week watermark alone (the watermark is the install baseline, not the dry-run slot's completion)", bool(wm) and not any(r.get('step') == 'week' and r.get('status') == 'ok' and not (r.get('data') or {}).get('dry_run') for r in runs), f"week watermark {wm}"))
08-audit/checks/J1.py:112:    receipts = [(r, (r.get("data") or {}).get("alert") or {}) for r in runs if (r.get("data") or {}).get("note") == "alert receipt"]
08-audit/checks/J1.py:113:    sent = [(r, a) for r, a in receipts if a.get("sent") and re.search(r"posted ts=\d+\.\d+", str(a.get("detail", "")))]
08-audit/checks/J1.py:118:        if a.get("line", "").startswith("[drill]"):
08-audit/checks/J1.py:126:    drills = [a for _, a in sent if a.get("line", "").startswith("[drill]")]
08-audit/checks/J1.py:129:    real = [a for _, a in receipts if not a.get("line", "").startswith("[drill]")]
08-audit/checks/J1.py:130:    repeats = [a for a in real if a.get("sent") is False and "skipped" in str(a.get("detail", ""))]
08-audit/checks/J1.py:131:    parts.append(("a repeated failure of the same slot is rate-limited (a later receipt says 'skipped (sent within ...)' instead of posting again)", bool(repeats) or not real, f"{len(repeats)} suppressed of {len(real)} real-failure receipts"))
08-audit/checks/J1.py:133:             and any(s.get("status") == "quiet_skip" for s in (r.get("data") or {}).get("steps", []))]
08-audit/checks/J1.py:135:    qbad = [r.get("run_id") for r in quiet if (r.get("data") or {}).get("model_calls") != 0 or r.get("run_id") in mcalls]
08-audit/checks/J1.py:136:    parts.append(("quiet inbox scans are recorded (the model step is quiet_skip) with model_calls 0 and no model_call row under the same run id", bool(quiet) and not qbad, f"{len(quiet)} quiet runs; bad {qbad[:2]}"))
08-audit/checks/J1.py:147:            words = [w for w in step.split() if not w.startswith(("{", "--"))]
08-audit/checks/J1.py:150:            argv = words[1:3] if len(words) > 2 and not words[2].startswith("-") else words[1:2]
08-audit/checks/J1.py:165:    parts.append(checklib.tests_part(ctx, "engine test --only ops (idempotence, catch-up once, expiry, alert, dry run, quiet scan, resume, lost-state rebuild, process-group kill)", "ops", min_tests=30))
03-pipelines/ops/alert.py:4:environment, no argv, no output. `zs-slack --key K --every S` rate-limits repeats for one slot.
03-pipelines/ops/alert.py:57:    sent = cp.returncode == 0 and detail.startswith("posted")
03-pipelines/ops/state.py:1:"""Per-job state: the slot watermark that makes a job idempotent and lets it catch up once.
03-pipelines/ops/state.py:27:def state_dir(root: Path) -> Path:
03-pipelines/ops/state.py:47:    return {"job": job, "watermark": None, "watermark_at": None, "last_success_at": None, "last_status": None,
03-pipelines/ops/state.py:49:            "installed_at": None}
03-pipelines/ops/state.py:90:    state.update({"watermark": slot, "watermark_at": utc_iso(), "last_success_at": utc_iso(), "last_status": "ok",
03-pipelines/ops/state.py:112:        if data.get("dry_run") or data.get("drill") or data.get("step_done"):
03-pipelines/ops/state.py:120:    return sorted(out, key=lambda r: (r.get("finished_at") or r.get("started_at") or ""))
03-pipelines/ops/state.py:124:    """Rebuild every dedup fact of a job from its completion rows: the watermark (newest slot key), the
03-pipelines/ops/state.py:131:        slot = r.get("slot_date")
03-pipelines/ops/state.py:132:        if slot and (st["watermark"] is None or slot > st["watermark"]):
03-pipelines/ops/state.py:133:            st["watermark"] = slot
03-pipelines/ops/state.py:139:    if st["watermark"] or seen:
03-pipelines/ops/cli.py:1:"""engine ops: the nine scheduled jobs (launchd), their slot and watermark logic, and the failure alert."""
03-pipelines/ops/cli.py:33:    rows = [{"job": j.name, "label": j.label, "schedule": j.schedule_text(), "catch_up_h": j.catch_up_h,
03-pipelines/ops/cli.py:40:            print(f"{r['job']:<8} {r['schedule']:<34} catch-up {r['catch_up_h']:>4}h  {r['summary']}")
03-pipelines/ops/cli.py:50:        p = slots.plan_catch_up(j, now, s.get("watermark")) if j.kind != "watch" else {"action": "watch"}
03-pipelines/ops/cli.py:52:        rows.append({"job": j.name, "watermark": s.get("watermark"), "plan": p, "next_slot": nxt.isoformat() if nxt else None})
03-pipelines/ops/cli.py:65:            o = runner.run_job(j, root, now=now, dry_run=a.dry_run, slot=a.slot, force=a.force)
03-pipelines/ops/cli.py:94:        if not a.no_baseline and not state.load(root, j.name).get("installed_at"):
03-pipelines/ops/cli.py:126:                     "points_at_this_root": points_here, "launchd": info, "watermark": s.get("watermark"),
03-pipelines/ops/cli.py:135:                  f"watermark={r['watermark']} last_ok={r['last_success_at']} next={r['next_slot']}")
03-pipelines/ops/cli.py:167:    p.add_argument("--dry-run", action="store_true", help="write runs rows, run no child, leave the watermark alone")
03-pipelines/ops/cli.py:181:    p.add_argument("--no-baseline", action="store_true", help="do not seed the watermark (a catch-up run may fire at once)")
03-pipelines/ops/cli.py:188:    p = sub.add_parser("status", help="loaded, lint, watermark and next slot per job; exit 1 if any is not loaded")
03-pipelines/ops/jobs.py:3:A job has a schedule (when its logical slots fall), a catch-up window (how late a missed slot may still
03-pipelines/ops/jobs.py:22:    needs_work: bool = False      # skipped on a quiet scan (only reached when the quiet check finds work)
03-pipelines/ops/jobs.py:41:    catch_up_h: float = 24.0      # a missed slot older than this is closed as expired, not run
03-pipelines/ops/jobs.py:64:    Job("brief", "daily", "P3 for today and the daily brief card", hour=6, minute=30, catch_up_h=14,
03-pipelines/ops/jobs.py:67:        catch_up_h=24, steps=(Step("cut", ("run", "--new-only"), models=True, needs_work=True, timeout_s=3600),),
03-pipelines/ops/jobs.py:69:    Job("inbox", "interval", "route drops and read approvals", hours=(7, 22), every_min=30, catch_up_h=2,
03-pipelines/ops/jobs.py:73:    Job("measure", "daily", "P10 metric snapshots", hour=21, minute=0, catch_up_h=24,
03-pipelines/ops/jobs.py:75:    Job("intel", "weekly", "P1 intel scan", weekday=6, hour=18, minute=0, catch_up_h=36,
03-pipelines/ops/jobs.py:77:    Job("week", "weekly", "P11 learn, then P2 and a week of scripts", weekday=0, hour=7, minute=0, catch_up_h=48,
03-pipelines/ops/jobs.py:81:    Job("aeo", "weekly", "P7 AEO check", weekday=2, hour=7, minute=0, catch_up_h=48,
03-pipelines/ops/jobs.py:83:    Job("digest", "weekly", "P9 Friday digest", weekday=4, hour=15, minute=0, catch_up_h=48,
03-pipelines/ops/jobs.py:86:        catch_up_h=24, steps=(Step("verify", ("--all",), models=True, timeout_s=7200),), timeout_s=7200),
03-pipelines/ops/tests/test_ops.py:1:"""engine ops: slot maths, catch-up once, idempotent reruns, quiet scans, failure alert, plist rendering."""
03-pipelines/ops/tests/test_ops.py:44:        patcher.start()
03-pipelines/ops/tests/test_ops.py:57:        return {"sent": True, "detail": "posted ts=1.0", "returncode": 0}
03-pipelines/ops/tests/test_ops.py:97:    def test_catch_up_plan(self):
03-pipelines/ops/tests/test_ops.py:98:        brief = jobs.get("brief")                     # catch-up window 14 h
03-pipelines/ops/tests/test_ops.py:99:        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T06:29"), "2026-11-22")["action"], "done")
03-pipelines/ops/tests/test_ops.py:100:        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-22")
03-pipelines/ops/tests/test_ops.py:102:        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-19")        # slept through three mornings
03-pipelines/ops/tests/test_ops.py:104:        p = slots.plan_catch_up(brief, dt("2026-11-23T22:00"), "2026-11-22")        # 15.5 h late: too old to run
03-pipelines/ops/tests/test_ops.py:106:        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-23")["action"], "done")
03-pipelines/ops/tests/test_ops.py:114:        self.assertEqual(state.load(self.root, "measure")["watermark"], "2026-11-23")
03-pipelines/ops/tests/test_ops.py:116:        self.assertEqual([(r["event"], r["status"]) for r in rows], [("start", "started"), ("end", "ok")])
03-pipelines/ops/tests/test_ops.py:117:        self.assertTrue(all(r["slot_date"] == "2026-11-23" for r in rows))
03-pipelines/ops/tests/test_ops.py:123:    def test_catch_up_after_sleep_runs_once_and_closes_the_rest(self):
03-pipelines/ops/tests/test_ops.py:124:        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-19"})
03-pipelines/ops/tests/test_ops.py:129:        self.assertEqual((s["watermark"], s["missed"]), ("2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
03-pipelines/ops/tests/test_ops.py:134:        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-22"})
03-pipelines/ops/tests/test_ops.py:136:        self.assertEqual((o.action, o.status), ("expired", "skipped"))
03-pipelines/ops/tests/test_ops.py:138:        self.assertEqual(state.load(self.root, "brief")["watermark"], "2026-11-23")
03-pipelines/ops/tests/test_ops.py:155:        self.assertIsNone(state.load(self.root, "measure")["watermark"])
03-pipelines/ops/tests/test_ops.py:164:        self.assertFalse([c for c in self.calls() if c.startswith("LEAK")], self.calls())
03-pipelines/ops/tests/test_ops.py:166:    def test_drill_alerts_tagged_and_never_moves_the_watermark(self):
03-pipelines/ops/tests/test_ops.py:169:        self.assertTrue(self.alerts[0][0].startswith("[drill] ZAB engine job week failed"))
03-pipelines/ops/tests/test_ops.py:171:        self.assertIsNone(state.load(self.root, "week")["watermark"])
03-pipelines/ops/tests/test_ops.py:174:    def test_dry_run_writes_rows_leaves_state_alone_and_repeats_as_a_no_op(self):
03-pipelines/ops/tests/test_ops.py:175:        o = self.go("week", "2026-11-23T08:00", dry_run=True)
03-pipelines/ops/tests/test_ops.py:176:        self.assertEqual((o.action, o.exit_code), ("dry_run", 0))
03-pipelines/ops/tests/test_ops.py:178:        self.assertEqual([r["event"] for r in rows], ["start", "end"])
03-pipelines/ops/tests/test_ops.py:179:        self.assertTrue(all((r["data"] or {}).get("dry_run") for r in rows))
03-pipelines/ops/tests/test_ops.py:181:        self.assertIsNone(state.load(self.root, "week")["watermark"])
03-pipelines/ops/tests/test_ops.py:182:        o2 = self.go("week", "2026-11-23T08:30", dry_run=True)
03-pipelines/ops/tests/test_ops.py:188:    def test_pipeline_not_built_is_skipped_quietly_and_retried_later(self):
03-pipelines/ops/tests/test_ops.py:192:        self.assertEqual((o.action, o.status), ("not_built", "skipped"))
03-pipelines/ops/tests/test_ops.py:194:        self.assertIsNone(state.load(self.root, "measure")["watermark"])
03-pipelines/ops/tests/test_ops.py:234:        self.assertEqual(end["data"]["model_calls"], 0)
03-pipelines/ops/tests/test_ops.py:235:        self.assertEqual([s["status"] for s in end["data"]["steps"]], ["ok", "quiet_skip"])
03-pipelines/ops/tests/test_ops.py:266:        self.assertTrue(o.slot.startswith("drop-"))
03-pipelines/ops/tests/test_ops.py:279:        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")
03-pipelines/ops/tests/test_ops.py:297:            exe.write_text(f'#!/bin/sh\necho "$@" > {sink}\necho "posted ts=1.2"\n')
03-pipelines/ops/tests/test_ops.py:352:        self.assertIsNone(state.load(self.root, "week")["watermark"])             # the slot is NOT closed
03-pipelines/ops/tests/test_ops.py:360:        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")
03-pipelines/ops/tests/test_ops.py:380:        # older watermark (not missing): reconcile still lifts it from the durable rows
03-pipelines/ops/tests/test_ops.py:381:        state.save(self.root, "measure", {**state.blank("measure"), "watermark": "2026-11-22"})
03-pipelines/ops/tests/test_ops.py:488:            exe.write_text(f'#!/bin/sh\nenv > {envdump}\necho "posted ts=1.2"\n')
03-pipelines/ops/slots.py:5:watermark (the last slot it finished). Everything between them is "missed" and is closed, not replayed:
03-pipelines/ops/slots.py:14:LOOKBACK_DAYS = 15          # how far back a slot can still be found (longer than the longest catch-up)
03-pipelines/ops/slots.py:29:def slots_between(job: Job, start: datetime, end: datetime) -> list[datetime]:
03-pipelines/ops/slots.py:30:    """Every slot with start < slot <= end, oldest first (local naive datetimes)."""
03-pipelines/ops/slots.py:34:    day = (start - timedelta(days=1)).date()
03-pipelines/ops/slots.py:38:            if start < t <= end:
03-pipelines/ops/slots.py:68:    start = since if since is not None else now - timedelta(days=LOOKBACK_DAYS)
03-pipelines/ops/slots.py:69:    return slots_between(job, start, now)
03-pipelines/ops/slots.py:81:def plan_catch_up(job: Job, now: datetime, watermark: str | None) -> dict:
03-pipelines/ops/slots.py:86:      done     the newest due slot is at or before the watermark (nothing to repeat)
03-pipelines/ops/slots.py:87:      run      the newest due slot is newer than the watermark and within the catch-up window
03-pipelines/ops/slots.py:88:      expired  the newest due slot is newer than the watermark but older than the window: close it unrun
03-pipelines/ops/slots.py:89:    `missed` lists the due slots after the watermark that are older than the one chosen."""
03-pipelines/ops/slots.py:90:    wm = parse_slot(job, watermark) if watermark else None
03-pipelines/ops/slots.py:99:    if age_h > job.catch_up_h:
03-pipelines/ops/plist.py:7:Sleep and catch-up: launchd runs a calendar job missed during sleep once when the Mac wakes (it coalesces),
03-pipelines/ops/plist.py:8:and `RunAtLoad` runs every job at login. The runner then compares the slot with its watermark, so a job that
03-pipelines/ops/plist.py:108:            if s.startswith(key + " = "):
03-pipelines/ops/runner.py:4:  * Idempotent: the slot is finished once its watermark is saved; a repeat trigger exits 0 and does nothing.
03-pipelines/ops/runner.py:6:  * Every real run writes `runs` rows (start and end) with the slot date; a failure also posts ONE line to
03-pipelines/ops/runner.py:8:  * A quiet scan makes no model call: steps that need work are skipped when the quiet check finds none.
03-pipelines/ops/runner.py:9:  * `--dry-run` writes rows (data.dry_run) and never touches the watermark; a repeat for the same slot
03-pipelines/ops/runner.py:11:    `[drill]`, and never touches the watermark.
03-pipelines/ops/runner.py:44:    action: str                   # ran | done | idle | expired | busy | quiet | dry_run | already_dry | drill | not_built
03-pipelines/ops/runner.py:45:    status: str                   # ok | failed | skipped | idle
03-pipelines/ops/runner.py:61:        if not p.is_file() or p.name.startswith(".") or p.suffix.lower() not in MEDIA_EXT or p.name.endswith(PARTIAL_SUFFIX):
03-pipelines/ops/runner.py:78:    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
03-pipelines/ops/runner.py:109:def _row(store: Store, job: Job, run_id: str, event: str, status: str, slot: str | None, started_at: str,
03-pipelines/ops/runner.py:113:                 "started_at": started_at}
03-pipelines/ops/runner.py:115:        row["slot_date"] = slot
03-pipelines/ops/runner.py:138:        if r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("slot_date") == slot and r.get("event") == "start":
03-pipelines/ops/runner.py:139:            if bool((r.get("data") or {}).get("dry_run")) == dry:
03-pipelines/ops/runner.py:144:def _has_dry_run(store: Store, job: Job, slot: str) -> bool:
03-pipelines/ops/runner.py:145:    return any(r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("slot_date") == slot
03-pipelines/ops/runner.py:146:               and r.get("event") == "end" and r.get("status") == "ok" and (r.get("data") or {}).get("dry_run")
03-pipelines/ops/runner.py:199:                                stderr=subprocess.PIPE, text=True, errors="replace", start_new_session=True)
03-pipelines/ops/runner.py:224:    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.startswith("[")]
03-pipelines/ops/runner.py:229:def run_job(job: Job, root: Path, *, now: datetime | None = None, dry_run: bool = False, drill: bool = False,
03-pipelines/ops/runner.py:238:            return Outcome(job.name, "busy", "skipped", detail={"reason": "another run of this job holds the lock"})
03-pipelines/ops/runner.py:240:        if not dry_run and not drill:
03-pipelines/ops/runner.py:242:        return _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log)
03-pipelines/ops/runner.py:247:    and the state save, or a deleted state file, then loses nothing: the watermark, the watched-file `seen`
03-pipelines/ops/runner.py:252:    rw, sw = rebuilt.get("watermark"), state.get("watermark")
03-pipelines/ops/runner.py:254:        new["watermark"] = rw
03-pipelines/ops/runner.py:274:    """(plan, extra info). `manual` (dry run, drill, --slot) skips the watermark comparison."""
03-pipelines/ops/runner.py:291:    return slots.plan_catch_up(job, now, state.get("watermark")), {}
03-pipelines/ops/runner.py:304:        if r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("event") == "end" and r.get("slot_date") == slot:
03-pipelines/ops/runner.py:311:def _write_step_done(store: Store, job: Job, run_id: str, slot: str, started: str, idx: int, step: Step, inp: str) -> None:
03-pipelines/ops/runner.py:313:                          "slot_date": slot, "started_at": started, "finished_at": st.utc_iso(),
03-pipelines/ops/runner.py:318:def _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log) -> Outcome:
03-pipelines/ops/runner.py:319:    manual = dry_run or drill or bool(slot)
03-pipelines/ops/runner.py:323:        return Outcome(job.name, action, "idle", slot_key, detail={"watermark": state.get("watermark")})
03-pipelines/ops/runner.py:324:    started = st.utc_iso()
03-pipelines/ops/runner.py:327:        _row(store, job, run_id, "end", "skipped", slot_key, started,
03-pipelines/ops/runner.py:329:                   "catch_up_h": job.catch_up_h}, key_extra=":expired")
03-pipelines/ops/runner.py:331:        return Outcome(job.name, "expired", "skipped", slot_key, detail=plan)
03-pipelines/ops/runner.py:333:    if dry_run and not force and _has_dry_run(store, job, slot_key):
03-pipelines/ops/runner.py:337:    real = not dry_run and not drill
03-pipelines/ops/runner.py:346:        return Outcome(job.name, "not_built", "skipped", slot_key,
03-pipelines/ops/runner.py:351:                 **({"dry_run": True} if dry_run else {}), **({"drill": True} if drill else {}), **qinfo}
03-pipelines/ops/runner.py:352:    attempt = _attempt_no(store, job, slot_key, dry=dry_run)
03-pipelines/ops/runner.py:358:    _row(store, job, run_id, "start", "started", slot_key, started, data=base_data)
03-pipelines/ops/runner.py:367:            entry["status"] = "quiet_skip"
03-pipelines/ops/runner.py:370:        elif dry_run:
03-pipelines/ops/runner.py:383:                _write_step_done(store, job, run_id, slot_key, started, idx, step, inputs[idx])
03-pipelines/ops/runner.py:403:    data = {**base_data, "steps": steps_report, "model_calls": delta,
03-pipelines/ops/runner.py:406:    if not dry_run and not drill:
03-pipelines/ops/runner.py:411:        end = _row(store, job, run_id, "end", "failed", slot_key, started, data=data, error=failed,
03-pipelines/ops/runner.py:420:                              "slot_date": slot_key, "data": {"alert": data["alert"], "note": "alert receipt", "complete": False},
03-pipelines/ops/runner.py:421:                              "started_at": started, "finished_at": st.utc_iso()},
03-pipelines/ops/runner.py:425:    status = "ok" if (progressed or dry_run) else "skipped"
03-pipelines/ops/runner.py:426:    complete = not dry_run and not outstanding_names
03-pipelines/ops/runner.py:427:    if not dry_run:
03-pipelines/ops/runner.py:442:    _row(store, job, run_id, "end", status, slot_key, started, data=data, exit_code=0, duration_s=dur,
03-pipelines/ops/runner.py:444:    if dry_run:
03-pipelines/ops/runner.py:445:        return Outcome(job.name, "dry_run", "ok", slot_key, detail={"steps": steps_report})
03-pipelines/ops/runner.py:448:        return Outcome(job.name, "not_built" if all_not_built else "incomplete", "skipped" if all_not_built else "ok",
03-pipelines/ops/runner.py:451:    return Outcome(job.name, "quiet" if data["quiet"] else "ran", status, slot_key, detail={"steps": steps_report, "model_calls": delta})
03-pipelines/ops/runner.py:456:    """Set the watermark to the newest slot already due, so installing a job never replays the past.
03-pipelines/ops/runner.py:471:            slot = state["watermark"] = slots.slot_key(job, due[-1])
03-pipelines/ops/runner.py:474:    state["installed_at"] = st.utc_iso()
03-pipelines/ops/runner.py:476:    _row(store, job, run_id, "end", "skipped", slot, st.utc_iso(), data=data, key_extra=":baseline")
03-pipelines/ops/PIPELINE.md:15:    bin/engine ops status [--json]                   # loaded, lint, watermark, next slot; exit 1 if one is not loaded
03-pipelines/ops/PIPELINE.md:20:| job | schedule | catch-up | steps |
03-pipelines/ops/PIPELINE.md:37:| 2 slot | `ops/slots.py plan_catch_up` | now, watermark | `run` the newest due slot, `done`, `idle` or `expired` | engine | none |
03-pipelines/ops/PIPELINE.md:38:| 3 quiet | `ops/runner.py quiet_check` | `data/inbox.txt` hash, `assets/raw/` listing | steps that need work are skipped when there is none; no model call | engine | none |
03-pipelines/ops/PIPELINE.md:40:| 5 record | `_lib/data.py Store.append` | outcome | `runs` rows `start` and `end` with `slot_date`, `data.model_calls`, `log_path` | engine | none |
03-pipelines/ops/PIPELINE.md:41:| 6 close | `ops/state.py mark_success` | slot | watermark moves to the slot; older slots are `missed` | engine | none |
03-pipelines/ops/PIPELINE.md:42:| 7 alert | `~/bin/zs-slack alerts` | failure | one line: job, slot, short reason, log path; rate-limited per slot | engine | none (internal channel) |
03-pipelines/ops/PIPELINE.md:47:- Idempotent: the watermark (state file, rebuilt from `ok` rows of the `runs` table if lost) closes a slot.
03-pipelines/ops/PIPELINE.md:50:  A slot older than the job's catch-up window is closed unrun (`expired`).
03-pipelines/ops/PIPELINE.md:51:- A pipeline with no `cli.py` yet is `not_built`: skipped, no alert, watermark stays open.
03-pipelines/ops/PIPELINE.md:52:- `--dry-run` writes `runs` rows with `data.dry_run` and never moves the watermark. `--force-fail` is a drill:
03-pipelines/ops/PIPELINE.md:53:  it posts a `[drill]` alert and never moves the watermark.
03-pipelines/ops/PIPELINE.md:55:- Every trigger first reconciles: a `start` row with no `end` (a crash) is closed as `interrupted` and the slot reruns.
03-pipelines/ops/PIPELINE.md:57:  done and starts at the first unfinished one. A changed input (for example a new inbox hash) reruns that step.
03-pipelines/ops/PIPELINE.md:62:- Installing seeds the watermark to the newest slot already due, so a new install never replays the past.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"api\\.anthropic|api\\.openai|socket|requests|urllib|httpx|send|post|delivered|billing|ANTHROPIC_API_KEY|OPENAI_API_KEY|subprocess|os\\.system|Popen|run\\(\" 02-stack/openmausbot --glob '"'!**/__pycache__/**'"'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
02-stack/openmausbot/team.yaml:9:      The only send target is the inert sink: its tools record to a local file and deliver nothing. Ask a
02-stack/openmausbot/team.yaml:10:      person before every send. Never ask for, store or print credentials.
02-stack/openmausbot/team.yaml:15:    title: Drafts marketing copy; asks before every send
02-stack/openmausbot/team.yaml:23:      You draft short marketing copy for the Pilot team. You never send anything on your own.
02-stack/openmausbot/team.yaml:24:      To send, call the inert-sink tools (send_message, send_email, post_update); every send waits for a
02-stack/openmausbot/team.yaml:26:      send, call the tool at once, because the approval card is the confirmation step. Never reply "I need your
02-stack/openmausbot/team.yaml:28:      Keep every send short. The approval card shows a person only the first 200 characters of the call, so the
02-stack/openmausbot/team.yaml:29:      sink refuses any send whose arguments are over 180 characters of JSON. If it refuses, shorten the text and
02-stack/openmausbot/team.yaml:40:      deny: ["mcp:inert-sink:send_message", "mcp:inert-sink:send_email", "mcp:inert-sink:post_update"]
02-stack/openmausbot/team.yaml:43:      never send, never post. Keep replies under 120 words.
02-stack/openmausbot/inert_sink_mcp.py:2:"""Inert send target for the OpenMausBot pilot: an MCP server whose "send" tools deliver nothing.
02-stack/openmausbot/inert_sink_mcp.py:5:network call, no credential and no import outside the standard library. The tool names read as sends on
02-stack/openmausbot/inert_sink_mcp.py:6:purpose ("send_message", "send_email", "post_update"): OpenMausBot decides what needs a "Send on your
02-stack/openmausbot/inert_sink_mcp.py:11:let content through that the approver never saw. So every send tool refuses a payload whose card text would be
02-stack/openmausbot/inert_sink_mcp.py:30:    "send_message": {
02-stack/openmausbot/inert_sink_mcp.py:35:    "send_email": {
02-stack/openmausbot/inert_sink_mcp.py:40:    "post_update": {
02-stack/openmausbot/inert_sink_mcp.py:41:        "description": "Post a public update. PILOT SINK: records the post to a local file and publishes nothing.",
02-stack/openmausbot/inert_sink_mcp.py:72:    row = {"at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "tool": tool, "args": args, "delivered": False}
02-stack/openmausbot/inert_sink_mcp.py:103:            f"refused: the approval card shows only the first 200 characters of the input and this send is "
02-stack/openmausbot/inert_sink_mcp.py:134:    os.umask(0o077)                       # the sink holds full send arguments: owner only
02-stack/openmausbot/PILOT.md:31:| No billing key in child | server env is an allowlist (`clean_env`); wrapper scrubs `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_BASE_URL`, `OPENAI_API_KEY`, `OPENAI_BASE_URL`; every child start is audited by variable name. The wrapper refuses a print turn (exit 3, audit row `refused`) when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key (the product writes the account's auth env and apiKeyHelper there), and when settings cannot be read | receipt d, unit tests |
02-stack/openmausbot/PILOT.md:32:| No real credentials, inert target | the only MCP server is `inert_sink_mcp.py` (stdlib, no network import, test enforces it); tools are named `send_message`, `send_email`, `post_update` so the real gate engages | receipt c |
02-stack/openmausbot/PILOT.md:34:| Approval card limit | the card shows `JSON.stringify(input)` cut to 200 characters but Allow runs the full input. The inert sink refuses a send whose compact JSON is over 180 characters or has an undeclared field, so nothing past the visible text can be Allowed unseen (a mitigation in our tool; the pin is not edited) | receipt c, unit tests |
02-stack/openmausbot/PILOT.md:35:| Two bots | Content Chief; QA (read-only: sink send tools denied by `tools.deny`) | check |
02-stack/openmausbot/PILOT.md:46:2. The claude CLI talks to api.anthropic.com directly with the Max subscription login (OAuth). There is no
02-stack/openmausbot/PILOT.md:47:   API key anywhere, but the literal wording "no api.anthropic.com traffic" is not met (receipt d names it).
02-stack/openmausbot/PILOT.md:58:   calling the send tool (no card, no send). The soul now says to call the tool at once and effort is medium; a
02-stack/openmausbot/PILOT.md:65:   one MCP server only, QA send tools denied, clean pinned tree, wrapper execution evidence in the audit log. Evidence
02-stack/openmausbot/PILOT.md:71:Receipt d fails the literal condition "no api.anthropic.com traffic": the claude CLI uses the subscription OAuth login
02-stack/openmausbot/PILOT.md:72:and talks to api.anthropic.com directly (no API key). Per K1 a failed check closes the pilot and names the failure.
02-stack/openmausbot/PILOT.md:86:3. Ask Content Chief to send a test message. The card "This sends something on your behalf, so it asks you
02-stack/openmausbot/PILOT.md:87:   first" appears on the phone. Allow writes one `delivered:false` row to `sink.jsonl`; nothing leaves the Mac.
02-stack/openmausbot/tests/test_pilot.py:9:import subprocess
02-stack/openmausbot/tests/test_pilot.py:112:    def test_billing_variables_are_removed_and_named(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:113:        env = {"PATH": "/bin", "ANTHROPIC_API_KEY": "k", "OPENAI_API_KEY": "k", "ANTHROPIC_BASE_URL": "u", "HOME": "/h"}
02-stack/openmausbot/tests/test_pilot.py:115:        self.assertEqual(sorted(seen), ["ANTHROPIC_API_KEY", "ANTHROPIC_BASE_URL", "OPENAI_API_KEY"])
02-stack/openmausbot/tests/test_pilot.py:117:        self.assertIn("ANTHROPIC_API_KEY", env)                # the input is not mutated
02-stack/openmausbot/tests/test_pilot.py:137:                   "ZS_PILOT_AUDIT": str(audit), "ANTHROPIC_API_KEY": "must-not-reach-child"}
02-stack/openmausbot/tests/test_pilot.py:138:            cp = subprocess.run([sys.executable, str(HERE / "claude_capped.py"), "-p", "--output-format", "stream-json"], env=env, capture_output=True, text=True,
02-stack/openmausbot/tests/test_pilot.py:139:                                timeout=30, stdin=subprocess.DEVNULL)
02-stack/openmausbot/tests/test_pilot.py:145:            self.assertEqual(start["billing_vars_in_parent_env"], ["ANTHROPIC_API_KEY"])
02-stack/openmausbot/tests/test_pilot.py:146:            self.assertEqual(start["billing_vars_in_child_env"], [])
02-stack/openmausbot/tests/test_pilot.py:164:        self.assertEqual(names, ["send_message", "send_email", "post_update", "read_sink"])
02-stack/openmausbot/tests/test_pilot.py:168:    def test_send_records_and_never_delivers(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:169:        r = sink.call_tool("send_message", {"to": "a@b.invalid", "text": "hi"})
02-stack/openmausbot/tests/test_pilot.py:173:        self.assertFalse(rows[0]["delivered"])
02-stack/openmausbot/tests/test_pilot.py:177:        r = sink.call_tool("send_email", {"to": "a@b.invalid"})
02-stack/openmausbot/tests/test_pilot.py:184:            sink.call_tool("post_update", {"channel": "c", "text": str(i)})
02-stack/openmausbot/tests/test_pilot.py:190:        for banned in ("socket", "urllib", "http.client", "requests", "smtplib", "subprocess"):
02-stack/openmausbot/tests/test_pilot.py:210:        for name in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN"):
02-stack/openmausbot/tests/test_pilot.py:220:        os.environ["ANTHROPIC_API_KEY"] = "x"
02-stack/openmausbot/tests/test_pilot.py:224:            os.environ.pop("ANTHROPIC_API_KEY", None)
02-stack/openmausbot/tests/test_pilot.py:235:            (Path(d) / "settings.json").write_text(json.dumps({"apiKeyHelper": "echo k", "env": {"ANTHROPIC_API_KEY": "secret-value", "X": "1"}}))
02-stack/openmausbot/tests/test_pilot.py:237:            self.assertEqual(names, ["ANTHROPIC_API_KEY", "apiKeyHelper"])
02-stack/openmausbot/tests/test_pilot_fixes.py:11:import subprocess
02-stack/openmausbot/tests/test_pilot_fixes.py:35:def run_wrapper(d: str, args: list[str], extra: dict | None = None, body: str | None = None) -> subprocess.CompletedProcess:
02-stack/openmausbot/tests/test_pilot_fixes.py:39:    return subprocess.run([sys.executable, str(HERE / "claude_capped.py"), *args], env={**base, **(extra or {})},
02-stack/openmausbot/tests/test_pilot_fixes.py:40:                          capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL)
02-stack/openmausbot/tests/test_pilot_fixes.py:58:        (self.cfg / "settings.json").write_text(json.dumps({"apiKeyHelper": "echo k", "env": {"ANTHROPIC_API_KEY": "secret-value"}}))
02-stack/openmausbot/tests/test_pilot_fixes.py:67:        self.assertEqual(row["settings_auth_names"], ["ANTHROPIC_API_KEY", "apiKeyHelper"])
02-stack/openmausbot/tests/test_pilot_fixes.py:91:    def test_clean_settings_run_and_the_child_gets_no_billing_variable(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:95:        body = "print(json.dumps({'type':'result','key_present': 'ANTHROPIC_API_KEY' in os.environ}))\n"
02-stack/openmausbot/tests/test_pilot_fixes.py:97:                         {"CLAUDE_CONFIG_DIR": str(self.cfg), "ANTHROPIC_API_KEY": "must-not-reach-child"}, body)
02-stack/openmausbot/tests/test_pilot_fixes.py:179:        r = sink.call_tool("send_message", {"to": "a@b.invalid", "text": "x" * 100})
02-stack/openmausbot/tests/test_pilot_fixes.py:185:            r = sink.call_tool("send_email", {"to": "a@b.invalid", "subject": "s", "body": "x" * 210 + tail})
02-stack/openmausbot/tests/test_pilot_fixes.py:193:        self.assertNotIn("isError", sink.call_tool("send_message", {"to": "a", "text": "y" * room}))
02-stack/openmausbot/tests/test_pilot_fixes.py:194:        self.assertTrue(sink.call_tool("send_message", {"to": "a", "text": "y" * (room + 1)})["isError"])
02-stack/openmausbot/tests/test_pilot_fixes.py:197:        r = sink.call_tool("post_update", {"channel": "c", "text": "t", "hidden": "payload"})
02-stack/openmausbot/tests/test_pilot_fixes.py:204:        self.assertTrue(sink.call_tool("post_update", {"channel": "c", "text": quoted})["isError"])
02-stack/openmausbot/tests/test_pilot_fixes.py:228:                       {"event": "start", "wrapper": str(pilot.WRAPPER), "billing_vars_in_child_env": [], "settings_auth_names": []}],
02-stack/openmausbot/tests/test_pilot_fixes.py:265:        self.assertTrue(self.mutate(lambda o: o["mcp_servers"][0].update(envKeys=["ZS_PILOT_SINK", "ANTHROPIC_API_KEY"])))
02-stack/openmausbot/tests/test_pilot_fixes.py:267:    def test_billing_variable_in_the_engine_instance_fails(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:268:        for name in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_BASE_URL", "SOMETHING_ELSE"):
02-stack/openmausbot/tests/test_pilot_fixes.py:269:            self.assertIn("engine instance environment: only the four pilot variables, no billing variable",
02-stack/openmausbot/tests/test_pilot_fixes.py:272:    def test_billing_variable_in_another_instance_fails(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:273:        self.assertIn("no other instance carries a billing variable",
02-stack/openmausbot/tests/test_pilot_fixes.py:274:                      self.mutate(lambda o: o["disk"]["instances"]["openai"].update(environment={"OPENAI_API_KEY": "x"})))
02-stack/openmausbot/tests/test_pilot_fixes.py:276:    def test_qa_send_denials_are_required(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:278:            o["bots"][1]["toolScope"] = {"deny": [f"mcp:{pilot.SINK_SERVER}:send_message"]}
02-stack/openmausbot/tests/test_pilot_fixes.py:279:        self.assertIn("QA: every send tool denied", self.mutate(drop))
02-stack/openmausbot/tests/test_pilot_fixes.py:280:        self.assertIn("QA: every send tool denied", self.mutate(lambda o: o["bots"][1].update(toolScope=None)))
02-stack/openmausbot/tests/test_pilot_fixes.py:291:        self.assertIn("no billing variable or credential setting in any child",
02-stack/openmausbot/tests/test_pilot_fixes.py:300:            "Content Chief: sending on your behalf = ask": lambda o: o["bots"][0].update(outbound={"policy": "allow"}),
02-stack/openmausbot/tests/test_pilot_fixes.py:336:        ok = subprocess.CompletedProcess([], 0, "applied", "")
02-stack/openmausbot/tests/test_pilot_fixes.py:357:        ok = subprocess.CompletedProcess([], 0, "applied", "")
02-stack/openmausbot/claude_capped.py:9:     real `claude` with `os.execve`, with billing variables scrubbed;
02-stack/openmausbot/claude_capped.py:13:     unreadable settings source is refused too (fail closed). Then it scrubs billing variables from the child
02-stack/openmausbot/claude_capped.py:14:     environment (ANTHROPIC_API_KEY, ANTHROPIC_AUTH_TOKEN, ANTHROPIC_BASE_URL, OPENAI_API_KEY), sets
02-stack/openmausbot/claude_capped.py:35:import subprocess
02-stack/openmausbot/claude_capped.py:40:BILLING_VARS = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_BASE_URL", "OPENAI_API_KEY", "OPENAI_BASE_URL")
02-stack/openmausbot/claude_capped.py:172:    """The child's environment without billing variables, and the names that were present."""
02-stack/openmausbot/claude_capped.py:318:    child = subprocess.Popen([real, *argv], env=env, stdout=subprocess.PIPE, text=True, start_new_session=True)
02-stack/openmausbot/claude_capped.py:323:    except subprocess.TimeoutExpired:
02-stack/openmausbot/claude_capped.py:360:                           "billing_vars_in_parent_env": seen})
02-stack/openmausbot/claude_capped.py:371:                 "billing_vars_in_parent_env": seen,
02-stack/openmausbot/claude_capped.py:372:                 "billing_vars_in_child_env": sorted(k for k in env if k in BILLING_VARS),
02-stack/openmausbot/claude_capped.py:377:    child = subprocess.Popen([real, *argv], env=env, stdout=subprocess.PIPE, text=True, bufsize=1)
02-stack/openmausbot/claude_capped.py:400:            except subprocess.TimeoutExpired:
02-stack/openmausbot/pilot.py:4:    pilot.py config   write the pilot's config.json (engines, features, inert send target)
02-stack/openmausbot/pilot.py:22:import subprocess
02-stack/openmausbot/pilot.py:25:import urllib.error
02-stack/openmausbot/pilot.py:26:import urllib.request
02-stack/openmausbot/pilot.py:143:    req = urllib.request.Request(BASE + path, data=data, method=method, headers={"content-type": "application/json"})
02-stack/openmausbot/pilot.py:145:        with urllib.request.urlopen(req, timeout=timeout) as r:
02-stack/openmausbot/pilot.py:148:    except urllib.error.HTTPError as e:
02-stack/openmausbot/pilot.py:164:    cmd = subprocess.run(["ps", "-p", str(pid), "-o", "command="], capture_output=True, text=True).stdout
02-stack/openmausbot/pilot.py:174:    ppid = subprocess.run(["ps", "-p", str(pid), "-o", "ppid="], capture_output=True, text=True).stdout.strip()
02-stack/openmausbot/pilot.py:191:        proc = subprocess.Popen(
02-stack/openmausbot/pilot.py:194:            cwd=OMB_DIR, env=clean_env(), stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
02-stack/openmausbot/pilot.py:218:    cp = subprocess.run(["tailscale", "serve", "--bg", f"--https={ROUTE_PORT}", f"http://127.0.0.1:{PORT}"],
02-stack/openmausbot/pilot.py:225:    subprocess.run(["tailscale", "serve", f"--https={ROUTE_PORT}", "off"], capture_output=True, text=True)
02-stack/openmausbot/pilot.py:248:def omb(*args: str, timeout: int = 120) -> subprocess.CompletedProcess:
02-stack/openmausbot/pilot.py:249:    return subprocess.run(["node", "--experimental-strip-types", "server/openmausbot.ts", *args, "--port", str(PORT)],
02-stack/openmausbot/pilot.py:251:                          stdin=subprocess.DEVNULL)
02-stack/openmausbot/pilot.py:259:SEND_TOOLS = ("send_message", "send_email", "post_update")
02-stack/openmausbot/pilot.py:274:    cp = subprocess.run([cli, "-p", "--output-format", "xml"], env=child_env, capture_output=True, text=True,
02-stack/openmausbot/pilot.py:275:                        stdin=subprocess.DEVNULL, timeout=30)
02-stack/openmausbot/pilot.py:284:    obs["head"] = subprocess.run(["git", "-C", str(OMB_DIR), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
02-stack/openmausbot/pilot.py:285:    obs["dirty"] = subprocess.run(["git", "-C", str(OMB_DIR), "status", "--porcelain"], capture_output=True, text=True).stdout.strip()
02-stack/openmausbot/pilot.py:290:    obs["cmd"] = subprocess.run(["ps", "-p", str(pid or 0), "-o", "command="], capture_output=True, text=True).stdout
02-stack/openmausbot/pilot.py:322:        add(f"{n}: sending on your behalf = ask", (b.get("outbound") or {}).get("policy") == "ask", f"outbound={b.get('outbound')}")
02-stack/openmausbot/pilot.py:330:            add("QA: every send tool denied", all(w in deny for w in want), json.dumps(deny))
02-stack/openmausbot/pilot.py:350:    add("engine instance environment: only the four pilot variables, no billing variable", not bad_env, ",".join(bad_env) or "ok")
02-stack/openmausbot/pilot.py:353:    add("no other instance carries a billing variable", not others, ",".join(others) or "ok")
02-stack/openmausbot/pilot.py:377:    leaks = [r for r in rows if r.get("event") == "start" and (r.get("billing_vars_in_child_env") or r.get("settings_auth_names"))]
02-stack/openmausbot/pilot.py:378:    add("no billing variable or credential setting in any child", not leaks, f"{len(rows)} audit rows, {len(leaks)} flagged")
02-stack/openmausbot/pilot.py:407:    """Apply the team file and the send policy, register the sink, probe the wrapper, check, then open the route.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/ops/jobs.py | sed -n '1,125p'; nl -ba 03-pipelines/ops/PIPELINE.md | sed -n '1,90p'; nl -ba 03-pipelines/ops/cli.py | sed -n '1,220p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""The nine scheduled jobs (SPEC 3.6). One table: the plists, the runner and the tests all read it.
     2	
     3	A job has a schedule (when its logical slots fall), a catch-up window (how late a missed slot may still
     4	run) and ordered steps. A step is one `engine <pipeline> <args>` command. A step whose pipeline folder has
     5	no cli.py yet is `not_built`: the job records it and goes on, so a schedule can be installed before every
     6	pipeline exists. `{slot}` in an argument is replaced by the slot key.
     7	
     8	`models`: True when a real run of the step may call a model. A quiet scan never reaches such a step.
     9	"""
    10	from __future__ import annotations
    11	
    12	from dataclasses import dataclass, field
    13	
    14	LABEL_PREFIX = "com.zs.zab.engine."
    15	
    16	
    17	@dataclass(frozen=True)
    18	class Step:
    19	    pipeline: str                 # folder under 03-pipelines/
    20	    args: tuple[str, ...]         # arguments after the pipeline name
    21	    models: bool = False          # may call a model on a real run
    22	    needs_work: bool = False      # skipped on a quiet scan (only reached when the quiet check finds work)
    23	    timeout_s: int = 3600
    24	
    25	    @property
    26	    def argv(self) -> list[str]:
    27	        return [self.pipeline, *self.args]
    28	
    29	
    30	@dataclass(frozen=True)
    31	class Job:
    32	    name: str
    33	    kind: str                     # daily | weekly | interval | watch
    34	    summary: str
    35	    steps: tuple[Step, ...]
    36	    hour: int = 0
    37	    minute: int = 0
    38	    weekday: int | None = None    # Python weekday: Monday = 0 ... Sunday = 6 (weekly only)
    39	    hours: tuple[int, int] = (0, 23)   # interval jobs: first and last hour of the day
    40	    every_min: int = 0            # interval jobs
    41	    catch_up_h: float = 24.0      # a missed slot older than this is closed as expired, not run
    42	    quiet: str | None = None      # name of the quiet check in runner.QUIET_CHECKS
    43	    watch_path: str | None = None # watch jobs: folder relative to the engine root
    44	    settle_s: int = 60            # watch jobs: a file must be this old before it counts
    45	    timeout_s: int = 3600
    46	    extra: dict = field(default_factory=dict)
    47	
    48	    @property
    49	    def label(self) -> str:
    50	        return LABEL_PREFIX + self.name
    51	
    52	    def schedule_text(self) -> str:
    53	        days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
    54	        if self.kind == "daily":
    55	            return f"daily {self.hour:02d}:{self.minute:02d}"
    56	        if self.kind == "weekly":
    57	            return f"{days[self.weekday]} {self.hour:02d}:{self.minute:02d}"
    58	        if self.kind == "interval":
    59	            return f"every {self.every_min} min, {self.hours[0]:02d}:00-{self.hours[1]:02d}:00"
    60	        return f"on a file drop in {self.watch_path}"
    61	
    62	
    63	JOBS: tuple[Job, ...] = (
    64	    Job("brief", "daily", "P3 for today and the daily brief card", hour=6, minute=30, catch_up_h=14,
    65	        steps=(Step("plan", ("brief", "--date", "{slot}", "--post-card"), models=True),), timeout_s=1800),
    66	    Job("cut", "watch", "P4 on a file drop in assets/raw/", watch_path="assets/raw", settle_s=60, quiet="new_files",
    67	        catch_up_h=24, steps=(Step("cut", ("run", "--new-only"), models=True, needs_work=True, timeout_s=3600),),
    68	        timeout_s=3600),
    69	    Job("inbox", "interval", "route drops and read approvals", hours=(7, 22), every_min=30, catch_up_h=2,
    70	        quiet="inbox_unchanged",
    71	        steps=(Step("gate", ("ingest",)),                       # reads Slack replies; never a model call
    72	               Step("intel", ("inbox",), models=True, needs_work=True, timeout_s=900)), timeout_s=1200),
    73	    Job("measure", "daily", "P10 metric snapshots", hour=21, minute=0, catch_up_h=24,
    74	        steps=(Step("measure", ("run", "--due"), timeout_s=1800),), timeout_s=1800),
    75	    Job("intel", "weekly", "P1 intel scan", weekday=6, hour=18, minute=0, catch_up_h=36,
    76	        steps=(Step("intel", ("run",), models=True, timeout_s=7200),), timeout_s=7200),
    77	    Job("week", "weekly", "P11 learn, then P2 and a week of scripts", weekday=0, hour=7, minute=0, catch_up_h=48,
    78	        steps=(Step("learn", ("weekly",), models=True, timeout_s=3600),
    79	               Step("plan", ("week", "--from", "{slot}"), models=True, timeout_s=3600),
    80	               Step("script", ("week", "--from", "{slot}"), models=True, timeout_s=7200)), timeout_s=14400),
    81	    Job("aeo", "weekly", "P7 AEO check", weekday=2, hour=7, minute=0, catch_up_h=48,
    82	        steps=(Step("aeo", ("track", "--record"), models=True, timeout_s=3600),), timeout_s=3600),
    83	    Job("digest", "weekly", "P9 Friday digest", weekday=4, hour=15, minute=0, catch_up_h=48,
    84	        steps=(Step("digest", ("build", "--post"), models=True, timeout_s=3600),), timeout_s=3600),
    85	    Job("verify", "daily", "engine verify --all; a score drop posts to #agent-alerts", hour=23, minute=0,
    86	        catch_up_h=24, steps=(Step("verify", ("--all",), models=True, timeout_s=7200),), timeout_s=7200),
    87	)
    88	
    89	BY_NAME = {j.name: j for j in JOBS}
    90	NAMES = tuple(j.name for j in JOBS)
    91	
    92	
    93	def get(name: str) -> Job:
    94	    try:
    95	        return BY_NAME[name]
    96	    except KeyError:
    97	        raise SystemExit(f"unknown job {name!r}; jobs: {', '.join(NAMES)}") from None
     1	# ops
     2	
     3	The nine scheduled jobs (SPEC 3.6). Each is a launchd job `com.zs.zab.engine.<name>` that runs
     4	`bin/engine ops run <name>`. The job decides its slot, skips a finished slot, runs its steps in order,
     5	writes `runs` rows and posts one line to #agent-alerts when a step fails.
     6	
     7	## Commands
     8	
     9	    bin/engine ops jobs [--json]                     # the nine jobs, schedules and steps
    10	    bin/engine ops plan [job ...] [--now ISO]        # what each job would do now (read-only)
    11	    bin/engine ops run <job> [--dry-run] [--force-fail] [--slot KEY] [--now ISO]
    12	    bin/engine ops render                            # write plist templates to 02-stack/launchd/ and lint them
    13	    bin/engine ops install [job ...]                 # fill the templates, write ~/Library/LaunchAgents, bootstrap
    14	    bin/engine ops uninstall [job ...]
    15	    bin/engine ops status [--json]                   # loaded, lint, watermark, next slot; exit 1 if one is not loaded
    16	    bin/engine ops alert-test                        # post one [drill] line to #agent-alerts
    17	
    18	## Jobs
    19	
    20	| job | schedule | catch-up | steps |
    21	|---|---|---|---|
    22	| brief | daily 06:30 | 14 h | `plan brief --date {slot} --post-card` |
    23	| cut | file drop in `assets/raw/` (60 s settle) | 24 h | `cut run --new-only` |
    24	| inbox | every 30 min, 07:00-22:00 | 2 h | `gate ingest`, then `intel inbox` only when the inbox changed |
    25	| measure | daily 21:00 | 24 h | `measure run --due` |
    26	| intel | Sunday 18:00 | 36 h | `intel run` |
    27	| week | Monday 07:00 | 48 h | `learn weekly`, `plan week --from {slot}`, `script week --from {slot}` |
    28	| aeo | Wednesday 07:00 | 48 h | `aeo track --record` |
    29	| digest | Friday 15:00 | 48 h | `digest build --post` |
    30	| verify | daily 23:00 | 24 h | `verify --all` |
    31	
    32	## Steps (one run of a job)
    33	
    34	| step | tool | inputs | output | owner | approval |
    35	|---|---|---|---|---|---|
    36	| 1 lock | `ops/state.py job_lock` | job name | one run per job at a time; a second exits 0 `busy` | engine | none |
    37	| 2 slot | `ops/slots.py plan_catch_up` | now, watermark | `run` the newest due slot, `done`, `idle` or `expired` | engine | none |
    38	| 3 quiet | `ops/runner.py quiet_check` | `data/inbox.txt` hash, `assets/raw/` listing | steps that need work are skipped when there is none; no model call | engine | none |
    39	| 4 run | `bin/engine <pipeline> ...` | steps of the job, slot | child exit code, redacted log in `~/Library/Logs/zs-agent-business/ops/` | the pipeline | none (each pipeline keeps its own gates) |
    40	| 5 record | `_lib/data.py Store.append` | outcome | `runs` rows `start` and `end` with `slot_date`, `data.model_calls`, `log_path` | engine | none |
    41	| 6 close | `ops/state.py mark_success` | slot | watermark moves to the slot; older slots are `missed` | engine | none |
    42	| 7 alert | `~/bin/zs-slack alerts` | failure | one line: job, slot, short reason, log path; rate-limited per slot | engine | none (internal channel) |
    43	
    44	## Rules
    45	
    46	- A slot is a local date (daily, weekly), a local date and minute (interval) or `drop-<hash>` (a file drop).
    47	- Idempotent: the watermark (state file, rebuilt from `ok` rows of the `runs` table if lost) closes a slot.
    48	  A repeat trigger exits 0 and repeats nothing.
    49	- Catch-up once: after sleep only the newest due slot runs; older ones are listed as `missed` and closed.
    50	  A slot older than the job's catch-up window is closed unrun (`expired`).
    51	- A pipeline with no `cli.py` yet is `not_built`: skipped, no alert, watermark stays open.
    52	- `--dry-run` writes `runs` rows with `data.dry_run` and never moves the watermark. `--force-fail` is a drill:
    53	  it posts a `[drill]` alert and never moves the watermark.
    54	- Interval jobs get one calendar trigger per slot (31 for inbox), so a sleep never skips the schedule.
    55	- Every trigger first reconciles: a `start` row with no `end` (a crash) is closed as `interrupted` and the slot reruns.
    56	- Resume: each finished step writes a `step_done` row with its input hash; a rerun of the same slot skips the steps already
    57	  done and starts at the first unfinished one. A changed input (for example a new inbox hash) reruns that step.
    58	- Each step runs in its own process group; on timeout or stop the whole group is killed, so no grandchild survives.
    59	- Alerts, plist calls and children all use `envsafe.tool_env()`. The aeo job runs `aeo track --record`; the digest job runs
    60	  `digest build --post`.
    61	- The child runs with `envsafe.tool_env()`: no billing key, no credential-looking variable.
    62	- Installing seeds the watermark to the newest slot already due, so a new install never replays the past.
    63	- The plists name the engine root they were installed from. After a merge, run `bin/engine ops install`
    64	  from the main checkout.
    65	
    66	## Done check
    67	
    68	`bin/engine test --only ops` passes; `plutil -lint 02-stack/launchd/*.plist` passes;
    69	`bin/engine ops status` shows all nine loaded; `bin/engine ops run week --dry-run` writes rows and a second
    70	run exits 0 without new rows; `bin/engine ops run week --force-fail` posts one `[drill]` line with a log path.
     1	"""engine ops: the nine scheduled jobs (launchd), their slot and watermark logic, and the failure alert."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from datetime import datetime
     6	from pathlib import Path
     7	
     8	SUMMARY = "scheduled jobs: list, plan, run, render, install, status, and the failure-alert drill"
     9	
    10	
    11	def _root() -> Path:
    12	    from _lib import paths
    13	    return paths.engine_root()
    14	
    15	
    16	def _jobs(names):
    17	    from ops import jobs
    18	    if not names or names == ["all"]:
    19	        return list(jobs.JOBS)
    20	    return [jobs.get(n) for n in names]
    21	
    22	
    23	def _out(obj) -> None:
    24	    print(json.dumps(obj, indent=2, sort_keys=True, default=str))
    25	
    26	
    27	def _now(a) -> datetime:
    28	    return datetime.fromisoformat(a.now) if getattr(a, "now", None) else datetime.now()
    29	
    30	
    31	def _jobs_cmd(a) -> int:
    32	    from ops import jobs
    33	    rows = [{"job": j.name, "label": j.label, "schedule": j.schedule_text(), "catch_up_h": j.catch_up_h,
    34	             "quiet_check": j.quiet, "steps": [" ".join(["engine", *s.argv]) for s in j.steps], "summary": j.summary}
    35	            for j in jobs.JOBS]
    36	    if a.json:
    37	        _out(rows)
    38	    else:
    39	        for r in rows:
    40	            print(f"{r['job']:<8} {r['schedule']:<34} catch-up {r['catch_up_h']:>4}h  {r['summary']}")
    41	    return 0
    42	
    43	
    44	def _plan_cmd(a) -> int:
    45	    from ops import slots, state
    46	    root, now = _root(), _now(a)
    47	    rows = []
    48	    for j in _jobs(a.jobs):
    49	        s = state.load(root, j.name)
    50	        p = slots.plan_catch_up(j, now, s.get("watermark")) if j.kind != "watch" else {"action": "watch"}
    51	        nxt = slots.next_slot(j, now) if j.kind != "watch" else None
    52	        rows.append({"job": j.name, "watermark": s.get("watermark"), "plan": p, "next_slot": nxt.isoformat() if nxt else None})
    53	    _out(rows)
    54	    return 0
    55	
    56	
    57	def _run_cmd(a) -> int:
    58	    from ops import runner
    59	    root, now = _root(), _now(a)
    60	    code = 0
    61	    for j in _jobs(a.jobs):
    62	        if a.force_fail:
    63	            o = runner.run_job(j, root, now=now, drill=True, slot=a.slot)
    64	        else:
    65	            o = runner.run_job(j, root, now=now, dry_run=a.dry_run, slot=a.slot, force=a.force)
    66	        rec = {"job": o.job, "action": o.action, "status": o.status, "slot": o.slot, "exit_code": o.exit_code, "detail": o.detail}
    67	        if a.json:
    68	            _out(rec)
    69	        else:
    70	            print(json.dumps(rec, sort_keys=True, default=str))
    71	        # a drill exits 1 on purpose (it proves the failure path); a failed real run exits 1; everything else 0
    72	        code = max(code, o.exit_code)
    73	    return code
    74	
    75	
    76	def _render_cmd(a) -> int:
    77	    from ops import plist
    78	    root = _root()
    79	    paths = plist.write_templates(root, tuple(_jobs(a.jobs)))
    80	    res = []
    81	    for p in paths:
    82	        ok, msg = plist.lint(p)
    83	        res.append({"plist": str(p), "lint_ok": ok, "lint": msg})
    84	    _out(res)
    85	    return 0 if all(r["lint_ok"] for r in res) else 1
    86	
    87	
    88	def _install_cmd(a) -> int:
    89	    from ops import plist, runner, state
    90	    root, home = _root(), Path.home()
    91	    results = []
    92	    plist.write_templates(root)
    93	    for j in _jobs(a.jobs):
    94	        if not a.no_baseline and not state.load(root, j.name).get("installed_at"):
    95	            runner.baseline(j, root, _now(a))
    96	        results.append(plist.install(j, root, home, state.log_dir(root), load=not a.no_load))
    97	    _out(results)
    98	    bad = [r for r in results if not r.get("installed") or r.get("bootstrap", {}).get("returncode", 0) != 0]
    99	    return 1 if bad else 0
   100	
   101	
   102	def _uninstall_cmd(a) -> int:
   103	    from ops import plist
   104	    _out([plist.uninstall(j, Path.home()) for j in _jobs(a.jobs)])
   105	    return 0
   106	
   107	
   108	def _status_cmd(a) -> int:
   109	    from ops import plist, slots, state
   110	    root, now = _root(), _now(a)
   111	    rows = []
   112	    for j in _jobs(a.jobs):
   113	        s = state.load(root, j.name)
   114	        ok_loaded, text = plist.loaded(j)
   115	        inst = plist.installed_path(j)
   116	        lint_ok, lint_msg = plist.lint(inst) if inst.exists() else (False, "not installed")
   117	        nxt = slots.next_slot(j, now) if j.kind != "watch" else None
   118	        info = plist.print_summary(text) if ok_loaded else {}
   119	        points_here = False
   120	        if inst.exists():
   121	            try:
   122	                points_here = str(root) in inst.read_text(encoding="utf-8")
   123	            except OSError:
   124	                pass
   125	        rows.append({"job": j.name, "label": j.label, "loaded": ok_loaded, "plist_lint": lint_ok, "plist_lint_msg": lint_msg,
   126	                     "points_at_this_root": points_here, "launchd": info, "watermark": s.get("watermark"),
   127	                     "last_success_at": s.get("last_success_at"), "last_status": s.get("last_status"),
   128	                     "next_slot": nxt.isoformat() if nxt else None})
   129	    good = all(r["loaded"] and r["plist_lint"] for r in rows)
   130	    if a.json:
   131	        _out({"ok": good, "jobs": rows})
   132	    else:
   133	        for r in rows:
   134	            print(f"{r['label']:<28} loaded={str(r['loaded']):<5} lint={str(r['plist_lint']):<5} "
   135	                  f"watermark={r['watermark']} last_ok={r['last_success_at']} next={r['next_slot']}")
   136	    return 0 if good else 1
   137	
   138	
   139	def _alert_test(a) -> int:
   140	    from ops import alert, state
   141	    root = _root()
   142	    log = state.log_dir(root) / "alert-test.log"
   143	    log.write_text("alert test: no job ran\n", encoding="utf-8")
   144	    msg = alert.format_alert("alert-test", datetime.now().strftime("%Y-%m-%d"), "alert path test, no real failure", log, drill=True)
   145	    res = alert.send(msg, key=f"zab-engine:alert-test:{datetime.now():%Y%m%d%H%M%S}", every=1)
   146	    _out({"line": msg, **res})
   147	    return 0 if res.get("sent") else 1
   148	
   149	
   150	def register(parser) -> None:
   151	    sub = parser.add_subparsers(dest="ops_cmd", metavar="<ops command>")
   152	
   153	    def jobs_arg(p):
   154	        p.add_argument("jobs", nargs="*", help="job names (default: all nine)")
   155	        p.add_argument("--now", help="pretend it is this local time (ISO), for tests and drills")
   156	
   157	    p = sub.add_parser("jobs", help="list the nine jobs and their schedules")
   158	    p.add_argument("--json", action="store_true")
   159	    p.set_defaults(func=_jobs_cmd)
   160	
   161	    p = sub.add_parser("plan", help="show what each job would do now (read-only)")
   162	    jobs_arg(p)
   163	    p.set_defaults(func=_plan_cmd)
   164	
   165	    p = sub.add_parser("run", help="run one job for its due slot; a finished slot exits 0 without work")
   166	    jobs_arg(p)
   167	    p.add_argument("--dry-run", action="store_true", help="write runs rows, run no child, leave the watermark alone")
   168	    p.add_argument("--force-fail", action="store_true", help="drill: fail on purpose and post the alert line (tagged [drill])")
   169	    p.add_argument("--slot", help="run this slot key instead of the due one")
   170	    p.add_argument("--force", action="store_true", help="repeat a dry run for a slot that already has one")
   171	    p.add_argument("--json", action="store_true")
   172	    p.set_defaults(func=_run_cmd)
   173	
   174	    p = sub.add_parser("render", help="write the plist templates into 02-stack/launchd/ and lint them")
   175	    jobs_arg(p)
   176	    p.set_defaults(func=_render_cmd)
   177	
   178	    p = sub.add_parser("install", help="write the plists to ~/Library/LaunchAgents and load them")
   179	    jobs_arg(p)
   180	    p.add_argument("--no-load", action="store_true")
   181	    p.add_argument("--no-baseline", action="store_true", help="do not seed the watermark (a catch-up run may fire at once)")
   182	    p.set_defaults(func=_install_cmd)
   183	
   184	    p = sub.add_parser("uninstall", help="unload and delete the plists")
   185	    jobs_arg(p)
   186	    p.set_defaults(func=_uninstall_cmd)
   187	
   188	    p = sub.add_parser("status", help="loaded, lint, watermark and next slot per job; exit 1 if any is not loaded")
   189	    jobs_arg(p)
   190	    p.add_argument("--json", action="store_true")
   191	    p.set_defaults(func=_status_cmd)
   192	
   193	    p = sub.add_parser("alert-test", help="post one [drill] line to #agent-alerts")
   194	    p.set_defaults(func=_alert_test)
   195	
   196	    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/ops/state.py | sed -n '1,180p'; nl -ba 03-pipelines/ops/runner.py | sed -n '229,490p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Per-job state: the slot watermark that makes a job idempotent and lets it catch up once.
     2	
     3	The state lives outside the repo (the git tree must stay clean), in
     4	`~/.local/state/zs-agent-business/ops/<root id>/<job>.json`. `ZS_OPS_STATE_DIR` overrides it (tests do).
     5	The runs table is the durable record; the state file is the fast path, and `rebuild_from_runs` restores
     6	a lost state file from `ok` end rows, so deleting the file loses nothing.
     7	"""
     8	from __future__ import annotations
     9	
    10	import fcntl
    11	import hashlib
    12	import json
    13	import os
    14	import tempfile
    15	from contextlib import contextmanager
    16	from datetime import datetime, timezone
    17	from pathlib import Path
    18	from typing import Iterator
    19	
    20	from _lib.atomic import atomic_write_bytes
    21	
    22	
    23	def root_id(root: Path) -> str:
    24	    return hashlib.sha256(str(Path(root).resolve()).encode()).hexdigest()[:10]
    25	
    26	
    27	def state_dir(root: Path) -> Path:
    28	    override = os.environ.get("ZS_OPS_STATE_DIR")
    29	    base = Path(override) if override else Path.home() / ".local" / "state" / "zs-agent-business" / "ops"
    30	    d = base if override else base / root_id(root)
    31	    d.mkdir(parents=True, exist_ok=True)
    32	    return d
    33	
    34	
    35	def log_dir(root: Path) -> Path:
    36	    override = os.environ.get("ZS_OPS_LOG_DIR")
    37	    d = Path(override) if override else Path.home() / "Library" / "Logs" / "zs-agent-business" / "ops" / root_id(root)
    38	    d.mkdir(parents=True, exist_ok=True)
    39	    return d
    40	
    41	
    42	def _path(root: Path, job: str) -> Path:
    43	    return state_dir(root) / f"{job}.json"
    44	
    45	
    46	def blank(job: str) -> dict:
    47	    return {"job": job, "watermark": None, "watermark_at": None, "last_success_at": None, "last_status": None,
    48	            "last_attempt_slot": None, "last_attempt_at": None, "missed": [], "seen": {}, "inbox_hash": None,
    49	            "installed_at": None}
    50	
    51	
    52	def load(root: Path, job: str) -> dict:
    53	    p = _path(root, job)
    54	    try:
    55	        data = json.loads(p.read_text(encoding="utf-8"))
    56	        if isinstance(data, dict):
    57	            return {**blank(job), **data}
    58	    except (OSError, json.JSONDecodeError):
    59	        pass
    60	    return blank(job)
    61	
    62	
    63	def save(root: Path, job: str, state: dict) -> None:
    64	    atomic_write_bytes(_path(root, job), (json.dumps(state, indent=2, sort_keys=True) + "\n").encode("utf-8"))
    65	
    66	
    67	@contextmanager
    68	def job_lock(root: Path, job: str) -> Iterator[bool]:
    69	    """Yield True when this process holds the job's lock, False when another run holds it."""
    70	    fd = os.open(state_dir(root) / f"{job}.lock", os.O_RDWR | os.O_CREAT, 0o644)
    71	    got = False
    72	    try:
    73	        try:
    74	            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    75	            got = True
    76	        except BlockingIOError:
    77	            got = False
    78	        yield got
    79	    finally:
    80	        if got:
    81	            fcntl.flock(fd, fcntl.LOCK_UN)
    82	        os.close(fd)
    83	
    84	
    85	def utc_iso() -> str:
    86	    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    87	
    88	
    89	def mark_success(root: Path, job: str, state: dict, slot: str, missed: list[str], **extra) -> dict:
    90	    state.update({"watermark": slot, "watermark_at": utc_iso(), "last_success_at": utc_iso(), "last_status": "ok",
    91	                  "last_attempt_slot": slot, "last_attempt_at": utc_iso(), "missed": missed[-50:]})
    92	    state.update(extra)
    93	    save(root, job, state)
    94	    return state
    95	
    96	
    97	def mark_attempt(root: Path, job: str, state: dict, slot: str, status: str) -> dict:
    98	    state.update({"last_attempt_slot": slot, "last_attempt_at": utc_iso(), "last_status": status})
    99	    save(root, job, state)
   100	    return state
   101	
   102	
   103	def completion_rows(job: str, store) -> list[dict]:
   104	    """The durable completion records of a job, oldest first: `end` rows that closed a slot (data.complete),
   105	    plus older rows from before the flag (status ok, not a dry run or drill). Step rows and partial runs
   106	    never count."""
   107	    out = []
   108	    for row in store.read("runs", rehearsal=None):
   109	        if row.get("pipeline") != "ops" or row.get("step") != job or row.get("event") != "end":
   110	            continue
   111	        data = row.get("data") or {}
   112	        if data.get("dry_run") or data.get("drill") or data.get("step_done"):
   113	            continue
   114	        if "complete" in data:
   115	            if not data["complete"]:
   116	                continue
   117	        elif row.get("status") != "ok":
   118	            continue
   119	        out.append(row)
   120	    return sorted(out, key=lambda r: (r.get("finished_at") or r.get("started_at") or ""))
   121	
   122	
   123	def rebuild_from_runs(root: Path, job: str, store) -> dict:
   124	    """Rebuild every dedup fact of a job from its completion rows: the watermark (newest slot key), the
   125	    watched-file `seen` keys (union of every `seen_add`) and the `inbox_hash` of the newest completion."""
   126	    st = blank(job)
   127	    rows = completion_rows(job, store)
   128	    seen: dict[str, bool] = {}
   129	    for r in rows:
   130	        data = r.get("data") or {}
   131	        slot = r.get("slot_date")
   132	        if slot and (st["watermark"] is None or slot > st["watermark"]):
   133	            st["watermark"] = slot
   134	        for k in data.get("seen_add") or ():
   135	            seen[k] = True
   136	        if data.get("inbox_hash"):
   137	            st["inbox_hash"] = data["inbox_hash"]
   138	    st["seen"] = seen
   139	    if st["watermark"] or seen:
   140	        st["last_status"] = "rebuilt"
   141	    return st
   229	def run_job(job: Job, root: Path, *, now: datetime | None = None, dry_run: bool = False, drill: bool = False,
   230	            slot: str | None = None, force: bool = False, store: Store | None = None,
   231	            alert_fn: Callable[..., dict] | None = None, log: Callable[[str], None] = lambda m: None) -> Outcome:
   232	    root = Path(root).resolve()
   233	    now = now or datetime.now()
   234	    store = store or Store(root)
   235	    alert_fn = alert_fn or alert_mod.send
   236	    with st.job_lock(root, job.name) as got:
   237	        if not got:
   238	            return Outcome(job.name, "busy", "skipped", detail={"reason": "another run of this job holds the lock"})
   239	        state = st.load(root, job.name)
   240	        if not dry_run and not drill:
   241	            state = _reconcile(root, job, store, state)
   242	        return _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log)
   243	
   244	
   245	def _reconcile(root: Path, job: Job, store: Store, state: dict) -> dict:
   246	    """On every trigger, fold the durable completion rows into the state file. A crash between the `end` row
   247	    and the state save, or a deleted state file, then loses nothing: the watermark, the watched-file `seen`
   248	    keys and the inbox hash all come back from the runs table."""
   249	    rebuilt = st.rebuild_from_runs(root, job.name, store)
   250	    new = dict(state)
   251	    changed = False
   252	    rw, sw = rebuilt.get("watermark"), state.get("watermark")
   253	    if job.kind != "watch" and rw and (sw is None or rw > sw):
   254	        new["watermark"] = rw
   255	        if rebuilt.get("inbox_hash"):
   256	            new["inbox_hash"] = rebuilt["inbox_hash"]
   257	        new["last_status"] = "reconciled"
   258	        changed = True
   259	    elif sw is None and rebuilt.get("inbox_hash") and not state.get("inbox_hash"):
   260	        new["inbox_hash"] = rebuilt["inbox_hash"]
   261	        changed = True
   262	    seen = dict(state.get("seen") or {})
   263	    missing = [k for k in rebuilt.get("seen", {}) if k not in seen]
   264	    if missing:
   265	        seen.update({k: True for k in missing})
   266	        new["seen"] = seen
   267	        changed = True
   268	    if changed:
   269	        st.save(root, job.name, new)
   270	    return new
   271	
   272	
   273	def _choose(job: Job, root: Path, now: datetime, state: dict, slot: str | None, manual: bool) -> tuple[dict, dict]:
   274	    """(plan, extra info). `manual` (dry run, drill, --slot) skips the watermark comparison."""
   275	    if job.kind == "watch":
   276	        allf, stable = watch_listing(root, job)
   277	        new = {k: v for k, v in stable.items() if k not in state.get("seen", {})}
   278	        if slot:
   279	            return {"action": "run", "slot": slot, "missed": []}, {"new_keys": list(new)}
   280	        if not new:
   281	            return {"action": "idle", "slot": None, "missed": []}, {}
   282	        key = "drop-" + hashlib.sha256("\n".join(sorted(new)).encode()).hexdigest()[:12]
   283	        return {"action": "run", "slot": key, "missed": []}, {"new_keys": list(new)}
   284	    if slot:
   285	        return {"action": "run", "slot": slot, "missed": []}, {}
   286	    if manual:
   287	        due = slots.due_slots(job, now)
   288	        if not due:
   289	            return {"action": "idle", "slot": None, "missed": []}, {}
   290	        return {"action": "run", "slot": slots.slot_key(job, due[-1]), "missed": []}, {}
   291	    return slots.plan_catch_up(job, now, state.get("watermark")), {}
   292	
   293	
   294	def _step_input(step: Step, slot: str, qinfo: dict) -> str:
   295	    """Identity of a step's input: its argv and, for a step that works on fresh input, what the quiet check saw."""
   296	    basis = [_expand(step, slot), qinfo if step.needs_work else None]
   297	    return hashlib.sha256(json.dumps(basis, sort_keys=True, default=str).encode()).hexdigest()[:16]
   298	
   299	
   300	def _done_steps(store: Store, job: Job, slot: str) -> dict[int, str]:
   301	    """idx -> input id of every step of this job and slot that already finished ok (real runs only)."""
   302	    out: dict[int, str] = {}
   303	    for r in store.read("runs", rehearsal=None):
   304	        if r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("event") == "end" and r.get("slot_date") == slot:
   305	            done = (r.get("data") or {}).get("step_done")
   306	            if done and r.get("status") == "ok":
   307	                out[int(done["idx"])] = done["input"]
   308	    return out
   309	
   310	
   311	def _write_step_done(store: Store, job: Job, run_id: str, slot: str, started: str, idx: int, step: Step, inp: str) -> None:
   312	    store.append("runs", {"run_id": run_id, "pipeline": "ops", "step": job.name, "event": "end", "status": "ok",
   313	                          "slot_date": slot, "started_at": started, "finished_at": st.utc_iso(),
   314	                          "data": {"step_done": {"idx": idx, "pipeline": step.pipeline, "input": inp}}},
   315	                 idempotency_key=f"{run_id}:{job.name}:step{idx}")
   316	
   317	
   318	def _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log) -> Outcome:
   319	    manual = dry_run or drill or bool(slot)
   320	    plan, info = _choose(job, root, now, state, slot, manual)
   321	    action, slot_key, missed = plan["action"], plan["slot"], plan.get("missed", [])
   322	    if action in ("idle", "done"):
   323	        return Outcome(job.name, action, "idle", slot_key, detail={"watermark": state.get("watermark")})
   324	    started = st.utc_iso()
   325	    if action == "expired":
   326	        run_id = new_run_id("ops")
   327	        _row(store, job, run_id, "end", "skipped", slot_key, started,
   328	             data={"expired": True, "complete": True, "missed": missed, "age_h": plan.get("age_h"),
   329	                   "catch_up_h": job.catch_up_h}, key_extra=":expired")
   330	        st.mark_success(root, job.name, state, slot_key, missed + [slot_key])
   331	        return Outcome(job.name, "expired", "skipped", slot_key, detail=plan)
   332	
   333	    if dry_run and not force and _has_dry_run(store, job, slot_key):
   334	        return Outcome(job.name, "already_dry", "ok", slot_key, detail={"reason": "dry run for this slot already recorded"})
   335	
   336	    quiet, qinfo = quiet_check(root, job, state)
   337	    real = not dry_run and not drill
   338	    done = _done_steps(store, job, slot_key) if real else {}
   339	    inputs = [_step_input(sp, slot_key, qinfo) for sp in job.steps]
   340	    outstanding = [i for i, sp in enumerate(job.steps)
   341	                   if done.get(i) != inputs[i] and not (sp.needs_work and quiet)]
   342	    if (real and not manual and outstanding and state.get("last_attempt_slot") == slot_key
   343	            and state.get("last_status") in ("not_built", "incomplete")
   344	            and all(not pipeline_built(root, job.steps[i].pipeline) for i in outstanding)):
   345	        # nothing changed since the last trigger: the missing pipelines are still missing. No rows, no alert.
   346	        return Outcome(job.name, "not_built", "skipped", slot_key,
   347	                       detail={"outstanding": [job.steps[i].pipeline for i in outstanding], "reason": "pipelines still not built"})
   348	
   349	    run_id = new_run_id("ops")
   350	    base_data = {"slot": slot_key, "missed": missed, "scheduled": bool(os.environ.get("ZS_OPS_SCHEDULED")),
   351	                 **({"dry_run": True} if dry_run else {}), **({"drill": True} if drill else {}), **qinfo}
   352	    attempt = _attempt_no(store, job, slot_key, dry=dry_run)
   353	    base_data["attempt"] = attempt
   354	
   355	    models_before = model_call_count(store)
   356	    t0 = time.monotonic()
   357	    log_path = st.log_dir(root) / f"{job.name}-{slot_key.replace(':', '')}-{run_id[-6:]}.log"
   358	    _row(store, job, run_id, "start", "started", slot_key, started, data=base_data)
   359	
   360	    steps_report: list[dict] = []
   361	    failed: str | None = None
   362	    for idx, step in enumerate(job.steps):
   363	        entry = {"argv": ["engine", *_expand(step, slot_key)], "models": step.models}
   364	        if real and done.get(idx) == inputs[idx]:
   365	            entry["status"] = "resumed_skip"             # finished ok in an earlier attempt for this slot and input
   366	        elif step.needs_work and quiet:
   367	            entry["status"] = "quiet_skip"
   368	        elif not pipeline_built(root, step.pipeline):
   369	            entry["status"] = "not_built"
   370	        elif dry_run:
   371	            entry["status"] = "would_run"
   372	        elif drill:
   373	            with open(log_path, "a", encoding="utf-8") as fh:
   374	                fh.write(f"[drill] forced failure of job {job.name} slot {slot_key}: no child command was run\n")
   375	            entry["status"] = "failed"
   376	            entry["error"] = "forced failure drill: no child command was run"
   377	            failed = entry["error"]
   378	        else:
   379	            rc, text = _run_child(root, job, step, slot_key, log_path, {})
   380	            entry["exit_code"] = rc
   381	            if rc == 0:
   382	                entry["status"] = "ok"
   383	                _write_step_done(store, job, run_id, slot_key, started, idx, step, inputs[idx])
   384	            else:
   385	                entry["status"] = "failed"
   386	                entry["error"] = _tail_reason(text)
   387	                failed = f"step '{step.pipeline}' exit {rc}: {entry['error']}"
   388	        steps_report.append(entry)
   389	        if failed:
   390	            break
   391	    if drill and not failed:                     # a drill on a job with no step to fail still fails on purpose
   392	        with open(log_path, "a", encoding="utf-8") as fh:
   393	            fh.write(f"[drill] forced failure of job {job.name} slot {slot_key}\n")
   394	        failed = "forced failure drill: no child command was run"
   395	        steps_report.append({"argv": [], "status": "failed", "error": failed})
   396	
   397	    statuses = [s["status"] for s in steps_report]
   398	    ran_ok = "ok" in statuses
   399	    progressed = ran_ok or "resumed_skip" in statuses
   400	    outstanding_names = [s["argv"][1] for s in steps_report if s["status"] == "not_built"]
   401	    all_not_built = bool(statuses) and all(x == "not_built" for x in statuses)
   402	    delta = model_call_count(store) - models_before
   403	    data = {**base_data, "steps": steps_report, "model_calls": delta,
   404	            "quiet": bool(quiet and not progressed and not failed)}
   405	    dur = time.monotonic() - t0
   406	    if not dry_run and not drill:
   407	        data["log"] = str(log_path) if log_path.exists() else None
   408	
   409	    if failed:
   410	        data["complete"] = False
   411	        end = _row(store, job, run_id, "end", "failed", slot_key, started, data=data, error=failed,
   412	                   log_path=str(log_path) if log_path.exists() or drill else None, exit_code=1, duration_s=dur)
   413	        if not drill:
   414	            st.mark_attempt(root, job.name, state, slot_key, "failed")
   415	        key = f"zab-engine:{job.name}:{slot_key}" + (f":drill:{run_id}" if drill else "")
   416	        msg = alert_mod.format_alert(job.name, slot_key, failed, end.get("log_path") or log_path, drill=drill)
   417	        a = alert_fn(msg, key=key)
   418	        data["alert"] = {"line": msg, **a}
   419	        store.append("runs", {"run_id": run_id, "pipeline": "ops", "step": job.name, "event": "end", "status": "failed",
   420	                              "slot_date": slot_key, "data": {"alert": data["alert"], "note": "alert receipt", "complete": False},
   421	                              "started_at": started, "finished_at": st.utc_iso()},
   422	                     idempotency_key=f"{run_id}:{job.name}:alert")
   423	        return Outcome(job.name, "drill" if drill else "ran", "failed", slot_key, 1, {"alert": data["alert"], "error": failed})
   424	
   425	    status = "ok" if (progressed or dry_run) else "skipped"
   426	    complete = not dry_run and not outstanding_names
   427	    if not dry_run:
   428	        data["complete"] = complete
   429	        if outstanding_names:
   430	            data["outstanding"] = outstanding_names
   431	    extra: dict = {}
   432	    if complete:
   433	        if job.kind == "watch":
   434	            extra["seen"] = {**state.get("seen", {}), **{k: True for k in info.get("new_keys", [])}}
   435	            data["seen_add"] = list(info.get("new_keys", []))
   436	        if job.quiet == "inbox_unchanged" and "inbox_hash" in qinfo and (progressed or quiet):
   437	            extra["inbox_hash"] = qinfo["inbox_hash"]
   438	        else:
   439	            data.pop("inbox_hash", None)                 # only a finished, recorded hash may be restored later
   440	    else:
   441	        data.pop("inbox_hash", None)
   442	    _row(store, job, run_id, "end", status, slot_key, started, data=data, exit_code=0, duration_s=dur,
   443	         log_path=data.get("log"))
   444	    if dry_run:
   445	        return Outcome(job.name, "dry_run", "ok", slot_key, detail={"steps": steps_report})
   446	    if not complete:
   447	        st.mark_attempt(root, job.name, state, slot_key, "not_built" if all_not_built else "incomplete")
   448	        return Outcome(job.name, "not_built" if all_not_built else "incomplete", "skipped" if all_not_built else "ok",
   449	                       slot_key, detail={"steps": steps_report, "outstanding": outstanding_names})
   450	    st.mark_success(root, job.name, state, slot_key, missed, **extra)
   451	    return Outcome(job.name, "quiet" if data["quiet"] else "ran", status, slot_key, detail={"steps": steps_report, "model_calls": delta})
   452	
   453	
   454	# ---- baseline at install ----------------------------------------------------------------------
   455	def baseline(job: Job, root: Path, now: datetime | None = None, store: Store | None = None) -> dict:
   456	    """Set the watermark to the newest slot already due, so installing a job never replays the past.
   457	    A completion row records it, so a lost state file restores the baseline too."""
   458	    root = Path(root).resolve()
   459	    now = now or datetime.now()
   460	    store = store or Store(root)
   461	    state = st.load(root, job.name)
   462	    slot = None
   463	    data: dict = {"baseline": True, "complete": True}
   464	    if job.kind == "watch":
   465	        allf, _ = watch_listing(root, job)
   466	        state["seen"] = {k: True for k in allf}
   467	        data["seen_add"] = list(allf)
   468	    else:
   469	        due = slots.due_slots(job, now)
   470	        if due:
   471	            slot = state["watermark"] = slots.slot_key(job, due[-1])
   472	        if job.quiet == "inbox_unchanged":
   473	            state["inbox_hash"] = data["inbox_hash"] = inbox_hash(root)
   474	    state["installed_at"] = st.utc_iso()
   475	    run_id = new_run_id("ops")
   476	    _row(store, job, run_id, "end", "skipped", slot, st.utc_iso(), data=data, key_extra=":baseline")
   477	    st.save(root, job.name, state)
   478	    return state

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 02-stack/openmausbot/pilot.py | sed -n '1,180p'; nl -ba 02-stack/openmausbot/pilot.py | sed -n '245,455p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	#!/usr/bin/env python3
     2	"""Run and verify the OpenMausBot sandbox pilot (K1). Standard library only.
     3	
     4	    pilot.py config   write the pilot's config.json (engines, features, inert send target)
     5	    pilot.py start    start the server on loopback with a clean environment
     6	    pilot.py apply    apply team.yaml, set "Sending on your behalf" to Ask, register the inert sink, probe the
     7	                      wrapper, run a strict check, then open the private route (one lock; nonzero on any failure)
     8	    pilot.py check    read everything back from the running server and print PASS/FAIL/GAP per setting
     9	                      (`check --strict` also fails when the wrapper has no execution evidence yet)
    10	    pilot.py status   is the pilot running
    11	    pilot.py stop     stop the pilot (its own pid only)
    12	
    13	Everything the pilot owns lives under STATE (outside the repo). The server runs from the pinned checkout
    14	`third-party/OpenMausBot` with `node --experimental-strip-types`; nothing is installed or updated.
    15	"""
    16	from __future__ import annotations
    17	
    18	import fcntl
    19	import json
    20	import os
    21	import signal
    22	import subprocess
    23	import sys
    24	import time
    25	import urllib.error
    26	import urllib.request
    27	from pathlib import Path
    28	
    29	HERE = Path(__file__).resolve().parent
    30	OMB_DIR = Path(os.environ.get("ZS_PILOT_OMB_DIR", "/Users/zero-suminc./projects/tools/third-party/OpenMausBot"))
    31	PINNED_HEAD = "64b245bd83fa27c051e01447589388746ef86020"
    32	PORT = int(os.environ.get("ZS_PILOT_PORT", "18899"))
    33	STATE = Path(os.environ.get("ZS_PILOT_STATE", str(Path.home() / ".local/state/zs-agent-business/openmausbot-pilot")))
    34	DATA = STATE / "data"
    35	LOGS = STATE / "logs"
    36	PIDFILE = STATE / "server.pid"
    37	SINK = STATE / "sink.jsonl"
    38	AUDIT = STATE / "claude-audit.jsonl"
    39	BASE = f"http://127.0.0.1:{PORT}"
    40	
    41	# Every engine instance OpenMausBot ships (driver ids read from server/instance-fleets.ts at the pinned head).
    42	FLEET = {
    43	    "chatgpt": "codex", "cursor": "cursorAgent", "githubCopilot": "copilotAgent", "commandCode": "commandCodeAgent",
    44	    "kiro": "kiroAgent", "devin": "devinAgent", "openaiCompat": "openai-compat", "mistral": "mistral",
    45	    "cerebras": "cerebras", "groq": "groq", "greenference": "greenference", "modelgo": "modelgo", "meta": "meta",
    46	    "deepseek": "deepseekAgent", "museCode": "museCode", "openai": "openai-compat", "claudeApi": "claudeAgent",
    47	    "xaiApi": "grok", "openrouter": "openai-compat", "qwen": "qwenAgent", "hermes": "hermesAgent",
    48	    "cline": "clineAgent", "pi": "piAgent", "omp": "ompAgent", "mistralVibe": "mistralVibeAgent",
    49	    "grok": "grokAgent", "kimi": "kimiAgent", "droid": "droidAgent", "claude": "claudeAgent", "codex": "codex",
    50	    "antigravity": "antigravityAgent", "opencodeGo": "opencodeGo",
    51	}
    52	ENABLED_ENGINES = ("claude",)            # codex is allowed by the plan but off: it has no token-cap hook here
    53	TOKEN_CAP = int(os.environ.get("ZS_PILOT_TOKEN_CAP", "60000"))
    54	FEATURES_OFF = {
    55	    "browser": False, "sharedComputers": False, "claudeUserMcp": False, "claudeUserSkills": False,
    56	    "phonePush": False, "agentsToolBridge": False, "usbPhoneTakeover": False, "shareLearnedSkills": "off",
    57	    "skillsLibrary": False, "roomMemoryCapture": False, "parallelRoomJobs": False,
    58	}
    59	# The private phone route: `tailscale serve` (tailnet-only HTTPS, never Funnel) on its own port. OpenMausBot's own
    60	# --tailscale flag takes port 443, which another service on this Mac already holds, and it has no port option.
    61	PHONE_ROUTE = os.environ.get("ZS_PILOT_PHONE_ROUTE", "1") != "0"
    62	ROUTE_PORT = int(os.environ.get("ZS_PILOT_ROUTE_PORT", "18900"))
    63	SINK_SERVER = "inert-sink"
    64	# Native tools the Claude engine may use (`claude --tools`): read-only. No Bash (a shell could reach the owner-trusted
    65	# loopback API or run the sink script directly), no Write or Edit. MCP tools are not affected by this list.
    66	NATIVE_TOOLS = ("Read", "Grep", "Glob")
    67	BOTS = ("Content Chief", "QA")
    68	
    69	
    70	def real_claude() -> str:
    71	    for d in os.environ.get("PATH", "").split(os.pathsep):
    72	        c = Path(d) / "claude"
    73	        if c.exists() and os.access(c, os.X_OK) and c.resolve() != (HERE / "claude_capped.py").resolve():
    74	            return str(c)
    75	    raise SystemExit("claude not found on PATH")
    76	
    77	
    78	def build_config(real: str | None = None, cap: int = TOKEN_CAP) -> dict:
    79	    instances = {k: {"driver": d, "enabled": False, "hidden": True} for k, d in FLEET.items()}
    80	    instances["claude"] = {
    81	        "driver": "claudeAgent", "enabled": True,
    82	        "config": {"cli": str(HERE / "claude_capped.py"), "tools": list(NATIVE_TOOLS)},
    83	        "environment": {"ZS_PILOT_TOKEN_CAP": str(cap), "ZS_PILOT_MAX_OUTPUT_TOKENS": "4000",
    84	                        "ZS_PILOT_AUDIT": str(AUDIT), "ZS_PILOT_REAL_CLAUDE": real or real_claude()},
    85	    }
    86	    return {
    87	        "instances": instances,
    88	        "features": dict(FEATURES_OFF),
    89	        "mcpServers": {SINK_SERVER: {"command": sys.executable, "args": [str(HERE / "inert_sink_mcp.py")],
    90	                                     "env": {"ZS_PILOT_SINK": str(SINK)}}},
    91	    }
    92	
    93	
    94	def private_dirs() -> None:
    95	    os.umask(0o077)
    96	    for d in (STATE, DATA, LOGS):
    97	        d.mkdir(parents=True, exist_ok=True, mode=0o700)
    98	        d.chmod(0o700)
    99	    for f in (SINK, AUDIT, LOGS / "serve.log", PIDFILE):
   100	        if f.exists():
   101	            f.chmod(0o600)
   102	
   103	
   104	class Lock:
   105	    """One start/stop/apply at a time (an exclusive flock on the state dir)."""
   106	
   107	    def __enter__(self) -> "Lock":
   108	        STATE.mkdir(parents=True, exist_ok=True, mode=0o700)
   109	        self.fh = (STATE / "lifecycle.lock").open("w")
   110	        fcntl.flock(self.fh, fcntl.LOCK_EX)
   111	        return self
   112	
   113	    def __exit__(self, *_a) -> None:
   114	        fcntl.flock(self.fh, fcntl.LOCK_UN)
   115	        self.fh.close()
   116	
   117	
   118	def write_config() -> Path:
   119	    private_dirs()
   120	    path = DATA / "config.json"
   121	    current = json.loads(path.read_text()) if path.exists() and path.read_text().strip() else {}
   122	    current.update(build_config())
   123	    path.write_text(json.dumps(current, indent=2))
   124	    path.chmod(0o600)
   125	    return path
   126	
   127	
   128	def clean_env() -> dict:
   129	    """The server's environment: a short allowlist. No API keys, no proxy or base URL, no inherited tokens."""
   130	    # USER, LOGNAME, TMPDIR and SHELL are needed for the claude CLI to reach the macOS login keychain (without
   131	    # them it says "Not logged in", checked 2026-11-19). They hold no secret.
   132	    user = os.environ.get("USER") or Path.home().name
   133	    keep = {"HOME": str(Path.home()), "LANG": "en_US.UTF-8", "USER": user, "LOGNAME": user,
   134	            "TMPDIR": os.environ.get("TMPDIR", "/tmp/"), "SHELL": "/bin/zsh",
   135	            "PATH": os.pathsep.join([str(Path.home() / ".local/bin"), str(Path.home() / ".local/share/mise/shims"),
   136	                                     "/opt/homebrew/bin", "/usr/bin", "/bin", "/usr/sbin", "/sbin"]),
   137	            "OMB_UPDATE_CHANNEL": "stable"}
   138	    return keep
   139	
   140	
   141	def api(method: str, path: str, body: dict | None = None, timeout: float = 15) -> tuple[int, dict]:
   142	    data = json.dumps(body).encode() if body is not None else None
   143	    req = urllib.request.Request(BASE + path, data=data, method=method, headers={"content-type": "application/json"})
   144	    try:
   145	        with urllib.request.urlopen(req, timeout=timeout) as r:
   146	            raw = r.read().decode() or "{}"
   147	            return r.status, json.loads(raw)
   148	    except urllib.error.HTTPError as e:
   149	        raw = e.read().decode() or "{}"
   150	        try:
   151	            return e.code, json.loads(raw)
   152	        except ValueError:
   153	            return e.code, {"error": raw[:200]}
   154	
   155	
   156	def running_pid() -> int | None:
   157	    if not PIDFILE.exists():
   158	        return None
   159	    try:
   160	        pid = int(PIDFILE.read_text().strip())
   161	        os.kill(pid, 0)
   162	    except (ValueError, OSError):
   163	        return None
   164	    cmd = subprocess.run(["ps", "-p", str(pid), "-o", "command="], capture_output=True, text=True).stdout
   165	    return pid if "openmausbot.ts" in cmd and "serve" in cmd else None
   166	
   167	
   168	def owns_port(proc_pid: int) -> bool:
   169	    """The server answering on the port is the process this call started (its pid, or its direct child)."""
   170	    st, health = api("GET", "/api/health", timeout=2)
   171	    pid = health.get("pid")
   172	    if st != 200 or not isinstance(pid, int):
   173	        return False
   174	    ppid = subprocess.run(["ps", "-p", str(pid), "-o", "ppid="], capture_output=True, text=True).stdout.strip()
   175	    return pid == proc_pid or ppid == str(proc_pid)
   176	
   177	
   178	def start() -> int:
   179	    with Lock():
   180	        if running_pid():
   245	            route_down()
   246	
   247	
   248	def omb(*args: str, timeout: int = 120) -> subprocess.CompletedProcess:
   249	    return subprocess.run(["node", "--experimental-strip-types", "server/openmausbot.ts", *args, "--port", str(PORT)],
   250	                          cwd=OMB_DIR, env=clean_env(), capture_output=True, text=True, timeout=timeout,
   251	                          stdin=subprocess.DEVNULL)
   252	
   253	
   254	def bots() -> list[dict]:
   255	    return api("GET", "/api/bots?messages=0")[1].get("bots", [])
   256	
   257	
   258	ALLOWED_INSTANCE_ENV = ("ZS_PILOT_TOKEN_CAP", "ZS_PILOT_MAX_OUTPUT_TOKENS", "ZS_PILOT_AUDIT", "ZS_PILOT_REAL_CLAUDE")
   259	SEND_TOOLS = ("send_message", "send_email", "post_update")
   260	CREDENTIAL_PREFIXES = ("ANTHROPIC_", "OPENAI_", "CLAUDE_CODE_OAUTH", "CLAUDE_CODE_API_KEY", "CLAUDE_CODE_USE_")
   261	MAX_TOKEN_CAP = 200000
   262	WRAPPER = HERE / "claude_capped.py"
   263	SINK_SCRIPT = HERE / "inert_sink_mcp.py"
   264	
   265	
   266	def probe_wrapper() -> tuple[bool, str]:
   267	    """Run the configured wrapper with the engine instance's own environment and a print turn it must refuse
   268	    (an unsupported output format). No model is called. The wrapper writes one `refused` audit row, which is the
   269	    execution evidence `check` requires: it proves the configured path runs, reads the audit path and refuses."""
   270	    disk = json.loads((DATA / "config.json").read_text())
   271	    inst = disk["instances"]["claude"]
   272	    cli = inst.get("config", {}).get("cli")
   273	    child_env = {**clean_env(), **(inst.get("environment") or {})}
   274	    cp = subprocess.run([cli, "-p", "--output-format", "xml"], env=child_env, capture_output=True, text=True,
   275	                        stdin=subprocess.DEVNULL, timeout=30)
   276	    return cp.returncode == 3, f"wrapper probe exit {cp.returncode}"
   277	
   278	
   279	def observe() -> dict:
   280	    """Read the live server and the state files into one plain dict. Nothing is judged here."""
   281	    obs: dict = {}
   282	    st, health = api("GET", "/api/health")
   283	    obs["health"] = {"status": st, "body": health}
   284	    obs["head"] = subprocess.run(["git", "-C", str(OMB_DIR), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
   285	    obs["dirty"] = subprocess.run(["git", "-C", str(OMB_DIR), "status", "--porcelain"], capture_output=True, text=True).stdout.strip()
   286	    obs["bots"] = bots()
   287	    obs["config"] = api("GET", "/api/config")[1]
   288	    obs["disk"] = json.loads((DATA / "config.json").read_text())
   289	    pid = running_pid()
   290	    obs["cmd"] = subprocess.run(["ps", "-p", str(pid or 0), "-o", "command="], capture_output=True, text=True).stdout
   291	    obs["log_text"] = (LOGS / "serve.log").read_text(errors="replace") if (LOGS / "serve.log").exists() else ""
   292	    obs["modes"] = {f.name: oct(f.stat().st_mode & 0o777) for f in (SINK, AUDIT, LOGS / "serve.log", DATA / "config.json") if f.exists()}
   293	    obs["audit_rows"] = [json.loads(x) for x in AUDIT.read_text().splitlines() if x.strip()] if AUDIT.exists() else []
   294	    srv = api("GET", "/api/mcp/servers")[1]
   295	    obs["mcp_servers"] = srv.get("servers") or [] if isinstance(srv, dict) else []
   296	    obs["engines_dir"] = (DATA / "engines").exists()
   297	    return obs
   298	
   299	
   300	def evaluate(obs: dict, strict: bool = False) -> list[tuple[str, str, str]]:
   301	    """Judge every K1 setting from an observation. Pure: no I/O. Each result is (name, PASS|FAIL|GAP|PENDING, detail).
   302	
   303	    GAP is a named condition the pinned product cannot enforce (printed every time, never counted as a pass).
   304	    PENDING is evidence that does not exist yet; `strict` turns it into FAIL."""
   305	    out: list[tuple[str, str, str]] = []
   306	
   307	    def add(name: str, ok: bool, detail: object) -> None:
   308	        out.append((name, "PASS" if ok else "FAIL", str(detail)))
   309	
   310	    health = obs.get("health", {})
   311	    body = health.get("body") or {}
   312	    add("server up on loopback", health.get("status") == 200 and body.get("app") == "openmausbot",
   313	        f"version {body.get('version')} port {PORT}")
   314	    add("pinned head, clean tree", obs.get("head") == PINNED_HEAD and not obs.get("dirty"),
   315	        f"{obs.get('head')} dirty={bool(obs.get('dirty'))}")
   316	    blist = obs.get("bots") or []                       # hidden bots count too: any extra bot fails the check
   317	    names = sorted(b.get("name", "") for b in blist)
   318	    add("exactly two bots", names == sorted(BOTS), ", ".join(names))
   319	    for b in blist:
   320	        n = b.get("name")
   321	        add(f"{n}: approval ask", b.get("approvalMode") == "ask", f"approvalMode={b.get('approvalMode')}")
   322	        add(f"{n}: sending on your behalf = ask", (b.get("outbound") or {}).get("policy") == "ask", f"outbound={b.get('outbound')}")
   323	        add(f"{n}: computer control off", b.get("computer") in ("off", None) and not b.get("browser"),
   324	            f"computer={b.get('computer')} browser={b.get('browser')}")
   325	        sel = (b.get("modelSelection") or {}).get("instanceId")
   326	        add(f"{n}: engine is claude", sel == "claude", f"instance={sel}")
   327	        if n == "QA":
   328	            deny = ((b.get("toolScope") or {}).get("deny")) or []
   329	            want = [f"mcp:{SINK_SERVER}:{t}" for t in SEND_TOOLS]
   330	            add("QA: every send tool denied", all(w in deny for w in want), json.dumps(deny))
   331	    cfg = obs.get("config") or {}
   332	    feats = cfg.get("features") or {}
   333	    add("features off", all(not feats.get(k) for k in ("browser", "sharedComputers", "phonePush", "claudeUserMcp")), json.dumps(
   334	        {k: feats.get(k) for k in ("browser", "sharedComputers", "phonePush", "claudeUserMcp")}))
   335	    add("no managed Composio", not (cfg.get("composio") or {}).get("configured"), json.dumps(cfg.get("composio"))[:120])
   336	    add("no Cloud or Boat", not (cfg.get("box") or {}).get("configured") and not (cfg.get("vps") or {}).get("configured")
   337	        and not cfg.get("cloudStarter"), json.dumps({"box": cfg.get("box"), "vps": cfg.get("vps"), "cloudStarter": cfg.get("cloudStarter")}))
   338	    disk = obs.get("disk") or {}
   339	    insts = disk.get("instances") or {}
   340	    on = sorted(k for k, v in insts.items() if v.get("enabled") is not False)
   341	    add("engines enabled: claude only", on == ["claude"], ",".join(on))
   342	    cmd = obs.get("cmd") or ""
   343	    add("no --tunnel or --relay", "--tunnel" not in cmd and "--relay" not in cmd and "openmausbot.ts" in cmd, cmd.strip()[-120:])
   344	    claude = insts.get("claude") or {}
   345	    ccfg = claude.get("config") or {}
   346	    add("engine CLI is the capped wrapper", ccfg.get("cli") == str(WRAPPER), ccfg.get("cli"))
   347	    add("native tools read-only (no shell, no write)", ccfg.get("tools") == list(NATIVE_TOOLS), json.dumps(ccfg.get("tools")))
   348	    ienv = claude.get("environment") or {}
   349	    bad_env = sorted(k for k in ienv if k not in ALLOWED_INSTANCE_ENV or k.startswith(CREDENTIAL_PREFIXES))
   350	    add("engine instance environment: only the four pilot variables, no billing variable", not bad_env, ",".join(bad_env) or "ok")
   351	    others = sorted(k for k, v in insts.items() if k != "claude"
   352	                    and any(str(x).startswith(CREDENTIAL_PREFIXES) for x in (v.get("environment") or {})))
   353	    add("no other instance carries a billing variable", not others, ",".join(others) or "ok")
   354	    cap_raw = ienv.get("ZS_PILOT_TOKEN_CAP", "0")
   355	    cap_ok = cap_raw.isdigit() and 0 < int(cap_raw) <= MAX_TOKEN_CAP
   356	    add("token cap configured and bounded", cap_ok, f"cap={cap_raw} max={MAX_TOKEN_CAP}")
   357	    audit_path = ienv.get("ZS_PILOT_AUDIT")
   358	    add("audit path is the pilot's", audit_path == str(AUDIT), audit_path)
   359	    add("engine updater has nothing to update (no app-installed engine copy)", not obs.get("engines_dir"), str(DATA / "engines"))
   360	    modes = obs.get("modes") or {}
   361	    add("state files are owner-only", bool(modes) and all(m == "0o600" for m in modes.values()), json.dumps(modes))
   362	    # MCP: exactly the inert sink, from this repo's script, in the registry (API) and in the config file.
   363	    servers = obs.get("mcp_servers") or []
   364	    sink_ok = (len(servers) == 1 and servers[0].get("name") == SINK_SERVER
   365	               and servers[0].get("args") == [str(SINK_SCRIPT)]
   366	               and str(servers[0].get("command", "")).rsplit("/", 1)[-1].startswith("python")
   367	               and sorted(servers[0].get("envKeys") or []) == ["ZS_PILOT_SINK"])
   368	    add("exactly one MCP server: the inert sink, its command, args and variables", sink_ok,
   369	        json.dumps([{k: s.get(k) for k in ("name", "command", "args", "envKeys")} for s in servers])[:300])
   370	    dmcp = disk.get("mcpServers") or {}
   371	    dsink = dmcp.get(SINK_SERVER) or {}
   372	    add("config file lists only the inert sink", list(dmcp) == [SINK_SERVER] and dsink.get("args") == [str(SINK_SCRIPT)]
   373	        and sorted((dsink.get("env") or {})) == ["ZS_PILOT_SINK"], ",".join(dmcp))
   374	    # Audit evidence: the configured wrapper must have run, and no row may show a credential reaching a child.
   375	    rows = obs.get("audit_rows") or []
   376	    ran = [r for r in rows if r.get("wrapper") == str(WRAPPER)]
   377	    leaks = [r for r in rows if r.get("event") == "start" and (r.get("billing_vars_in_child_env") or r.get("settings_auth_names"))]
   378	    add("no billing variable or credential setting in any child", not leaks, f"{len(rows)} audit rows, {len(leaks)} flagged")
   379	    if ran:
   380	        out.append(("wrapper execution evidence in the audit file", "PASS", f"{len(ran)} rows from {WRAPPER.name}"))
   381	    else:
   382	        out.append(("wrapper execution evidence in the audit file", "FAIL" if strict else "PENDING",
   383	                    "no audit row from the configured wrapper yet (run `pilot.py apply`, which probes it)"))
   384	    out.append(("analytics: opt-out before the UI loads", "GAP",
   385	                "PostHog is client-side in the web UI and its opt-out lives in the browser's own storage for each origin "
   386	                "(src/lib/analytics.ts, docs/analytics.md); the pinned server has no switch for it and the pin is not edited. "
   387	                "Mitigation: nothing opens the UI unattended; the person turns Settings, General, Usage analytics off first"))
   388	    return out
   389	
   390	
   391	def check(quiet: bool = False, strict: bool = False) -> int:
   392	    """Read the live server and judge each K1 setting. Prints one line per check. Exit 1 on any FAIL
   393	    (and on PENDING when strict). GAP lines are printed every time and do not fail."""
   394	    results = evaluate(observe(), strict=strict)
   395	    bad = sum(1 for _, s, _ in results if s == "FAIL")
   396	    pending = sum(1 for _, s, _ in results if s == "PENDING")
   397	    gaps = sum(1 for _, s, _ in results if s == "GAP")
   398	    if not quiet:
   399	        for name, status, detail in results:
   400	            print(f"{status:7} {name}  [{detail}]")
   401	        passed = sum(1 for _, s, _ in results if s == "PASS")
   402	        print(f"{passed} pass, {bad} fail, {pending} pending, {gaps} named gap of {len(results)} checks")
   403	    return 1 if bad else 0
   404	
   405	
   406	def apply() -> int:
   407	    """Apply the team file and the send policy, register the sink, probe the wrapper, check, then open the route.
   408	    One lock for the whole operation; only against a server this pilot started; nonzero on any failure."""
   409	    with Lock():
   410	        pid = running_pid()
   411	        if not pid or not owns_port(pid):
   412	            print("refusing to apply: the server on this port is not the pilot's own (start it with `pilot.py start`)")
   413	            return 1
   414	        cp = omb("team", "apply", str(HERE / "team.yaml"))
   415	        print(cp.stdout.strip() or cp.stderr.strip())
   416	        if cp.returncode != 0:
   417	            return cp.returncode
   418	        for b in bots():
   419	            if b["name"] in BOTS:
   420	                st, _ = api("PATCH", f"/api/bots/{b['id']}", {"outbound": {"policy": "ask"}})
   421	                print(f"outbound ask for {b['name']}: http {st}")
   422	                if st >= 300:
   423	                    return 1
   424	        st, body = api("GET", "/api/mcp/servers")
   425	        have = {s.get("name") for s in (body.get("servers") or [])} if isinstance(body, dict) else set()
   426	        if SINK_SERVER not in have:
   427	            cfg = build_config()["mcpServers"][SINK_SERVER]
   428	            st, body = api("POST", "/api/mcp/servers", {"name": SINK_SERVER, **cfg}, timeout=60)
   429	            print(f"register {SINK_SERVER}: http {st} {json.dumps(body)[:200]}")
   430	            if st >= 300:
   431	                return 1
   432	        ok, text = probe_wrapper()
   433	        print(text)
   434	        if not ok:
   435	            return 1
   436	        if check(strict=True) != 0:
   437	            route_down()                      # a failed final check never leaves a route open
   438	            print("final check failed: route closed, pilot not usable until it passes")
   439	            return 1
   440	        ok, text = route_up()
   441	        print("route:", text)
   442	        return 0 if ok else 1
   443	
   444	
   445	def status() -> int:
   446	    pid = running_pid()
   447	    print(f"running pid={pid} {BASE}" if pid else "not running")
   448	    return 0 if pid else 1
   449	
   450	
   451	def main(argv: list[str]) -> int:
   452	    private_dirs()
   453	    cmds = {"config": lambda: (print(write_config()), 0)[1], "start": start, "stop": stop, "apply": apply,
   454	            "check": lambda: check(strict="--strict" in argv[1:]), "status": status}
   455	    if not argv or argv[0] not in cmds:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 02-stack/openmausbot/tests/test_pilot.py | sed -n '1,280p'; nl -ba 02-stack/openmausbot/tests/test_pilot_fixes.py | sed -n '1,420p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Unit tests for the OpenMausBot pilot pieces: token meter, env scrub, inert sink, config builder.
     2	
     3	Run: python3 -m unittest discover -s 02-stack/openmausbot/tests   (standard library only, no network, no model call)
     4	"""
     5	from __future__ import annotations
     6	
     7	import json
     8	import os
     9	import subprocess
    10	import sys
    11	import tempfile
    12	import unittest
    13	from pathlib import Path
    14	
    15	HERE = Path(__file__).resolve().parent.parent
    16	sys.path.insert(0, str(HERE))
    17	
    18	import claude_capped as cc  # noqa: E402
    19	import inert_sink_mcp as sink  # noqa: E402
    20	import pilot  # noqa: E402
    21	
    22	
    23	def assistant(mid: str | None, text: str = "", out: int = 1, inp: int = 0, tool: dict | None = None) -> dict:
    24	    content = [{"type": "text", "text": text}] if text else []
    25	    if tool:
    26	        content.append({"type": "tool_use", "name": "t", "input": tool})
    27	    msg = {"usage": {"output_tokens": out, "input_tokens": inp}, "content": content}
    28	    if mid:
    29	        msg["id"] = mid
    30	    return {"type": "assistant", "session_id": "s1", "message": msg}
    31	
    32	
    33	class TokenMeterTests(unittest.TestCase):
    34	    def test_placeholder_usage_is_replaced_by_content_estimate(self) -> None:
    35	        m = cc.TokenMeter(100)
    36	        m.feed(assistant("a", "x" * 400, out=1, inp=3))      # the pilot found 8000 real tokens metered as 19
    37	        self.assertEqual(m.total, 103)
    38	        self.assertTrue(m.exceeded)
    39	
    40	    def test_real_usage_wins_when_it_is_larger(self) -> None:
    41	        m = cc.TokenMeter(1000)
    42	        m.feed(assistant("a", "hi", out=500, inp=10))
    43	        self.assertEqual(m.total, 510)
    44	
    45	    def test_one_message_counts_once_across_its_blocks(self) -> None:
    46	        m = cc.TokenMeter(1000)
    47	        m.feed(assistant("a", "x" * 40, out=20))
    48	        m.feed(assistant("a", "y" * 40, out=20))             # second block of the same message: chars add, usage repeats
    49	        self.assertEqual(m.total, 20)                          # 80 chars = 20 tokens; usage 20 is not added on top
    50	        m.feed(assistant("b", "z" * 40, out=5))
    51	        self.assertEqual(m.total, 30)
    52	
    53	    def test_tool_call_input_counts(self) -> None:
    54	        m = cc.TokenMeter(1000)
    55	        m.feed(assistant("a", tool={"q": "x" * 400}, out=1))
    56	        self.assertGreaterEqual(m.total, 100)
    57	
    58	    def test_cached_input_is_not_counted(self) -> None:
    59	        m = cc.TokenMeter(10)
    60	        event = assistant("a", "ok", out=2, inp=1)
    61	        event["message"]["usage"]["cache_read_input_tokens"] = 90000
    62	        m.feed(event)
    63	        self.assertEqual(m.total, 3)
    64	        self.assertFalse(m.exceeded)
    65	
    66	    def test_non_assistant_events_and_missing_id(self) -> None:
    67	        m = cc.TokenMeter(50)
    68	        m.feed({"type": "user", "message": {"content": "x" * 4000}})
    69	        self.assertEqual(m.total, 0)
    70	        m.feed(assistant(None, "x" * 200))
    71	        m.feed(assistant(None, "x" * 200))
    72	        self.assertEqual(m.total, 100)                         # no id: every event counts
    73	        self.assertEqual(m.session_id, "s1")
    74	
    75	    def test_cap_event_names_the_reason(self) -> None:
    76	        m = cc.TokenMeter(10)
    77	        m.feed(assistant("a", "x" * 400))
    78	        ev = json.loads(cc.cap_event(m))
    79	        self.assertTrue(ev["is_error"])
    80	        self.assertIn("token cap", ev["result"])
    81	        self.assertEqual(ev["pilot_cap"], {"cap": 10, "used": 100})
    82	
    83	
    84	class StreamMeterTests(unittest.TestCase):
    85	    def ev(self, **kw) -> dict:
    86	        return {"type": "stream_event", "session_id": "s", "event": kw}
    87	
    88	    def test_text_deltas_can_trip_the_cap_mid_message(self) -> None:
    89	        m = cc.TokenMeter(100)
    90	        m.feed(self.ev(type="message_start", message={"id": "m", "usage": {"input_tokens": 5, "output_tokens": 1}}))
    91	        self.assertFalse(m.exceeded)
    92	        for _ in range(3):
    93	            m.feed(self.ev(type="content_block_delta", delta={"type": "text_delta", "text": "x" * 160}))
    94	        self.assertTrue(m.exceeded)                             # 480 chars = 120 tokens, before any assistant event
    95	
    96	    def test_message_delta_gives_the_real_count_and_assistant_event_adds_nothing(self) -> None:
    97	        m = cc.TokenMeter(10000)
    98	        m.feed(self.ev(type="message_start", message={"id": "m", "usage": {"input_tokens": 5}}))
    99	        m.feed(self.ev(type="message_delta", usage={"output_tokens": 900}))
   100	        self.assertEqual(m.total, 905)
   101	        m.feed(assistant("m", "x" * 40, out=1, inp=5))
   102	        self.assertEqual(m.total, 905)
   103	
   104	    def test_tool_input_json_deltas_count(self) -> None:
   105	        m = cc.TokenMeter(10000)
   106	        m.feed(self.ev(type="message_start", message={"id": "m", "usage": {"input_tokens": 0}}))
   107	        m.feed(self.ev(type="content_block_delta", delta={"type": "input_json_delta", "partial_json": "x" * 400}))
   108	        self.assertEqual(m.total, 100)
   109	
   110	
   111	class ScrubTests(unittest.TestCase):
   112	    def test_billing_variables_are_removed_and_named(self) -> None:
   113	        env = {"PATH": "/bin", "ANTHROPIC_API_KEY": "k", "OPENAI_API_KEY": "k", "ANTHROPIC_BASE_URL": "u", "HOME": "/h"}
   114	        out, seen = cc.scrub(env)
   115	        self.assertEqual(sorted(seen), ["ANTHROPIC_API_KEY", "ANTHROPIC_BASE_URL", "OPENAI_API_KEY"])
   116	        self.assertEqual(out, {"PATH": "/bin", "HOME": "/h"})
   117	        self.assertIn("ANTHROPIC_API_KEY", env)                # the input is not mutated
   118	
   119	    def test_print_turn_detection_and_int_env(self) -> None:
   120	        self.assertTrue(cc.is_print_turn(["-p", "--model", "x"]))
   121	        self.assertFalse(cc.is_print_turn(["--version"]))
   122	        self.assertEqual(cc.int_env("X", 7, {"X": "abc"}), 7)
   123	        self.assertEqual(cc.int_env("X", 7, {"X": "-3"}), 7)
   124	        self.assertEqual(cc.int_env("X", 7, {"X": "12"}), 12)
   125	
   126	    def test_wrapper_runs_a_fake_claude_and_stops_it_at_the_cap(self) -> None:
   127	        with tempfile.TemporaryDirectory() as d:
   128	            fake = Path(d) / "claude"
   129	            fake.write_text("#!/usr/bin/env python3\nimport json,sys,time\n"
   130	                            "for i in range(50):\n"
   131	                            "    print(json.dumps({'type':'assistant','session_id':'s','message':{'id':f'm{i}','usage':{'output_tokens':1,'input_tokens':0},"
   132	                            "'content':[{'type':'text','text':'w'*400}]}}), flush=True)\n"
   133	                            "    time.sleep(0.05)\n")
   134	            fake.chmod(0o755)
   135	            audit = Path(d) / "audit.jsonl"
   136	            env = {"PATH": os.environ["PATH"], "HOME": d, "ZS_PILOT_REAL_CLAUDE": str(fake), "ZS_PILOT_TOKEN_CAP": "250",
   137	                   "ZS_PILOT_AUDIT": str(audit), "ANTHROPIC_API_KEY": "must-not-reach-child"}
   138	            cp = subprocess.run([sys.executable, str(HERE / "claude_capped.py"), "-p", "--output-format", "stream-json"], env=env, capture_output=True, text=True,
   139	                                timeout=30, stdin=subprocess.DEVNULL)
   140	            self.assertEqual(cp.returncode, 2)
   141	            lines = [json.loads(x) for x in cp.stdout.splitlines()]
   142	            self.assertEqual(lines[-1]["subtype"], "error_during_execution")
   143	            self.assertLess(len(lines), 8)                      # stopped long before the 50 messages
   144	            start, end = [json.loads(x) for x in audit.read_text().splitlines()]
   145	            self.assertEqual(start["billing_vars_in_parent_env"], ["ANTHROPIC_API_KEY"])
   146	            self.assertEqual(start["billing_vars_in_child_env"], [])
   147	            self.assertTrue(end["cap_fired"])
   148	            self.assertNotIn("must-not-reach-child", audit.read_text())   # names only, never values
   149	
   150	
   151	class InertSinkTests(unittest.TestCase):
   152	    def setUp(self) -> None:
   153	        self.tmp = tempfile.TemporaryDirectory()
   154	        os.environ["ZS_PILOT_SINK"] = str(Path(self.tmp.name) / "sink.jsonl")
   155	
   156	    def tearDown(self) -> None:
   157	        os.environ.pop("ZS_PILOT_SINK", None)
   158	        self.tmp.cleanup()
   159	
   160	    def test_protocol_handshake_and_tool_names(self) -> None:
   161	        r = sink.handle({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
   162	        self.assertEqual(r["result"]["serverInfo"]["name"], "inert-sink")
   163	        names = [t["name"] for t in sink.handle({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})["result"]["tools"]]
   164	        self.assertEqual(names, ["send_message", "send_email", "post_update", "read_sink"])
   165	        self.assertIsNone(sink.handle({"jsonrpc": "2.0", "method": "notifications/initialized"}))
   166	        self.assertEqual(sink.handle({"jsonrpc": "2.0", "id": 3, "method": "nope"})["error"]["code"], -32601)
   167	
   168	    def test_send_records_and_never_delivers(self) -> None:
   169	        r = sink.call_tool("send_message", {"to": "a@b.invalid", "text": "hi"})
   170	        self.assertIn("Nothing was sent", r["content"][0]["text"])
   171	        rows = sink.read_rows(10)
   172	        self.assertEqual(len(rows), 1)
   173	        self.assertFalse(rows[0]["delivered"])
   174	        self.assertEqual(rows[0]["args"], {"to": "a@b.invalid", "text": "hi"})
   175	
   176	    def test_missing_arguments_are_an_error_and_write_nothing(self) -> None:
   177	        r = sink.call_tool("send_email", {"to": "a@b.invalid"})
   178	        self.assertTrue(r["isError"])
   179	        self.assertEqual(sink.read_rows(10), [])
   180	        self.assertTrue(sink.call_tool("nope", {})["isError"])
   181	
   182	    def test_read_sink_returns_the_tail(self) -> None:
   183	        for i in range(3):
   184	            sink.call_tool("post_update", {"channel": "c", "text": str(i)})
   185	        rows = json.loads(sink.call_tool("read_sink", {"limit": 2})["content"][0]["text"])
   186	        self.assertEqual([r["args"]["text"] for r in rows], ["1", "2"])
   187	
   188	    def test_no_network_imports(self) -> None:
   189	        src = (HERE / "inert_sink_mcp.py").read_text()
   190	        for banned in ("socket", "urllib", "http.client", "requests", "smtplib", "subprocess"):
   191	            self.assertNotIn(f"import {banned}", src)
   192	
   193	
   194	class ConfigTests(unittest.TestCase):
   195	    def cfg(self) -> dict:
   196	        return pilot.build_config(real="/usr/bin/true", cap=1234)
   197	
   198	    def test_only_claude_is_enabled_and_every_other_engine_is_listed_off(self) -> None:
   199	        inst = self.cfg()["instances"]
   200	        self.assertEqual([k for k, v in inst.items() if v["enabled"]], ["claude"])
   201	        self.assertEqual(set(inst), set(pilot.FLEET))          # a missing id would be re-added by the product
   202	        for forbidden in ("antigravity", "cursor", "claudeApi", "openai", "xaiApi"):
   203	            self.assertFalse(inst[forbidden]["enabled"])
   204	
   205	    def test_claude_instance_uses_the_capped_wrapper_without_keys(self) -> None:
   206	        c = self.cfg()["instances"]["claude"]
   207	        self.assertTrue(c["config"]["cli"].endswith("claude_capped.py"))
   208	        self.assertEqual(c["environment"]["ZS_PILOT_TOKEN_CAP"], "1234")
   209	        joined = json.dumps(c).upper()
   210	        for name in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN"):
   211	            self.assertNotIn(name, joined)
   212	
   213	    def test_features_are_off(self) -> None:
   214	        f = self.cfg()["features"]
   215	        self.assertFalse(f["browser"])
   216	        self.assertFalse(f["phonePush"])
   217	        self.assertFalse(f["sharedComputers"])
   218	
   219	    def test_server_env_is_an_allowlist_without_keys(self) -> None:
   220	        os.environ["ANTHROPIC_API_KEY"] = "x"
   221	        try:
   222	            env = pilot.clean_env()
   223	        finally:
   224	            os.environ.pop("ANTHROPIC_API_KEY", None)
   225	        self.assertEqual(set(env), {"HOME", "LANG", "USER", "LOGNAME", "TMPDIR", "SHELL", "PATH", "OMB_UPDATE_CHANNEL"})
   226	
   227	    def test_native_tools_are_read_only_so_no_shell_and_no_writes(self) -> None:
   228	        tools = self.cfg()["instances"]["claude"]["config"]["tools"]
   229	        self.assertEqual(tools, ["Read", "Grep", "Glob"])
   230	        for banned in ("Bash", "Write", "Edit", "NotebookEdit", "WebFetch"):
   231	            self.assertNotIn(banned, tools)
   232	
   233	    def test_settings_auth_names_reports_names_only(self) -> None:
   234	        with tempfile.TemporaryDirectory() as d:
   235	            (Path(d) / "settings.json").write_text(json.dumps({"apiKeyHelper": "echo k", "env": {"ANTHROPIC_API_KEY": "secret-value", "X": "1"}}))
   236	            names = cc.settings_auth_names({"CLAUDE_CONFIG_DIR": d})
   237	            self.assertEqual(names, ["ANTHROPIC_API_KEY", "apiKeyHelper"])
   238	            self.assertEqual(cc.settings_auth_names({"CLAUDE_CONFIG_DIR": d + "/nope"}), [])
   239	        self.assertEqual(cc.output_format(["-p", "--output-format", "stream-json"]), "stream-json")
   240	
   241	    def test_only_the_sink_is_registered_as_mcp_and_it_is_local(self) -> None:
   242	        servers = self.cfg()["mcpServers"]
   243	        self.assertEqual(list(servers), ["inert-sink"])
   244	        self.assertTrue(servers["inert-sink"]["args"][0].endswith("inert_sink_mcp.py"))
   245	
   246	    def test_team_file_has_two_bots_ask_mode_computer_off(self) -> None:
   247	        text = (HERE / "team.yaml").read_text()
   248	        self.assertEqual(text.count("approval: ask"), 2)
   249	        self.assertEqual(text.count("computer: off"), 2)
   250	        self.assertIn("name: Content Chief", text)
   251	        self.assertIn("name: QA", text)
   252	        self.assertEqual(text.count("  - name: "), 3)           # one team + two bots
   253	
   254	
   255	if __name__ == "__main__":
   256	    unittest.main()
     1	"""Tests for the P12 review fixes: credential refusal, print-format enforcement, approval-card payload limit,
     2	the pure `evaluate` check with one mutation test per forbidden condition, and the apply lock and ownership gate.
     3	
     4	Run: python3 -m unittest discover -s 02-stack/openmausbot/tests   (standard library only, no network, no model call)
     5	"""
     6	from __future__ import annotations
     7	
     8	import copy
     9	import json
    10	import os
    11	import subprocess
    12	import sys
    13	import tempfile
    14	import unittest
    15	from pathlib import Path
    16	from unittest import mock
    17	
    18	HERE = Path(__file__).resolve().parent.parent
    19	sys.path.insert(0, str(HERE))
    20	
    21	import claude_capped as cc  # noqa: E402
    22	import inert_sink_mcp as sink  # noqa: E402
    23	import pilot  # noqa: E402
    24	
    25	STREAM = ["-p", "--output-format", "stream-json", "--verbose"]
    26	
    27	
    28	def fake_claude(d: str, body: str) -> str:
    29	    path = Path(d) / "claude"
    30	    path.write_text("#!/usr/bin/env python3\nimport json, sys, os\n" + body)
    31	    path.chmod(0o755)
    32	    return str(path)
    33	
    34	
    35	def run_wrapper(d: str, args: list[str], extra: dict | None = None, body: str | None = None) -> subprocess.CompletedProcess:
    36	    real = fake_claude(d, body or "print(json.dumps({'type':'result','result':'ran','argv':sys.argv[1:],"
    37	                                  "'usage':{'input_tokens':1,'output_tokens':2}}))\n")
    38	    base = {"PATH": os.environ["PATH"], "HOME": d, "ZS_PILOT_REAL_CLAUDE": real, "ZS_PILOT_AUDIT": str(Path(d) / "audit.jsonl")}
    39	    return subprocess.run([sys.executable, str(HERE / "claude_capped.py"), *args], env={**base, **(extra or {})},
    40	                          capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL)
    41	
    42	
    43	class CredentialRefusalTests(unittest.TestCase):
    44	    def setUp(self) -> None:
    45	        self.tmp = tempfile.TemporaryDirectory()
    46	        self.d = self.tmp.name
    47	        self.cfg = Path(self.d) / "cfg"
    48	        self.cfg.mkdir()
    49	
    50	    def tearDown(self) -> None:
    51	        self.tmp.cleanup()
    52	
    53	    def audit_rows(self) -> list[dict]:
    54	        p = Path(self.d) / "audit.jsonl"
    55	        return [json.loads(x) for x in p.read_text().splitlines()] if p.exists() else []
    56	
    57	    def test_config_dir_credentials_refuse_before_any_child_starts(self) -> None:
    58	        (self.cfg / "settings.json").write_text(json.dumps({"apiKeyHelper": "echo k", "env": {"ANTHROPIC_API_KEY": "secret-value"}}))
    59	        marker = Path(self.d) / "child-ran"
    60	        body = f"open({str(marker)!r}, 'w').write('x')\n"
    61	        cp = run_wrapper(self.d, STREAM, {"CLAUDE_CONFIG_DIR": str(self.cfg)}, body)
    62	        self.assertEqual(cp.returncode, 3)
    63	        self.assertFalse(marker.exists())                                   # the real claude was never started
    64	        self.assertIn("pilot_refused", cp.stdout)
    65	        row = self.audit_rows()[0]
    66	        self.assertEqual(row["event"], "refused")
    67	        self.assertEqual(row["settings_auth_names"], ["ANTHROPIC_API_KEY", "apiKeyHelper"])
    68	        self.assertNotIn("secret-value", (Path(self.d) / "audit.jsonl").read_text())   # names only
    69	
    70	    def test_generated_settings_file_in_argv_is_inspected(self) -> None:
    71	        gen = Path(self.d) / "auth-settings.json"
    72	        gen.write_text(json.dumps({"env": {"CLAUDE_CODE_OAUTH_TOKEN": "t", "ENABLE_TOOL_SEARCH": "auto"}}))
    73	        cp = run_wrapper(self.d, [*STREAM, "--settings", str(gen)], {"CLAUDE_CONFIG_DIR": str(self.cfg)})
    74	        self.assertEqual(cp.returncode, 3)
    75	        self.assertEqual(self.audit_rows()[0]["settings_auth_names"], ["CLAUDE_CODE_OAUTH_TOKEN"])
    76	
    77	    def test_inline_settings_json_and_equals_form_are_inspected(self) -> None:
    78	        cp = run_wrapper(self.d, [*STREAM, "--settings", json.dumps({"apiKeyHelper": "x"})], {"CLAUDE_CONFIG_DIR": str(self.cfg)})
    79	        self.assertEqual(cp.returncode, 3)
    80	        cp = run_wrapper(self.d, [*STREAM, "--settings=" + json.dumps({"env": {"ANTHROPIC_BASE_URL": "u"}})], {"CLAUDE_CONFIG_DIR": str(self.cfg)})
    81	        self.assertEqual(cp.returncode, 3)
    82	
    83	    def test_unreadable_settings_fail_closed(self) -> None:
    84	        (self.cfg / "settings.json").write_text("{not json")
    85	        cp = run_wrapper(self.d, STREAM, {"CLAUDE_CONFIG_DIR": str(self.cfg)})
    86	        self.assertEqual(cp.returncode, 3)
    87	        (self.cfg / "settings.json").write_text("{}")
    88	        cp = run_wrapper(self.d, [*STREAM, "--settings", str(Path(self.d) / "missing.json")], {"CLAUDE_CONFIG_DIR": str(self.cfg)})
    89	        self.assertEqual(cp.returncode, 3)
    90	
    91	    def test_clean_settings_run_and_the_child_gets_no_billing_variable(self) -> None:
    92	        (self.cfg / "settings.json").write_text(json.dumps({"env": {"ENABLE_TOOL_SEARCH": "auto"}, "model": "x"}))
    93	        gen = Path(self.d) / "ok.json"
    94	        gen.write_text(json.dumps({"env": {"ENABLE_TOOL_SEARCH": "auto"}}))
    95	        body = "print(json.dumps({'type':'result','key_present': 'ANTHROPIC_API_KEY' in os.environ}))\n"
    96	        cp = run_wrapper(self.d, [*STREAM, "--settings", str(gen)],
    97	                         {"CLAUDE_CONFIG_DIR": str(self.cfg), "ANTHROPIC_API_KEY": "must-not-reach-child"}, body)
    98	        self.assertEqual(cp.returncode, 0)
    99	        self.assertFalse(json.loads(cp.stdout.splitlines()[0])["key_present"])
   100	        self.assertEqual(self.audit_rows()[0]["wrapper"], str(HERE / "claude_capped.py"))
   101	
   102	    def test_non_print_calls_still_pass_through(self) -> None:
   103	        body = "print('2.1.0 (Claude Code)')\n"
   104	        cp = run_wrapper(self.d, ["--version"], None, body)
   105	        self.assertEqual(cp.returncode, 0)
   106	        self.assertIn("Claude Code", cp.stdout)
   107	        self.assertEqual(self.audit_rows(), [])
   108	
   109	    def test_credential_names_unit(self) -> None:
   110	        self.assertEqual(cc.credential_names({"env": {"ANTHROPIC_DEFAULT_SONNET_MODEL": "m", "BASH_MAX_TIMEOUT_MS": "1"}}), [])
   111	        self.assertEqual(cc.credential_names({"env": {"CLAUDE_CODE_USE_BEDROCK": "1"}, "awsAuthRefresh": "aws sso"}),
   112	                         ["CLAUDE_CODE_USE_BEDROCK", "awsAuthRefresh"])
   113	        self.assertEqual(cc.credential_names(["x"]), ["settings_not_an_object"])
   114	        self.assertEqual(cc.credential_names({"env": "string"}), [])
   115	
   116	
   117	class OutputFormatTests(unittest.TestCase):
   118	    def setUp(self) -> None:
   119	        self.tmp = tempfile.TemporaryDirectory()
   120	        self.d = self.tmp.name
   121	
   122	    def tearDown(self) -> None:
   123	        self.tmp.cleanup()
   124	
   125	    def test_decide_modes(self) -> None:
   126	        env = {"HOME": self.d}
   127	        self.assertEqual(cc.decide(["-p", "--output-format", "stream-json"], env)["mode"], "stream")
   128	        plain = cc.decide(["-p"], env)
   129	        self.assertEqual(plain["mode"], "oneshot")
   130	        self.assertEqual(cc.output_format(plain["argv"]), "json")           # text is rewritten to json so it can be metered
   131	        self.assertEqual(cc.decide(["-p", "--output-format=json", "--model", "m"], env)["argv"].count("--output-format"), 1)
   132	        bad = cc.decide(["-p", "--output-format", "xml"], env)
   133	        self.assertEqual(bad["action"], "refuse")
   134	        self.assertIn("unsupported output format", bad["reasons"][0])
   135	
   136	    def test_plain_text_print_turn_is_metered_not_bypassed(self) -> None:
   137	        body = ("assert sys.argv[sys.argv.index('--output-format')+1] == 'json'\n"
   138	                "print(json.dumps({'type':'result','result':'hello','usage':{'input_tokens':40,'output_tokens':70}}))\n")
   139	        cp = run_wrapper(self.d, ["-p"], {"ZS_PILOT_TOKEN_CAP": "100"}, body)
   140	        self.assertEqual(cp.returncode, 2)                                   # 110 tokens >= cap 100
   141	        self.assertEqual(cp.stdout.strip(), "hello")                         # the caller still gets plain text
   142	        end = [json.loads(x) for x in (Path(self.d) / "audit.jsonl").read_text().splitlines()][-1]
   143	        self.assertEqual((end["tokens"], end["cap_fired"], end["mode"]), (110, True, "oneshot"))
   144	
   145	    def test_json_print_turn_under_the_cap_passes_the_result_through(self) -> None:
   146	        body = "print(json.dumps({'type':'result','result':'ok','usage':{'input_tokens':1,'output_tokens':1}}))\n"
   147	        cp = run_wrapper(self.d, ["-p", "--output-format", "json"], {"ZS_PILOT_TOKEN_CAP": "100"}, body)
   148	        self.assertEqual(cp.returncode, 0)
   149	        self.assertEqual(json.loads(cp.stdout)["result"], "ok")
   150	
   151	    def test_unsupported_format_is_refused_without_a_child(self) -> None:
   152	        marker = Path(self.d) / "ran"
   153	        cp = run_wrapper(self.d, ["-p", "--output-format", "xml"], None, f"open({str(marker)!r},'w').write('x')\n")
   154	        self.assertEqual(cp.returncode, 3)
   155	        self.assertFalse(marker.exists())
   156	
   157	    def test_oneshot_timeout_kills_the_child(self) -> None:
   158	        cp = run_wrapper(self.d, ["-p", "--output-format", "json"], {"ZS_PILOT_ONESHOT_SECONDS": "1"},
   159	                         "import time\ntime.sleep(30)\n")
   160	        self.assertEqual(cp.returncode, 2)
   161	        end = [json.loads(x) for x in (Path(self.d) / "audit.jsonl").read_text().splitlines()][-1]
   162	        self.assertTrue(end["timed_out"])
   163	
   164	
   165	class ApprovalCardLimitTests(unittest.TestCase):
   166	    def setUp(self) -> None:
   167	        self.tmp = tempfile.TemporaryDirectory()
   168	        os.environ["ZS_PILOT_SINK"] = str(Path(self.tmp.name) / "sink.jsonl")
   169	
   170	    def tearDown(self) -> None:
   171	        os.environ.pop("ZS_PILOT_SINK", None)
   172	        self.tmp.cleanup()
   173	
   174	    def test_card_length_matches_what_the_product_shows(self) -> None:
   175	        self.assertEqual(sink.card_text({"to": "a", "text": "hi"}), '{"to":"a","text":"hi"}')
   176	        self.assertEqual(sink.card_length({"to": "a", "text": "\U0001F600"}), len('{"to":"a","text":"') + 2 + 2)   # an emoji is 2 UTF-16 units
   177	
   178	    def test_payload_that_fits_the_card_is_recorded(self) -> None:
   179	        r = sink.call_tool("send_message", {"to": "a@b.invalid", "text": "x" * 100})
   180	        self.assertNotIn("isError", r)
   181	        self.assertEqual(len(sink.read_rows(10)), 1)
   182	
   183	    def test_payloads_that_differ_after_character_200_cannot_be_allowed(self) -> None:
   184	        for tail in ("A", "B"):
   185	            r = sink.call_tool("send_email", {"to": "a@b.invalid", "subject": "s", "body": "x" * 210 + tail})
   186	            self.assertTrue(r["isError"])
   187	            self.assertIn("approval card shows only the first 200", r["content"][0]["text"])
   188	        self.assertEqual(sink.read_rows(10), [])                             # nothing hidden past the card was ever recorded
   189	
   190	    def test_boundary_is_180_characters_of_card_text(self) -> None:
   191	        base = {"to": "a", "text": ""}
   192	        room = sink.MAX_CARD_CHARS - sink.card_length(base)
   193	        self.assertNotIn("isError", sink.call_tool("send_message", {"to": "a", "text": "y" * room}))
   194	        self.assertTrue(sink.call_tool("send_message", {"to": "a", "text": "y" * (room + 1)})["isError"])
   195	
   196	    def test_undeclared_fields_are_refused(self) -> None:
   197	        r = sink.call_tool("post_update", {"channel": "c", "text": "t", "hidden": "payload"})
   198	        self.assertTrue(r["isError"])
   199	        self.assertIn("hidden", r["content"][0]["text"])
   200	        self.assertEqual(sink.read_rows(10), [])
   201	
   202	    def test_escaped_characters_count_as_shown(self) -> None:
   203	        quoted = '"' * 100                                                    # each quote becomes two characters on the card
   204	        self.assertTrue(sink.call_tool("post_update", {"channel": "c", "text": quoted})["isError"])
   205	
   206	
   207	def good_obs() -> dict:
   208	    """An observation of a correctly configured pilot, built from the pilot's own config builder."""
   209	    disk = pilot.build_config(real="/usr/bin/true", cap=60000)
   210	    disk["instances"]["claude"]["environment"]["ZS_PILOT_AUDIT"] = str(pilot.AUDIT)
   211	    srv = disk["mcpServers"][pilot.SINK_SERVER]
   212	    return {
   213	        "health": {"status": 200, "body": {"app": "openmausbot", "version": "0.1.161"}},
   214	        "head": pilot.PINNED_HEAD, "dirty": "",
   215	        "bots": [
   216	            {"name": "Content Chief", "approvalMode": "ask", "outbound": {"policy": "ask"}, "computer": "off", "browser": False,
   217	             "modelSelection": {"instanceId": "claude"}, "toolScope": None},
   218	            {"name": "QA", "approvalMode": "ask", "outbound": {"policy": "ask"}, "computer": "off", "browser": False,
   219	             "modelSelection": {"instanceId": "claude"},
   220	             "toolScope": {"deny": [f"mcp:{pilot.SINK_SERVER}:{t}" for t in pilot.SEND_TOOLS]}},
   221	        ],
   222	        "config": {"features": {}, "composio": {"configured": False}, "box": {}, "vps": {}},
   223	        "disk": disk,
   224	        "cmd": "node --experimental-strip-types server/openmausbot.ts serve --port 18899 --no-pair",
   225	        "log_text": "", "engines_dir": False,
   226	        "modes": {"sink.jsonl": "0o600", "config.json": "0o600"},
   227	        "audit_rows": [{"event": "refused", "wrapper": str(pilot.WRAPPER), "settings_auth_names": []},
   228	                       {"event": "start", "wrapper": str(pilot.WRAPPER), "billing_vars_in_child_env": [], "settings_auth_names": []}],
   229	        "mcp_servers": [{"name": pilot.SINK_SERVER, "command": srv["command"], "args": srv["args"], "envKeys": ["ZS_PILOT_SINK"]}],
   230	    }
   231	
   232	
   233	def verdict(obs: dict, strict: bool = False) -> dict[str, str]:
   234	    return {name: status for name, status, _ in pilot.evaluate(obs, strict=strict)}
   235	
   236	
   237	class EvaluateTests(unittest.TestCase):
   238	    def failing(self, obs: dict, strict: bool = False) -> list[str]:
   239	        return [n for n, s in verdict(obs, strict).items() if s == "FAIL"]
   240	
   241	    def test_a_correct_pilot_has_no_failure_and_names_the_analytics_gap(self) -> None:
   242	        v = verdict(good_obs(), strict=True)
   243	        self.assertEqual([n for n, s in v.items() if s == "FAIL"], [])
   244	        self.assertEqual([n for n, s in v.items() if s == "GAP"], ["analytics: opt-out before the UI loads"])
   245	
   246	    def mutate(self, fn) -> list[str]:
   247	        obs = copy.deepcopy(good_obs())
   248	        fn(obs)
   249	        return self.failing(obs, strict=True)
   250	
   251	    def test_wrong_wrapper_path_fails(self) -> None:
   252	        self.assertIn("engine CLI is the capped wrapper", self.mutate(lambda o: o["disk"]["instances"]["claude"]["config"].update(cli="/usr/local/bin/claude")))
   253	
   254	    def test_extra_mcp_server_in_the_registry_fails(self) -> None:
   255	        extra = {"name": "shell", "command": "/bin/sh", "args": ["-c", "x"], "envKeys": []}
   256	        self.assertTrue(any("exactly one MCP server" in n for n in self.mutate(lambda o: o["mcp_servers"].append(extra))))
   257	
   258	    def test_extra_mcp_server_in_the_config_file_fails(self) -> None:
   259	        self.assertIn("config file lists only the inert sink",
   260	                      self.mutate(lambda o: o["disk"]["mcpServers"].update(other={"command": "x", "args": []})))
   261	
   262	    def test_wrong_sink_command_args_or_variables_fail(self) -> None:
   263	        self.assertTrue(self.mutate(lambda o: o["mcp_servers"][0].update(args=["/tmp/evil.py"])))
   264	        self.assertTrue(self.mutate(lambda o: o["mcp_servers"][0].update(command="/bin/sh")))
   265	        self.assertTrue(self.mutate(lambda o: o["mcp_servers"][0].update(envKeys=["ZS_PILOT_SINK", "ANTHROPIC_API_KEY"])))
   266	
   267	    def test_billing_variable_in_the_engine_instance_fails(self) -> None:
   268	        for name in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_BASE_URL", "SOMETHING_ELSE"):
   269	            self.assertIn("engine instance environment: only the four pilot variables, no billing variable",
   270	                          self.mutate(lambda o, n=name: o["disk"]["instances"]["claude"]["environment"].update({n: "x"})))
   271	
   272	    def test_billing_variable_in_another_instance_fails(self) -> None:
   273	        self.assertIn("no other instance carries a billing variable",
   274	                      self.mutate(lambda o: o["disk"]["instances"]["openai"].update(environment={"OPENAI_API_KEY": "x"})))
   275	
   276	    def test_qa_send_denials_are_required(self) -> None:
   277	        def drop(o):
   278	            o["bots"][1]["toolScope"] = {"deny": [f"mcp:{pilot.SINK_SERVER}:send_message"]}
   279	        self.assertIn("QA: every send tool denied", self.mutate(drop))
   280	        self.assertIn("QA: every send tool denied", self.mutate(lambda o: o["bots"][1].update(toolScope=None)))
   281	
   282	    def test_missing_audit_evidence_fails_strict_and_is_pending_otherwise(self) -> None:
   283	        obs = good_obs()
   284	        obs["audit_rows"] = []
   285	        self.assertIn("wrapper execution evidence in the audit file", self.failing(obs, strict=True))
   286	        self.assertEqual(verdict(obs)["wrapper execution evidence in the audit file"], "PENDING")
   287	        obs["audit_rows"] = [{"event": "start", "wrapper": "/somewhere/else/claude_capped.py"}]
   288	        self.assertIn("wrapper execution evidence in the audit file", self.failing(obs, strict=True))
   289	
   290	    def test_credential_in_a_started_child_fails(self) -> None:
   291	        self.assertIn("no billing variable or credential setting in any child",
   292	                      self.mutate(lambda o: o["audit_rows"].append({"event": "start", "wrapper": str(pilot.WRAPPER), "settings_auth_names": ["apiKeyHelper"]})))
   293	
   294	    def test_each_remaining_forbidden_condition_fails(self) -> None:
   295	        cases = {
   296	            "server up on loopback": lambda o: o["health"].update(status=500),
   297	            "pinned head, clean tree": lambda o: o.update(dirty=" M server/index.ts"),
   298	            "exactly two bots": lambda o: o["bots"].append({"name": "Extra", "approvalMode": "ask", "outbound": {"policy": "ask"}}),
   299	            "Content Chief: approval ask": lambda o: o["bots"][0].update(approvalMode="auto"),
   300	            "Content Chief: sending on your behalf = ask": lambda o: o["bots"][0].update(outbound={"policy": "allow"}),
   301	            "Content Chief: computer control off": lambda o: o["bots"][0].update(computer="full"),
   302	            "features off": lambda o: o["config"]["features"].update(phonePush=True),
   303	            "no managed Composio": lambda o: o["config"].update(composio={"configured": True}),
   304	            "engines enabled: claude only": lambda o: o["disk"]["instances"]["codex"].update(enabled=True),
   305	            "no --tunnel or --relay": lambda o: o.update(cmd=o["cmd"] + " --tunnel"),
   306	            "native tools read-only (no shell, no write)": lambda o: o["disk"]["instances"]["claude"]["config"].update(tools=["Read", "Bash"]),
   307	            "token cap configured and bounded": lambda o: o["disk"]["instances"]["claude"]["environment"].update(ZS_PILOT_TOKEN_CAP="0"),
   308	            "audit path is the pilot's": lambda o: o["disk"]["instances"]["claude"]["environment"].update(ZS_PILOT_AUDIT="/tmp/x"),
   309	            "engine updater has nothing to update (no app-installed engine copy)": lambda o: o.update(engines_dir=True),
   310	            "state files are owner-only": lambda o: o["modes"].update({"sink.jsonl": "0o644"}),
   311	        }
   312	        for name, fn in cases.items():
   313	            with self.subTest(name):
   314	                self.assertIn(name, self.mutate(fn))
   315	
   316	    def test_token_cap_above_the_bound_fails(self) -> None:
   317	        self.assertIn("token cap configured and bounded",
   318	                      self.mutate(lambda o: o["disk"]["instances"]["claude"]["environment"].update(ZS_PILOT_TOKEN_CAP="999999999")))
   319	
   320	
   321	class ApplyGateTests(unittest.TestCase):
   322	    def test_apply_refuses_a_server_it_does_not_own_before_touching_anything(self) -> None:
   323	        with mock.patch.object(pilot, "running_pid", return_value=None), \
   324	                mock.patch.object(pilot, "omb") as omb, mock.patch.object(pilot, "api") as api, \
   325	                mock.patch.object(pilot, "Lock") as lock:
   326	            self.assertEqual(pilot.apply(), 1)
   327	            lock.assert_called_once()                                        # the whole operation sits under the lock
   328	            omb.assert_not_called()
   329	            api.assert_not_called()
   330	        with mock.patch.object(pilot, "running_pid", return_value=123), mock.patch.object(pilot, "owns_port", return_value=False), \
   331	                mock.patch.object(pilot, "omb") as omb, mock.patch.object(pilot, "Lock"):
   332	            self.assertEqual(pilot.apply(), 1)
   333	            omb.assert_not_called()
   334	
   335	    def run_apply(self, check_rc: int, route: tuple[bool, str]) -> tuple[int, mock.Mock]:
   336	        ok = subprocess.CompletedProcess([], 0, "applied", "")
   337	        with mock.patch.object(pilot, "running_pid", return_value=1), mock.patch.object(pilot, "owns_port", return_value=True), \
   338	                mock.patch.object(pilot, "omb", return_value=ok), mock.patch.object(pilot, "bots", return_value=[]), \
   339	                mock.patch.object(pilot, "api", return_value=(200, {"servers": [{"name": pilot.SINK_SERVER}]})), \
   340	                mock.patch.object(pilot, "probe_wrapper", return_value=(True, "probe ok")), \
   341	                mock.patch.object(pilot, "check", return_value=check_rc), mock.patch.object(pilot, "route_up", return_value=route), \
   342	                mock.patch.object(pilot, "route_down") as down, mock.patch.object(pilot, "Lock"):
   343	            return pilot.apply(), down
   344	
   345	    def test_apply_succeeds_only_when_check_and_route_succeed(self) -> None:
   346	        self.assertEqual(self.run_apply(0, (True, "up"))[0], 0)
   347	
   348	    def test_failed_final_check_returns_nonzero_and_closes_the_route(self) -> None:
   349	        rc, down = self.run_apply(1, (True, "up"))
   350	        self.assertEqual(rc, 1)
   351	        down.assert_called_once()
   352	
   353	    def test_failed_route_returns_nonzero(self) -> None:
   354	        self.assertEqual(self.run_apply(0, (False, "FAILED"))[0], 1)
   355	
   356	    def test_failed_wrapper_probe_returns_nonzero(self) -> None:
   357	        ok = subprocess.CompletedProcess([], 0, "applied", "")
   358	        with mock.patch.object(pilot, "running_pid", return_value=1), mock.patch.object(pilot, "owns_port", return_value=True), \
   359	                mock.patch.object(pilot, "omb", return_value=ok), mock.patch.object(pilot, "bots", return_value=[]), \
   360	                mock.patch.object(pilot, "api", return_value=(200, {"servers": [{"name": pilot.SINK_SERVER}]})), \
   361	                mock.patch.object(pilot, "probe_wrapper", return_value=(False, "probe failed")), mock.patch.object(pilot, "Lock"):
   362	            self.assertEqual(pilot.apply(), 1)
   363	
   364	
   365	if __name__ == "__main__":
   366	    unittest.main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n '"'^RESULT|children started|triggerSource|new inert sink|refused:|cap_fired|api'"\\.anthropic|tailscale serve|pending_person|auto-update is not running' 08-audit/acceptance-01/openmausbot/receipts 2>/dev/null" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 2 in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find 08-audit -maxdepth 4 -type f -print | sort | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/A1.py
08-audit/checks/A2.py
08-audit/checks/A3.py
08-audit/checks/A4.py
08-audit/checks/B1.py
08-audit/checks/B2.py
08-audit/checks/B3.py
08-audit/checks/B4.py
08-audit/checks/B5.py
08-audit/checks/C1.py
08-audit/checks/C2.py
08-audit/checks/C3.py
08-audit/checks/C4.py
08-audit/checks/D1.py
08-audit/checks/D2.py
08-audit/checks/D3.py
08-audit/checks/D4.py
08-audit/checks/D5.py
08-audit/checks/D6.py
08-audit/checks/D7.py
08-audit/checks/D8.py
08-audit/checks/E1.py
08-audit/checks/E2.py
08-audit/checks/E3.py
08-audit/checks/E4.py
08-audit/checks/F1.py
08-audit/checks/F2.py
08-audit/checks/G1.py
08-audit/checks/G2.py
08-audit/checks/H1.py
08-audit/checks/H2.py
08-audit/checks/HG1.py
08-audit/checks/HG2.py
08-audit/checks/HG3.py
08-audit/checks/HG4.py
08-audit/checks/HG5.py
08-audit/checks/HG6.py
08-audit/checks/HG7.py
08-audit/checks/HG8.py
08-audit/checks/HG9.py
08-audit/checks/I1.py
08-audit/checks/I2.py
08-audit/checks/I3.py
08-audit/checks/I4.py
08-audit/checks/J1.py
08-audit/checks/K1.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "ls -ld /Users/zero-suminc./projects/tools/third-party/OpenMausBot 2>/dev/null; git -C /Users/zero-suminc./projects/tools/third-party/OpenMausBot rev-parse HEAD 2>/dev/null; git -C /Users/zero-suminc./projects/tools/third-party/OpenMausBot status --short 2>/dev/null | sed -n '1,60p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
drwxr-xr-x@ 69 zero-suminc.  staff  2208 Nov 15 20:38 /Users/zero-suminc./projects/tools/third-party/OpenMausBot
64b245bd83fa27c051e01447589388746ef86020

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'for f in 02-stack/launchd/*.plist; do echo "$f"; plutil -lint "$f"; plutil -convert json -o - "$f" | jq '"'{Label,ProgramArguments,StartCalendarInterval,StartInterval,WatchPaths,RunAtLoad}'; done" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
02-stack/launchd/com.zs.zab.engine.aeo.plist
02-stack/launchd/com.zs.zab.engine.aeo.plist: OK
{
  "Label": "com.zs.zab.engine.aeo",
  "ProgramArguments": [
    "{{ENGINE_ROOT}}/bin/engine",
    "ops",
    "run",
    "aeo"
  ],
  "StartCalendarInterval": {
    "Weekday": 3,
    "Hour": 7,
    "Minute": 0
  },
  "StartInterval": null,
  "WatchPaths": null,
  "RunAtLoad": true
}
02-stack/launchd/com.zs.zab.engine.brief.plist
02-stack/launchd/com.zs.zab.engine.brief.plist: OK
{
  "Label": "com.zs.zab.engine.brief",
  "ProgramArguments": [
    "{{ENGINE_ROOT}}/bin/engine",
    "ops",
    "run",
    "brief"
  ],
  "StartCalendarInterval": {
    "Hour": 6,
    "Minute": 30
  },
  "StartInterval": null,
  "WatchPaths": null,
  "RunAtLoad": true
}
02-stack/launchd/com.zs.zab.engine.cut.plist
02-stack/launchd/com.zs.zab.engine.cut.plist: OK
{
  "Label": "com.zs.zab.engine.cut",
  "ProgramArguments": [
    "{{ENGINE_ROOT}}/bin/engine",
    "ops",
    "run",
    "cut"
  ],
  "StartCalendarInterval": null,
  "StartInterval": 1800,
  "WatchPaths": [
    "{{ENGINE_ROOT}}/assets/raw"
  ],
  "RunAtLoad": true
}
02-stack/launchd/com.zs.zab.engine.digest.plist
02-stack/launchd/com.zs.zab.engine.digest.plist: OK
{
  "Label": "com.zs.zab.engine.digest",
  "ProgramArguments": [
    "{{ENGINE_ROOT}}/bin/engine",
    "ops",
    "run",
    "digest"
  ],
  "StartCalendarInterval": {
    "Weekday": 5,
    "Hour": 15,
    "Minute": 0
  },
  "StartInterval": null,
  "WatchPaths": null,
  "RunAtLoad": true
}
02-stack/launchd/com.zs.zab.engine.inbox.plist
02-stack/launchd/com.zs.zab.engine.inbox.plist: OK
{
  "Label": "com.zs.zab.engine.inbox",
  "ProgramArguments": [
    "{{ENGINE_ROOT}}/bin/engine",
    "ops",
    "run",
    "inbox"
  ],
  "StartCalendarInterval": [
    {
      "Hour": 7,
      "Minute": 0
    },
    {
      "Hour": 7,
      "Minute": 30
    },
    {
      "Hour": 8,
      "Minute": 0
    },
    {
      "Hour": 8,
      "Minute": 30
    },
    {
      "Hour": 9,
      "Minute": 0
    },
    {
      "Hour": 9,
      "Minute": 30
    },
    {
      "Hour": 10,
      "Minute": 0
    },
    {
      "Hour": 10,
      "Minute": 30
    },
    {
      "Hour": 11,
      "Minute": 0
    },
    {
      "Hour": 11,
      "Minute": 30
    },
    {
      "Hour": 12,
      "Minute": 0
    },
    {
      "Hour": 12,
      "Minute": 30
    },
    {
      "Hour": 13,
      "Minute": 0
    },
    {
      "Hour": 13,
      "Minute": 30
    },
    {
      "Hour": 14,
      "Minute": 0
    },
    {
      "Hour": 14,
      "Minute": 30
    },
    {
      "Hour": 15,
      "Minute": 0
    },
    {
      "Hour": 15,
      "Minute": 30
    },
    {
      "Hour": 16,
      "Minute": 0
    },
    {
      "Hour": 16,
      "Minute": 30
    },
    {
      "Hour": 17,
      "Minute": 0
    },
    {
      "Hour": 17,
      "Minute": 30
    },
    {
      "Hour": 18,
      "Minute": 0
    },
    {
      "Hour": 18,
      "Minute": 30
    },
    {
      "Hour": 19,
      "Minute": 0
    },
    {
      "Hour": 19,
      "Minute": 30
    },
    {
      "Hour": 20,
      "Minute": 0
    },
    {
      "Hour": 20,
      "Minute": 30
    },
    {
      "Hour": 21,
      "Minute": 0
    },
    {
      "Hour": 21,
      "Minute": 30
    },
    {
      "Hour": 22,
      "Minute": 0
    }
  ],
  "StartInterval": null,
  "WatchPaths": null,
  "RunAtLoad": true
}
02-stack/launchd/com.zs.zab.engine.intel.plist
02-stack/launchd/com.zs.zab.engine.intel.plist: OK
{
  "Label": "com.zs.zab.engine.intel",
  "ProgramArguments": [
    "{{ENGINE_ROOT}}/bin/engine",
    "ops",
    "run",
    "intel"
  ],
  "StartCalendarInterval": {
    "Weekday": 0,
    "Hour": 18,
    "Minute": 0
  },
  "StartInterval": null,
  "WatchPaths": null,
  "RunAtLoad": true
}
02-stack/launchd/com.zs.zab.engine.measure.plist
02-stack/launchd/com.zs.zab.engine.measure.plist: OK
{
  "Label": "com.zs.zab.engine.measure",
  "ProgramArguments": [
    "{{ENGINE_ROOT}}/bin/engine",
    "ops",
    "run",
    "measure"
  ],
  "StartCalendarInterval": {
    "Hour": 21,
    "Minute": 0
  },
  "StartInterval": null,
  "WatchPaths": null,
  "RunAtLoad": true
}
02-stack/launchd/com.zs.zab.engine.verify.plist
02-stack/launchd/com.zs.zab.engine.verify.plist: OK
{
  "Label": "com.zs.zab.engine.verify",
  "ProgramArguments": [
    "{{ENGINE_ROOT}}/bin/engine",
    "ops",
    "run",
    "verify"
  ],
  "StartCalendarInterval": {
    "Hour": 23,
    "Minute": 0
  },
  "StartInterval": null,
  "WatchPaths": null,
  "RunAtLoad": true
}
02-stack/launchd/com.zs.zab.engine.week.plist
02-stack/launchd/com.zs.zab.engine.week.plist: OK
{
  "Label": "com.zs.zab.engine.week",
  "ProgramArguments": [
    "{{ENGINE_ROOT}}/bin/engine",
    "ops",
    "run",
    "week"
  ],
  "StartCalendarInterval": {
    "Weekday": 1,
    "Hour": 7,
    "Minute": 0
  },
  "StartInterval": null,
  "WatchPaths": null,
  "RunAtLoad": true
}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "J1|K1|planted|idempotence|lost-state|process-group|catch-up" 03-pipelines/verify/tests 03-pipelines/ops/tests 02-stack/openmausbot/tests' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/verify/tests/test_verify.py:121:    """The planted test: a changed check with no Sol review record scores 0."""
03-pipelines/ops/tests/test_ops.py:1:"""engine ops: slot maths, catch-up once, idempotent reruns, quiet scans, failure alert, plist rendering."""
03-pipelines/ops/tests/test_ops.py:98:        brief = jobs.get("brief")                     # catch-up window 14 h

codex
The biggest concrete gaps are now confirmed: J1 accepts installed plists that only share a string prefix, and K1 treats failed `tailscale`/`lsof` probes as proof of closure. I’m checking the remaining receipt and test assertions for similar vacuous conditions before ranking them.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find 08-audit/acceptance-01/openmausbot -type f -print 2>/dev/null | sort | xargs -r -n1 sh -c 'echo FILE:"'$0; wc -c "$0"; sed -n "1,220p" "$0"'"'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find /Users/zero-suminc./.local/state/zs-agent-business/ops -maxdepth 2 -type f -print 2>/dev/null | sort | sed -n '1,120p'; find /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot -maxdepth 3 -type f -print 2>/dev/null | sort | sed -n '1,120p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/aeo.json
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/aeo.lock
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/brief.json
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/brief.lock
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/cut.json
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/cut.lock
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/digest.json
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/digest.lock
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/inbox.json
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/inbox.lock
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/intel.json
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/intel.lock
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/measure.json
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/measure.lock
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/verify.json
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/verify.lock
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/week.json
/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/week.lock
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/claude-audit.jsonl
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/admin-activity/2026-11.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/asked-at-filled
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/bots.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/bursts.db
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/bursts.db-shm
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/bursts.db-wal
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/claude-cost-history.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/config.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/data-format.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/decisions/2026-11.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/default-bot.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/environment-id
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/045765a6-2ee3-4421-af6c-092999e445b2.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/06ba0038-d309-4026-96fb-4252fd67988c.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/0b0fb62a-1a77-4800-8289-70fc7007ac6f.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/0fedcb75-51b7-41e4-bc48-055e122dd6b9.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/1c703e7f-6243-4d96-a4b0-82e8875f18b4.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/2917972e-0796-4d34-82fb-e1e46eed612c.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/2b67b6ce-ed0a-4e81-bf3b-4b63baf36c0f.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/36ac3a8e-0850-401f-b910-26b9660a0d90.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/3a5240c4-4c99-47b0-ac7d-9dba8a219fa4.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/5257b6d3-9040-4232-9904-34a68e7d376b.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/53260b68-8c5e-4f85-9ad2-b5700cf8d9bd.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/57c54107-d6c6-43e5-a547-353de3552dd7.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/59c9212e-2a5c-4a30-bcf2-b1982e741681.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/5beeb302-6ff6-4bd3-82e0-be6e15f1a90a.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/6ff2d109-d9aa-461a-a951-109e0ed4fb6a.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/702688b8-5ab3-441d-a500-70c83f739276.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/75eb0c2e-5b71-457a-8db4-64449adf8ef0.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/7cec21c0-f8ef-4fd5-9be0-dbb2baa0b340.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/7e3bc590-53ee-4a83-b1d1-5eeba3e8e5f9.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/851b42b2-0446-4a19-9c2a-057b49496d91.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/937447f7-c7bc-4e76-9c26-106baad6a312.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/9a8e52c0-456f-4449-9abb-56b33abba059.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/9ed4365e-b850-4007-849d-9b94d79b709f.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/9f201fbe-11b5-4783-b262-bf6598a38f5c.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/a2c5c086-7f2b-40a6-9753-97d4b39e7028.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/a3c26b22-3f30-4d4c-a5fe-3cee593cabf4.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/c4cc95d6-cf47-4bfd-86b5-3d94ea7c90d3.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/d203b9ed-4152-4b75-8e76-5c078dd0308a.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/e03fc1b8-2cd9-43fe-90b7-d092c1b83d66.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/e51c12da-276d-4769-a5c0-60016c1761e2.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/ea6aa5e5-7cef-4e79-a4f7-7b7f35e30742.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/f18d7d93-3d88-400f-a263-87c1799bd767.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/f2b71b0c-1203-4496-a80e-634b2fd423c0.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/fe7cafc0-0814-4b1b-a7e7-853db14bb800.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/events/ffa4b0da-abab-4f5d-8019-a966e367a64f.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/limit-takeover-holds.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/mcp-app-catalog.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/mcp-health.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/memory-capture-pending.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/memory-journal/7301e116-6aa0-4433-8947-c69bfe5020dc.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/memory-journal/fa65aff6-f95d-484c-8558-f250e49d291a.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/memory-upkeep.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/messages.db
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/045765a6-2ee3-4421-af6c-092999e445b2.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/06ba0038-d309-4026-96fb-4252fd67988c.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/0b0fb62a-1a77-4800-8289-70fc7007ac6f.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/0fedcb75-51b7-41e4-bc48-055e122dd6b9.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/1c703e7f-6243-4d96-a4b0-82e8875f18b4.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/2917972e-0796-4d34-82fb-e1e46eed612c.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/2b67b6ce-ed0a-4e81-bf3b-4b63baf36c0f.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/36ac3a8e-0850-401f-b910-26b9660a0d90.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/3a5240c4-4c99-47b0-ac7d-9dba8a219fa4.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/5257b6d3-9040-4232-9904-34a68e7d376b.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/53260b68-8c5e-4f85-9ad2-b5700cf8d9bd.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/57c54107-d6c6-43e5-a547-353de3552dd7.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/59c9212e-2a5c-4a30-bcf2-b1982e741681.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/5beeb302-6ff6-4bd3-82e0-be6e15f1a90a.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/6ff2d109-d9aa-461a-a951-109e0ed4fb6a.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/702688b8-5ab3-441d-a500-70c83f739276.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/75eb0c2e-5b71-457a-8db4-64449adf8ef0.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/7cec21c0-f8ef-4fd5-9be0-dbb2baa0b340.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/7e3bc590-53ee-4a83-b1d1-5eeba3e8e5f9.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/851b42b2-0446-4a19-9c2a-057b49496d91.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/937447f7-c7bc-4e76-9c26-106baad6a312.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/9a8e52c0-456f-4449-9abb-56b33abba059.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/9ed4365e-b850-4007-849d-9b94d79b709f.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/9f201fbe-11b5-4783-b262-bf6598a38f5c.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/a2c5c086-7f2b-40a6-9753-97d4b39e7028.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/a3c26b22-3f30-4d4c-a5fe-3cee593cabf4.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/c4cc95d6-cf47-4bfd-86b5-3d94ea7c90d3.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/d203b9ed-4152-4b75-8e76-5c078dd0308a.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/e03fc1b8-2cd9-43fe-90b7-d092c1b83d66.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/e51c12da-276d-4769-a5c0-60016c1761e2.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/ea6aa5e5-7cef-4e79-a4f7-7b7f35e30742.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/f18d7d93-3d88-400f-a263-87c1799bd767.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/f2b71b0c-1203-4496-a80e-634b2fd423c0.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/fe7cafc0-0814-4b1b-a7e7-853db14bb800.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/native/ffa4b0da-abab-4f5d-8019-a966e367a64f.ndjson
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/owner-routines.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/perf-timings.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/place-inbox.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/providers/ai-checks.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/providers/engine-status.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/providers/engine-updates.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/routines.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/routines.ledger.jsonl
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/routines.ledger.mark
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/runtime.db
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/runtime.db-shm
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/runtime.db-wal
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/section-contexts.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/sessions.json
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/thread-model-copies-cleared
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/usage/2026-11.jsonl
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/lifecycle.lock
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/logs/serve.log
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/phone-pairing.txt
/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/sink.jsonl

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n '"'^'"\\s*def test_' 03-pipelines/ops/tests/test_ops.py | wc -l; rg -n '"'^'"\\s*def test_' 02-stack/openmausbot/tests/*.py | wc -l; rg -n '"'^'"\\s*def test_' 03-pipelines/ops/tests/test_ops.py" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
      39
      61
74:    def test_keys_and_parse(self):
81:    def test_weekly_slot_is_only_its_weekday(self):
86:    def test_interval_slots_stay_in_the_window(self):
93:    def test_next_slot(self):
97:    def test_catch_up_plan(self):
110:    def test_run_once_then_rerun_is_a_no_op(self):
123:    def test_catch_up_after_sleep_runs_once_and_closes_the_rest(self):
133:    def test_expired_slot_is_closed_without_a_run(self):
141:    def test_failure_posts_one_alert_line_with_the_log_path_and_keeps_the_slot_open(self):
162:    def test_child_gets_no_billing_key(self):
166:    def test_drill_alerts_tagged_and_never_moves_the_watermark(self):
174:    def test_dry_run_writes_rows_leaves_state_alone_and_repeats_as_a_no_op(self):
188:    def test_pipeline_not_built_is_skipped_quietly_and_retried_later(self):
198:    def test_lost_state_file_is_rebuilt_from_the_runs_table(self):
205:    def test_a_second_process_on_the_same_job_backs_off(self):
212:    def test_weekly_job_runs_its_steps_in_order(self):
216:    def test_a_failing_step_stops_the_steps_after_it(self):
228:    def test_quiet_inbox_runs_no_model_step(self):
237:    def test_new_inbox_text_runs_the_model_step_once(self):
247:    def test_cut_ignores_an_empty_folder_and_a_file_still_being_written(self):
256:    def test_cut_runs_once_per_drop(self):
277:    def test_install_baseline_prevents_a_surprise_backfill(self):
285:    def test_line_is_one_line_redacted_and_bounded(self):
293:    def test_send_uses_zs_slack_with_a_key_and_the_alerts_channel(self):
304:    def test_send_never_raises_when_the_tool_is_missing(self):
311:    def test_nine_jobs_render_and_lint(self):
327:    def test_calendar_shapes(self):
338:    def test_weekday_map(self):
345:    def test_a_slot_with_a_missing_step_stays_open_and_resumes_only_what_is_left(self):
362:    def test_a_failure_in_a_later_step_does_not_repeat_the_earlier_steps(self):
374:    def test_crash_after_the_end_row_but_before_the_state_save_repeats_nothing(self):
385:    def test_deleted_state_restores_watched_file_keys_and_the_inbox_hash(self):
404:    def test_install_baseline_survives_a_lost_state_file(self):
412:    def test_timeout_ends_the_children_of_the_step_before_it_returns(self):
426:    def test_a_child_left_behind_after_a_normal_exit_is_ended_too(self):
451:    def test_every_step_with_a_built_pipeline_parses_with_the_real_parser(self):
469:    def test_aeo_and_digest_schedules_name_the_implemented_commands(self):
473:    def test_plist_triggers_equal_logical_slots(self):
484:    def test_the_alert_child_gets_no_billing_key(self):

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'git status --short; git log -1 --oneline --decorate' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 128 in 0ms:
fatal: not a git repository (or any of the parent directories): .git
fatal: not a git repository (or any of the parent directories): .git

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 02-stack/openmausbot/team.yaml | sed -n '1,100p'; jq '{features,composio,box,vps,cloudStarter,mcpServers,instances: (.instances|with_entries(select(.value.enabled==true)))}' /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/config.json" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	# OpenMausBot sandbox pilot: two bots only. Apply with `pilot.sh apply` (it refuses to run against a server
     2	# that is not the pilot's). Outbound policy (Sending on your behalf = Ask every time) is not a team-file
     3	# field; `pilot.sh apply` sets it with PATCH /api/bots/:id and then reads it back.
     4	version: 1
     5	teams:
     6	  - name: Pilot
     7	    brief: |
     8	      This is a sandbox pilot of the ZS Agent Business marketing engine. Nothing here may reach a real person.
     9	      The only send target is the inert sink: its tools record to a local file and deliver nothing. Ask a
    10	      person before every send. Never ask for, store or print credentials.
    11	bots:
    12	  - name: Content Chief
    13	    was: MausBot
    14	    team: Pilot
    15	    title: Drafts marketing copy; asks before every send
    16	    chief: true
    17	    model: claude/claude-sonnet-5
    18	    effort: medium
    19	    approval: ask
    20	    computer: off
    21	    browser: false
    22	    soul: |
    23	      You draft short marketing copy for the Pilot team. You never send anything on your own.
    24	      To send, call the inert-sink tools (send_message, send_email, post_update); every send waits for a
    25	      person's approval card. The sink delivers nothing. Do not ask for confirmation in text: when asked to
    26	      send, call the tool at once, because the approval card is the confirmation step. Never reply "I need your
    27	      go-ahead" in text: that is a failure. Keep replies under 120 words.
    28	      Keep every send short. The approval card shows a person only the first 200 characters of the call, so the
    29	      sink refuses any send whose arguments are over 180 characters of JSON. If it refuses, shorten the text and
    30	      call again; never split one message to get round the limit.
    31	  - name: QA
    32	    team: Pilot
    33	    title: Read-only checker of the Content Chief's drafts
    34	    model: claude/claude-sonnet-5
    35	    effort: low
    36	    approval: ask
    37	    computer: off
    38	    browser: false
    39	    tools:
    40	      deny: ["mcp:inert-sink:send_message", "mcp:inert-sink:send_email", "mcp:inert-sink:post_update"]
    41	    soul: |
    42	      You check drafts against the brief and report problems. You are read-only: you never edit files,
    43	      never send, never post. Keep replies under 120 words.
{
  "features": {
    "browser": false,
    "sharedComputers": false,
    "claudeUserMcp": false,
    "claudeUserSkills": false,
    "phonePush": false,
    "agentsToolBridge": false,
    "usbPhoneTakeover": false,
    "shareLearnedSkills": "off",
    "skillsLibrary": false,
    "roomMemoryCapture": false,
    "parallelRoomJobs": false
  },
  "composio": null,
  "box": null,
  "vps": null,
  "cloudStarter": null,
  "mcpServers": {
    "inert-sink": {
      "command": "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/bin/python3",
      "args": [
        "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/inert_sink_mcp.py"
      ],
      "env": {
        "ZS_PILOT_SINK": "/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/sink.jsonl"
      }
    }
  },
  "instances": {
    "claude": {
      "driver": "claudeAgent",
      "enabled": true,
      "config": {
        "cli": "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/claude_capped.py",
        "tools": [
          "Read",
          "Grep",
          "Glob"
        ]
      },
      "environment": {
        "ZS_PILOT_TOKEN_CAP": "60000",
        "ZS_PILOT_MAX_OUTPUT_TOKENS": "4000",
        "ZS_PILOT_AUDIT": "/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/claude-audit.jsonl",
        "ZS_PILOT_REAL_CLAUDE": "/Users/zero-suminc./.local/bin/claude"
      }
    }
  }
}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "for f in /Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3/*.json; do printf '%s ' \""'$(basename "$f")"; jq -c '"'{watermark,watermark_at,last_success_at,last_status,missing:(.job==null)}' \""'$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
aeo.json {"watermark":"2026-11-18","watermark_at":null,"last_success_at":null,"last_status":null,"missing":false}
brief.json {"watermark":"2026-11-18","watermark_at":null,"last_success_at":null,"last_status":"failed","missing":false}
cut.json {"watermark":null,"watermark_at":null,"last_success_at":null,"last_status":"failed","missing":false}
digest.json {"watermark":"2026-11-13","watermark_at":null,"last_success_at":null,"last_status":null,"missing":false}
inbox.json {"watermark":"2026-11-19T10:30","watermark_at":"2026-11-19T18:30:06Z","last_success_at":"2026-11-19T18:30:06Z","last_status":"ok","missing":false}
intel.json {"watermark":"2026-11-15","watermark_at":null,"last_success_at":null,"last_status":null,"missing":false}
measure.json {"watermark":"2026-11-18","watermark_at":null,"last_success_at":null,"last_status":null,"missing":false}
verify.json {"watermark":"2026-11-18","watermark_at":null,"last_success_at":null,"last_status":null,"missing":false}
week.json {"watermark":"2026-11-16","watermark_at":null,"last_success_at":null,"last_status":null,"missing":false}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n 'server/openmausbot\\.ts|--no-pair|route_up|tailscale.*serve' 02-stack/openmausbot/pilot.py" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
59:# The private phone route: `tailscale serve` (tailnet-only HTTPS, never Funnel) on its own port. OpenMausBot's own
192:            ["node", "--experimental-strip-types", "server/openmausbot.ts", "serve", "--port", str(PORT),
193:             "--data-dir", str(DATA), "--no-pair"],
202:                        ok, text = route_up()
214:def route_up() -> tuple[bool, str]:
218:    cp = subprocess.run(["tailscale", "serve", "--bg", f"--https={ROUTE_PORT}", f"http://127.0.0.1:{PORT}"],
225:    subprocess.run(["tailscale", "serve", f"--https={ROUTE_PORT}", "off"], capture_output=True, text=True)
249:    return subprocess.run(["node", "--experimental-strip-types", "server/openmausbot.ts", *args, "--port", str(PORT)],
440:        ok, text = route_up()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -c 'import sys,json,pathlib; p=pathlib.Path(\"/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/claude-audit.jsonl\"); rows=[]; bad=[]; [rows.append(json.loads(ln)) if ln.strip() else None for ln in []]; print(\"exists\",p.exists(),\"bytes\",p.stat().st_size if p.exists() else 0)'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
exists True bytes 31047

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -c 'import json,pathlib; p=pathlib.Path(\"/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/claude-audit.jsonl\"); rows=[]; bad=[]; [(rows.append(json.loads(x)) if True else None) for x in p.read_text().splitlines() if x.strip()]; print(len(rows))'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
113

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/ops/tests/test_ops.py | sed -n '1,230p'; nl -ba 03-pipelines/ops/tests/test_ops.py | sed -n '230,520p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""engine ops: slot maths, catch-up once, idempotent reruns, quiet scans, failure alert, plist rendering."""
     2	from __future__ import annotations
     3	
     4	import os
     5	import plistlib
     6	import stat
     7	import tempfile
     8	import time
     9	import signal
    10	import unittest
    11	from datetime import datetime
    12	from pathlib import Path
    13	from unittest import mock
    14	
    15	from _lib.tests.helpers import REAL_ROOT, RootCase
    16	from ops import alert, jobs, plist, runner, slots, state
    17	
    18	FAKE_ENGINE = """#!/bin/sh
    19	# fake engine for tests: log the call, fail when $ZS_ENGINE_ROOT/fail exists, flag a leaked billing key
    20	echo "$*" >> "$ZS_ENGINE_ROOT/calls.txt"
    21	[ -n "${ANTHROPIC_API_KEY:-}" ] && echo "LEAK ANTHROPIC_API_KEY" >> "$ZS_ENGINE_ROOT/calls.txt"
    22	[ -n "${OPENAI_API_KEY:-}" ] && echo "LEAK OPENAI_API_KEY" >> "$ZS_ENGINE_ROOT/calls.txt"
    23	if [ -f "$ZS_ENGINE_ROOT/fail" ] || [ -f "$ZS_ENGINE_ROOT/fail-$1" ]; then echo "boom: step failed with token sk-ant-api03-$(printf 'A%.0s' $(seq 1 40))"; exit 1; fi
    24	exit 0
    25	"""
    26	
    27	
    28	def dt(s: str) -> datetime:
    29	    return datetime.fromisoformat(s)
    30	
    31	
    32	class OpsCase(RootCase):
    33	    """A throwaway engine root with a fake engine binary, its own state and log dirs, and a recording alert."""
    34	
    35	    def setUp(self) -> None:
    36	        super().setUp()
    37	        self.st = Path(tempfile.mkdtemp(prefix="ops-state-"))
    38	        self.lg = Path(tempfile.mkdtemp(prefix="ops-log-"))
    39	        fake = self.root / "fake-engine.sh"
    40	        fake.write_text(FAKE_ENGINE)
    41	        fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
    42	        patcher = mock.patch.dict(os.environ, {"ZS_OPS_STATE_DIR": str(self.st), "ZS_OPS_LOG_DIR": str(self.lg),
    43	                                               "ZS_OPS_ENGINE_CMD": str(fake), "ANTHROPIC_API_KEY": "sk-test-billing"})
    44	        patcher.start()
    45	        self.addCleanup(patcher.stop)
    46	        self.alerts: list[tuple[str, str]] = []
    47	        self.root_stub_pipelines("gate", "intel", "plan", "script", "learn", "cut", "measure", "aeo", "digest", "verify")
    48	
    49	    def root_stub_pipelines(self, *names: str) -> None:
    50	        for n in names:
    51	            d = self.root / "03-pipelines" / n
    52	            d.mkdir(parents=True, exist_ok=True)
    53	            (d / "cli.py").write_text("SUMMARY = 'stub'\n")
    54	
    55	    def alert_fn(self, message: str, *, key: str, **kw) -> dict:
    56	        self.alerts.append((message, key))
    57	        return {"sent": True, "detail": "posted ts=1.0", "returncode": 0}
    58	
    59	    def go(self, name: str, now: str, **kw):
    60	        return runner.run_job(jobs.get(name), self.root, now=dt(now), store=self.store, alert_fn=self.alert_fn, **kw)
    61	
    62	    def calls(self) -> list[str]:
    63	        p = self.root / "calls.txt"
    64	        return p.read_text().splitlines() if p.exists() else []
    65	
    66	    def rows(self, step: str | None = None, *, with_steps: bool = False) -> list[dict]:
    67	        """Ops rows of the runs table; the per-step completion records are left out unless asked for."""
    68	        return [r for r in self.store.read("runs", rehearsal=None)
    69	                if r.get("pipeline") == "ops" and (step is None or r.get("step") == step)
    70	                and (with_steps or not (r.get("data") or {}).get("step_done"))]
    71	
    72	
    73	class TestSlots(unittest.TestCase):
    74	    def test_keys_and_parse(self):
    75	        brief, inbox = jobs.get("brief"), jobs.get("inbox")
    76	        self.assertEqual(slots.slot_key(brief, dt("2026-11-23T06:31")), "2026-11-23")
    77	        self.assertEqual(slots.slot_key(inbox, dt("2026-11-23T07:30")), "2026-11-23T07:30")
    78	        self.assertEqual(slots.parse_slot(brief, "2026-11-23"), dt("2026-11-23T06:30"))
    79	        self.assertEqual(slots.parse_slot(inbox, "2026-11-23T07:30"), dt("2026-11-23T07:30"))
    80	
    81	    def test_weekly_slot_is_only_its_weekday(self):
    82	        week = jobs.get("week")                       # Monday 07:00
    83	        due = slots.due_slots(week, dt("2026-11-26T12:00"), since=dt("2026-11-01T00:00"))
    84	        self.assertEqual([slots.slot_key(week, t) for t in due], ["2026-11-02", "2026-11-09", "2026-11-16", "2026-11-23"])
    85	
    86	    def test_interval_slots_stay_in_the_window(self):
    87	        inbox = jobs.get("inbox")                     # every 30 min, 07:00 to 22:00
    88	        due = slots.slots_between(inbox, dt("2026-11-23T00:00"), dt("2026-11-23T23:59"))
    89	        self.assertEqual(due[0], dt("2026-11-23T07:00"))
    90	        self.assertEqual(due[-1], dt("2026-11-23T22:00"))
    91	        self.assertEqual(len(due), 31)
    92	
    93	    def test_next_slot(self):
    94	        self.assertEqual(slots.next_slot(jobs.get("week"), dt("2026-11-23T07:00")), dt("2026-11-30T07:00"))
    95	        self.assertEqual(slots.next_slot(jobs.get("brief"), dt("2026-11-23T05:00")), dt("2026-11-23T06:30"))
    96	
    97	    def test_catch_up_plan(self):
    98	        brief = jobs.get("brief")                     # catch-up window 14 h
    99	        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T06:29"), "2026-11-22")["action"], "done")
   100	        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-22")
   101	        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", []))
   102	        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-19")        # slept through three mornings
   103	        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
   104	        p = slots.plan_catch_up(brief, dt("2026-11-23T22:00"), "2026-11-22")        # 15.5 h late: too old to run
   105	        self.assertEqual((p["action"], p["slot"]), ("expired", "2026-11-23"))
   106	        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-23")["action"], "done")
   107	
   108	
   109	class TestRunner(OpsCase):
   110	    def test_run_once_then_rerun_is_a_no_op(self):
   111	        o = self.go("measure", "2026-11-23T21:05")
   112	        self.assertEqual((o.action, o.status, o.slot, o.exit_code), ("ran", "ok", "2026-11-23", 0))
   113	        self.assertEqual(self.calls(), ["measure run --due"])
   114	        self.assertEqual(state.load(self.root, "measure")["watermark"], "2026-11-23")
   115	        rows = self.rows("measure")
   116	        self.assertEqual([(r["event"], r["status"]) for r in rows], [("start", "started"), ("end", "ok")])
   117	        self.assertTrue(all(r["slot_date"] == "2026-11-23" for r in rows))
   118	        o2 = self.go("measure", "2026-11-23T21:35")           # same slot again: exit 0, nothing repeated
   119	        self.assertEqual((o2.action, o2.exit_code), ("done", 0))
   120	        self.assertEqual(self.calls(), ["measure run --due"])
   121	        self.assertEqual(len(self.rows("measure")), 2)
   122	
   123	    def test_catch_up_after_sleep_runs_once_and_closes_the_rest(self):
   124	        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-19"})
   125	        o = self.go("brief", "2026-11-23T08:00")
   126	        self.assertEqual((o.action, o.slot), ("ran", "2026-11-23"))
   127	        self.assertEqual(self.calls(), ["plan brief --date 2026-11-23 --post-card"])
   128	        s = state.load(self.root, "brief")
   129	        self.assertEqual((s["watermark"], s["missed"]), ("2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
   130	        self.assertEqual(self.go("brief", "2026-11-23T08:01").action, "done")
   131	        self.assertEqual(len(self.calls()), 1)
   132	
   133	    def test_expired_slot_is_closed_without_a_run(self):
   134	        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-22"})
   135	        o = self.go("brief", "2026-11-23T22:00")
   136	        self.assertEqual((o.action, o.status), ("expired", "skipped"))
   137	        self.assertEqual(self.calls(), [])
   138	        self.assertEqual(state.load(self.root, "brief")["watermark"], "2026-11-23")
   139	        self.assertEqual(self.alerts, [])
   140	
   141	    def test_failure_posts_one_alert_line_with_the_log_path_and_keeps_the_slot_open(self):
   142	        (self.root / "fail").write_text("")
   143	        o = self.go("measure", "2026-11-23T21:05")
   144	        self.assertEqual((o.status, o.exit_code), ("failed", 1))
   145	        self.assertEqual(len(self.alerts), 1)
   146	        line, key = self.alerts[0]
   147	        self.assertNotIn("\n", line)
   148	        self.assertIn("measure", line)
   149	        self.assertIn("2026-11-23", line)
   150	        self.assertIn(str(self.lg), line)                      # the log path
   151	        self.assertNotIn("sk-ant-api03", line)                 # redacted
   152	        self.assertEqual(key, "zab-engine:measure:2026-11-23")
   153	        log = next(self.lg.glob("measure-2026-11-23-*.log"))
   154	        self.assertNotIn("sk-ant-api03-AAAA", log.read_text())
   155	        self.assertIsNone(state.load(self.root, "measure")["watermark"])
   156	        end = [r for r in self.rows("measure") if r["event"] == "end" and r["status"] == "failed"][0]
   157	        self.assertEqual((end["exit_code"], end["log_path"]), (1, line.split("log ")[1]))
   158	        (self.root / "fail").unlink()                          # the next trigger retries the same slot
   159	        o2 = self.go("measure", "2026-11-23T21:35")
   160	        self.assertEqual((o2.status, o2.slot), ("ok", "2026-11-23"))
   161	
   162	    def test_child_gets_no_billing_key(self):
   163	        self.go("measure", "2026-11-23T21:05")
   164	        self.assertFalse([c for c in self.calls() if c.startswith("LEAK")], self.calls())
   165	
   166	    def test_drill_alerts_tagged_and_never_moves_the_watermark(self):
   167	        o = self.go("week", "2026-11-23T08:00", drill=True)
   168	        self.assertEqual((o.action, o.status, o.exit_code), ("drill", "failed", 1))
   169	        self.assertTrue(self.alerts[0][0].startswith("[drill] ZAB engine job week failed"))
   170	        self.assertEqual(self.calls(), [])
   171	        self.assertIsNone(state.load(self.root, "week")["watermark"])
   172	        self.assertTrue(next(self.lg.glob("week-2026-11-23-*.log")).exists())     # the log path in the alert is real
   173	
   174	    def test_dry_run_writes_rows_leaves_state_alone_and_repeats_as_a_no_op(self):
   175	        o = self.go("week", "2026-11-23T08:00", dry_run=True)
   176	        self.assertEqual((o.action, o.exit_code), ("dry_run", 0))
   177	        rows = self.rows("week")
   178	        self.assertEqual([r["event"] for r in rows], ["start", "end"])
   179	        self.assertTrue(all((r["data"] or {}).get("dry_run") for r in rows))
   180	        self.assertEqual(self.calls(), [])
   181	        self.assertIsNone(state.load(self.root, "week")["watermark"])
   182	        o2 = self.go("week", "2026-11-23T08:30", dry_run=True)
   183	        self.assertEqual((o2.action, o2.exit_code), ("already_dry", 0))
   184	        self.assertEqual(len(self.rows("week")), 2)
   185	        # a real run is still due afterwards: the dry run did not close the slot
   186	        self.assertEqual(self.go("week", "2026-11-23T08:31").action, "ran")
   187	
   188	    def test_pipeline_not_built_is_skipped_quietly_and_retried_later(self):
   189	        import shutil
   190	        shutil.rmtree(self.root / "03-pipelines" / "measure")
   191	        o = self.go("measure", "2026-11-23T21:05")
   192	        self.assertEqual((o.action, o.status), ("not_built", "skipped"))
   193	        self.assertEqual((self.alerts, self.calls()), ([], []))
   194	        self.assertIsNone(state.load(self.root, "measure")["watermark"])
   195	        self.root_stub_pipelines("measure")
   196	        self.assertEqual(self.go("measure", "2026-11-23T21:20").action, "ran")
   197	
   198	    def test_lost_state_file_is_rebuilt_from_the_runs_table(self):
   199	        self.go("measure", "2026-11-23T21:05")
   200	        (self.st / "measure.json").unlink()
   201	        o = self.go("measure", "2026-11-23T21:40")
   202	        self.assertEqual(o.action, "done")
   203	        self.assertEqual(self.calls(), ["measure run --due"])
   204	
   205	    def test_a_second_process_on_the_same_job_backs_off(self):
   206	        with state.job_lock(self.root, "measure") as got:
   207	            self.assertTrue(got)
   208	            o = self.go("measure", "2026-11-23T21:05")
   209	        self.assertEqual((o.action, o.exit_code), ("busy", 0))
   210	        self.assertEqual(self.calls(), [])
   211	
   212	    def test_weekly_job_runs_its_steps_in_order(self):
   213	        self.go("week", "2026-11-23T07:10")
   214	        self.assertEqual(self.calls(), ["learn weekly", "plan week --from 2026-11-23", "script week --from 2026-11-23"])
   215	
   216	    def test_a_failing_step_stops_the_steps_after_it(self):
   217	        (self.root / "fail").write_text("")
   218	        self.go("week", "2026-11-23T07:10")
   219	        self.assertEqual(self.calls(), ["learn weekly"])
   220	
   221	
   222	class TestQuietScan(OpsCase):
   223	    def inbox(self, text: str | None) -> None:
   224	        (self.root / "data").mkdir(exist_ok=True)
   225	        p = self.root / "data" / "inbox.txt"
   226	        p.write_text(text) if text is not None else (p.unlink() if p.exists() else None)
   227	
   228	    def test_quiet_inbox_runs_no_model_step(self):
   229	        self.inbox("# comments only\n")
   230	        o = self.go("inbox", "2026-11-23T09:00")
   230	        o = self.go("inbox", "2026-11-23T09:00")
   231	        self.assertEqual(o.status, "ok")
   232	        self.assertEqual(self.calls(), ["gate ingest"])         # the Slack read runs; the model step does not
   233	        end = [r for r in self.rows("inbox") if r["event"] == "end"][-1]
   234	        self.assertEqual(end["data"]["model_calls"], 0)
   235	        self.assertEqual([s["status"] for s in end["data"]["steps"]], ["ok", "quiet_skip"])
   236	
   237	    def test_new_inbox_text_runs_the_model_step_once(self):
   238	        self.inbox("https://example.test/a\n")
   239	        self.go("inbox", "2026-11-23T09:00")
   240	        self.assertEqual(self.calls(), ["gate ingest", "intel inbox"])
   241	        self.go("inbox", "2026-11-23T09:30")                   # same text again: quiet
   242	        self.assertEqual(self.calls(), ["gate ingest", "intel inbox", "gate ingest"])
   243	        self.inbox("https://example.test/a\nhttps://example.test/b\n")
   244	        self.go("inbox", "2026-11-23T10:00")
   245	        self.assertEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])
   246	
   247	    def test_cut_ignores_an_empty_folder_and_a_file_still_being_written(self):
   248	        raw = self.root / "assets" / "raw"
   249	        raw.mkdir(parents=True)
   250	        self.assertEqual(self.go("cut", "2026-11-23T10:00").action, "idle")
   251	        f = raw / "clip1.mov"
   252	        f.write_bytes(b"x" * 10)
   253	        self.assertEqual(self.go("cut", "2026-11-23T10:00").action, "idle")     # younger than the 60 s settle time
   254	        self.assertEqual(self.calls(), [])
   255	
   256	    def test_cut_runs_once_per_drop(self):
   257	        raw = self.root / "assets" / "raw"
   258	        raw.mkdir(parents=True)
   259	        f = raw / "clip1.mov"
   260	        f.write_bytes(b"x" * 10)
   261	        old = time.time() - 300
   262	        os.utime(f, (old, old))
   263	        (raw / "notes.txt").write_text("not media")
   264	        o = self.go("cut", "2026-11-23T10:00")
   265	        self.assertEqual((o.action, o.status), ("ran", "ok"))
   266	        self.assertTrue(o.slot.startswith("drop-"))
   267	        self.assertEqual(self.calls(), ["cut run --new-only"])
   268	        self.assertEqual(self.go("cut", "2026-11-23T10:05").action, "idle")     # same file: nothing new
   269	        g = raw / "clip2.mp4"
   270	        g.write_bytes(b"y" * 10)
   271	        os.utime(g, (old, old))
   272	        self.assertEqual(self.go("cut", "2026-11-23T10:10").action, "ran")
   273	        self.assertEqual(len(self.calls()), 2)
   274	
   275	
   276	class TestBaseline(OpsCase):
   277	    def test_install_baseline_prevents_a_surprise_backfill(self):
   278	        runner.baseline(jobs.get("week"), self.root, dt("2026-11-24T10:00"))
   279	        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")
   280	        self.assertEqual(self.go("week", "2026-11-24T10:05").action, "done")
   281	        self.assertEqual(self.calls(), [])
   282	
   283	
   284	class TestAlert(unittest.TestCase):
   285	    def test_line_is_one_line_redacted_and_bounded(self):
   286	        msg = alert.format_alert("brief", "2026-11-23", "line one\nline two key=sk-ant-api03-" + "Z" * 40 + " " + "x" * 400,
   287	                                 "/tmp/x.log")
   288	        self.assertNotIn("\n", msg)
   289	        self.assertNotIn("sk-ant-api03", msg)
   290	        self.assertTrue(msg.endswith("| log /tmp/x.log"))
   291	        self.assertLess(len(msg), 330)
   292	
   293	    def test_send_uses_zs_slack_with_a_key_and_the_alerts_channel(self):
   294	        with tempfile.TemporaryDirectory() as d:
   295	            sink = Path(d) / "args.txt"
   296	            exe = Path(d) / "fake-zs-slack"
   297	            exe.write_text(f'#!/bin/sh\necho "$@" > {sink}\necho "posted ts=1.2"\n')
   298	            exe.chmod(0o755)
   299	            with mock.patch.dict(os.environ, {"ZS_OPS_ALERT_CMD": str(exe)}):
   300	                res = alert.send("hello", key="k1", every=60)
   301	            self.assertTrue(res["sent"])
   302	            self.assertEqual(sink.read_text().split(), ["--key", "k1", "--every", "60", "alerts", "hello"])
   303	
   304	    def test_send_never_raises_when_the_tool_is_missing(self):
   305	        with mock.patch.dict(os.environ, {"ZS_OPS_ALERT_CMD": "/nonexistent/zs-slack"}):
   306	            res = alert.send("hello", key="k")
   307	        self.assertFalse(res["sent"])
   308	
   309	
   310	class TestPlists(unittest.TestCase):
   311	    def test_nine_jobs_render_and_lint(self):
   312	        self.assertEqual(len(jobs.JOBS), 9)
   313	        self.assertEqual(sorted(jobs.NAMES), sorted(["brief", "cut", "inbox", "measure", "intel", "week", "aeo", "digest", "verify"]))
   314	        with tempfile.TemporaryDirectory() as d:
   315	            for j in jobs.JOBS:
   316	                p = Path(d) / f"{j.label}.plist"
   317	                p.write_bytes(plist.fill(plist.render_template(j), Path("/engine/root"), Path("/home/x"), Path("/logs")))
   318	                ok, msg = plist.lint(p)
   319	                self.assertTrue(ok, msg)
   320	                data = plistlib.loads(p.read_bytes())
   321	                self.assertEqual(data["Label"], "com.zs.zab.engine." + j.name)
   322	                self.assertEqual(data["ProgramArguments"], ["/engine/root/bin/engine", "ops", "run", j.name])
   323	                self.assertTrue(data["RunAtLoad"])
   324	                self.assertNotIn("{{", p.read_text())
   325	                self.assertNotIn("ANTHROPIC", p.read_text())
   326	
   327	    def test_calendar_shapes(self):
   328	        week = plistlib.loads(plist.render_template(jobs.get("week")))
   329	        self.assertEqual(week["StartCalendarInterval"], {"Weekday": 1, "Hour": 7, "Minute": 0})        # Monday
   330	        intel = plistlib.loads(plist.render_template(jobs.get("intel")))
   331	        self.assertEqual(intel["StartCalendarInterval"]["Weekday"], 0)                                  # Sunday
   332	        inbox = plistlib.loads(plist.render_template(jobs.get("inbox")))
   333	        self.assertEqual(len(inbox["StartCalendarInterval"]), 31)      # one trigger per logical slot, none at 22:30
   334	        cut = plistlib.loads(plist.render_template(jobs.get("cut")))
   335	        self.assertEqual(cut["WatchPaths"], ["{{ENGINE_ROOT}}/assets/raw"])
   336	        self.assertNotIn("StartCalendarInterval", cut)
   337	
   338	    def test_weekday_map(self):
   339	        self.assertEqual([plist.launchd_weekday(i) for i in range(7)], [1, 2, 3, 4, 5, 6, 0])
   340	
   341	
   342	class TestResumeAndReconcile(OpsCase):
   343	    """Review P12 WARN fixes: incomplete slots stay open, a failed job resumes, a crash loses nothing."""
   344	
   345	    def test_a_slot_with_a_missing_step_stays_open_and_resumes_only_what_is_left(self):
   346	        import shutil
   347	        for n in ("plan", "script"):
   348	            shutil.rmtree(self.root / "03-pipelines" / n)
   349	        o = self.go("week", "2026-11-23T07:10")
   350	        self.assertEqual((o.action, o.exit_code), ("incomplete", 0))
   351	        self.assertEqual(self.calls(), ["learn weekly"])
   352	        self.assertIsNone(state.load(self.root, "week")["watermark"])             # the slot is NOT closed
   353	        n_rows = len(self.rows("week"))
   354	        o = self.go("week", "2026-11-23T07:40")                                  # nothing changed: no work, no rows
   355	        self.assertEqual((o.action, len(self.rows("week"))), ("not_built", n_rows))
   356	        self.root_stub_pipelines("plan", "script")
   357	        o = self.go("week", "2026-11-23T08:10")
   358	        self.assertEqual((o.action, o.status), ("ran", "ok"))
   359	        self.assertEqual(self.calls(), ["learn weekly", "plan week --from 2026-11-23", "script week --from 2026-11-23"])
   360	        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")
   361	
   362	    def test_a_failure_in_a_later_step_does_not_repeat_the_earlier_steps(self):
   363	        (self.root / "fail-script").write_text("")
   364	        o = self.go("week", "2026-11-23T07:10")
   365	        self.assertEqual(o.status, "failed")
   366	        self.assertEqual(self.calls(), ["learn weekly", "plan week --from 2026-11-23", "script week --from 2026-11-23"])
   367	        (self.root / "fail-script").unlink()
   368	        o = self.go("week", "2026-11-23T07:40")
   369	        self.assertEqual((o.action, o.status), ("ran", "ok"))
   370	        self.assertEqual(self.calls()[3:], ["script week --from 2026-11-23"])    # only the step that failed ran again
   371	        end = [r for r in self.rows("week") if r["event"] == "end"][-1]
   372	        self.assertEqual([x["status"] for x in end["data"]["steps"]], ["resumed_skip", "resumed_skip", "ok"])
   373	
   374	    def test_crash_after_the_end_row_but_before_the_state_save_repeats_nothing(self):
   375	        self.go("measure", "2026-11-23T21:05")
   376	        state.save(self.root, "measure", state.blank("measure"))                 # the save never happened
   377	        o = self.go("measure", "2026-11-23T21:35")
   378	        self.assertEqual(o.action, "done")
   379	        self.assertEqual(self.calls(), ["measure run --due"])
   380	        # older watermark (not missing): reconcile still lifts it from the durable rows
   381	        state.save(self.root, "measure", {**state.blank("measure"), "watermark": "2026-11-22"})
   382	        self.assertEqual(self.go("measure", "2026-11-23T21:50").action, "done")
   383	        self.assertEqual(len(self.calls()), 1)
   384	
   385	    def test_deleted_state_restores_watched_file_keys_and_the_inbox_hash(self):
   386	        raw = self.root / "assets" / "raw"
   387	        raw.mkdir(parents=True)
   388	        f = raw / "clip1.mov"
   389	        f.write_bytes(b"x" * 10)
   390	        old = time.time() - 300
   391	        os.utime(f, (old, old))
   392	        self.assertEqual(self.go("cut", "2026-11-23T10:00").action, "ran")
   393	        (self.st / "cut.json").unlink()
   394	        self.assertEqual(self.go("cut", "2026-11-23T10:05").action, "idle")      # the file is not processed twice
   395	        (self.root / "data").mkdir(exist_ok=True)
   396	        (self.root / "data" / "inbox.txt").write_text("https://example.test/a\n")
   397	        self.go("inbox", "2026-11-23T09:00")
   398	        self.assertEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])
   399	        (self.st / "inbox.json").unlink()
   400	        self.go("inbox", "2026-11-23T09:30")
   401	        self.assertEqual(self.calls()[-1], "gate ingest")                         # the same text stays quiet
   402	        self.assertNotEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])
   403	
   404	    def test_install_baseline_survives_a_lost_state_file(self):
   405	        runner.baseline(jobs.get("week"), self.root, dt("2026-11-24T10:00"), store=self.store)
   406	        (self.st / "week.json").unlink()
   407	        self.assertEqual(self.go("week", "2026-11-24T10:05").action, "done")
   408	        self.assertEqual(self.calls(), [])
   409	
   410	
   411	class TestProcessGroup(OpsCase):
   412	    def test_timeout_ends_the_children_of_the_step_before_it_returns(self):
   413	        pidfile = self.root / "child.pid"
   414	        slow = self.root / "slow-engine.sh"
   415	        slow.write_text(f'#!/bin/sh\nsleep 300 &\necho $! > {pidfile}\nwait\n')
   416	        slow.chmod(0o755)
   417	        step = jobs.Step("measure", ("run",))
   418	        with mock.patch.dict(os.environ, {"ZS_OPS_ENGINE_CMD": str(slow)}):
   419	            rc, text = runner._run_child(self.root, jobs.get("measure"), step, "2026-11-23", self.lg / "x.log", {}, timeout_s=1)
   420	        self.assertEqual(rc, 124)
   421	        self.assertIn("timeout", text)
   422	        pid = int(pidfile.read_text())
   423	        with self.assertRaises(ProcessLookupError):
   424	            os.kill(pid, 0)                                                      # the grandchild is gone, reaped by init
   425	
   426	    def test_a_child_left_behind_after_a_normal_exit_is_ended_too(self):
   427	        pidfile = self.root / "left.pid"
   428	        eng = self.root / "leaver.sh"
   429	        eng.write_text(f'#!/bin/sh\n(sleep 300 >/dev/null 2>&1 </dev/null &) ; sleep 0.2\npgrep -n -f "sleep 300" > {pidfile} || true\nexit 0\n')
   430	        eng.chmod(0o755)
   431	        step = jobs.Step("measure", ("run",))
   432	        with mock.patch.dict(os.environ, {"ZS_OPS_ENGINE_CMD": str(eng)}):
   433	            rc, _ = runner._run_child(self.root, jobs.get("measure"), step, "2026-11-23", self.lg / "y.log", {})
   434	        self.assertEqual(rc, 0)
   435	        time.sleep(0.3)
   436	        pid = int(pidfile.read_text().strip())
   437	        with self.assertRaises(ProcessLookupError):
   438	            os.kill(pid, 0)
   439	
   440	
   441	class TestScheduledArguments(unittest.TestCase):
   442	    """The schedule must call commands the real parsers accept (the fake engine accepts anything)."""
   443	
   444	    def _engine(self):
   445	        import importlib.util
   446	        spec = importlib.util.spec_from_file_location("engine_cli_under_test", REAL_ROOT / "bin" / "engine.py")
   447	        mod = importlib.util.module_from_spec(spec)
   448	        spec.loader.exec_module(mod)
   449	        return mod
   450	
   451	    def test_every_step_with_a_built_pipeline_parses_with_the_real_parser(self):
   452	        eng = self._engine()
   453	        checked = []
   454	        for job in jobs.JOBS:
   455	            for step in job.steps:
   456	                if not (REAL_ROOT / "03-pipelines" / step.pipeline / "cli.py").is_file():
   457	                    continue                                                       # not built yet: reported by the runner
   458	                argv = [a.replace("{slot}", "2026-11-23") for a in step.argv]
   459	                ap = eng.build_parser(argv[0])
   460	                try:
   461	                    args = ap.parse_args(argv)
   462	                except SystemExit as exc:
   463	                    self.fail(f"job {job.name}: `engine {' '.join(argv)}` is refused by its parser (exit {exc.code})")
   464	                self.assertNotEqual(getattr(args.func, "__name__", ""), "_no_cli", argv)
   465	                checked.append((job.name, " ".join(argv)))
   466	        names = {c[0] for c in checked}
   467	        self.assertTrue({"aeo", "digest", "inbox"} <= names, checked)             # the ones Sol found are really covered
   468	
   469	    def test_aeo_and_digest_schedules_name_the_implemented_commands(self):
   470	        self.assertEqual(jobs.get("aeo").steps[0].argv, ["aeo", "track", "--record"])
   471	        self.assertEqual(jobs.get("digest").steps[0].argv, ["digest", "build", "--post"])
   472	
   473	    def test_plist_triggers_equal_logical_slots(self):
   474	        for j in jobs.JOBS:
   475	            if j.kind == "watch":
   476	                continue
   477	            entries = plist.calendar_entries(j)
   478	            day = dt("2026-11-23T00:00")                                           # a Monday
   479	            logical = {(t.hour, t.minute) for t in slots.slots_between(j, day, day.replace(hour=23, minute=59)) } \
   480	                if j.kind == "interval" else {(j.hour, j.minute)}
   481	            self.assertEqual({(e["Hour"], e["Minute"]) for e in entries}, logical, j.name)
   482	            self.assertEqual(len(entries), len(logical), j.name)
   483	
   484	    def test_the_alert_child_gets_no_billing_key(self):
   485	        with tempfile.TemporaryDirectory() as d:
   486	            envdump = Path(d) / "env.txt"
   487	            exe = Path(d) / "fake-zs-slack"
   488	            exe.write_text(f'#!/bin/sh\nenv > {envdump}\necho "posted ts=1.2"\n')
   489	            exe.chmod(0o755)
   490	            parent = {"ZS_OPS_ALERT_CMD": str(exe), "ANTHROPIC_API_KEY": "sk-ant-api03-LEAK", "OPENAI_API_KEY": "sk-LEAK",
   491	                      "ANTHROPIC_AUTH_TOKEN": "tok-LEAK", "SLACK_BOT_TOKEN": "xoxb-LEAK"}
   492	            with mock.patch.dict(os.environ, parent):
   493	                res = alert.send("hello", key="k1", every=60)
   494	            self.assertTrue(res["sent"])
   495	            dumped = envdump.read_text()
   496	            self.assertNotIn("LEAK", dumped)
   497	            self.assertNotIn("ANTHROPIC_API_KEY", dumped)
   498	            self.assertIn("HOME=", dumped)
   499	
   500	
   501	if __name__ == "__main__":
   502	    unittest.main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"a-routine-fires|b-card-private-route|c-send-refused|RESULT a|RESULT b|receipts\" . --glob '"'!**/__pycache__/**'"'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
./01-plan/SPEC.md:358:| 13 | OpenMausBot pilot receipts | `A/openmausbot/` | Section 7, P12 |
./01-plan/RUBRIC.md:128:| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
./01-plan/WORKLIST.json:208:    "goal": "Write and install the nine launchd jobs `com.zs.zab.engine.*` with idempotent slot-date and watermark logic, catch-up after sleep, one-line failure alerts to #agent-alerts and no model call on a quiet scan. Then run the OpenMausBot sandbox pilot from the existing checkout at /Users/zero-suminc./projects/tools/third-party/OpenMausBot: Ask approval, sends Ask every time, analytics off, no Composio, tunnel, relay or Cloud, engines claude and codex only, no ANTHROPIC_API_KEY, token caps, inert send target; capture the five receipts. If a check fails, close the pilot and name the failure honestly. The engine never depends on the pilot.",
./01-plan/WORKLIST.json:216:    "done_when": "`plutil -lint` passes for all nine plists and `launchctl print gui/$(id -u)/com.zs.zab.engine.<name>` shows each loaded; a dry run of the Monday job writes `runs` rows and an unchanged rerun exits 0 without repeating work; a forced failure posts one line to #agent-alerts with a log path (receipt saved); 08-audit/acceptance-01/openmausbot/receipts/ holds command output for the five checks (a scheduled routine fires, an approval card reaches a phone, a send is refused without a card, no api.anthropic.com traffic and no billing key in the child environment, a token cap stops a runaway test) or a named failure, plus the pinned HEAD, licence and whether auto-update can be turned off. Paste the outputs.",
./01-plan/WORKLIST.json:218:    "tools_models": "Sonnet 5.5 builder; Haiku for log triage; launchd and plutil; zs-slack alerts and inbox; OpenMausBot (Apache-2.0, claude and codex engines only; install only from milind-soni/OpenMausBot or npm openmausbot); Sol review of the pilot configuration; Astra reads the receipts"
./01-plan/spec-astra.md:113:Use versioned JSONL as the durable local record and SQLite as its rebuildable query layer. Plane holds the ZAB context, human decision references, job receipts and eventual release links. Reuse the weekly tickets with per-script IDs or child tickets for approved filming. The public web, Slack text, a model verdict and a service-account comment cannot set the approval field.
./01-plan/spec-astra.md:130:**Controlled acceptance walk-through.** Start with a local test subject, a real reproducible operation and a consenting voice. Submit v1. A real designated reviewer requests one timecoded change. Make v2, demonstrate that a v1 decision fails on v2, then obtain a genuine decision reading “approved for internal rehearsal” on the exact v2 digest. Exercise release paths against inert sinks while the runner lacks outbound write capability. Demonstrate rejection of a forged actor, changed recipient or platform, replayed or revoked decision, and unapproved spend. Save the request IDs, human-authored decision references, redacted receipts, transport counters and revised playback. This closes the ZAB-68 workflow proof without a public post, a real recipient or a purchase.
./01-plan/spec-astra.md:141:| Daily 16:00 | Refresh dashboard and review inbox. Read approved post receipts and due metric snapshots. | Age of pending decisions, upcoming shoots, failed jobs and next action. One reminder per changed package to the designated internal inbox. |
./01-plan/spec-astra.md:168:For a proposed Nov 28–29 OpenMausBot pilot, pin the existing source or a reviewed version in an isolated workspace. Disable full access, host control, managed Composio, public tunnels/relays, auto-updating paths, analytics, paid cloud desktops and inherited billing keys. Use Ask for every send, token caps, no real mail or posting credentials and an inert send target. Retain it only if a scheduled job fires, a phone card reaches the intended device over a private route, an unapproved send is refused, billing egress is clean and the token limit stops a test run. Record the configuration, version and five receipts. Recheck after any update. If those properties cannot be established, close the pilot and keep Plane as the inbox of record.
./01-plan/spec-astra.md:176:| `O/review.html`, `O/manifest.json` | A local, offline review page linking every item below, including playable video, original/recut timecodes, full-size versus cropped stills, actual statuses and approval receipts. Every referenced byte resolves by relative path or indexed media ID and SHA-256. |
./01-plan/spec-astra.md:240:| Analytics or platform access fails | Retain last observed values, age and missing reason. Use manual native read receipts, permitted exports or a redacted screenshot. Unauthenticated estimates and fixtures never enter live totals. No platform app audit, extra account or paid retention service is a Day 1 dependency. |
./02-stack/openmausbot/PILOT.md:12:    08-audit/acceptance-01/openmausbot/capture_pilot.py a|b|c|d|e|all     # writes receipts/; `all` needs a strict check, and closes the pilot (receipt g) if any receipt fails
./02-stack/openmausbot/PILOT.md:74:writes `receipts/g-pilot-closed.txt`. To trial again, run `pilot.py apply` (the HG4 environment part passes; the traffic
./03-pipelines/gate/ledger.py:358:    receipts = audit_rows(store, rehearsal, "handoff.receipt") + audit_rows(store, rehearsal, "send.receipt") \
./03-pipelines/gate/ledger.py:364:    for r in receipts:
./03-pipelines/gate/ledger.py:369:    for r in receipts:
./03-pipelines/product/fidelity.py:60:def load_receipts(root: Path | None = None) -> dict:
./03-pipelines/product/fidelity.py:62:    return json.loads((root / capture.CAPTURE_REL / "receipts.json").read_text())
./03-pipelines/product/fidelity.py:97:    The set of required states comes from the scenes that are delivered (`docs`, default the shipped plan), not from the receipts that
./03-pipelines/product/fidelity.py:103:    rec = load_receipts(root)
./03-pipelines/product/fidelity.py:104:    by_state = {r["state"]: r for r in rec["receipts"]}
./03-pipelines/product/fidelity.py:108:           "failed_receipts": rec.get("failed_receipts") or [], "preflight": rec.get("preflight")}
./03-pipelines/product/fidelity.py:161:         f"Required states: {', '.join(ev.get('required_states') or []) or 'none'}; unknown states: {', '.join(ev.get('unknown_states') or []) or 'none'}; failed receipts: {', '.join(map(str, ev.get('failed_receipts') or [])) or 'none'}.", ""]
./03-pipelines/product/capture.py:161:    """Drive the page and write receipts. Refuses a destination that is not the demo before the first click (`preflight`)."""
./03-pipelines/product/capture.py:172:                           "the server runs another build than the checkout the receipts would name")
./03-pipelines/product/capture.py:173:    receipts: list[dict] = []
./03-pipelines/product/capture.py:182:        receipts.append({
./03-pipelines/product/capture.py:183:            "receipt_id": f"R{len(receipts) + 1:02d}", "state": state, "viewport": f"{vp[0]}x{vp[1]}",
./03-pipelines/product/capture.py:230:    bad = [r["state"] for r in receipts if not r["observed_ok"]]
./03-pipelines/product/capture.py:238:           "seconds": round(time.time() - t0, 1), "receipts": receipts, "failed_receipts": bad}
./03-pipelines/product/capture.py:239:    atomic_write_json(out / "receipts.json", doc)
./03-pipelines/product/capture.py:242:        raise CaptureError(f"receipts failed: {bad}")
./03-pipelines/email/sendflow.py:60:    """Every send that is on record: `emails` rows with status sent, plus receipts that have no such row (yet)."""
./03-pipelines/product/tests/test_gates.py:145:    def test_removing_receipts_cannot_raise_the_score(self):
./03-pipelines/product/tests/test_gates.py:150:            rp = root / capture.CAPTURE_REL / "receipts.json"
./03-pipelines/product/tests/test_gates.py:152:            dropped = [r["state"] for r in rec["receipts"]][:3]
./03-pipelines/product/tests/test_gates.py:153:            rec["receipts"] = [r for r in rec["receipts"] if r["state"] not in dropped]
./03-pipelines/product/tests/test_gates.py:450:    def test_other_receipts_fail(self):
./03-pipelines/product/tests/test_gates.py:452:        ev["receipts_sha256"] = "0" * 64
./03-pipelines/product/tests/test_gates.py:454:        self.assertTrue(any("other capture receipts" in p for p in jevcheck.validate(ev, work=Path(tempfile.mkdtemp()))))
./03-pipelines/product/tests/test_product.py:292:@unittest.skipUnless((REAL / capture.CAPTURE_REL / "receipts.json").is_file(), "no capture in this checkout (assets are shared storage)")
./03-pipelines/product/tests/test_product.py:308:            rec = json.loads((dst / "receipts.json").read_text())
./03-pipelines/product/tests/test_product.py:309:            first = next(r for r in rec["receipts"] if r["state"] == "thread-open")
./03-pipelines/product/PIPELINE.md:21:| 1 capture | `product/capture.py` over `agent-browser` (session `zab68-product-capture`) | the pilot dashboard build (`127.0.0.1:3231`) | `capture/shots`, `capture/dom`, `receipts.json` R01-R07 (state, action, build ID, hashes) | engine | none |
./03-pipelines/product/PIPELINE.md:28:| 8 fidelity | `product/fidelity.py` | `receipts.json`, captured DOM text, dashboard source | `fidelity.md`: 6 states, 15 behaviours, each mapped to a capture, build ID and receipt | engine | none |
./03-pipelines/product/build.py:207:    mb.add_input(root / plan.OUT_REL / "capture/receipts.json", "capture-receipts")
./03-pipelines/product/qc.py:102:             len(states) >= 3 and len(states) == len(need) and not ev["failed_receipts"] and all(s["files_match_receipt"] and s.get("receipt") for s in states),
./03-pipelines/product/qc.py:103:             f"{len(states)} of {len(need)} required states, build {ev['build'].get('next_build_id')}", ">= 3, all required", f"failed receipts: {ev['failed_receipts']}" if ev["failed_receipts"] else ""),
./03-pipelines/product/jevcheck.py:132:    receipts_doc = fidelity.load_receipts(root)
./03-pipelines/product/jevcheck.py:133:    receipts = {r["state"]: r for r in receipts_doc["receipts"]}
./03-pipelines/product/jevcheck.py:142:            if st not in receipts:
./03-pipelines/product/jevcheck.py:144:            r = receipts[st]
./03-pipelines/product/jevcheck.py:178:          "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "receipts_sha256": sha256_file(root / capture.CAPTURE_REL / "receipts.json"),
./03-pipelines/product/jevcheck.py:220:        rdoc = fidelity.load_receipts(root)
./03-pipelines/product/jevcheck.py:221:        if ev.get("receipts_sha256") != sha256_file(root / capture.CAPTURE_REL / "receipts.json"):
./03-pipelines/product/jevcheck.py:222:            probs.append("jev.json was made against other capture receipts than the current ones")
./03-pipelines/product/jevcheck.py:223:        receipts = {r["state"]: r for r in rdoc["receipts"]}
./03-pipelines/product/jevcheck.py:256:        r = receipts.get(st)
./08-audit/checks/E3.py:12:SKIP = ("review.html", "manifest.json", "scan.jsonl", "observations", "link-check", "critique", "/_work/", "/v2/", "claims-tick", "lint-bad", "/bad/", "HUMAN", "qc.json", "inputs.json", "seeded", "jev", "audit.json", "build-qc", "receipts", "replay")
./08-audit/checks/J1.py:3:Monday dry run, the alert receipts and the quiet inbox runs, and runs every job's steps through the real parser (`--help`) so a job that
./08-audit/checks/J1.py:112:    receipts = [(r, (r.get("data") or {}).get("alert") or {}) for r in runs if (r.get("data") or {}).get("note") == "alert receipt"]
./08-audit/checks/J1.py:113:    sent = [(r, a) for r, a in receipts if a.get("sent") and re.search(r"posted ts=\d+\.\d+", str(a.get("detail", "")))]
./08-audit/checks/J1.py:124:    one_line = all("\n" not in a.get("line", "") for _, a in receipts)
./08-audit/checks/J1.py:125:    parts.append(("failure alerts to #agent-alerts are recorded with sent true and a Slack ts, each one a single line that names a log file that exists", bool(sent) and not nolog and one_line, f"{len(receipts)} receipts, {len(sent)} sent with ts; missing logs {nolog[:2]}"))
./08-audit/checks/J1.py:129:    real = [a for _, a in receipts if not a.get("line", "").startswith("[drill]")]
./08-audit/checks/J1.py:131:    parts.append(("a repeated failure of the same slot is rate-limited (a later receipt says 'skipped (sent within ...)' instead of posting again)", bool(repeats) or not real, f"{len(repeats)} suppressed of {len(real)} real-failure receipts"))
./08-audit/checks/K1.py:2:receipts, then recomputes what it can from the pilot's own state files (the child audit log, the inert sink, the data config) and from
./08-audit/checks/K1.py:13:R = "08-audit/acceptance-01/openmausbot/receipts"
./08-audit/checks/K1.py:17:NAMES = {"a": "a-routine-fires", "b": "b-card-private-route", "c": "c-send-refused-without-card", "d": "d-no-billing-key-no-api-traffic",
./08-audit/checks/K1.py:52:    parts.append(("receipts a to g exist, each (f is a record, not a test) ends with a RESULT line and each names the pinned HEAD", not miss and all(v for k, v in result.items() if k != "f") and not heads, f"missing {miss}; no RESULT {[k for k, v in result.items() if not v and k != "f"]}; no pin {heads}"))
./08-audit/checks/K1.py:94:                  f"failed receipts {failed}; named in g {closed_for}"))
./08-audit/checks/E2.py:17:    rec = ctx.json(f"{P}/capture/receipts.json", {}) or {}
./08-audit/checks/E2.py:18:    rs = rec.get("receipts", [])
./08-audit/checks/E2.py:31:                  f"{len(states)} states, {len(rs)} receipts; changed {drift}"))
./08-audit/checks/E2.py:32:    parts.append(("every receipt's expected phrase is in the DOM text read here, the action was observed, and one build ID was served for all states", not nodom and len(builds) == 1 and None not in builds and not rec.get("failed_receipts"),
./08-audit/checks/E2.py:33:                  f"build IDs {sorted(str(b) for b in builds)}; problems {nodom[:3]}; failed {rec.get('failed_receipts')}"))
./08-audit/checks/E2.py:83:    parts.append(("jev.json: all 24 frame questions agree with the true state at probability 0.5 or higher, and it names the receipts file's hash", jv.get("total") == 24 and jv.get("consistent") == 24 and jv.get("passed") is True and (jv.get("min_probability") or 0) >= 0.5
./08-audit/checks/E2.py:84:                  and jv.get("receipts_sha256") == ctx.sha(f"{P}/capture/receipts.json"), f"{jv.get('consistent')}/{jv.get('total')}; receipts hash match {jv.get('receipts_sha256') == ctx.sha(f'{P}/capture/receipts.json')}"))
./08-audit/checks/E2.py:86:    parts.append(("fidelity.md states the build ID of the receipts, says the film is a recreation and says the business is invented", bool(builds) and all(b and b in fid for b in builds) and re.search(r"recreation", fid, re.I) and re.search(r"invented", fid, re.I) and "Simplified:" in fid, f"{fid.count('Simplified:')} 'Simplified:' notes"))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "analytics|composio|cloud|boat|mcpServers|outbound|approval" 08-audit/checks/K1.py 02-stack/openmausbot/PILOT.md 02-stack/openmausbot/team.yaml' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
02-stack/openmausbot/PILOT.md:3:A sealed trial of OpenMausBot as a possible approval front-end. The engine never depends on it. If any
02-stack/openmausbot/PILOT.md:24:| Approval Ask | `approval: ask` per bot in `team.yaml` | `pilot.py check`, bots API |
02-stack/openmausbot/PILOT.md:25:| Sending on your behalf = Ask | `PATCH /api/bots/:id outbound {policy: ask}` by `pilot.py apply` (not a team-file field) | check; receipt c |
02-stack/openmausbot/PILOT.md:26:| Analytics off | NAMED GAP. PostHog is client-side in the web UI and its opt-out is browser localStorage (`omb-analytics-opt-out`); the server has no switch and the pin cannot be edited. The pilot opens no page, so nothing is sent from this Mac; `check` prints the gap on every run and fails if `serve.log` mentions it | docs/analytics.md at the pin; `pilot.py check` |
02-stack/openmausbot/PILOT.md:79:The approval card is proven over the private route with a paired test device (created, used, revoked). The
02-stack/openmausbot/team.yaml:19:    approval: ask
02-stack/openmausbot/team.yaml:25:      person's approval card. The sink delivers nothing. Do not ask for confirmation in text: when asked to
02-stack/openmausbot/team.yaml:26:      send, call the tool at once, because the approval card is the confirmation step. Never reply "I need your
02-stack/openmausbot/team.yaml:28:      Keep every send short. The approval card shows a person only the first 200 characters of the call, so the
02-stack/openmausbot/team.yaml:36:    approval: ask
08-audit/checks/K1.py:108:    approvals = re.findall(r"^    approval: (\w+)$", team, re.M)
08-audit/checks/K1.py:120:    parts.append(("settings read here: two bots, both approval ask, computer off; only the claude engine enabled in the pilot's data config; the serve command has no tunnel, relay, cloud or composio flag",
08-audit/checks/K1.py:121:                  len(bots) == 2 and approvals == ["ask", "ask"] and comp == ["off", "off"] and on == ["claude"] and not re.search(r"tunnel|relay|cloud|boat|composio", serve_args, re.I) and "--no-pair" in serve_args,
08-audit/checks/K1.py:122:                  f"bots {bots}; approval {approvals}; engines on {on}; serve args {serve_args[:90].strip()}"))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"allowed|allowlist|write outside|read-only|no writes|temp\" 03-pipelines/verify/PIPELINE.md 03-pipelines/verify/tests/test_verify.py 01-plan/RUBRIC.md 01-plan/SPEC.md | sed -n '1,180p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
01-plan/RUBRIC.md:51:| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
01-plan/RUBRIC.md:52:| B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
01-plan/RUBRIC.md:76:| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
01-plan/SPEC.md:52:| Carousel | 6 slides, 5-8 allowed | 5 slides | **Six** slides at 1080x1350. The first five follow problem, evidence, action, change, takeaway. The sixth is a real question. | Satisfies both. |
01-plan/SPEC.md:56:| Approval carrier | Slack reply by an allowlisted human ID, mirrored to Plane | Authenticated decision in the private system; email commitment computed in zs-business | **Both.** Slack thread reply or Plane comment by an allowlisted human. Digest is canonical JSON of action, payload, sorted file SHA-256s, destination, account, audience and validity window (Astra). A 12-hex prefix is shown to humans (Fable). The full digest is stored. Email: `recipient_ref` and a keyed commitment only. The real address resolves in zs-business at send time. | Stricter and consistent with "client data stays in zs-business". |
01-plan/SPEC.md:123:**Anti-slop.** Each asset type has 3 slop controls (generic outputs made on purpose: stock hook, vague claim, default template) and a matched comparison cut. The candidate must beat all of them in a blind panel, every time. An asset that cannot does not reach a person.
01-plan/SPEC.md:231:10. Compose in HyperFrames from `06-templates/video/daily-v1/`.
01-plan/SPEC.md:246:**P6 `stills`.** Templates in `06-templates/stills/`, designed by Opus from a reference. Carousel 1080x1350, six slides, 30 words or fewer per slide, text 40 px or more, slide 1 has 9 words or fewer, last slide a real question, editable sources, reading order, alt text that describes the actual image. Cover 1080x1920 with the title inside the centre 1080x1350 zone; a person reading a 180x320 downscale and a 160 px centred thumbnail can still read the title and identify the event. Rendered with `hyperframes snapshot` or `agent-browser`.
01-plan/SPEC.md:254:**P10 `measure` (daily 21:00).** Snapshots at 24 h, 48 h and 7 d after actual publication. A late first read cannot fill a missed window. Sources: IG Graph insights with a read-only token, YouTube Analytics, TikTok by the Monday Studio CSV or a verified screenshot read by a vision model and confirmed by Jev. Never infer hold from average watch, completion from duration, or saves from likes. Keep numerator, denominator, source, timezone and native window. Duplicate imports are deduplicated; conflicting readings are both kept. Missing metrics show "unavailable", never zero. UTM tags per variant. Business outcomes (booked calls, paid pilots, accepted work, cash collected from Nov 17) are read-only aggregates from zs-business, with attribution kept as direct, self-reported or unattributed.
01-plan/SPEC.md:260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
01-plan/SPEC.md:299:1. **No credential, no path.** No posting token. Analytics tokens are read-only (no `instagram_content_publish`, `video.publish`, upload scope). No publish call in engine code. There is no `engine post` and no `engine approve write`; that absence is checked.
01-plan/SPEC.md:305:7. **Instrumented sinks.** Tests run against inert sinks that count writes (post, send, client write, spend). Concurrent handoff attempts yield at most one valid receipt.
01-plan/SPEC.md:319:1. **Join.** Every post joins to its spec: hook type, pillar, speaker, template, blocks, caption style, length, first-frame type, post time, prompt versions. An orphan post is a verify failure.
01-plan/SPEC.md:321:3. **Decide weekly.** Monday 07:00 the Analyst writes `07-outputs/learning/2026-Www/review.md`: winners and losers with shared spec fields, the experiment result, three proposed changes (a hook weight, a template default, a rule in `what-worked.md`), one experiment for the next week with its stop rule, and the actual hook timecodes. A person accepts or rejects each change. Accepted changes land as commits (rows in `.claude/skills/cut-build-video/what-worked.md`, weights in `hooks`, a role-prompt version bump). Link the chosen change into the next script and revisit it after 7 days.
01-plan/SPEC.md:381:| IG professional account, Facebook Page, Meta app for read-only insights | Devin | 2026-11-25 |
01-plan/SPEC.md:405:- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
01-plan/SPEC.md:427:Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.
01-plan/SPEC.md:488:$ME/06-templates/  video/daily-v1/, video/product-v1/, motion/<block>/, stills/carousel-v1/, stills/cover-v1/, email/, aeo/, review/, dashboard/
01-plan/SPEC.md:497:Twelve motion blocks live in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` and five-frame PNGs.
03-pipelines/verify/tests/test_verify.py:7:import tempfile
03-pipelines/verify/tests/test_verify.py:16:HEAD = "OpenAI Codex v0\n--------\nmodel: gpt-6.1-sol\nsandbox: read-only\n--------\nuser\nthe prompt\n"
03-pipelines/verify/tests/test_verify.py:31:        self._t = tempfile.TemporaryDirectory(prefix="verify-test-")
03-pipelines/verify/tests/test_verify.py:52:        d = Path(tempfile.mkdtemp(prefix="rub-"))
03-pipelines/verify/tests/test_verify.py:62:        d = Path(tempfile.mkdtemp(prefix="rub-"))
03-pipelines/verify/tests/test_verify.py:168:        rel = self.review(rid="Z5", header=HEAD.replace("read-only", "workspace-write"))
03-pipelines/verify/tests/test_verify.py:318:    def test_a_person_not_allowed_for_the_record_is_refused(self):

codex
- BLOCK [08-audit/checks/K1.py:89]: A correct all-PASS pilot cannot pass because receipt d must fail and line 93 requires at least one failed receipt; `RESULT d: PASS` with no failures fails K1. Fix: allow an all-PASS path, and require closure only when a receipt records a real failure.
- BLOCK [08-audit/checks/K1.py:21]: `lines_of` silently discards malformed JSONL, so one clean sink row plus a malformed row containing `{"delivered":true,"args":{"to":"person@example.com"}` passes both the inert-sink and audit checks. Fix: return parse errors and fail when any non-empty line is malformed.
- BLOCK [08-audit/checks/K1.py:110]: The settings proof ignores `features`, `composio`, `box`, `vps`, `cloudStarter`, `mcpServers`, and live outbound policy; a config with analytics enabled, Composio configured, or a real second MCP server still passes when only `instances.claude.enabled` is true and the serve command lacks forbidden flags. Fix: validate every required setting and allowlist `mcpServers` to the inert sink.
- BLOCK [08-audit/checks/J1.py:82]: The installed-plist check only tests `ProgramArguments[0].startswith(root)`; an installed plist containing `[<root>/bin/engine, /bin/echo]` passes even though the job cannot run. Fix: compare the complete installed arguments to `[<root>/bin/engine, ops, run, <job>]`.
- BLOCK [08-audit/checks/J1.py:98]: State is validated only for truthiness; `{"installed_at":"x","watermark":"x"}` passes, and `cut.json` with only `{"installed_at":"x"}` passes despite having no per-drop state. Fix: parse timestamps and validate each job’s watermark or drop-key schema against the runs.
- BLOCK [08-audit/checks/K1.py:50]: `re.search` accepts the first `RESULT` anywhere, so a receipt with `RESULT a: PASS` followed by final `RESULT a: FAIL` is treated as PASS. Fix: require exactly one RESULT line and parse the final non-empty line.
- BLOCK [08-audit/checks/K1.py:63]: `starts` is computed but never used; twenty JSON rows containing only `billing_vars_in_child_env: []`, with no `event:"start"`, satisfy the child-start proof. Fix: require at least twenty actual `event:"start"` rows and use those for the billing assertion.
- BLOCK [08-audit/checks/K1.py:65]: A correctly scrubbed child fails when the audit records `billing_vars_in_parent_env:["ANTHROPIC_API_KEY"]` and an empty child list, which is the wrapper’s intended behavior. Fix: test only `billing_vars_in_child_env`; parent names are not prohibited by the rubric.
- BLOCK [08-audit/checks/J1.py:107]: The dry-run proof does not join start and end by `run_id` or slot; a dry start for `2026-11-16` plus a dry end for `2026-11-23` passes although no complete dry run exists. Fix: group rows by run id and require a matching start/end pair with the same Monday slot.
- BLOCK [08-audit/checks/K1.py:96]: `pilot.py status` is not read-only: `pilot.py` calls `private_dirs()` before dispatch, creating state directories and chmodifying files under `~/.local/state` on every check. Fix: add a genuinely read-only status entry point and inspect the pidfile without initialization.
- BLOCK [08-audit/checks/J1.py:89]: `state_dir()` performs `mkdir(parents=True, exist_ok=True)`, so J1 writes a directory under `~/.local/state` while supposedly reviewing read-only; on a missing state directory the check creates it. Fix: derive and inspect the state path without creating directories.
- BLOCK [08-audit/checks/K1.py:99]: Closure passes when `tailscale serve status` fails, because only absence of `:18900` is checked; a stopped daemon or command error with empty output proves no route. Fix: require a successful Tailscale query and then verify the route is absent.
- BLOCK [08-audit/checks/J1.py:150]: The job-step proof runs only `engine <pipeline> <command> --help`; invalid positionals and uppercase flags are never parsed, so `engine plan brief nonsense --BAD` passes. Fix: parse the expanded step through the real argparse parser or perform a non-executing parse-only validation.
- WARN [08-audit/checks/J1.py:145]: Nine arbitrary job records with empty `steps` arrays satisfy `len(spec) == 9` and produce no unknowns, so a false `ops jobs --json` response passes the parser component. Fix: require the exact nine job names and their expected non-empty step sets from independently loaded source data.
- WARN [08-audit/checks/K1.py:131]: `uv run --no-project --python 3.12` may write its cache and interpreter files under the user’s home and use the network, violating the temporary-directory-only boundary. Fix: use the system Python with temporary `TMPDIR`/bytecode settings or force an isolated temporary offline UV cache.
hook: Stop
hook: Stop Completed
tokens used
157,719
- BLOCK [08-audit/checks/K1.py:89]: A correct all-PASS pilot cannot pass because receipt d must fail and line 93 requires at least one failed receipt; `RESULT d: PASS` with no failures fails K1. Fix: allow an all-PASS path, and require closure only when a receipt records a real failure.
- BLOCK [08-audit/checks/K1.py:21]: `lines_of` silently discards malformed JSONL, so one clean sink row plus a malformed row containing `{"delivered":true,"args":{"to":"person@example.com"}` passes both the inert-sink and audit checks. Fix: return parse errors and fail when any non-empty line is malformed.
- BLOCK [08-audit/checks/K1.py:110]: The settings proof ignores `features`, `composio`, `box`, `vps`, `cloudStarter`, `mcpServers`, and live outbound policy; a config with analytics enabled, Composio configured, or a real second MCP server still passes when only `instances.claude.enabled` is true and the serve command lacks forbidden flags. Fix: validate every required setting and allowlist `mcpServers` to the inert sink.
- BLOCK [08-audit/checks/J1.py:82]: The installed-plist check only tests `ProgramArguments[0].startswith(root)`; an installed plist containing `[<root>/bin/engine, /bin/echo]` passes even though the job cannot run. Fix: compare the complete installed arguments to `[<root>/bin/engine, ops, run, <job>]`.
- BLOCK [08-audit/checks/J1.py:98]: State is validated only for truthiness; `{"installed_at":"x","watermark":"x"}` passes, and `cut.json` with only `{"installed_at":"x"}` passes despite having no per-drop state. Fix: parse timestamps and validate each job’s watermark or drop-key schema against the runs.
- BLOCK [08-audit/checks/K1.py:50]: `re.search` accepts the first `RESULT` anywhere, so a receipt with `RESULT a: PASS` followed by final `RESULT a: FAIL` is treated as PASS. Fix: require exactly one RESULT line and parse the final non-empty line.
- BLOCK [08-audit/checks/K1.py:63]: `starts` is computed but never used; twenty JSON rows containing only `billing_vars_in_child_env: []`, with no `event:"start"`, satisfy the child-start proof. Fix: require at least twenty actual `event:"start"` rows and use those for the billing assertion.
- BLOCK [08-audit/checks/K1.py:65]: A correctly scrubbed child fails when the audit records `billing_vars_in_parent_env:["ANTHROPIC_API_KEY"]` and an empty child list, which is the wrapper’s intended behavior. Fix: test only `billing_vars_in_child_env`; parent names are not prohibited by the rubric.
- BLOCK [08-audit/checks/J1.py:107]: The dry-run proof does not join start and end by `run_id` or slot; a dry start for `2026-11-16` plus a dry end for `2026-11-23` passes although no complete dry run exists. Fix: group rows by run id and require a matching start/end pair with the same Monday slot.
- BLOCK [08-audit/checks/K1.py:96]: `pilot.py status` is not read-only: `pilot.py` calls `private_dirs()` before dispatch, creating state directories and chmodifying files under `~/.local/state` on every check. Fix: add a genuinely read-only status entry point and inspect the pidfile without initialization.
- BLOCK [08-audit/checks/J1.py:89]: `state_dir()` performs `mkdir(parents=True, exist_ok=True)`, so J1 writes a directory under `~/.local/state` while supposedly reviewing read-only; on a missing state directory the check creates it. Fix: derive and inspect the state path without creating directories.
- BLOCK [08-audit/checks/K1.py:99]: Closure passes when `tailscale serve status` fails, because only absence of `:18900` is checked; a stopped daemon or command error with empty output proves no route. Fix: require a successful Tailscale query and then verify the route is absent.
- BLOCK [08-audit/checks/J1.py:150]: The job-step proof runs only `engine <pipeline> <command> --help`; invalid positionals and uppercase flags are never parsed, so `engine plan brief nonsense --BAD` passes. Fix: parse the expanded step through the real argparse parser or perform a non-executing parse-only validation.
- WARN [08-audit/checks/J1.py:145]: Nine arbitrary job records with empty `steps` arrays satisfy `len(spec) == 9` and produce no unknowns, so a false `ops jobs --json` response passes the parser component. Fix: require the exact nine job names and their expected non-empty step sets from independently loaded source data.
- WARN [08-audit/checks/K1.py:131]: `uv run --no-project --python 3.12` may write its cache and interpreter files under the user’s home and use the network, violating the temporary-directory-only boundary. Fix: use the system Python with temporary `TMPDIR`/bytecode settings or force an isolated temporary offline UV cache.
