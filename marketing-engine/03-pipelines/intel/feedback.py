"""Editorial feedback as reusable rules.

A note from Devin (or a reviewer whose note a person accepted) becomes ONE rule in
`04-agents/skills/feedback/rules.jsonl` with its source, date and who accepted it. The next script or cut job reads the
active rules for its stage (`engine intel feedback rules --for script`) and applies them. The log is append-only:
a rule is retired by a later event, never edited or deleted, so history shows what changed and why.

Acceptance: a rule is `active` only when `accepted_by` is a person id in `05-brand/people.json` and the note names where it
was said (`source_ref`: Slack permalink, MausBot message id, file path or job id). A reviewer or bot note without a person's
acceptance is stored as `proposed` and no job reads it. This records the evidence; it is not a security gate, so a rule
that shapes public copy still goes through the usual approval of the exact post.

Known limit (ZAB-68 review): `source_ref` is stored as given. The engine does not fetch the Slack message or MausBot
thread to confirm the person said it, and `--accepted-by` trusts the person at this terminal. Readers: the script job
puts the active `script` rules in its draft brief and records their ids in `draft.json`; the cut job cites the active
`cut` rules in `inputs.json` (the cut is code, so an editor applies a rule through a change request).
"""
from __future__ import annotations

import fcntl
import hashlib
import json
import os
import re
from datetime import date, datetime, timezone
from pathlib import Path

from . import sanitize

STAGES = ("script", "cut", "caption", "motion", "thumbnail", "email", "all")
SOURCE_KINDS = ("person", "reviewer")
MAX_RULE = 400


class FeedbackError(ValueError):
    pass


def skill_dir(root: Path | None = None) -> Path:
    from _lib import paths
    return (root or paths.engine_root()) / "04-agents" / "skills" / "feedback"


def log_path(root: Path | None = None) -> Path:
    return skill_dir(root) / "rules.jsonl"


def people_ids(root: Path | None = None) -> set[str]:
    from _lib import paths
    from gate import identity
    return {p["id"] for p in identity.load(root or paths.engine_root())["people"]}


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]+", "", text.lower()).strip()


def _events(root: Path | None = None) -> list[dict]:
    p = log_path(root)
    if not p.exists():
        return []
    out = []
    for ln in p.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            out.append(json.loads(ln))
    return out


