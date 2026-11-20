"""Read-only Slack read-back for the failure alerts (J1, finding P13-J1-7).

A receipt that says `sent: true, detail: "posted ts=..."` is only a claim in `data/runs.jsonl`. This module asks Slack
itself: `conversations.history` on #agent-alerts for the receipt's timestamp, then compares the text Slack holds with the
line the receipt names. A fabricated receipt (a ts that Slack has no message for, or a message with other text) fails.

Read only: the one Slack method used is `conversations.history` (a GET). Nothing is posted. The bot token comes from
ZS Vault (entry `slack_zs_agents_bot`, read in a subprocess with a clean environment); it stays in this process, goes in an
Authorization header and is never printed, logged or put in argv. If the token cannot be read, or Slack cannot be reached,
the answer is "not verified", never "verified".
"""
from __future__ import annotations

import html
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Callable

API = "https://slack.com/api/conversations.history"
TOKEN_VAULT_ID = "slack_zs_agents_bot"
CHANNELS = {"alerts": "C0CGG0R476G", "inbox": "C0CGC45FS2E"}   # same ids as ~/bin/zs-slack
TS_RE = re.compile(r"posted ts=(\d{9,}\.\d{3,})")
PAGE = 200
RETRIES = 1
RETRY_WAIT_S = 2.0

Fetch = Callable[[dict], dict]


def read_token() -> str:
    """The bot token from ZS Vault, or "" when it cannot be read. Never raises, never prints."""
    env = {k: v for k, v in os.environ.items() if k in ("HOME", "PATH", "USER", "LOGNAME", "TMPDIR", "SHELL")}
    try:
        cp = subprocess.run(["zsvault", "get", TOKEN_VAULT_ID], capture_output=True, text=True, timeout=30,
                            stdin=subprocess.DEVNULL, env=env)
    except (OSError, subprocess.SubprocessError):
        return ""
    tok = cp.stdout.strip() if cp.returncode == 0 else ""
    return tok if tok and "\n" not in tok else ""


def _http_fetch(token: str) -> Fetch:
    def fetch(params: dict) -> dict:
        req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params),
                                     headers={"Authorization": f"Bearer {token}"}, method="GET")
        err = "slack error"
        for attempt in range(RETRIES + 1):   # one retry: the 2026-11-19 audit saw a one-off URLError
            try:
                with urllib.request.urlopen(req, timeout=20) as resp:
                    data = json.load(resp)
            except (OSError, ValueError, urllib.error.URLError) as exc:
                reason = getattr(exc, "reason", None)
                err = f"{type(exc).__name__}: {reason}" if reason is not None else type(exc).__name__
                if attempt < RETRIES:
                    time.sleep(RETRY_WAIT_S)
                continue
            return data if isinstance(data, dict) else {"ok": False, "error": "unreadable response"}
        return {"ok": False, "error": err}
    return fetch


def history(channel: str, oldest: str, latest: str, *, fetch: Fetch) -> tuple[dict[str, str], str | None]:
    """{ts: text} for every message in [oldest, latest] of one channel (all pages), and an error name or None."""
    out: dict[str, str] = {}
    cursor = ""
    for _ in range(50):
        params = {"channel": channel, "oldest": oldest, "latest": latest, "inclusive": "true", "limit": str(PAGE)}
        if cursor:
            params["cursor"] = cursor
        d = fetch(params)
        if d.get("ok") is not True:
            return out, str(d.get("error") or "slack error")
        for m in d.get("messages") or []:
            if isinstance(m, dict) and isinstance(m.get("ts"), str):
                out[m["ts"]] = str(m.get("text") or "")
        cursor = str(((d.get("response_metadata") or {}).get("next_cursor")) or "")
        if d.get("has_more") is not True or not cursor:
            return out, None
    return out, "too many pages"


def _norm(text: str) -> str:
    """Slack stores `&`, `<`, `>` as entities and may add link markup; compare on plain text."""
    t = html.unescape(text)
    t = re.sub(r"<([a-z][a-z0-9+.-]*://[^|>]+)(\|[^>]*)?>", r"\1", t)   # any scheme: app links too
    return re.sub(r"\s+", " ", t).strip()


def receipts(runs_path: Path) -> list[dict]:
    """Every alert receipt in the runs table that claims `sent: true`, with its ts and the line it names."""
    rows: list[dict] = []
    try:
        lines = runs_path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return rows
    for ln in lines:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        a = (r.get("data") or {}).get("alert") if isinstance(r, dict) else None
        if not isinstance(a, dict) or a.get("sent") is not True:
            continue
        m = TS_RE.fullmatch(str(a.get("detail") or "").strip())
        rows.append({"run_id": r.get("run_id"), "ts": m.group(1) if m else None, "line": a.get("line")})
    return rows


def readback(runs_path: Path, *, channel: str = "alerts", fetch: Fetch | None = None, token: str | None = None) -> dict:
    """Read every sent alert receipt back from Slack. `verified` is true only when there is at least one receipt, Slack
    answered, and each receipt's ts exists in the channel with the same text. Anything else lists the problem."""
    recs = receipts(runs_path)
    res = {"channel": channel, "receipts": len(recs), "verified": False, "problems": [], "matched": 0}
    if channel not in CHANNELS:
        res["problems"].append(f"unknown channel {channel}")
        return res
    if not recs:
        res["problems"].append("no sent receipts to read back")
        return res
    bad = [r for r in recs if not r["ts"] or not isinstance(r["line"], str) or not r["line"].strip()]
    for r in bad:
        res["problems"].append(f"{r['run_id']}: receipt has no ts or no line")
    good = [r for r in recs if r not in bad]
    if good:
        if fetch is None:
            tok = token if token is not None else read_token()
            if not tok:
                res["problems"].append("the Slack bot token could not be read from ZS Vault")
                return res
            fetch = _http_fetch(tok)
        stamps = sorted(r["ts"] for r in good)
        found, err = history(CHANNELS[channel], stamps[0], stamps[-1], fetch=fetch)
        if err:
            res["problems"].append(f"Slack conversations.history failed: {err}")
            return res
        for r in good:
            if r["ts"] not in found:
                res["problems"].append(f"{r['run_id']}: Slack has no message at ts {r['ts']}")
            elif _norm(found[r["ts"]]) != _norm(r["line"]):
                res["problems"].append(f"{r['run_id']}: the Slack text at ts {r['ts']} differs from the receipt line")
            else:
                res["matched"] += 1
    res["verified"] = not res["problems"] and res["matched"] == len(recs)
    return res
