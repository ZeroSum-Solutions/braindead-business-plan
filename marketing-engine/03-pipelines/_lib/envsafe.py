"""Host policy and the cleaned child environment (HG4). Shared by the model adapter, the version
probes and doctor, so every subprocess the engine starts gets the same sanitised environment.

No import of the rest of the package: this module sits below `models`, `versions` and `doctor`.
"""
from __future__ import annotations

import os
import re
from urllib.parse import urlparse

HOST_DENY: frozenset[str] = frozenset({"api.anthropic.com", "api.openai.com"})
HOST_ALLOW: frozenset[str] = frozenset({
    # subscription CLIs (their own OAuth transport is the subscription lane)
    "claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    # loopback proxies: Claude 11455, Codex 11456, Gemini 11458; Ollama 11434
    "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434",
    # approved metered lane (billing-lanes.md): DeepSeek
    "api.deepseek.com",
})

_SECRET_NAME = re.compile(r"(API[_-]?KEY|AUTH[_-]?TOKEN|ACCESS[_-]?TOKEN|SECRET|PASSWORD|PASSWD|PRIVATE[_-]?KEY"
                          r"|(?:^|[_-])(?:TOKEN|KEY)(?:[_-]|$)|REFRESH|BEARER|CREDENTIAL)", re.I)
_BILLED_PREFIXES = ("ANTHROPIC_", "OPENAI_")
_BASE_URL_NAME = re.compile(r"(BASE[_-]?URL|API[_-]?URL|ENDPOINT|API[_-]?HOST)$", re.I)
_PROXY_NAME = re.compile(r"^(?:ALL|HTTPS?|FTP|SOCKS\d?|GRPC)_PROXY$", re.I)
_BILLED_KEY_NAMES = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "OPENAI_API_KEY", "OPENAI_ORG_ID",
                     "OPENAI_ADMIN_KEY")
def is_secret_name(name: str) -> bool:
    return bool(_SECRET_NAME.search(name.upper()))


QUIET_ENV = {"NO_COLOR": "1", "CI": "1", "DO_NOT_TRACK": "1", "HYPERFRAMES_NO_TELEMETRY": "1"}


def normalise_host(h: str) -> str:
    h = h.strip().lower()
    if "://" in h:
        u = urlparse(h)
        h = u.netloc or u.path
    return h.split("/")[0]


def host_problem(h: str) -> str | None:
    """None when the host is allowed, else the reason it is not."""
    n = normalise_host(h)
    bare = n.split(":")[0]
    for d in HOST_DENY:
        if bare == d or bare.endswith("." + d):
            return f"{d} is a billed API host and is denied"
    if n not in HOST_ALLOW:
        return f"{n} is not on the host allow-list"
    return None


def clean_env(parent: dict | None = None, *, keep: tuple[str, ...] = (), extra: dict | None = None) -> tuple[dict, dict]:
    """Return (child_env, env_report). `keep` names variables a lane needs (for example a vendor key
    that is approved for that backend only). Billed Anthropic and OpenAI keys are never kept.

    Removed: every variable whose name looks like a credential, every ANTHROPIC_* / OPENAI_* variable
    except a base URL that points at an allow-listed host, any other base-URL variable that points at
    a host that is not allow-listed, and any HTTP(S)/ALL/SOCKS proxy variable whose target is not
    allow-listed (an inherited proxy could carry the traffic anywhere). `report["endpoint_hosts"]` lists
    the base-URL hosts that survived, so the run row records the resolved endpoint."""
    parent = dict(os.environ if parent is None else parent)
    child: dict[str, str] = {}
    stripped = 0
    endpoints: list[str] = []
    parent_billed = any(parent.get(n) for n in _BILLED_KEY_NAMES)
    for name, val in parent.items():
        up = name.upper()
        if up in keep and up not in _BILLED_KEY_NAMES:
            child[name] = val
            continue
        if _SECRET_NAME.search(up) or up.startswith(_BILLED_PREFIXES) and not _BASE_URL_NAME.search(up):
            stripped += 1
            continue
        if (_BASE_URL_NAME.search(up) or _PROXY_NAME.match(up)) and val:
            if host_problem(val) is not None:
                stripped += 1
                continue
            if _BASE_URL_NAME.search(up):
                endpoints.append(normalise_host(val))
        child[name] = val
    child.setdefault("NO_COLOR", "1")
    for k, v in (extra or {}).items():
        child[k] = v
    billed_present = any(child.get(n) for n in _BILLED_KEY_NAMES)
    report = {"billed_keys_present": billed_present, "parent_had_billed_key": parent_billed,
              "stripped_count": stripped, "kept_vendor_keys": sorted(k for k in keep if k in child),
              "endpoint_hosts": sorted(set(endpoints))}
    return child, report


def tool_env(parent: dict | None = None) -> dict:
    """Environment for a non-model tool subprocess (version probes, ffmpeg, hyperframes render):
    the same sanitiser, no vendor keys kept, quiet flags added."""
    env, _ = clean_env(parent, extra=QUIET_ENV)
    return env
