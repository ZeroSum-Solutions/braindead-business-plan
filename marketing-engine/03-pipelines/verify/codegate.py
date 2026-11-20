"""Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.

A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
runner accepts a record only when
  * the file's current bytes hash to the recorded SHA-256,
  * the transcript exists and hashes to the recorded transcript SHA-256,
  * the transcript lies inside the repo, its `.exit` file next to it reads 0, and its header says `model: gpt-6.1-sol` and
    read-only sandbox, and
  * either the record is `clean`: Sol's final message holds the token of the current bytes (Sol read exactly these
    bytes), lists no BLOCK or WARN, and the transcript ends with `VERDICT: CLEAN`; or the record is
    `fixed-after-escalation`: Sol's output names this file, every finding the record lists names this file and is closed
    in 08-audit/findings.jsonl, and no BLOCK finding that names this file is still open.
A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.

Two checks keep a builder from writing the evidence it is judged by:
  * the transcript's `session id:` must name a real session in the Codex session store (`~/.codex/sessions`, outside every
    audited file; `ZS_CODEX_SESSIONS` overrides it only in the engine test run): the stored session's model is Sol, its sandbox read-only, it
    completed, and its final message is the final message in the transcript;
  * a `fixed-after-escalation` record needs, besides the escalation transcript that closed the findings, a
    `confirm_transcript` of a Sol session whose final message names the token of the FINAL bytes and ends
    `VERDICT: CLEAN`. A later edit changes the token; the old transcript cannot cover it.
"""
from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass
from pathlib import Path

from _lib.hashing import sha256_file

REVIEWS = "08-audit/checks/reviews"
CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
SOL_MODEL = "gpt-6.1-sol"
CLOSED = ("fixed", "false", "no_change_needed")
_FINDING_LINE = re.compile(r"^\s*-\s*\**(BLOCK|WARN)\b", re.M)


def token(rel: str, sha: str) -> str:
    return f"{rel}@{sha[:16]}"


def core_members(root: Path) -> list[str]:
    d = Path(root) / "03-pipelines" / "verify"
    names = sorted(p.name for p in d.glob("*.py"))
    return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]


def core_sha(root: Path) -> tuple[str, dict[str, str]]:
    from _lib.hashing import sha256_json
    files = {}
    for rel in core_members(root):
        p = Path(root) / rel
        files[rel] = sha256_file(p) if p.is_file() else "missing"
    return sha256_json(files), files


@dataclass(frozen=True)
class Verdict:
    ok: bool
    reason: str
    record: dict | None = None


def _load(path: Path) -> dict | None:
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else None
    except (OSError, ValueError):
        return None


def _names(rels: list[str]) -> list[str]:
    """The ways a finding can name a file: the repo-relative path, or its last two parts (`verify/ctx.py`)."""
    out = []
    for r in rels:
        out.append(r)
        parts = r.split("/")
        if len(parts) > 2:
            out.append("/".join(parts[-2:]))
    return out


def _mentions(row: dict, rels: list[str]) -> bool:
    if row.get("file") in rels:
        return True
    text = f"{row.get('file') or ''} {row.get('title') or ''}"
    return any(re.search(r"(?<![\w./-])" + re.escape(n) + r"(?![\w-])", text) for n in _names(rels))


def _closed(root: Path, ids: list[str], rels: list[str] | None = None) -> tuple[bool, str]:
    """Every listed finding is closed (and, with `rels`, names one of those files), and no BLOCK finding that names one
    of those files is still open (a fix round cannot leave a BLOCK against the file behind and list only the rest)."""
    rows = {}
    p = Path(root) / "08-audit" / "findings.jsonl"
    try:
        for ln in p.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                r = json.loads(ln)
                if isinstance(r, dict):
                    rows[r.get("id")] = r      # later rows supersede earlier ones
    except (OSError, ValueError):
        return False, "findings.jsonl cannot be read"
    for i in ids:
        r = rows.get(i)
        if r is None:
            return False, f"finding {i} is not in findings.jsonl"
        if r.get("status") not in CLOSED:
            return False, f"finding {i} is {r.get('status')}"
        if rels is not None and not _mentions(r, rels):
            return False, f"finding {i} does not name {rels[0] if len(rels) == 1 else 'a verifier core file'}"
    if rels is not None:
        still = [i for i, r in rows.items() if r.get("kind") != "review" and r.get("severity") == "BLOCK"
                 and r.get("status") not in CLOSED + ("tracked",) and _mentions(r, rels)]
        if still:
            return False, f"BLOCK findings against this file are still open: {still[:4]}"
    return True, "all listed findings closed"


