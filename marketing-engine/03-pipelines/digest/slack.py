"""Post the digest card to #agent-inbox (an internal channel that needs no approval) and keep the receipt.

`zs-slack inbox "<msg>"` prints `posted ts=<ts>` on success and exits 1 with `zs-slack error: <why>` otherwise.
The receipt file records the ts, the text hash and the output folder, so a repeat run does not post twice."""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

from _lib.atomic import atomic_write_json

ZS_SLACK = os.path.expanduser("~/bin/zs-slack")
RECEIPT = "slack-receipt.json"


def card_text(d: dict, out_dir: Path) -> str:
    top = d["outliers"][0] if d["outliers"] else None
    idea = d["ideas"][0] if d["ideas"] else None
    c = d["counts"]
    lines = [f'Weekly intel digest, week of {d["week_of"]}']
    if top:
        lines.append(f'Top outlier: {top["creator"]}, "{top["hook"]}", {top["score"]}x its median.')
    if idea:
        lines.append(f'Top idea: "{idea["hook"]}" ({idea["pillar"]}). Footage needed: {idea["needs_footage"]}')
    lines.append(f'Inside: {c["outliers"]} outliers, {c["signals"]} signals, {c["rising"]} rising keywords, {c["aeo"]} AEO changes, {c["ideas"]} ranked ideas.')
    if c["aeo"] < 3:
        lines.append(f'AEO is short: only {c["aeo"]} confirmed change(s); nothing was added to reach three.')
    if d.get("watchlist_note"):
        lines.append("Waiting on a person: approve the creator watchlist by replying 'approve <digest>' in the thread of the watchlist card in #agent-inbox.")
    lines.append(f"Open: {out_dir}/digest.html")
    return "\n".join(lines)


def _run_cli(text: str) -> tuple[int, str]:
    p = subprocess.run([ZS_SLACK, "inbox", text], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
    return p.returncode, (p.stdout + p.stderr).strip()


def post(d: dict, out_dir: Path, *, runner: Callable[[str], tuple[int, str]] | None = None, repost: bool = False,
         now: datetime | None = None) -> dict:
    out_dir = Path(out_dir)
    text = card_text(d, out_dir)
    digest_sha = hashlib.sha256((out_dir / "digest.md").read_bytes()).hexdigest() if (out_dir / "digest.md").exists() else None
    path = out_dir / RECEIPT
    if path.exists() and not repost:
        prev = json.loads(path.read_text(encoding="utf-8"))
        if prev.get("ok") and prev.get("digest_md_sha256") == digest_sha:
            return {**prev, "skipped": "already posted for these bytes"}
    code, out = (runner or _run_cli)(text)
    m = re.search(r"posted ts=([0-9.]+)", out)
    receipt = {"channel": "agent-inbox", "command": "zs-slack inbox <card text>", "ok": code == 0 and bool(m), "ts": m.group(1) if m else None,
               "response": out[:300], "text": text, "text_sha256": hashlib.sha256(text.encode()).hexdigest(), "digest_md_sha256": digest_sha,
               "posted_at": (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ")}
    atomic_write_json(path, receipt)
    return receipt
