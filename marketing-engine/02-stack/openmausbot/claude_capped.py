#!/usr/bin/env python3
"""A token-capped, audited stand-in for the `claude` command, used as the Claude engine's CLI in the pilot.

Why it exists: OpenMausBot 0.1.161 (open-source edition) has no per-run token cap. Its only budget is a
monthly dollar figure that needs an enterprise entitlement. The pilot needs a real cap, so the engine
instance points at this wrapper (`instances.claude.config.cli`). The wrapper:

  1. passes every call that is not a print-mode turn (`--version`, `--help`, auth probes) straight to the
     real `claude` with `os.execve`, with billing variables scrubbed;
  2. for a print-mode turn, first REFUSES to start when any effective settings hold a credential: the
     settings.json of the Claude config dir and every `--settings` value in the arguments (a file path or an
     inline JSON string; OpenMausBot writes the account's apiKeyHelper and auth keys into that file). An
     unreadable settings source is refused too (fail closed). Then it scrubs billing variables from the child
     environment (ANTHROPIC_API_KEY, ANTHROPIC_AUTH_TOKEN, OPENAI_API_KEY, OPENAI_BASE_URL and, before the
     proxy route below sets them again, ANTHROPIC_BASE_URL and ANTHROPIC_CUSTOM_HEADERS), sets
     CLAUDE_CODE_MAX_OUTPUT_TOKENS, routes the child through the loopback Claude proxy and runs the real `claude`;
  3. output formats. `stream-json` is metered live: the wrapper adds up tokens per assistant message (usage
     figures or, when they are placeholders, content length), and when the total reaches the cap it ends the
     child and writes one synthetic `result` event that says why (overshoot is at most one message, bounded by
     the reply cap). `json` and `text` (the engine's background and keep-warm calls) are rewritten to `json`,
     run under a wall-clock limit (ZS_PILOT_ONESHOT_SECONDS, default 120), metered from the final result and
     printed in the format asked for. Any other format is refused, so no print turn runs unmetered;
  4. appends audit rows to ZS_PILOT_AUDIT with the variable NAMES it saw (never values): start and end rows,
     or one `refused` row with the reasons.

Proxy route (HG4, K1 receipt d): the rubric allows zero connections to api.anthropic.com from the pilot, whatever the
login. Every print-turn child therefore starts with ANTHROPIC_BASE_URL set to the loopback Claude proxy
(http://127.0.0.1:11455, zs-anthropic-proxy, which answers on the Max subscription login) and the proxy's gate token in
ANTHROPIC_CUSTOM_HEADERS. That token is the proxy's own gate, not a billing key. It comes from ZS_PILOT_PROXY_KEY or,
when that is unset, from ZS Vault entry `zs_proxy_key` at the moment of the turn, and it never goes to the audit log,
the instance environment or a file. A base URL that is not loopback, or a token that cannot be read, REFUSES the turn
(exit 3): the child never falls back to a direct connection. Settings that carry their own ANTHROPIC_BASE_URL or
ANTHROPIC_CUSTOM_HEADERS are refused too, because settings override the process environment. No ANTHROPIC_API_KEY
or ANTHROPIC_AUTH_TOKEN exists in the child. The proxy itself spawns the subscription CLI; that hop is the proxy's.

Settings (environment of the OpenMausBot engine instance): ZS_PILOT_TOKEN_CAP (tokens per child, default
60000), ZS_PILOT_MAX_OUTPUT_TOKENS (per reply, default 8000), ZS_PILOT_AUDIT (jsonl path),
ZS_PILOT_REAL_CLAUDE (path of the real claude), ZS_PILOT_ONESHOT_SECONDS, ZS_PILOT_PROXY_URL (loopback only,
default http://127.0.0.1:11455), ZS_PILOT_PROXY_KEY (the proxy gate token; default: ZS Vault `zs_proxy_key`).
"""
from __future__ import annotations

import json
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

# Billing variables never reach a child. ROUTE_VARS are removed from the parent environment too, then set again by the
# wrapper alone, and only to the loopback proxy (`proxy_route`).
BILLING_VARS = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "OPENAI_API_KEY", "OPENAI_BASE_URL")
ROUTE_VARS = ("ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS")
SCRUB_VARS = BILLING_VARS + ROUTE_VARS
PROXY_URL = "http://127.0.0.1:11455"
PROXY_KEY_VAULT_ID = "zs_proxy_key"
LOOPBACK_HOSTS = ("127.0.0.1", "localhost", "::1")
CRED_PREFIXES = ("CLAUDE_CODE_OAUTH", "CLAUDE_CODE_API_KEY", "CLAUDE_CODE_USE_", "ANTHROPIC_API", "ANTHROPIC_AUTH",
                 "ANTHROPIC_CUSTOM_HEADERS", "OPENAI_")
