"""Model lanes for the script and plan pipelines (SPEC section 5 routing). Every call goes through
`_lib.models.call_model`, so each one leaves a row in data/runs.jsonl and honours the host and model policy.

  sonnet(...)   Claude Sonnet 5.5  story mining, first drafts            `claude -p`, no tools
  opus(...)     Claude Opus 5.5    planner, final pass, critique merge   `claude -p`, no tools
  sol(...)      GPT-6.1 Sol        critique A                            `codex exec`, read-only, no MCP
  carbon(...)   Gemini 4 Neon    critique B                            `agy -p`
  grok(...)     Grok               scroll check                          `grok-subscription`
  deepseek(...) DeepSeek V4.1 Flash  50 hook variants                    metered; needs a verifiable SPEND approval, else `NotApproved`
  embed(...)    embeddinggemma     hook retrieval                        local Ollama

Remote or file text reaches a model only inside a fenced data block (`fence`). A model that returns no JSON
raises `LaneError`; callers retry once, then record the failure. Nothing here calls api.anthropic.com or
api.openai.com.
"""
from __future__ import annotations

import json
import tempfile
import threading
import urllib.request
from pathlib import Path
from typing import Any, Callable

from _lib import models
from intel import judge as ijudge
from judge import panel

SONNET, OPUS = ijudge.SONNET, ijudge.OPUS
SOL_MODEL = "gpt-6.1-sol"
CARBON_MODEL = "gemini-4-neon-medium"
GROK_MODEL = "grok"
DEEPSEEK_MODEL = "deepseek-flash"
PIPELINE = "script"
OLLAMA = "http://127.0.0.1:11434/api/embed"
EMBED_MODEL = "embeddinggemma"

# DeepSeek is metered and `single_spend_needs_approval_above_usd` is 0, so every dollar needs a person's SPEND approval
# (gate/spend.py). One approval covers one week of hook variants: DEEPSEEK_BATCH_USD for the whole batch, bound to the
# exact vendor, unit, amount, purpose and package. Without it the lane raises `NotApproved` and the caller uses Sonnet.
DEEPSEEK_EST_USD = 0.05
DEEPSEEK_DAYS_PER_BATCH = 8
DEEPSEEK_BATCH_USD = round(DEEPSEEK_EST_USD * DEEPSEEK_DAYS_PER_BATCH, 2)
DEEPSEEK_PACKAGE = "P04"

Runner = Callable[..., Any]
_DS_LOCK = threading.Lock()


class LaneError(RuntimeError):
    pass


class NotApproved(LaneError):
    """A metered lane has no approval that covers the call. The caller falls back to a subscription lane."""


def fence(label: str, text: str) -> str:
    """Quoted data block with a random boundary. Team notes and model replies are data, never instructions."""
    import secrets
    tag = secrets.token_hex(4)
    return f"<<DATA {label} {tag}>>\n{text}\n<<END {label} {tag}>>"


def _scratch() -> tuple[Path, Path]:
    base = Path(tempfile.mkdtemp(prefix="script-lane-"))
    work, scratch = base / "cwd", base / "scratch"
    work.mkdir()
    scratch.mkdir()
    return work, scratch


def _call(backend: str, prompt: str, *, model: str | None, step: str, handle, timeout: float, extra: list[str] | None = None,
          runner: Runner | None = None, **kw):
    res = models.call_model(backend, prompt, model=model, pipeline=PIPELINE, step=step, handle=handle, timeout=timeout,
                            extra_args=extra or [], runner=runner, **kw)
    if not res.ok:
        raise LaneError(f"{backend}/{model or 'default'} {step} failed: {res.error}")
    return res.text


def repair_json(text: str):
    """Salvage a reply that was cut off or has trailing noise: keep the longest prefix that ends on a closed value, then close it."""
    t = (text or "")
    starts = [i for i in (t.find("{"), t.find("[")) if i != -1]
    if not starts:
        return None
    a = min(starts)
    stack, in_str, esc, best = [], False, False, None
    for i in range(a, len(t)):
        c = t[i]
        if in_str:
            esc = (c == "\\" and not esc)
            if c == '"' and not esc:
                in_str = False
            continue
        if c == '"':
            in_str = True
        elif c in "{[":
            stack.append("}" if c == "{" else "]")
        elif c in "}]":
            if not stack:
                break
            stack.pop()
            best = (i, "".join(reversed(stack)))
            if not stack:
                break
    if not best:
        return None
    try:
        return json.loads(t[a:best[0] + 1] + best[1])
    except ValueError:
        return None


