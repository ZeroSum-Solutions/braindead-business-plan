#!/usr/bin/env python3
"""Run and verify the OpenMausBot sandbox pilot (K1). Standard library only.

    pilot.py config   write the pilot's config.json (engines, features, inert send target)
    pilot.py start    start the server on loopback with a clean environment
    pilot.py apply    apply team.yaml, set "Sending on your behalf" to Ask, register the inert sink, probe the
                      wrapper, run a strict check, then open the private route (one lock; nonzero on any failure)
    pilot.py check    read everything back from the running server and print PASS/FAIL/GAP per setting
                      (`check --strict` also fails when the wrapper has no execution evidence yet)
    pilot.py status   is the pilot running
    pilot.py stop     stop the pilot (its own pid only)

Everything the pilot owns lives under STATE (outside the repo). The server runs from the pinned checkout
`third-party/OpenMausBot` with `node --experimental-strip-types`; nothing is installed or updated.
"""
from __future__ import annotations

import fcntl
import json
import os
import signal
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OMB_DIR = Path(os.environ.get("ZS_PILOT_OMB_DIR", "/Users/zero-suminc./projects/tools/third-party/OpenMausBot"))
PINNED_HEAD = "64b245bd83fa27c051e01447589388746ef86020"
PORT = int(os.environ.get("ZS_PILOT_PORT", "18899"))
STATE = Path(os.environ.get("ZS_PILOT_STATE", str(Path.home() / ".local/state/zs-agent-business/openmausbot-pilot")))
DATA = STATE / "data"
LOGS = STATE / "logs"
PIDFILE = STATE / "server.pid"
SINK = STATE / "sink.jsonl"
AUDIT = STATE / "claude-audit.jsonl"
BASE = f"http://127.0.0.1:{PORT}"

# Every engine instance OpenMausBot ships (driver ids read from server/instance-fleets.ts at the pinned head).
FLEET = {
    "chatgpt": "codex", "cursor": "cursorAgent", "githubCopilot": "copilotAgent", "commandCode": "commandCodeAgent",
    "kiro": "kiroAgent", "devin": "devinAgent", "openaiCompat": "openai-compat", "mistral": "mistral",
    "cerebras": "cerebras", "groq": "groq", "greenference": "greenference", "modelgo": "modelgo", "meta": "meta",
    "deepseek": "deepseekAgent", "museCode": "museCode", "openai": "openai-compat", "claudeApi": "claudeAgent",
    "xaiApi": "grok", "openrouter": "openai-compat", "qwen": "qwenAgent", "hermes": "hermesAgent",
    "cline": "clineAgent", "pi": "piAgent", "omp": "ompAgent", "mistralVibe": "mistralVibeAgent",
    "grok": "grokAgent", "kimi": "kimiAgent", "droid": "droidAgent", "claude": "claudeAgent", "codex": "codex",
    "antigravity": "antigravityAgent", "opencodeGo": "opencodeGo",
}
ENABLED_ENGINES = ("claude",)            # codex is allowed by the plan but off: it has no token-cap hook here
TOKEN_CAP = int(os.environ.get("ZS_PILOT_TOKEN_CAP", "60000"))
FEATURES_OFF = {
    "browser": False, "sharedComputers": False, "claudeUserMcp": False, "claudeUserSkills": False,
    "phonePush": False, "agentsToolBridge": False, "usbPhoneTakeover": False, "shareLearnedSkills": "off",
    "skillsLibrary": False, "roomMemoryCapture": False, "parallelRoomJobs": False,
}
# The private phone route: `tailscale serve` (tailnet-only HTTPS, never Funnel) on its own port. OpenMausBot's own
# --tailscale flag takes port 443, which another service on this Mac already holds, and it has no port option.
PHONE_ROUTE = os.environ.get("ZS_PILOT_PHONE_ROUTE", "1") != "0"
ROUTE_PORT = int(os.environ.get("ZS_PILOT_ROUTE_PORT", "18900"))
SINK_SERVER = "inert-sink"
# Native tools the Claude engine may use (`claude --tools`): read-only. No Bash (a shell could reach the owner-trusted
# loopback API or run the sink script directly), no Write or Edit. MCP tools are not affected by this list.
NATIVE_TOOLS = ("Read", "Grep", "Glob")
BOTS = ("Content Chief", "QA")


