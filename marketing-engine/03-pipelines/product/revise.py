"""Reviewer note -> v2. One scene kind changes; every other scene stays the identical cached segment.

A note is a Markdown file with one fenced `json` block listing changes: [{"kind": "approve", "set": {"headline": "...", "ring": "accent"}}].
`kind` selects every scene of that kind in every format (so the 16:9 film and the cuts stay consistent). Only the fields
`headline`, `support`, `kicker`, `ring` may be set. v2 is gated (validate, HG7) and rendered like v1, then compared with v1 frame by frame.
"""
from __future__ import annotations

import hashlib
import json
import re
import time
from pathlib import Path

from _lib.atomic import atomic_write_json, atomic_write_text
from _lib.paths import engine_root

from . import build, checks, plan, render, tick

EDITABLE = ("headline", "support", "kicker", "ring")
NOTE_NAME = "reviewer-note.md"

ACCEPTANCE_NOTE = """# Reviewer note for v1 of the product film

Status: written by the build agent for the acceptance run, to exercise the revision path. It is not a person's review.
A real note replaces this file (same format) and `engine product revise --note <file>` rebuilds v2 from it.

Note, as a reviewer would say it: "On the approval scene the line reads like a rule we made up. Say what happens in plain words,
and make the press ring violet like the brand accent instead of blue, so the one action on the screen matches the headline."

## Changes

```json
[
  {"kind": "approve",
   "set": {"headline": "Nothing goes out until a *person approves.*", "ring": "accent"}}
]
```
"""


class ReviseError(RuntimeError):
    pass


def parse_note(text: str) -> list[dict]:
    m = re.search(r"```json\s*(.*?)```", text, re.S)
    if not m:
        raise ReviseError("the note has no ```json block with the changes")
    try:
        changes = json.loads(m.group(1))
    except ValueError as exc:
        raise ReviseError(f"the changes block is not valid JSON: {exc}") from exc
    if not isinstance(changes, list) or not changes:
        raise ReviseError("the changes block must be a non-empty list")
    for c in changes:
        if c.get("kind") not in plan.load_template().KINDS or not isinstance(c.get("set"), dict) or not c["set"]:
            raise ReviseError(f"a change needs a known `kind` and a non-empty `set`: {c!r}")
        bad = sorted(set(c["set"]) - set(EDITABLE))
        if bad:
            raise ReviseError(f"fields {bad} may not be set by a note (allowed: {list(EDITABLE)})")
    return changes


def apply(doc: dict, changes: list[dict]) -> tuple[dict, list[str]]:
    """A deep copy of `doc` with the changes applied, and the ids of the scenes that changed."""
    new = json.loads(json.dumps(doc))
    new["version"] = "v2"
    touched: list[str] = []
    for c in changes:
        for fmt in new["formats"].values():
            for s in fmt["scenes"]:
                if s["kind"] == c["kind"]:
                    if any(s.get(k) != v for k, v in c["set"].items()):
                        s.update(c["set"])
                        if s["id"] not in touched:
                            touched.append(s["id"])
    if not touched:
        raise ReviseError("the note changes nothing: no scene differs after applying it")
    return new, touched


def load_v1(dest: Path) -> dict:
    p = dest / "scenes.json"
    if not p.is_file():
        raise ReviseError("v1 does not exist: run `engine product build` first")
    d = json.loads(p.read_text())
    for fmt in d["formats"].values():
        fmt.pop("render", None)
        fmt.pop("timeline", None)
    return d


def scene_specs(doc: dict) -> dict:
    """{aspect: {scene id: the scene's plan fields}} without the render records."""
    return {a: {s["id"]: s for s in f["scenes"]} for a, f in doc["formats"].items()}


def changed_between(d1: dict, d2: dict) -> dict[str, list[str]]:
    """Per aspect, the ids of the scenes whose plan differs between two plans. Derived from the plans, never from a record that claims it.
    The two plans must have the same formats and the same scene ids in the same order."""
    out = {}
    if list(d1["formats"]) != list(d2["formats"]):
        raise ReviseError("v1 and v2 do not have the same formats")
    for a in d1["formats"]:
        ids1, ids2 = [s["id"] for s in d1["formats"][a]["scenes"]], [s["id"] for s in d2["formats"][a]["scenes"]]
        if ids1 != ids2:
            raise ReviseError(f"{a}: v1 scenes {ids1} and v2 scenes {ids2} differ")
        s1, s2 = scene_specs(d1)[a], scene_specs(d2)[a]
        out[a] = [i for i in ids1 if s1[i] != s2[i]]
    return out


def film_digests(d: Path) -> dict[str, str]:
    return tick.film_hashes(d)


