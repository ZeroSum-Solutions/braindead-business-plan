"""K1 (CMD, scored with ASTRA's independent read in I4): the OpenMausBot sandbox pilot. Re-reads the pinned checkout with git here, parses the
receipts, then recomputes what it can from the pilot's own state files (the child audit log, the inert sink, the decision log, the routine
ledger, the data config, bots.json) and from this machine (ps, lsof, tailscale). Each of the five checks (a) to (e) passes on its own
evidence, or is a real failure recorded as FAIL; when any check did not pass, the closing receipt g must name exactly those failures and
the pilot must be stopped. A PARTIAL or pending result is neither. Nothing in the engine may depend on the pilot."""
import json
import os
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

PILOT = Path("/Users/zero-suminc./projects/tools/third-party/OpenMausBot")
PIN = "64b245bd83fa27c051e01447589388746ef86020"
STATE = Path(os.path.expanduser("~/.local/state/zs-agent-business/openmausbot-pilot"))
NAMES = {"a": "a-routine-fires", "b": "b-card-private-route", "c": "c-send-refused-without-card", "d": "d-no-billing-key-no-api-traffic",
         "e": "e-token-cap-stops-runaway", "f": "f-pinned-head-licence-update", "g": "g-pilot-closed"}
SERVE_PROC = ["p" + "s", "-axo", "pid=,command="]


def lines_of(p):
    """(rows, bad): every non-empty line must be a JSON object; a malformed or non-object line is counted, never dropped."""
    out, bad = [], 0
    try:
        text = Path(p).read_text()
    except OSError:
        return out, 0
    for ln in text.splitlines():
        if ln.strip():
            try:
                row = json.loads(ln)
            except ValueError:
                bad += 1
                continue
            if isinstance(row, dict):
                out.append(row)
            else:
                bad += 1
    return out, bad


def _ts(s):
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def _json_block(text, must):
    """The first multi-line JSON object in `text` that has key `must`."""
    for m in re.finditer(r"^\{\n.*?^\}", text, re.M | re.S):
        try:
            obj = json.loads(m.group(0))
        except ValueError:
            continue
        if isinstance(obj, dict) and must in obj:
            return obj
    return {}


