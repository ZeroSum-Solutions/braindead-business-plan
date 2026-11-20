"""Carrier access: read Slack thread replies (read only) and re-verify a stored decision against Slack.

The bot token comes from ZS Vault through `zsvault run`; this module never sees or prints it. Tests inject a
`reader` function, so nothing here needs the network to be tested.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Callable

from _lib import envsafe
from _lib.hashing import sha256_bytes

from . import identity

HELPER = Path(__file__).with_name("slack_read.py")
VAULT_ID = "slack_zs_agents_bot"
Reader = Callable[[str, str], "list[dict]"]


class CarrierError(RuntimeError):
    pass


_CHILD_KEEP = ("HOME", "USER", "LOGNAME", "LANG", "LC_ALL", "LC_CTYPE", "TMPDIR", "TERM", "SHELL", "TZ")


def child_env() -> dict:
    """Environment for every subprocess P02 starts. It is an allow-list, not a filter: only the variables
    `zsvault` and the helpers need to run (HOME, locale, TMPDIR), a fixed PATH and the engine's quiet flags.
    No posting token, billed API key, proxy or vendor key from the parent survives. The one credential a child
    needs (the Slack bot token) is injected by `zsvault run` inside the child; it is never in this environment."""
    parent = {k: v for k, v in os.environ.items() if k in _CHILD_KEEP}
    parent["PATH"] = f"{Path.home()}/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
    parent.update(envsafe.QUIET_ENV)
    clean, _report = envsafe.clean_env(parent)       # belt and braces: the sanitiser sees the result too
    return clean


def _run_helper(*args: str) -> dict:
    env = child_env()
    cmd = ["zsvault", "run", "--env", f"SLACK_TOKEN={VAULT_ID}", "--", sys.executable, str(HELPER), *args]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=60, env=env, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise CarrierError(f"slack helper did not run: {exc}") from exc
    try:
        body = json.loads(p.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        raise CarrierError(f"slack helper gave no JSON (exit {p.returncode})") from None
    if not body.get("ok"):
        raise CarrierError(f"slack refused: {body.get('error')} {body.get('needed') or ''}".strip())
    return body


def slack_replies(channel: str, thread_ts: str) -> list[dict]:
    """The root message and every reply of one thread, as Slack returns them."""
    return _run_helper("replies", channel, thread_ts)["messages"]


def slack_whoami() -> dict:
    return _run_helper("whoami")


def live_verifier(people: dict, evidence: dict) -> tuple[bool, str]:
    """The verifier the gate uses on the live store, chosen by the evidence's carrier. It looks up `slack_replies`
    (or the MausBot reader) at call time."""
    if evidence.get("carrier") == "mausbot_card":
        from . import mausbot
        return mausbot.verify_evidence(people, evidence)
    return verify_slack_evidence(people, evidence, reader=slack_replies)


def verify_slack_evidence(people: dict, evidence: dict, reader: Reader | None = None) -> tuple[bool, str]:
    """Fetch the decision message again and confirm it is still an unedited human reply with the same text,
    that it still reads `approve <digest short>`, and that no later human `reject` or `revoke` for the same
    digest sits in the thread. Fails closed: any error, missing message or difference returns (False, reason).

    `evidence["expect"]` (set by the gate) carries the digest short the approval must name."""
    reader = reader or slack_replies
    try:
        ch, thread, ts = evidence["channel"], evidence["thread_ts"], evidence["ts"]
    except KeyError as exc:
        return False, f"evidence is missing {exc}"
    try:
        msgs = reader(ch, thread)
    except Exception as exc:
        return False, f"could not read the thread from Slack: {exc}"
    msg = next((m for m in msgs if str(m.get("ts")) == str(ts)), None)
    if msg is None:
        return False, "the decision message is no longer in the thread (deleted?)"
    author = identity.classify(people, "slack_thread", msg)
    if not author.ok:
        return False, author.reason
    if msg.get("user") != evidence.get("user"):
        return False, "the message author changed"
    if sha256_bytes(str(msg.get("text", "")).encode("utf-8")) != evidence.get("text_sha256"):
        return False, "the message text changed"
    want = (evidence.get("expect") or {}).get("short")
    if want is not None:
        parsed = identity.parse_decision(msg.get("text"))
        if parsed is None or parsed != ("approve", want):
            return False, f"the message in the thread does not read 'approve {want}' (it is not an approval of this digest)"
        try:
            at = float(ts)
            for m in msgs:
                if float(m.get("ts", 0)) <= at:
                    continue
                later = identity.parse_decision(m.get("text"))
                if later and later[0] in ("reject", "revoke") and later[1] == want and \
                        identity.classify(people, "slack_thread", m).ok:
                    return False, f"a later {later[0]} for {want} is in the thread (ts {m.get('ts')}): run `engine gate ingest`"
        except (TypeError, ValueError):
            return False, "a message in the thread has no usable timestamp"
    return True, "decision message re-verified on Slack"
