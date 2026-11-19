"""Evidence for cold first lines: a dated snapshot of each public page, its sha256, and a check that the quote is in it.

`evidence-index.json` lists every page a cold draft cites: url, snapshot file, sha256, date seen. `check` confirms for
each cold draft that (1) X-ZS-Source-Url is in the index, (2) the snapshot bytes still match their hash, and (3) the
header quote appears in the snapshot text (whitespace and quote marks normalised). A person ticks the facts
(HUMAN: the ZAB-55 approver) in `review.json`; this module never writes that tick.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from _lib.hashing import sha256_file

from . import eml


def norm(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip().lower()


def load_index(folder: Path) -> dict:
    p = folder / "evidence-index.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {"pages": []}


def check(out_dir: Path, emls: list[Path]) -> dict:
    idx = load_index(out_dir / "evidence")
    by_url = {p["url"]: p for p in idx.get("pages", [])}
    rows, ok_all = [], True
    for f in emls:
        m = eml.parse(f)
        if m.kind != "cold":
            continue
        url, quote = m.h("X-ZS-Source-Url"), m.h("X-ZS-Source-Quote")
        row = {"draft": m.h("X-ZS-Draft-Id"), "url": url, "problems": []}
        page = by_url.get(url)
        if not page:
            row["problems"].append("source URL is not in evidence-index.json")
        else:
            snap = out_dir / "evidence" / page["file"]
            if not snap.is_file():
                row["problems"].append(f"snapshot missing: {page['file']}")
            else:
                if sha256_file(snap) != page["sha256"]:
                    row["problems"].append("snapshot bytes changed since it was indexed")
                if norm(quote) not in norm(snap.read_text(encoding="utf-8")):
                    row["problems"].append("the quote is not in the snapshot")
                row["snapshot"] = page["file"]
                row["sha256"] = page["sha256"]
        row["pass"] = not row["problems"]
        ok_all &= row["pass"]
        rows.append(row)
    return {"pass": ok_all, "drafts": rows}


def build_index(out_dir: Path, pages: list[dict]) -> dict:
    """pages: [{url, file, seen_on}]. Hashes each snapshot and writes evidence-index.json."""
    from _lib.atomic import atomic_write_json
    doc = {"note": "Text snapshots of public pages, taken on the date shown, for the first line of each cold draft. Nothing here is private.",
           "pages": [{**p, "sha256": sha256_file(out_dir / "evidence" / p["file"])} for p in pages]}
    atomic_write_json(out_dir / "evidence" / "evidence-index.json", doc)
    return doc
