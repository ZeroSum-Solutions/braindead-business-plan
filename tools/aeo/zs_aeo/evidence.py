"""Evidence store (spec 2.7, ZAB-139): append-only run folders outside any git repo. Stdlib only.

Root: ZS_AEO_EVIDENCE or ~/zs-evidence/aeo, mode 0700. Nothing about prospects or clients goes into a repo (R7).
"""
import contextlib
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
STUDIO_DEFAULT = {"studio_region": "", "hl": "en", "gl": "us", "primary_domain": "zerosumsolutions.com"}
_NAME = re.compile(r"^[a-z0-9][a-z0-9._-]{0,80}$")
_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MANIFEST = "manifest.json"


class EvidenceError(Exception):
    pass


def _git_ancestor(path):
    for p in (path, *path.parents):
        if (p / ".git").exists():
            return p
    return None


def root(environ=None):
    """The evidence root. Refuses a path that is, or sits inside, a git work tree."""
    environ = os.environ if environ is None else environ
    raw = environ.get(ENV_ROOT) or DEFAULT_ROOT
    path = Path(os.path.expanduser(raw)).resolve()
    hit = _git_ancestor(path)
    if hit is not None:
        raise EvidenceError(f"evidence root {path} is inside a git work tree ({hit}); refused (R7)")
    return path


def init(environ=None):
    r = root(environ)
    r.mkdir(parents=True, exist_ok=True, mode=0o700)
    os.chmod(r, 0o700)
    for d in SUBDIRS:
        (r / d).mkdir(exist_ok=True, mode=0o700)
    studio = r / "config" / "studio.json"
    if not studio.exists():
        atomic_write(studio, (json.dumps(STUDIO_DEFAULT, indent=1) + "\n").encode())
    return r


def _check_name(kind, value, pattern=_NAME):
    if not isinstance(value, str) or not pattern.match(value):
        raise EvidenceError(f"bad {kind}: {value!r}")
    return value


@contextlib.contextmanager
def locked(fd, timeout=LOCK_TIMEOUT_S):
    """Hold an exclusive flock on fd; raise after `timeout` seconds without writing anything."""
    deadline = time.monotonic() + timeout
    while True:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            break
        except OSError:
            if time.monotonic() >= deadline:
                raise EvidenceError(f"lock not taken within {timeout:g}s; nothing written")
            time.sleep(0.02)
    try:
        yield
    finally:
        fcntl.flock(fd, fcntl.LOCK_UN)


def append_line(path, obj, timeout=LOCK_TIMEOUT_S):
    """Append one JSON line: flock, one O_APPEND write, fsync."""
    line = (json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n").encode()
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
    try:
        with locked(fd, timeout):
            os.write(fd, line)
            os.fsync(fd)
    finally:
        os.close(fd)


def read_lines(path):
    p = Path(path)
    if not p.exists():
        return []
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()]


