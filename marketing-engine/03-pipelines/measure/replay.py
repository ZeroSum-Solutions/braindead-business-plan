"""`engine measure import --replay`: load the rehearsal posts and their reads from `replay/` into the rehearsal store.

Never touches the live store: every row carries `rehearsal: true` and the label `internal_rehearsal`. Safe to run twice:
every row has an idempotency key, so the second run writes nothing and reports the same counts as "deduped".
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from _lib.data import Store

from . import store as mstore
from .parsers import parse_file
from .windows import parse_ts

REPLAY_DIR = Path(__file__).resolve().parent / "replay"
LABEL = "internal_rehearsal"
PROMPTS = {"scriptwriter": "scriptwriter-v1.1.0", "mentor": "mentor-v1.1.0", "editor": "editor-v1.1.0"}
MODELS = {"script": "claude-opus-5-5", "critique": ["gpt-6.1-sol", "gemini-4-carbon-high"], "merge": "claude-opus-5-5"}


def _seed_posts(store: Store, doc: dict) -> dict:
    live_by_day = {s.get("day"): s["id"] for s in store.read("scripts", rehearsal=False)}
    counts = {"scripts": 0, "posts": 0, "specs": 0}
    sid, pid = {}, {}
    for s in doc["scripts"]:
        row = {"version": 1, "status": "draft", "day": s["day"], "pillar": s["pillar"], "ending_type": s["ending_type"],
               "text": f"[{LABEL}] structure of week-plan day {s['day']} ({s['pillar']}, {s['format']}, {s['length_s']} s); no script text is used.",
               "source_url": mstore.REH_SOURCE_URL, "rights_note": mstore.REH_RIGHTS,
               "data": {"label": LABEL, "format": s["format"], "hook_type": s["hook_type"], "rehearsal_key": s["key"],
                        "mirrors": live_by_day.get(s["day"])}}
        r = store.append("scripts", row, rehearsal=True, idempotency_key=f"rehearsal:p11:script:{s['key']}")
        counts["scripts"] += r.written
        sid[s["key"]] = r.row["id"]
    by_key = {s["key"]: s for s in doc["scripts"]}
    for p in doc["posts"]:
        row = {"script_id": sid[p["script"]], "platform": p["platform"], "url": p["url"], "posted_at": p["posted_at"],
               "approved_by": LABEL, "approval_ref": "rehearsal:no-public-post", "poster": "rehearsal-fixture", "ai_label": False,
               "source_url": mstore.REH_SOURCE_URL, "rights_note": mstore.REH_RIGHTS,
               "data": {"native_id": p["native_id"], "timezone": p["timezone"], "label": LABEL, "note": p["platform_note"]}}
        r = store.append("posts", row, rehearsal=True, idempotency_key=f"rehearsal:p11:post:{p['key']}")
        counts["posts"] += r.written
        pid[p["key"]] = r.row["id"]
        s = by_key[p["script"]]
        spec = {"script_id": sid[p["script"]], "template": "daily-v1", "blocks": s["blocks"], "caption_style": s["caption_style"],
                "length_s": float(s["length_s"]), "first_frame_type": s["first_frame_type"], "prompt_versions": PROMPTS,
                "models": MODELS, "post_id": r.row["id"],
                "source_url": mstore.REH_SOURCE_URL, "rights_note": mstore.REH_RIGHTS,
                "data": {"label": LABEL, "format": s["format"], "pillar": s["pillar"], "ending_type": s["ending_type"],
                         "hook_type": s["hook_type"], "platform": p["platform"]}}
        r2 = store.append("specs", spec, rehearsal=True, idempotency_key=f"rehearsal:p11:spec:{p['key']}")
        counts["specs"] += r2.written
    return counts


def run(store: Store, *, base: Path = REPLAY_DIR, log=print, run_id: str | None = None) -> dict:
    manifest = json.loads((base / "replay.json").read_text(encoding="utf-8"))
    doc = json.loads((base / "posts.json").read_text(encoding="utf-8"))
    now = parse_ts(manifest["now"])
    seeded = _seed_posts(store, doc)
    log(f"seeded rehearsal rows: {seeded['scripts']} scripts, {seeded['posts']} posts, {seeded['specs']} specs")
    total = {"files": 0, "readings": 0, "written": 0, "deduped": 0, "disputed": 0, "stray": 0, "orphans": [], "errors": [],
             "by_window": {"24h": 0, "48h": 0, "7d": 0}, "dedupe_examples": [], "dispute_examples": [], "stray_examples": []}
    for f in manifest["files"]:
        text = (base / f["file"]).read_text(encoding="utf-8")
        readings, errs = parse_file(f["kind"], text, captured_at=f.get("captured_at"), timezone=f.get("timezone"),
                                    origin=f["file"], allow_fixture=True)
        rep = mstore.ingest(store, readings, rehearsal=True, run_id=run_id)
        total["files"] += 1
        total["errors"] += errs
        for k in ("readings", "written", "deduped", "disputed", "stray"):
            total[k] += rep[k]
        for w, n in rep["by_window"].items():
            total["by_window"][w] += n
        for k in ("orphans", "dedupe_examples", "dispute_examples", "stray_examples"):
            total[k] += rep[k]
    closed = mstore.close_windows(store, rehearsal=True, now=now, run_id=run_id)
    total.update(seeded=seeded, placeholders=closed["placeholders"], placeholder_examples=closed["examples"],
                 now=manifest["now"], label=LABEL)
    log(f"readings {total['readings']} from {total['files']} files: written {total['written']}, deduped {total['deduped']}, "
        f"disputed {total['disputed']}, stray {total['stray']}, orphans {len(total['orphans'])}, parse errors {len(total['errors'])}")
    log(f"by window: {total['by_window']}; missed-window rows written: {total['placeholders']}")
    return total
