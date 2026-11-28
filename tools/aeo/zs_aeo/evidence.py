"""Evidence store (spec 2.7, ZAB-139): append-only run folders outside any git repo. Stdlib only.

Threat model: one trusted user (Devin) on his own Mac. The risks are our own agents' mistakes: a wrong path, a
git repo, two of our processes racing, a skipped step. A hostile local process is out of scope, so there are no
hard-link, FIFO or path-swap defences. What stays: the root and every run must sit inside the store and outside any
git repo (R7), symlinks at the root and run level are refused, modes are 0700/0600 from creation, and one lock file
per directory (`.lock`) serves every writer, reader, seal and verify.

Root: ZS_AEO_EVIDENCE or ~/zs-evidence/aeo.
"""
import contextlib
import datetime
import errno
import fcntl
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import uuid
from pathlib import Path

from . import __version__

ENV_ROOT = "ZS_AEO_EVIDENCE"
DEFAULT_ROOT = "~/zs-evidence/aeo"
LOCK_TIMEOUT_S = 30.0
SCOPES = ("clients", "prospects")
SUBDIRS = ("config", "clients", "prospects", "queue", "outreach")
ARTIFACT_DIRS = ("raw", "shots", "out")
STUDIO_DEFAULT = {"studio_region": "", "hl": "en", "gl": "us", "primary_domain": "zerosumsolutions.com",
                  "approvers": []}
_NAME = re.compile(r"[a-z0-9][a-z0-9._-]{0,80}")
_HEX64 = re.compile(r"[0-9a-f]{64}")
MANIFEST, LOCKNAME, OBS = "manifest.json", ".lock", "observations.jsonl"


class EvidenceError(Exception):
    pass


# ---- containment and git ----
def _is_bare(p):
    return (p / "HEAD").is_file() and (p / "objects").is_dir() and (p / "refs").is_dir()


def _no_git(path):
    """Refuse a path inside a git work tree or bare repo (a `.git` entry, or HEAD + objects/ + refs/)."""
    path = Path(path)
    for p in (path, *path.parents):
        if os.path.lexists(p / ".git") or _is_bare(p):
            raise EvidenceError(f"{path} is inside a git repository ({p}); refused (R7)")


def safe_dir(base, *parts):
    """Create base/parts one directory at a time (mode 0700), refusing a symlink on the way and any git repo above it.
    The one helper for every directory the store creates or writes into. The result must resolve inside base."""
    base = Path(base)
    p = base
    for part in parts:
        p = p / part
        if p.is_symlink():
            raise EvidenceError(f"symlink in evidence path: {p}; refused")
        _no_git(p.parent)
        if not p.exists():
            p.mkdir(mode=0o700, exist_ok=True)
    real = p.resolve()
    if real != base.resolve() and base.resolve() not in real.parents:
        raise EvidenceError(f"{p} resolves outside the evidence root; refused")
    _no_git(real)
    return p


def check_root(path, environ=None):
    environ = os.environ if environ is None else environ
    for src in (environ, os.environ):
        for k in ("GIT_DIR", "GIT_WORK_TREE"):
            if src.get(k):
                raise EvidenceError(f"{k} is set; refusing to place evidence while git is redirected")
    raw = Path(os.path.expanduser(str(path)))
    if raw.is_symlink():
        raise EvidenceError(f"evidence root {raw} is a symlink; refused")
    p = raw.resolve()
    _no_git(p)
    return p


def root(environ=None):
    environ = os.environ if environ is None else environ
    return check_root(environ.get(ENV_ROOT) or DEFAULT_ROOT, environ)


def ensure_dir(path):
    """Create a directory and any missing parents, each with mode 0700 (the mode applies at creation only)."""
    path = Path(path)
    missing = []
    for p in (path, *path.parents):
        if p.exists():
            break
        missing.append(p)
    for d in reversed(missing):
        d.mkdir(mode=0o700, exist_ok=True)
    return path