def real_claude() -> str:
    for d in os.environ.get("PATH", "").split(os.pathsep):
        c = Path(d) / "claude"
        if c.exists() and os.access(c, os.X_OK) and c.resolve() != (HERE / "claude_capped.py").resolve():
            return str(c)
    raise SystemExit("claude not found on PATH")


def build_config(real: str | None = None, cap: int = TOKEN_CAP) -> dict:
    instances = {k: {"driver": d, "enabled": False, "hidden": True} for k, d in FLEET.items()}
    instances["claude"] = {
        "driver": "claudeAgent", "enabled": True,
        "config": {"cli": str(HERE / "claude_capped.py"), "tools": list(NATIVE_TOOLS)},
        "environment": {"ZS_PILOT_TOKEN_CAP": str(cap), "ZS_PILOT_MAX_OUTPUT_TOKENS": "4000",
                        "ZS_PILOT_AUDIT": str(AUDIT), "ZS_PILOT_REAL_CLAUDE": real or real_claude()},
    }
    return {
        "instances": instances,
        "features": dict(FEATURES_OFF),
        "mcpServers": {SINK_SERVER: {"command": sys.executable, "args": [str(HERE / "inert_sink_mcp.py")],
                                     "env": {"ZS_PILOT_SINK": str(SINK)}}},
    }


def private_dirs() -> None:
    os.umask(0o077)
    for d in (STATE, DATA, LOGS):
        d.mkdir(parents=True, exist_ok=True, mode=0o700)
        d.chmod(0o700)
    for f in (SINK, AUDIT, LOGS / "serve.log", PIDFILE):
        if f.exists():
            f.chmod(0o600)


class Lock:
    """One start/stop/apply at a time (an exclusive flock on the state dir)."""

    def __enter__(self) -> "Lock":
        STATE.mkdir(parents=True, exist_ok=True, mode=0o700)
        self.fh = (STATE / "lifecycle.lock").open("w")
        fcntl.flock(self.fh, fcntl.LOCK_EX)
        return self

    def __exit__(self, *_a) -> None:
        fcntl.flock(self.fh, fcntl.LOCK_UN)
        self.fh.close()


def write_config() -> Path:
    private_dirs()
    path = DATA / "config.json"
    current = json.loads(path.read_text()) if path.exists() and path.read_text().strip() else {}
    current.update(build_config())
    path.write_text(json.dumps(current, indent=2))
    path.chmod(0o600)
    return path


def clean_env() -> dict:
    """The server's environment: a short allowlist. No API keys, no proxy or base URL, no inherited tokens."""
    # USER, LOGNAME, TMPDIR and SHELL are needed for the claude CLI to reach the macOS login keychain (without
    # them it says "Not logged in", checked 2026-11-19). They hold no secret.
    user = os.environ.get("USER") or Path.home().name
    keep = {"HOME": str(Path.home()), "LANG": "en_US.UTF-8", "USER": user, "LOGNAME": user,
            "TMPDIR": os.environ.get("TMPDIR", "/tmp/"), "SHELL": "/bin/zsh",
            "PATH": os.pathsep.join([str(Path.home() / ".local/bin"), str(Path.home() / ".local/share/mise/shims"),
                                     "/opt/homebrew/bin", "/usr/bin", "/bin", "/usr/sbin", "/sbin"]),
            "OMB_UPDATE_CHANNEL": "stable"}
    return keep


