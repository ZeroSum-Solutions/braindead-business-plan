"""The one model adapter (SPEC 6, HG4).

Rules this module enforces
  * Models are reached only through subscription CLIs or approved lanes: `claude -p`, `codex exec`,
    `agy -p`, `grok-subscription -p`, `codex-deepseek exec`, and the Jev MCP tool (logged here with
    `record_external_call`). No HTTP client lives here.
  * A host allow-list with a deny list that wins. `api.anthropic.com` and `api.openai.com` are denied.
  * Banned model ids never run and never appear in a manifest: fable-5-1, deepseek-v4-pro, gpt-6-terra.
  * The child environment is cleaned: every API key, auth token, secret and password variable is
    removed (billed Anthropic and OpenAI keys above all), and a base-URL variable that points at a
    denied host is removed. The run row carries `env_report` (booleans and counts, never values).
  * The prompt goes to the child on stdin. The run row stores its SHA-256 and length, never the text.
  * `extra_args` is an allow-list per backend (flags and values). Transport and provider overrides
    (`-c`, `--config`, `--base-url`, `--profile`, ...) are refused. The Codex config file is read and the
    active provider's endpoint must be allow-listed. Inherited proxy variables are stripped.
  * A metered backend (DeepSeek) runs only after `budget.record` has reserved the spend.
  * Child stderr is redacted (secret patterns, assigned secrets, secret values, echoed prompt text)
    before it reaches a run row.
  * `extra_args` is an allow-list per backend (flags and values). Transport and provider overrides
    (`-c`, `--config`, `--base-url`, `--profile`, ...) are refused. The Codex config file is read and the
    active provider's endpoint must be allow-listed. Inherited proxy variables are stripped.
  * A metered backend (DeepSeek) runs only after `budget.record` has reserved the spend.
  * Child stderr is redacted (secret patterns, assigned secrets, env secret values, echoed prompt text)
    before it reaches a run row.
  * Every call writes a `model_call` row to data/runs.jsonl with `hosts`, `models` and `env_report`.
"""
from __future__ import annotations

import hashlib
import shutil
import subprocess
import time
from dataclasses import dataclass, field
from typing import Callable

from . import envsafe, runlog, secrets_scan
from .data import Store, default_store

BANNED_MODELS: tuple[str, ...] = ("fable-5-1", "deepseek-v4-pro", "gpt-6-terra")

# Hosts, the deny list and the environment sanitiser live in envsafe so version probes and doctor
# share them. Re-exported here: `models.host_problem` and `models.clean_env` stay the public names.
HOST_DENY = envsafe.HOST_DENY
HOST_ALLOW = envsafe.HOST_ALLOW
METERED_HOSTS: frozenset[str] = frozenset({"api.deepseek.com"})
normalise_host = envsafe.normalise_host
host_problem = envsafe.host_problem
clean_env = envsafe.clean_env

# Step-down on failure (AGENTS.md): Fable 5.2 -> Opus 5.6 -> Sonnet 5.6 -> Haiku 5.5.
STEP_DOWN: dict[str, str] = {
    "claude-fable-5-2": "claude-opus-5-6",
    "claude-opus-5-6": "claude-sonnet-5-6",
    "claude-sonnet-5-6": "claude-haiku-5-5",
    # Still called by the calibrated judges, which stay on 5.5 until they are recalibrated.
    "claude-opus-5-5": "claude-sonnet-5-5",
    "claude-sonnet-5-5": "claude-haiku-5-5",
}


class ModelPolicyError(RuntimeError):
    """A call was refused by policy (banned model, denied host, unapproved argument, no spend reservation)."""


def banned(model: str | None) -> bool:
    return bool(model) and any(b in str(model) for b in BANNED_MODELS)


def assert_host_ok(h: str) -> None:
    why = host_problem(h)
    if why:
        raise ModelPolicyError(why)


def assert_model_ok(model: str | None) -> None:
    if banned(model):
        raise ModelPolicyError(f"model id {model!r} is banned (SPEC 6)")


# ---- backends ---------------------------------------------------------------------------------
# Allowed extra flags per backend: flag -> (number of values, allowed values or None for any value).
# Anything else (and every transport or provider override) is refused.
FLAGS_NONE: dict = {}
FLAGS_CLAUDE = {"--max-turns": (1, None), "--append-system-prompt": (1, None), "--disallowedTools": (1, None)}
FLAGS_CODEX = {"--sandbox": (1, frozenset({"read-only"})), "--json": (0, None)}

