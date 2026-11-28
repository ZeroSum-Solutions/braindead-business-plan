"""engine aeo package: review.json, rights.json, HUMAN-needed.json and manifest.json for the AEO output folder.

Reads the check files the other subcommands already wrote; it runs no model and ticks nothing.
"""
from __future__ import annotations

import json
from pathlib import Path

from _lib.atomic import atomic_write_json
from _lib.manifest import ManifestBuilder, rights_line, write_rights_json

ROLE_VERSION = "aeo-writer-v1.0.0"


def _j(p: Path):
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def run(root: Path, out: Path, org_file: Path | None = None) -> dict:
    repo = root.parent
    lint, aeojs, cc, summ = _j(out / "lint.json"), _j(out / "aeojs-check.json"), _j(out / "claim-check.json"), _j(out / "track-summary.json")
    replay, drop = _j(out / "replay-baseline.json"), _j(out / "replay-baseline-drop-perplexity.json")
    pages = [d.name for d in sorted((out / "pages").iterdir()) if d.is_dir()]
    pending = sum(p.get("pending_ticks", 0) for p in (lint or {}).get("pages", []))
    claims_total = (cc or {}).get("totals", {})
    human = {
        "status": "OPEN",
        "note": "Written by `engine aeo package`. This file lists what only a person can do. It carries no tick.",
        "to_do": [
            {"id": "H1", "what": f"Tick every claim in each page's claims.md: replace the last-column text with `[x] <name> <YYYY-MM-DD>` after reading the quote in "
                                  f"its evidence snapshot. {pending} claims across {len(pages)} pages have no tick. `engine aeo lint --require-tick` fails until they do.",
             "who": "Meagan (ZAB-69)", "supplies": "a tick per claim"},
            {"id": "H2", "what": "Approve publishing the three pages on the live site and apply `site-fixes/APPLY.txt` (llms.txt, RSS, sitemap lastmod, entity text, Organization JSON-LD). "
                                  "The engine never publishes; it writes local files and a preview.", "who": "the ZAB-69 approver", "supplies": "the publish, by a person"},
            {"id": "H3", "what": "Google AI Mode and Perplexity were not observed in the live run (they need a signed-in browser). Capture them with a browser run and pass "
                                  "`engine aeo track --ui google_ai_mode=<file>`. Until then they stay MISSING, never zero.", "who": "a person with the browser sign-in (ZAB-70)",
             "supplies": "a raw browser capture per engine"},
        ],
        "ticked_by": None, "ticked_on": None,
    }
    atomic_write_json(out / "HUMAN-needed.json", human)
    review = {
        "scope": "engine aeo review summary: tracker replay, pages, lint, aeo.js, claim check. A person's tick is separate and is not written here.",
        "tracker_replay": {"all_pass": (replay or {}).get("all_pass"), "summary_by_engine": (replay or {}).get("summary_by_engine"),
                           "drop_perplexity": {"dropped": (drop or {}).get("dropped"), "all_pass": (drop or {}).get("all_pass"),
                                               "summary_by_engine": (drop or {}).get("summary_by_engine")}},
        "live_tracker": (summ or {}).get("summary"),
        "pages": pages,
        "lint": {"all_pass": (lint or {}).get("all_pass"), "pending_ticks": pending},
        "aeo_js": {"score": ((aeojs or {}).get("raw") or {}).get("audit", {}).get("score"), "pass": (aeojs or {}).get("pass"),
                   "failed_checks": (aeojs or {}).get("failed_checks")},
        "claim_check": claims_total,
        "human": human["to_do"],
    }
    atomic_write_json(out / "review.json", review)

    rights = rights_line(
        inputs=["research/07-aeo-baseline (raw captures and prompts)", "sell/offer-brief.md", "BRIEF.md", "05-brand/claims.md", "05-brand/voice.md",
                "public pages named in each page's evidence.md (text snapshots dated 2026-11-19)"],
        source="Own text. Evidence is quoted from public pages with the URL, the quote and a dated snapshot for each.",
        licence="Own work. Short quotations from public pages support a claim only; no page text is republished.",
        scope="Internal acceptance example and a local preview. A person ticks every claim and approves publishing (ZAB-69); the engine publishes nothing.",
        ai_disclosure="Page copy written by Claude (aeo-writer role); claim check by GPT-6.1 Sol and TypeSafe Jev; no generated imagery",
        internal_rehearsal=True)
    write_rights_json(out / "rights.json", rights)

    mb = ManifestBuilder("aeo", out, rights=rights, internal_rehearsal=True)
    mb.models = ["claude-sonnet-5-5", "gpt-6.1-sol", "jev-1.14.0"]
    mb.prompt_versions = {"aeo-writer": ROLE_VERSION, "claim-check-sol": "aeo-claimcheck-v1"}
    mb.tools = {"build": "03-pipelines/aeo/build.py", "lint": "03-pipelines/aeo/lint.py", "aeo.js": "npx aeo.js@latest check (0.0.14) on a local preview"}
    for rel in ("06-templates/aeo/answer-page.html", "06-templates/aeo/hub-page.html", "06-templates/aeo/page-skeleton.md", "05-brand/claims.md",
                "05-brand/voice.md", "03-pipelines/aeo/evidence-map.json"):
        mb.add_input(root / rel, "input")
    # the Organization file actually used: a custom one is copied beside the outputs so the manifest hashes those exact bytes
    if org_file is None:
        mb.add_input(root / "03-pipelines/aeo/org.json", "input")
    else:
        used = out / "org-used.json"
        used.write_bytes(Path(org_file).read_bytes())
        mb.add_input(used, "org-config")
        mb.extra_org = "custom (--org), copied to org-used.json"
    for rel in ("BRIEF.md", "sell/offer-brief.md"):
        mb.add_input(repo / rel, "internal-source")
    skip = {"manifest.json"}
    for f in sorted(out.rglob("*")):
        if f.is_file() and f.name not in skip and "__pycache__" not in f.parts:
            mb.add_output(f, "output")
    mb.extra = {"pages": len(pages), "org": getattr(mb, "extra_org", "03-pipelines/aeo/org.json")}
    p = mb.write()
    return {"manifest": str(p), "inputs": len(mb._inputs), "outputs": len(mb._outputs), "pending_ticks": pending}