def api(method: str, path: str, body: dict | None = None, timeout: float = 15) -> tuple[int, dict]:
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method, headers={"content-type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read().decode() or "{}"
            return r.status, json.loads(raw)
    except urllib.error.HTTPError as e:
        raw = e.read().decode() or "{}"
        try:
            return e.code, json.loads(raw)
        except ValueError:
            return e.code, {"error": raw[:200]}


def running_pid() -> int | None:
    if not PIDFILE.exists():
        return None
    try:
        pid = int(PIDFILE.read_text().strip())
        os.kill(pid, 0)
    except (ValueError, OSError):
        return None
    cmd = subprocess.run(["ps", "-p", str(pid), "-o", "command="], capture_output=True, text=True).stdout
    return pid if "openmausbot.ts" in cmd and "serve" in cmd else None


def owns_port(proc_pid: int) -> bool:
    """The server answering on the port is the process this call started (its pid, or its direct child)."""
    st, health = api("GET", "/api/health", timeout=2)
    pid = health.get("pid")
    if st != 200 or not isinstance(pid, int):
        return False
    ppid = subprocess.run(["ps", "-p", str(pid), "-o", "ppid="], capture_output=True, text=True).stdout.strip()
    return pid == proc_pid or ppid == str(proc_pid)


def start() -> int:
    with Lock():
        if running_pid():
            print(f"already running pid={running_pid()}")
            return 0
        try:
            if api("GET", "/api/health", timeout=2)[0] == 200:
                print(f"port {PORT} is already answering and is not this pilot's server; refusing to start")
                return 1
        except OSError:
            pass
        write_config()
        log = (LOGS / "serve.log").open("ab")
        proc = subprocess.Popen(
            ["node", "--experimental-strip-types", "server/openmausbot.ts", "serve", "--port", str(PORT),
             "--data-dir", str(DATA), "--no-pair"],
            cwd=OMB_DIR, env=clean_env(), stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
        PIDFILE.write_text(str(proc.pid))
        PIDFILE.chmod(0o600)
        for _ in range(60):
            try:
                if owns_port(proc.pid):
                    print(f"started pid={proc.pid} {BASE}")
                    if check(quiet=True) == 0:
                        ok, text = route_up()
                        print("route:", text)
                        return 0 if ok else 1
                    print("route held: the pilot is not fully configured (run `pilot.py apply`, then `pilot.py check`)")
                    return 0
            except OSError:
                pass
            time.sleep(1)
        print("did not become healthy; see", LOGS / "serve.log")
        return 1


def route_up() -> tuple[bool, str]:
    """Open the tailnet-only route. Returns (ok, text); a route that fails to open is a failure, not a note."""
    if not PHONE_ROUTE:
        return True, "phone route off"
    cp = subprocess.run(["tailscale", "serve", "--bg", f"--https={ROUTE_PORT}", f"http://127.0.0.1:{PORT}"],
                        capture_output=True, text=True)
    ok = cp.returncode == 0
    return ok, f"tailnet-only https://{ROUTE_PORT} route {'up' if ok else 'FAILED (exit ' + str(cp.returncode) + ')'}"


def route_down() -> None:
    subprocess.run(["tailscale", "serve", f"--https={ROUTE_PORT}", "off"], capture_output=True, text=True)


def stop() -> int:
    with Lock():
        try:
            pid = running_pid()
            if not pid:
                print("not running")
                return 0
            os.killpg(pid, signal.SIGTERM) if os.getpgid(pid) == pid else os.kill(pid, signal.SIGTERM)
            for _ in range(20):
                if not running_pid():
                    PIDFILE.unlink(missing_ok=True)
                    print(f"stopped pid={pid}")
                    return 0
                time.sleep(0.5)
            print(f"pid {pid} still running")
            return 1
        finally:
            route_down()


def omb(*args: str, timeout: int = 120) -> subprocess.CompletedProcess:
    return subprocess.run(["node", "--experimental-strip-types", "server/openmausbot.ts", *args, "--port", str(PORT)],
                          cwd=OMB_DIR, env=clean_env(), capture_output=True, text=True, timeout=timeout,
                          stdin=subprocess.DEVNULL)


def bots() -> list[dict]:
    return api("GET", "/api/bots?messages=0")[1].get("bots", [])


ALLOWED_INSTANCE_ENV = ("ZS_PILOT_TOKEN_CAP", "ZS_PILOT_MAX_OUTPUT_TOKENS", "ZS_PILOT_AUDIT", "ZS_PILOT_REAL_CLAUDE")
SEND_TOOLS = ("send_message", "send_email", "post_update")
CREDENTIAL_PREFIXES = ("ANTHROPIC_", "OPENAI_", "CLAUDE_CODE_OAUTH", "CLAUDE_CODE_API_KEY", "CLAUDE_CODE_USE_")
MAX_TOKEN_CAP = 200000
WRAPPER = HERE / "claude_capped.py"
SINK_SCRIPT = HERE / "inert_sink_mcp.py"


def probe_wrapper() -> tuple[bool, str]:
    """Run the configured wrapper with the engine instance's own environment and a print turn it must refuse
    (an unsupported output format). No model is called. The wrapper writes one `refused` audit row, which is the
    execution evidence `check` requires: it proves the configured path runs, reads the audit path and refuses."""
    disk = json.loads((DATA / "config.json").read_text())
    inst = disk["instances"]["claude"]
    cli = inst.get("config", {}).get("cli")
    child_env = {**clean_env(), **(inst.get("environment") or {})}
    cp = subprocess.run([cli, "-p", "--output-format", "xml"], env=child_env, capture_output=True, text=True,
                        stdin=subprocess.DEVNULL, timeout=30)
    return cp.returncode == 3, f"wrapper probe exit {cp.returncode}"


def observe() -> dict:
    """Read the live server and the state files into one plain dict. Nothing is judged here."""
    obs: dict = {}
    st, health = api("GET", "/api/health")
    obs["health"] = {"status": st, "body": health}
    obs["head"] = subprocess.run(["git", "-C", str(OMB_DIR), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    obs["dirty"] = subprocess.run(["git", "-C", str(OMB_DIR), "status", "--porcelain"], capture_output=True, text=True).stdout.strip()
    obs["bots"] = bots()
    obs["config"] = api("GET", "/api/config")[1]
    obs["disk"] = json.loads((DATA / "config.json").read_text())
    pid = running_pid()
    obs["cmd"] = subprocess.run(["ps", "-p", str(pid or 0), "-o", "command="], capture_output=True, text=True).stdout
    obs["log_text"] = (LOGS / "serve.log").read_text(errors="replace") if (LOGS / "serve.log").exists() else ""
    obs["modes"] = {f.name: oct(f.stat().st_mode & 0o777) for f in (SINK, AUDIT, LOGS / "serve.log", DATA / "config.json") if f.exists()}
    obs["audit_rows"] = [json.loads(x) for x in AUDIT.read_text().splitlines() if x.strip()] if AUDIT.exists() else []
    srv = api("GET", "/api/mcp/servers")[1]
    obs["mcp_servers"] = srv.get("servers") or [] if isinstance(srv, dict) else []
    obs["engines_dir"] = (DATA / "engines").exists()
    return obs


def evaluate(obs: dict, strict: bool = False) -> list[tuple[str, str, str]]:
    """Judge every K1 setting from an observation. Pure: no I/O. Each result is (name, PASS|FAIL|GAP|PENDING, detail).

    GAP is a named condition the pinned product cannot enforce (printed every time, never counted as a pass).
    PENDING is evidence that does not exist yet; `strict` turns it into FAIL."""
    out: list[tuple[str, str, str]] = []

    def add(name: str, ok: bool, detail: object) -> None:
        out.append((name, "PASS" if ok else "FAIL", str(detail)))

    health = obs.get("health", {})
    body = health.get("body") or {}
    add("server up on loopback", health.get("status") == 200 and body.get("app") == "openmausbot",
        f"version {body.get('version')} port {PORT}")
    add("pinned head, clean tree", obs.get("head") == PINNED_HEAD and not obs.get("dirty"),
        f"{obs.get('head')} dirty={bool(obs.get('dirty'))}")
    blist = obs.get("bots") or []                       # hidden bots count too: any extra bot fails the check
    names = sorted(b.get("name", "") for b in blist)
    add("exactly two bots", names == sorted(BOTS), ", ".join(names))
    for b in blist:
        n = b.get("name")
        add(f"{n}: approval ask", b.get("approvalMode") == "ask", f"approvalMode={b.get('approvalMode')}")
        add(f"{n}: sending on your behalf = ask", (b.get("outbound") or {}).get("policy") == "ask", f"outbound={b.get('outbound')}")
        add(f"{n}: computer control off", b.get("computer") in ("off", None) and not b.get("browser"),
            f"computer={b.get('computer')} browser={b.get('browser')}")
        sel = (b.get("modelSelection") or {}).get("instanceId")
        add(f"{n}: engine is claude", sel == "claude", f"instance={sel}")
        if n == "QA":
            deny = ((b.get("toolScope") or {}).get("deny")) or []
            want = [f"mcp:{SINK_SERVER}:{t}" for t in SEND_TOOLS]
            add("QA: every send tool denied", all(w in deny for w in want), json.dumps(deny))
    cfg = obs.get("config") or {}
    feats = cfg.get("features") or {}
    add("features off", all(not feats.get(k) for k in ("browser", "sharedComputers", "phonePush", "claudeUserMcp")), json.dumps(
        {k: feats.get(k) for k in ("browser", "sharedComputers", "phonePush", "claudeUserMcp")}))
    add("no managed Composio", not (cfg.get("composio") or {}).get("configured"), json.dumps(cfg.get("composio"))[:120])
    add("no Cloud or Boat", not (cfg.get("box") or {}).get("configured") and not (cfg.get("vps") or {}).get("configured")
        and not cfg.get("cloudStarter"), json.dumps({"box": cfg.get("box"), "vps": cfg.get("vps"), "cloudStarter": cfg.get("cloudStarter")}))
    disk = obs.get("disk") or {}
    insts = disk.get("instances") or {}
    on = sorted(k for k, v in insts.items() if v.get("enabled") is not False)
    add("engines enabled: claude only", on == ["claude"], ",".join(on))
    cmd = obs.get("cmd") or ""
    add("no --tunnel or --relay", "--tunnel" not in cmd and "--relay" not in cmd and "openmausbot.ts" in cmd, cmd.strip()[-120:])
    claude = insts.get("claude") or {}
    ccfg = claude.get("config") or {}
    add("engine CLI is the capped wrapper", ccfg.get("cli") == str(WRAPPER), ccfg.get("cli"))
    add("native tools read-only (no shell, no write)", ccfg.get("tools") == list(NATIVE_TOOLS), json.dumps(ccfg.get("tools")))
    ienv = claude.get("environment") or {}
    bad_env = sorted(k for k in ienv if k not in ALLOWED_INSTANCE_ENV or k.startswith(CREDENTIAL_PREFIXES))
    add("engine instance environment: only the four pilot variables, no billing variable", not bad_env, ",".join(bad_env) or "ok")
    others = sorted(k for k, v in insts.items() if k != "claude"
                    and any(str(x).startswith(CREDENTIAL_PREFIXES) for x in (v.get("environment") or {})))
    add("no other instance carries a billing variable", not others, ",".join(others) or "ok")
    cap_raw = ienv.get("ZS_PILOT_TOKEN_CAP", "0")
    cap_ok = cap_raw.isdigit() and 0 < int(cap_raw) <= MAX_TOKEN_CAP
    add("token cap configured and bounded", cap_ok, f"cap={cap_raw} max={MAX_TOKEN_CAP}")
    audit_path = ienv.get("ZS_PILOT_AUDIT")
    add("audit path is the pilot's", audit_path == str(AUDIT), audit_path)
    add("engine updater has nothing to update (no app-installed engine copy)", not obs.get("engines_dir"), str(DATA / "engines"))
    modes = obs.get("modes") or {}
    add("state files are owner-only", bool(modes) and all(m == "0o600" for m in modes.values()), json.dumps(modes))
    # MCP: exactly the inert sink, from this repo's script, in the registry (API) and in the config file.
    servers = obs.get("mcp_servers") or []
    sink_ok = (len(servers) == 1 and servers[0].get("name") == SINK_SERVER
               and servers[0].get("args") == [str(SINK_SCRIPT)]
               and str(servers[0].get("command", "")).rsplit("/", 1)[-1].startswith("python")
               and sorted(servers[0].get("envKeys") or []) == ["ZS_PILOT_SINK"])
    add("exactly one MCP server: the inert sink, its command, args and variables", sink_ok,
        json.dumps([{k: s.get(k) for k in ("name", "command", "args", "envKeys")} for s in servers])[:300])
    dmcp = disk.get("mcpServers") or {}
    dsink = dmcp.get(SINK_SERVER) or {}
    add("config file lists only the inert sink", list(dmcp) == [SINK_SERVER] and dsink.get("args") == [str(SINK_SCRIPT)]
        and sorted((dsink.get("env") or {})) == ["ZS_PILOT_SINK"], ",".join(dmcp))
    # Audit evidence: the configured wrapper must have run, and no row may show a credential reaching a child.
    rows = obs.get("audit_rows") or []
    ran = [r for r in rows if r.get("wrapper") == str(WRAPPER)]
    leaks = [r for r in rows if r.get("event") == "start" and (r.get("billing_vars_in_child_env") or r.get("settings_auth_names"))]
    add("no billing variable or credential setting in any child", not leaks, f"{len(rows)} audit rows, {len(leaks)} flagged")
    if ran:
        out.append(("wrapper execution evidence in the audit file", "PASS", f"{len(ran)} rows from {WRAPPER.name}"))
    else:
        out.append(("wrapper execution evidence in the audit file", "FAIL" if strict else "PENDING",
                    "no audit row from the configured wrapper yet (run `pilot.py apply`, which probes it)"))
    out.append(("analytics: opt-out before the UI loads", "GAP",
                "PostHog is client-side in the web UI and its opt-out lives in the browser's own storage for each origin "
                "(src/lib/analytics.ts, docs/analytics.md); the pinned server has no switch for it and the pin is not edited. "
                "Mitigation: nothing opens the UI unattended; the person turns Settings, General, Usage analytics off first"))
    return out


def check(quiet: bool = False, strict: bool = False) -> int:
    """Read the live server and judge each K1 setting. Prints one line per check. Exit 1 on any FAIL
    (and on PENDING when strict). GAP lines are printed every time and do not fail."""
    results = evaluate(observe(), strict=strict)
    bad = sum(1 for _, s, _ in results if s == "FAIL")
    pending = sum(1 for _, s, _ in results if s == "PENDING")
    gaps = sum(1 for _, s, _ in results if s == "GAP")
    if not quiet:
        for name, status, detail in results:
            print(f"{status:7} {name}  [{detail}]")
        passed = sum(1 for _, s, _ in results if s == "PASS")
        print(f"{passed} pass, {bad} fail, {pending} pending, {gaps} named gap of {len(results)} checks")
    return 1 if bad else 0


def apply() -> int:
    """Apply the team file and the send policy, register the sink, probe the wrapper, check, then open the route.
    One lock for the whole operation; only against a server this pilot started; nonzero on any failure."""
    with Lock():
        pid = running_pid()
        if not pid or not owns_port(pid):
            print("refusing to apply: the server on this port is not the pilot's own (start it with `pilot.py start`)")
            return 1
        cp = omb("team", "apply", str(HERE / "team.yaml"))
        print(cp.stdout.strip() or cp.stderr.strip())
        if cp.returncode != 0:
            return cp.returncode
        for b in bots():
            if b["name"] in BOTS:
                st, _ = api("PATCH", f"/api/bots/{b['id']}", {"outbound": {"policy": "ask"}})
                print(f"outbound ask for {b['name']}: http {st}")
                if st >= 300:
                    return 1
        st, body = api("GET", "/api/mcp/servers")
        have = {s.get("name") for s in (body.get("servers") or [])} if isinstance(body, dict) else set()
        if SINK_SERVER not in have:
            cfg = build_config()["mcpServers"][SINK_SERVER]
            st, body = api("POST", "/api/mcp/servers", {"name": SINK_SERVER, **cfg}, timeout=60)
            print(f"register {SINK_SERVER}: http {st} {json.dumps(body)[:200]}")
            if st >= 300:
                return 1
        ok, text = probe_wrapper()
        print(text)
        if not ok:
            return 1
        if check(strict=True) != 0:
            route_down()                      # a failed final check never leaves a route open
            print("final check failed: route closed, pilot not usable until it passes")
            return 1
        ok, text = route_up()
        print("route:", text)
        return 0 if ok else 1


def status() -> int:
    pid = running_pid()
    print(f"running pid={pid} {BASE}" if pid else "not running")
    return 0 if pid else 1


def main(argv: list[str]) -> int:
    private_dirs()
    cmds = {"config": lambda: (print(write_config()), 0)[1], "start": start, "stop": stop, "apply": apply,
            "check": lambda: check(strict="--strict" in argv[1:]), "status": status}
    if not argv or argv[0] not in cmds:
        print(__doc__)
        return 2
    return cmds[argv[0]]()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
