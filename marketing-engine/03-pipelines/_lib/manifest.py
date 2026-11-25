"""manifest.json per run (SPEC 3.5) and the rights line (SPEC 2.3).

A manifest lists every input and output with SHA-256. `verify()` re-hashes every listed file: one
changed byte fails it, and so does an edit to the manifest itself (`content_digest`).

Paths inside a manifest are relative to the manifest's folder, or an `asset_id` that resolves through
assets/INDEX.json. Nothing absolute and no secret is ever written (the writer refuses).
"""
from __future__ import annotations

import json
import os
import secrets
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from . import SCHEMA_VERSION
from .atomic import atomic_write_json
from .hashing import sha256_file, sha256_json
from .secrets_scan import scan_text

RIGHTS_KEYS = ("inputs", "source", "licence", "scope", "ai_disclosure")
MANIFEST_NAME = "manifest.json"


class ManifestError(ValueError):
    pass


def new_run_id(pipeline: str) -> str:
    return f"{pipeline}-{time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())}-{secrets.token_hex(3)}"


def rights_line(*, inputs: list[str], source: str, licence: str, scope: str,
                ai_disclosure: str = "none", permissions: list[str] | None = None,
                internal_rehearsal: bool = False, job_ids: list[str] | None = None) -> dict:
    """Build a rights block. `ai_disclosure` is "none" or a plain description of what was generated."""
    r: dict[str, Any] = {"inputs": list(inputs), "source": source, "licence": licence, "scope": scope,
                         "ai_disclosure": ai_disclosure}
    if permissions:
        r["permissions"] = list(permissions)
    if job_ids:
        r["job_ids"] = list(job_ids)
    if internal_rehearsal:
        r["internal_rehearsal"] = True
    validate_rights(r)
    return r


def validate_rights(r: dict) -> None:
    missing = [k for k in RIGHTS_KEYS if k not in r]
    if missing:
        raise ManifestError(f"rights line is missing {missing}")
    if not isinstance(r["inputs"], list) or not r["inputs"]:
        raise ManifestError("rights.inputs must be a non-empty list")
    for k in ("source", "licence", "scope", "ai_disclosure"):
        if not isinstance(r[k], str) or not r[k].strip():
            raise ManifestError(f"rights.{k} must be a non-empty string")


def rights_text(r: dict) -> str:
    """One readable line for a caption file or a review page."""
    ai = "no AI-generated material" if r["ai_disclosure"].strip().lower() == "none" else f"AI: {r['ai_disclosure']}"
    return (f"Rights: inputs {', '.join(r['inputs'])}; source {r['source']}; licence {r['licence']}; "
            f"scope {r['scope']}; {ai}.")


def write_rights_json(path: str | Path, rights: dict) -> Path:
    validate_rights(rights)
    return atomic_write_json(path, rights)


def _file_entry(base: Path, path: str | Path, role: str | None = None) -> dict:
    p = Path(path)
    if not p.is_absolute():
        p = (base / p)
    p = p.resolve()
    if not p.is_file():
        raise ManifestError(f"listed file does not exist: {p}")
    rel = os.path.relpath(p, base.resolve())
    e = {"path": Path(rel).as_posix(), "sha256": sha256_file(p), "bytes": p.stat().st_size}
    if role:
        e["role"] = role
    return e


