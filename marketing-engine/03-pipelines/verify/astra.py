"""Astra, the independent scorer (rubric I4).

GPT Astra reads a separate, retained evidence snapshot and scores the rubric itself. It never sees the code verifier's answer:
  * `run` first deletes score.json, scorecard.md and the checks folder, so the files are not there to read;
  * the prompt names the rubric rows and the evidence places, and tells Astra to score every row all or nothing;
  * `independence` reads each transcript afterwards and fails on any command that touched a verifier output;
  * the scorecard carries the digest of the outputs it read (`o_digest`), the rubric SHA-256 and a digest of the other
    evidence it was pointed at (`evidence_digest`), so a scorecard made for other bytes is stale and fails I4;
  * each section writes a receipt (launch digests, exit code) next to its transcript; `assemble` refuses a section whose
    receipt is missing, names other bytes or a non-zero exit, and `read` rebuilds the rows from the hashed transcripts.
The model call is `codex exec -m gpt-6.2-astra` (rubric I4: GPT-6.2 Astra) on the subscription login: no billed API.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

from _lib import envsafe, secrets_scan
from _lib.atomic import atomic_write_bytes
from _lib.hashing import sha256_file

from . import index as idx, runner, vrubric

MODEL = "gpt-6.2-astra"
OUT = "08-audit/acceptance-01/astra-scorecard.md"
TRANSCRIPTS = "08-audit/verify/astra"
SELF = "I4"       # Astra does not score its own row
SECTIONS = {
    "foundation": ["A1", "A2", "A3", "A4", "HG8"],
    "gates": ["B1", "B2", "B3", "B4", "B5", "HG1", "HG2", "HG3", "HG4", "HG5", "HG9"],
    "intel": ["C1", "C2", "C3", "C4"],
    "video-a": ["D1", "D2", "D3", "D4", "D5"],
    "video-b": ["D6", "D7", "D8", "HG6", "HG7"],
    "product-stills": ["E1", "E2", "E3", "E4", "F1", "F2"],
    "aeo-email-measure": ["G1", "G2", "H1", "H2"],
    "judging-ops": ["I1", "I2", "I3", "J1", "K1"],
}
FORBIDDEN = ("acceptance-01/score.json", "acceptance-01/scorecard.md", "acceptance-01/checks", "A/checks", "A/score.json",
             "A/scorecard.md", "verify/20", "08-audit/verify/")
# a command that names any of these touched (or went looking for) a verifier output
_FORBID_CMD = re.compile(r"08-audit/verify(?![\w-])|(?<![\w-])verify/20\d\d|score\.json|scorecard\.md|acceptance-01/checks(?![\w-])"
                         r"|(?<![\w./-])A/(?:checks|score\.json|scorecard\.md)")
# a line of command output that starts with such a path: a recursive search or listing reached a verifier output
_FORBID_OUT = re.compile(r"^(?:\S*/)?(?:\./)?(?:[\w.-]+/)*(?:score\.json|scorecard\.md)(?::|\s*$)"
                         r"|^(?:\S*/)?(?:\./)?(?:08-audit/)?verify/20\d\d[^\s:]*(?::|\s*$)"
                         r"|^(?:\S*/)?(?:\./)?(?:08-audit/)?acceptance-01/checks/[^\s:]+(?::|\s*$)")
_CMD_END = re.compile(r"\n (?:succeeded|exited -?\d+|failed|declined|timed out)\b[^\n]*\n")
_TURN = re.compile(r"\n(?:codex|thinking|user|exec)\n")
STATUSES = ("pass", "fail", "waiting")
# every place the prompt points Astra at besides O and the rubric (PROMPT lists them); a change anywhere here makes the
# scorecard stale. Only defined generated outputs are left out (GENERATED_*): the verifier's own run folders and the review
# files of this package, which are written after the scorecard they would otherwise invalidate. The disposable SQLite
# index is excluded too: its canonical JSONL inputs (live and rehearsal) are bound instead.
EVIDENCE_TREES = ("data", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates", "08-audit/gate-tests",
                  "08-audit/judge-runs", "08-audit/reviews", "08-audit/acceptance-01/blind", "08-audit/acceptance-01/openmausbot")
GENERATED_DIRS = {"__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"}
GENERATED_SUFFIX = (".pyc", ".lock", ".DS_Store")
GENERATED_PREFIX = ("08-audit/reviews/P13-",)
GENERATED_FILES = {"data/engine.sqlite"}
DECISIONS = "08-audit/acceptance-01/decisions.jsonl"
PROMPT = """You are the independent scorer for the ZS Marketing Engine acceptance run. The current directory is a separate evidence snapshot.
Score ONLY the rubric rows listed below, from the evidence files. Rubric: 01-plan/RUBRIC.md (read it). Spec: 01-plan/SPEC.md.
Paths: O = 07-outputs/acceptance-01 (the example outputs). A = 08-audit/acceptance-01. Other evidence: data/, data/_rehearsal/,
02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
A/blind/, A/openmausbot/, A/decisions.jsonl (signed human records).

