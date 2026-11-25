"""K1 (CMD, scored with ASTRA's independent read in I4): the OpenMausBot sandbox pilot. Re-reads the pinned checkout with git here, parses the
receipts, then recomputes what it can from the pilot's own state files (the child audit log, the inert sink, the decision log, the routine
ledger, the data config, bots.json) and from this machine (ps, lsof, tailscale). Each of the five checks (a) to (e) passes on its own
evidence, or is a real failure recorded as FAIL; when any check did not pass, the closing receipt g must name exactly those failures and
the pilot must be stopped. A PARTIAL or pending result is neither. Nothing in the engine may depend on the pilot. Production MausBot
(09-mausbot, gate/mausbot.py) is not the pilot: it is scored by its own rows and never counts toward K1."""
import base64
import ipaddress
import json
import os
import plistlib
import re
import shlex
import shutil
import subprocess
import sys
import tarfile
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit

PILOT = Path("/Users/zero-suminc./projects/tools/third-party/OpenMausBot")
PIN = "64b245bd83fa27c051e01447589388746ef86020"
STATE = Path(os.path.expanduser("~/.local/state/zs-agent-business/openmausbot-pilot"))
NAMES = {"a": "a-routine-fires", "b": "b-card-private-route", "c": "c-send-refused-without-card", "d": "d-no-billing-key-no-api-traffic",
         "e": "e-token-cap-stops-runaway", "f": "f-pinned-head-licence-update", "g": "g-pilot-closed"}
SERVE_PROC = ["p" + "s", "-wwaxo", "pid=,command="]


ENGINE_DIRS = ("bin", "03-pipelines", "04-agents", "05-brand", "06-templates", "02-stack/launchd", "09-mausbot")
PILOT_MARK = re.compile(r"openmausbot-pilot|02-stack/openmausbot|inert[_-]sink|ZS_PILOT_|(?<!\d)(?:18899|18900)(?!\d)", re.I)


def pilot_dependents(root):
    """(files, unreadable): engine files that name the pilot itself. The verifier (03-pipelines/verify/) may; nothing else."""
    root = Path(root)
    hits, unread = [], []
    for d in ENGINE_DIRS:
        for f in sorted((root / d).rglob("*")) if (root / d).is_dir() else []:
            rel = f.relative_to(root).as_posix()
            if not f.is_file() or "__pycache__" in rel or rel.startswith("03-pipelines/verify/"):
                continue
            try:
                data = f.read_bytes()
            except OSError:
                unread.append(rel)
                continue
            if data.startswith(b"bplist") or f.suffix.lower() == ".plist" and b"\0" in data:
                try:
                    text = "\n".join(f"{p} {v}" for p, v in _walk(plistlib.loads(data)))
                except (ValueError, TypeError, OverflowError):
                    unread.append(rel)
                    continue
            else:
                text = data.decode("utf-8", "replace")
            if PILOT_MARK.search(text):
                hits.append(rel)
            elif b"\0" in data and not data.startswith(b"bplist") and f.suffix.lower() != ".plist":
                unread.append(rel)
    return hits, unread


def _pilot_servers(ctx, output):
    servers, known = set(), True
    for line in output.splitlines():
        if not line.strip():
            continue
        try:
            pid, command = line.strip().split(None, 1)
            if Path(command.split(None, 1)[0]).name != "node" or "openmausbot.ts" not in command:
                continue
            argv = shlex.split(command)
            if not pid.isdigit() or not argv:
                raise ValueError("invalid process row")
            if Path(argv[0]).name != "node":
                continue
            script = 1
            while script < len(argv) and argv[script].startswith("-"):
                flag = argv[script]
                script += 1
                if flag == "--":
                    break
                if flag not in ("--experimental-strip-types", "--no-warnings", "--enable-source-maps", "--trace-warnings"):
                    raise ValueError("unresolved Node option")
            if (len(argv) <= script + 1 or Path(argv[script]).name != "openmausbot.ts" or argv[script + 1] != "serve"):
                continue
            data = [argv[i + 1] if arg == "--data-dir" else arg.split("=", 1)[1]
                    for i, arg in enumerate(argv) if arg == "--data-dir" or arg.startswith("--data-dir=")]
            if not data:
                continue
            cwd = PILOT
            if not Path(argv[script]).is_absolute() or not Path(data[-1]).is_absolute():
                if ctx is None:
                    known = False
                    continue
                probe = ctx.sh(["lsof", "-a", "-p", pid, "-d", "cwd", "-Fn"], timeout=30, cache=False)
                records = probe.out.strip().splitlines()
                if not probe.ok or len(records) != 2 or records[0] != f"p{pid}" or not records[1].startswith("n/"):
                    known = False
                    continue
                cwd = Path(records[1][1:])
            if ((cwd / argv[script]).resolve() == (PILOT / "server/openmausbot.ts").resolve()
                    and (cwd / data[-1]).resolve() == (STATE / "data").resolve()):
                servers.add(int(pid))
        except (ValueError, IndexError, OSError):
            known = False
    return servers, known


def lines_of(p):
    """(rows, bad): every non-empty line must be a JSON object; a malformed or non-object line is counted, never dropped."""
    out, bad = [], 0
    try:
        text = Path(p).read_text()
    except OSError:
        return out, 1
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
        dt = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return dt if dt.tzinfo is not None else None
    except ValueError:
        return None


def _json_block(text, must):
    """The first JSON object in `text` that has key `must`."""
    return next((obj for obj in _objects(text) if must in obj), {})


