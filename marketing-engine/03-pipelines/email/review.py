"""engine email review: the checks that come before a person's approval.

  1. lint every draft
  2. evidence check (cold quotes are in dated snapshots) and an internal-quote check (the quoted line is in the repo file)
  3. claim check by two independent models: Sol (codex exec) reads each draft's claims and quotes; Jev (jev_evaluate)
     answers one question per claim. A claim is unsourced when Sol says unsupported or Jev p(supported) < 0.5.
  4. a record of what a person must still do (HUMAN): confirm each relationship, approve the exact text, approve the send.

It reuses the AEO claim-check machinery (same fingerprint, same Jev answer file) so one answer file serves both.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from . import evidence, eml, rules

SOL_PROMPT = """You check claims made in short business emails against the quotes that are supposed to support them.
For each claim decide: supported (every fact in the claim appears in its quotes, nothing added), partial (supported, but the
claim says a little more or less than the quotes), or unsupported (a fact is missing from the quotes, or contradicts them).
Each claim also lists the exact sentences of the email it covers ("email says"). The claim is supported only when every fact in
those sentences is also in the claim's quotes: judge the sentences, not only the claim wording. Be strict about numbers, names,
places and what is promised. A claim of the form "The studio's page says X" is supported
when the quote says X. A statement about what "we" build is supported when the quote says the same thing.
Reply with ONLY a JSON array, no prose, one object per claim: {"id": "C1", "verdict": "supported|partial|unsupported", "reason": "<=25 words"}.

EMAIL DRAFT: %(slug)s

