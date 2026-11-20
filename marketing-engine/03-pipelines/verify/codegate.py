"""Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.

A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
runner accepts a record only when
  * the file's current bytes hash to the recorded SHA-256,
  * the transcript exists and hashes to the recorded transcript SHA-256,
  * the transcript lies inside the repo, its `.exit` file next to it reads 0, and its header says `model: gpt-6.1-sol` and
    read-only sandbox, and
  * either the record is `clean`: Sol's final message holds the token of the current bytes,
    lists no BLOCK or WARN, and the transcript ends with `VERDICT: CLEAN`; or the record is
    `fixed-after-escalation`: Sol's output names this file, every finding the record lists names this file and is closed
    in 08-audit/findings.jsonl, and no BLOCK finding that names this file is still open.
A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.

Two checks keep a builder from writing the evidence it is judged by:
  * the transcript's `session id:` must name a real session in the Codex session store (`~/.codex/sessions`, outside every
    audited file; `ZS_CODEX_SESSIONS` overrides it only in the engine test run): the stored session's model is Sol, its sandbox read-only, it
    completed, and its final message is the final message in the transcript. Clean verdicts must also
    have a stored review request naming every covered file and completed source reads of all current
    bytes in that same turn; a token echo proves no read;
  * a `fixed-after-escalation` record needs, besides the escalation transcript that closed the findings, a
    `confirm_transcript` of a Sol session whose final message names the token of the FINAL bytes and ends
    `VERDICT: CLEAN`. A later edit changes the token; the old transcript cannot cover it.
"""
from __future__ import annotations

import json
import os
import pwd
import re
import shlex
from dataclasses import dataclass
from pathlib import Path

from _lib.hashing import sha256_bytes, sha256_file

from . import findings, masked_read

REVIEWS = "08-audit/checks/reviews"
CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
SOL_MODEL = "gpt-6.1-sol"
# Codex 0.170.0 model-catalogue instructions_template hashes, checked independently
# against the installed catalogue and stored CLI sessions. No custom base text is trusted.
_BUILTIN_INSTRUCTIONS = {
    ("0.170.0", SOL_MODEL): "d12e6dbdfd4a4ddb26a1f6048b69a32b8b32f74e4add9791d1dff7f4cac0b032",
    ("0.170.0", "gpt-6.2-astra"): "b311e82e86c45fc267d48e27e0fd14917be2ed01b4a7d1ce36bc16e69df80be9",
}
CLOSED = ("fixed", "false", "no_change_needed")
_REVIEW_REQUEST = """Independently review every source file listed below for correctness and security defects.
Read every file completely using /bin/cat -- PATH or /usr/bin/sed -n 'N,Mp' PATH,
through exec_command with shell=/bin/sh and login=false. Do not edit files or call other agents.
With a functions.exec wrapper use exactly text(await tools.exec_command(JSON_OBJECT));
with quoted JSON property names, a literal command, and no other statements.
Report every BLOCK or WARN with file:line, a concrete failure scenario and a fix.
Only when none remain, list each file's path@SHA256[:16] token and end with VERDICT: CLEAN.
Files:
"""
MASKED_READER = "03-pipelines/verify/masked_read.py"
_MASKED_REVIEW_REQUEST = _REVIEW_REQUEST.replace(
    "Read every file completely using /bin/cat -- PATH or /usr/bin/sed -n 'N,Mp' PATH,",
    f"Read every file completely using /usr/bin/python3 -I {MASKED_READER} PATH [START END],")
_PACKAGE_CONFIRMATION = "\nPackage confirmation: also print {manifest_token} before VERDICT: CLEAN.\n"


def review_prompt(files: list[str], *, masked: bool = False, manifest_token: str | None = None) -> str:
    """Canonical CODE review request, optionally requesting the package confirmation token."""
    if manifest_token is not None and (not isinstance(manifest_token, str)
                                      or not re.fullmatch(r"manifest@[0-9a-f]{16}", manifest_token)):
        raise ValueError("invalid package manifest token")
    prefix = (_MASKED_REVIEW_REQUEST + "reader-sha256: " + sha256_file(Path(masked_read.__file__)) + "\n"
              if masked else _REVIEW_REQUEST)
    suffix = _PACKAGE_CONFIRMATION.format(manifest_token=manifest_token) if manifest_token is not None else ""
    return prefix + "\n".join(sorted(set(files))) + "\n" + suffix


