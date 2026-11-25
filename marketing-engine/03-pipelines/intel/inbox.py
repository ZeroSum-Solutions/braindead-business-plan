"""Inbox router: files what a person drops into data/inbox.txt (one item per line) into the right table.

A line is a YouTube channel link or @handle, a link to read, a hook line, or an idea. Jev classifies it; a
low-confidence answer is held for a person, never guessed. Public data only: no TikTok or Instagram scraping.
Slack #agent-inbox is read by a person (or a later package); this router reads the text file.
A single public video link (TikTok, Instagram Reel, YouTube Short or video) goes to `intake.add_reference` (free public
metadata, local transcript) instead of being held. Profiles and channels of TikTok and Instagram are still never crawled.
"""
from __future__ import annotations

import hashlib
import re
from datetime import datetime, timezone

from . import intake, judge, rules, sanitize, social, sources

KINDS = {"creator": "A YouTube channel link or a creator handle to follow.",
         "link": "A link to an article, post or tool to read as research.",
         "hook": "A line a viewer would hear or read at the start of a video.",
         "idea": "A thought or a video idea of ours.",
         "other": "Anything else, or unclear."}
MIN_CONFIDENCE = 0.7
URL = re.compile(r"https://[^\s<>\"]+")
HANDLE = re.compile(r"^@([A-Za-z0-9_.-]{3,40})$")


def parse_line(line: str) -> dict | None:
    raw = sanitize.clean(line, 400)
    if not raw or raw.startswith("#"):
        return None
    urls = [u for u in (sanitize.safe_url(m.rstrip(".,)")) for m in URL.findall(raw)) if u]
    m = HANDLE.match(raw)
    return {"raw": raw, "urls": urls, "handle": m.group(1) if m else None}


def is_blocked_platform(url: str) -> bool:
    d = rules.registered_domain(url)
    return d in ("tiktok.com", "instagram.com")


def route(lines: list[str], store, *, handle, runner=None, rehearsal: bool = False, person: str = "inbox", fetch=None,
          meta_runner=None, text_runner=None, skip_models: bool = False) -> dict:
    parsed = [p for p in (parse_line(l) for l in lines) if p]
    out = {"filed": [], "held": []}
    items = []
    for it in parsed:
        # a TikTok, Instagram or YouTube video link is read with free public-metadata tools, never held for a person
        vid = next((u for u in it["urls"] if social.classify_url(u) and (it["raw"].strip() == u or is_blocked_platform(u) or social.is_short_form(u))), None)
        if vid and not (it["handle"]):
            r = intake.add_reference(vid, store, note=None, via="inbox-file", person=person, handle=handle, runner=runner,
                                     rehearsal=rehearsal, meta_runner=meta_runner, text_runner=text_runner, skip_models=skip_models)
            out["filed"].append({"table": "ideas", "id": r.get("idea_id"), "text": it["raw"], "reference_status": r["status"],
                                 **({"note": "; ".join(r["notes"])} if r.get("notes") else {})})
            continue
        items.append(it)
    texts = {f"i{i:03d}": it["raw"] for i, it in enumerate(items)}
    got = judge.jev_choose(texts, KINDS, "What kind of item did a teammate drop into the inbox?", handle=handle,
                           step="inbox-route", runner=runner) if texts else {}
    for i, it in enumerate(items):
        k = f"i{i:03d}"
        a = got.get(k)
        if not a or (a.get("confidence") or 0) < MIN_CONFIDENCE or a["choice"] == "other":
            out["held"].append({"text": it["raw"], "why": "no answer" if not a else f"{a['choice']} at {a.get('confidence')}"})
            continue
        kind = a["choice"]
        key = "inbox:" + hashlib.sha256(it["raw"].encode()).hexdigest()[:16]
        url = it["urls"][0] if it["urls"] else None
        if kind == "creator":
            if url and is_blocked_platform(url):
                out["held"].append({"text": it["raw"], "why": "TikTok and Instagram profiles are not crawled; share a single video link instead"})
                continue
            h = it["handle"] or (re.search(r"youtube\.com/(?:@|channel/|c/)([\w.-]+)", url or "") or [None, None])[1]
            if not h:
                out["held"].append({"text": it["raw"], "why": "no channel handle found"})
                continue
            link = url or f"https://www.youtube.com/@{h}"
            cid, name = (None, "no fetcher") if fetch is None else sources.resolve_channel_id(link, fetch)
            data = {"channel_id": cid, "name": name or h} if cid else {}
            r = store.append("creators", {"platform": "youtube", "handle": h, "url": link, "niche": None,
                                          "why_follow": "dropped in the inbox", "added_by": person, "status": "proposed",
                                          "source_url": link, "rights_note": "Public channel link.", **({"data": data} if data else {})},
                             rehearsal=rehearsal, idempotency_key=key).row
            out["filed"].append({"table": "creators", "id": r["id"], "text": it["raw"], "channel_id": cid,
                                 **({} if cid else {"note": f"channel id not resolved ({name}); not scanned until it is"})})
        elif kind == "link" and url:
            r = store.append("signals", {"source": "drop-in", "url": url, "title": sanitize.clean(it["raw"], 200),
                                         "seen_at": rules.iso(datetime.now(timezone.utc)), "source_url": url,
                                         "rights_note": "Link dropped by a teammate; no text stored."},
                             rehearsal=rehearsal, idempotency_key=key).row
            out["filed"].append({"table": "signals", "id": r["id"], "text": it["raw"]})
        elif kind == "hook":
            ty = judge.jev_choose({"h": it["raw"]}, rules.HOOK_TYPES, "Which hook class is this?", handle=handle,
                                  step="inbox-hook-type", runner=runner).get("h")
            r = store.append("hooks", {"text": it["raw"], "hook_type": (ty or {}).get("choice"), "origin": "drop-in",
                                       "source_url": url or "internal:inbox", "rights_note": "Typed or pasted by a teammate; internal study only."},
                             rehearsal=rehearsal, idempotency_key=key).row
            out["filed"].append({"table": "hooks", "id": r["id"], "text": it["raw"]})
        elif kind == "idea":
            r = store.append("ideas", {"title": sanitize.clean(it["raw"], 200), "status": "new",
                                       "source_url": url or "internal:inbox", "rights_note": "Idea typed by a teammate."},
                             rehearsal=rehearsal, idempotency_key=key).row
            out["filed"].append({"table": "ideas", "id": r["id"], "text": it["raw"]})
        else:
            out["held"].append({"text": it["raw"], "why": f"{kind} without a usable link"})
    return out