def _transcript_path(root: Path, rec: dict, field: str = "transcript") -> Path | None:
    rel = str(rec.get(field) or "")
    if not rel or Path(rel).is_absolute():
        return None
    tp = (Path(root) / rel).resolve()
    try:
        tp.relative_to(Path(root).resolve())
    except ValueError:
        return None
    return tp


def _final(txt: str) -> str:
    """Sol's last message: everything after the last `codex` marker."""
    i = txt.rfind("\ncodex\n")
    return txt[i:] if i >= 0 else ""



def _under_tests() -> bool:
    """True only when this process is the engine's own test run (`engine test`, `python -m unittest`). A verify run, a check
    or a script the builder starts never is, so the environment cannot swap in a store of fabricated sessions there."""
    import sys
    a = [os.path.basename(x) for x in sys.argv[:3]]
    return "unittest" in sys.modules and (a[:1] == ["unittest"] or a[:1] == ["__main__.py"] or "test" in a[1:2])


def _sessions_dir() -> Path:
    """The Codex session store: `~/.codex/sessions`. `ZS_CODEX_SESSIONS` replaces it only inside the engine's own test run."""
    override = os.environ.get("ZS_CODEX_SESSIONS") if _under_tests() else None
    return Path(override or (Path.home() / ".codex" / "sessions"))


def _inside(path: Path, root: Path | None) -> bool:
    """True when `path` (symlinks resolved) is the audited tree or sits under it. A session store a builder can write is not
    evidence, so a store, or one rollout file, that lives in the repo being audited is never accepted."""
    if root is None:
        return False
    try:
        Path(path).resolve().relative_to(Path(root).resolve())
    except ValueError:
        return False
    return True


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s or "").strip()


def _authenticate_session(txt: str, root: Path | None = None, model_expected: str = SOL_MODEL) -> tuple[bool, str]:
    """The transcript is the record of a real Sol session: its session id exists in the Codex session store, the stored session
    ran gpt-6.1-sol in a read-only sandbox and completed, and the stored final message is the transcript's final message."""
    m = re.search(r"^session id:\s*([0-9a-f-]{36})\s*$", txt[:4000], re.M)
    if not m:
        return False, "the transcript header has no session id"
    sid = m.group(1)
    base = _sessions_dir()
    if _inside(base, root):
        return False, f"the Codex session store ({base}) is inside the audited repo: a store the builder can write proves nothing"
    hits = sorted(base.glob(f"*/*/*/rollout-*-{sid}.jsonl")) if base.is_dir() else []
    if len(hits) != 1:
        return False, f"session {sid[:8]} is not in the Codex session store ({base}): the review cannot be authenticated"
    if _inside(hits[0], root):
        return False, f"session {sid[:8]} resolves to a file inside the audited repo (a link out of the store): refused"
    model = sandbox = last = None
    turn_id = None
    done = False
    meta_id = None
    try:
        with hits[0].open(encoding="utf-8") as fh:
            for ln in fh:
                try:
                    r = json.loads(ln)
                except ValueError:
                    continue
                pl = r.get("payload") or {}
                if r.get("type") == "session_meta":
                    meta_id = pl.get("id")
                elif r.get("type") == "turn_context":
                    model = pl.get("model")
                    sandbox = (pl.get("sandbox_policy") or {}).get("type")
                    turn_id = pl.get("turn_id")
                    done, last = False, None     # a resumed turn cannot supply context for an earlier verdict
                elif r.get("type") == "event_msg" and pl.get("type") == "task_complete":
                    if pl.get("turn_id") is not None and pl["turn_id"] != turn_id:
                        return False, "the stored completion does not belong to its review turn"
                    done = True
                    last = pl.get("last_agent_message")
                elif r.get("type") == "event_msg" and pl.get("type") in ("task_started", "turn_aborted"):
                    model = sandbox = turn_id = last = None
                    done = False
    except OSError as exc:
        return False, f"the stored session cannot be read: {exc}"
    if meta_id != sid:
        return False, "the stored session id does not match the transcript"
    if model != model_expected or sandbox != "read-only":
        return False, f"the stored session ran {model!r} in {sandbox!r}, not {model_expected} read-only"
    if not done or not isinstance(last, str) or not last.strip():
        return False, "the stored session never completed with a final message"
    fin = _final(txt)[len("\ncodex\n"):]
    body, sep, tail = fin.partition("\ntokens used\n")
    body = re.sub(r"(?:\nhook: [^\n]*)+\s*$", "", body)                           # hook status lines `codex exec` prints after the message
    tail_msg = _norm(re.sub(r"^\s*[\d,]+\s*", "", tail)) if sep else ""      # `codex exec` repeats the message after the token count
    if _norm(body) != _norm(last) or tail_msg not in ("", _norm(last)):
        return False, "the transcript's final message is not exactly the final message of the stored session"
    return True, "session authenticated"