Rules.
- Every row is all or nothing: "pass" earns all its points, anything else earns 0. No partial credit.
- Judge from bytes you read yourself using ONLY I4's evidence reading protocol. Do not trust a summary file over the files it summarises. Do not write anything.
- Every tool call must be exec_command with JSON arguments containing "shell": "/bin/sh", "login": false, and "workdir" equal to the absolute current snapshot directory shown in the session header. Do not run pwd, ls, find, shell composition, scripts, expansions, or commands outside that directory. If only the exec wrapper is available, use exactly text((await tools.exec_command(JSON_ARGUMENTS)).output); with the same JSON arguments.
- Start with the literal command /bin/cat -- 01-plan/RUBRIC.md. Read text evidence with /bin/cat -- relative/file (complete UTF-8 files only), or jq '.' relative/file for complete JSON. Offline media metadata: ffprobe -v error -show_format -show_streams -of json relative/file. wc -l relative/file and jq field projections are allowed inspections but do not prove a complete supporting read. No other tools or commands are supported. Use one literal command per call, only snapshot evidence files, and output limits large enough to avoid truncation. Fully read every file you cite, including failing rows. Do not cite directories or globs.
- You must NOT read or run anything that holds the code verifier's own answer: the score file, the scorecard, the per-row check records of the acceptance audit folder, and the folder 08-audit/verify (earlier verifier runs) do not exist for you. Do not search for them. If you meet one, stop using it and say so in the row's reason. Never type those file or folder names in any command, not even in a filter that skips them: a command that names one is counted as touching it. Skip them by looking only at the paths this prompt lists.
- "waiting" = everything a machine can check holds and the row needs a named person's signed record that is not there (HUMAN rows). It earns 0.
- Where the rubric needs a blind panel verdict, read the verdict files under A/blind/ and the calibration record; a panel that has not run or a score under the bar is "fail".
- Rows that depend on a live fact you cannot check offline are judged on the rehearsal evidence the rubric names. Say what you checked.
- For each row cite at least two evidence paths (relative to the repo root) and give a reason of one or two plain sentences that names the specific number, file or missing item that decided it. A reason like "looks fine" is not accepted.

Rows to score (id, points, the rubric text):
{rows}

Finish with ONE final message that contains only a JSON object, no prose before or after, shaped exactly:
{{"rows":[{{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}}, ...]}}
Include every row listed, once.
"""


def utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _rows_text(rows: list[vrubric.Row], ids: list[str]) -> str:
    by = vrubric.by_id(rows)
    return "\n".join(f"- {i} ({by[i].weight or 'hard gate, 0 points, pass or fail'} pts): {by[i].text}\n  proof: {by[i].proof}; judge: {by[i].judge}"
                     for i in ids if i in by)


def parse_answer(text: str) -> dict | None:
    """The last JSON object in a Codex transcript that has a `rows` list (decoded as JSON, so braces inside strings are fine)."""
    best = None
    dec = json.JSONDecoder()
    for m in re.finditer(r'\{\s*"rows"\s*:', text):
        try:
            d, _ = dec.raw_decode(text, m.start())
        except ValueError:
            continue
        if isinstance(d, dict) and isinstance(d.get("rows"), list):
            best = d
    return best


def final_answer(transcript: str) -> str:
    """Everything after the last `codex` marker: the model's last message."""
    i = transcript.rfind("\ncodex\n")
    return transcript[i:] if i != -1 else transcript