def run(note: str | Path | None = None, *, force: bool = False) -> dict:
    t0 = time.time()
    root = engine_root()
    v1dir = root / plan.OUT_REL
    v2dir = v1dir / "v2"
    v2dir.mkdir(parents=True, exist_ok=True)
    note_path = Path(note).expanduser() if note else v2dir / NOTE_NAME
    if note and note_path.resolve() != (v2dir / NOTE_NAME).resolve():
        atomic_write_text(v2dir / NOTE_NAME, note_path.read_text())
    elif not note_path.is_file():
        atomic_write_text(note_path, ACCEPTANCE_NOTE)
    changes = parse_note((v2dir / NOTE_NAME).read_text())
    v1doc = load_v1(v1dir)
    v1full = json.loads((v1dir / "scenes.json").read_text())
    doc2, touched_by_note = apply(v1doc, changes)
    per_aspect = changed_between(v1doc, doc2)
    touched = sorted({i for ids in per_aspect.values() for i in ids}, key=lambda x: touched_by_note.index(x) if x in touched_by_note else 99)
    if set(touched) != set(touched_by_note):
        raise ReviseError(f"the scenes that differ {touched} are not the scenes the note changed {touched_by_note}")
    scanned = build.gate(doc2)
    rendered = build.render_set(doc2, v2dir, force=force, force_ids=set(touched))
    flags = plan.flags_of(plan.load_brand())
    rec = build.scenes_record(doc2, rendered, version="v2", extra={
        "parent": {"version": "v1", "scenes_sha256": hashlib.sha256((v1dir / "scenes.json").read_bytes()).hexdigest()},
        "changed_scenes": touched, "note": NOTE_NAME, "note_sha256": hashlib.sha256((v2dir / NOTE_NAME).read_bytes()).hexdigest(),
        "flags": {k: flags[k] for k in ("name_approved", "price_approved")}})
    atomic_write_json(v2dir / "scenes.json", rec)
    identity = {}
    for aspect in doc2["formats"]:
        t1, t2 = v1full["formats"][aspect]["timeline"], rendered[aspect]["scenes"]
        s1 = [{**s, **t} for s, t in zip(v1full["formats"][aspect]["scenes"], t1)]
        s2 = [{**s, **t} for s, t in zip(doc2["formats"][aspect]["scenes"], t2)]
        rep = checks.identity_report(v1dir / build.OUT_NAMES[aspect], v2dir / build.OUT_NAMES[aspect], s1, s2)
        identity[aspect] = {"report": rep, "changed": per_aspect[aspect]}
    atomic_write_json(v2dir / "identity.json", {
        "schema": "product-identity-2", "method": "ffmpeg framemd5 of the decoded video frames of each scene interval, v1 against v2",
        "changed_scenes": touched, "films": {"v1": film_digests(v1dir), "v2": film_digests(v2dir)},
        "scenes_sha256": {"v1": hashlib.sha256((v1dir / "scenes.json").read_bytes()).hexdigest(), "v2": hashlib.sha256((v2dir / "scenes.json").read_bytes()).hexdigest()},
        "formats": identity})
    atomic_write_text(v2dir / "diff.md", diff_text(v1doc, doc2, touched, identity, film_digests(v1dir), film_digests(v2dir)))
    fin = build.finish_version(doc2, v2dir, rendered, version="v2", qc_note="run `engine product check`; it compares v2 with v1 frame by frame",
                               extra_outputs=["identity.json", "diff.md", NOTE_NAME])
    return {"out": str(v2dir), "changed_scenes": touched, "strings_scanned": scanned, "seconds": round(time.time() - t0, 1),
            "identity": {a: [{"id": r["id"], "identical": r["identical"], "frames": r["frames"]} for r in v["report"]["scenes"]] for a, v in identity.items()},
            "claims": fin["claims"]}


def diff_text(d1: dict, d2: dict, touched: list[str], identity: dict, f1: dict[str, str], f2: dict[str, str]) -> str:
    L = ["# v1 to v2: what changed", "", "Only the scenes below changed. Every other scene is the same encoded segment, so its frames are identical "
         "(`identity.json` holds the per-scene frame comparison).", "",
         "Film digests this page describes (sha256, first 16):", ""]
    for a in sorted(f1):
        L.append(f"- {a}: v1 `{f1[a][:16]}`, v2 `{f2[a][:16]}`")
    L.append("")
    for aspect in d1["formats"]:
        a = {s["id"]: s for s in d1["formats"][aspect]["scenes"]}
        b = {s["id"]: s for s in d2["formats"][aspect]["scenes"]}
        for sid in b:
            if a[sid] != b[sid]:
                L.append(f"## {aspect} / {sid}")
                for k in sorted(set(a[sid]) | set(b[sid])):
                    if a[sid].get(k) != b[sid].get(k):
                        L.append(f"- {k}: `{a[sid].get(k)}` -> `{b[sid].get(k)}`")
                L.append("")
        rep = identity[aspect]["report"]["scenes"]
        same = [r["id"] for r in rep if r["identical"]]
        L.append(f"{aspect}: frame-identical scenes ({len(same)} of {len(rep)}): {', '.join(same)}")
        L.append("")
    return "\n".join(L)