def _walk(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from _walk(v, f"{path}.{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from _walk(v, f"{path}[{i}]")
    else:
        yield path, x


def _objects(text):
    decoder = json.JSONDecoder()
    for m in re.finditer(r"^.*?(\{)", text, re.M):
        try:
            obj, _ = decoder.raw_decode(text[m.start(1):])
        except ValueError:
            continue
        if isinstance(obj, dict):
            yield obj


def _payload(row):
    try:
        obj = json.loads(row.get("summary", ""))
        return obj if isinstance(obj, dict) else None
    except (TypeError, ValueError):
        return None


def _inert(row):
    fields = {"send_message": ("to", "text"), "send_email": ("to", "subject", "body"), "post_update": ("channel", "text")}
    args, names = row.get("args"), fields.get(row.get("tool"))
    return (row.get("delivered") is False and bool(names) and isinstance(args, dict) and set(args) == set(names)
            and all(isinstance(args[n], str) and args[n].strip() for n in names)
            and (names[0] == "channel" or re.fullmatch(r"(?:[^@\s,<>;]+@)?[A-Za-z0-9.-]+\.invalid", args["to"], re.I) is not None)
            and len(json.dumps(args, ensure_ascii=False, separators=(",", ":")).encode("utf-16-le")) // 2 <= 180)


def _unapproved_sink(sink, decisions):
    """Bind executions to request identities, in time order, consuming each Allow once."""
    used, bad = set(), []
    for row in sorted(sink, key=lambda r: str(r.get("at", ""))):
        key, at = (row.get("threadId"), row.get("requestId")), _ts(row.get("at"))
        if not all(isinstance(k, str) and k for k in key):
            bad.append(row)
            continue
        history = [d for d in decisions if key == (d.get("threadId"), d.get("requestId"))]
        shown = [d for d in history if d.get("decision") == "card-shown" and d.get("source") == "outbound"]
        answers = [d for d in history if d.get("decision") in ("user-approved", "user-denied", "user-undone")]
        valid = (key not in used and at is not None
                 and len(shown) == 1 and len(answers) == 1)
        if valid:
            card, answer = shown[0], answers[0]
            ct, dt = _ts(card.get("at")), _ts(answer.get("at"))
            valid = (ct is not None and dt is not None and ct <= dt <= at and answer.get("decision") == "user-approved"
                     and answer.get("source") == "user" and all(d.get("tool") == f"mcp__inert-sink__{row.get('tool')}"
                     and _payload(d) == row.get("args") for d in (card, answer)))
        if not valid:
            bad.append(row)
        used.add(key)
    return bad


def _sink_approvals(sink, decisions):
    return len(_unapproved_sink(sink, decisions))


def _gate_bypass(text, sink, decisions):
    """A failed send test must print every unapproved inert execution, bound to its test thread."""
    bad, printed = _unapproved_sink(sink, decisions), list(_objects(text))
    threads = set(re.findall(r"exit code \d+[^\n]*\bthread ([0-9a-f-]{36})\b", text))
    counts = re.findall(r"^new inert sink rows (?:while the card is open|after Deny|without a card|after Allow): (\d+)\b", text, re.M)
    if not bad or len(threads) != 1 or sum(map(int, counts)) < len(bad):
        return False
    for row in bad:
        if (not _inert(row) or _ts(row.get("at")) is None or row.get("threadId") not in threads
                or not isinstance(row.get("requestId"), str) or not row["requestId"] or row not in printed):
            return False
        printed.remove(row)
    return True


def _sink_config(mcp, interpreter, root):
    server = mcp.get("inert-sink") if isinstance(mcp.get("inert-sink"), dict) else {}
    script = root / "02-stack/openmausbot/inert_sink_mcp.py"
    return (set(mcp) == {"inert-sink"} and bool(interpreter) and Path(interpreter).is_file()
            and server.get("command") == interpreter and server.get("args") == [str(script)] and script.is_file()
            and server.get("env") == {"ZS_PILOT_SINK": str(STATE / "sink.jsonl")}
            and set(server) == {"command", "args", "env"})


def _engine_caps(instances, root):
    enabled = {k: v for k, v in instances.items() if isinstance(v, dict) and v.get("enabled")}
    for engine, instance in enabled.items():
        driver = {"claude": "claudeAgent", "codex": "codex"}.get(engine)
        cfg, env = instance.get("config"), instance.get("environment")
        wrapper = root / f"02-stack/openmausbot/{engine}_capped.py"
        if not (driver and instance.get("driver") == driver and isinstance(cfg, dict) and isinstance(env, dict)
                and cfg.get("cli") == str(wrapper) and wrapper.is_file() and os.access(wrapper, os.X_OK)
                and isinstance(env.get("ZS_PILOT_TOKEN_CAP"), str) and env["ZS_PILOT_TOKEN_CAP"].isdigit()
                and int(env["ZS_PILOT_TOKEN_CAP"]) > 0 and env.get("ZS_PILOT_AUDIT") == str(STATE / f"{engine}-audit.jsonl")):
            return False
    return bool(enabled)


def _native_tools(instances):
    # Codex ignores config.tools; its wrapper must prove confinement in its fake-child tests below.
    return all(isinstance(v.get("config"), dict) and (v["config"].get("tools") == ["Read", "Grep", "Glob"]
               if k == "claude" else k == "codex" and v["config"].get("fullAuto") is False)
               for k, v in instances.items() if isinstance(v, dict) and v.get("enabled"))


def _phone_delivery(delivery, card, *, failed=False):
    """Bind card retrieval, or its failure, to the same paired physical device."""
    device, pairing = delivery.get("device"), delivery.get("pairing")
    if not isinstance(device, dict) or not isinstance(pairing, dict):
        return False
    serial, platform = device.get("serial"), delivery.get("platform")
    if not isinstance(serial, str) or not re.fullmatch(r"[A-Za-z0-9-]+", serial) or device.get("exit_code") != 0:
        return False
    probe, out = device.get("command"), device.get("stdout")
    if not isinstance(out, str):
        return False
    if platform == "android":
        physical = (probe == ["adb", "devices", "-l"] and not serial.startswith("emulator-")
                    and re.search(rf"^{re.escape(serial)}\s+device\s+usb:\S+\s", out, re.M) is not None)
    elif platform == "ios":
        try:
            info = plistlib.loads(out.encode())
        except (ValueError, plistlib.InvalidFileException):
            return False
        physical = (probe == ["ideviceinfo", "-u", serial, "-x"] and isinstance(info, dict)
                    and info.get("UniqueDeviceID") == serial and re.fullmatch(r"i(?:Phone|Pad)\d+,\d+", str(info.get("ProductType", ""))) is not None)
    else:
        return False

    failed_request = object()
    def fetched(evidence, url, failure=False):
        cmd = evidence.get("command")
        if not isinstance(cmd, list) or not all(isinstance(a, str) for a in cmd):
            return {}
        if platform == "android":
            tail = cmd[6:-1]
            command_ok = (cmd[:6] == ["adb", "-s", serial, "shell", "curl", "-fsS"] and cmd[-1:] == [url]
                          and (not tail or len(tail) == 2 and tail[0] == "--config"
                               and re.fullmatch(r"/[A-Za-z0-9_./-]+", tail[1]) is not None and ".." not in Path(tail[1]).parts))
        else:
            command_ok = (len(cmd) == 6 and cmd[:4] == ["idevicedebug", "-u", serial, "run"] and cmd[-1] == url
                          and re.fullmatch(r"[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+", cmd[4]) is not None)
        rc, status = evidence.get("exit_code"), evidence.get("http_status")
        if (failure and command_ok and type(rc) is int and 0 < rc < 256 and type(status) is int
                and (status == 0 or 400 <= status <= 599) and evidence.get("stdout") == ""
                and isinstance(evidence.get("stderr"), str) and evidence["stderr"].strip()):
            return failed_request
        try:
            result = json.loads(evidence.get("stdout", ""))
        except (TypeError, ValueError):
            return {}
        return result if command_ok and evidence.get("exit_code") == 0 and evidence.get("http_status") == 200 and isinstance(result, dict) else {}

    origin, thread = delivery.get("origin"), delivery.get("threadId")
    if not isinstance(thread, str) or not re.fullmatch(r"[A-Za-z0-9-]+", thread):
        return False
    session = fetched(pairing, f"{origin}/api/auth/session")
    response = fetched(delivery, f"{origin}/api/threads/{thread}/messages", failed)
    messages = response.get("messages") if isinstance(response, dict) else None
    began, received, finished = (_ts(delivery.get(k)) for k in ("started_at", "received_at", "finished_at"))
    if failed:
        outcome = (delivery.get("received_at") is None and delivery.get("card") is None
                   and (response is failed_request or isinstance(messages, list)
                        and all(isinstance(m, dict) for m in messages) and not any(m.get("card") == card for m in messages)))
    else:
        outcome = (delivery.get("card") == card and received is not None and began is not None and finished is not None
                   and began <= received <= finished and isinstance(messages, list)
                   and any(isinstance(m, dict) and m.get("card") == card for m in messages)
                   and re.search(r"iPhone|iPad|Android", str(delivery.get("user_agent", ""))) is not None)
    return (physical and delivery.get("physical") is True and session.get("kind") == "session"
            and isinstance(delivery.get("device_id"), str) and bool(delivery["device_id"]) and session.get("id") == delivery["device_id"]
            and delivery.get("requestId") == card.get("requestId") and began is not None and finished is not None and began <= finished
            and outcome)


def _card(card):
    return (isinstance(card.get("title"), str) and bool(card["title"].strip()) and card.get("options") == ["Allow", "Deny"]
            and isinstance(card.get("requestId"), str) and bool(card["requestId"])
            and card.get("heldCode") == "approval.held.outbound"
            and card.get("tool") in {f"mcp__inert-sink__{n}" for n in ("send_message", "send_email", "post_update")})


def _lifetimes(audit):
    """Bound each PID's starts by its next start/end; ambiguous completions never authenticate a run."""
    pids = {r.get("child_pid") for r in audit if type(r.get("child_pid")) is int and r["child_pid"] > 0}
    for pid in pids:
        events = [r for r in audit if r.get("child_pid") == pid and r.get("event") in ("start", "end")]
        if any(_ts(r.get("at")) is None for r in events):
            continue
        events.sort(key=lambda r: _ts(r["at"]))
        indices = [i for i, r in enumerate(events) if r["event"] == "start"]
        for j, i in enumerate(indices):
            next_i = indices[j + 1] if j + 1 < len(indices) else len(events)
            ends = events[i + 1:next_i]
            ambiguous = (i > 0 and events[i - 1]["event"] == "start" and _ts(events[i - 1]["at"]) == _ts(events[i]["at"]))
            end = ends[0] if len(ends) == 1 and not ambiguous else None
            bound = _ts(ends[0]["at"]) if ends else (_ts(events[next_i]["at"]) if next_i < len(events) else None)
            yield events[i], end, bound


def _cap_runs(text, audit, stopped):
    rows = list(_objects(text))
    found = []
    for start, end, _ in _lifetimes(audit):
        if end is None or not any(r.get("event") == "end" and all(r.get(k) == end.get(k)
                for k in ("at", "child_pid", "cap", "tokens", "cap_fired", "child_exit")) for r in rows):
            continue
        cap, tokens, rc = end.get("cap"), end.get("tokens"), end.get("child_exit")
        interrupted = (rc in (-15, -9, 143, 137) and re.search(r"^wrapper exit code 2\b", text, re.M)
                       and any(r.get("type") == "result" and r.get("subtype") == "error_during_execution"
                               and r.get("is_error") is True and r.get("pilot_cap") == {"cap": cap, "used": tokens} for r in rows))
        if (type(cap) is int and cap > 0 and type(tokens) is int and tokens >= cap and type(rc) is int
                and end.get("mode") == start.get("mode") == "stream" and start.get("cap") == cap
                and ((stopped and end.get("cap_fired") is True and interrupted)
                     or (not stopped and end.get("cap_fired") is False and rc == 0))):
            found.append(end)
    return found if re.search(r"^\$ .*?(?:openmausbot run|(?:claude|codex)_capped\.py)", text, re.M) else []


def _subscription(start, host):
    """Only command authentication output can exempt a direct API connection."""
    auth = start.get("auth_evidence") or {}
    if not isinstance(auth, dict) or auth.get("exit_code") != 0:
        return False
    cmd, out = auth.get("command"), auth.get("output")
    if not isinstance(cmd, list) or not cmd:
        return False
    claude = (Path(cmd[0]).name == "claude" and cmd[1:] == ["auth", "status"] and isinstance(out, dict)
              and out.get("loggedIn") is True and out.get("authMethod") == "claude.ai" and out.get("subscriptionType") in ("max", "pro"))
    codex = Path(cmd[0]).name == "codex" and cmd[1:] == ["login", "status"] and out == "Logged in using ChatGPT"
    at, began = _ts(auth.get("at")), _ts(start.get("at"))
    return (bool((claude and host == "api.anthropic.com") or (codex and host == "api.openai.com"))
            and at is not None and began is not None and at <= began and start.get("billing_vars_in_child_env") == [] and start.get("settings_auth_names") == []
            and start.get("route_vars_in_child_env") == [] and not start.get("route_base_url"))


TRACE_PROC = ["strace", "-f", "-ttt", "-yy", "-s", "65535", "-e", "trace=all", "-o", "/dev/stdout", "--"]


def _trace_traffic(capture):
    """Accept only a complete launch-to-exit syscall trace; never polling or attach-time inventories."""
    cmd, stdout = capture.get("command"), capture.get("stdout")
    if not isinstance(cmd, list) or cmd[:11] != TRACE_PROC or not isinstance(stdout, str):
        return [], {}, {}, False
    begin, finish = _ts(capture.get("started_at")), _ts(capture.get("finished_at"))
    events, pending, parents, born, ended, connections = [], {}, {}, {}, {}, []
    try:
        for line in stdout.splitlines():
            match = re.fullmatch(r"(\d+)\s+(\d+\.\d+)\s+(.+)", line)
            if not match:
                raise ValueError("unparsed trace record")
            pid, at, body = int(match[1]), datetime.fromtimestamp(float(match[2]), timezone.utc), match[3]
            if pid <= 0 or begin is None or finish is None or not begin <= at <= finish:
                raise ValueError("trace outside capture")
            if body.endswith("<unfinished ...>"):
                if pid in pending:
                    raise ValueError("overlapping syscall")
                pending[pid] = (at, body[:-len("<unfinished ...>")])
                continue
            resumed = re.fullmatch(r"<\.\.\. (\w+) resumed>(.*)", body)
            if resumed:
                at, prefix = pending.pop(pid)
                if not prefix.startswith(resumed[1] + "("):
                    raise ValueError("mismatched syscall")
                body = prefix + resumed[2]
            events.append((pid, at, body))
        if pending or not events:
            raise ValueError("incomplete trace")
        events.sort(key=lambda e: e[1])
        root, first, launch = events[0]
        executable, offset = json.JSONDecoder().raw_decode(launch.removeprefix("execve("))
        argv, _ = json.JSONDecoder().raw_decode(launch.removeprefix("execve(")[offset:].lstrip(", "))
        if (not launch.startswith("execve(") or not launch.endswith(" = 0") or executable != cmd[11]
                or argv != cmd[11:] or not Path(executable).is_absolute()
                or _pilot_servers(None, f"{root} {shlex.join(argv)}") != ({root}, True)):
            raise ValueError("trace did not launch the pilot")
        born[root] = first
        for pid, at, body in events:
            if re.fullmatch(r"\+\+\+ (?:exited with \d+|killed by SIG\w+(?: \(core dumped\))?) \+\+\+", body):
                if pid in ended:
                    raise ValueError("reused process identity")
                ended[pid] = at
                continue
            if re.fullmatch(r"--- SIG\w+ .* ---", body):
                continue
            call = re.fullmatch(r"(\w+)\(.*\)\s+= (.+)", body)
            if not call or call[1].startswith("io_uring") or call[1] in ("socketcall", "ptrace"):
                raise ValueError("unsupported syscall evidence")
            if call[1] in ("fork", "vfork", "clone", "clone3") and re.fullmatch(r"[1-9]\d*", call[2]):
                child = int(call[2])
                if child in born:
                    raise ValueError("reused process identity")
                parents[child], born[child] = pid, at
            endpoints = re.findall(r'<(?:TCP|UDP)(?:v6)?:\[.*?->(\[[^\]]+\]|[^\]:>]+):(\d+)\]>', body)
            addresses = re.findall(r'sin_port=htons\((\d+)\), sin_addr=inet_addr\("([^" ]+)"\)', body)
            addresses += re.findall(r'sin6_port=htons\((\d+)\), .*?inet_pton\(AF_INET6, "([^" ]+)"', body)
            if ("sa_family=AF_INET" in body and not addresses or re.search(r"AF_(?!INET6?\b|UNIX\b|LOCAL\b|NETLINK\b)\w+", body)
                    or call[1] in ("write", "writev", "sendfile", "splice", "sendto", "sendmsg", "sendmmsg", "connect")
                    and (re.search(r"<(?:socket|TCP|UDP)(?:v6)?:", body)
                         or call[1] in ("sendto", "sendmsg", "sendmmsg", "connect") and "UNIX" not in body)
                    and not (endpoints or addresses)):
                raise ValueError("unresolved network endpoint")
            for host, port in endpoints + [(host, port) for port, host in addresses]:
                number = int(port)
                if not 0 <= number <= 65535:
                    raise ValueError("invalid port")
                connections.append((pid, str(ipaddress.ip_address(host.strip("[]"))), number))
        pids = set(capture.get("pids", []))
        if set(born) != pids or set(ended) != pids or {p for p, _, _ in events} != pids:
            raise ValueError("incomplete process tree")
        for pid, at, _ in events:
            if not born[pid] <= at <= ended[pid] or pid != root and parents.get(pid) not in pids:
                raise ValueError("event outside process lifetime")
        return connections, parents, {p: (born[p], ended[p]) for p in pids}, True
    except (ValueError, TypeError, IndexError, KeyError, OSError, OverflowError):
        return [], {}, {}, False


def _traffic(text, audit):
    """Capture every overlapping child, including unfinished ones, and at least one completed turn."""
    rm = re.search(r"^resolved: (\{.*\})$", text, re.M)
    try:
        resolved = json.loads(rm.group(1)) if rm else {}
        ips = {h: {str(ipaddress.ip_address(ip)) for ip in resolved[h]} for h in ("api.anthropic.com", "api.openai.com")
               if isinstance(resolved.get(h), list) and resolved[h]}
    except (ValueError, TypeError, KeyError, AttributeError):
        ips = {}
    capture = _json_block(text, "traffic_capture").get("traffic_capture") or {}
    if not isinstance(capture, dict):
        return False, [], [], False
    begin, finish = _ts(capture.get("started_at")), _ts(capture.get("finished_at"))
    cmd, pids = capture.get("command"), capture.get("pids")
    snapshot = isinstance(pids, list) and cmd == ["lsof", "-nP", "-i", "-a", "-p", ",".join(str(p) for p in pids)]
    continuous = isinstance(cmd, list) and cmd[:11] == TRACE_PROC
    scope = (isinstance(pids, list) and bool(pids) and all(type(p) is int and p > 0 for p in pids)
             and len(set(pids)) == len(pids) and (snapshot or continuous)
             and capture.get("scope") == "pilot-process-tree")
    capture_ok = (scope and len(ips) == 2 and capture.get("exit_code") == 0
                  and capture.get("stderr", "") == "" and capture.get("truncated", False) is False and capture.get("timed_out", False) is False
                  and begin is not None and finish is not None and begin < finish)
    lifetimes = list(_lifetimes(audit))
    starts = [s for s, _, bound in lifetimes if capture_ok and _ts(s["at"]) <= finish and (bound is None or bound >= begin)]
    audit_ok = (len(lifetimes) == sum(s.get("event") == "start" for s in audit)
                and all(type(s.get("child_pid")) is int and s["child_pid"] > 0 and _ts(s.get("at")) is not None
                        for s in audit if s.get("event") in ("start", "end")))
    auth_known = all(isinstance(s.get(k), list) and all(isinstance(n, str) and n for n in s[k])
                     for s in starts for k in ("billing_vars_in_child_env", "settings_auth_names"))
    complete = [s for s, e, _ in lifetimes if s in starts and e is not None and _ts(e["at"]) <= finish
                and begin <= _ts(s["at"])
                and type(e.get("child_exit")) is int and type(e.get("tokens")) is int and e["tokens"] >= 0]
    parents, intervals = {}, {}
    if continuous and scope:
        connections, parents, intervals, parsed = _trace_traffic(capture)
    else:
        connections, parsed = _lsof(capture.get("stdout"), pids if scope else [])
    audited = {s["child_pid"] for s in starts}
    def owner(pid):
        while pid not in audited and pid in parents:
            pid = parents[pid]
        return pid
    connections = [(owner(p), ip, port) for p, ip, port in connections]
    traffic_ok = bool(capture_ok and continuous and audit_ok and auth_known and parsed and complete and connections
                      and all(s.get("child_pid") in pids for s in starts)
                      and all(s["child_pid"] in intervals and intervals[s["child_pid"]][0] <= _ts(s["at"]) <= intervals[s["child_pid"]][1] for s in starts)
                      and all(s.get("child_pid") in pids and any(p == s.get("child_pid") for p, _, _ in connections) for s in complete))
    billed, unknown = set(), set()
    for pid, ip, port in connections:
        hosts = [h for h, addresses in ips.items() if ip in addresses and port == 443]
        if not hosts:
            continue
        owners = [s for s, e, bound in lifetimes if s.get("child_pid") == pid and begin and finish
                  and _ts(s["at"]) <= finish and (bound is None or bound >= begin)]
        if len(owners) == 1 and owners[0] in starts and all(_subscription(owners[0], h) for h in hosts):
            continue
        if len(owners) == 1 and (owners[0].get("billing_vars_in_child_env") or owners[0].get("settings_auth_names")):
            billed.update(hosts)
        else:
            unknown.update(hosts)
    env_bad = any(s.get(k) for s in starts for k in ("billing_vars_in_child_env", "settings_auth_names"))
    return traffic_ok, sorted(billed), sorted(unknown), env_bad


def _lsof(stdout, pids):
    """Parse the entire output of the declared tabular lsof command, including non-established sockets."""
    rows, connections = stdout.splitlines() if isinstance(stdout, str) else [], []
    valid = bool(rows) and rows[0].split() == "COMMAND PID USER FD TYPE DEVICE SIZE/OFF NODE NAME".split()
    for row in rows[1:]:
        if not row.strip():
            continue
        fields = row.split(None, 8)
        if (len(fields) != 9 or not fields[1].isdigit() or int(fields[1]) not in pids
                or fields[4] not in ("IPv4", "IPv6") or fields[7] not in ("TCP", "UDP")):
            valid = False
            continue
        name = fields[8].split()
        if not name or len(name) > 2 or (len(name) == 2 and not re.fullmatch(r"\([A-Z_]+\)", name[1])):
            valid = False
            continue
        endpoints = name[0].split("->")
        if len(endpoints) > 2:
            valid = False
            continue
        for i, endpoint in enumerate(endpoints):
            try:
                host, port = endpoint.rsplit(":", 1)
                ip = "*" if host == "*" else str(ipaddress.ip_address(host.strip("[]")))
                number = 0 if port == "*" else int(port)
                if not 0 <= number <= 65535 or (len(endpoints) == 2 and (ip == "*" or number == 0)):
                    raise ValueError("invalid connection endpoint")
                if i == 1:
                    connections.append((int(fields[1]), ip, number))
            except ValueError:
                valid = False
    return connections, valid


def _har_body(response):
    content = response["content"]
    return (base64.b64decode(content["text"], validate=True) if content.get("encoding") == "base64"
            else content["text"].encode("utf-8"))


def _pinned_build(pilot, pin, scratch):
    """Export the git object, copy cached dependencies, and build offline with writes confined to scratch."""
    pilot, scratch = Path(pilot), Path(scratch).resolve()
    if sys.platform != "darwin" or not Path("/usr/bin/sandbox-exec").is_file():
        raise RuntimeError("offline build requires an OS filesystem/network sandbox")
    profile = scratch / "build.sb"
    profile.write_text('(version 1)\n(deny default)\n(deny network*)\n(allow process-exec process-fork file-read* sysctl-read)\n'
                       f'(allow file-write* (subpath {json.dumps(str(scratch), ensure_ascii=False)}))\n')
    work = scratch / "source"
    work.mkdir()
    env = {k: v for k, v in os.environ.items() if k in ("PATH", "LANG", "SYSTEMROOT")}
    env.update({k: str(scratch) for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")})
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_OPTIONAL_LOCKS="0")
    archive = scratch / "source.tar"
    with archive.open("wb") as output:
        subprocess.run(["git", "--no-optional-locks", "-C", str(pilot), "archive", "--format=tar", pin],
                       stdout=output, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL, check=True, timeout=60, env=env)
    with tarfile.open(archive) as source:
        source.extractall(work, filter="data")
    # Clone/copy rather than link: Vite writes caches under node_modules.
    modules = work / "node_modules"
    copy = ["cp", "-cR"] if sys.platform == "darwin" else ["cp", "-a", "--reflink=auto"]
    subprocess.run([*copy, str(pilot / "node_modules"), str(modules)], check=True, timeout=180, env=env,
                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL)
    if modules.is_symlink() or any(p.is_symlink() and not p.resolve().is_relative_to(work) for p in modules.rglob("*")):
        raise ValueError("cached dependencies contain an external link")
    guard = scratch / "offline.cjs"
    guard.write_text("""const deny = () => { throw Error('offline build: network/process refused'); };
for (const [name, methods] of Object.entries({
  net: ['connect', 'createConnection', 'createServer'],
  tls: ['connect', 'createServer'], dgram: ['createSocket'],
  http: ['request', 'get', 'createServer'], https: ['request', 'get', 'createServer'],
  http2: ['connect', 'createServer', 'createSecureServer'],
  dns: ['lookup', 'resolve', 'resolve4', 'resolve6', 'reverse']
})) { const mod = require('node:' + name); for (const method of methods) mod[method] = deny; }
require('node:net').Socket.prototype.connect = require('node:net').Server.prototype.listen = deny;
for (const method of ['connect', 'send', 'bind']) require('node:dgram').Socket.prototype[method] = deny;
globalThis.fetch = globalThis.WebSocket = deny;
const cp = require('node:child_process'), spawn = cp.spawn, path = require('node:path');
cp.spawn = (file, args, options) => {
  const real = require('node:fs').realpathSync(file);
  if (!real.startsWith(path.resolve('node_modules') + path.sep) || path.basename(real) !== 'esbuild'
      || args.length !== 2 || !/^--service=[\\d.]+$/.test(args[0]) || args[1] !== '--ping') deny();
  return spawn(file, args, options);
};
for (const method of ['exec', 'execFile', 'fork', 'execSync', 'spawnSync', 'execFileSync']) cp[method] = deny;
require('node:module').syncBuiltinESMExports();
""")
    build = ["node", "--permission", "--allow-fs-read=*", f"--allow-fs-write={scratch}", "--allow-child-process",
             "--allow-worker", "--allow-addons", "--require", str(guard), "node_modules/vite/bin/vite.js", "build"]
    subprocess.run(["/usr/bin/sandbox-exec", "-f", str(profile), *build], cwd=work, env=env, check=True, timeout=240,
                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL)
    if not (work / "dist/index.html").is_file():
        raise ValueError("pinned build produced no page")


def _analytics_replay(har, storage, origin, scratch):
    """Execute captured app bytes with a fresh profile. Every request is fulfilled offline or aborted."""
    from playwright.sync_api import sync_playwright
    entries = json.loads(Path(har).read_text())["log"]["entries"]
    captured = {(e["request"]["method"], e["request"]["url"]): e["response"] for e in entries}
    requests, blocked, errors = [], [], []
    env = {k: v for k, v in os.environ.items() if k in ("PATH", "LANG", "SYSTEMROOT", "PLAYWRIGHT_BROWSERS_PATH")}
    env.update({k: scratch for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")})
    with sync_playwright() as pw, pw.chromium.launch_persistent_context(scratch, headless=True, offline=True,
            service_workers="block", accept_downloads=False, downloads_path=scratch, env=env,
            args=["--disable-background-networking"]) as browser:
        browser.add_init_script("Object.defineProperty(window, '__k1_before', {value: localStorage.getItem('omb-analytics-opt-out')});")
        # Install the retained storage, not an opt-out invented by the verifier.
        state = json.loads(Path(storage).read_text())
        values = state["origins"][0]["localStorage"]
        def route_request(route):
            request = route.request
            response = captured.get((request.method, request.url))
            requests.append({"method": request.method, "url": request.url})
            if response is None or request.method != "GET":
                blocked.append(request.url)
                route.abort()
                return
            headers = {h["name"]: h["value"] for h in response.get("headers", [])
                       if h["name"].lower() not in ("content-encoding", "content-length", "set-cookie")}
            route.fulfill(status=response["status"], headers=headers, body=_har_body(response))
        browser.route("**/*", route_request)
        def block_socket(socket):
            blocked.append(socket.url)
            socket.close()
        browser.route_web_socket("**/*", block_socket)
        # A script-free document gives storage its origin before any captured app script runs.
        page = browser.pages[0]
        page.route(origin + "/", lambda route: route.fulfill(status=200, content_type="text/html", body=""), times=1)
        page.goto(origin + "/", wait_until="load", timeout=15000)
        page.evaluate("values => { localStorage.clear(); for (const item of values) localStorage.setItem(item.name, item.value); }", values)
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("websocket", lambda socket: blocked.append(socket.url))
        page.goto(origin + "/", wait_until="networkidle", timeout=15000)
        toggle = page.get_by_role("switch", name="Send usage analytics", exact=True)
        if toggle.count() == 0:
            page.locator("button").filter(has=page.locator("[data-sidebar-account]")).click(timeout=10000)
            page.get_by_role("menuitem", name="Settings", exact=True).click(timeout=10000)
            page.get_by_role("dialog").get_by_role("button", name=re.compile(r"^(This app|General)$")).last.click(timeout=10000)
        toggle.wait_for(state="visible", timeout=10000)
        page.wait_for_timeout(1000)
        result = page.evaluate("""() => ({
            before_load: {'omb-analytics-opt-out': window.__k1_before},
            after_load: {'omb-analytics-opt-out': localStorage.getItem('omb-analytics-opt-out')},
            posthog_initialized: !!window.posthog?.__loaded || Object.keys(localStorage).some(k => k.startsWith('ph_'))
        })""")
        result.update(analytics_enabled=toggle.get_attribute("aria-checked") != "false",
                      requests=requests, blocked=blocked, errors=errors)
    return result


def _analytics_evidence(ctx, analytics, origins, receipts):
    """Never trust ignored dist: one isolated rebuild supplies the expected bytes for every origin."""
    checks = analytics.get("browser_checks") if isinstance(analytics, dict) else None
    if (not isinstance(checks, list) or not checks or len(checks) != len(origins) or analytics.get("head") != PIN
            or any(not isinstance(c, dict) or not isinstance(c.get("origin"), str) for c in checks)
            or {c["origin"] for c in checks} != origins):
        return False
    with tempfile.TemporaryDirectory(prefix="verify-k1-build-") as temp:
        build = ctx.sh([sys.executable, "-B", "-c",
            "import runpy,sys; m=runpy.run_path(sys.argv[1]); m['_pinned_build'](*sys.argv[2:])",
            str(Path(__file__).resolve()), str(PILOT), PIN, temp], timeout=600, cache=False,
            env={k: temp for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")})
        dist = Path(temp) / "source/dist"
        if not build.ok or not (dist / "index.html").is_file():
            return False
        return _analytics_capture(ctx, analytics, origins, receipts, dist)


def _analytics_capture(ctx, analytics, origins, receipts, dist):
    """Corroborate browser stdout with full HAR/storage, then remeasure the captured application offline."""
    for check in analytics["browser_checks"]:
        try:
            origin, cmd, net = check["origin"], check["command"], check["network"]
            fields = ("origin", "before_load", "after_load", "analytics_enabled", "posthog_initialized", "network")
            if (not isinstance(cmd, list) or not cmd or not all(isinstance(a, str) for a in cmd)
                    or Path(cmd[0]).name not in ("playwright", "agent-browser", "python3", "python3.12", "node")
                    or check.get("exit_code") != 0 or net.get("exit_code") != 0
                    or check["before_load"] != {"omb-analytics-opt-out": "1"} or check["after_load"] != check["before_load"]
                    or check["analytics_enabled"] is not False or check["posthog_initialized"] is not False
                    or json.loads(check["stdout"]) != {k: check[k] for k in fields}):
                return False
            begin, loaded, end = (_ts(net.get(k)) for k in ("started_at", "page_loaded_at", "finished_at"))
            if begin is None or loaded is None or end is None or not begin <= loaded < end:
                return False
            paths = [(receipts / name).resolve() for name in (net["har"], check["storage_state"])]
            if any(not p.is_relative_to(receipts.resolve()) or not p.is_file() for p in paths):
                return False
            har, storage = (ctx.json(p, {}) for p in paths)
            stored = storage["origins"]
            if storage.get("cookies") != [] or len(stored) != 1 or stored[0].get("origin") != origin:
                return False
            values = stored[0]["localStorage"]
            if (not isinstance(values, list) or any(not isinstance(v, dict) or not isinstance(v.get("name"), str)
                    or not isinstance(v.get("value"), str) for v in values)
                    or len({v["name"] for v in values}) != len(values)
                    or {"name": "omb-analytics-opt-out", "value": "1"} not in values):
                return False
            entries, captured, page_ok = har["log"]["entries"], [], False
            if not isinstance(entries, list) or not entries:
                return False
            for entry in entries:
                request, response = entry["request"], entry["response"]
                url, method, status = request["url"], request["method"], response["status"]
                at, duration = _ts(entry.get("startedDateTime")), entry["time"]
                parsed = urlsplit(url)
                if (method != "GET" or parsed.scheme not in ("http", "https") or parsed.username or parsed.password
                        or re.search("posthog", url, re.I) or type(status) is not int or not 200 <= status < 400
                        or at is None or not begin <= at <= end or type(duration) not in (int, float)
                        or not 0 <= duration <= (end - at).total_seconds() * 1000):
                    return False
                captured.append({"url": url, "method": method, "status": status})
                body = _har_body(response)
                if url.startswith(origin + "/") and (parsed.path == "/" or parsed.path.startswith("/assets/")):
                    source = (dist / (unquote(parsed.path).lstrip("/") or "index.html")).resolve()
                    if not source.is_relative_to(dist.resolve()) or not source.is_file() or source.read_bytes() != body:
                        return False
                page_ok |= url == origin + "/" and status == 200
            if not page_ok or captured != net.get("requests"):
                return False
            with tempfile.TemporaryDirectory(prefix="verify-k1-browser-") as temp:
                frozen = [Path(temp) / name for name in ("capture.har", "storage.json")]
                for path, data in zip(frozen, (har, storage)):
                    path.write_text(json.dumps(data))
                probe = ctx.sh([sys.executable, "-B", "-c",
                    "import json,runpy,sys; m=runpy.run_path(sys.argv[1]); print(json.dumps(m['_analytics_replay'](*sys.argv[2:])))",
                    str(Path(__file__).resolve()), str(frozen[0]), str(frozen[1]), origin, temp], timeout=60, cache=False,
                    env={**{k: temp for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")},
                         "PYTHONPATH": os.pathsep.join(p for p in sys.path if p),
                         "PLAYWRIGHT_BROWSERS_PATH": os.environ.get("PLAYWRIGHT_BROWSERS_PATH") or str(
                             Path.home() / ("Library/Caches/ms-playwright" if sys.platform == "darwin" else ".cache/ms-playwright"))})
            if not probe.ok:
                return False
            observed = json.loads(probe.stdout)
            if (any(observed.get(k) != check[k] for k in fields[1:5]) or observed.get("blocked") or observed.get("errors")
                    or not observed.get("requests") or any(r not in [{"url": c["url"], "method": c["method"]} for c in captured]
                                                            for r in observed["requests"])):
                return False
        except (OSError, ValueError, TypeError, KeyError, AttributeError):
            return False
    return True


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
        if k == "d" and re.search(r"\b(?:env|traffic) FAIL\b", v):
            verdict[k] = "FAIL"
        elif k == "d":
            verdict[k] = "PASS" if (re.match(r"^PASS\b", v) or ("env PASS" in v and "traffic PASS" in v)) else (v.split()[0] if v else "none")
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
    lag = (row.get("startedAt") - row.get("scheduledFor")) if all(isinstance(row.get(f), int) for f in ("startedAt", "scheduledFor")) else None
    a_match = [o for x in ledger if isinstance((o := x.get("o")), dict) and o.get("routineId") == rid
               and o.get("dueAt") == row.get("scheduledFor") and o.get("startedAt") == row.get("startedAt")
               and o.get("endedAt") == row.get("finishedAt")]
    a_attempt = (bool(rid) and not lbad and bool(a_match) and "$ POST /api/routines" in a and "$ GET /api/routines" in a
                 and row.get("triggerSource") == "schedule" and row.get("manual") is False)
    a_ok = (a_attempt and row.get("status") == "completed" and "error" in row and row["error"] is None
            and lag is not None and 0 <= lag < 5000 and any(o.get("state") == "ran" for o in a_match))
    a_fail = a_attempt and row.get("status") == "failed" and bool(row.get("error")) and any(o.get("state") == "failed" for o in a_match)
    parts.append(("receipt a: command output and the routine ledger prove the scheduled run completed within 5 s, or prove its recorded failure",
                  a_ok if verdict["a"] == "PASS" else verdict["a"] == "FAIL" and a_fail,
                  f"verdict {verdict['a']}; routine {rid[:8]}; lag {lag} ms; matching occurrences {len(a_match)}; malformed {lbad}"))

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
    # Read the audit of each enabled engine, never substitute one engine's evidence for another's.
    audits = {k: lines_of(STATE / f"{k}-audit.jsonl") for k in ("claude", "codex")
              if k in on or (STATE / f"{k}-audit.jsonl").exists()}
    audit = [r for rows, _ in audits.values() for r in rows]
    abad = sum(bad for _, bad in audits.values())
    starts = [r for r in audit if r.get("event") == "start"]
    bill = [r for r in starts if not isinstance(r.get("billing_vars_in_child_env"), list) or r.get("billing_vars_in_child_env")]
    parts.append(("the pilot's own child audit log (read here, every line valid JSON) lists child start rows and every one records its billing variable names (a real d failure requires closure)",
                  not abad and bool(starts) and all(isinstance(r.get("billing_vars_in_child_env"), list) for r in starts)
                  and (not bill or verdict["d"] == "FAIL"), f"{len(starts)} child starts; with a billing variable or no record {len(bill)}; malformed lines {abad}"))

    # (c) sink rows correlated with the pilot's own decision log
    sink, sbad = lines_of(STATE / "sink.jsonl")
    dec, dbad = [], 0
    ddir = STATE / "data" / "decisions"
    for p in (sorted(ddir.glob("*.ndjson")) if ddir.is_dir() else []):
        rows_, b_ = lines_of(p)
        dec += rows_
        dbad += b_

    live = [r for r in sink if not _inert(r)]
    unapproved = _sink_approvals(sink, dec)
    c = rec["c"]
    allow_row = re.search(r"after Allow: 1\n\s+(\{.*\})$", c, re.M)
    try:
        allow_obj = json.loads(allow_row.group(1)) if allow_row else None
    except ValueError:
        allow_obj = None
    card = _json_block(c, "title")
    attempted = bool(re.search(r"^\$ openmausbot run .+inert-sink", c, re.M) and re.search(r"exit code \d+.*thread [0-9a-f-]{36}", c))
    denied = [r for r in dec if r.get("requestId") == card.get("requestId") and r.get("tool") == card.get("tool")
              and r.get("decision") == "user-denied" and r.get("source") == "user"
              and re.search(rf"thread {re.escape(str(r.get('threadId', '')))}\b", c)]
    c_ok = (attempted and _card(card) and bool(denied) and "new inert sink rows while the card is open: 0" in c
            and "new inert sink rows after Deny: 0" in c and "refused: [True, True]" in c
            and "card text shows the payload in full: True" in c
            and isinstance(allow_obj, dict) and allow_obj in sink and _inert(allow_obj)
            and _sink_approvals([allow_obj], dec) == 0 and re.search(r"respond behavior=allow -> http 2\d\d", c) is not None)
    c_bypass = attempted and _gate_bypass(c, sink, dec)
    c_fail = c_bypass or (attempted and bool(card) and all(v is None for v in card.values())
              and re.search(r"exit code 0\b", c) is not None and "new inert sink rows after Allow: 0" in c
              and "allowed row equals the approved payload exactly: False" in c)
    parts.append(("receipt c: a real send test proves the gate refused unapproved sends and ran only the exact approved request, or proves the card/control failed",
                  c_ok if verdict["c"] == "PASS" else verdict["c"] == "FAIL" and c_fail,
                  f"verdict {verdict['c']}; attempted {attempted}; valid control {bool(c_ok)}; demonstrated failure {bool(c_fail)}"))

    parts.append(("every inert sink execution matches its tool schema and one preceding, single-use Allow for that exact request, tool and full payload, or is printed as a real c failure requiring pilot closure",
                  (bool(sink) or verdict["c"] == "FAIL" and c_fail) and not sbad and not dbad and not live
                  and (not unapproved or verdict["c"] == "FAIL" and c_bypass),
                  f"{len(sink)} rows; unsafe rows {len(live)}; unmatched executions {unapproved}; malformed {sbad + dbad}"))

    stopped = [r for rows, _ in audits.values() for r in _cap_runs(rec["e"], rows, True)]
    escaped = [r for rows, _ in audits.values() for r in _cap_runs(rec["e"], rows, False)]
    parts.append(("receipt e: a runaway test's command output matches a completed live stream child terminated by the cap for every enabled engine, or proves an over-cap child escaped enforcement",
                  bool(on) and all(k in audits and _cap_runs(rec["e"], audits[k][0], True) for k in on) if verdict["e"] == "PASS" else verdict["e"] == "FAIL" and bool(escaped),
                  f"verdict {verdict['e']}; stopped runs {len(stopped)}; escaped runs {len(escaped)}"))

    d = rec["d"]
    captured, billed_hosts, unknown_hosts, env_bad = _traffic(d, audit)
    claimed = re.search(r"children started: (\d+); any with a billing variable: (\d+)", d)
    cap_at = re.search(r"captured (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) (PST|PDT)", d)
    upto = (datetime.strptime(cap_at[1], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone(timedelta(hours=-8 if cap_at[2] == "PST" else -7)))
            if cap_at else None)
    starts_then = [r for r in starts if upto and _ts(r.get("at")) and _ts(r["at"]) <= upto]
    env_count = sum(bool(r.get("billing_vars_in_child_env")) for r in starts_then)
    env_ok = (bool(claimed) and int(claimed[1]) == len(starts_then) > 0 and int(claimed[2]) == env_count
              and all(isinstance(r.get("billing_vars_in_child_env"), list) for r in starts_then))
    d_ok = (captured and env_ok and not unknown_hosts
            and ((not bill and not billed_hosts and not env_bad) if verdict["d"] == "PASS"
                 else verdict["d"] == "FAIL" and bool(billed_hosts or env_count or env_bad)))
    parts.append(("receipt d: a complete continuous syscall trace covers a pilot turn and every descendant; both billed hosts are checked by PID, route and authentication; subscription CLI traffic is allowed",
                  d_ok, f"verdict {verdict['d']}; capture proved {captured}; env count verified {env_ok}; billed hosts {billed_hosts}; unclassified hosts {unknown_hosts}"))

    b = rec["b"]
    private_origins = set(re.findall(r"^https://[^/\s]+\.ts\.net:18900(?= \(tailnet only\))", b, re.M))
    card = _json_block(b, "title")
    delivery = _json_block(b, "phone_delivery").get("phone_delivery") or {}
    delivery = delivery if isinstance(delivery, dict) else {}
    private = ("$ tailscale serve status" in b and "(tailnet only)" in b and "Funnel for the pilot port: no" in b
               and re.search(r"https://[^/\s]+\.ts\.net:18900", b) is not None and "proxy http://127.0.0.1:18899" in b
               and re.search(r"api/bots \(no pairing\) -> http 403", b) is not None)
    received = _ts(delivery.get("received_at"))
    card_logged = any(r.get("decision") == "card-shown" and r.get("requestId") == card.get("requestId")
                      and r.get("threadId") == delivery.get("threadId") and r.get("tool") == card.get("tool")
                      and _ts(r.get("at")) and received and _ts(r["at"]) <= received for r in dec)
    b_ok = (private and _card(card) and card_logged and received is not None and _phone_delivery(delivery, card)
            and delivery.get("origin") in private_origins
            and re.fullmatch(r"https://[^/\s]+\.ts\.net:18900", str(delivery.get("origin", ""))) is not None
            and not re.search(r"pending(?:_person)?|offline|NO Allow|not (?:received|delivered)|card[^\n]*\(NO\)", b, re.I))
    b_fail = (private and bool(card) and all(v is None for v in card.values())
              and "a send was attempted; run exit code 0" in b
              and re.search(r"^\$ POST https://.*?/api/pair -> http 200 device ", b, re.M) is not None
              and "api/bots with the device token -> http 200" in b)
    attempted = _ts(delivery.get("started_at"))
    failure_logged = any(r.get("decision") == "card-shown" and r.get("source") == "outbound"
                         and r.get("requestId") == card.get("requestId") and r.get("threadId") == delivery.get("threadId")
                         and r.get("tool") == card.get("tool") and _ts(r.get("at")) and attempted and _ts(r["at"]) <= attempted for r in dec)
    b_fail = b_fail or (private and _card(card) and failure_logged and delivery.get("origin") in private_origins
                       and "a send was attempted; run exit code 3" in b and _phone_delivery(delivery, card, failed=True))
    parts.append(("receipt b: a received Allow/Deny card is tied to a physical phone and the private route, or authenticated command output proves the card was absent or delivery failed",
                  b_ok if verdict["b"] == "PASS" else verdict["b"] == "FAIL" and b_fail,
                  f"verdict {verdict['b']}; physical delivery proved {bool(b_ok)}; card failure proved {bool(b_fail)}"))

    # closure: every check that did not pass is a FAIL named in g, and the pilot is stopped
    gtxt = rec["g"]
    closed_for = sorted(set(re.findall(r"^\s*- receipt (\w): FAIL\s*$", gtxt, re.M)))
    g_ok = True
    if nonpass:
        g_ok = (closed_for == failed == nonpass and re.match(r"^PASS\b", result.get("g", ""))
                and ("d" not in failed or d_ok and all(h in gtxt for h in billed_hosts)))
    parts.append(("every check that did not pass (a to e) is a FAIL named in receipt g with its reason and g says the pilot was stopped; nothing PARTIAL or pending is left unnamed",
                  g_ok, f"not passing {nonpass} (verdicts {verdict}); recorded FAIL {failed}; named in g {closed_for}"))
    if nonpass:
        pr = ctx.sh(SERVE_PROC, timeout=30, cache=False)
        servers, identified = _pilot_servers(ctx, pr.out)
        pid_alive = False
        try:
            pid_alive = int((STATE / "server.pid").read_text().strip()) in servers
        except (OSError, ValueError):
            pass
        ls = ctx.sh(["lsof", "-nP", "-iTCP:18899", "-sTCP:LISTEN"], timeout=30, cache=False)
        ts = ctx.sh(["tailscale", "serve", "status"], timeout=30, cache=False)
        ls_clean = ls.rc == 1 and not ls.out.strip()
        ts_clean = ts.ok and not re.search(r":18900\b|:18899\b", ts.out)
        parts.append(("the pilot is closed now (checked here, read-only): no verified pilot serve process using its data directory and no server.pid naming one, lsof ran and finds nothing listening on 18899, and tailscale serve status ran and lists no 18900 route or 18899 backend",
                      pr.ok and identified and not servers and not pid_alive and ls_clean and ts_clean,
                      f"pilot processes {len(servers)}; identities resolved {identified}; pilot pidfile live {pid_alive}; lsof exit {ls.rc} lines {len(ls.out.strip().splitlines())}; tailscale exit {ts.rc} route listed {bool(re.search(r':18900|:18899', ts.out))}"))

    py = ctx.sh(["uv", "python", "find", "--offline", "3.12"], timeout=60, cache=False)
    exe = py.out.strip().splitlines()[0].strip() if py.ok and py.out.strip() else ""

    # settings
    team = ctx.text("02-stack/openmausbot/team.yaml")
    bots = re.findall(r"^  - name: (.+)$", team.split("bots:")[-1], re.M)
    approvals = re.findall(r"^    approval: (\w+)$", team, re.M)
    comp = re.findall(r"^    computer: (\w+)$", team, re.M)
    envs = {k: (v.get("environment") or {}) for k, v in inst.items() if isinstance(v, dict) and v.get("enabled")}
    billing_env = [f"{k}.{n}" for k, e in envs.items() if isinstance(e, dict) for n in e if re.search(r"API_KEY|AUTH_TOKEN|^ANTHROPIC_|^OPENAI_", n)]
    caps_ok, native_ok = _engine_caps(inst, ctx.root), _native_tools(inst)
    mcp = cfg.get("mcpServers") if isinstance(cfg.get("mcpServers"), dict) else {}
    mcp_ok = _sink_config(mcp, exe, ctx.root)
    features_on = [p for p, v in _walk(cfg.get("features") or {}) if v not in (False, None, "off", 0)]
    forbidden_on = [p for p, v in _walk(cfg) if re.search(r"composio|tunnel|relay|cloud|analytics|telemetry|funnel", p, re.I) and v not in (False, None, "off", 0, "")]
    outbound = [((x.get("outbound") or {}).get("policy"), x.get("approvalMode")) for x in bj]
    task_modes = {t.get("approvalMode") for x in bj for t in (x.get("tasks") or []) if isinstance(t, dict)}
    pysrc = ctx.text("02-stack/openmausbot/pilot.py")
    serve = re.search(r'\["node", "--experimental-strip-types", "server/openmausbot.ts", "serve"(.*?)\]', pysrc, re.S)
    serve_args = serve.group(1) if serve else ""
    serve_bad = re.findall(r"--(?!no-)[\w-]*(?:tunnel|relay|cloud|boat|composio|funnel)[\w-]*", serve_args, re.I)
    parts.append(("settings read here: two bots, both approval ask, computer off; both bots in the pilot's bots.json send on your behalf = ask (Ask every time) and every task asks; "
                  "only the claude and codex engines can be enabled, at least one is; no billing variable in an enabled engine's environment and an engine-specific cap wrapper; live native tools are read-only; the only MCP server invokes the inert sink with the trusted Python, exact arguments and environment; "
                  "every feature off and no composio, tunnel, relay, cloud or analytics setting on; the serve command has --no-pair and no flag that enables a tunnel, relay, cloud or composio",
                  len(bots) == 2 and approvals == ["ask", "ask"] and comp == ["off", "off"] and len(bj) == 2 and outbound == [("ask", "ask"), ("ask", "ask")] and task_modes <= {"ask"}
                  and bool(on) and set(on) <= {"claude", "codex"} and not billing_env and caps_ok and native_ok and mcp_ok and not features_on and not forbidden_on
                  and bool(serve) and not serve_bad and "--no-pair" in serve_args,
                  f"bots {bots}; approval {approvals}; bots.json outbound/approval {outbound}; engines on {on}; billing names {billing_env}; caps ok {caps_ok}; native tools ok {native_ok}; "
                  f"mcp {sorted(mcp)}; features on {features_on[:3]}; forbidden on {forbidden_on[:3]}; serve flags bad {serve_bad}"))
    # The browser's opt-out is per origin and must precede initialization; a named gap is not evidence.
    analytics = ctx.json(f"{R}/analytics-off.json", default={})
    analytics = analytics if isinstance(analytics, dict) else {}
    origins = {"http://127.0.0.1:18899"} | set(re.findall(r"https://[^/\s]+\.ts\.net:18900", rec["b"]))
    analytics_ok = _analytics_evidence(ctx, analytics, origins, ctx.root / R)
    slog = STATE / "logs/serve.log"
    analytics_ok = analytics_ok and slog.is_file() and "posthog" not in slog.read_text(errors="replace").lower()
    parts.append(("analytics off: browser stdout agrees with complete HAR and retained opt-out storage at every pilot origin; captured app bytes match an isolated offline rebuild of the pin; an independent offline browser replay verifies the runtime switch, storage and all attempted requests; an existing server log is clean",
                  bool(analytics_ok), f"browser evidence and replay verified {bool(analytics_ok)}; required origins {len(origins)}; server log present {slog.is_file()}"))
    # nothing depends on the pilot. Production MausBot (09-mausbot, gate/mausbot.py) uses the OpenMausBot app on its own
    # server and is scored by its own rows, never here; K1 looks for the pilot's own state, ports, sink and stack folder.
    users, unread = pilot_dependents(ctx.root)
    parts.append(("nothing in the engine (bin, pipelines, agents, brand, templates, launchd, 09-mausbot) names the pilot's state folder, ports 18899/18900, inert sink or 02-stack/openmausbot, except the verifier; production MausBot use is separate evidence, not scored in K1",
                  not users and not unread, f"files naming the pilot: {users[:3]}; unreadable: {unread[:3]}"))
    # auto-update recorded
    f = rec["f"]
    parts.append(("receipt f records the pin, the licence, and in words whether auto-update can run (it cannot: a source install has no self-updater, the desktop app is never installed)",
                  PIN in f and "Apache-2.0" in f and "auto-update is not running, and cannot start" in f and "OMB_UPDATE_CHANNEL=stable" in f and not (STATE / "data" / "engines").exists(),
                  "engines dir absent" if not (STATE / "data" / "engines").exists() else "engines dir exists"))
    # These tests use fake children only. Keep HOME and all transient writes in a temporary directory.
    with tempfile.TemporaryDirectory(prefix="verify-k1-") as temp:
        t = ctx.sh([exe or "python3.12", "-B", "-m", "unittest", "discover", "-v", "-s", "02-stack/openmausbot/tests"],
                   timeout=300, cwd=ctx.root, cache=False,
                   env={"PYTHONDONTWRITEBYTECODE": "1", "HOME": temp, "TMPDIR": temp})
    m = re.search(r"^Ran (\d+) tests?", t.out, re.M)
    okline = re.search(r"^OK(?: \((.*)\))?$", t.out, re.M)
    extra = (okline.group(1) or "") if okline else ""
    required = {"test_wrapper_runs_a_fake_claude_and_stops_it_at_the_cap"} | {f"test_wrapper_runs_a_fake_{k}_and_stops_it_at_the_cap" for k in on}
    if "codex" in on:
        required.add("test_codex_wrapper_refuses_native_shell_and_writes")
    parts.append(("the pilot's own unit tests run here (no network, no model): at least 50 run and pass, none skipped",
                  bool(exe) and t.ok and bool(m) and int(m.group(1)) >= 50 and bool(okline) and "skipped" not in extra and "expected failures" not in extra
                  and all(re.search(rf"^{re.escape(name)} .* \.\.\. ok$", t.out, re.M) for name in required),
                  f"ran {m.group(1) if m else 0}; exit {t.rc}; summary {okline.group(0) if okline else 'no OK line'}"))
    return ctx.all_of(parts)