CRED_SETTINGS_KEYS = ("apiKeyHelper", "awsAuthRefresh", "awsCredentialExport", "gcpAuthRefresh")
DEFAULT_CAP = 60000
DEFAULT_REPLY_CAP = 8000


def content_chars(content: object) -> int:
    """Characters of model output in one assistant event: text, thinking and tool-call input."""
    if isinstance(content, str):
        return len(content)
    total = 0
    for block in content if isinstance(content, list) else []:
        if not isinstance(block, dict):
            continue
        total += len(str(block.get("text") or "")) + len(str(block.get("thinking") or ""))
        if block.get("type") == "tool_use":
            total += len(json.dumps(block.get("input") or {}))
    return total


class TokenMeter:
    """Adds up tokens from stream-json events. Two sources, the larger wins per message:

    * the `usage` block. On a complete `assistant` event it is written when the message starts, so its output
      count is a placeholder (found in the pilot: 8000 tokens of output metered as 19). The engine also passes
      --include-partial-messages, so `stream_event` lines carry text deltas and a real `message_delta` count and
      the cap can fire mid-message. Fresh input comes from `message_start`.
    * the content itself, at 4 characters per token (a floor for English prose; code and numbers run higher).

    A message's usage repeats on each of its content blocks, so one id counts once. Cached input is not
    counted: it is a re-read, not new work (that is the stated meaning of the cap). The cap is checked per
    event; without partial messages a run overshoots by at most one message, which
    CLAUDE_CODE_MAX_OUTPUT_TOKENS bounds."""

    CHARS_PER_TOKEN = 4

    def __init__(self, cap: int) -> None:
        self.cap = cap
        self.per_message: dict[str, int] = {}
        self.chars: dict[str, int] = {}
        self.anonymous = 0
        self.session_id: str | None = None
        self.current: str | None = None
        self.streamed: set[str] = set()
        self.fresh: dict[str, int] = {}

    def _add(self, mid: str | None, chars: int = 0, usage_total: int = 0, fresh_input: int = 0) -> None:
        if mid is None:
            self.anonymous += max(usage_total, -(-chars // self.CHARS_PER_TOKEN))
            return
        self.chars[mid] = self.chars.get(mid, 0) + chars
        estimate = -(-self.chars[mid] // self.CHARS_PER_TOKEN) + fresh_input
        self.per_message[mid] = max(self.per_message.get(mid, 0), usage_total, estimate)

    def feed(self, event: dict) -> int:
        if event.get("session_id"):
            self.session_id = event["session_id"]
        kind = event.get("type")
        if kind == "stream_event":          # the engine passes --include-partial-messages: real-time figures
            return self._feed_stream(event.get("event") or {})
        if kind != "assistant":
            return self.total
        msg = event.get("message") or {}
        usage = msg.get("usage") or {}
        fresh = int(usage.get("input_tokens") or 0)
        mid = msg.get("id")
        if mid in self.streamed:            # already metered from its stream events
            self._add(mid, 0, int(usage.get("output_tokens") or 0) + fresh)
        else:
            self._add(mid, content_chars(msg.get("content")), int(usage.get("output_tokens") or 0) + fresh, fresh)
        return self.total

    def _feed_stream(self, ev: dict) -> int:
        t = ev.get("type")
        if t == "message_start":
            msg = ev.get("message") or {}
            self.current = msg.get("id")
            if self.current:
                self.streamed.add(self.current)
                fresh = int((msg.get("usage") or {}).get("input_tokens") or 0)
                self.fresh[self.current] = fresh
                self._add(self.current, 0, fresh, fresh)
        elif t == "content_block_delta" and self.current:
            d = ev.get("delta") or {}
            n = len(str(d.get("text") or "")) + len(str(d.get("thinking") or "")) + len(str(d.get("partial_json") or ""))
            self._add(self.current, n, 0, self.fresh.get(self.current, 0))
        elif t == "message_delta" and self.current:
            out = int((ev.get("usage") or {}).get("output_tokens") or 0)
            self._add(self.current, 0, out + self.fresh.get(self.current, 0))
        return self.total

    @property
    def total(self) -> int:
        return sum(self.per_message.values()) + self.anonymous

    @property
    def exceeded(self) -> bool:
        return self.total >= self.cap


def int_env(name: str, default: int, env: dict | None = None) -> int:
    raw = (env if env is not None else os.environ).get(name, "")
    try:
        value = int(raw)
    except ValueError:
        return default
    return value if value > 0 else default


def find_real_claude(env: dict | None = None) -> str:
    env = env if env is not None else os.environ
    explicit = env.get("ZS_PILOT_REAL_CLAUDE")
    if explicit and os.access(explicit, os.X_OK):
        return explicit
    me = Path(__file__).resolve()
    for d in (env.get("PATH") or "").split(os.pathsep):
        cand = Path(d) / "claude"
        if cand.exists() and os.access(cand, os.X_OK) and cand.resolve() != me:
            return str(cand)
    found = shutil.which("claude")
    if found and Path(found).resolve() != me:
        return found
    raise SystemExit("claude_capped: real claude not found (set ZS_PILOT_REAL_CLAUDE)")


def is_print_turn(argv: list[str]) -> bool:
    return any(a in ("-p", "--print") for a in argv)


def scrub(env: dict) -> tuple[dict, list[str]]:
    """The child's environment without billing variables, and the names that were present."""
    out = dict(env)
    seen = [k for k in SCRUB_VARS if k in out]
    for k in SCRUB_VARS:
        out.pop(k, None)
    return out, seen


def proxy_route(parent: dict) -> tuple[dict, list[str]]:
    """The variables that send a child through the loopback proxy, and the reasons it cannot be done. Fail closed:
    any reason means the turn is refused, never a direct connection. The proxy gate token is read here and goes
    nowhere but the child's environment (not the audit log, not a file)."""
    from urllib.parse import urlsplit
    url = (parent.get("ZS_PILOT_PROXY_URL") or PROXY_URL).strip()
    try:
        parts = urlsplit(url)
        host = parts.hostname or ""
        bad = parts.scheme != "http" or host not in LOOPBACK_HOSTS or bool(parts.username or parts.password)
    except ValueError:
        bad = True
    if bad:
        return {}, ["proxy route: base URL is not a plain http loopback address"]
    key = (parent.get("ZS_PILOT_PROXY_KEY") or "").strip()
    if not key:
        keep = ("HOME", "PATH", "USER", "LOGNAME", "TMPDIR", "SHELL")
        try:
            cp = subprocess.run(["zsvault", "get", PROXY_KEY_VAULT_ID], capture_output=True, text=True, timeout=30,
                                stdin=subprocess.DEVNULL, env={k: v for k, v in parent.items() if k in keep})
            key = cp.stdout.strip() if cp.returncode == 0 else ""
        except (OSError, subprocess.SubprocessError):
            key = ""
    if not key or "\n" in key or "\r" in key:
        return {}, ["proxy route: the proxy gate token could not be read (ZS Vault entry zs_proxy_key)"]
    return {"ANTHROPIC_BASE_URL": url.rstrip("/"), "ANTHROPIC_CUSTOM_HEADERS": f"x-api-key: {key}",
            "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_TELEMETRY": "1",
            "DISABLE_ERROR_REPORTING": "1", "DISABLE_AUTOUPDATER": "1",
            "ENABLE_CLAUDEAI_MCP_SERVERS": "false"}, []


def credential_names(data: object) -> list[str]:
    """Names (never values) of credential fields in one parsed settings object: the auth keys that
    OpenMausBot's readClaudeAuthSettings copies, plus the helper commands the CLI would run to get a key."""
    if not isinstance(data, dict):
        return ["settings_not_an_object"]
    section = data.get("env")
    names = [str(k) for k in (section if isinstance(section, dict) else {})
             if k in SCRUB_VARS or str(k).startswith(CRED_PREFIXES)]
    for key in CRED_SETTINGS_KEYS:
        if isinstance(data.get(key), str) and data[key].strip():
            names.append(key)
    return sorted(set(names))


def settings_values(argv: list[str]) -> list[str]:
    """Every `--settings` value in the arguments (`--settings X` and `--settings=X`)."""
    out: list[str] = []
    for i, a in enumerate(argv):
        if a == "--settings" and i + 1 < len(argv):
            out.append(argv[i + 1])
        elif a.startswith("--settings="):
            out.append(a.split("=", 1)[1])
    return out


def settings_auth_names(env: dict, argv: list[str] | None = None) -> list[str]:
    """Credential names in the effective settings of a turn: the config dir's settings.json and each
    `--settings` file or inline JSON. A settings source that exists but cannot be read or parsed is reported as
    `unreadable:<where>` so the wrapper refuses (fail closed)."""
    base = Path(env.get("CLAUDE_CONFIG_DIR") or Path(env.get("HOME", str(Path.home()))) / ".claude")
    names: list[str] = []
    cfg = base / "settings.json"
    if cfg.exists():
        try:
            names += credential_names(json.loads(cfg.read_text()))
        except (OSError, ValueError):
            names.append("unreadable:config-dir-settings")
    for value in settings_values(argv or []):
        raw = value
        if not value.lstrip().startswith("{"):
            try:
                raw = Path(value).read_text()
            except OSError:
                names.append("unreadable:--settings-file")
                continue
        try:
            names += credential_names(json.loads(raw))
        except ValueError:
            names.append("unreadable:--settings-json")
    return sorted(set(names))


def output_format(argv: list[str]) -> str:
    for i, a in enumerate(argv):
        if a == "--output-format" and i + 1 < len(argv):
            return argv[i + 1]
        if a.startswith("--output-format="):
            return a.split("=", 1)[1]
    return "text"


def with_output_format(argv: list[str], fmt: str) -> list[str]:
    """The arguments with the output format replaced (or added) by `fmt`."""
    out: list[str] = []
    skip = False
    for a in argv:
        if skip:
            skip = False
            continue
        if a == "--output-format":
            skip = True
            continue
        if a.startswith("--output-format="):
            continue
        out.append(a)
    return [*out, "--output-format", fmt]


def decide(argv: list[str], env: dict) -> dict:
    """Pure policy for one print turn: {"action": "run"|"refuse", "mode", "argv", "reasons", ...}.

    Mode `stream` is metered live; `oneshot` covers `json` and `text`, which run as `json` and are metered from
    the final result. Credential-bearing settings or any other output format refuse the turn before a child
    exists."""
    reasons: list[str] = []
    creds = settings_auth_names(env, argv)
    if creds:
        reasons.append("credential settings: " + ", ".join(creds))
    fmt = output_format(argv)
    if fmt == "stream-json":
        mode, run_argv = "stream", list(argv)
    elif fmt in ("json", "text"):
        mode, run_argv = "oneshot", with_output_format(argv, "json")
    else:
        mode, run_argv = "refused", list(argv)
        reasons.append(f"unsupported output format: {fmt}")
    return {"action": "refuse" if reasons else "run", "mode": mode, "argv": run_argv, "reasons": reasons,
            "format": fmt, "settings_auth_names": creds}


def usage_total(result: dict) -> int:
    """Tokens of a final `json` result: fresh input plus output (cached reads are not new work)."""
    u = result.get("usage") or {}
    return int(u.get("input_tokens") or 0) + int(u.get("output_tokens") or 0)


def audit(path: str | None, row: dict) -> None:
    if not path:
        return
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with p.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(row) + "\n")


def cap_event(meter: TokenMeter) -> str:
    return json.dumps({
        "type": "result", "subtype": "error_during_execution", "is_error": True,
        "result": f"Stopped by the pilot token cap: {meter.total} of {meter.cap} tokens used.",
        "session_id": meter.session_id, "pilot_cap": {"cap": meter.cap, "used": meter.total},
    })


def refusal_event(reasons: list[str], fmt: str) -> str:
    text = "Refused by the pilot wrapper: " + "; ".join(reasons)
    if fmt == "text":
        return text
    return json.dumps({"type": "result", "subtype": "error_during_execution", "is_error": True, "result": text,
                       "pilot_refused": reasons})


def now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")


def run_oneshot(real: str, argv: list[str], env: dict, fmt: str, cap: int, timeout: int, audit_path: str | None,
                start_row: dict) -> int:
    """json and text print turns: one child, one result, a wall-clock limit, metered from the result."""
    child = subprocess.Popen([real, *argv], env=env, stdout=subprocess.PIPE, text=True, start_new_session=True)
    audit(audit_path, {**start_row, "child_pid": child.pid})
    timed_out = False
    try:
        out, _ = child.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        try:
            os.killpg(child.pid, signal.SIGKILL)
        except OSError:
            child.kill()
        out, _ = child.communicate()
    tokens, parsed = 0, None
    try:
        parsed = json.loads(out)
        tokens = usage_total(parsed) if isinstance(parsed, dict) else 0
    except ValueError:
        pass
    over = tokens >= cap
    audit(audit_path, {"event": "end", "at": now(), "child_pid": child.pid, "tokens": tokens, "cap": cap,
                       "cap_fired": over, "timed_out": timed_out, "child_exit": child.returncode, "mode": "oneshot"})
    if timed_out:
        sys.stdout.write(refusal_event([f"one-shot call over {timeout}s"], fmt) + "\n")
        return 2
    if fmt == "text" and isinstance(parsed, dict):
        sys.stdout.write(str(parsed.get("result") or "") + "\n")
    else:
        sys.stdout.write(out)
    return 2 if over else child.returncode


def main(argv: list[str]) -> int:
    os.umask(0o077)
    real = find_real_claude()
    env, seen = scrub(dict(os.environ))
    if not is_print_turn(argv):
        os.execve(real, [real, *argv], env)   # version and auth probes: same scrubbed environment, no meter
    audit_path = os.environ.get("ZS_PILOT_AUDIT")
    plan = decide(argv, env)
    route: dict = {}
    if plan["action"] == "run":
        route, route_reasons = proxy_route(env)
        if route_reasons:
            plan = {**plan, "action": "refuse", "reasons": [*plan["reasons"], *route_reasons]}
    if plan["action"] == "refuse":
        audit(audit_path, {"event": "refused", "at": now(), "wrapper_pid": os.getpid(), "reasons": plan["reasons"],
                           "wrapper": str(Path(__file__).resolve()), "settings_auth_names": plan["settings_auth_names"], "output_format": plan["format"],
                           "billing_vars_in_parent_env": seen})
        sys.stdout.write(refusal_event(plan["reasons"], plan["format"]) + "\n")
        sys.stdout.flush()
        return 3
    argv = plan["argv"]
    env.update(route)
    cap = int_env("ZS_PILOT_TOKEN_CAP", DEFAULT_CAP)
    env["CLAUDE_CODE_MAX_OUTPUT_TOKENS"] = str(int_env("ZS_PILOT_MAX_OUTPUT_TOKENS", DEFAULT_REPLY_CAP))
    start_row = {"event": "start", "at": now(), "wrapper": str(Path(__file__).resolve()), "wrapper_pid": os.getpid(), "cap": cap,
                 "reply_cap": env["CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "mode": plan["mode"],
                 "claude_config_dir": env.get("CLAUDE_CONFIG_DIR"), "home": env.get("HOME"),
                 "claude_var_names": sorted(k for k in env if k.startswith(("CLAUDE", "ANTHROPIC"))),
                 "billing_vars_in_parent_env": seen,
                 "billing_vars_in_child_env": sorted(k for k in env if k in BILLING_VARS),
                 "route_vars_in_child_env": sorted(k for k in env if k in ROUTE_VARS),
                 "route_base_url": env.get("ANTHROPIC_BASE_URL"),
                 "settings_auth_names": plan["settings_auth_names"], "output_format": plan["format"]}
    if plan["mode"] == "oneshot":
        return run_oneshot(real, argv, env, plan["format"], cap, int_env("ZS_PILOT_ONESHOT_SECONDS", 120),
                           audit_path, start_row)
    child = subprocess.Popen([real, *argv], env=env, stdout=subprocess.PIPE, text=True, bufsize=1)
    audit(audit_path, {**start_row, "child_pid": child.pid})
    meter = TokenMeter(cap)
    capped = False

    def stop(*_a) -> None:
        if child.poll() is None:
            child.terminate()

    signal.signal(signal.SIGTERM, stop)
    assert child.stdout is not None
    for line in child.stdout:
        sys.stdout.write(line)
        sys.stdout.flush()
        try:
            meter.feed(json.loads(line))
        except ValueError:
            continue
        if meter.exceeded and not capped:
            capped = True
            child.terminate()
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                child.kill()
            sys.stdout.write(cap_event(meter) + "\n")
            sys.stdout.flush()
            break
    rc = child.wait()
    audit(audit_path, {"event": "end", "at": now(), "child_pid": child.pid, "tokens": meter.total, "cap": cap,
                       "cap_fired": capped, "child_exit": rc, "mode": "stream"})
    return 2 if capped else rc


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