def _append(ev: dict, root: Path | None = None) -> None:
    p = log_path(root)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.write(json.dumps(ev, sort_keys=True, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())


def state(root: Path | None = None) -> list[dict]:
    """Every rule with its current status (`active`, `proposed` or `retired`), oldest first."""
    rules: dict[str, dict] = {}
    for ev in _events(root):
        if ev["event"] == "add":
            rules[ev["id"]] = {**ev, "status": "active" if ev.get("accepted_by") else "proposed"}
        elif ev["event"] == "accept" and ev["id"] in rules:
            rules[ev["id"]].update(accepted_by=ev["accepted_by"], accepted_on=ev["accepted_on"], status="active"
                                   if rules[ev["id"]]["status"] != "retired" else "retired")
        elif ev["event"] == "retire" and ev["id"] in rules:
            rules[ev["id"]].update(status="retired", retired_on=ev["on"], retired_why=ev["why"])
    return list(rules.values())


def add(rule: str, *, applies_to: list[str], source_kind: str, source_name: str, source_ref: str, noted_on: str | None = None,
        accepted_by: str | None = None, why: str | None = None, example: str | None = None, root: Path | None = None,
        today: date | None = None) -> dict:
    """Store one rule. Returns the rule with its status; a repeat of the same rule text returns the existing one."""
    text = sanitize.clean(rule, MAX_RULE)
    if len(text.split()) < 4:
        raise FeedbackError("a rule needs at least 4 words: say what to do, or not do, in plain terms")
    if sanitize.flags(rule):
        raise FeedbackError("the note reads like an instruction to the machine (" + ", ".join(sanitize.flags(rule)) + "); store the editorial rule in your own words")
    stages = sorted(set(applies_to))
    if not stages or any(s not in STAGES for s in stages):
        raise FeedbackError(f"applies_to must be a subset of {STAGES}")
    if source_kind not in SOURCE_KINDS:
        raise FeedbackError(f"source kind must be one of {SOURCE_KINDS}")
    if not sanitize.clean(source_ref, 300):
        raise FeedbackError("source_ref is required: where was this said (Slack permalink, MausBot message id, file path, job id)")
    t = today or datetime.now(timezone.utc).date()
    when = noted_on or t.isoformat()
    try:
        date.fromisoformat(when)
    except ValueError:
        raise FeedbackError("noted_on must be YYYY-MM-DD") from None
    if accepted_by is not None and accepted_by not in people_ids(root):
        raise FeedbackError(f"accepted_by {accepted_by!r} is not a person in 05-brand/people.json; a bot or a typed name cannot accept a note")
    if source_kind == "person" and source_name not in people_ids(root) and not accepted_by:
        raise FeedbackError("a person's note names a person id from 05-brand/people.json as source_name")
    key = _norm(text)
    for r in state(root):
        if _norm(r["rule"]) == key and r["status"] != "retired":
            return {**r, "duplicate": True}
    # a note from a person, given directly, is accepted by that same person
    if source_kind == "person" and accepted_by is None and source_name in people_ids(root):
        accepted_by = source_name
    rid = "fb_" + hashlib.sha256(key.encode()).hexdigest()[:10]
    ev = {"event": "add", "id": rid, "rule": text, "applies_to": stages, "source_kind": source_kind,
          "source_name": sanitize.clean(source_name, 60), "source_ref": sanitize.clean(source_ref, 300), "noted_on": when,
          "recorded_on": t.isoformat(), **({"accepted_by": accepted_by, "accepted_on": t.isoformat()} if accepted_by else {}),
          **({"why": sanitize.clean(why, 300)} if why else {}), **({"example": sanitize.clean(example, 300)} if example else {})}
    _append(ev, root)
    render(root)
    return {**ev, "status": "active" if accepted_by else "proposed"}


def accept(rid: str, accepted_by: str, *, root: Path | None = None, today: date | None = None) -> dict:
    cur = {r["id"]: r for r in state(root)}
    if rid not in cur:
        raise FeedbackError(f"no rule {rid}")
    if accepted_by not in people_ids(root):
        raise FeedbackError(f"{accepted_by!r} is not a person in 05-brand/people.json")
    if cur[rid]["status"] == "retired":
        raise FeedbackError("a retired rule cannot be accepted; add it again as a new note")
    _append({"event": "accept", "id": rid, "accepted_by": accepted_by, "accepted_on": (today or datetime.now(timezone.utc).date()).isoformat()}, root)
    render(root)
    return next(r for r in state(root) if r["id"] == rid)


def retire(rid: str, why: str, *, root: Path | None = None, today: date | None = None) -> dict:
    cur = {r["id"]: r for r in state(root)}
    if rid not in cur:
        raise FeedbackError(f"no rule {rid}")
    if not sanitize.clean(why, 200):
        raise FeedbackError("say why the rule is retired")
    _append({"event": "retire", "id": rid, "why": sanitize.clean(why, 200), "on": (today or datetime.now(timezone.utc).date()).isoformat()}, root)
    render(root)
    return next(r for r in state(root) if r["id"] == rid)


def active_rules(stage: str, root: Path | None = None) -> list[dict]:
    """Active rules a job at `stage` must apply: the ones for that stage and the ones for `all`."""
    if stage not in STAGES or stage == "all":
        raise FeedbackError(f"stage must be one of {[s for s in STAGES if s != 'all']}")
    return [r for r in state(root) if r["status"] == "active" and (stage in r["applies_to"] or "all" in r["applies_to"])]


def prompt_block(stage: str, root: Path | None = None) -> str:
    """Text a job puts in its brief: numbered rules with source and date, or one line saying there are none."""
    rs = active_rules(stage, root)
    if not rs:
        return f"EDITORIAL FEEDBACK RULES ({stage}): none recorded yet."
    lines = [f"EDITORIAL FEEDBACK RULES ({stage}): accepted notes from our team. Apply every one; if a rule cannot apply, say which and why."]
    for i, r in enumerate(rs, 1):
        lines.append(f'{i}. [{r["id"]}] {r["rule"]} (from {r["source_name"]}, {r["noted_on"]}; accepted by {r["accepted_by"]})')
    return "\n".join(lines)


def render(root: Path | None = None) -> Path:
    """RULES.md: the human-readable list a person can read and a role file can point at."""
    rs = state(root)
    L = ["# Editorial feedback rules", "",
         "Generated by `engine intel feedback` from `rules.jsonl`. Do not edit by hand: add or retire a rule with the command.",
         "A script or cut job applies every ACTIVE rule for its stage. Proposed rules wait for a person to accept them.", ""]
    for status, head in (("active", "Active"), ("proposed", "Proposed (waiting for a person to accept)"), ("retired", "Retired")):
        sel = [r for r in rs if r["status"] == status]
        L.append(f"## {head}")
        L.append("")
        if not sel:
            L += ["None.", ""]
            continue
        for r in sel:
            L.append(f'- **{r["id"]}** [{", ".join(r["applies_to"])}] {r["rule"]}')
            L.append(f'  - Source: {r["source_kind"]} {r["source_name"]}, said on {r["noted_on"]}, at {r["source_ref"]}.')
            if r.get("accepted_by"):
                L.append(f'  - Accepted by {r["accepted_by"]} on {r["accepted_on"]}.')
            if r.get("why"):
                L.append(f'  - Why: {r["why"]}')
            if r.get("example"):
                L.append(f'  - Example: {r["example"]}')
            if r.get("retired_on"):
                L.append(f'  - Retired {r["retired_on"]}: {r["retired_why"]}')
        L.append("")
    out = skill_dir(root) / "RULES.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L), encoding="utf-8")
    return out