def _review_files(prompt: str) -> list[str]:
    masked = prompt.startswith(_MASKED_REVIEW_REQUEST)
    prefix = _MASKED_REVIEW_REQUEST if masked else _REVIEW_REQUEST
    files = prompt[len(prefix):].splitlines() if prompt.startswith(prefix) else []
    if masked:
        files = files[1:]             # reader digest is authenticated by the canonical prompt comparison
    manifest_token = None
    if len(files) > 2 and files[-2] == "":
        marker = re.search(r"manifest@[0-9a-f]{16}", files[-1])
        if marker:
            manifest_token, files = marker[0], files[:-2]
    if (not files or prompt != review_prompt(files, masked=masked, manifest_token=manifest_token) or
            any(not re.fullmatch(r"[\w.-]+(?:/[\w.-]+)+", rel) or ".." in Path(rel).parts for rel in files)):
        return []
    return files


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
    """Use the OS account's home, never HOME/CODEX_HOME. Only engine tests may replace the store."""
    override = os.environ.get("ZS_CODEX_SESSIONS") if _under_tests() else None
    if override:
        return Path(override)
    return Path(pwd.getpwuid(os.getuid()).pw_dir) / ".codex" / "sessions"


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


def _review_read(pl: dict, cwd: str | None, root: Path, rels: list[str], *, masked: bool = False) -> tuple[str, dict[str, set[int]]] | None:
    """Recognise literal source reads, never execute commands supplied by a session.

    Use a non-login /bin/sh with cat, sed -n 'N,Mp', or the canonical hash-bound masked reader. Opaque scripts, shell
    composition, expansions and commands that merely print a file name prove no source read.
    """
    if pl.get("type") == "function_call" and pl.get("name") in ("exec_command", "functions.exec_command"):
        raw = pl.get("arguments", "")
    elif pl.get("type") == "custom_tool_call" and pl.get("name") == "exec":
        m = re.fullmatch(r"text\(await tools\.exec_command\((\{.*\})\)\);?", pl.get("input", "").strip(), re.S)
        raw = m.group(1) if m else ""
    else:
        return None
    try:
        args = json.loads(raw)
        if (set(args) - {"cmd", "workdir", "shell", "login", "yield_time_ms", "max_output_tokens", "justification", "prefix_rule", "tty", "sandbox_permissions"}
                or args.get("tty", False) is not False or args.get("sandbox_permissions", "use_default") not in (None, "use_default")
                or args.get("prefix_rule") not in (None, [])
                or args.get("shell") != "/bin/sh" or args.get("login") is not False):
            return None
        base = Path(args.get("workdir") or cwd or "")
        if not base.is_absolute():
            return None
        cmd = args.get("cmd", "")
        literal = r'''(?:[\w./,@:+%=-]+|'[^']*'|"[^"$`\\]*")'''
        if not re.fullmatch(literal + r"(?:[ \t]+" + literal + r")*", cmd):
            return None
        argv = shlex.split(cmd)
        first, last, masking = 1, None, False
        if not masked and argv[0] == "/bin/cat":
            paths = argv[2:] if argv[1:2] == ["--"] else argv[1:]
        elif not masked and argv[0] == "/usr/bin/sed" and len(argv) == 4 and argv[1] == "-n":
            span = re.fullmatch(r"([1-9]\d*)(?:,([1-9]\d*|\$))?p", argv[2])
            if not span:
                return None
            first = int(span[1])
            last = None if span[2] == "$" else int(span[2] or span[1])
            paths = argv[3:]
        elif masked and len(argv) in (4, 6) and argv[:2] == ["/usr/bin/python3", "-I"]:
            reader = (base / argv[2]).resolve()
            if (reader.relative_to(root.resolve()).as_posix() != MASKED_READER
                    or sha256_file(reader) != sha256_file(Path(masked_read.__file__))):
                return None
            if len(argv) == 6:
                if not all(re.fullmatch(r"[1-9]\d*", n) for n in argv[4:]):
                    return None
                first, last = map(int, argv[4:])
                if last < first:
                    return None
            paths, masking = argv[3:4], True
        else:
            return None
        expected, covered = "", {}
        for path in paths:
            rel = (base / path).resolve().relative_to(root.resolve()).as_posix()
            if rel not in rels:
                return None
            source = (root / rel).read_bytes()
            lines = source.decode("utf-8").splitlines(keepends=True)
            stop = len(lines) if last is None else min(last, len(lines))
            expected += masked_read.render(source, first, last) if masking else "".join(lines[first - 1:stop])
            # An empty file still needs a completed read.
            covered[rel] = set(range(first - 1, stop)) if lines else {-1}
        return (expected, covered) if paths else None
    except (OSError, ValueError, TypeError, KeyError, IndexError, AttributeError):
        return None