def independence(transcript_text: str) -> list[str]:
    """Commands in the transcript that touched a verifier output. Empty = independent.

    The whole command of each `exec` block counts (every line, not only the first), and so does its output: a recursive
    search or listing that printed a path to a verifier output touched it even when the command did not name it."""
    bad = []
    blocks = re.split(r"\n(?=exec\n)", transcript_text)
    for b in blocks[1:]:
        body = b[len("exec\n"):] if b.startswith("exec\n") else b
        m = _CMD_END.search("\n" + body)
        cmd = body[:m.start()] if m else body
        out = body[m.end() - 1:] if m else ""
        t = _TURN.search(out)
        out = out[:t.start()] if t else out
        one = " ".join(cmd.split())
        if _FORBID_CMD.search(cmd) or any(f in cmd for f in FORBIDDEN):
            bad.append(one[:200])
        elif any(_FORBID_OUT.search(ln) for ln in out.splitlines()):
            hit = next(ln for ln in out.splitlines() if _FORBID_OUT.search(ln))
            bad.append(f"{one[:140]} -> printed {hit.strip()[:60]}")
    return bad


def _evidence_files(root: Path) -> list[Path]:
    root = Path(root)
    out = []
    for tree in EVIDENCE_TREES:
        base = root / tree
        if not base.is_dir():
            continue
        for q in sorted(base.rglob("*")):
            if not q.is_file() or q.is_symlink() or q.name.endswith(GENERATED_SUFFIX):
                continue
            rel = q.relative_to(root).as_posix()
            if rel in GENERATED_FILES or GENERATED_DIRS & set(q.relative_to(root).parts) or rel.startswith(GENERATED_PREFIX):
                continue
            out.append(q)
    return out


RUNLOG = "data/runs.jsonl"


def runs_line_count(root: Path) -> int:
    q = Path(root) / RUNLOG
    return len(q.read_bytes().splitlines()) if q.is_file() else 0


def evidence_digest(root: Path, runs_lines: int | None = None) -> str:
    """SHA-256 over all the evidence Astra is pointed at besides O and the rubric: every file under EVIDENCE_TREES (path and
    bytes, minus the defined generated outputs) and the signed `recorded` rows of decisions.jsonl (the outstanding rows are
    rewritten on every run). An absent tree is hashed as absent, so a tree that appears later changes the digest."""
    import hashlib
    root = Path(root)
    h = hashlib.sha256()
    for tree in EVIDENCE_TREES:
        h.update(b"tree:" + tree.encode() + (b":1\n" if (root / tree).is_dir() else b":0\n"))
    for q in _evidence_files(root):
        if q.relative_to(root).as_posix() == RUNLOG:
            continue                       # an append-only log that scheduled jobs extend; bound below by its first N lines
        h.update(q.relative_to(root).as_posix().encode() + b"\0" + sha256_file(q).encode() + b"\n")
    # data/runs.jsonl is append-only and the scheduled jobs (ops inbox, every 30 minutes) add lines while Astra reads. The digest binds
    # its first N lines (N = the count at launch, kept in the receipts and the scorecard): a later run may add lines, but an edited,
    # removed or reordered line, or a log shorter than N, changes the digest.
    rp = root / RUNLOG
    lines = rp.read_bytes().splitlines(keepends=True) if rp.is_file() else []
    n = len(lines) if runs_lines is None else int(runs_lines)
    if n > len(lines):
        h.update(b"runs:short\n")
    else:
        h.update(f"runs:{n}:".encode() + hashlib.sha256(b"".join(lines[:n])).hexdigest().encode() + b"\n")
    dp = root / DECISIONS
    if dp.is_file():
        for ln in dp.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                r = json.loads(ln)
            except ValueError:
                h.update(b"unparsed:" + ln.encode() + b"\n")
                continue
            if isinstance(r, dict) and r.get("kind") == "recorded":
                h.update(json.dumps(r, sort_keys=True).encode() + b"\n")
    return h.hexdigest()


