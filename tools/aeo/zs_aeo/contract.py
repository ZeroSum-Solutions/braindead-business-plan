"""zs.aeo v1 contract: build, validate and read result envelopes (SS-040 part a, ZAB-161).

Standard library only. `envelope()` builds a valid envelope or raises `ContractError`;
`validate()` checks one; `payload()` returns the body of an envelope or a pre-v1 file.
"""
import copy
import hashlib
import json
import re

from . import __version__

SCHEMA_VERSION = "1.0.0"
KINDS = ("audit", "track", "check", "work_order", "report")
STATUSES = ("ok", "partial", "failed")

_SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
_JOB_ID = re.compile(r"^[A-Za-z0-9._:-]{1,128}$")
_HEX64 = re.compile(r"^[0-9a-f]{64}$")
_CODE = re.compile(r"^[A-Za-z0-9_]{1,64}$")
_EVIDENCE_PREFIX = "evidence://aeo/"


class ContractError(ValueError):
    """A document or an input does not meet the zs.aeo contract."""


def idempotency_key(job_id, kind, producer_version, input_digest) -> str:
    """SHA-256 hex of the four inputs, as a JSON array so no join is ambiguous."""
    try:
        raw = json.dumps([job_id, kind, producer_version, input_digest], separators=(",", ":"))
    except (TypeError, ValueError) as e:
        raise ContractError("idempotency_key inputs must be JSON values") from e
    return hashlib.sha256(raw.encode()).hexdigest()


def _nonempty_str(v) -> bool:
    return isinstance(v, str) and bool(v)


def _rel_path_ok(path: str) -> bool:
    """No leading slash, no backslash, no empty or `..` segment."""
    if not path or path.startswith("/") or "\\" in path:
        return False
    return all(seg not in ("", "..") for seg in path.split("/"))


def _storage_key_ok(key) -> bool:
    return isinstance(key, str) and key.startswith(_EVIDENCE_PREFIX) and _rel_path_ok(key[len(_EVIDENCE_PREFIX):])


