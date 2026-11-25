"""MausBot approval cards: the second approval carrier (`mausbot_card`), next to Slack thread replies.

A person approves by tapping `approve <12 hex>` on a MausBot question card from a paired device. The card is
tied to one envelope digest: its text must hold the binding line (full digest, gate, destination, expiry,
media hashes, caption hash), and its two options must be exactly `approve <short>` / `reject <short>`
(a revoke card: `revoke <short>` / `keep`).

What counts, and why (the trust model; detail in 09-mausbot/approval/README.md)
  * Only `answeredBy.kind == "session"` counts. The MausBot server writes `answeredBy` from the request's own
    auth; a request body cannot set it. `loopback` is refused: on this machine's dev server every local
    process (the desktop app, the CLI, and any Full-access bot's shell) is the loopback owner. `worker` (the
    Slack worker or another service), `bot` (a Chief of Staff deciding for a person) and a missing answerer
    (the bot's own answer, or an unsettled card) are refused too.
  * The session must be enrolled in 09-mausbot/approval/devices.json (session id and person key, by a person
    in people.json), still listed by the server (a revoked or unpaired device drops out), not an access token,
    and its person key must equal the key on the answer. A loopback admin can pair new sessions, so the
    allowlist names sessions, never "any session".
  * Live: consuming an approval reads the thread and the sessions again, requires the same card bytes, answer
    and person, no later reject or revoke card, and a devices.json that matches git HEAD (an edit a bot made
    to the working copy does not open the carrier).
  * Typed lines (`approve ...` sent through the API, "Devin approved" from any bot) are never decisions.

This module only reads the MausBot API (GET) and, for `register --post-card --carrier mausbot`, asks the
Gatekeeper bot (an internal teammate, not a person or a public surface) to raise the card. It never answers a
card. Tests inject `fetch` functions, so nothing here needs the network to be tested.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import subprocess
import tempfile
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Callable

from _lib.hashing import canonical_json, sha256_bytes

CARRIER = "mausbot_card"
DEVICES_REL = "09-mausbot/approval/devices.json"
BIND_TAG = "ZS-GATE-BIND v1"
DEFAULT_URL = "http://127.0.0.1:8799"
DEFAULT_CLI = Path.home() / "projects" / "tools" / "third-party" / "OpenMausBot" / "server" / "openmausbot.ts"
LOOPBACK_HOSTS = ("127.0.0.1", "localhost", "::1")

Fetch = Callable[[str], Any]


class MausbotError(RuntimeError):
    pass


# ---- identity helpers --------------------------------------------------------------------------
def person_key(session: dict) -> str:
    """The MausBot server's person key (server/person-key.ts): p_ + base64url(sha256(basis))[:22]."""
    email = (session.get("email") or "").strip().lower()
    basis = f"email:{email}" if email else f"session:{session.get('id', '')}"
    raw = base64.urlsafe_b64encode(hashlib.sha256(basis.encode("utf-8")).digest()).decode().rstrip("=")
    return "p_" + raw[:22]


# ---- devices.json (the enrolled sessions) ------------------------------------------------------
def devices_path(root: Path) -> Path:
    return Path(root) / DEVICES_REL


def _closed(reason: str, root: Path) -> dict:
    return {"enabled": False, "reason": reason, "devices": [], "root": str(root)}


def carrier_entry(root: Path, people: dict) -> dict:
    """The `mausbot_card` carrier as identity.load exposes it. It comes only from devices.json, never from
    people.json, so editing people.json cannot open it. Closed when the file is missing, unreadable, disabled
    or lists no valid device."""
    p = devices_path(root)
    if not p.is_file():
        return _closed(f"{DEVICES_REL} is missing: no MausBot device is enrolled", root)
    try:
        doc = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return _closed(f"{DEVICES_REL} is unreadable: {exc}", root)
    if not isinstance(doc, dict) or doc.get("enabled") is not True:
        return _closed(str((doc or {}).get("reason") or f"{DEVICES_REL} has enabled=false"), root)
    ids = {person["id"] for person in people.get("people", [])}
    devices, seen = [], set()
    for i, dev in enumerate(doc.get("devices") or []):
        if not isinstance(dev, dict):
            return _closed(f"{DEVICES_REL}: devices[{i}] is not an object", root)
        sid, key, who = dev.get("session_id"), dev.get("person_key"), dev.get("person")
        if not (isinstance(sid, str) and sid and isinstance(key, str) and key.startswith("p_") and who in ids):
            return _closed(f"{DEVICES_REL}: devices[{i}] needs session_id, person_key (p_...) and a person in people.json", root)
        if sid in seen or key in {d["person_key"] for d in devices}:
            return _closed(f"{DEVICES_REL}: devices[{i}] repeats a session id or person key", root)
        seen.add(sid)
        devices.append({"person": who, "session_id": sid, "person_key": key, "label": dev.get("label", "")})
    if not devices:
        return _closed(f"{DEVICES_REL} is enabled but lists no device", root)
    return {"enabled": True, "reason": "open", "devices": devices, "root": str(root),
            "server": doc.get("server") or DEFAULT_URL, "gatekeeper_bot_id": doc.get("gatekeeper_bot_id")}