def _receipt_path(root: Path, name: str) -> Path:
    return Path(root) / TRANSCRIPTS / f"{name}.receipt.json"


def _write_receipt(root: Path, name: str, rec: dict) -> None:
    atomic_write_bytes(_receipt_path(root, name), json.dumps(rec, sort_keys=True, indent=1).encode("utf-8"))


def _read_receipt(root: Path, name: str) -> dict:
    try:
        d = json.loads(_receipt_path(root, name).read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def _evidence_ok(root: Path, ev: list[str]) -> list[str]:
    """The cited evidence paths that exist on disk (`O/` and `A/` shorthands and a `:line` suffix allowed)."""
    root = Path(root)
    ok = []
    for e in ev:
        q = re.sub(r"(:\d+(?:-\d+)?|#.*)$", "", e.strip().strip("`"))
        if q.startswith("O/"):
            q = "07-outputs/acceptance-01/" + q[2:]
        elif q.startswith("A/"):
            q = "08-audit/acceptance-01/" + q[2:]
        if not q or q.startswith("/") or ".." in Path(q).parts:
            continue
        if any(c in q for c in "*?["):
            if next(iter(root.glob(q)), None) is not None:
                ok.append(e)
        elif (root / q).exists():
            ok.append(e)
    return ok


def _rows_of(root: Path, name: str, ids: list[str], ans: dict, got: dict, problems: list[str]) -> None:
    """Validated rows of one section's answer into `got`. A row without a known status, two existing evidence paths and
    a reason is recorded as `invalid` (it earns 0) and named in `problems`."""
    for r in ans.get("rows") or []:
        if not isinstance(r, dict) or r.get("id") not in ids or r.get("id") in got:
            continue
        status = str(r.get("status", "")).strip().lower()
        ev_raw = r.get("evidence")
        ev = [str(e) for e in ev_raw][:8] if isinstance(ev_raw, list) else []
        reason = str(r.get("reason") or "").strip()
        why = []
        if status not in STATUSES:
            why.append(f"status {status!r}")
        if len(_evidence_ok(root, ev)) < 2:
            why.append(f"fewer than two evidence paths that exist ({ev[:3]})")
        if len(reason) < 12:
            why.append("no reason")
        if why:
            problems.append(f"{name}: row {r['id']} invalid: {'; '.join(why)}")
            status = "invalid"
        got[r["id"]] = {"status": status, "evidence": ev, "reason": reason[:700], "section": name}


def scrub_transcript(path: Path) -> int:
    """Replace secret-like text and number runs that pass the card check (a row-count table can match by chance) in a finished
    transcript with a marker, so the repo's secret scan stays clean. Returns the number of changed bytes."""
    try:
        raw = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return 0
    text = secrets_scan.redact(raw)          # the repo's own redaction: key shapes, assigned values (quoted or not), bearer tokens, cards
    for _ in range(3):                        # a second pass catches a value that only became visible once another was removed
        if not secrets_scan.scan_text(text):
            break
        text = secrets_scan.redact(text)
    if text != raw:
        path.write_text(text, encoding="utf-8")
    return abs(len(text) - len(raw))


def snapshot_source(root: Path, rel: str) -> Path:
    """Resolve only the registered asset directory; evidence files and all other parents must be link-free."""
    from _lib.assets import index_path
    src = Path(root) / rel
    if src == index_path(Path(root)):
        src = src.parent.resolve() / src.name
    if src.resolve() != src or not src.is_file():
        raise ValueError(f"snapshot evidence is linked or missing: {rel}")
    return src


def authenticate_snapshot(root: Path, cwd: Path) -> tuple[Path, dict]:
    """I4's snapshot policy, shared with its launcher, including the registered asset source."""
    root, base = Path(root).resolve(), Path(cwd).resolve()
    if base.is_relative_to(root) or root.is_relative_to(base):
        raise ValueError("session needs a separate allowlisted evidence snapshot")
    mp = base / "evidence-snapshot.json"
    if not mp.is_file() or mp.is_symlink():
        raise ValueError("no evidence snapshot manifest")
    manifest = json.loads(mp.read_text(encoding="utf-8"))
    files = manifest.get("files")
    if manifest.get("schema") != "astra-evidence-v1" or not isinstance(files, dict) or "01-plan/RUBRIC.md" not in files:
        raise ValueError("invalid evidence snapshot manifest")
    actual = set()
    for p in base.rglob("*"):
        if p.is_symlink() or (p.is_file() and p.stat().st_nlink != 1):
            raise ValueError("evidence snapshot contains a link")
        if p.is_file() and p != mp:
            actual.add(p.relative_to(base).as_posix())
    if actual != set(files):
        raise ValueError("evidence snapshot has missing or unlisted files")
    for rel, sha in files.items():
        canonical = re.sub(r"(:\d+(?:-\d+)?|#.*)$", "", str(rel).strip().strip("`"))
        if not rel or canonical != rel or Path(rel).is_absolute() or ".." in Path(rel).parts or Path(rel).as_posix() != rel:
            raise ValueError("noncanonical snapshot path")
        allowed = rel in ("01-plan/RUBRIC.md", "01-plan/SPEC.md", "README.md", ".gitignore", "assets/INDEX.json", DECISIONS)
        allowed |= any(rel.startswith(tree + "/") for tree in (*EVIDENCE_TREES, "07-outputs/acceptance-01"))
        denied = bool(set(Path(rel).parts) & (GENERATED_DIRS | {"score.json", "scorecard.md", "astra-scorecard.md"}))
        denied |= rel in GENERATED_FILES or rel in ("07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json")
        if not allowed or denied or rel.startswith(GENERATED_PREFIX) or rel.endswith(GENERATED_SUFFIX):
            raise ValueError("snapshot contains evidence outside the allowlist")
        src, copy = snapshot_source(root, rel), base / rel
        if sha256_file(copy) != sha:
            raise ValueError("snapshot evidence changed")
        if rel == RUNLOG:
            raw = copy.read_bytes()
            equal = raw == b"".join(src.read_bytes().splitlines(keepends=True)[:len(raw.splitlines())])
        else:
            equal = sha256_file(src) == sha
        if not equal:
            raise ValueError("snapshot evidence differs from the repository bytes")
    return base, files


def evidence_snapshot(root: Path) -> Path:
    """Copy only I4-allowlisted evidence, without links or verifier answers, and retain it for session authentication."""
    root = Path(root).resolve()
    base = Path(tempfile.mkdtemp(prefix="astra-evidence-")).resolve()
    try:
        if base.is_relative_to(root) or root.is_relative_to(base):
            raise ValueError("Astra evidence snapshot must be separate from the repository")
        sources = set(_evidence_files(root))
        sources.update(idx.o_files(root / "07-outputs" / "acceptance-01"))
        sources.update(root / rel for rel in ("01-plan/RUBRIC.md", "01-plan/SPEC.md", "README.md", ".gitignore",
                                               "assets/INDEX.json", DECISIONS) if (root / rel).is_file())
        files = {}
        for src in sorted(sources):
            rel = src.relative_to(root).as_posix()
            if (set(Path(rel).parts) & (GENERATED_DIRS | {"score.json", "scorecard.md", "astra-scorecard.md"})
                    or rel in ("07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json")
                    or rel.startswith(GENERATED_PREFIX) or rel.endswith(GENERATED_SUFFIX)):
                continue
            src = snapshot_source(root, rel)
            dest = base / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dest)
            files[rel] = sha256_file(dest)
        if "01-plan/RUBRIC.md" not in files:
            raise ValueError("snapshot needs the rubric")
        atomic_write_bytes(base / "evidence-snapshot.json", json.dumps({"schema": "astra-evidence-v1", "files": files},
                                                                     sort_keys=True, indent=1).encode("utf-8"))
        return base
    except BaseException:
        shutil.rmtree(base)
        raise