DENIED_FLAG_HINTS = ("-c", "--config", "--profile", "--base-url", "--api-base", "--endpoint", "--provider",
                     "--oss", "--local-provider", "--proxy", "--host", "--url")


@dataclass(frozen=True)
class Backend:
    name: str
    exe: str
    host: str
    default_model: str
    build: Callable[[str, list[str]], list[str]]    # (model, extra_args) -> argv (prompt goes on stdin)
    keep_env: tuple[str, ...] = ()
    note: str = ""
    metered: bool = False                            # needs a spend reservation before it runs
    flags: dict = field(default_factory=dict)        # allowed extra flags
    codex_config: bool = False                       # the Codex config file selects the endpoint


def check_extra_args(be: Backend, extra: list[str]) -> list[str]:
    """Validate `extra_args` against the backend's allow-list. Returns the arguments unchanged."""
    out: list[str] = []
    i = 0
    while i < len(extra):
        a = extra[i]
        if not isinstance(a, str):
            raise ModelPolicyError("extra_args must be strings")
        if any(d in a for d in HOST_DENY) or banned(a):
            raise ModelPolicyError(f"argument {a!r} names a denied host or banned model")
        if not a.startswith("-"):
            raise ModelPolicyError(f"argument {a!r} is not a flag the {be.name} backend allows")
        name = a.split("=", 1)[0]
        spec = be.flags.get(name)
        if spec is None or "=" in a:
            hint = " (a transport or provider override)" if name in DENIED_FLAG_HINTS else ""
            raise ModelPolicyError(f"flag {a!r} is not on the {be.name} allow-list{hint}; allowed: {sorted(be.flags)}")
        n, allowed = spec
        vals = extra[i + 1:i + 1 + n]
        if len(vals) != n:
            raise ModelPolicyError(f"flag {name} needs {n} value(s)")
        for v in vals:
            if not isinstance(v, str):
                raise ModelPolicyError(f"value {v!r} for {name} is not allowed")
            if allowed is not None and v not in allowed:
                raise ModelPolicyError(f"value {v!r} for {name} is not one of {sorted(allowed)}")
            if any(d in v for d in HOST_DENY) or banned(v):
                raise ModelPolicyError(f"argument {v!r} names a denied host or banned model")
        out.extend([a, *vals])
        i += 1 + n
    return out