def atomic_write(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.{uuid.uuid4().hex[:6]}.tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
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


def _sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _git_sha():
    try:
        out = subprocess.run(["git", "-C", os.path.dirname(os.path.abspath(__file__)), "rev-parse", "HEAD"],
                             capture_output=True, text=True, timeout=5)
        return (out.stdout.strip() or None) if out.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


def _dump(obj):
    return (json.dumps(obj, indent=1, sort_keys=True) + "\n").encode()


class Run:
    def __init__(self, path):
        self.path = Path(path)

    def _manifest(self):
        p = self.path / MANIFEST
        return json.loads(p.read_text()) if p.exists() else None

    @property
    def sealed(self):
        m = self._manifest()
        return bool(m and m.get("sealed"))

    def _lockfd(self):
        return os.open(self.path / ".lock", os.O_RDWR | os.O_CREAT, 0o600)

    def _guard(self):
        if self.sealed:
            raise EvidenceError(f"run {self.path} is sealed; no new writes")

    def append(self, observation):
        """Append one observation line to observations.jsonl (append-only)."""
        self._guard()
        append_line(self.path / "observations.jsonl", observation)

    def write(self, relpath, data):
        """Write bytes atomically under the run and record sha256 and size in the manifest."""
        if not isinstance(data, (bytes, bytearray)):
            raise EvidenceError("write takes bytes")
        rel = Path(relpath)
        if rel.is_absolute() or ".." in rel.parts or not rel.parts or rel.name in (MANIFEST, ".lock"):
            raise EvidenceError(f"bad relpath {relpath!r}")
        fd = self._lockfd()
        try:
            with locked(fd):
                self._guard()
                atomic_write(self.path / rel, bytes(data))
                m = self._manifest()
                m["files"][rel.as_posix()] = {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
                atomic_write(self.path / MANIFEST, _dump(m))
        finally:
            os.close(fd)

    def seal(self):
        """Final manifest over every file in the run; files become read-only. Idempotent."""
        fd = self._lockfd()
        try:
            with locked(fd):
                m = self._manifest()
                if m.get("sealed"):
                    return m
                files = {}
                for p in sorted(self.path.rglob("*")):
                    if p.is_file() and p.name not in (MANIFEST, ".lock") and not p.name.endswith(".tmp"):
                        files[p.relative_to(self.path).as_posix()] = {"sha256": _sha(p), "bytes": p.stat().st_size}
                m["files"] = files
                m["sealed"] = True
                m["sealed_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
                atomic_write(self.path / MANIFEST, _dump(m))
                for rel in files:
                    os.chmod(self.path / rel, 0o400)
                os.chmod(self.path / MANIFEST, 0o400)
                return m
        finally:
            os.close(fd)


def open_run(scope, name, date, environ=None):
    """Create a new run folder: <root>/<scope>/<name>/runs/<date>/<run_id>/."""
    if scope not in SCOPES:
        raise EvidenceError(f"scope must be one of {SCOPES}")
    _check_name("name", name)
    _check_name("date", date, _DATE)
    base = root(environ)
    if not base.is_dir():
        raise EvidenceError(f"evidence root {base} does not exist; run `python3 -m zs_aeo evidence init`")
    run_id = f"{time.strftime('%H%M%S', time.gmtime())}-{uuid.uuid4().hex[:6]}"
    path = base / scope / name / "runs" / date / run_id
    path.mkdir(parents=True, mode=0o700)
    for d in ("raw", "shots", "out"):
        (path / d).mkdir(mode=0o700)
    (path / "observations.jsonl").touch(mode=0o600)
    manifest = {"run_id": run_id, "scope": scope, "name": name, "date": date, "sealed": False, "files": {},
                "tool_versions": {"zs_aeo": __version__, "python": sys.version.split()[0]},
                "producer_git_sha": _git_sha()}
    atomic_write(path / MANIFEST, _dump(manifest))
    return Run(path)


def verify(run_dir):
    """Re-hash a run against its manifest. Returns the list of mismatches (empty means intact)."""
    run_dir = Path(run_dir)
    mp = run_dir / MANIFEST
    if not mp.exists():
        return [f"{MANIFEST}: missing"]
    try:
        m = json.loads(mp.read_text())
    except ValueError:
        return [f"{MANIFEST}: unreadable"]
    bad = []
    for rel, meta in sorted(m.get("files", {}).items()):
        p = run_dir / rel
        if not p.is_file():
            bad.append(f"{rel}: missing")
        elif p.stat().st_size != meta["bytes"] or _sha(p) != meta["sha256"]:
            bad.append(f"{rel}: hash or size mismatch")
    if m.get("sealed"):
        for p in sorted(run_dir.rglob("*")):
            rel = p.relative_to(run_dir).as_posix()
            if p.is_file() and rel not in m["files"] and p.name not in (MANIFEST, ".lock"):
                bad.append(f"{rel}: not in manifest")
    return bad