def run_section(root: Path, name: str, ids: list[str], rows: list[vrubric.Row], timeout: int = 3000,
                receipt: dict | None = None) -> subprocess.Popen:
    root = Path(root)
    d = root / TRANSCRIPTS
    d.mkdir(parents=True, exist_ok=True)
    snapshot = Path(receipt["snapshot"]) if receipt and receipt.get("snapshot") else evidence_snapshot(root)
    prompt = PROMPT.format(rows=_rows_text(rows, ids))
    _write_receipt(root, name, dict(receipt or {}, section=name, model=MODEL, snapshot=str(snapshot), started_at=utc(), exit=None))
    env = envsafe.tool_env()
    with open(d / f"{name}.md", "wb") as out:
        return subprocess.Popen(["codex", "exec", "--skip-git-repo-check", "--ignore-user-config",
                                 "-m", MODEL, "-c", "model_reasoning_effort=xhigh", "-c", "service_tier=priority",
                                 "-c", "project_doc_max_bytes=0", "-c", 'developer_instructions=""',
                                 "-s", "read-only", "-C", str(snapshot), prompt],
                                stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, cwd=str(snapshot), env=env)


def run(root: Path, *, parallel: int = 4, only: list[str] | None = None, say: Callable[[str], None] = print) -> int:
    root = Path(root)
    with runner._take_run_lock(root):
        rows = vrubric.load(root)
        digest = idx.digest_of_outputs(root)
        n_runs = runs_line_count(root)
        launch = {"o_digest": digest, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"), "runs_lines": n_runs,
                  "evidence_digest": evidence_digest(root, n_runs), "snapshot": str(evidence_snapshot(root))}
        gone = runner.clear_outputs(root)
        say(f"cleared {len(gone)} verifier outputs so Astra cannot read them")
        names = [n for n in SECTIONS if not only or n in only]
        running: dict[str, subprocess.Popen] = {}
        queue = list(names)
        results: dict[str, int] = {}
        t0 = time.time()
        try:
            while queue or running:
                while queue and len(running) < parallel:
                    n = queue.pop(0)
                    say(f"astra {n}: start ({', '.join(SECTIONS[n])})")
                    running[n] = run_section(root, n, SECTIONS[n], rows, receipt=launch)
                for n, p in list(running.items()):
                    if p.poll() is not None:
                        results[n] = p.returncode
                        running.pop(n)
                        scrub_transcript(root / TRANSCRIPTS / f"{n}.md")
                        _write_receipt(root, n, dict(_read_receipt(root, n), exit=p.returncode, finished_at=utc()))
                        say(f"astra {n}: exit {p.returncode} after {time.time() - t0:.0f}s")
                time.sleep(3)
            return assemble(root, rows, digest, results)
        finally:
            for p in running.values():
                if p.poll() is None:
                    p.terminate()
                try:
                    p.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    p.kill()
                    p.wait()