CLAIMS AND EVIDENCE
%(body)s
"""


def load_claims(out_dir: Path) -> dict:
    """{draft id: {"eml_sha256", "claims": [...], "not_claims": [...]}}. The old bare-list form is refused: a claim list
    that names no message bytes cannot be bound to the message it was written for."""
    drafts = json.loads((out_dir / "claims.json").read_text(encoding="utf-8"))["drafts"]
    for slug, entry in drafts.items():
        if not isinstance(entry, dict) or "claims" not in entry or not entry.get("eml_sha256"):
            raise ValueError(f"claims.json {slug}: needs eml_sha256, claims and not_claims (see README in claims.json note)")
    return drafts


def _norm_text(t: str) -> str:
    return re.sub(r"\s+", " ", t.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')).strip().lower()


def units(m: eml.Msg, ctx) -> list[str]:
    """Everything the recipient reads that can state a fact: the subject and each sentence of the body, except the greeting,
    the sign-off name, the postal address and the footer opt-out line. A question without a digit or URL is an ask, not a
    statement, and is not a unit."""
    parts = rules.split_body(m, ctx)
    out = ["Subject: " + m.h("Subject")]
    for p in [*parts["paras"], *parts["extra"]]:
        if parts["opt_line"] and p == parts["opt_line"]:
            continue
        for sent in rules.sentences(p):
            if sent.endswith("?") and not re.search(r"\d|https?://", sent):
                continue
            out.append(sent)
    return out


def bind_check(root: Path, emls: list[Path], drafts: dict) -> dict:
    """Tie the claim inventory to the current bytes of each .eml and to every statement in it.

      * every .eml has an entry (keyed by X-ZS-Draft-Id) and every entry has an .eml
      * the entry's eml_sha256 is the sha256 of the .eml now (an edited message needs its claims re-checked)
      * every statement (units above) is listed in some claim's `covers` or in `not_claims` with a reason
      * every `covers` / `not_claims` text is still a statement in the message (nothing stale)
    """
    ctx = rules.load_context(root)
    problems: list[dict] = []
    per: dict[str, dict] = {}
    seen: set[str] = set()
    for f in emls:
        m = eml.parse(f)
        slug = m.h("X-ZS-Draft-Id")
        seen.add(slug)
        entry = drafts.get(slug)
        if entry is None:
            problems.append({"draft": slug, "problem": "no entry in claims.json for this message"})
            continue
        if entry["eml_sha256"] != m.sha256:
            problems.append({"draft": slug, "problem": "claims.json was written for different bytes "
                             f"(entry {entry['eml_sha256'][:12]}, message now {m.sha256[:12]}); re-check the claims"})
        have = {_norm_text(u): u for u in units(m, ctx)}
        covered: dict[str, str] = {}
        for c in entry["claims"]:
            if not c.get("covers"):
                problems.append({"draft": slug, "claim": c["id"], "problem": "the claim lists no covers (the message sentences it supports)"})
            for t in c.get("covers", []):
                covered[_norm_text(t)] = c["id"]
        for nc in entry.get("not_claims", []):
            if not nc.get("why"):
                problems.append({"draft": slug, "problem": f"not_claims entry without a reason: {nc.get('text')!r}"})
            covered[_norm_text(nc["text"])] = "not-a-claim"
        for k, u in have.items():
            if k not in covered:
                problems.append({"draft": slug, "problem": f"statement with no claim: {u[:90]!r}"})
        for k in covered:
            if k not in have:
                problems.append({"draft": slug, "problem": f"claims.json lists text that is not in the message: {k[:90]!r}"})
        per[slug] = {"eml": Path(f).name, "eml_sha256": m.sha256, "units": len(have)}
    for slug in drafts:
        if slug not in seen:
            problems.append({"draft": slug, "problem": "claims.json entry has no .eml"})
    return {"pass": not problems, "problems": problems, "drafts": per}


def internal_check(repo_root: Path, drafts: dict) -> list[dict]:
    """Every internal quote must appear in the file it names (whitespace, markdown emphasis and quotes normalised)."""
    cache: dict[str, str] = {}
    bad = []
    for slug, entry in drafts.items():
        for c in entry["claims"]:
            for e in c["evidence"]:
                if e["kind"] != "internal":
                    continue
                f = repo_root / e["ref"]
                if str(f) not in cache:
                    cache[str(f)] = evidence.norm(re.sub(r"[*_`]", "", f.read_text(encoding="utf-8"))) if f.is_file() else ""
                if evidence.norm(re.sub(r"[*_`]", "", e["quote"])) not in cache[str(f)]:
                    bad.append({"draft": slug, "claim": c["id"], "ref": e["ref"], "quote": e["quote"]})
    return bad


def public_check(out_dir: Path, drafts: dict) -> list[dict]:
    idx = {p["url"]: p for p in evidence.load_index(out_dir / "evidence").get("pages", [])}
    cache: dict[str, str] = {}
    bad = []
    for slug, entry in drafts.items():
        for c in entry["claims"]:
            for e in c["evidence"]:
                if e["kind"] != "public":
                    continue
                p = idx.get(e["ref"])
                if not p:
                    bad.append({"draft": slug, "claim": c["id"], "ref": e["ref"], "why": "URL not in evidence-index.json"})
                    continue
                if p["file"] not in cache:
                    cache[p["file"]] = evidence.norm((out_dir / "evidence" / p["file"]).read_text(encoding="utf-8"))
                if evidence.norm(e["quote"]) not in cache[p["file"]]:
                    bad.append({"draft": slug, "claim": c["id"], "ref": e["ref"], "why": "quote not in snapshot", "quote": e["quote"]})
    return bad


def as_pages(drafts: dict) -> list[dict]:
    pages = []
    for slug, entry in drafts.items():
        items = [{"id": c["id"], "claim": c["claim"], "covers": list(c.get("covers", [])),
                  "evidence": [{"id": f"E{i + 1}", "url": e["ref"], "quote": e["quote"]} for i, e in enumerate(c["evidence"])]}
                 for c in entry["claims"]]
        pages.append({"slug": slug, "dir": None, "claims": items, "eml_sha256": entry["eml_sha256"]})
    return pages


def run_sol(page: dict, *, rehearsal: bool = False, timeout: float = 900.0) -> dict:
    from _lib import models
    from aeo import claimcheck
    body = claimcheck.sol_body(page)
    res = models.call_model("codex", SOL_PROMPT % {"slug": page["slug"], "body": body}, pipeline="email",
                            step="claim-check-sol", rehearsal=rehearsal, timeout=timeout)
    if not res.ok:
        return {"ok": False, "error": res.error, "model": res.model, "verdicts": {}, "fingerprints": {}}
    try:
        arr = claimcheck.parse_json_array(res.text)
    except ValueError as exc:
        return {"ok": False, "error": str(exc), "model": res.model, "verdicts": {}, "fingerprints": {}, "raw_tail": res.text[-300:]}
    return {"ok": True, "model": res.model, "run_id": res.run_id, **claimcheck.stamp_verdicts(page, SOL_PROMPT, arr)}


def lint_all(root: Path, emls: list[Path]) -> list[dict]:
    ctx = rules.load_context(root)
    return [rules.lint(eml.parse(f), ctx) for f in emls]


def human_record(emls: list[Path]) -> dict:
    """What a person must still do. Nothing here is a tick; ticks are written by the person, never by an agent."""
    return {
        "status": "OPEN",
        "who": {"approver": "the ZAB-55 approver (open: Devin, Alex or Meagan)",
                "note": "BRIEF hard rule: a person approves every send to a real person."},
        "to_do": [
            {"id": "H1", "what": "Confirm the real relationship behind each warm draft. The relationship text in the drafts is a rehearsal fixture, "
                                 "not a fact. Supply the real connection from the contact record in zs-business (ZAB-32).",
             "supplies": "rel:<ref> and one sentence per person"},
            {"id": "H2", "what": "Read the exact text of every draft and approve it. Approval is a Slack reply `approve <12 hex>` on the review card "
                                 "for that draft, from an allowlisted person (03-pipelines/gate).", "supplies": "one reply per draft"},
            {"id": "H3", "what": "Cold mail only: clear ZAB-51 (product name), ZAB-40 (mailboxes and tool) and ZAB-41 (first batch) in "
                                 "06-templates/email/blockers.json, with the evidence for each.", "supplies": "cleared_by and evidence per ticket"},
            {"id": "H4", "what": "Cold mail only: supply the real sender mailbox on the chosen domain and the real postal address "
                                 "(06-templates/email/footers.json, approved=true).", "supplies": "mailbox, postal address"},
            {"id": "H5", "what": "Cold mail only: the sender domain must pass `engine email preflight` (SPF, DKIM, DMARC, unsubscribe headers).",
             "supplies": "DNS records at the chosen domain (ZAB-71, ZAB-40)"},
            {"id": "H6", "what": "Put real recipient addresses in the private directory (ZS_EMAIL_DIRECTORY, outside this repo) and the "
                                 "commitment key in ZS Vault (ZS_EMAIL_COMMIT_KEY).", "supplies": "directory file, vault entry"},
        ],
        "drafts": [Path(f).name for f in emls],
        "ticked_by": None, "ticked_on": None,
    }