def codex_endpoint_problem(child_env: dict) -> tuple[str | None, list[str]]:
    """Read the Codex config the child will use and audit the endpoint it resolves to.
    Returns (problem or None, endpoint hosts). Built-in OpenAI via ChatGPT OAuth has no base_url and
    passes; a selected provider with a base_url must be allow-listed. Config keys that move the
    ChatGPT or OpenAI base URL are checked too."""
    import tomllib
    from pathlib import Path
    home = Path(child_env.get("CODEX_HOME") or Path.home() / ".codex")
    cfg_path = home / "config.toml"
    if not cfg_path.is_file():
        return None, []
    try:
        cfg = tomllib.loads(cfg_path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        return f"cannot audit {cfg_path.name}: {type(exc).__name__}", []
    hosts: list[str] = []
    for key in ("openai_base_url", "chatgpt_base_url"):
        v = cfg.get(key)
        if isinstance(v, str) and v:
            why = host_problem(v)
            if why:
                return f"{key} in the Codex config: {why}", hosts
            hosts.append(normalise_host(v))
    prof = cfg.get("profile")
    provider = cfg.get("model_provider")
    if isinstance(prof, str) and isinstance(cfg.get("profiles", {}).get(prof), dict):
        provider = cfg["profiles"][prof].get("model_provider", provider)
    if isinstance(provider, str) and provider != "openai":
        prov = cfg.get("model_providers", {}).get(provider)
        if not isinstance(prov, dict) or not prov.get("base_url"):
            return f"Codex config selects provider {provider!r} that has no auditable base_url", hosts
        why = host_problem(prov["base_url"])
        if why:
            return f"Codex provider {provider!r}: {why}", hosts
        hosts.append(normalise_host(prov["base_url"]))
    return None, hosts


def _claude(model: str, extra: list[str]) -> list[str]:
    return ["claude", "-p", "--model", model, "--output-format", "text", "--no-session-persistence", *extra]


def _codex(model: str, extra: list[str]) -> list[str]:
    return ["codex", "exec", "--skip-git-repo-check", "--ephemeral", "-m", model, *extra, "-"]


def _agy(model: str, extra: list[str]) -> list[str]:
    return ["agy", "-p", "--model", model, *extra]


def _grok(model: str, extra: list[str]) -> list[str]:
    return ["grok-subscription", "-p", *extra]


def _deepseek(model: str, extra: list[str]) -> list[str]:
    return ["codex-deepseek", "exec", "-m", model, *extra, "-"]


BACKENDS: dict[str, Backend] = {
    "claude": Backend("claude", "claude", "claude-cli-oauth", "claude-sonnet-5-6", _claude,
                      keep_env=("CLAUDE_CODE_OAUTH_TOKEN",), note="Max OAuth subscription", flags=FLAGS_CLAUDE),
    "codex": Backend("codex", "codex", "codex-cli-oauth", "gpt-6.1-sol", _codex,
                     note="ChatGPT/Codex OAuth; stdin is the prompt, never a bare terminal",
                     flags=FLAGS_CODEX, codex_config=True),
    "agy": Backend("agy", "agy", "agy-cli", "gemini-4-neon-medium", _agy, note="Antigravity subscription",
                   flags=FLAGS_NONE),
    "grok": Backend("grok", "grok-subscription", "grok-subscription", "grok-4.7", _grok,
                    note="SuperGrok subscription wrapper", flags=FLAGS_NONE),
    "deepseek": Backend("deepseek", "codex-deepseek", "api.deepseek.com", "deepseek-flash", _deepseek,
                        keep_env=("DEEPSEEK_API_KEY",), note="approved metered lane; key via zsvault run",
                        metered=True, flags={"--sandbox": (1, frozenset({"read-only"}))}),
}


@dataclass
class ModelResult:
    ok: bool
    text: str
    backend: str
    model: str
    host: str
    exit_code: int | None
    duration_s: float
    run_id: str
    error: str | None = None
    row_id: str | None = None
    env_report: dict = field(default_factory=dict)


Runner = Callable[[list[str], str, dict, float], tuple[int, str, str]]


def _subprocess_runner(argv: list[str], stdin_text: str, child_env: dict, timeout: float) -> tuple[int, str, str]:
    p = subprocess.run(argv, input=stdin_text, capture_output=True, text=True, env=child_env, timeout=timeout,
                       check=False)
    return p.returncode, p.stdout, p.stderr


def _secret_values(child_env: dict) -> list[str]:
    """Values of credential-looking variables in a child environment: scrubbed from logged errors."""
    vals = []
    for k, v in child_env.items():
        if envsafe.is_secret_name(k) and isinstance(v, str) and len(v) >= 6:
            vals.append(v)
    return vals


def _reserve_spend(label: str, spend_usd: float | None, *, run_id: str, pipeline: str, step: str,
                   model: str, approved_ref: str | None, rehearsal: bool, store: Store) -> None:
    """A metered call runs only after the spend row exists (budget.check passes inside budget.record)."""
    from . import budget
    if spend_usd is None or spend_usd <= 0:
        raise ModelPolicyError(f"{label} is a metered lane: pass `spend_usd` (an estimate above 0) so the "
                               "spend is checked against 02-stack/budget.json and recorded first")
    try:
        budget.record("deepseek", "usd", float(spend_usd), purpose=f"{pipeline}:{step}", model=model,
                      run_id=run_id, approved_ref=approved_ref, rehearsal=rehearsal, store=store,
                      idempotency_key=f"{run_id}:{step}:spend")
    except budget.SpendRefused as exc:
        raise ModelPolicyError(f"spend refused: {exc}") from None


def call_model(backend: str, prompt: str, *, model: str | None = None, pipeline: str = "adapter",
               step: str = "call", timeout: float = 300.0, rehearsal: bool = False,
               store: Store | None = None, extra_args: list[str] | None = None,
               handle: runlog.RunHandle | None = None, runner: Runner | None = None,
               parent_env: dict | None = None, spend_usd: float | None = None,
               approved_ref: str | None = None) -> ModelResult:
    """Run one model call and log it. Raises ModelPolicyError before anything runs when policy refuses."""
    be = BACKENDS.get(backend)
    if be is None:
        raise ModelPolicyError(f"unknown backend {backend!r}; known: {sorted(BACKENDS)}")
    model = model or be.default_model
    assert_model_ok(model)
    extra = check_extra_args(be, list(extra_args or []))
    assert_host_ok(be.host)
    if runner is None and shutil.which(be.exe) is None:
        raise ModelPolicyError(f"{be.exe} is not installed or not on PATH")
    argv = be.build(model, extra)
    child, env_report = clean_env(parent_env, keep=be.keep_env)
    if env_report["billed_keys_present"]:
        raise ModelPolicyError("a billed API key survived env cleaning; refusing to run")
    hosts = [be.host, *env_report.get("endpoint_hosts", [])]
    if be.codex_config:
        why, cfg_hosts = codex_endpoint_problem(child)
        if why:
            raise ModelPolicyError(why)
        hosts += cfg_hosts
    for h_ in hosts:
        assert_host_ok(h_)
    store = store or default_store()
    run_id = handle.run_id if handle else runlog.new_run_id(pipeline)
    if be.metered:
        _reserve_spend(be.name, spend_usd, run_id=run_id, pipeline=pipeline, step=step, model=model,
                       approved_ref=approved_ref, rehearsal=rehearsal, store=store)
    own = handle is None
    h = handle or runlog.begin(pipeline, step, run_id=run_id, store=store, rehearsal=rehearsal)
    t0 = time.monotonic()
    err: str | None = None
    rc: int | None = None
    out = ""
    secrets_ = _secret_values(child)
    try:
        rc, out, serr = (runner or _subprocess_runner)(argv, prompt, child, timeout)
        if rc != 0:
            err = f"exit {rc}: " + secrets_scan.redact(serr.strip(), secrets=secrets_, prompt=prompt)[-300:]
    except subprocess.TimeoutExpired:
        err = f"timeout after {timeout}s"
    except OSError as exc:
        err = secrets_scan.redact(f"{type(exc).__name__}: {exc}", secrets=secrets_, prompt=prompt)[:300]
    dur = round(time.monotonic() - t0, 3)
    ok = err is None
    row = h.model_call(
        models=[model], hosts=hosts, env_report=env_report, status="ok" if ok else "failed",
        exit_code=rc, duration_s=dur, error=err,
        data={"backend": backend,
              "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(), "prompt_chars": len(prompt),
              "output_sha256": hashlib.sha256(out.encode("utf-8")).hexdigest(), "output_chars": len(out)},
    )
    if own:
        h.end("ok" if ok else "failed", error=err, exit_code=rc)
    return ModelResult(ok, out, backend, model, be.host, rc, dur, h.run_id, err, row.get("id"), env_report)


def record_external_call(*, host: str, model: str, pipeline: str, step: str, prompt: str = "",
                         ok: bool = True, error: str | None = None, rehearsal: bool = False,
                         store: Store | None = None, handle: runlog.RunHandle | None = None,
                         spend_usd: float | None = None, approved_ref: str | None = None,
                         env_report: dict | None = None) -> dict:
    """Log a call made outside this adapter (the Jev MCP tool, a browser-driven engine). The host must
    be allow-listed and the model must not be banned, exactly as for a call made here. A call to a
    metered host needs `spend_usd`, which is checked and recorded like any other spend."""
    assert_host_ok(host)
    assert_model_ok(model)
    store = store or default_store()
    run_id = handle.run_id if handle else runlog.new_run_id(pipeline)
    if normalise_host(host) in METERED_HOSTS:
        _reserve_spend(host, spend_usd, run_id=run_id, pipeline=pipeline, step=step, model=model,
                       approved_ref=approved_ref, rehearsal=rehearsal, store=store)
    own = handle is None
    h = handle or runlog.begin(pipeline, step, run_id=run_id, store=store, rehearsal=rehearsal)
    safe_err = secrets_scan.redact(error or "", prompt=prompt) or None
    row = h.model_call(models=[model], hosts=[host],
                       env_report={**(env_report or {"billed_keys_present": False}), "external": True},
                       status="ok" if ok else "failed", error=safe_err,
                       data={"backend": "external", "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
                             "prompt_chars": len(prompt)})
    if own:
        h.end("ok" if ok else "failed", error=safe_err)
    return row


def describe() -> dict:
    return {
        "backends": {n: {"exe": b.exe, "host": b.host, "default_model": b.default_model,
                         "installed": shutil.which(b.exe) is not None, "note": b.note}
                     for n, b in BACKENDS.items()},
        "host_allow": sorted(HOST_ALLOW), "host_deny": sorted(HOST_DENY),
        "banned_models": list(BANNED_MODELS), "step_down": STEP_DOWN,
    }