def committed_check(root: Path, run: Callable = subprocess.run) -> tuple[bool, str]:
    """devices.json on disk must equal the committed copy (git HEAD). A same-user bot can edit the working copy;
    it cannot make that edit count without a commit Devin can see."""
    p = devices_path(root)
    try:
        disk = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return False, f"{DEVICES_REL} cannot be read: {exc}"
    try:
        r = run(["git", "-C", str(root), "show", f"HEAD:./{DEVICES_REL}"], capture_output=True, text=True, timeout=20,
                stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return False, f"git did not run: {exc}"
    if r.returncode != 0:
        return False, f"{DEVICES_REL} is not committed (git show HEAD failed)"
    try:
        head = json.loads(r.stdout)
    except json.JSONDecodeError:
        return False, f"the committed {DEVICES_REL} is not JSON"
    if canonical_json(head) != canonical_json(disk):
        return False, f"{DEVICES_REL} differs from git HEAD: an uncommitted enrollment never counts"
    return True, "devices.json matches git HEAD"


# ---- the card ----------------------------------------------------------------------------------
def binding_line(env: dict, d: str) -> str:
    files = ",".join(f"{f['role']}:{f['sha256'][:12]}" for f in env.get("files") or []) or "none"
    cap = (env.get("payload") or {}).get("caption")
    cap_sha = sha256_bytes(str(cap).encode("utf-8"))[:12] if cap is not None else "none"
    return (f"{BIND_TAG} digest={d} gate={env['gate']} dest={env['destination']} "
            f"expires={env['window']['not_after']} media={files} caption_sha256={cap_sha}")


def options_for(d: str, verb: str = "approve") -> list[str]:
    s = d[:12]
    return [f"revoke {s}", "keep"] if verb == "revoke" else [f"approve {s}", f"reject {s}"]


def card_question(env: dict, d: str, verb: str = "approve") -> str:
    from . import envelope as env_mod
    body = [ln for ln in env_mod.card_text(env, d).splitlines() if not ln.startswith("Reply in this thread")]
    tail = (f"Tap 'revoke {d[:12]}' to withdraw your unused approval." if verb == "revoke"
            else f"Tap 'approve {d[:12]}' or 'reject {d[:12]}'. Only a tap from your enrolled phone counts.")
    return "\n".join(body + [tail, binding_line(env, d)])


def bind_ts(now: float | None = None) -> str:
    return f"{(time.time() if now is None else now):.3f}"


def _card_text(card: dict) -> str:
    return "\n".join([str(card.get("title", "")), str(card.get("subtitle", "")), *map(str, card.get("options") or [])])


def card_sha(card: dict) -> str:
    """Hash of what the person saw: title, subtitle (the question) and the options."""
    return sha256_bytes(canonical_json({"title": card.get("title"), "subtitle": card.get("subtitle"),
                                        "options": card.get("options")}))


def answer_of(card: dict) -> str | None:
    for k in ("answeredText", "answered"):
        v = card.get(k)
        if isinstance(v, str) and v.strip():
            return v.strip()
    return None


# ---- normalising one MausBot message for ledger.record_decision ----------------------------------
def _ms_to_ts(at: Any) -> str:
    try:
        return f"{float(at) / 1000:.3f}"
    except (TypeError, ValueError):
        return "0"


def answered_session_id(ab: Any) -> str | None:
    """The answering session's id as the server recorded it (answeredBy.sessionId or session_id), else None."""
    if not isinstance(ab, dict):
        return None
    for k in ("sessionId", "session_id"):
        v = ab.get(k)
        if isinstance(v, str) and v.strip():
            return v.strip()
    return None


def normalize(msg: dict, *, thread_id: str, thread_ts: str, sessions: list[dict], people: dict) -> dict | None:
    """One thread message as a carrier message, or None when it cannot be a decision at all (no card, no
    decision-shaped text). The result carries everything `classify_answer` and `check_card` need, so both are
    pure functions."""
    from . import identity
    if not isinstance(msg, dict):
        return None
    card = msg.get("card") if isinstance(msg.get("card"), dict) else None
    base = {"ts": _ms_to_ts(msg.get("at", msg.get("createdAt"))), "thread_ts": thread_ts}
    if card is None:
        text = msg.get("text")
        if identity.parse_decision(text) is None and "approv" not in str(text or "").lower():
            return None
        return {**base, "text": text, "user": None,
                "mausbot": {"kind": "text", "thread_id": thread_id, "message_id": msg.get("id"), "role": msg.get("role"),
                            "via": msg.get("via")}}
    ab = card.get("answeredBy") if isinstance(card.get("answeredBy"), dict) else None
    devices = (people["carriers"].get(CARRIER) or {}).get("devices", [])
    # The device is found only by the session the server recorded as the answerer. A person key alone is shared by
    # every session of one email, so a fresh pairing of the same person must never pass as the enrolled phone.
    ab_sid = answered_session_id(ab)
    dev = next((x for x in devices if ab and ab.get("kind") == "session" and ab_sid
                and x["session_id"] == ab_sid and x["person_key"] == ab.get("person")), None)
    sess = next((s for s in sessions if dev and s.get("id") == dev["session_id"]), None)
    return {**base, "text": answer_of(card), "user": dev["session_id"] if dev else None,
            "mausbot": {"kind": "card", "thread_id": thread_id, "message_id": msg.get("id"), "role": msg.get("role"),
                        "request_id": card.get("requestId"), "request_type": card.get("requestType"),
                        "answered_by": ab, "device": dev,
                        "session": ({"id": sess.get("id"), "email": sess.get("email"), "token": bool(sess.get("token")),
                                     "scopes": sess.get("scopes")} if sess else None),
                        "dismissed": bool(card.get("dismissed")), "expired": bool(card.get("expired")),
                        "stopped": bool(card.get("stopped")), "card_text": _card_text(card),
                        "subtitle": card.get("subtitle"), "answered_session_id": ab_sid,
                        "options": list(card.get("options") or []), "card_sha256": card_sha(card)}}


def classify_answer(people: dict, msg: dict):
    """Who settled this card, and may it count as a person's decision? (identity.Author)"""
    from .identity import Author
    m = msg.get("mausbot") if isinstance(msg, dict) else None
    if not isinstance(m, dict):
        return Author(False, None, "not a MausBot message")
    if m.get("kind") != "card":
        return Author(False, None, "a typed MausBot line is not a decision: only a tap on the bound card from an "
                                   "enrolled device counts (any bot or local process can type)")
    if m.get("role") != "bot":
        return Author(False, None, "the card is not a bot-raised question card")
    for flag in ("dismissed", "expired", "stopped"):
        if m.get(flag):
            return Author(False, None, f"the card is {flag}")
    ab = m.get("answered_by")
    if not isinstance(ab, dict):
        return Author(False, None, "the card has no server-recorded answerer (unanswered, or answered by the bot itself)")
    kind = ab.get("kind")
    if kind == "loopback":
        return Author(False, None, "answered as loopback: on this server that is any local process, bots included")
    if kind == "worker":
        return Author(False, None, "answered by a service (worker), not a person's device")
    if kind == "bot":
        return Author(False, None, f"answered by the bot {ab.get('name')!r} on a person's behalf: never an approval")
    if kind != "session":
        return Author(False, None, f"answerer kind {kind!r} is not a paired session")
    if ab.get("via"):
        return Author(False, None, f"answered by {ab['via']}: only a tap on the card counts")
    if not m.get("answered_session_id"):
        return Author(False, None, "the server did not record the answering session id: a person key alone cannot "
                                   "tell the enrolled phone from another session of the same person")
    dev = m.get("device")
    if not dev:
        return Author(False, None, "the answering session is not enrolled in 09-mausbot/approval/devices.json")
    sess = m.get("session")
    if not sess:
        return Author(False, None, "the enrolled session is no longer listed by MausBot (revoked or unpaired)")
    if sess.get("token"):
        return Author(False, None, "the session is an access token, not a paired device")
    if person_key(sess) != ab.get("person") or dev.get("person_key") != ab.get("person"):
        return Author(False, None, "the answer's person key does not match the enrolled session")
    if dev.get("person") not in {p["id"] for p in people["people"]}:
        return Author(False, None, f"{dev.get('person')} is not in 05-brand/people.json")
    return Author(True, dev["person"], "enrolled MausBot device")


def check_card(msg: dict, env: dict, d: str, verb: str) -> tuple[bool, str]:
    """The card must show exactly the question generated for this digest (so no other caption, account or wording can
    sit above a correct binding line), carry a request id, and offer exactly the options for this decision."""
    m = msg.get("mausbot") or {}
    if binding_line(env, d) not in str(m.get("card_text", "")):
        return False, "the card does not show this request's binding line (other digest, changed asset or destination)"
    if m.get("subtitle") != card_question(env, d, "revoke" if verb == "revoke" else "approve"):
        return False, "the card question is not the exact text generated for this request (changed wording or caption)"
    if not str(m.get("request_id") or "").strip():
        return False, "the card has no request id"
    want = options_for(d, "revoke" if verb == "revoke" else "approve")
    if m.get("options") != want:
        return False, f"the card options are {m.get('options')!r}, not {want!r}"
    return True, "card bound"


def evidence_extra(msg: dict) -> dict:
    m = msg.get("mausbot") or {}
    return {"message_id": m.get("message_id"), "request_id": m.get("request_id"), "card_sha256": m.get("card_sha256"),
            "person_key": (m.get("answered_by") or {}).get("person"), "session_id": (m.get("device") or {}).get("session_id")}


# ---- the MausBot API (read only) ---------------------------------------------------------------
def base_url(people: dict | None = None) -> str:
    url = os.environ.get("OPENMAUSBOT_URL") or ((people or {}).get("carriers", {}).get(CARRIER) or {}).get("server") \
        or DEFAULT_URL
    host = urllib.parse.urlparse(url).hostname
    if host not in LOOPBACK_HOSTS:
        raise MausbotError(f"MausBot URL {url!r} is not on this computer: refusing")
    return url.rstrip("/")


def http_get(url: str) -> Any:
    req = urllib.request.Request(url, headers={"Accept": "application/json"}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=15) as r:      # noqa: S310 (loopback only, checked in base_url)
            return json.loads(r.read().decode("utf-8"))
    except Exception as exc:                                     # noqa: BLE001  any failure is a refusal upstream
        raise MausbotError(f"MausBot GET {url} failed: {exc}") from exc


def thread_messages(thread_id: str, *, people: dict | None = None, fetch: Fetch = http_get) -> list[dict]:
    body = fetch(f"{base_url(people)}/api/threads/{urllib.parse.quote(thread_id)}/messages?limit=200")
    msgs = body.get("messages") if isinstance(body, dict) else body
    if not isinstance(msgs, list):
        raise MausbotError("MausBot returned no message list")
    return msgs


def sessions(*, people: dict | None = None, fetch: Fetch = http_get) -> list[dict]:
    body = fetch(f"{base_url(people)}/api/auth/sessions")
    out = body.get("sessions") if isinstance(body, dict) else None
    if not isinstance(out, list):
        raise MausbotError("MausBot returned no session list")
    return out


# ---- live re-verification (called at consume time) ---------------------------------------------
def verify_evidence(people: dict, evidence: dict, *, fetch: Fetch = http_get,
                    git_check: Callable[[Path], tuple[bool, str]] | None = None) -> tuple[bool, str]:
    """Read the card again and confirm the same enrolled person still holds the same answer on the same card bytes,
    that the session is still listed, that devices.json is committed, and that no later reject or revoke card for this
    digest was settled by an enrolled person. Fails closed."""
    from . import identity
    entry = people["carriers"].get(CARRIER) or {}
    if not entry.get("enabled"):
        return False, f"carrier {CARRIER} is closed: {entry.get('reason')}"
    ok, why = (git_check or committed_check)(Path(entry["root"]))
    if not ok:
        return False, why
    try:
        thread, ts, mid = evidence["channel"], evidence["ts"], evidence["message_id"]
        thread_ts = evidence["thread_ts"]
    except KeyError as exc:
        return False, f"evidence is missing {exc}"
    try:
        msgs = thread_messages(thread, people=people, fetch=fetch)
        sess = sessions(people=people, fetch=fetch)
    except MausbotError as exc:
        return False, str(exc)
    raw = next((m for m in msgs if m.get("id") == mid), None)
    if raw is None:
        return False, "the approval card is no longer in the MausBot thread"
    msg = normalize(raw, thread_id=thread, thread_ts=thread_ts, sessions=sess, people=people)
    if msg is None:
        return False, "the approval message is no longer a card"
    author = classify_answer(people, msg)
    if not author.ok:
        return False, author.reason
    m = msg["mausbot"]
    if msg["ts"] != ts:
        return False, "the card's time changed"
    if m["card_sha256"] != evidence.get("card_sha256"):
        return False, "the card text or options changed"
    if (m["answered_by"] or {}).get("person") != evidence.get("person_key") or m["device"]["session_id"] != evidence.get("session_id"):
        return False, "the card was answered by a different person or session"
    if sha256_bytes(str(msg.get("text", "")).encode("utf-8")) != evidence.get("text_sha256"):
        return False, "the card's answer changed"
    want = (evidence.get("expect") or {}).get("short")
    if want is not None:
        if identity.parse_decision(msg.get("text")) != ("approve", want):
            return False, f"the card answer does not read 'approve {want}'"
        digest = evidence.get("digest") or ""
        if f"digest={digest}" not in m["card_text"] or not digest.startswith(want):
            return False, "the card is not bound to this digest"
        for other in msgs:
            if other.get("id") == mid:
                continue
            o = normalize(other, thread_id=thread, thread_ts=thread_ts, sessions=sess, people=people)
            if o is None or float(o["ts"]) <= float(ts):
                continue
            later = identity.parse_decision(o.get("text"))
            if later and later[0] in ("reject", "revoke") and later[1] == want and classify_answer(people, o).ok:
                return False, f"a later {later[0]} card for {want} was settled: run `engine gate ingest --carrier mausbot`"
    return True, "approval card re-verified on MausBot"


# ---- asking the Gatekeeper to raise the card ---------------------------------------------------
def card_request_text(env: dict, d: str, verb: str = "approve") -> str:
    q = card_question(env, d, verb)
    opts = options_for(d, verb)
    return ("GATE CARD REQUEST. Call your ask-the-person tool (ask_user) once, now. Use the question text between the "
            "markers exactly, character for character, and exactly these options in this order: "
            f"{json.dumps(opts)}. Do not answer the card yourself, do not add or reword options, do not summarise. "
            "A typed approval in this thread never counts; only Devin's tap on the card does.\n"
            "<<<QUESTION\n" + q + "\nQUESTION>>>")


def ask_gatekeeper(people: dict, env: dict, d: str, *, verb: str = "approve", task: str = "new",
                   run: Callable = subprocess.run, cli: Path | None = None) -> dict:
    """Send the card request to the Gatekeeper bot through the MausBot CLI. Returns {"thread_id"}."""
    from . import carriers
    entry = people["carriers"].get(CARRIER) or {}
    bot = entry.get("gatekeeper_bot_id")
    if not bot:
        raise MausbotError(f"{DEVICES_REL} names no gatekeeper_bot_id")
    cli = cli or Path(os.environ.get("OPENMAUSBOT_CLI") or DEFAULT_CLI)
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as fh:
        fh.write(card_request_text(env, d, verb))
        path = fh.name
    try:
        cmd = ["node", "--experimental-strip-types", str(cli), "send", "--bot", bot, "--task", task,
               "--title", f"Approval {d[:12]}", "--message-file", path, "--send-id", f"zs-gate-{verb}-{d[:24]}", "--json"]
        p = run(cmd, capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL, env=carriers.child_env())
    finally:
        os.unlink(path)
    try:                                   # the CLI prints one pretty-printed JSON object
        body = json.loads((p.stdout or "").strip())
        if not isinstance(body, dict):
            raise ValueError("not an object")
    except ValueError:
        raise MausbotError(f"openmausbot send gave no JSON (exit {p.returncode}): {(p.stderr or '')[:200]}") from None
    tid = body.get("taskId") or (body.get("result") or {}).get("taskId")
    if p.returncode != 0 or not tid:
        raise MausbotError(f"openmausbot send failed: {str(body)[:200]}")
    return {"thread_id": tid}
