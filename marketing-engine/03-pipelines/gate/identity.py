"""Human identity for approvals (SPEC 4.2 rule 2).

An approval is a carrier message (a Slack thread reply, or a Plane comment when that carrier is open)
written by a person whose ID is in 05-brand/people.json. Everything else is refused: a bot-authored
message, an app message, an edited message, an unknown ID, a journal file, a typed name, a screenshot.
`people.json` is re-read on every decision, so removing a person or closing a carrier takes effect at once.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from _lib import paths

CARRIERS = ("slack_thread", "plane_comment", "mausbot_card")
GATES = ("post", "send", "spend", "claim", "rights", "name_price", "code")
VERBS = ("approve", "reject", "revoke")
_DECISION = re.compile(r"^\s*(approve|reject|revoke)\s+([0-9a-f]{12})(?:\s|[.!]|:[a-z0-9_+\-]+:)*$", re.I)
SLACK_OK_SUBTYPES = (None, "thread_broadcast")


class PeopleError(ValueError):
    pass


@dataclass(frozen=True)
class Author:
    ok: bool
    person: str | None
    reason: str


def people_path(root: Path | None = None) -> Path:
    return (root or paths.engine_root()) / "05-brand" / "people.json"


def load(root: Path | None = None) -> dict:
    p = people_path(root)
    try:
        doc = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PeopleError(f"cannot read {p}: {exc}") from exc
    for key in ("carriers", "people", "gate_approvers", "bots"):
        if key not in doc:
            raise PeopleError(f"people.json is missing {key!r}")
    seen: set[str] = set()
    for person in doc["people"]:
        pid = person.get("id")
        if not pid or pid in seen:
            raise PeopleError(f"people.json: duplicate or missing person id {pid!r}")
        seen.add(pid)
    bots = doc["bots"]
    for person in doc["people"]:
        if person.get("slack_user_id") in bots.get("slack_user_ids", []) or \
           person.get("plane_user_id") in bots.get("plane_user_ids", []):
            raise PeopleError(f"people.json: {person['id']} shares an ID with a bot")
    # The MausBot card carrier opens only from 09-mausbot/approval/devices.json (enrolled sessions), never from
    # people.json, and is re-read with people.json on every decision.
    from . import mausbot
    doc["carriers"] = {**doc["carriers"], mausbot.CARRIER: mausbot.carrier_entry(p.parent.parent, doc)}
    return doc


def carrier_status(people: dict, carrier: str) -> tuple[bool, str]:
    if carrier not in CARRIERS:
        return False, f"{carrier!r} is not an approval carrier (only thread replies, Plane comments and MausBot card taps by an allowlisted human count)"
    c = people["carriers"].get(carrier) or {}
    if not c.get("enabled"):
        return False, f"carrier {carrier} is closed: {c.get('reason', 'not enabled in people.json')}"
    return True, "open"


def person_by_slack(people: dict, user_id: str) -> dict | None:
    return next((p for p in people["people"] if p.get("slack_user_id") and p["slack_user_id"] == user_id), None)


def person_by_plane(people: dict, user_id: str) -> dict | None:
    return next((p for p in people["people"] if p.get("plane_user_id") and p["plane_user_id"] == user_id), None)


def classify_slack(people: dict, msg: dict) -> Author:
    """Who wrote this Slack message, and may it count as a person's decision?"""
    if not isinstance(msg, dict):
        return Author(False, None, "message is not an object")
    bots = people["bots"]
    if msg.get("bot_id") or msg.get("bot_profile") or msg.get("app_id"):
        return Author(False, None, "bot-authored message (bot_id, bot_profile or app_id present)")
    if msg.get("subtype") not in SLACK_OK_SUBTYPES:
        return Author(False, None, f"message subtype {msg.get('subtype')!r} is not a plain human reply")
    if msg.get("edited"):
        return Author(False, None, "message was edited: an edited reply never counts")
    uid = msg.get("user")
    if not isinstance(uid, str) or not uid:
        return Author(False, None, "message has no user ID")
    if uid in bots.get("slack_user_ids", []):
        return Author(False, None, f"{uid} is a bot user")
    person = person_by_slack(people, uid)
    if person is None:
        return Author(False, None, f"user {uid} is not in 05-brand/people.json")
    return Author(True, person["id"], "allowlisted human")


def classify_plane(people: dict, comment: dict) -> Author:
    if not isinstance(comment, dict):
        return Author(False, None, "comment is not an object")
    bots = people["bots"]
    if comment.get("external_source") or comment.get("external_id"):
        return Author(False, None, "comment came from an integration (external_source set)")
    actor = comment.get("actor") or comment.get("created_by")
    if not isinstance(actor, str) or not actor:
        return Author(False, None, "comment has no actor")
    if comment.get("created_by") and comment.get("actor") and comment["created_by"] != comment["actor"]:
        return Author(False, None, "comment actor and created_by differ")
    if actor in bots.get("plane_user_ids", []):
        return Author(False, None, f"{actor} is a bot user")
    person = person_by_plane(people, actor)
    if person is None:
        return Author(False, None, f"user {actor} is not in 05-brand/people.json")
    return Author(True, person["id"], "allowlisted human")


def classify(people: dict, carrier: str, msg: dict) -> Author:
    ok, why = carrier_status(people, carrier)
    if not ok:
        return Author(False, None, why)
    if carrier == "mausbot_card":
        from . import mausbot
        return mausbot.classify_answer(people, msg)
    return classify_slack(people, msg) if carrier == "slack_thread" else classify_plane(people, msg)


def approvers_for(people: dict, gate: str, surface: str | None = None) -> list[str]:
    ga = people["gate_approvers"].get(gate)
    if not isinstance(ga, dict):
        return []
    if surface and surface in (ga.get("surfaces") or {}):
        return list(ga["surfaces"][surface])
    return list(ga.get("default", []))


def parse_decision(text: Any) -> tuple[str, str] | None:
    """('approve'|'reject'|'revoke', 12 hex) when the whole reply is a decision, else None."""
    if not isinstance(text, str):
        return None
    m = _DECISION.match(text)
    return (m.group(1).lower(), m.group(2).lower()) if m else None


def ttl_hours(people: dict) -> float:
    pol = people.get("policy", {})
    ttl = float(pol.get("approval_ttl_hours", 72))
    return min(ttl, float(pol.get("approval_max_ttl_hours", 168)))


def max_ttl_hours(people: dict) -> float:
    return float(people.get("policy", {}).get("approval_max_ttl_hours", 168))