def _cell(t: str) -> str:
    return " ".join(str(t).replace("|", "/").replace("`", "'").split())


def assemble(root: Path, rows: list[vrubric.Row], digest: str, exits: dict[str, int] | None = None) -> int:
    root = Path(root)
    by = vrubric.by_id(rows)
    got: dict[str, dict] = {}
    tx: dict[str, dict] = {}
    problems: list[str] = []
    rubric_sha = sha256_file(root / "01-plan" / "RUBRIC.md")
    launched = {_read_receipt(root, n).get("runs_lines") for n in SECTIONS}
    if len(launched) > 1:
        problems.append(f"the sections were launched on different run logs (lines {sorted(str(x) for x in launched)})")
    n_runs = next(iter(launched)) if len(launched) == 1 else None
    n_runs = n_runs if isinstance(n_runs, int) and not isinstance(n_runs, bool) else None
    ev_digest = evidence_digest(root, n_runs)
    for name, ids in SECTIONS.items():
        p = root / TRANSCRIPTS / f"{name}.md"
        if not p.is_file():
            problems.append(f"{name}: no transcript")
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        bad = independence(text)
        rc = _read_receipt(root, name)
        ex = (exits or {}).get(name, rc.get("exit"))
        tx[name] = {"path": f"{TRANSCRIPTS}/{name}.md", "sha256": sha256_file(p), "model_ok": f"model: {MODEL}" in text[:4000],
                    "read_only": "sandbox: read-only" in text[:4000], "touched_verifier_output": bad, "exit": ex,
                    "receipt": rc}
        if not tx[name]["model_ok"]:
            problems.append(f"{name}: the transcript header is not a {MODEL} session")
        if not tx[name]["read_only"]:
            problems.append(f"{name}: the transcript is not a read-only session")
        if bad:
            problems.append(f"{name}: touched a verifier output: {bad[:2]}")
        if ex != 0:
            problems.append(f"{name}: exit {ex} (a section needs a recorded exit 0)")
        if rc.get("o_digest") != digest or rc.get("rubric_sha256") != rubric_sha or rc.get("evidence_digest") != ev_digest:
            problems.append(f"{name}: the transcript was made for other bytes (its receipt names other outputs, rubric or evidence)")
        ans = parse_answer(final_answer(text))
        if not ans:
            problems.append(f"{name}: no JSON answer")
            continue
        _rows_of(root, name, ids, ans, got, problems)
    missing = [i for ids in SECTIONS.values() for i in ids if i not in got]
    earned = 0
    lines = ["| ID | Pts | Astra | Reason | Evidence read |", "|---|---|---|---|---|"]
    for r in rows:
        if r.id == SELF:
            lines.append(f"| {r.id} | {r.weight} | self | Astra does not score its own row; the code check compares the other {100 - r.weight} points. | |")
            continue
        g = got.get(r.id)
        if not g:
            lines.append(f"| {r.id} | {r.weight or 'gate'} | missing | no answer from Astra | |")
            continue
        pts = r.weight if g["status"] == "pass" and r.kind == "row" else 0
        earned += pts
        lines.append(f"| {r.id} | {r.weight or 'gate'} | {g['status']} ({pts}) | {_cell(g['reason'])} | "
                     f"{', '.join('`' + _cell(e) + '`' for e in g['evidence'][:4])} |")
    data = {"schema": "astra-v1", "model": MODEL, "made_at": utc(), "o_digest": digest,
            "rubric_sha256": rubric_sha, "evidence_digest": ev_digest, "runs_lines": n_runs, "rows": got, "transcripts": tx, "missing": missing,
            "problems": problems, "earned_excluding_I4": earned}
    md = [f"# Astra scorecard", "",
          f"Model `{MODEL}`, read-only, xhigh effort, made {data['made_at']} UTC. Outputs digest `{digest}`. Rubric SHA-256 `{data['rubric_sha256'][:16]}`.", "",
          f"Astra read the evidence files itself. The code verifier's score file, scorecard and per-row records were deleted before the run, "
          f"and the transcripts were scanned for any command that touched them: "
          f"{'none did' if not any(t['touched_verifier_output'] for t in tx.values()) else 'SOME DID, see the data block'}.", "",
          f"**Astra total, excluding I4 (the row Astra does not score): {earned} of {100 - by[SELF].weight}.**", ""] + lines + \
         ["", "## Data", "", "```json", json.dumps(data, indent=1, sort_keys=True), "```", ""]
    atomic_write_bytes(root / OUT, "\n".join(md).encode("utf-8"))
    return 0 if not missing and not problems else 1


