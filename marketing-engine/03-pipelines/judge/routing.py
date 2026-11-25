"""Model routing check (SPEC 3.2 and 3.3, STACK.md).

`04-agents/routing.json` is the one machine-readable source. `check()` rejects banned model ids and hosts,
requires a fallback (or an explicit "none" for a leaf) on every model, checks the step-down chain and that
every role names known models. `render_md()` writes `04-agents/ROUTING.md` from the same file so the human
copy cannot drift; `check()` fails when the copy is stale.
"""
from __future__ import annotations

import json
from pathlib import Path

from _lib.atomic import atomic_write_text

from judge import core

BANNED_IDS = ("fable-5-1", "deepseek-v4-pro", "gpt-6-terra")
DENIED_HOSTS = ("api.anthropic.com", "api.openai.com")
REQUIRED_MODELS = ("fable-5.2", "opus-5.5", "sonnet-5.5", "haiku-5.5", "sol-6.1", "carbon-4", "grok", "jev",
                   "deepseek-flash")
REQUIRED_ROLES = ("inbox-router", "intel-scout", "story-miner", "planner", "idea-judge", "scriptwriter", "mentor",
                  "editor", "motion-designer", "product-filmmaker", "aeo-writer", "email-writer", "qc-inspector",
                  "judge-panel", "gatekeeper", "analyst", "auditor")
LEAVES = ("haiku-5.5", "whisper-local", "grok-bot", "higgsfield", "code")   # may have no fallback
EFFORT_RULES = {"fable-5.2": "high", "sol-6.1": "xhigh", "opus-5.5": "medium", "astra-6.2": "xhigh",
                "deepseek-flash": "high"}


def routing_path() -> Path:
    return core.root() / "04-agents" / "routing.json"


def md_path() -> Path:
    return core.root() / "04-agents" / "ROUTING.md"


def load(path: Path | None = None) -> dict:
    return json.loads((path or routing_path()).read_text("utf-8"))


def _strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from _strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from _strings(v)


def _hostname(value: str) -> str:
    """Lower-case host of a bare host name or a URL, so API.OPENAI.COM and https://api.openai.com/v1 both match."""
    from urllib.parse import urlsplit
    v = str(value).strip().lower()
    return (urlsplit(v if "//" in v else "//" + v).hostname or v)


def problems_for(doc: dict) -> list[str]:
    out: list[str] = []
    models = doc.get("models", {})
    roles = doc.get("roles", {})
    tools = set(doc.get("fallback_tools", {}))
    for m in REQUIRED_MODELS:
        if m not in models:
            out.append(f"required model missing: {m}")
    for r in REQUIRED_ROLES:
        if r not in roles:
            out.append(f"required role missing: {r}")
    for key, m in models.items():
        mid = str(m.get("model_id", ""))
        host = str(m.get("host", ""))
        for b in BANNED_IDS:
            if b in mid.lower() or b == key:
                out.append(f"{key}: banned model id {b}")
        for h in DENIED_HOSTS:
            if h in _hostname(host):
                out.append(f"{key}: banned host {h}")
        if m.get("status") not in ("active", "inactive", "on_request"):
            out.append(f"{key}: status must be active, inactive or on_request")
        if "fallback" not in m:
            out.append(f"{key}: no fallback list (use [] only for a leaf)")
        elif not m["fallback"] and key not in LEAVES and m.get("status") == "active":
            out.append(f"{key}: empty fallback on a model that is not a leaf")
        for fb in m.get("fallback", []):
            if fb not in models and fb not in tools:
                out.append(f"{key}: fallback {fb} is not a known model or tool")
            if fb == key:
                out.append(f"{key}: falls back to itself")
        want = EFFORT_RULES.get(key)
        if want and m.get("effort") != want:
            out.append(f"{key}: effort must be {want}, found {m.get('effort')}")
        if m.get("backend") not in ("claude", "codex", "agy", "grok", "deepseek", "jev-mcp", "local", "external"):
            out.append(f"{key}: unknown backend {m.get('backend')}")
    # fallback cycles
    for key in models:
        seen, frontier = set(), list(models[key].get("fallback", []))
        while frontier:
            n = frontier.pop()
            if n == key:
                out.append(f"{key}: fallback cycle")
                break
            if n in seen or n not in models:
                continue
            seen.add(n)
            frontier += models[n].get("fallback", [])
    chain = doc.get("step_down", {}).get("chain", [])
    if chain != ["fable-5.2", "opus-5.5", "sonnet-5.5"]:
        out.append(f"step_down chain must be fable-5.2, opus-5.5, sonnet-5.5; found {chain}")
    for a, b in zip(chain, chain[1:]):
        if b not in models.get(a, {}).get("fallback", []):
            out.append(f"step-down {a} -> {b} is not in {a}'s fallback list")
    for rk, r in roles.items():
        if not r.get("models"):
            out.append(f"role {rk}: no models")
        for m in r.get("models", []):
            if m not in models:
                out.append(f"role {rk}: unknown model {m}")
    b = doc.get("billing", {})
    if sorted(b.get("denied_hosts", [])) != sorted(DENIED_HOSTS):
        out.append("billing.denied_hosts must be exactly api.anthropic.com and api.openai.com")
    if sorted(b.get("banned_model_ids", [])) != sorted(BANNED_IDS):
        out.append("billing.banned_model_ids must be exactly fable-5-1, deepseek-v4-pro, gpt-6-terra")
    jp = doc.get("judge_panel", {})
    fams = {v["family"] for v in jp.get("scoring_judges", {}).values()}
    if len(fams) < core.PASS_RULE["min_families"]:
        out.append(f"judge panel names {len(fams)} families; need at least {core.PASS_RULE['min_families']}")
    for jn, jv in jp.get("scoring_judges", {}).items():
        if jv["model"] not in models:
            out.append(f"judge {jn}: unknown model {jv['model']}")
    if jp.get("typed_lane", {}).get("counts_as_family") is not False:
        out.append("the typed lane (Jev) must not count as a scoring family")
    for s in _strings(doc.get("models", {})):
        for b in DENIED_HOSTS:
            if "//" + b in s.lower() or s.lower().startswith(b):
                out.append(f"a model entry calls the banned host {b}")
    return out