def _review_output(value) -> str | None:
    """Only a completed, successful, untruncated tool result can prove a read."""
    if isinstance(value, list):
        if (len(value) != 2 or any(not isinstance(v, dict) or v.get("type") != "input_text" or not isinstance(v.get("text"), str) for v in value)
                or not re.fullmatch(r"Script completed\nWall time [\d.]+ seconds\nOutput:\n", value[0]["text"])):
            return None
        value = value[1].get("text")
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except ValueError:
            for marker in ("\nFinal output:\n", "\nOutput:\n"):
                head, sep, body = value.partition(marker)
                if sep and re.search(r"^Process exited with code 0$", head, re.M) and not re.search(r"truncat|running", head, re.I):
                    return body
            return None
    if (isinstance(value, dict) and type(value.get("exit_code")) is int and value["exit_code"] == 0
            and not value.get("truncated") and not value.get("session_id")):
        return value.get("output")
    return None


def _extra_instructions(value) -> bool:
    if isinstance(value, dict):
        return any(((key == "instructions" or key.endswith("_instructions")) and item not in (None, ""))
                   or _extra_instructions(item) for key, item in value.items())
    return isinstance(value, list) and any(_extra_instructions(item) for item in value)


def _authenticate_session(txt: str, root: Path | None = None, model_expected: str = SOL_MODEL, *,
                          covered_files: list[str] | None = None) -> tuple[bool, str]:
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
    cwd = None
    user_messages = 0
    prompt, pending, reads = "", {}, {}
    try:
        with hits[0].open(encoding="utf-8") as fh:
            for ln in fh:
                try:
                    r = json.loads(ln)
                except ValueError:
                    continue
                pl = r.get("payload") or {}
                # Instructions persist across turn resets and completion. Inspect the entire
                # stored history, including sessions authenticated without CODE read coverage.
                if r.get("type") in ("session_meta", "turn_context"):
                    metadata = pl
                    if r.get("type") == "session_meta" and pl.get("base_instructions") not in (None, ""):
                        builtin = pl["base_instructions"]
                        if (not isinstance(builtin, dict) or not isinstance(builtin.get("text"), str)
                                or set(builtin) - {"text"} not in (set(), {"provenance"})
                                or ("provenance" in builtin and builtin["provenance"] != {"type": "model", "model": model_expected})
                                or sha256_bytes(builtin["text"].encode()) != _BUILTIN_INSTRUCTIONS.get((pl.get("cli_version"), model_expected))):
                            return False, "the stored session has unrecognised base instructions"
                        metadata = {k: v for k, v in pl.items() if k != "base_instructions"}
                    if _extra_instructions(metadata):
                        return False, "the stored session has supplemental instruction metadata"
                elif r.get("type") == "compacted":
                    return False, "the stored session has unauthenticated compacted instruction history"
                elif r.get("type") == "response_item" and pl.get("type") == "message":
                    # The harness injects developer and user context (permissions, memory, AGENTS.md) before the model
                    # speaks. Once the model has produced output, any new instruction message is supplemental.
                    if pl.get("role") not in ("user", "assistant", "developer"):
                        return False, "the stored session has an unapproved instruction role"
                    if pl.get("role") == "assistant":
                        user_messages = 1_000_000
                    elif user_messages >= 1_000_000:
                        return False, "the stored session has supplemental instructions after the review began"
                if r.get("type") == "session_meta":
                    meta_id = pl.get("id")
                    cwd = pl.get("cwd")
                elif r.get("type") == "turn_context":
                    model = pl.get("model")
                    sandbox = (pl.get("sandbox_policy") or {}).get("type")
                    turn_id = pl.get("turn_id")
                    done, last = False, None     # a resumed turn cannot supply context for an earlier verdict
                    prompt, pending, reads = "", {}, {}
                    cwd = pl.get("cwd", cwd)
                elif r.get("type") == "response_item" and covered_files and not done:
                    typ = pl.get("type", "")
                    if typ == "message" and pl.get("role") == "user":
                        # Later user instructions cannot borrow reads under an earlier review request.
                        prompt = "\n".join(c.get("text", "") for c in pl.get("content", []) if c.get("type") == "input_text")
                        pending, reads = {}, {}
                    elif typ in ("function_call", "custom_tool_call"):
                        read = _review_read(pl, cwd, Path(root), _review_files(prompt), masked=prompt.startswith(_MASKED_REVIEW_REQUEST))
                        if read and pl.get("call_id"):
                            pending[pl["call_id"]] = read
                    elif typ in ("function_call_output", "custom_tool_call_output"):
                        read = pending.pop(pl.get("call_id"), None)
                        if read and _review_output(pl.get("output")) == read[0]:
                            for rel, lines in read[1].items():
                                reads.setdefault(rel, set()).update(lines)
                elif r.get("type") == "event_msg" and pl.get("type") == "task_complete":
                    if pl.get("turn_id") is not None and pl["turn_id"] != turn_id:
                        return False, "the stored completion does not belong to its review turn"
                    done = True
                    last = pl.get("last_agent_message")
                elif r.get("type") == "event_msg" and pl.get("type") in ("task_started", "turn_aborted"):
                    model = sandbox = turn_id = last = None
                    done = False
                    prompt, pending, reads = "", {}, {}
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
    if covered_files:
        requested = _review_files(prompt)
        if not requested or not set(covered_files) <= set(requested):
            return False, "the stored prompt is not the canonical CODE review request for every covered file"
        for rel in requested:
            try:
                count = len((Path(root) / rel).read_bytes().decode("utf-8").splitlines(keepends=True))
            except (OSError, UnicodeError):
                return False, "a covered source file cannot be read"
            if reads.get(rel) != (set(range(count)) if count else {-1}):
                return False, f"no completed stored source read of {rel} (use canonical cat, sed or masked reader in non-login /bin/sh)"
    return True, "session authenticated"

