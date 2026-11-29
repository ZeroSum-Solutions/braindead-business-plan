"""zs.aeo v1 contract: build, validate and read result envelopes (SS-040 part a, ZAB-161).

Standard library only. `envelope()` builds a valid envelope or raises `ContractError`;
`validate()` checks one; `payload()` returns the body of an envelope or a pre-v1 file.
Only `ContractError` leaves these functions, whatever the input.
"""
import copy
import hashlib
import json
import math
import re

from . import __version__

SCHEMA_VERSION = "1.0.0"
KINDS = ("audit", "track", "check", "work_order", "report")
STATUSES = ("ok", "partial", "failed")
MAX_DEPTH = 64  # deepest nesting of lists and dicts a document may hold

# Every pattern is matched with fullmatch, so a trailing line feed never passes. Digits are 0-9 only.
_SEMVER = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
_JOB_ID = re.compile(r"[A-Za-z0-9._:-]{1,128}")
_HEX64 = re.compile(r"[0-9a-f]{64}")
_CODE = re.compile(r"[A-Za-z0-9_]{1,64}")
_EVIDENCE_PREFIX = "evidence://aeo/"
# Control characters (U+0000-U+001F, U+007F, U+0085, U+2028, U+2029) and white space that may not edge a segment.
_CONTROL = frozenset(list(map(chr, range(0x20))) + ["\x7f", "\x85", "\u2028", "\u2029"])
_SPACE = frozenset([" ", "\u00a0", "\u1680", "\u202f", "\u205f", "\u3000", "\ufeff"]
                   + list(map(chr, range(0x2000, 0x200b))))


class ContractError(ValueError):
    """A document or an input does not meet the zs.aeo contract."""


def idempotency_key(job_id, kind, producer_version, input_digest) -> str:
    """SHA-256 hex of the four inputs, as a JSON array so no join is ambiguous."""
    try:
        raw = json.dumps([job_id, kind, producer_version, input_digest], separators=(",", ":"))
        return hashlib.sha256(raw.encode()).hexdigest()
    except (TypeError, ValueError, OverflowError, RecursionError) as e:
        raise ContractError("idempotency_key inputs must be JSON values") from e


def _walk(v, where, depth=0, active=None):
    """Raise ContractError unless `v` is JSON only: no cycle, nesting up to MAX_DEPTH, str keys, finite floats."""
    active = set() if active is None else active
    if v is None or isinstance(v, (bool, int)):
        return
    if isinstance(v, float):
        if not math.isfinite(v):
            raise ContractError(f"{where} must be a finite number")
    elif isinstance(v, str):
        try:
            v.encode("utf-8")
        except UnicodeEncodeError:
            raise ContractError(f"{where} is not valid UTF-8 text") from None
    elif isinstance(v, (list, dict)):
        if id(v) in active:
            raise ContractError(f"{where} repeats one of its own parents (cycle)")
        if depth >= MAX_DEPTH:
            raise ContractError(f"{where} is nested deeper than {MAX_DEPTH}")
        active.add(id(v))
        if isinstance(v, list):
            for i, x in enumerate(v):
                _walk(x, f"{where}[{i}]", depth + 1, active)
        else:
            for k, x in v.items():
                if not isinstance(k, str):
                    raise ContractError(f"{where} has a key that is not a string")
                _walk(k, f"{where} key", depth + 1, active)
                _walk(x, f"{where}[{k[:40]!r}]", depth + 1, active)
        active.discard(id(v))
    else:
        raise ContractError(f"{where} holds a {type(v).__name__}, which is not a JSON value")


def _nonempty_str(v) -> bool:
    return isinstance(v, str) and bool(v)


def _clean_text(v, limit) -> bool:
    return isinstance(v, str) and len(v) <= limit and not any(ch in _CONTROL for ch in v)


def _rel_path_ok(path) -> bool:
    """One rule for a draft path and the rest of a storage_key (the text after evidence://aeo/)."""
    if not isinstance(path, str) or not path or path.startswith("/"):
        return False
    if "\\" in path or "%" in path or any(ch in _CONTROL for ch in path):
        return False
    segs = path.split("/")
    for seg in segs:
        if seg in ("", ".", "..") or seg[0] in _SPACE or seg[-1] in _SPACE:
            return False
    return not (segs[0].startswith("~") or ":" in segs[0])


def _storage_key_ok(key) -> bool:
    return isinstance(key, str) and key.startswith(_EVIDENCE_PREFIX) and _rel_path_ok(key[len(_EVIDENCE_PREFIX):])


def _is_int(v) -> bool:
    return type(v) is int and v >= 0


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
        if not (isinstance(e.get("code"), str) and _CODE.fullmatch(e["code"])):
            problems.append(f"{p}.code must match [A-Za-z0-9_]{{1,64}}")
        if not _clean_text(e.get("where"), 120):
            problems.append(f"{p}.where must be text of up to 120 chars with no control character")
        if not _clean_text(e.get("message"), 200):
            problems.append(f"{p}.message must be one line of up to 200 chars with no control character")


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
        if not (isinstance(e.get("sha256"), str) and _HEX64.fullmatch(e["sha256"])):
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
        if _rel_path_ok(path):
            paths.append(path)
        else:
            problems.append(f"{p}.path must be a clean relative path (no '.' or '..' segment, backslash, %, control or edge white space, ~ or : in the first segment)")
        if not isinstance(f.get("mediaType"), str):
            problems.append(f"{p}.mediaType must be a string")
        if not (isinstance(f.get("sha256"), str) and _HEX64.fullmatch(f["sha256"])):
            problems.append(f"{p}.sha256 must be 64 lowercase hex")
        if not _is_int(f.get("bytes")):
            problems.append(f"{p}.bytes must be an integer of 0 or more")
        if not _storage_key_ok(f.get("storage_key")):
            problems.append(f"{p}.storage_key must be {_EVIDENCE_PREFIX}<relative path>")
    if len(paths) != len(set(paths)):
        problems.append("draft_release_files paths must each appear once")
    if paths != sorted(paths):
        problems.append("draft_release_files must be sorted by path")