def init(environ=None):
    r = root(environ)
    ensure_dir(r)
    for d in SUBDIRS:
        safe_dir(r, d)
    os.close(os.open(r / "outreach" / "log.jsonl", os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600))   # retention needs it
    studio = r / "config" / "studio.json"
    if not studio.exists():
        atomic_write(studio, (json.dumps(STUDIO_DEFAULT, indent=1) + "\n").encode())
    return r


def _check_name(kind, value):
    if not isinstance(value, str) or not _NAME.fullmatch(value):
        raise EvidenceError(f"bad {kind}: {value!r}")


def _check_date(value):
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            raise ValueError
        datetime.date.fromisoformat(value)
    except (ValueError, TypeError):
        raise EvidenceError(f"bad date: {value!r}")


# ---- locking and ledger io ----
@contextlib.contextmanager
def dir_lock(directory, shared=False, optional=False, timeout=LOCK_TIMEOUT_S, name=LOCKNAME, create=True):
    """The one lock protocol: flock on <directory>/.lock. `optional` skips locking on a read-only folder."""
    try:
        fd = os.open(Path(directory) / name, os.O_RDWR | (os.O_CREAT if create else 0), 0o600)
    except OSError:
        if optional:
            yield
            return
        raise
    deadline = time.monotonic() + timeout
    try:
        while True:
            try:
                fcntl.flock(fd, (fcntl.LOCK_SH if shared else fcntl.LOCK_EX) | fcntl.LOCK_NB)
                break
            except OSError as e:
                if e.errno not in (errno.EWOULDBLOCK, errno.EAGAIN) or time.monotonic() >= deadline:
                    raise EvidenceError(f"lock on {directory} not taken within {timeout:g}s; nothing written")
                time.sleep(0.02)
        yield fd
    finally:
        os.close(fd)   # closing drops the flock (a copy of the fd in a child keeps the lock held)


