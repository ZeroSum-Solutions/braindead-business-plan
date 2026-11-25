#!/usr/bin/env python3
"""Local Slack bridge for MausBot jobs (audit 2026-11-19, action 7).

    bridge.py post --channel alerts|inbox --text "..." [--bot NAME | --bot-id ID] [--thread-id ID] [--json]
    bridge.py readback --channel alerts|inbox --ts TS --text "..."
    bridge.py link [--bot NAME | --bot-id ID]

`post` finds the MausBot job the caller runs in, adds its link to the line, posts through ~/bin/zs-slack (internal
channels only: #agent-alerts, #agent-inbox), then reads its own message back from Slack with
conversations.history (03-pipelines/ops/slack_read.py, read only) and compares the text. It writes one receipt line
to ~/.local/state/zs-agent-business/mausbot-bridge/receipts.jsonl (a hash of the text, never the text).

Job link, in this order: --thread-id; $OMB_THREAD_ID; the bot's running routine run (GET /api/routines); the bot's
own chat thread. The line names both the web link and the app link; a loopback web link is marked "this Mac only"
(set OMB_LINK_BASE to a phone-reachable address once that route is proven).

A retry of the same line by the same job (same run or thread, same text) within ZS_BRIDGE_DEDUP_S (6 h) does not
post again: it reads back the message the first post made, by its recorded ts.

Exit codes: 0 posted and verified, 1 posted but the readback failed, 3 not posted, 2 usage.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ENGINE / "03-pipelines"))

from _lib.secrets_scan import redact  # noqa: E402
from ops import slack_read  # noqa: E402

API = os.environ.get("OMB_API", "http://127.0.0.1:8799")
# The base for the job's web link in Slack. OMB_API is loopback, which opens only on this Mac; set OMB_LINK_BASE to an
# address a phone can reach (a tailnet name, say) once that route is proven. Until then the line says "this Mac only".
LINK_BASE = os.environ.get("OMB_LINK_BASE") or API
DEDUP_S = int(os.environ.get("ZS_BRIDGE_DEDUP_S", "21600"))   # one job's same line posts once per 6 h
CHANNELS = ("alerts", "inbox")        # the bridge never posts anywhere else
TS_RE = re.compile(r"posted ts=(\d{9,}\.\d{3,})")
MAX_LEN = 3000


def _slack_cmd() -> list[str]:
    o = os.environ.get("ZS_BRIDGE_SLACK_CMD")    # tests point this at a fake zs-slack
    return o.split() if o else [str(Path.home() / "bin" / "zs-slack")]


def is_local(url: str | None) -> bool:
    from urllib.parse import urlparse
    host = (urlparse(url or "").hostname or "").lower()
    return host in ("127.0.0.1", "localhost", "::1") or host.startswith("127.")


def alert_key(channel: str, link: dict, text: str) -> str:
    """Stable for one job and one message: the same routine retrying the same line gets the same key."""
    job = link.get("run") or link.get("thread") or link.get("bot") or "-"
    body = " ".join(redact(text).split())
    return hashlib.sha256(f"{channel}|{job}|{body}".encode()).hexdigest()[:24]


def recent_receipt(key: str, now: datetime, window_s: int = DEDUP_S) -> dict | None:
    """The newest posted receipt with this key inside the window, so a retry re-reads that message, not a new one."""
    try:
        lines = receipts_path().read_text(encoding="utf-8").splitlines()
    except OSError:
        return None
    for ln in reversed(lines):
        try:
            r = json.loads(ln)
            at = datetime.fromisoformat(r["at"])
        except (ValueError, KeyError, TypeError):
            continue
        if r.get("key") == key and r.get("posted") and r.get("ts") and (now - at).total_seconds() < window_s:
            return r
    return None


def receipts_path() -> Path:
    o = os.environ.get("ZS_BRIDGE_STATE_DIR")
    d = Path(o) if o else Path.home() / ".local/state/zs-agent-business/mausbot-bridge"
    d.mkdir(parents=True, exist_ok=True)
    return d / "receipts.jsonl"


def _get(path: str) -> dict:
    with urllib.request.urlopen(API + path, timeout=15) as r:
        return json.loads(r.read() or b"{}")


def resolve_bot(name: str | None, bot_id: str | None, get=_get) -> dict | None:
    bid = bot_id or os.environ.get("OMB_BOT_ID")
    d = get("/api/bots")
    bots = d.get("bots") if isinstance(d, dict) else d
    for b in bots or []:
        if (bid and b.get("id") == bid) or (not bid and name and b.get("name") == name):
            return b
    return None


def job_link(*, bot_name: str | None = None, bot_id: str | None = None, thread_id: str | None = None,
             get=_get) -> dict:
    """{thread, bot, source, web, app}. Never raises; source "none" when nothing could be found."""
    tid, src, bot = thread_id or os.environ.get("OMB_THREAD_ID"), None, None
    src = "argument" if thread_id else ("env" if tid else None)
    try:
        bot = resolve_bot(bot_name, bot_id, get)
    except (OSError, ValueError, urllib.error.URLError):
        bot = None
    bid = (bot or {}).get("id") or bot_id or os.environ.get("OMB_BOT_ID")
    run_id = None
    if not tid and bid:
        try:
            runs = get("/api/routines").get("runs") or []
            live = [r for r in runs if r.get("botId") == bid and r.get("status") == "running" and r.get("threadId")]
            live.sort(key=lambda r: r.get("startedAt") or 0, reverse=True)
            if live:
                tid, src, run_id = live[0]["threadId"], "routine run", live[0].get("id")
        except (OSError, ValueError, urllib.error.URLError, AttributeError):
            pass
    if not tid and bot and bot.get("threadId"):
        tid, src = bot["threadId"], "bot thread"
    if not tid:
        return {"thread": None, "bot": bid, "source": "none", "web": None, "app": None}
    q = f"?bot={bid}" if bid else ""
    return {"thread": tid, "bot": bid, "run": run_id, "source": src,
            "web": f"{LINK_BASE.rstrip('/')}/?thread={tid}" + (f"&bot={bid}" if bid else ""),
            "app": f"openmausbot://thread/{tid}{q}"}


def compose(text: str, link: dict, bot_label: str | None) -> str:
    who = f"[{bot_label}] " if bot_label else ""
    line = who + " ".join(redact(text).split())
    if link.get("web"):
        where = "this Mac only; " if is_local(link["web"]) else ""
        line += f" | job: {link['web']} ({where}app: {link['app']})"
    return line[:MAX_LEN]


def post_line(channel: str, line: str) -> tuple[str | None, str]:
    try:
        cp = subprocess.run([*_slack_cmd(), channel, line], capture_output=True, text=True, timeout=60,
                            stdin=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError) as exc:
        return None, f"zs-slack could not run: {type(exc).__name__}"
    out = (cp.stdout + cp.stderr).strip()
    m = TS_RE.search(out)
    if cp.returncode != 0 or not m:
        return None, redact(out)[:300] or f"zs-slack rc {cp.returncode}"
    return m.group(1), "posted"


def readback(channel: str, ts: str, line: str, *, fetch=None, token: str | None = None,
             tries: int = 3, wait_s: float = 2.0) -> dict:
    """Read one message back from Slack and compare its text with what we posted. Read only."""
    res = {"channel": channel, "ts": ts, "verified": False, "problem": None}
    if fetch is None:
        tok = token if token is not None else slack_read.read_token()
        if not tok:
            res["problem"] = "the Slack bot token could not be read from ZS Vault"
            return res
        fetch = slack_read._http_fetch(tok)
    for i in range(tries):        # Slack can take a moment to index a fresh message
        found, err = slack_read.history(slack_read.CHANNELS[channel], ts, ts, fetch=fetch)
        if err:
            res["problem"] = f"conversations.history failed: {err}"
        elif ts not in found:
            res["problem"] = f"Slack has no message at ts {ts}"
        elif slack_read._norm(found[ts]) != slack_read._norm(line):
            res["problem"] = "the Slack text differs from the posted line"
            return res
        else:
            res["verified"], res["problem"] = True, None
            return res
        if i < tries - 1:
            time.sleep(wait_s)
    return res


def _receipt(row: dict) -> None:
    with open(receipts_path(), "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, sort_keys=True) + "\n")


def cmd_post(ns, *, get=_get, fetch=None) -> tuple[int, dict]:
    link = job_link(bot_name=ns.bot, bot_id=ns.bot_id, thread_id=ns.thread_id, get=get)
    line = compose(ns.text, link, ns.bot)
    now = datetime.now(timezone.utc)
    key = alert_key(ns.channel, link, ns.text)
    prior = recent_receipt(key, now)
    if prior is not None:
        # the same job already posted this line: verify that message again instead of posting a duplicate
        ts, detail, reused = prior["ts"], "already posted", True
    else:
        ts, detail = post_line(ns.channel, line)
        reused = False
    row = {"at": now.isoformat(timespec="seconds"), "channel": ns.channel, "bot": link.get("bot"),
           "thread": link.get("thread"), "run": link.get("run"), "link_source": link.get("source"), "ts": ts, "key": key,
           "reused_ts": reused, "text_sha256": hashlib.sha256(line.encode()).hexdigest(), "posted": ts is not None}
    if ts is None:
        row.update(verified=False, problem=detail)
        _receipt(row)
        return 3, {**row, "link": link}
    rb = readback(ns.channel, ts, line, fetch=fetch)
    row.update(verified=rb["verified"], problem=rb["problem"])
    _receipt(row)
    return (0 if rb["verified"] else 1), {**row, "link": link}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="MausBot -> internal Slack bridge with readback")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("post")
    p.add_argument("--channel", required=True, choices=CHANNELS)
    p.add_argument("--text", required=True)
    p.add_argument("--bot"); p.add_argument("--bot-id"); p.add_argument("--thread-id")
    r = sub.add_parser("readback")
    r.add_argument("--channel", required=True, choices=CHANNELS); r.add_argument("--ts", required=True)
    r.add_argument("--text", required=True)
    l = sub.add_parser("link"); l.add_argument("--bot"); l.add_argument("--bot-id"); l.add_argument("--thread-id")
    ns = ap.parse_args(argv)
    if ns.cmd == "post":
        if not ns.text.strip():
            print(json.dumps({"posted": False, "problem": "empty text"}))
            return 2
        code, out = cmd_post(ns)
    elif ns.cmd == "readback":
        out = readback(ns.channel, ns.ts, ns.text)
        code = 0 if out["verified"] else 1
    else:
        out, code = job_link(bot_name=ns.bot, bot_id=ns.bot_id, thread_id=ns.thread_id), 0
    print(json.dumps(out, sort_keys=True, default=str))
    return code


if __name__ == "__main__":
    sys.exit(main())
