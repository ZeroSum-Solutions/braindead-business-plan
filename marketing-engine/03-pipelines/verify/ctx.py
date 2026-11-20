"""What a check sees: one context per run, shared by every check.

A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
  - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
  - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
    token survives `_lib.envsafe.tool_env`), capture its output and record it in the check's proof. Identical argv run
    once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
  - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
  - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.

Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import threading
import time
from concurrent.futures import Future, ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from _lib import envsafe
from _lib.hashing import sha256_bytes, sha256_file

ACCEPT = "acceptance-01"
MAX_KEEP = 64_000_000         # characters of one command's output kept in memory; a longer output fails the command
_BILLED_HOSTS = ("api.anthropic.com", "api.openai.com")
TAIL = 600                    # characters of output stored in the proof record

_SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
                     r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")


_SECRET_FLAG = re.compile(r"(?i)^--?(?:[a-z0-9]+[-_])*(?:password|passwd|pwd|pass|token|secret|api[-_]?key|apikey|key|auth|authorization|bearer|credential|credentials)$")


def redact(text: str) -> str:
    """Remove secret-like text: the shared scanner's redaction (known key shapes, assigned values quoted or not, bearer
    tokens), then this module's own patterns."""
    try:
        from _lib import secrets_scan
        text = secrets_scan.redact(text)
    except Exception:                  # the shared scanner is a bonus layer; the local patterns below always run
        pass
    return _SECRET.sub("[redacted]", text)


def redact_argv(argv: list[str]) -> list[str]:
    """A command line for the record: each argument redacted, and the value that follows a credential flag
    (`--password x`; a bare short flag such as `-k` is not treated as a credential) replaced even when it has no secret shape of its own."""
    out: list[str] = []
    hide = False
    for a in argv:
        a = str(a)
        if hide:
            out.append("[redacted]")
            hide = False
            continue
        if _SECRET_FLAG.match(a):
            hide = True
            out.append(redact(a))
            continue
        if "=" in a and _SECRET_FLAG.match(a.split("=", 1)[0]):
            out.append(a.split("=", 1)[0] + "=[redacted]")
            continue
        out.append(redact(a))
    return out


@dataclass
class Cmd:
    argv: list[str]
    rc: int
    out: str
    secs: float
    timed_out: bool = False
    stdout: str | None = None     # stdout alone (`out` is stdout then stderr); None when only the combined text exists
    truncated: bool = False

    @property
    def ok(self) -> bool:
        return self.rc == 0 and not self.timed_out and not self.truncated

    def record(self) -> dict:
        out = redact(self.out)
        return {"argv": redact_argv(self.argv), "rc": self.rc, "secs": round(self.secs, 1),
                "timed_out": self.timed_out, "truncated": self.truncated, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
                "output_tail": out[-TAIL:]}

    def lines(self) -> list[str]:
        return self.out.splitlines()

    def json(self) -> Any:
        """The last JSON document in the output (a whole-output document first, then the last line that parses).
        Stdout is tried on its own first, so a warning on stderr does not hide a multi-line JSON document."""
        if self.stdout is not None and self.stdout.strip():
            so = self.stdout.strip()
            try:
                return json.loads(so)
            except ValueError:
                pass
            i = so.find("{")
            if i >= 0:
                try:
                    return json.JSONDecoder().raw_decode(so, i)[0]
                except ValueError:
                    pass
        text = self.out.strip()
        try:
            return json.loads(text)
        except ValueError:
            pass
        start = text.find("\n{")
        while start != -1:
            try:
                return json.loads(text[start + 1:])
            except ValueError:
                start = text.find("\n{", start + 1)
        for ln in reversed(text.splitlines()):
            try:
                return json.loads(ln)
            except ValueError:
                continue
        raise ValueError("no JSON in the command output")


class Shared:
    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""

    def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", str(acceptance)):
            raise ValueError(f"bad run name {acceptance!r}: lower-case letters, digits and dashes only")
        self.root = root
        self.run_id = run_id
        self.acceptance = acceptance              # the --run name: A and O are derived from it, not fixed to acceptance-01
        self._cmds: dict[tuple, Future] = {}
        self._lock = threading.Lock()
        self._shas: dict[tuple, str] = {}         # (path, inode, size, mtime_ns) -> sha256: a changed file is hashed again
        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
        self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish

    def close(self) -> None:
        self.pool.shutdown(wait=False, cancel_futures=True)