def _is_int(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v >= 0


def _check_errors(errors, status, problems):
    if not isinstance(errors, list):
        problems.append("errors must be a list")
        return
    if status == "ok" and errors:
        problems.append("errors must be empty when status is ok")
    if status in ("partial", "failed") and not errors:
        problems.append(f"errors must not be empty when status is {status}")
    for i, e in enumerate(errors):
        p = f"errors[{i}]"
        if not isinstance(e, dict):
            problems.append(f"{p} must be an object")
            continue
        if not (isinstance(e.get("code"), str) and _CODE.match(e["code"])):
            problems.append(f"{p}.code must match [A-Za-z0-9_]{{1,64}}")
        w = e.get("where")
        if not (isinstance(w, str) and len(w) <= 120):
            problems.append(f"{p}.where must be a string of up to 120 chars")
        m = e.get("message")
        if not (isinstance(m, str) and len(m) <= 200 and "\n" not in m and "\r" not in m):
            problems.append(f"{p}.message must be one line of up to 200 chars")


def _check_evidence(items, problems):
    if not isinstance(items, list):
        problems.append("evidence must be a list")
        return
    for i, e in enumerate(items):
        p = f"evidence[{i}]"
        if not isinstance(e, dict):
            problems.append(f"{p} must be an object")
            continue
        if not _nonempty_str(e.get("id")):
            problems.append(f"{p}.id must be a non-empty string")
        if not (isinstance(e.get("sha256"), str) and _HEX64.match(e["sha256"])):
            problems.append(f"{p}.sha256 must be 64 lowercase hex")
        if not isinstance(e.get("media_type"), str):
            problems.append(f"{p}.media_type must be a string")
        if not _is_int(e.get("bytes")):
            problems.append(f"{p}.bytes must be an integer of 0 or more")
        if not _storage_key_ok(e.get("storage_key")):
            problems.append(f"{p}.storage_key must be {_EVIDENCE_PREFIX}<relative path>")


def _check_drafts(items, kind, problems):
    if not isinstance(items, list):
        problems.append("draft_release_files must be a list")
        return
    if items and kind != "work_order":
        problems.append("draft_release_files must be empty unless kind is work_order")
    paths = []
    for i, f in enumerate(items):
        p = f"draft_release_files[{i}]"
        if not isinstance(f, dict):
            problems.append(f"{p} must be an object")
            continue
        path = f.get("path")
        if isinstance(path, str) and _rel_path_ok(path):
            paths.append(path)
        else:
            problems.append(f"{p}.path must be a relative path without '..' or backslash")
        if not isinstance(f.get("mediaType"), str):
            problems.append(f"{p}.mediaType must be a string")
        if not (isinstance(f.get("sha256"), str) and _HEX64.match(f["sha256"])):
            problems.append(f"{p}.sha256 must be 64 lowercase hex")
        if not _is_int(f.get("bytes")):
            problems.append(f"{p}.bytes must be an integer of 0 or more")
        if not _storage_key_ok(f.get("storage_key")):
            problems.append(f"{p}.storage_key must be {_EVIDENCE_PREFIX}<relative path>")
    if len(paths) != len(set(paths)):
        problems.append("draft_release_files paths must each appear once")
    elif paths != sorted(paths):
        problems.append("draft_release_files must be sorted by path")


def validate(doc, kind=None):
    """Check `doc` against zs.aeo v1. Returns `doc`; raises one ContractError listing every problem."""
    if not isinstance(doc, dict):
        raise ContractError("document must be an object")
    problems: list[str] = []

    sv = doc.get("schema_version")
    m = _SEMVER.match(sv) if isinstance(sv, str) else None
    if not m:
        problems.append("schema_version must look like 1.0.0")
    elif int(m.group(1)) != 1:
        problems.append(f"unsupported major version in schema_version {sv}")

    k = doc.get("kind")
    if k not in KINDS:
        problems.append(f"kind must be one of {', '.join(KINDS)}")
    elif kind is not None and k != kind:
        problems.append(f"kind is {k}, expected {kind}")

    status = doc.get("status")
    if status not in STATUSES:
        problems.append(f"status must be one of {', '.join(STATUSES)}")

    jid = doc.get("job_id")
    if not (isinstance(jid, str) and _JOB_ID.match(jid)):
        problems.append("job_id must be 1 to 128 chars of [A-Za-z0-9._:-]")

    ik = doc.get("idempotency_key")
    if not (isinstance(ik, str) and _HEX64.match(ik)):
        problems.append("idempotency_key must be 64 lowercase hex")

    if "errors" not in doc:
        problems.append("errors is required")
    else:
        _check_errors(doc["errors"], status, problems)

    prod = doc.get("producer")
    if not isinstance(prod, dict):
        problems.append("producer must be an object")
    else:
        if not isinstance(prod.get("name"), str):
            problems.append("producer.name must be a string")
        if not isinstance(prod.get("version"), str):
            problems.append("producer.version must be a string")
        if prod.get("git_sha") is not None and not isinstance(prod.get("git_sha"), str):
            problems.append("producer.git_sha must be a string or null")

    subj = doc.get("subject")
    if not isinstance(subj, dict):
        problems.append("subject must be an object")
    else:
        if not _nonempty_str(subj.get("domain")):
            problems.append("subject.domain must be a non-empty string")
        if not _nonempty_str(subj.get("brand")):
            problems.append("subject.brand must be a non-empty string")
        if subj.get("tenant_ref") is not None and not isinstance(subj.get("tenant_ref"), str):
            problems.append("subject.tenant_ref must be a string or null")

    run = doc.get("run")
    if not isinstance(run, dict):
        problems.append("run must be an object")
    else:
        if not _nonempty_str(run.get("id")):
            problems.append("run.id must be a non-empty string")
        for f in ("started_at", "finished_at"):
            if run.get(f) is not None and not isinstance(run.get(f), str):
                problems.append(f"run.{f} must be a string or null")

    lim = doc.get("limits")
    if not (isinstance(lim, list) and all(_nonempty_str(x) for x in lim)):
        problems.append("limits must be a list of non-empty strings")

    pl = doc.get("payload")
    if not isinstance(pl, dict):
        problems.append("payload must be an object")
    elif k == "check":
        if not _nonempty_str(pl.get("check_version")):
            problems.append("payload.check_version must be a non-empty string")
        if not isinstance(pl.get("sections"), (list, dict)):
            problems.append("payload.sections must be a list or an object")

    if "evidence" not in doc:
        problems.append("evidence is required")
    else:
        _check_evidence(doc["evidence"], problems)

    if "draft_release_files" not in doc:
        problems.append("draft_release_files is required")
    else:
        _check_drafts(doc["draft_release_files"], k, problems)

    if problems:
        raise ContractError("; ".join(problems))
    return doc


def envelope(kind, job_id, status, payload, *, input_digest, subject, run, errors=None,
             producer=None, limits=None, evidence=None, draft_release_files=None) -> dict:
    """Build a valid v1 envelope (inputs are deep-copied). Raises ContractError when it is not valid."""
    if not (isinstance(input_digest, str) and 0 < len(input_digest) <= 128):
        raise ContractError("input_digest must be a non-empty string of up to 128 chars")
    prod = copy.deepcopy(producer) if producer is not None else {"name": "zs_aeo", "version": __version__, "git_sha": None}
    version = prod.get("version") if isinstance(prod, dict) else None
    subj = copy.deepcopy(subject) if isinstance(subject, dict) else subject
    if isinstance(subj, dict):
        subj.setdefault("tenant_ref", None)
    rn = copy.deepcopy(run) if isinstance(run, dict) else run
    if isinstance(rn, dict):
        rn.setdefault("started_at", None)
        rn.setdefault("finished_at", None)
    doc = {
        "schema_version": SCHEMA_VERSION,
        "kind": kind,
        "job_id": job_id,
        "idempotency_key": idempotency_key(job_id, kind, version, input_digest),
        "status": status,
        "errors": copy.deepcopy(errors) if errors is not None else [],
        "producer": prod,
        "subject": subj,
        "run": rn,
        "limits": copy.deepcopy(limits) if limits is not None else [],
        "payload": copy.deepcopy(payload),
        "evidence": copy.deepcopy(evidence) if evidence is not None else [],
        "draft_release_files": copy.deepcopy(draft_release_files) if draft_release_files is not None else [],
    }
    return validate(doc)


def payload(doc):
    """The body of a v1 envelope (validated), or a pre-v1 file unchanged. Anything else raises."""
    if not isinstance(doc, dict):
        raise ContractError("document must be an object")
    if "schema_version" in doc:
        return validate(doc)["payload"]
    return doc