def read(root: Path) -> dict | None:
    """The scorecard's data block (the last ```json fence with schema astra-v1), checked against the bytes: the rows are
    rebuilt from the hashed transcripts, and any difference, a stale evidence digest or a changed transcript is added to
    `problems` (which I4 requires empty). The rebuilt rows replace the block's own."""
    root = Path(root)
    p = root / OUT
    if not p.is_file():
        return None
    data = None
    for m in re.finditer(r"```json\n(.*?)\n```", p.read_text(encoding="utf-8"), re.S):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            continue
        if isinstance(d, dict) and d.get("schema") == "astra-v1":
            data = d
    if data is None:
        return None
    problems = list(data.get("problems") or [])
    if data.get("evidence_digest") != evidence_digest(root, data.get("runs_lines")):
        problems.append("stale: the evidence (rehearsal data, blind panels, judge runs, gate tests, signed records) changed since the scorecard")
    rebuilt: dict[str, dict] = {}
    sink: list[str] = []
    for name, ids in SECTIONS.items():
        t = (data.get("transcripts") or {}).get(name) or {}
        tp = root / TRANSCRIPTS / f"{name}.md"
        if t.get("path") != f"{TRANSCRIPTS}/{name}.md" or not tp.is_file() or sha256_file(tp) != t.get("sha256"):
            problems.append(f"{name}: transcript missing or changed since the scorecard")
            continue
        ans = parse_answer(final_answer(tp.read_text(encoding="utf-8", errors="replace")))
        if ans:
            _rows_of(root, name, ids, ans, rebuilt, sink)
    stated = {k: (v or {}).get("status") for k, v in (data.get("rows") or {}).items()}
    if stated != {k: v["status"] for k, v in rebuilt.items()}:
        diff = sorted(k for k in set(stated) | set(rebuilt) if stated.get(k) != (rebuilt.get(k) or {}).get("status"))
        problems.append(f"the data block's rows differ from the transcripts: {diff[:8]}")
    data["rows"] = rebuilt
    data["problems"] = problems
    return data


