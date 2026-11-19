"""Read-only Slack helper. Runs under `zsvault run --env SLACK_TOKEN=slack_zs_agents_bot -- python slack_read.py ...`
so the token is in the environment and never in argv or output. It can only read: conversations.replies and
auth.test. It writes JSON to stdout.

    slack_read.py replies <channel> <thread_ts>
    slack_read.py whoami
"""
from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request

API = "https://slack.com/api/"


def call(method: str, params: dict) -> tuple[dict, dict]:
    req = urllib.request.Request(API + method, data=urllib.parse.urlencode(params).encode(),
                                 headers={"Authorization": "Bearer " + os.environ["SLACK_TOKEN"],
                                          "Content-Type": "application/x-www-form-urlencoded"})
    with urllib.request.urlopen(req, timeout=20) as r:                       # noqa: S310  (slack.com only)
        return json.loads(r.read()), dict(r.headers)


def main(argv: list[str]) -> int:
    if not os.environ.get("SLACK_TOKEN"):
        print(json.dumps({"ok": False, "error": "no_token"}))
        return 2
    if argv[:1] == ["replies"] and len(argv) == 3:
        msgs: list[dict] = []
        cursor = None
        for _ in range(10):
            params = {"channel": argv[1], "ts": argv[2], "limit": "200", "inclusive": "true"}
            if cursor:
                params["cursor"] = cursor
            body, _h = call("conversations.replies", params)
            if not body.get("ok"):
                print(json.dumps({"ok": False, "error": body.get("error"), "needed": body.get("needed")}))
                return 1
            msgs += body.get("messages", [])
            cursor = (body.get("response_metadata") or {}).get("next_cursor")
            if not cursor:
                break
        print(json.dumps({"ok": True, "messages": msgs}))
        return 0
    if argv[:1] == ["whoami"]:
        body, h = call("auth.test", {})
        scopes = h.get("x-oauth-scopes") or h.get("X-OAuth-Scopes") or ""
        print(json.dumps({"ok": body.get("ok"), "user_id": body.get("user_id"), "bot_id": body.get("bot_id"),
                          "team": body.get("team"), "scopes": [s for s in scopes.split(",") if s],
                          "error": body.get("error")}))
        return 0 if body.get("ok") else 1
    print(json.dumps({"ok": False, "error": "usage"}))
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