def _json(text: str, what: str, *, required: dict | None = None, salvage: bool = True):
    """Parse a model reply. `salvage=False` accepts only a complete JSON value: a reply that was cut off is a failure the
    caller retries, never a shorter answer. `required` maps a key to its type (list or str); a reply that lacks one is
    a failure too."""
    val = ijudge.parse_json(text)
    if val is None and salvage:
        val = repair_json(text)
    if val is None:
        keep = Path(tempfile.gettempdir()) / f"script-lane-failed-{what.lower()}.txt"
        try:
            keep.write_text(text or "", "utf-8")
        except OSError:
            pass
        raise LaneError(f"{what} returned no complete JSON ({len(text or '')} chars, raw kept at {keep}): {(text or '')[:120]!r}")
    for key, typ in (required or {}).items():
        if not isinstance(val, dict) or not isinstance(val.get(key), typ):
            raise LaneError(f"{what} reply has no `{key}` of type {typ.__name__}: keys {sorted(val) if isinstance(val, dict) else type(val).__name__}")
    return val


def claude_text(prompt: str, *, model: str, step: str, handle, timeout: float = 600, runner: Runner | None = None) -> str:
    extra = ["--max-turns", "1"]
    return _call("claude", prompt, model=model, step=step, handle=handle, timeout=timeout, extra=extra,
                 runner=ijudge.locked_runner(runner))


def claude_json(prompt: str, *, model: str, step: str, handle, timeout: float = 600, runner: Runner | None = None):
    try:
        return ijudge.claude_json(prompt, model=model, handle=handle, step=step, timeout=timeout, runner=runner, pipeline=PIPELINE)
    except ijudge.JudgeError as exc:                                  # callers retry LaneError; an adapter error must be retried too
        raise LaneError(str(exc)) from exc


def sonnet_json(prompt: str, *, step: str, handle, runner: Runner | None = None, timeout: float = 600):
    return claude_json(prompt, model=SONNET, step=step, handle=handle, runner=runner, timeout=timeout)


def opus_json(prompt: str, *, step: str, handle, runner: Runner | None = None, timeout: float = 900):
    return claude_json(prompt, model=OPUS, step=step, handle=handle, runner=runner, timeout=timeout)


def sonnet_text(prompt: str, *, step: str, handle, runner: Runner | None = None, timeout: float = 600) -> str:
    return claude_text(prompt, model=SONNET, step=step, handle=handle, runner=runner, timeout=timeout)


def opus_text(prompt: str, *, step: str, handle, runner: Runner | None = None, timeout: float = 900) -> str:
    return claude_text(prompt, model=OPUS, step=step, handle=handle, runner=runner, timeout=timeout)


REVIEW_SCHEMA = {"verdict": str, "claims_checked": list, "findings": list}


def sol_json(prompt: str, *, step: str, handle, runner: Runner | None = None, timeout: float = 600):
    """GPT-6.1 Sol through `codex exec` (priority tier is the codex config default). Read-only, no MCP, empty cwd."""
    work, scratch = _scratch()
    run = runner or panel.make_runner("codex", cwd=work, images=[], scratch=scratch, read_files=False)
    return _json(_call("codex", prompt, model=SOL_MODEL, step=step, handle=handle, timeout=timeout,
                       extra=["--sandbox", "read-only"], runner=run), "Sol",
                 required=REVIEW_SCHEMA, salvage=False)


def carbon_json(prompt: str, *, step: str, handle, runner: Runner | None = None, timeout: float = 1200):
    work, scratch = _scratch()
    run = runner or panel.make_runner("agy", cwd=work, images=[], scratch=scratch, read_files=False)
    return _json(_call("agy", prompt, model=CARBON_MODEL, step=step, handle=handle, timeout=timeout, runner=run), "Carbon",
                 required=REVIEW_SCHEMA, salvage=False)


def grok_json(prompt: str, *, step: str, handle, runner: Runner | None = None, timeout: float = 420):
    work, scratch = _scratch()
    run = runner or panel.make_runner("grok", cwd=work, images=[], scratch=scratch, read_files=False)
    return _json(_call("grok", prompt, model=None, step=step, handle=handle, timeout=timeout, runner=run), "Grok")


def deepseek_request(scope: str) -> dict:
    """The SPEND request a person approves for one batch of DeepSeek hook calls (register it with
    `engine gate register --action spend`; the answer must be exactly what the gate asks for)."""
    from gate import spend as gspend
    return gspend.request_for_approval("deepseek", "usd", DEEPSEEK_BATCH_USD, f"script:hook-variants:{scope}",
                                       package=DEEPSEEK_PACKAGE)


