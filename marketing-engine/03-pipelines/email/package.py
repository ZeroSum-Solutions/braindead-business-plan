"""engine email package: rights line, manifest and the record of what a person must still do.

Writes `rights.json`, `HUMAN-needed.json` and `manifest.json` into the email output folder. The manifest lists every
input and output with its SHA-256 (`engine verify` re-hashes them). Nothing here ticks or approves anything.
"""
from __future__ import annotations

import json
from pathlib import Path

from _lib.atomic import atomic_write_json
from _lib.manifest import ManifestBuilder, rights_line, write_rights_json

from . import review

ROLE_VERSION = "email-writer-v1.0.0"


def run(root: Path, out: Path) -> dict:
    repo = root.parent
    emls = sorted(out.glob("*.eml"))
    bad = sorted((out / "bad").glob("*.eml"))
    human = review.human_record(emls)
    human["note"] = ("Written by `engine email package`. This file lists what only a person can do. It carries no tick. "
                     "A tick is the person's own edit, with their name and the date.")
    atomic_write_json(out / "HUMAN-needed.json", human)

    rights = rights_line(
        inputs=["sell/offer-brief.md", "sell/leads-brief.md", "BRIEF.md", "05-brand/claims.md", "05-brand/voice.md",
                "public pages named in evidence/evidence-index.json (text snapshots taken 2026-11-19)"],
        source="Own text. Cold first lines quote public business web pages, with the URL, the quote and a dated snapshot beside each.",
        licence="Own work. Short quotations from public pages are for a first line only; no page text is republished. The business names and pages "
                "are real, the recipient addresses are fictional .invalid fixtures, and nobody was contacted.",
        scope="Internal acceptance example. A person approves the exact bytes of every message before any send (BRIEF rule 6).",
        ai_disclosure="Draft copy written by Claude (email-writer role); claim check by GPT-6.1 Sol and TypeSafe Jev; no generated imagery",
        internal_rehearsal=True)
    write_rights_json(out / "rights.json", rights)

    mb = ManifestBuilder("email", out, rights=rights, internal_rehearsal=True)
    mb.models = ["claude-sonnet-5-5", "gpt-6.1-sol", "jev-1.14.0"]
    mb.prompt_versions = {"email-writer": ROLE_VERSION, "claim-check-sol": "email-review-v1", "lint-rules": "E01-E17"}
    mb.tools = {"lint": "03-pipelines/email/rules.py", "send": "03-pipelines/email/sendflow.py over 03-pipelines/gate",
                "preflight": "03-pipelines/email/preflight.py (read-only DNS)"}
    for f in sorted((out / "src").glob("*.json")):
        mb.add_input(f, "draft-source")
    mb.add_input(out / "claims.json", "claims")
    mb.add_input(out / "evidence" / "pages.json", "evidence-pages")
    for f in sorted((out / "evidence" / "snapshots").glob("*.txt")):
        mb.add_input(f, "public-page-snapshot")
    for name in ("footers.json", "blockers.json", "segments.json", "fixture-directory.json"):
        mb.add_input(root / "06-templates" / "email" / name, f"template:{name}")
    for rel in ("05-brand/claims.md", "05-brand/voice.md", "05-brand/brand.json"):
        mb.add_input(root / rel, "brand")
    for rel in ("sell/offer-brief.md", "sell/leads-brief.md", "BRIEF.md"):
        mb.add_input(repo / rel, "internal-source")
    for f in emls:
        mb.add_output(f, "draft")
    for f in bad:
        mb.add_output(f, "planted-bad-draft")
    for name in ("evidence/evidence-index.json", "evidence-check.json", "lint-good.json", "lint-bad.json", "review.json",
                 "claim-check.json", "claim-check-sol.json", "jev-answers.json", "send-proof.json",
                 "preflight-zerosumsolutions.com.json", "preflight-cold-sender.invalid.json", "HUMAN-needed.json", "rights.json"):
        if (out / name).is_file():
            mb.add_output(out / name, "support")
    mb.extra = {"drafts": len(emls), "planted_bad": len(bad)}
    p = mb.write()
    return {"manifest": str(p), "inputs": len(mb._inputs), "outputs": len(mb._outputs)}