@dataclass
class ManifestBuilder:
    pipeline: str
    run_dir: Path
    run_id: str = ""
    models: list = field(default_factory=list)
    prompt_versions: dict = field(default_factory=dict)
    tools: dict = field(default_factory=dict)
    higgsfield: list = field(default_factory=list)
    ai_generated: bool = False
    rights: dict | None = None
    qc: Any = None
    judge: Any = None
    approval_ref: str | None = None
    internal_rehearsal: bool = False
    extra: dict = field(default_factory=dict)
    _inputs: list = field(default_factory=list)
    _outputs: list = field(default_factory=list)

    def __post_init__(self) -> None:
        self.run_dir = Path(self.run_dir)
        self.run_id = self.run_id or new_run_id(self.pipeline)

    def add_input(self, path: str | Path, role: str | None = None) -> "ManifestBuilder":
        self._inputs.append(_file_entry(self.run_dir, path, role))
        return self

    def add_output(self, path: str | Path, role: str | None = None) -> "ManifestBuilder":
        self._outputs.append(_file_entry(self.run_dir, path, role))
        return self

    def add_asset_input(self, asset_id: str, sha256: str, role: str | None = None) -> "ManifestBuilder":
        e = {"asset_id": asset_id, "sha256": sha256}
        if role:
            e["role"] = role
        self._inputs.append(e)
        return self

    def add_higgsfield(self, job_id: str, model: str, credits: float, prompt: str,
                       cost_probe: str | None = None) -> "ManifestBuilder":
        j = {"job_id": job_id, "model": model, "credits": credits, "prompt": prompt}
        if cost_probe:
            j["cost_probe"] = cost_probe
        self.higgsfield.append(j)
        self.ai_generated = True
        return self

    def build(self) -> dict:
        from .models import BANNED_MODELS  # local import: models imports runlog imports data
        if self.rights is None:
            raise ManifestError("a manifest needs a rights block (inputs, source, licence, scope, ai_disclosure)")
        validate_rights(self.rights)
        body = {
            "schema_version": SCHEMA_VERSION,
            "run_id": self.run_id,
            "pipeline": self.pipeline,
            "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "internal_rehearsal": self.internal_rehearsal or bool(self.rights.get("internal_rehearsal")),
            "inputs": self._inputs,
            "models": self.models,
            "prompt_versions": self.prompt_versions,
            "tools": self.tools,
            "higgsfield": self.higgsfield,
            "ai_generated": self.ai_generated or bool(self.higgsfield),
            "outputs": self._outputs,
            "rights": self.rights,
            "qc": self.qc,
            "judge": self.judge,
            "approval_ref": self.approval_ref,
        }
        clash = sorted(set(self.extra) & (set(body) | {"content_digest"}))
        if clash:
            raise ManifestError(f"`extra` must not overwrite manifest fields: {clash}")
        body.update(self.extra)
        # Validate the document as a whole, after every merge: a banned model id may not appear in
        # `models`, in a Higgsfield job, or in any `extra` field.
        text = json.dumps(body, sort_keys=True, ensure_ascii=False)
        for b in BANNED_MODELS:
            if b in text:
                raise ManifestError(f"banned model id in manifest: {b}")
        body["content_digest"] = sha256_json({k: v for k, v in body.items() if k != "content_digest"})
        return body

    def write(self, name: str = MANIFEST_NAME) -> Path:
        body = self.build()
        text = json.dumps(body, indent=2, sort_keys=True, ensure_ascii=False)
        hits = scan_text(text)
        if hits:
            raise ManifestError("refusing to write a manifest that holds secret-like text: "
                                + ", ".join(f"{h.kind}@line{h.line}" for h in hits))
        return atomic_write_json(self.run_dir / name, body)


@dataclass
class VerifyReport:
    ok: bool
    checked: int
    problems: list[dict]

    def as_dict(self) -> dict:
        return {"ok": self.ok, "checked": self.checked, "problems": self.problems}


def verify(manifest_path: str | Path, *, asset_index: dict | None = None) -> VerifyReport:
    """Re-hash every file a manifest lists. Fails on a changed byte, a missing file or an edited manifest."""
    mp = Path(manifest_path)
    base = mp.parent
    m = json.loads(mp.read_text(encoding="utf-8"))
    problems: list[dict] = []
    digest = m.get("content_digest")
    if digest is None:
        problems.append({"kind": "manifest", "problem": "content_digest missing"})
    elif sha256_json({k: v for k, v in m.items() if k != "content_digest"}) != digest:
        problems.append({"kind": "manifest", "problem": "manifest was edited after it was written"})
    for key in ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools",
                "higgsfield", "ai_generated", "rights"):
        if key not in m:
            problems.append({"kind": "manifest", "problem": f"missing key {key!r}"})
    try:
        validate_rights(m.get("rights") or {})
    except ManifestError as e:
        problems.append({"kind": "rights", "problem": str(e)})
    checked = 0
    for section in ("inputs", "outputs"):
        for e in m.get(section, []):
            checked += 1
            expected = e.get("sha256")
            if "asset_id" in e:
                if asset_index is None:
                    from . import assets
                    asset_index = assets.load_index()
                rec = {a["id"]: a for a in asset_index.get("assets", [])}.get(e["asset_id"])
                if rec is None:
                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "asset id not in index"})
                    continue
                if rec.get("sha256") != expected:
                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "index sha256 differs"})
                # Index metadata never stands in for the bytes: the file must be readable here.
                target = Path(rec["resolved_path"]) if rec.get("resolved_path") else None
                if target is None or not target.is_file():
                    problems.append({"kind": section, "asset_id": e["asset_id"],
                                     "problem": "asset file missing or unresolved; cannot re-hash"})
                elif sha256_file(target) != expected:
                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "file sha256 differs"})
                continue
            p = (base / e["path"]).resolve()
            if not p.is_file():
                problems.append({"kind": section, "path": e["path"], "problem": "file missing"})
            elif sha256_file(p) != expected:
                problems.append({"kind": section, "path": e["path"], "problem": "sha256 mismatch",
                                 "expected": expected, "actual": sha256_file(p)})
    return VerifyReport(not problems, checked, problems)