def _check_transcript(root: Path, rec: dict, need_token: str | None, field: str = "transcript") -> tuple[bool, str]:
    tp = _transcript_path(root, rec, field)
    if tp is None or not tp.is_file():
        return False, "no Sol transcript on file inside the repo"
    if sha256_file(tp) != rec.get(f"{field}_sha256"):
        return False, "the Sol transcript changed after the record was made"
    ex = tp.with_suffix(".exit")
    try:
        code = ex.read_text(encoding="utf-8").strip()
    except OSError:
        code = None
    if code != "0":
        return False, f"the Sol review did not finish with exit 0 (exit file: {code if code is not None else 'missing'})"
    txt = tp.read_text(encoding="utf-8", errors="replace")
    head = txt[:4000]
    if f"model: {SOL_MODEL}" not in head:
        return False, f"the transcript header is not a {SOL_MODEL} session"
    if "sandbox: read-only" not in head:
        return False, "the transcript is not from a read-only review session"
    ok, why = _authenticate_session(txt, root)
    if not ok:
        return False, why
    if need_token is not None:
        fin = _final(txt)
        if not fin or need_token not in fin:
            return False, "Sol's final message does not name these exact bytes"
        if _FINDING_LINE.search(fin):
            return False, "Sol's final message lists BLOCK or WARN findings: the record cannot be clean"
        last = [ln.strip() for ln in txt.splitlines() if ln.strip()][-1:] or [""]
        if last[0] != "VERDICT: CLEAN":
            return False, f"the transcript does not end with `VERDICT: CLEAN` (last line {last[0][:40]!r})"
    return True, "transcript ok"