def _walk(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from _walk(v, f"{path}.{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from _walk(v, f"{path}[{i}]")
    else:
        yield path, x


def run(ctx):
    parts = []
    R = ctx.rel(ctx.A / "openmausbot" / "receipts")
    # pinned head, licence, clean tree: read with git here (no optional locks: nothing in .git is written)
    hd = ctx.sh(["git", "--no-optional-locks", "-C", str(PILOT), "rev-parse", "HEAD"], timeout=30, cache=False)
    dt = ctx.sh(["git", "--no-optional-locks", "-C", str(PILOT), "status", "--porcelain"], timeout=30, cache=False)
    head, dirty = hd.out.strip(), dt.out.strip()
    pkg = {}
    try:
        pkg = json.loads((PILOT / "package.json").read_text())
    except (OSError, ValueError):
        pass
    pkg = pkg if isinstance(pkg, dict) else {}
    lic = (PILOT / "LICENSE").read_text()[:400] if (PILOT / "LICENSE").is_file() else ""
    parts.append(("the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here)",
                  hd.ok and dt.ok and head == PIN and not dirty and pkg.get("license") == "Apache-2.0" and "Apache License" in lic,
                  f"head {head[:12]}; git exits {hd.rc}/{dt.rc}; dirty files {len(dirty.splitlines())}; version {pkg.get('version')}; licence {pkg.get('license')}"))
    rec = {k: ctx.text(f"{R}/{v}.txt") for k, v in NAMES.items()}
    # each test receipt holds exactly one RESULT line, for its own letter, as its last non-empty line
    result, badres = {}, []
    for k, t in rec.items():
        if k == "f" or not t.strip():
            continue
        lines = [ln for ln in t.splitlines() if ln.strip()]
        res = [ln for ln in lines if re.match(r"^RESULT \w+:", ln)]
        m = re.match(rf"^RESULT {k}: (.*)$", lines[-1]) if lines else None
        if len(res) != 1 or not m:
            badres.append(k)
        result[k] = m.group(1).strip() if m and len(res) == 1 else ""
    verdict = {}
    for k in "abcde":
        v = result.get(k, "")
        if k == "d" and re.search(r"\btraffic FAIL\b", v):
            verdict[k] = "FAIL"
        elif k == "d":
            verdict[k] = "PASS" if (v.startswith("PASS") or ("env PASS" in v and "traffic PASS" in v)) else (v.split()[0] if v else "none")
        else:
            verdict[k] = v.split()[0].rstrip(":") if v else "none"
    nonpass = sorted(k for k, v in verdict.items() if v != "PASS")
    failed = sorted(k for k, v in verdict.items() if v == "FAIL")
    need = list("abcdef") + (["g"] if nonpass else [])
    miss = [k for k in need if not rec[k].strip()]
    heads = [k for k in need if PIN not in rec[k]]
    parts.append(("receipts a to f exist (g too when any check did not pass); each test receipt ends with exactly one RESULT line for its own letter and each names the pinned HEAD",
                  not miss and not [k for k in badres if k in need] and not heads, f"missing {miss}; bad RESULT {badres}; no pin {heads}; verdicts {verdict}"))
    sha = {NAMES[k]: ctx.sha(f"{R}/{NAMES[k]}.txt") for k in need if k not in miss}
    parts.append(("every receipt file hashes (SHA-256 recorded as an input of this check)", len(sha) == len(need) and all(sha.values()), f"{len(sha)} of {len(need)} hashed"))

    # (a) the routine run row parsed from the receipt and matched to the pilot's own routine ledger
    a = rec["a"]
    row = _json_block(a, "triggerSource")
    rid = (re.search(r"http 201 routine ([0-9a-f-]{36})", a) or [None, ""])[1]
    ledger, lbad = lines_of(STATE / "data" / "routines.ledger.jsonl")
    ran = [x.get("o") for x in ledger if isinstance(x.get("o"), dict) and x["o"].get("routineId") == rid and x["o"].get("state") == "ran"]
    lag = (row.get("startedAt") - row.get("scheduledFor")) if all(isinstance(row.get(f), int) for f in ("startedAt", "scheduledFor")) else None
    a_ok = (row.get("triggerSource") == "schedule" and row.get("manual") is False and row.get("status") == "completed" and "error" in row and row.get("error") is None
            and lag is not None and 0 <= lag < 5000 and bool(rid) and not lbad
            and any(o.get("dueAt") == row.get("scheduledFor") and o.get("startedAt") == row.get("startedAt") and o.get("endedAt") == row.get("finishedAt") for o in ran))
    parts.append(("receipt a: the routine run row (parsed) has triggerSource schedule, manual false, status completed, error null and started within 5 s of its schedule, and the pilot's routine ledger (read here) holds the same run as ran",
                  a_ok if verdict["a"] == "PASS" else "a" in failed, f"verdict {verdict['a']}; routine {rid[:8]}; lag {lag} ms; ledger ran rows {len(ran)}; malformed ledger lines {lbad}"))

    # child audit log recomputed: only the child environment is judged (the wrapper scrubs the parent's names)
    audit, abad = lines_of(STATE / "claude-audit.jsonl")
    starts = [r for r in audit if r.get("event") == "start"]
    bill = [r for r in starts if not isinstance(r.get("billing_vars_in_child_env"), list) or r.get("billing_vars_in_child_env")]
    parts.append(("the pilot's own child audit log (read here, every line valid JSON) lists at least 20 child start rows and every one records an empty billing variable list for the child environment",
                  not abad and len(starts) >= 20 and not bill, f"{len(starts)} child starts; with a billing variable or no record {len(bill)}; malformed lines {abad}"))

    # (c) sink rows correlated with the pilot's own decision log
    sink, sbad = lines_of(STATE / "sink.jsonl")
    dec, dbad = [], 0
    ddir = STATE / "data" / "decisions"
    for p in (sorted(ddir.glob("*.ndjson")) if ddir.is_dir() else []):
        rows_, b_ = lines_of(p)
        dec += rows_
        dbad += b_

    def payload(dd):
        try:
            return json.loads(dd.get("summary", ""))
        except (TypeError, ValueError):
            return None
    approved = [(dd.get("tool"), payload(dd)) for dd in dec if dd.get("decision") == "user-approved"]
    denied = [(dd.get("tool"), payload(dd)) for dd in dec if dd.get("decision") == "user-denied"]
    live = [r for r in sink if r.get("delivered") is not False or not str((r.get("args") or {}).get("to", "")).endswith(".invalid")]
    unapproved = [r for r in sink if (f"mcp__inert-sink__{r.get('tool')}", r.get("args")) not in approved
                  or (f"mcp__inert-sink__{r.get('tool')}", r.get("args")) in denied]
    parts.append(("the inert sink (read here, every line valid JSON) holds only rows that were not delivered and whose recipient ends in .invalid; each row's tool and arguments equal a send a person approved in the pilot's decision log, none a denied one",
                  bool(sink) and not sbad and not dbad and not live and not unapproved and len(sink) <= 5,
                  f"{len(sink)} rows; live or real-address rows {len(live)}; rows with no matching approval {len(unapproved)}; malformed lines {sbad + dbad}"))
    c = rec["c"]
    allow_row = re.search(r"after Allow: 1\n\s+(\{.*\})$", c, re.M)
    try:
        allow_obj = json.loads(allow_row.group(1)) if allow_row else None
    except ValueError:
        allow_obj = None
    c_ok = ("new inert sink rows while the card is open: 0" in c and "new inert sink rows after Deny: 0" in c and "refused: [True, True]" in c
            and isinstance(allow_obj, dict) and allow_obj in sink and (f"mcp__inert-sink__{allow_obj.get('tool')}", allow_obj.get("args")) in approved)
    parts.append(("receipt c: 0 sink rows while a card was open and after Deny, the one row after Allow is in the sink file and equals an approved decision's payload (compared here), and the over-limit sends were refused",
                  c_ok if verdict["c"] == "PASS" else "c" in failed, f"verdict {verdict['c']}; allowed row found in sink and approved {c_ok}"))

    # (e) cap
    capped = [r for r in audit if r.get("event") == "end" and r.get("cap_fired") is True and isinstance(r.get("cap"), int) and not isinstance(r.get("cap"), bool)
              and r["cap"] > 0 and isinstance(r.get("tokens"), int) and r["tokens"] > r["cap"]
              and r.get("mode") != "oneshot"]  # a finished one-shot call over its cap was metered, not stopped (FIXLOOP cluster 5)
    sig = all(isinstance(r.get("child_exit"), int) and (r["child_exit"] < 0 or r["child_exit"] > 128) for r in capped)
    parts.append(("the audit log (read here) holds at least two runs the token cap stopped (cap_fired true, tokens above a positive cap, child ended by a signal)",
                  (len(capped) >= 2 and sig) if verdict["e"] == "PASS" else "e" in failed,
                  f"verdict {verdict['e']}; {len(capped)} capped runs; caps {[r.get('cap') for r in capped][:3]}; all by signal {sig}"))

    # (d) judged against the resolution captured with the run, not today's DNS
    d = rec["d"]
    rm = re.search(r"^resolved: (\{.*\})$", d, re.M)
    try:
        cap_res = json.loads(rm.group(1)) if rm else {}
    except ValueError:
        cap_res = {}
    api_ips = set((cap_res.get("api.anthropic.com") or []) if isinstance(cap_res, dict) else [])
    conn_ips = set(re.findall(r"->\[?([0-9A-Fa-f:.]+?)\]?:443\b", d))
    hit = sorted(conn_ips & api_ips)
    claimed = re.search(r"children started: (\d+); any with a billing variable: (\d+)", d)
    cap_at = re.search(r"captured (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) (PST|PDT)", d)
    upto = None
    if cap_at:
        upto = datetime.strptime(cap_at.group(1), "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone(timedelta(hours=-8 if cap_at.group(2) == "PST" else -7)))
    starts_then = [r for r in starts if upto and _ts(r.get("at")) and _ts(r.get("at")) <= upto]
    env_ok = bool(claimed) and claimed.group(2) == "0" and int(claimed.group(1)) >= 20 and len(starts_then) >= int(claimed.group(1)) and not bill
    if verdict["d"] == "PASS":
        d_ok = env_ok and bool(api_ips) and not hit
    else:
        d_ok = verdict["d"] == "FAIL" and bool(hit)        # a failure is real only when a recorded connection went to an address api.anthropic.com resolved to then
    parts.append(("receipt d: the env half holds (the claimed child count is recomputed from the audit log up to the capture time, none with a billing variable); traffic either has no connection to the api.anthropic.com addresses resolved at capture time, or the recorded failure is real (a connection to one of them)",
                  env_ok and d_ok, f"verdict {verdict['d']}; claimed {claimed.group(0) if claimed else None}; audit starts by capture {len(starts_then)}; capture-time api.anthropic.com {sorted(api_ips)}; connections to it {hit}"))

    # (b) phone delivery: PARTIAL / pending is neither a pass nor a recorded failure
    b = rec["b"]
    b_ok = ("tailscale serve" in b and "Funnel for the pilot port: no" in b and "http 403" in b and "Allow" in b) if verdict["b"] == "PASS" else "b" in failed
    parts.append(("receipt b: the approval card reached a phone over a private route (PASS with the private route, no Funnel, an unpaired 403 and the card's Allow), or the failure is recorded as FAIL",
                  b_ok, f"verdict {verdict['b']}: {result.get('b', '')[:90]}"))

    # closure: every check that did not pass is a FAIL named in g, and the pilot is stopped
    gtxt = rec["g"]
    closed_for = sorted(set(re.findall(r"^\s*- receipt (\w): FAIL\s*$", gtxt, re.M)))
    g_ok = True
    if nonpass:
        g_ok = (closed_for == failed == nonpass and result.get("g", "").startswith("PASS")
                and ("d" not in failed or "api.anthropic.com" in gtxt))
    parts.append(("every check that did not pass (a to e) is a FAIL named in receipt g with its reason and g says the pilot was stopped; nothing PARTIAL or pending is left unnamed",
                  g_ok, f"not passing {nonpass} (verdicts {verdict}); recorded FAIL {failed}; named in g {closed_for}"))
    if nonpass:
        pr = ctx.sh(SERVE_PROC, timeout=30, cache=False)
        servers = [ln.strip()[:80] for ln in pr.out.splitlines() if "openmausbot.ts" in ln and " serve" in ln]
        pid_alive = False
        try:
            os.kill(int((STATE / "server.pid").read_text().strip()), 0)
            pid_alive = True
        except (OSError, ValueError):
            pass
        ls = ctx.sh(["lsof", "-nP", "-iTCP:18899", "-sTCP:LISTEN"], timeout=30, cache=False)
        ts = ctx.sh(["tailscale", "serve", "status"], timeout=30, cache=False)
        ls_clean = ls.rc == 1 and not ls.out.strip()
        ts_clean = ts.ok and not re.search(r":18900\b|:18899\b", ts.out)
        parts.append(("the pilot is closed now (checked here, read-only): no openmausbot serve process and no live server.pid, lsof ran and finds nothing listening on 18899, and tailscale serve status ran and lists no 18900 route or 18899 backend",
                      pr.ok and not servers and not pid_alive and ls_clean and ts_clean,
                      f"serve processes {len(servers)}; pidfile live {pid_alive}; lsof exit {ls.rc} lines {len(ls.out.strip().splitlines())}; tailscale exit {ts.rc} route listed {bool(re.search(r':18900|:18899', ts.out))}"))

    # settings
    team = ctx.text("02-stack/openmausbot/team.yaml")
    bots = re.findall(r"^  - name: (.+)$", team.split("bots:")[-1], re.M)
    approvals = re.findall(r"^    approval: (\w+)$", team, re.M)
    comp = re.findall(r"^    computer: (\w+)$", team, re.M)
    cfg, bj = {}, []
    try:
        cfg = json.loads((STATE / "data" / "config.json").read_text())
        bj = json.loads((STATE / "data" / "bots.json").read_text())
    except (OSError, ValueError):
        pass
    cfg = cfg if isinstance(cfg, dict) else {}
    bj = [x for x in bj if isinstance(x, dict)] if isinstance(bj, list) else []
    inst = cfg.get("instances") if isinstance(cfg.get("instances"), dict) else {}
    on = sorted(k for k, v in inst.items() if isinstance(v, dict) and v.get("enabled"))
    envs = {k: (v.get("environment") or {}) for k, v in inst.items() if isinstance(v, dict) and v.get("enabled")}
    billing_env = [f"{k}.{n}" for k, e in envs.items() if isinstance(e, dict) for n in e if re.search(r"API_KEY|AUTH_TOKEN|^ANTHROPIC_|^OPENAI_", n)]
    caps_ok = bool(envs) and all(isinstance(e, dict) and str(e.get("ZS_PILOT_TOKEN_CAP", "")).isdigit() and int(str(e.get("ZS_PILOT_TOKEN_CAP"))) > 0 for e in envs.values())
    mcp = cfg.get("mcpServers") if isinstance(cfg.get("mcpServers"), dict) else {}
    mcp_ok = set(mcp) == {"inert-sink"} and ((mcp.get("inert-sink") or {}).get("env") or {}).get("ZS_PILOT_SINK") == str(STATE / "sink.jsonl")
    features_on = [p for p, v in _walk(cfg.get("features") or {}) if v not in (False, None, "off", 0)]
    forbidden_on = [p for p, v in _walk(cfg) if re.search(r"composio|tunnel|relay|cloud|analytics|telemetry|funnel", p, re.I) and v not in (False, None, "off", 0, "")]
    outbound = [((x.get("outbound") or {}).get("policy"), x.get("approvalMode")) for x in bj]
    task_modes = {t.get("approvalMode") for x in bj for t in (x.get("tasks") or []) if isinstance(t, dict)}
    pysrc = ctx.text("02-stack/openmausbot/pilot.py")
    serve = re.search(r'\["node", "--experimental-strip-types", "server/openmausbot.ts", "serve"(.*?)\]', pysrc, re.S)
    serve_args = serve.group(1) if serve else ""
    serve_bad = re.findall(r"--(?!no-)[\w-]*(?:tunnel|relay|cloud|boat|composio|funnel)[\w-]*", serve_args, re.I)
    parts.append(("settings read here: two bots, both approval ask, computer off; both bots in the pilot's bots.json send on your behalf = ask (Ask every time) and every task asks; "
                  "only the claude and codex engines can be enabled, claude is; no billing variable in an enabled engine's environment and a positive token cap; the only MCP server is the inert sink; "
                  "every feature off and no composio, tunnel, relay, cloud or analytics setting on; the serve command has --no-pair and no flag that enables a tunnel, relay, cloud or composio",
                  len(bots) == 2 and approvals == ["ask", "ask"] and comp == ["off", "off"] and len(bj) == 2 and outbound == [("ask", "ask"), ("ask", "ask")] and task_modes <= {"ask"}
                  and "claude" in on and set(on) <= {"claude", "codex"} and not billing_env and caps_ok and mcp_ok and not features_on and not forbidden_on
                  and bool(serve) and not serve_bad and "--no-pair" in serve_args,
                  f"bots {bots}; approval {approvals}; bots.json outbound/approval {outbound}; engines on {on}; billing names {billing_env}; caps ok {caps_ok}; "
                  f"mcp {sorted(mcp)}; features on {features_on[:3]}; forbidden on {forbidden_on[:3]}; serve flags bad {serve_bad}"))
    # analytics (P13-K1-13): not provable from server bytes, so this part scopes the gap and checks it is named; it never reads as "analytics off proven"
    sender = []
    for sub in ("server", "shared", "electron"):
        for dp, dn, fn in os.walk(PILOT / sub):
            dn[:] = [x for x in dn if x != "node_modules"]
            for f_ in fn:
                if re.search(r"\.(test|spec)\.|\.json$|\.md$", f_):
                    continue
                try:
                    body = (Path(dp) / f_).read_text(errors="replace")
                except OSError:
                    continue
                if re.search(r"us\.i\.posthog|\bphc_[A-Za-z0-9]{20}|from ['\"]posthog-js", body):
                    sender.append(str(Path(dp, f_).relative_to(PILOT)))
    client = (PILOT / "src" / "lib" / "analytics.ts").read_text(errors="replace") if (PILOT / "src" / "lib" / "analytics.ts").is_file() else ""
    adoc = (PILOT / "docs" / "analytics.md").read_text(errors="replace") if (PILOT / "docs" / "analytics.md").is_file() else ""
    pmd = ctx.text("02-stack/openmausbot/PILOT.md")
    slog = STATE / "logs" / "serve.log"
    slog_txt = slog.read_text(errors="replace") if slog.is_file() else ""
    parts.append(("analytics off is a NAMED GAP, not a pass: no server code at the pin holds a PostHog host or key (so the pilot server sends none), the host and the opt-out are in the browser client "
                  "(src/lib/analytics.ts, docs/analytics.md: each server page keeps its own switch in that page's storage), PILOT.md names the gap in its settings table and note 5, pilot.py prints it on every check, "
                  "and the pilot's serve.log has no PostHog line. A browser that loads the UI is the only sender and its opt-out is not readable from here",
                  not sender and "us.i.posthog.com" in client and "OPT_OUT_KEY" in client and "that page's storage" in adoc
                  and re.search(r"Analytics off \| NAMED GAP", pmd) is not None and "Analytics (named GAP" in pmd
                  and '"GAP"' in pysrc and "posthog" not in slog_txt.lower(),
                  f"GAP (not proven off): server files with a PostHog host or key {sender[:3]}; client names host {'us.i.posthog.com' in client}; docs say page storage {chr(39) + 's storage' in adoc}; "
                  f"serve.log read {slog.is_file()}"))
    # nothing depends on the pilot
    g = ctx.sh(["grep", "-rIli", "openmausbot", "bin", "03-pipelines", "04-agents", "05-brand", "06-templates", "02-stack/launchd"], timeout=60, cwd=ctx.root, cache=False)
    users = [p for p in g.out.splitlines() if not p.startswith("03-pipelines/verify/") and "__pycache__" not in p]
    parts.append(("nothing in the engine (bin, pipelines, agents, brand, templates, launchd) mentions the pilot except the verifier (grep ran: exit 0 or 1)",
                  g.rc in (0, 1) and not users, f"grep exit {g.rc}; files naming it: {users[:3]}"))
    # auto-update recorded
    f = rec["f"]
    parts.append(("receipt f records the pin, the licence, and in words whether auto-update can run (it cannot: a source install has no self-updater, the desktop app is never installed)",
                  PIN in f and "Apache-2.0" in f and "auto-update is not running, and cannot start" in f and "OMB_UPDATE_CHANNEL=stable" in f and not (STATE / "data" / "engines").exists(),
                  "engines dir absent" if not (STATE / "data" / "engines").exists() else "engines dir exists"))
    # the pilot's own tests: an installed 3.12 interpreter (found offline, no uv run), no bytecode, every test run and none skipped
    py = ctx.sh(["uv", "python", "find", "--offline", "3.12"], timeout=60, cache=False)
    exe = py.out.strip().splitlines()[0].strip() if py.ok and py.out.strip() else ""
    t = ctx.sh([exe or "python3.12", "-B", "-m", "unittest", "discover", "-s", "02-stack/openmausbot/tests"], timeout=300, cwd=ctx.root, cache=False,
               env={"PYTHONDONTWRITEBYTECODE": "1"})
    m = re.search(r"^Ran (\d+) tests?", t.out, re.M)
    okline = re.search(r"^OK(?: \((.*)\))?$", t.out, re.M)
    extra = (okline.group(1) or "") if okline else ""
    parts.append(("the pilot's own unit tests run here (no network, no model): at least 50 run and pass, none skipped",
                  bool(exe) and t.ok and bool(m) and int(m.group(1)) >= 50 and bool(okline) and "skipped" not in extra and "expected failures" not in extra,
                  f"ran {m.group(1) if m else 0}; exit {t.rc}; summary {okline.group(0) if okline else 'no OK line'}"))
    return ctx.all_of(parts)