def _check_transcript(root: Path, rec: dict, need_token: str | None, field: str = "transcript", *,
                      covered_files: list[str] | None = None) -> tuple[bool, str]:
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
    if covered_files is None and need_token is not None:
        rel, sep, digest = need_token.rpartition("@")
        if sep and re.fullmatch(r"[0-9a-f]{16}", digest) and (Path(root) / rel).is_file():
            covered_files = [rel]
    ok, why = _authenticate_session(txt, root, covered_files=covered_files)
    if not ok:
        return False, why
    if need_token is not None:
        fin = _final(txt)
        if not fin or need_token not in fin:
            return False, "Sol's final message does not name these exact bytes"
        if any(m.group(1) in ("BLOCK", "WARN") for m in findings._BULLET.finditer(fin)):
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
        ok, why = _check_transcript(root, rec, token(rel_file, sha), covered_files=[rel_file])
    elif verdict == "fixed-after-escalation":
        ok, why = _check_transcript(root, rec, None)
        if ok:
            ok, why = _check_transcript(root, rec, token(rel_file, sha), "confirm_transcript", covered_files=[rel_file])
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
    recorded_files = rec.get("files")
    if not isinstance(recorded_files, dict) or any(
            not isinstance(path, str) or not isinstance(digest, str) for path, digest in recorded_files.items()):
        return Verdict(False, "malformed core review record: files must map paths to digest strings", rec)
    now, files = core_sha(root)
    if rec.get("core_sha256") != now:
        changed = sorted(k for k, v in files.items() if recorded_files.get(k) != v)
        return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
    verdict = rec.get("verdict")
    toks = [token(k, v) for k, v in files.items()]

    def names_all(field: str) -> tuple[bool, str]:
        ok, why = _check_transcript(root, rec, toks[0] if toks else "", field, covered_files=list(files))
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