def check(path: Path | None = None, *, md: Path | None = None) -> dict:
    p = path or routing_path()
    if not p.is_file():
        return {"ok": False, "roles": 0, "models": 0, "problems": [f"{p} is missing"]}
    doc = load(p)
    problems = problems_for(doc)
    mp = md or md_path()
    if path is None or md is not None:
        if not mp.is_file():
            problems.append(f"{mp.name} is missing: run `engine judge routing --write`")
        elif mp.read_text("utf-8") != render_md(doc):
            problems.append(f"{mp.name} is stale: run `engine judge routing --write`")
    return {"ok": not problems, "roles": len(doc.get("roles", {})), "models": len(doc.get("models", {})),
            "problems": problems}


def render_md(doc: dict) -> str:
    L: list[str] = []
    a = L.append
    a("# Model routing")
    a("")
    a(f"Generated from `04-agents/routing.json` ({doc['version']}, {doc['updated']}). Do not edit by hand: change the "
      "JSON and run `engine judge routing --write`. `engine judge routing` fails when this copy is stale.")
    a("")
    a("## Billing rules")
    a("")
    a(f"- {doc['billing']['rule']}")
    a(f"- Banned hosts: {', '.join('`' + h + '`' for h in doc['billing']['denied_hosts'])}.")
    a(f"- Banned model ids: {', '.join('`' + h + '`' for h in doc['billing']['banned_model_ids'])}.")
    for h, why in doc["billing"]["metered"].items():
        a(f"- Metered, approved: `{h}`: {why}.")
    a("")
    a("## Step-down")
    a("")
    a(" -> ".join(doc["step_down"]["chain"]) + ". " + doc["step_down"]["trivial_only"] + ".")
    a(f"Rule: {doc['step_down']['rule']}.")
    a("")
    a("## Models")
    a("")
    a("| Key | Model | Id | Effort | Backend | Status | Fallback |")
    a("|---|---|---|---|---|---|---|")
    for k, m in doc["models"].items():
        a(f"| {k} | {m['name']} | `{m['model_id']}` | {m['effort']} | {m['backend']} | {m['status']} | "
          f"{', '.join(m['fallback']) or 'none'} |")
    a("")
    for k, m in doc["models"].items():
        a(f"### {m['name']} (`{k}`)")
        a("")
        a(f"- Host: `{m['host']}`. Billing: {m['billing']}.")
        a("- Jobs: " + "; ".join(m["jobs"]) + ".")
        a(f"- Limits: {m['limits']}")
        if m.get("fallback_note"):
            a(f"- Fallback note: {m['fallback_note']}.")
        a("")
    a("## Roles")
    a("")
    a("| Role | Models | Output | Check |")
    a("|---|---|---|---|")
    for k, r in doc["roles"].items():
        a(f"| {k} | {', '.join(r['models'])} | {r['output']} | {r['check']} |")
    a("")
    jp = doc["judge_panel"]
    a("## Judge panel")
    a("")
    a("| Judge | Model | Family |")
    a("|---|---|---|")
    for j, v in jp["scoring_judges"].items():
        a(f"| {j} | {v['model']} | {v['family']} |")
    a("")
    a(f"Typed lane: `{jp['typed_lane']['model']}` (never counts as a family). At least {jp['min_families']} "
      f"families must pass. Modality: {jp['modality_source']}. Calibration: {jp['calibration_source']}.")
    a("")
    return "\n".join(L)


def write_md(path: Path | None = None) -> Path:
    doc = load()
    out = path or md_path()
    atomic_write_text(out, render_md(doc))
    return out
