"""Carrier test (SPEC 4.2 rule 2): which channel can carry a person's approval that a bot cannot forge?

Two questions, answered by live read-only calls plus one probe post to Devin's private channel #agent-inbox:

  1. Slack thread reply: can the bot read replies in a thread? Does a reply by the bot itself carry the
     markers (`bot_id`, `bot_profile`, `app_id`) the gate refuses? Does a reply by a person carry none?
  2. Plane comment: does an agent comment come from a user distinct from a person? It does only if an agent
     has its own Plane key. The vault holds one key, and it authenticates as Devin.

Result: `08-audit/gate-tests/carrier.json`. No secret is read into this process: the tokens stay inside
`zsvault run` children, which print ids and scope names only.
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

from _lib import paths
from _lib.atomic import atomic_write_json

from . import carriers, identity

PLANE_SNIPPET = r"""
import json, os, urllib.request
req = urllib.request.Request(os.environ["ZS_PLANE_URL"] + "/api/v1/users/me/", headers={"X-API-Key": os.environ["PLANE_API_KEY"]})
try:
    with urllib.request.urlopen(req, timeout=20) as r:
        d = json.loads(r.read())
    print(json.dumps({"ok": True, "id": d.get("id"), "is_bot": d.get("is_bot")}))
except Exception as exc:
    print(json.dumps({"ok": False, "error": type(exc).__name__}))
