"""The human claims tick (rubric E2): a person approves, an agent never does and a typed name proves nothing.

Same carrier as the engine's gates (`05-brand/people.json`, Slack thread in #agent-inbox, gate `claim`):
  1. `engine product tick request` posts a card with a 12-hex digest to #agent-inbox and records the thread in
     `claims-tick-request.json`. The digest binds the film files of the version (all three formats) and the claims.md
     body (the tick section excluded), so any change to a film or a claim line makes an older approval void.
  2. A person in people.json replies `approve <digest>` in that thread.
  3. `engine product tick apply` reads the thread, checks the author (human Slack ID, not a bot), the digest, the age
     limit and any later reject or revoke, and writes `claims-tick.json`.
`engine product check` re-reads the thread every time (fail closed) and recomputes the digest from the files on disk, so a
hand-written or stale `claims-tick.json`, a tick copied from v1 to v2 or a tick left over after a re-render does not count.
The `- [ ]` box in claims.md is never written by this pipeline and is never read by the check.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

from _lib.atomic import atomic_write_json
from _lib.hashing import sha256_file

from . import procs

GATE = "claim"
ZS_SLACK = os.path.expanduser("~/bin/zs-slack")
TICK_MARK = "## Human tick (E2)"
REQUEST_NAME = "claims-tick-request.json"
TICK_NAME = "claims-tick.json"
Reader = Callable[[str, str], "list[dict]"]


def body(text: str) -> str:
    """claims.md without its tick section."""
    i = text.find(TICK_MARK)
    return (text if i < 0 else text[:i]).rstrip() + "\n"


def film_hashes(dest: Path) -> dict[str, str]:
    from . import build
    return {a: (sha256_file(dest / n) if (dest / n).is_file() else "missing") for a, n in build.OUT_NAMES.items()}


def digest_for(version: str, films: dict[str, str], claims_text: str) -> str:
    doc = {"version": version, "films": dict(sorted(films.items())), "claims_body_sha256": hashlib.sha256(body(claims_text).encode()).hexdigest()}
    return hashlib.sha256(json.dumps(doc, sort_keys=True, separators=(",", ":")).encode()).hexdigest()[:12]


def current_digest(dest: Path, version: str) -> str:
    return digest_for(version, film_hashes(dest), (dest / "claims.md").read_text())


def card_text(version: str, digest: str, films: dict[str, str], n_lines: int) -> str:
    return "\n".join([
        f"Claims tick needed (E2): product film {version}. A person reads claims.md against the film before it can be posted.",
        f"{n_lines} on-screen lines, three films ({', '.join(f'{a} {h[:8]}' for a, h in sorted(films.items()))}). Nothing is posted by this card.",
        f"To approve exactly these files and claims, reply in this thread: approve {digest}",
        f"To refuse: reject {digest}. Only a person named in people.json counts."])


def post_request(dest: Path, version: str, *, poster=None) -> dict:
    from gate import identity
    films = film_hashes(dest)
    text = (dest / "claims.md").read_text()
    d = digest_for(version, films, text)
    n = len(re.findall(r"^\| s\d\d-|^\| c\d\d-", text, re.M))
    card = card_text(version, d, films, n)
    if poster is None:
        p = procs.run([ZS_SLACK, "inbox", card], timeout=60)
        m = re.search(r"posted ts=([0-9.]+)", (p.stdout or "") + (p.stderr or ""))
        ok, ts = p.returncode == 0 and bool(m), (m.group(1) if m else None)
    else:
        ok, ts = poster(card)
    if not ok or not ts:
        raise RuntimeError("the claims-tick card was not posted to #agent-inbox")
    people = identity.load()
    rec = {"digest": d, "version": version, "channel": people["carriers"]["slack_thread"]["channel_ids"][0], "ts": ts, "films": films,
           "posted_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    atomic_write_json(dest / REQUEST_NAME, rec)
    return rec


def _read_replies(channel: str, ts: str) -> list[dict]:
    from gate import carriers
    return carriers.slack_replies(channel, ts)


def find_approval(req: dict, people: dict, reader: Reader | None = None, now: datetime | None = None) -> tuple[dict | None, str]:
    """The approving reply for this request, or (None, reason). Fails closed on any read error."""
    from gate import identity
    reader = reader or _read_replies
    ok, why = identity.carrier_status(people, "slack_thread")
    if not ok:
        return None, why
    if req.get("channel") not in people["carriers"]["slack_thread"]["channel_ids"]:
        return None, "the request is not in an approved carrier channel"
    try:
        msgs = reader(req["channel"], req["ts"])
    except Exception as exc:
        return None, f"could not read the thread from Slack: {exc}"
    if not any(str(m.get("ts")) == str(req["ts"]) for m in msgs):
        return None, "the approval card is not in the thread any more"
    now = now or datetime.now(timezone.utc)
    allowed = set(identity.approvers_for(people, GATE))
    want, approval, last = req["digest"], None, None
    for m in sorted((m for m in msgs if str(m.get("ts")) != str(req["ts"])), key=lambda x: float(x.get("ts", 0))):
        dec = identity.parse_decision(m.get("text"))
        if not dec or dec[1] != want:
            continue
        who = identity.classify(people, "slack_thread", m)
        if not who.ok or who.person not in allowed:
            last = who.reason if not who.ok else f"{who.person} may not approve claims"
            continue
        if dec[0] == "approve":
            age_h = (now.timestamp() - float(m["ts"])) / 3600
            if age_h > identity.ttl_hours(people):
                last = f"the approval is {age_h:.0f} hours old; the limit is {identity.ttl_hours(people):.0f}"
                continue
            approval = {"person": who.person, "ts": str(m["ts"]), "user": m.get("user"),
                        "text_sha256": hashlib.sha256(str(m.get("text", "")).encode()).hexdigest()}
        else:
            approval, last = None, f"{who.person} replied {dec[0]} at ts {m['ts']}"
    if approval is None:
        return None, last or f"no approving reply 'approve {want}' from an allowlisted person in the thread yet"
    return approval, "approved"


def apply(dest: Path, version: str, *, reader: Reader | None = None, people: dict | None = None, now: datetime | None = None) -> tuple[bool, str]:
    """Read the thread; write claims-tick.json only when a person approved the digest of the files as they are now."""
    from gate import identity
    rp = dest / REQUEST_NAME
    if not rp.is_file():
        return False, "no tick request: run `engine product tick request`"
    req = json.loads(rp.read_text())
    cur = current_digest(dest, version)
    if req.get("digest") != cur:
        return False, f"the request was for {req.get('digest')}; the films or claims are now {cur}: request again"
    approval, why = find_approval(req, people or identity.load(), reader, now)
    if approval is None:
        return False, why
    atomic_write_json(dest / TICK_NAME, {"schema": "product-tick-1", "version": version, "digest": cur, "request": {k: req[k] for k in ("channel", "ts", "digest")},
                                         "approval": approval, "recorded_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")})
    return True, f"approved by {approval['person']}"


def verify(dest: Path, version: str, *, reader: Reader | None = None, people: dict | None = None, now: datetime | None = None) -> tuple[bool, str]:
    """True only when claims-tick.json binds the files on disk now AND the approving reply is still in the thread (checked live)."""
    tp = dest / TICK_NAME
    if not tp.is_file():
        return False, "no claims-tick.json"
    try:
        t = json.loads(tp.read_text())
        cur = current_digest(dest, version)
    except (ValueError, OSError) as exc:
        return False, f"unreadable: {exc}"
    if t.get("version") != version:
        return False, f"the tick is for {t.get('version')}, not {version}"
    if t.get("digest") != cur:
        return False, f"the tick binds {t.get('digest')}; the films and claims are now {cur}"
    req = dict(t.get("request") or {})
    if req.get("digest") != cur:
        return False, "the request in the tick is for other files"
    try:
        from gate import identity
        ppl = people or identity.load()
    except Exception as exc:
        return False, f"people.json unreadable: {exc}"
    # The age limit applies when the tick is recorded (`apply`); a recorded approval stays valid until it is revoked or the files change.
    at = now or datetime.fromtimestamp(float((t.get("approval") or {}).get("ts") or 0), timezone.utc)
    approval, why = find_approval(req, ppl, reader, at)
    if approval is None:
        return False, why
    if approval["person"] != (t.get("approval") or {}).get("person") or approval["ts"] != (t.get("approval") or {}).get("ts"):
        return False, "the approval in the thread is not the one the tick records"
    return True, f"approved by {approval['person']} at ts {approval['ts']}"