class Ctx:
    def __init__(self, shared: Shared, rid: str):
        self.shared = shared
        self.rid = rid
        self.root = shared.root
        self.O = self.root / "07-outputs" / shared.acceptance
        self.A = self.root / "08-audit" / shared.acceptance
        self.commands: list[dict] = []
        self.inputs: dict[str, str] = {}
        self.artefacts: list[str] = []
        self.notes: list[str] = []
        self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
        self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
        self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)

    # ---- files -------------------------------------------------------------------------------------------
    def path(self, rel: str | Path) -> Path:
        p = Path(rel)
        return p if p.is_absolute() else self.root / p

    def rel(self, p: str | Path) -> str:
        try:
            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
        except ValueError:
            return str(p)

    def exists(self, rel: str | Path) -> bool:
        return self.path(rel).exists()

    def sha(self, rel: str | Path) -> str | None:
        p = self.path(rel)
        if not p.is_file():
            return None
        try:
            st = p.stat()
        except OSError:
            return None
        key = (str(p.resolve()), st.st_ino, st.st_size, st.st_mtime_ns)
        with self.shared._lock:
            if key in self.shared._shas:
                h = self.shared._shas[key]
                self.inputs[self.rel(p)] = h
                return h
        h = sha256_file(p)
        with self.shared._lock:
            self.shared._shas[key] = h
        self.inputs[self.rel(p)] = h
        return h

    def json(self, rel: str | Path, default: Any = None) -> Any:
        p = self.path(rel)
        if not p.is_file():
            return default
        self.sha(p)
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return default

    def text(self, rel: str | Path, default: str = "") -> str:
        p = self.path(rel)
        if not p.is_file():
            return default
        self.sha(p)
        return p.read_text(encoding="utf-8", errors="replace")

    def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
        """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
        `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
        out = []
        for n, ln in enumerate(self.text(rel).splitlines(), 1):
            ln = ln.strip()
            if not ln:
                continue
            try:
                row = json.loads(ln)
            except ValueError:
                row = None
            if isinstance(row, dict):
                out.append(row)
            elif strict:
                self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
        return out

    def files(self, rel: str, pattern: str = "*") -> list[Path]:
        base = self.path(rel)
        return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []

    def art(self, *rels: str | Path) -> None:
        for r in rels:
            s = self.rel(r)
            if s not in self.artefacts:
                self.artefacts.append(s)

    # ---- commands ----------------------------------------------------------------------------------------
    def _env(self, extra: dict | None = None) -> dict:
        env = envsafe.tool_env()
        env["ZS_ENGINE_ROOT"] = str(self.root)
        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
        env.update(extra or {})
        if extra:                                  # sanitise again: an override cannot bring back a billed key or token
            env = envsafe.tool_env(env)
        return env

    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
        t0 = time.time()
        hit = next((h for h in _BILLED_HOSTS for a in argv if h in str(a)), None)
        if hit:
            return Cmd(list(argv), 126, f"refused: the verifier does not call the billed host {hit}", 0.0)
        try:
            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
            big = len(out) > MAX_KEEP                # fail closed: a check must not scan only part of the output
            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0, stdout=(p.stdout or "")[-MAX_KEEP:],
                       truncated=big)
        except subprocess.TimeoutExpired as exc:
            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
        except OSError as exc:
            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)

    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
           cache: bool = True, async_: bool = False) -> Cmd:
        """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
        check's first call only: when the same check runs the same command again (after a planted change), it runs again."""
        key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
        if cache and (key in self._ran or self.nocache):
            cache = False
        self._ran.add(key)
        if not cache:
            cmd = self._run(argv, timeout, cwd, env)
        else:
            with self.shared._lock:
                fut = self.shared._cmds.get(key)
                mine = fut is None
                if mine:
                    fut = Future()
                    self.shared._cmds[key] = fut
            if mine:
                try:
                    fut.set_result(self._run(argv, timeout, cwd, env))
                except BaseException as exc:         # pragma: no cover - _run does not raise
                    fut.set_exception(exc)
            cmd = fut.result()
        self.commands.append(cmd.record())
        return cmd

    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
        """Start a slow command in the background so the first check that needs it does not wait for it alone."""
        key = (tuple(argv), "", tuple(sorted((env or {}).items())))
        with self.shared._lock:
            if key in self.shared._cmds:
                return
            self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)

    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
                       env=env, cache=cache)

    def tool(self, name: str) -> str | None:
        from shutil import which
        return which(name, path=self._env().get("PATH"))

    # ---- results -----------------------------------------------------------------------------------------
    def _result(self, passed: bool, observed: str, **kw) -> dict:
        r = {"passed": bool(passed), "observed": observed}
        r.update({k: v for k, v in kw.items() if v is not None})
        return r

    def passed(self, observed: str, **kw) -> dict:
        return self._result(True, observed, **kw)

    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
        return self._result(False, observed, blocker=blocker or observed, **kw)

    def waiting(self, observed: str, who: str, **kw) -> dict:
        """Everything the machine can check holds, and the rest needs a named person's signed record."""
        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
                            waiting_for=who, **kw)

    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
        """Combine named sub-checks (name, ok, detail). Passes only when every part passes; no part at all fails, and a
        malformed evidence line met by `jsonl` adds a failing part."""
        parts = list(parts)
        if self.parse_errors:
            parts.append(("every evidence JSONL line parses as a JSON object", False,
                          f"{len(self.parse_errors)} malformed: " + "; ".join(self.parse_errors[:3])))
        if not parts:
            return self.failed("no check part ran", blocker="no check part ran: nothing was tested", parts=[], **kw)
        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
        if bad:
            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
        return self.passed(obs[:3000], parts=parts_doc, **kw)


def new_ctx(shared: Shared, rid: str) -> Ctx:
    return Ctx(shared, rid)


def env_has(name: str) -> bool:
    return bool(os.environ.get(name))