def validate(doc, kind=None):
    """Check `doc` against zs.aeo v1. Returns `doc`; raises one ContractError listing every problem.

    A consumer that stores results calls `validate(doc, kind=...)` first and does not store when
    `status == "failed"`."""
    try:
        return _validate(doc, kind)
    except ContractError:
        raise
    except (RecursionError, TypeError, ValueError, OverflowError) as e:
        raise ContractError("document could not be checked") from e


def _validate(doc, kind):
    if not isinstance(doc, dict):
        raise ContractError("document must be an object")
    _walk(doc, "document")
    problems: list[str] = []

    sv = doc.get("schema_version")
    m = _SEMVER.fullmatch(sv) if isinstance(sv, str) else None
    if not m:
        problems.append("schema_version must look like 1.0.0 (no leading zeros)")
    elif m.group(1) != "1":
        problems.append(f"unsupported major version in schema_version {sv[:40]}")

    k = doc.get("kind")
    if k not in KINDS:
        problems.append(f"kind must be one of {', '.join(KINDS)}")
    elif kind is not None and k != kind:
        problems.append(f"kind is {k}, expected {kind}")

    status = doc.get("status")
    if status not in STATUSES:
        problems.append(f"status must be one of {', '.join(STATUSES)}")

    jid = doc.get("job_id")
    if not (isinstance(jid, str) and _JOB_ID.fullmatch(jid)):
        problems.append("job_id must be 1 to 128 chars of [A-Za-z0-9._:-]")

    ik = doc.get("idempotency_key")
    if not (isinstance(ik, str) and _HEX64.fullmatch(ik)):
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
        if "git_sha" not in prod or not (prod["git_sha"] is None or isinstance(prod["git_sha"], str)):
            problems.append("producer.git_sha must be present, a string or null")

    subj = doc.get("subject")
    if not isinstance(subj, dict):
        problems.append("subject must be an object")
    else:
        if not _nonempty_str(subj.get("domain")):
            problems.append("subject.domain must be a non-empty string")
        if not _nonempty_str(subj.get("brand")):
            problems.append("subject.brand must be a non-empty string")
        if "tenant_ref" not in subj or not (subj["tenant_ref"] is None or isinstance(subj["tenant_ref"], str)):
            problems.append("subject.tenant_ref must be present, a string or null")

    run = doc.get("run")
    if not isinstance(run, dict):
        problems.append("run must be an object")
    else:
        if not _nonempty_str(run.get("id")):
            problems.append("run.id must be a non-empty string")
        for f in ("started_at", "finished_at"):
            if f not in run or not (run[f] is None or isinstance(run[f], str)):
                problems.append(f"run.{f} must be present, a string or null")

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
    try:
        return _envelope(kind, job_id, status, payload, input_digest, subject, run, errors, producer, limits,
                         evidence, draft_release_files)
    except ContractError:
        raise
    except (RecursionError, TypeError, ValueError, OverflowError) as e:
        raise ContractError("envelope inputs could not be checked") from e


def _envelope(kind, job_id, status, payload, input_digest, subject, run, errors, producer, limits, evidence,
              draft_release_files):
    given = {"kind": kind, "job_id": job_id, "status": status, "payload": payload, "input_digest": input_digest,
             "subject": subject, "run": run, "errors": errors, "producer": producer, "limits": limits,
             "evidence": evidence, "draft_release_files": draft_release_files}
    for name, value in given.items():  # JSON-only check runs before any copy
        _walk(value, name)
    if not (isinstance(input_digest, str) and 0 < len(input_digest) <= 128):
        raise ContractError("input_digest must be a non-empty string of up to 128 chars")
    prod = copy.deepcopy(producer) if producer is not None else {"name": "zs_aeo", "version": __version__, "git_sha": None}
    if isinstance(prod, dict):
        prod.setdefault("git_sha", None)
    subj = copy.deepcopy(subject)
    if isinstance(subj, dict):
        subj.setdefault("tenant_ref", None)
    rn = copy.deepcopy(run)
    if isinstance(rn, dict):
        rn.setdefault("started_at", None)
        rn.setdefault("finished_at", None)
    version = prod.get("version") if isinstance(prod, dict) else None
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
    """The body of a v1 envelope (validated), or a pre-v1 file unchanged. Anything else raises.

    A dict with no `schema_version` that holds `idempotency_key`, or all of `kind`, `status` and `payload`, is a
    damaged envelope and raises. A `failed` envelope still returns its body: a consumer that stores results calls
    `validate(doc, kind=...)` first and does not store when `status == "failed"`."""
    if not isinstance(doc, dict):
        raise ContractError("document must be an object")
    if "schema_version" in doc:
        return validate(doc)["payload"]
    if "idempotency_key" in doc or {"kind", "status", "payload"} <= doc.keys():
        raise ContractError("document looks like an envelope but has no schema_version")
    return doc