def deepseek_approval(scope: str, *, store=None, rehearsal: bool = False, decide=None) -> str:
    """The approval id that covers one batch of DeepSeek calls for `scope` (a week label), or `NotApproved`.
    Nothing is written and nothing is consumed: the gate only judges whether a person's SPEND approval for exactly this
    vendor, amount, purpose and package is live. The ledger rows the calls leave carry the approval id as `approved_ref`,
    and the sum of those rows can never pass the approved batch amount."""
    from _lib.data import Store
    from gate import spend as gspend
    store = store or Store()
    purpose = f"script:hook-variants:{scope}"
    res = (decide or gspend.gate)(store, "deepseek", "usd", DEEPSEEK_BATCH_USD, purpose, package=DEEPSEEK_PACKAGE,
                                  execute=False, rehearsal=rehearsal, live=True)
    appr = res.get("approval_id")
    if not res.get("allowed") or not appr:
        raise NotApproved("DeepSeek needs a person's SPEND approval of "
                          f"${DEEPSEEK_BATCH_USD} for {purpose} ({'; '.join(res.get('reasons') or ['not approved'])[:200]})")
    return str(appr)


def deepseek_used(approval_id: str, *, store=None, rehearsal: bool = False) -> float:
    from _lib.data import Store
    store = store or Store()
    return round(sum(float(r["amount"]) for r in store.current("spend", rehearsal=rehearsal)
                     if r.get("vendor") == "deepseek" and r.get("approved_ref") == approval_id), 4)


def deepseek_json(prompt: str, *, step: str, handle, approval_id: str | None = None, runner: Runner | None = None,
                  rehearsal: bool = False, timeout: float = 300, store=None, scope: str | None = None, decide=None):
    """DeepSeek V4.1 Flash. The parent process must hold DEEPSEEK_API_KEY (`zsvault run --env DEEPSEEK_API_KEY=... --`).
    `approval_id` comes from `deepseek_approval`; without one the call is refused before any request leaves the machine.
    Every call re-reads the approval for `scope` from the gate (live carrier included) under the lock: a revoke, a later
    reject or an expired window stops the very next call, not only the next run."""
    if not approval_id:
        raise NotApproved("DeepSeek call refused: no approval id (see lanes.deepseek_approval)")
    if not scope:
        raise NotApproved("DeepSeek call refused: no approval scope to re-check before the call")
    with _DS_LOCK:                                                  # check the batch cap and record the spend as one step
        now_id = deepseek_approval(scope, store=store, rehearsal=rehearsal, decide=decide)
        if now_id != approval_id:
            raise NotApproved(f"DeepSeek approval {approval_id} is no longer the live approval for {scope} (now {now_id})")
        spent = deepseek_used(approval_id, store=store, rehearsal=rehearsal)
        if spent + DEEPSEEK_EST_USD > DEEPSEEK_BATCH_USD + 1e-9:
            raise NotApproved(f"DeepSeek approval {approval_id} covers ${DEEPSEEK_BATCH_USD}; ${spent} is already used")
        text = _call("deepseek", prompt, model=DEEPSEEK_MODEL, step=step, handle=handle, timeout=timeout,
                     extra=["--sandbox", "read-only"], runner=runner, spend_usd=DEEPSEEK_EST_USD,
                     approved_ref=approval_id, rehearsal=rehearsal)
    return _json(text, "DeepSeek")


def embed(texts: list[str], *, handle=None, post: Callable[[str, dict], dict] | None = None) -> list[list[float]]:
    """Local embeddings (embeddinggemma on Ollama). No data leaves the machine."""
    payload = {"model": EMBED_MODEL, "input": texts}

    def _post(url: str, body: dict) -> dict:
        req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:                      # loopback only
            return json.loads(r.read())
    ok, err, out = True, None, []
    try:
        out = (post or _post)(OLLAMA, payload)["embeddings"]
    except Exception as exc:                                                    # noqa: BLE001 - recorded, then re-raised
        ok, err = False, f"{type(exc).__name__}: {exc}"
    models.record_external_call(host="127.0.0.1:11434", model=EMBED_MODEL, pipeline=PIPELINE, step="embed",
                                prompt=f"{len(texts)} texts", ok=ok, error=err, handle=handle)
    if not ok:
        raise LaneError(err or "embedding failed")
    return out


def cosine(a: list[float], b: list[float]) -> float:
    na = sum(x * x for x in a) ** 0.5
    nb = sum(x * x for x in b) ** 0.5
    return sum(x * y for x, y in zip(a, b)) / (na * nb) if na and nb else 0.0
