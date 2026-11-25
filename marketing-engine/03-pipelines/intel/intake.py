"""Reference intake: a public video link shared from a phone becomes a sourced idea (and a hook) with no text-file copy.

Entry points (all call `add_reference`):
  * `engine intel intake <url> [--note "why it matters"]`   the Intel Scout bot runs this when a link lands in the MausBot chat
  * `engine intel intake --dir <folder>`                    a shared folder whose files (.txt .url .webloc .md) hold links
  * `engine intel inbox`                                    a TikTok / Reel / Short link on a line of data/inbox.txt
A rerun files nothing twice: the key is the canonical link. Metrics are those at the first intake.

Rows written (every row has a source URL and a rights note):
  ideas  title, status new, data.reference = the numbers and the transcript status
  hooks  only when an unflagged spoken opener or caption first line exists (origin drop-in, typed by Jev or heuristic)
The media file is never stored and never leaves this computer.
"""
from __future__ import annotations

import hashlib
import re
from datetime import datetime, timezone
from pathlib import Path

from . import judge, rules, sanitize, social

URL = re.compile(r"https://[^\s<>\"'\]\)]+")
FOLDER_SUFFIXES = (".txt", ".url", ".webloc", ".md")
MAX_FILE_BYTES = 64_000
RIGHTS = ("Public link shared by a teammate. Numbers, the source link and a quote of at most 24 words are kept; "
          "the video file is not stored. Internal study only; never copy the script or footage.")


def links_in_text(text: str) -> list[str]:
    """Video links found in a message or file body, de-duplicated, in order. Other links are ignored."""
    out: list[str] = []
    seen: set[str] = set()
    for m in URL.findall(text or ""):
        u = sanitize.safe_url(m.rstrip(".,;)"))
        if u and social.classify_url(u) and social.canonical_key(u) not in seen:
            seen.add(social.canonical_key(u))
            out.append(u)
    return out


def links_in_folder(folder: Path) -> list[tuple[str, str]]:
    """[(link, file name)] from the small text-like files directly inside `folder` (no recursion, no symlinks)."""
    found: list[tuple[str, str]] = []
    for f in sorted(folder.iterdir()):
        if f.is_symlink() or not f.is_file() or f.suffix.lower() not in FOLDER_SUFFIXES or f.stat().st_size > MAX_FILE_BYTES:
            continue
        for u in links_in_text(f.read_text(encoding="utf-8", errors="replace")):
            found.append((u, f.name))
    return found


def _idea_title(ref: dict, note: str | None) -> str:
    if note:
        return sanitize.clean(note, 200)
    plat = {"tiktok": "TikTok", "instagram": "Instagram Reel", "youtube": "YouTube"}.get(ref.get("platform"), "video")
    who = ref.get("uploader") or ref.get("handle")
    line = ref.get("caption_first_line")
    if line and not ref.get("caption_flags"):
        return sanitize.clean(f'Study this {plat}{" by " + who if who else ""}: "{" ".join(line.split()[:14])}"', 200)
    return sanitize.clean(f'Study this {plat}{" by " + who if who else ""}', 200)


def add_reference(url: str, store, *, note: str | None = None, via: str = "phone-chat", person: str = "intake",
                  handle=None, runner=None, rehearsal: bool = False, with_transcript: bool = True, now: datetime | None = None,
                  meta_runner=None, text_runner=None, skip_models: bool = False) -> dict:
    """File one public video link. Returns {status, idea_id, hook_id, reference summary, notes}. Never raises on a bad link."""
    now = now or datetime.now(timezone.utc)
    u = sanitize.safe_url(url)
    kind = social.classify_url(u) if u else None
    if not kind:
        return {"status": "refused", "url": url, "why": "not a single public video link on YouTube, TikTok or Instagram"}
    key = "ref:" + hashlib.sha256(social.canonical_key(u).encode()).hexdigest()[:20]
    have = [r for r in store.current("ideas", rehearsal=rehearsal) if (r.get("idempotency_key") or "") == key]
    if have:
        return {"status": "already_filed", "url": u, "idea_id": have[0]["id"], "hook_id": None, "notes": ["filed before; no second fetch"]}
    ref = social.ingest(u, now=now, with_transcript=with_transcript, meta_runner=meta_runner, text_runner=text_runner)
    note_c = sanitize.clean(note, 300) if note else None
    notes: list[str] = []
    if ref["status"] != "ok":
        notes.append(f"metadata unavailable ({ref['status']}): {ref.get('reason')}")
    t = ref.get("transcript") or {}
    if ref["status"] == "ok" and t.get("status") not in ("ok", "not_requested"):
        notes.append(f"no spoken opener ({t.get('status')})")
    summary = {k: ref.get(k) for k in ("platform", "format", "uploader", "views", "likes", "comments", "duration_s", "posted_at",
                                       "like_rate", "comment_rate", "views_per_day")}
    data = {"reference": {**summary, "status": ref["status"], "reason": ref.get("reason"), "fetched_at": ref.get("fetched_at"),
                          "caption_first_line": None if ref.get("caption_flags") else ref.get("caption_first_line"),
                          "caption_flags": ref.get("caption_flags") or [], "hashtags": ref.get("hashtags") or [],
                          "transcript_status": t.get("status"), "transcript_source": t.get("source"),
                          "spoken_opener": None if t.get("flags") else t.get("text"), "metrics_note": ref.get("metrics_note")},
            "via": via, "added_by": person, "note": note_c,
            "next_step": ("Study the cut, hook and pacing; write our own version. Never copy the script or footage."
                          if ref["status"] == "ok" else "Metadata could not be read; paste the caption and numbers into --note, or skip.")}
    pillar = None
    try:
        from .runner import pillar_for
        pillar = pillar_for(" ".join(filter(None, [ref.get("caption_first_line"), note_c])))
    except Exception:       # noqa: BLE001 - a missing pillar never blocks filing
        pillar = None
    idea = store.append("ideas", {"title": _idea_title(ref, note_c), "status": "new", **({"pillar": pillar} if pillar else {}),
                                  "source_url": u, "rights_note": RIGHTS, "data": data},
                        rehearsal=rehearsal, idempotency_key=key).row
    out = {"status": "filed" if ref["status"] == "ok" else "filed_without_metadata", "url": u, "idea_id": idea["id"],
           "hook_id": None, "reference": data["reference"], "notes": notes}
    # a hook only from text that carries no instruction-like pattern
    hook_src = None if t.get("flags") else t.get("text")
    hook_src = hook_src or (None if ref.get("caption_flags") else ref.get("caption_first_line"))
    if hook_src and 2 <= len(hook_src.split()) <= 24:
        ty = None
        if not skip_models:
            try:
                ty = (judge.jev_choose({"h": hook_src}, rules.HOOK_TYPES, "Which hook class is this?", handle=handle,
                                       step="intake-hook-type", runner=runner).get("h") or {}).get("choice")
            except Exception:  # noqa: BLE001 - Jev down: the labelled heuristic fills in
                ty = None
        ty = ty or rules.heuristic_hook_type(hook_src)
        hook = store.append("hooks", {"text": hook_src, "hook_type": ty, "origin": "drop-in", "source_url": u,
                                      "rights_note": RIGHTS, "format": kind["format"]},
                            rehearsal=rehearsal, idempotency_key=key + ":hook").row
        out["hook_id"] = hook["id"]
    return out


def add_text(text: str, store, **kw) -> list[dict]:
    """File every video link found in a message. A message with none returns []."""
    return [add_reference(u, store, **kw) for u in links_in_text(text)]