def _append_unlocked(path, obj):
    """Write one line at the end and fsync; on a short write or fsync failure cut back to the old size and raise."""
    line = (json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n").encode()
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
    try:
        size = os.fstat(fd).st_size
        try:
            if os.write(fd, line) != len(line):
                raise OSError("short write")
            os.fsync(fd)
        except BaseException as e:
            with contextlib.suppress(OSError):
                os.ftruncate(fd, size)
            if isinstance(e, Exception):
                raise EvidenceError(f"append failed and was rolled back: {e}")
            raise
    finally:
        os.close(fd)


def append_line(path, obj, timeout=LOCK_TIMEOUT_S):
    """Append one JSON line to a ledger under its directory lock."""
    with dir_lock(Path(path).parent, timeout=timeout):
        _append_unlocked(path, obj)


def read_lines(path, timeout=LOCK_TIMEOUT_S):
    """Read a ledger under the same lock. A corrupt line raises; it is never skipped."""
    p = Path(path)
    if not p.exists():
        return []
    with dir_lock(p.parent, shared=True, optional=True, timeout=timeout):
        data = p.read_bytes()
    out = []
    for n, raw in enumerate(data.split(b"\n"), 1):
        if raw.strip():
            try:
                row = json.loads(raw)
            except ValueError:
                row = None
            if not isinstance(row, dict):
                raise EvidenceError(f"{p}: corrupt line {n}")
            out.append(row)
    return out


def atomic_write(path, data, mode=0o600):
    path = Path(path)
    ensure_dir(path.parent)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.{uuid.uuid4().hex[:6]}.tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(tmp)
        raise


def _git_sha():
    """(producer commit or None, warning or None), with git overrides cleared."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    try:
        out = subprocess.run(["git", "-C", os.path.dirname(os.path.abspath(__file__)), "rev-parse", "HEAD"],
                             capture_output=True, text=True, timeout=5, env=env)
        sha = out.stdout.strip()
        if out.returncode == 0 and re.fullmatch(r"[0-9a-f]{40,64}", sha):
            return sha, None
    except (OSError, subprocess.SubprocessError):
        pass
    return None, "producer git sha unavailable"


# ---- manifest and inventory ----
def _dump(obj):
    return (json.dumps(obj, indent=1, sort_keys=True) + "\n").encode()


def _check_manifest(m):
    if not isinstance(m, dict) or m.get("scope") not in SCOPES or not isinstance(m.get("sealed"), bool):
        raise EvidenceError("manifest invalid")
    for k in ("run_id", "name", "date"):
        if not isinstance(m.get(k), str) or not m[k]:
            raise EvidenceError(f"manifest field {k} missing")
    files = m.get("files")
    if not isinstance(files, dict):
        raise EvidenceError("manifest files missing")
    for rel, meta in files.items():
        parts = rel.split("/") if isinstance(rel, str) else []
        if not parts or rel.startswith("/") or any(p in ("", ".", "..") for p in parts):
            raise EvidenceError(f"manifest path not allowed: {rel!r}")
        if (not isinstance(meta, dict) or not isinstance(meta.get("sha256"), str) or not _HEX64.fullmatch(meta["sha256"])
                or type(meta.get("bytes")) is not int or meta["bytes"] < 0):
            raise EvidenceError(f"manifest entry invalid: {rel!r}")
    if m["sealed"] and (not m.get("sealed_at") or OBS not in files):
        raise EvidenceError("manifest seal incomplete")
    return m


def _load_manifest(run_dir):
    p = Path(run_dir) / MANIFEST
    try:
        return _check_manifest(json.loads(p.read_bytes()))
    except FileNotFoundError:
        raise EvidenceError("manifest.json missing")
    except ValueError:
        raise EvidenceError("manifest.json unreadable")


def _inventory(run_dir):
    """{relpath: (sha256, bytes)} for every file in the run. Refuses a symlink, a `.git` or a leftover staging file."""
    inv = {}

    def walk(d, prefix):
        for e in sorted(os.scandir(d), key=lambda e: e.name):
            rel = prefix + e.name
            low = e.name.lower()
            if prefix == "" and e.name in (MANIFEST, LOCKNAME):
                continue
            if e.is_symlink():
                raise EvidenceError(f"symlink in run: {rel}")
            if low == ".git":
                raise EvidenceError(f"git metadata in run: {rel}")
            if low.endswith(".tmp"):
                raise EvidenceError(f"leftover staging or .tmp name in run: {rel}")
            if e.is_dir():
                if _is_bare(Path(e.path)):
                    raise EvidenceError(f"bare git repository in run: {rel}")
                walk(e.path, rel + "/")
            else:
                data = Path(e.path).read_bytes()
                inv[rel] = (hashlib.sha256(data).hexdigest(), len(data))

    walk(run_dir, "")
    return inv


class Run:
    def __init__(self, path, base=None):
        base = check_root(base) if base is not None else root()
        raw = Path(os.path.abspath(path))
        if raw.is_symlink():
            raise EvidenceError(f"run path {raw} is a symlink; refused")
        p = raw.resolve()
        if base not in p.parents:
            raise EvidenceError(f"{path} is outside the evidence root {base}")
        _no_git(p)
        self.base, self.path = base, p

    def append(self, observation):
        """Append one observation line. The seal check and the write share one lock."""
        if not isinstance(observation, dict):
            raise EvidenceError("observation must be an object")
        with dir_lock(self.path):
            if _load_manifest(self.path)["sealed"]:
                raise EvidenceError(f"run {self.path} is sealed; no new writes")
            _append_unlocked(self.path / OBS, observation)

    @property
    def sealed(self):
        return _load_manifest(self.path)["sealed"]

    def write(self, relpath, data):
        """Write bytes atomically under raw/, shots/ or out/ and record sha256 and size in the manifest."""
        if not isinstance(data, (bytes, bytearray)):
            raise EvidenceError("write takes bytes")
        data = bytes(data)
        parts = relpath.split("/") if isinstance(relpath, str) else []
        if (len(parts) < 2 or parts[0] not in ARTIFACT_DIRS
                or any(p in ("", ".", "..") or p.startswith(".") or p.lower().endswith(".tmp") for p in parts)):
            raise EvidenceError(f"bad relpath {relpath!r}: files go under {', '.join(ARTIFACT_DIRS)}/, no dot names, no .tmp")
        with dir_lock(self.path):
            m = _load_manifest(self.path)
            if m["sealed"]:
                raise EvidenceError(f"run {self.path} is sealed; no new writes")
            if any(k.lower() == relpath.lower() and k != relpath for k in m["files"]):
                raise EvidenceError(f"{relpath} collides with a file that differs only in case")
            target = safe_dir(self.base, *self.path.relative_to(self.base).parts, *parts[:-1]) / parts[-1]
            if target.is_symlink():
                raise EvidenceError(f"{relpath} is a symlink; refused")
            atomic_write(target, data)
            m["files"][relpath] = {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
            atomic_write(self.path / MANIFEST, _dump(m))

    def seal(self):
        """Final manifest over every file; files become read-only; the sealed flag is set last, so a retry repairs."""
        with dir_lock(self.path):
            m = _load_manifest(self.path)
            if m["sealed"]:
                return m
            inv = _inventory(self.path)
            for rel, meta in m["files"].items():
                if inv.get(rel) != (meta["sha256"], meta["bytes"]):
                    raise EvidenceError(f"{rel} changed or vanished since it was written; seal refused")
            m["files"] = {rel: {"sha256": s, "bytes": b} for rel, (s, b) in inv.items()}
            m["sealed_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            m["sealed"] = True
            manifest = _dump(_check_manifest(m))   # validated before anything is changed
            for rel in inv:
                os.chmod(self.path / rel, 0o400)
            atomic_write(self.path / MANIFEST, manifest, mode=0o400)
            return m


def open_run(scope, name, date, environ=None):
    """Create a new run folder: <root>/<scope>/<name>/runs/<date>/<run_id>/."""
    if scope not in SCOPES:
        raise EvidenceError(f"scope must be one of {SCOPES}")
    _check_name("name", name)
    _check_date(date)
    base = root(environ)
    if not base.is_dir():
        raise EvidenceError(f"evidence root {base} does not exist; run `python3 -m zs_aeo evidence init`")
    parent = safe_dir(base, scope, name, "runs", date)
    while True:   # reserve the folder; a collision gets a new id
        run_id = f"{time.strftime('%H%M%S', time.gmtime())}-{uuid.uuid4().hex[:6]}"
        try:
            (parent / run_id).mkdir(mode=0o700, exist_ok=False)
            break
        except FileExistsError:
            continue
    path = safe_dir(base, scope, name, "runs", date, run_id)
    for d in ARTIFACT_DIRS:
        safe_dir(base, scope, name, "runs", date, run_id, d)
    os.close(os.open(path / OBS, os.O_CREAT | os.O_WRONLY, 0o600))
    sha, warn = _git_sha()
    manifest = {"run_id": run_id, "scope": scope, "name": name, "date": date, "sealed": False, "files": {},
                "tool_versions": {"zs_aeo": __version__, "python": sys.version.split()[0]}, "producer_git_sha": sha}
    if warn:
        manifest["warnings"] = [warn]
        print(f"warning: {warn}", file=sys.stderr)
    atomic_write(path / MANIFEST, _dump(manifest))
    return Run(path, base)


def verify(run_dir, base=None, require_sealed=True):
    """Re-hash a run against its manifest. Returns the list of mismatches (empty means intact)."""
    try:
        run = Run(run_dir, base)
        _load_manifest(run.path)   # before locking, so a non-run folder gets no stray .lock
        with dir_lock(run.path, shared=True, optional=True):
            m = _load_manifest(run.path)
            if require_sealed and not m["sealed"]:
                return ["run is not sealed"]
            inv = _inventory(run.path)
    except (EvidenceError, OSError) as e:
        return [str(e)]
    bad = [f"{rel}: missing" if rel not in inv else f"{rel}: hash or size mismatch"
           for rel, meta in sorted(m["files"].items()) if inv.get(rel) != (meta["sha256"], meta["bytes"])]
    if m["sealed"]:
        bad += [f"{rel}: not in manifest" for rel in sorted(set(inv) - set(m["files"]))]
    return bad