def _names_file(root: Path, rec: dict, rels: list[str]) -> bool:
    """Sol's own output (below the prompt echo) names at least one of these files: the review covered it."""
    tp = _transcript_path(root, rec)
    txt = tp.read_text(encoding="utf-8", errors="replace") if tp and tp.is_file() else ""
    i = txt.find("\ncodex\n")
    out = txt[i:] if i >= 0 else ""
    return any(re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", out) for n in _names(rels))


def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
    """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
    root = Path(root)
    f = root / rel_file
    if not f.is_file():
        return Verdict(False, f"{rel_file} does not exist")
    rec = _load(root / REVIEWS / f"{rid}.json")
    if rec is None:
        return Verdict(False, f"no Sol review record for {rid}")
    sha = sha256_file(f)
    if rec.get("sha256") != sha:
        return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
    if rec.get("path") != rel_file:
        return Verdict(False, "the record names a different file", rec)
    verdict = rec.get("verdict")
    if verdict == "clean":
        ok, why = _check_transcript(root, rec, token(rel_file, sha))
    elif verdict == "fixed-after-escalation":
        ok, why = _check_transcript(root, rec, None)
        if ok:
            ok, why = _check_transcript(root, rec, token(rel_file, sha), "confirm_transcript")
            why = f"confirmation review of the final bytes: {why}" if not ok else why
        if ok and not _names_file(root, rec, [rel_file]):
            ok, why = False, f"the Sol transcript never names {rel_file}: it did not review this file"
        if ok:
            ids = rec.get("closed_findings") or []
            if not ids:
                ok, why = False, "fixed-after-escalation record lists no findings"
            else:
                ok, why = _closed(root, ids, [rel_file])
    else:
        ok, why = False, f"unknown verdict {verdict!r}"
    return Verdict(ok, why, rec)


def check_core(root: Path) -> Verdict:
    root = Path(root)
    rec = _load(root / REVIEWS / "_core.json")
    if rec is None:
        return Verdict(False, "no Sol review record for the verifier core")
    now, files = core_sha(root)
    if rec.get("core_sha256") != now:
        changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
        return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
    verdict = rec.get("verdict")
    toks = [token(k, v) for k, v in files.items()]

    def names_all(field: str) -> tuple[bool, str]:
        ok, why = _check_transcript(root, rec, toks[0] if toks else "", field)
        if ok:
            tp = _transcript_path(root, rec, field)
            text = _final(tp.read_text(encoding="utf-8", errors="replace"))     # Sol's final message only
            missing = [t for t in toks if t not in text]
            if missing:
                ok, why = False, f"Sol's final message does not name these exact bytes: {missing[:3]}"
        return ok, why

    if verdict == "clean":
        ok, why = names_all("transcript")
    elif verdict == "fixed-after-escalation":
        members = list(files)
        ok, why = _check_transcript(root, rec, None)
        if ok:
            ok, why = names_all("confirm_transcript")
            why = f"confirmation review of the final bytes: {why}" if not ok else why
        if ok and not _names_file(root, rec, members):
            ok, why = False, "the Sol transcript names no verifier core file"
        if ok:
            ids = rec.get("closed_findings") or []
            ok, why = (_closed(root, ids, members) if ids else (False, "fixed-after-escalation record lists no findings"))
    else:
        ok, why = False, f"unknown verdict {verdict!r}"
    return Verdict(ok, why, rec)


def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
                 closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "",
                 confirm_transcript_rel: str | None = None) -> Path:
    from _lib.atomic import atomic_write_json
    root = Path(root)
    sha = sha256_file(root / rel_file)
    tp = root / transcript_rel
    rec = {"id": rid, "path": rel_file, "sha256": sha, "review_token": token(rel_file, sha), "reviewer": SOL_MODEL,
           "effort": "xhigh", "transcript": transcript_rel, "transcript_sha256": sha256_file(tp),
           "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
    if confirm_transcript_rel:
        rec["confirm_transcript"] = confirm_transcript_rel
        rec["confirm_transcript_sha256"] = sha256_file(root / confirm_transcript_rel)
    return atomic_write_json(root / REVIEWS / f"{rid}.json", rec)


def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
                      reviewed_at: str | None = None, note: str = "", confirm_transcript_rel: str | None = None) -> Path:
    from _lib.atomic import atomic_write_json
    root = Path(root)
    digest, files = core_sha(root)
    tp = root / transcript_rel
    rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
           "transcript": transcript_rel, "transcript_sha256": sha256_file(tp), "verdict": verdict,
           "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
    if confirm_transcript_rel:
        rec["confirm_transcript"] = confirm_transcript_rel
        rec["confirm_transcript_sha256"] = sha256_file(root / confirm_transcript_rel)
    return atomic_write_json(root / REVIEWS / "_core.json", rec)
