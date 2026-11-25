"""Creator watchlist approval (rubric C1). A person approves; no agent and no typed name does.

Flow (the same carrier as the gate, 05-brand/people.json):
  1. `watchlist request`  posts a card to Slack #agent-inbox that lists the creators (handle, channel id) and a
     12-hex list digest. The card's ts is recorded in data/watchlist-approval-request.json.
  2. A person in 05-brand/people.json replies `approve <digest>` in that thread (a human Slack ID, unedited).
  3. `watchlist approve`  reads the thread from Slack, checks the author with gate.identity, checks the digest,
     the time limit and any later reject or revoke, then marks exactly the listed creators active.

`--by` and `--ref` are gone: a typed name proves nothing. The digest binds the approval to the exact channel IDs,
so a handle that changes its channel after approval is not scanned (runner.approval_problem).
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

from _lib import paths

ZS_SLACK = os.path.expanduser("~/bin/zs-slack")
GATE_FOR_LIST = "rights"          # who may approve using someone's public channel list: Devin, Alex or Meagan
Reader = Callable[[str, str], "list[dict]"]


def request_path(root: Path | None = None) -> Path:
    return (root or paths.engine_root()) / "data" / "watchlist-approval-request.json"


def list_digest(entries: list[dict]) -> str:
    """12 hex over the sorted (handle, channel_id) pairs. Changing any channel, adding or dropping a creator changes it."""
    pairs = sorted((e["handle"], e["channel_id"]) for e in entries)
    return hashlib.sha256(json.dumps(pairs, separators=(",", ":")).encode()).hexdigest()[:12]


def proposed_entries(rows: list[dict], handles: set[str] | None = None) -> tuple[list[dict], list[str]]:
    """(entries with a channel id, handles that cannot be approved yet because no channel id is on the row)."""
    ok, missing = [], []
    for r in rows:
        if r.get("status") != "proposed" or (handles is not None and r["handle"] not in handles):
            continue
        cid = (r.get("data") or {}).get("channel_id")
        if cid:
            ok.append({"row_id": r["id"], "handle": r["handle"], "channel_id": cid, "url": r["url"]})
        else:
            missing.append(r["handle"])
    return ok, missing


def card_text(entries: list[dict], digest: str, missing: list[str]) -> str:
    lines = [f"Creator watchlist approval needed (C1): {len(entries)} public YouTube channels to scan for hooks and outliers.",
             "Names, handles and public metrics only; nothing is posted or sent to them."]
    lines += [f"- {e['handle']} ({e['channel_id']})" for e in entries]
    if missing:
        lines.append(f"Not in this list (no channel id yet): {', '.join(missing)}")
    lines.append(f"To approve this exact list, reply in this thread: approve {digest}")
    lines.append(f"To refuse: reject {digest}. Only a person named in people.json counts.")
    return "\n".join(lines)


def post_request(entries: list[dict], digest: str, missing: list[str], *, poster=None, root: Path | None = None) -> dict:
    text = card_text(entries, digest, missing)
    if poster is None:
        p = subprocess.run([ZS_SLACK, "inbox", text], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
        m = re.search(r"posted ts=([0-9.]+)", (p.stdout or "") + (p.stderr or ""))
        ok, ts = p.returncode == 0 and bool(m), (m.group(1) if m else None)
    else:
        ok, ts = poster(text)
    if not ok or not ts:
        raise RuntimeError("the approval card was not posted to #agent-inbox")
    from gate import identity
    people = identity.load()
    rec = {"digest": digest, "channel": people["carriers"]["slack_thread"]["channel_ids"][0], "ts": ts,
           "handles": sorted(e["handle"] for e in entries), "channel_ids": sorted(e["channel_id"] for e in entries),
           "posted_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    path = request_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    return rec


def read_replies(channel: str, ts: str) -> list[dict]:
    from gate import carriers
    return carriers.slack_replies(channel, ts)


def find_approval(req: dict, people: dict, reader: Reader | None = None, now: datetime | None = None) -> tuple[dict | None, str]:
    """The approving reply for this request, or (None, reason). Fails closed on any read error."""
    from gate import identity
    reader = reader or read_replies
    ok, why = identity.carrier_status(people, "slack_thread")
    if not ok:
        return None, why
    if req.get("channel") not in people["carriers"]["slack_thread"]["channel_ids"]:
        return None, "the request is not in an approved carrier channel"
    try:
        msgs = reader(req["channel"], req["ts"])
    except Exception as exc:
        return None, f"could not read the thread from Slack: {exc}"
    root = next((m for m in msgs if str(m.get("ts")) == str(req["ts"])), None)
    if root is None:
        return None, "the approval card is not in the thread any more"
    now = now or datetime.now(timezone.utc)
    allowed = set(identity.approvers_for(people, GATE_FOR_LIST))
    want = req["digest"]
    approval, last_refusal = None, None
    for m in sorted((m for m in msgs if str(m.get("ts")) != str(req["ts"])), key=lambda x: float(x.get("ts", 0))):
        dec = identity.parse_decision(m.get("text"))
        if not dec or dec[1] != want:
            continue
        who = identity.classify(people, "slack_thread", m)
        if not who.ok or who.person not in allowed:
            last_refusal = who.reason if not who.ok else f"{who.person} may not approve a creator list"
            continue
        if dec[0] == "approve":
            age_h = (now.timestamp() - float(m["ts"])) / 3600
            if age_h > identity.ttl_hours(people):
                last_refusal = f"the approval is {age_h:.0f} hours old; the limit is {identity.ttl_hours(people):.0f}"
                continue
            approval = {"person": who.person, "ts": str(m["ts"]), "user": m.get("user"),
                        "text_sha256": hashlib.sha256(str(m.get("text", "")).encode()).hexdigest()}
        else:                                  # a later reject or revoke by a person cancels an earlier approve
            approval = None
            last_refusal = f"{who.person} replied {dec[0]} at ts {m['ts']}"
    if approval is None:
        return None, last_refusal or f"no approving reply 'approve {want}' from an allowlisted person in the thread yet"
    return approval, "approved"


def apply_approval(store, req: dict, approval: dict, rows: list[dict]) -> int:
    """Mark exactly the listed creators active, only where the row's channel id still matches the request."""
    ids = set(req["channel_ids"])
    n = 0
    for r in rows:
        d = r.get("data") or {}
        if r["status"] != "proposed" or r["handle"] not in req["handles"] or d.get("channel_id") not in ids:
            continue
        ref = f"slack:{req['channel']}/{approval['ts']}"
        store.correct("creators", r["id"], {
            "status": "active", "added_by": approval["person"],
            "data": {**d, "approved_by": approval["person"], "approval_ref": ref,
                     "approval_list_hash": req["digest"], "approved_channel_id": d["channel_id"],
                     "approval_text_sha256": approval["text_sha256"]}},
            idempotency_key=f"crt-approve:{r['id']}:{req['digest']}")
        n += 1
    return n


def problem(row: dict, people: dict | None = None) -> str | None:
    """Why an `active` creator row must not be scanned, or None. Active needs a recorded person approval for the
    channel id the row has now."""
    d = row.get("data") or {}
    if d.get("approved_by") is None or not d.get("approval_ref") or not d.get("approval_list_hash"):
        return "active without a recorded person approval (approved_by, approval_ref, approval_list_hash)"
    if d.get("approved_channel_id") and d.get("approved_channel_id") != d.get("channel_id"):
        return "the channel id changed after approval"
    if people is not None:
        ids = {p["id"] for p in people.get("people", [])}
        if d["approved_by"] not in ids:
            return f"approved_by {d['approved_by']!r} is not in people.json"
    return None