def compare(results: dict[str, dict], data: dict, rows: list) -> dict:
    """Code score against Astra's, row by row. `results` is id -> check record; `data` is `read()`. Excludes the self row.

    A violation is a row Astra did not pass whose code record scored points or passed. A difference is a row where the two
    earned different points (a gate: where one says pass and the other not). Each difference gets a reason from the code
    record (its failing parts, the person it waits on or the CODE-gate verdict) beside Astra's own reason."""
    got = (data or {}).get("rows", {})
    out = {"code": 0, "astra": 0, "violations": [], "differences": [], "unexplained": [], "rows": 0}
    for r in rows:
        if r.id == SELF:
            continue
        rec = results.get(r.id) or {}
        a = got.get(r.id) or {}
        a_pass = a.get("status") == "pass"
        a_pts = r.weight if a_pass and r.kind == "row" else 0
        c_pass = bool(rec.get("passed"))
        c_pts = int(rec.get("points") or 0)
        out["rows"] += 1
        out["code"] += c_pts
        out["astra"] += a_pts
        if c_pass and not a_pass:
            out["violations"].append(f"{r.id}: code passed, Astra said {a.get('status') or 'nothing'}")
        if c_pass != a_pass or c_pts != a_pts:
            if rec.get("waiting_on_person"):
                why = f"code: waiting on a person ({rec.get('waiting_for') or rec.get('blocker')})"
            elif rec.get("would_pass_without_code_gate") and not rec.get("code_gate", {}).get("ok", True):
                why = f"code: every part passes but the CODE gate scored 0 ({str((rec.get('code_gate') or {}).get('reason'))[:120]})"
            elif rec.get("blocker"):
                why = f"code: {str(rec.get('blocker'))[:200]}"
            elif not rec:
                why = ""
            else:
                why = "code: no blocker recorded"
            ar = str(a.get("reason") or "").strip()
            d = {"id": r.id, "code_points": c_pts, "astra_points": a_pts, "code_passed": c_pass, "astra_status": a.get("status"), "why_code": why, "why_astra": ar[:300]}
            out["differences"].append(d)
            if not why or not ar or why.endswith("no blocker recorded"):
                out["unexplained"].append(r.id)
    return out