"""
PLANE_URL = "https://devdevs-mac-mini-worker.tail908c18.ts.net:8443"


def _out_path(args) -> Path:
    return Path(args.out) if getattr(args, "out", None) else paths.engine_root() / "08-audit" / "gate-tests" / "carrier.json"


def _zs_slack(*argv: str) -> str:
    p = subprocess.run(["zs-slack", *argv], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL,
                       env=carriers.child_env())
    lines = (p.stdout or "").strip().splitlines()
    last = lines[-1] if lines else ""
    if p.returncode != 0 or not last.startswith("posted ts="):
        raise carriers.CarrierError(f"zs-slack failed: {last or p.stderr.strip()[:200]}")
    return last.split("ts=", 1)[1].strip()


def plane_probe(people: dict) -> dict:
    cmd = ["zsvault", "run", "--env", "PLANE_API_KEY=plane_mini_api", "--", sys.executable, "-c", PLANE_SNIPPET]
    env = {"PATH": f"{Path.home()}/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin", "ZS_PLANE_URL": PLANE_URL,
           "HOME": str(Path.home())}
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=60, env=env, stdin=subprocess.DEVNULL)
        body = json.loads(p.stdout.strip().splitlines()[-1])
    except (OSError, subprocess.TimeoutExpired, ValueError, IndexError) as exc:
        return {"ok": False, "error": f"probe did not run: {exc}", "carrier": "unknown"}
    if not body.get("ok"):
        return {"ok": False, "error": body.get("error"), "carrier": "unknown"}
    uid = body["id"]
    person = identity.person_by_plane(people, uid)
    bots = uid in people["bots"].get("plane_user_ids", [])
    return {"ok": True, "vault_key": "plane_mini_api", "key_authenticates_as_user_id": uid,
            "is_bot_flag": body.get("is_bot"), "is_allowlisted_person": person["id"] if person else None,
            "is_known_agent_user": bots,
            "agent_users_in_plane": len(people["bots"].get("plane_user_ids", [])),
            "agent_users_with_own_key": 0,
            "finding": ("The only Plane key in the vault authenticates as an allowlisted person. A comment an agent writes "
                        "with it is authored by that person, so it cannot be told from a human comment.")
            if person else "the key is not a person's user",
            "carrier": "closed" if person or not bots else "open",
            "to_open": ("Give an agent its own Plane user and API key in ZS Vault, list that user in people.json bots, "
                        "then set carriers.plane_comment.enabled to true and bind decisions to a specific issue.")}


def slack_probe(people: dict, *, post: bool, state: dict) -> dict:
    ch = people["carriers"]["slack_thread"]["channel_ids"][0]
    s = dict(state.get("slack", {}))
    s["channel"] = ch
    who = carriers.slack_whoami()
    s["bot"] = {"user_id": who.get("user_id"), "bot_id": who.get("bot_id"), "scopes": who.get("scopes")}
    scopes = set(who.get("scopes") or [])
    s["can_read_private_thread_replies_scope"] = "groups:history" in scopes
    s["has_files_write"] = "files:write" in scopes
    s["has_users_read"] = "users:read" in scopes
    if post:
        card = _zs_slack("inbox", "GATE CARRIER TEST (probe card, no action needed). Devin: please reply in this thread with the single word  approve  to finish the carrier test. The bot posts one reply below to show the gate refuses bot replies.")
        time.sleep(1.2)
        bot_reply = _zs_slack("--thread", card, "inbox", "approve 000000000000")
        s["probe"] = {"card_ts": card, "bot_reply_ts": bot_reply}
    probe = s.get("probe")
    if probe:
        msgs = carriers.slack_replies(ch, probe["card_ts"])
        replies = [m for m in msgs if str(m.get("ts")) != probe["card_ts"]]
        s["replies_read"] = len(replies)
        s["bot_can_read_replies"] = any(str(m.get("ts")) == probe.get("bot_reply_ts") for m in replies)
        seen = []
        for m in replies:
            a = identity.classify(people, "slack_thread", m)
            seen.append({"ts": m.get("ts"), "user": m.get("user"), "has_bot_id": bool(m.get("bot_id")),
                         "has_app_id": bool(m.get("app_id")), "has_bot_profile": bool(m.get("bot_profile")),
                         "subtype": m.get("subtype"), "gate_accepts_as_human": a.ok, "gate_person": a.person,
                         "gate_reason": a.reason})
        s["replies"] = seen
        bot = next((r for r in seen if r["ts"] == probe.get("bot_reply_ts")), None)
        s["bot_reply_refused_by_gate"] = bool(bot and not bot["gate_accepts_as_human"])
        human = [r for r in seen if r["gate_accepts_as_human"]]
        s["human_reply"] = ({"status": "received", "person": human[0]["gate_person"], "ts": human[0]["ts"]}
                            if human else {"status": "pending"})
    return s


def run(args) -> int:
    people = identity.load()
    out = _out_path(args)
    state = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    res = {"schema": "zs-carrier-test/1", "probed_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "question": "Can a person's approval reach the gate through a carrier that a bot cannot write?"}
    try:
        res["slack"] = slack_probe(people, post=args.post, state=state)
    except carriers.CarrierError as exc:
        res["slack"] = {"error": str(exc), "carrier": "unknown"}
    res["plane_comment"] = plane_probe(people)
    sl = res["slack"]
    slack_ok = bool(sl.get("can_read_private_thread_replies_scope") and sl.get("bot_reply_refused_by_gate"))
    res["carriers"] = {
        "slack_thread": "open" if slack_ok else "unproven",
        "plane_comment": res["plane_comment"].get("carrier", "unknown"),
    }
    human = (sl.get("human_reply") or {}).get("status")
    res["human_reply"] = {
        "status": human or "pending",
        "needed": ("One person in 05-brand/people.json replies `approve` in the probe thread (Devin's Slack user "
                   "U0BUD0MBFBN is the only person with a Slack ID today). Then run `bin/engine gate carrier --read`."),
        "also_needed": ("Alex and Meagan: add their Slack user IDs to 05-brand/people.json and invite them to #agent-inbox "
                        "(the bot has no users:read scope, so an agent cannot look the IDs up)."),
    }
    res["residual"] = [
        "A person with Slack workspace admin could post as another person. The gate trusts the Slack login.",
        "The Slack bot token sits in ZS Vault; whoever holds a person's Slack session holds that person's approval.",
        "The audit chain does not detect deleting its newest rows; pin the head hash outside the repo.",
    ]
    res["decision"] = ("Slack thread reply by an allowlisted person is the one open carrier. Plane comments stay closed "
                       "until an agent has its own Plane user.") if slack_ok else "Slack carrier is not proven yet"
    atomic_write_json(out, res)
    print(json.dumps(res, indent=2, sort_keys=True))
    return 0
