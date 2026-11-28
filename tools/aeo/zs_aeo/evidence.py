"""Evidence store (spec 2.7, ZAB-139): append-only run folders outside any git repo. Stdlib only.

Root: ZS_AEO_EVIDENCE or ~/zs-evidence/aeo, mode 0700. Nothing about prospects or clients goes into a repo (R7).
Every path the library touches is checked: no git work tree or bare repo above it, no symlink below the root,
no file with more than one link. A local owner who rewrites both a run and its manifest is out of scope.
"""
import contextlib
import datetime
import fcntl
import hashlib
import json
import os
import re
import stat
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
MANIFEST = "manifest.json"
LOCKNAME = ".lock"
OBS = "observations.jsonl"


class EvidenceError(Exception):
    pass


# ---- git and path guards ----
def _is_bare_repo(p):
    return (p / "HEAD").is_file() and (p / "objects").is_dir() and (p / "refs").is_dir()


def _no_git(path):
    path = Path(path)
    for p in (path, *path.parents):
        if os.path.lexists(p / ".git") or _is_bare_repo(p):
            raise EvidenceError(f"{path} is inside a git repository ({p}); refused (R7)")


def _git_env_check(environ):
    for src in (environ, os.environ):
        for k in ("GIT_DIR", "GIT_WORK_TREE"):
            if src.get(k):
                raise EvidenceError(f"{k} is set; refusing to place evidence while git is redirected")


def check_root(path, environ=None):
    environ = os.environ if environ is None else environ
    _git_env_check(environ)
    p = Path(os.path.expanduser(str(path))).resolve()
    _no_git(p)
    return p


def root(environ=None):
    """The evidence root. Refuses a path that is, or sits inside, a git repository."""
    environ = os.environ if environ is None else environ
    return check_root(environ.get(ENV_ROOT) or DEFAULT_ROOT, environ)


def ensure_dir(path):
    """Create a directory (and parents) with mode 0700 and force the mode."""
    path = Path(path)
    missing = []
    p = path
    while not p.exists():
        missing.append(p)
        p = p.parent
    for d in reversed(missing):
        d.mkdir(mode=0o700)
        os.chmod(d, 0o700)
    return path


def safe_join(base, *parts, create=False):
    """base/parts with an lstat check on every component (no symlink) and a git check on the result."""
    p = Path(base)
    for part in parts:
        p = p / part
        try:
            st = os.lstat(p)
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(st.st_mode):
            raise EvidenceError(f"symlink in evidence path: {p}")
    _no_git(p)
    if create:
        ensure_dir(p)
    return p


def init(environ=None):
    r = root(environ)
    ensure_dir(r)
    os.chmod(r, 0o700)
    for d in SUBDIRS:
        safe_join(r, d, create=True)
    studio = safe_join(r, "config", "studio.json")
    if not studio.exists():
        atomic_write(studio, (json.dumps(STUDIO_DEFAULT, indent=1) + "\n").encode())
    return r


def _check_name(kind, value, pattern=_NAME):
    if not isinstance(value, str) or not pattern.fullmatch(value):
        raise EvidenceError(f"bad {kind}: {value!r}")
    return value


def _check_date(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise EvidenceError(f"bad date: {value!r}")
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        raise EvidenceError(f"bad date: {value!r}")
    return value


# ---- locks and low-level io ----
@contextlib.contextmanager
def locked(fd, timeout=LOCK_TIMEOUT_S, shared=False):
    """Hold a flock on fd; raise after `timeout` seconds without writing anything."""
    deadline = time.monotonic() + timeout
    mode = (fcntl.LOCK_SH if shared else fcntl.LOCK_EX) | fcntl.LOCK_NB
    while True:
        try:
            fcntl.flock(fd, mode)
            break
        except OSError:
            if time.monotonic() >= deadline:
                raise EvidenceError(f"lock not taken within {timeout:g}s; nothing written")
            time.sleep(0.02)
    try:
        yield
    finally:
        fcntl.flock(fd, fcntl.LOCK_UN)


def open_private(path, flags=os.O_RDWR | os.O_CREAT):
    """Open a regular file (never through a symlink) and force mode 0600."""
    fd = os.open(path, flags | os.O_NOFOLLOW, 0o600)
    try:
        os.fchmod(fd, 0o600)
    except BaseException:
        os.close(fd)
        raise
    return fd


def _dump_line(obj):
    return (json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n").encode()


def _append_fd(fd, line):
    """Write one line at the end; on a short write or fsync failure truncate back and raise. Caller holds the lock."""
    size = os.fstat(fd).st_size
    try:
        n = os.write(fd, line)
        if n != len(line):
            raise OSError(f"short write {n}/{len(line)}")
        os.fsync(fd)
    except BaseException as e:
        with contextlib.suppress(OSError):
            os.ftruncate(fd, size)
        raise EvidenceError(f"append failed and was rolled back: {e}")


def append_line(path, obj, timeout=LOCK_TIMEOUT_S):
    """Append one JSON line to a ledger file: flock, one O_APPEND write, fsync."""
    line = _dump_line(obj)
    fd = open_private(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT)
    try:
        with locked(fd, timeout):
            _append_fd(fd, line)
    finally:
        os.close(fd)


def read_lines(path, timeout=LOCK_TIMEOUT_S):
    """Read a ledger under a shared lock. A corrupt line raises; it is never skipped."""
    p = Path(path)
    if not os.path.lexists(p):
        return []
    fd = open_private(p, os.O_RDONLY)
    try:
        with locked(fd, timeout, shared=True):
            with os.fdopen(os.dup(fd), "rb") as f:
                data = f.read()
    finally:
        os.close(fd)
    out = []
    for n, raw in enumerate(data.split(b"\n"), 1):
        if not raw.strip():
            continue
        try:
            out.append(json.loads(raw))
        except ValueError:
            raise EvidenceError(f"{p}: corrupt line {n}")
    return out


def atomic_write(path, data):
    path = Path(path)
    ensure_dir(path.parent)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.{uuid.uuid4().hex[:6]}.tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    try:
        with os.fdopen(fd, "wb") as f:
            os.fchmod(f.fileno(), 0o600)
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(tmp)
        raise


def _hash_regular(path):
    """(sha256, size, nlink) of a regular file opened without following links."""
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    except OSError as e:
        raise EvidenceError(f"cannot open {path}: {e.strerror}")
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode):
            raise EvidenceError(f"not a regular file: {path}")
        h = hashlib.sha256()
        while True:
            chunk = os.read(fd, 1 << 20)
            if not chunk:
                break
            h.update(chunk)
        return h.hexdigest(), st.st_size, st.st_nlink
    finally:
        os.close(fd)


def _git_sha():
    """Producer commit of this package checkout, with git overrides cleared. (sha or None, warning or None)."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    try:
        out = subprocess.run(["git", "-C", os.path.dirname(os.path.abspath(__file__)), "rev-parse", "HEAD"],
                             capture_output=True, text=True, timeout=5, env=env)
        sha = out.stdout.strip()
        if out.returncode == 0 and re.fullmatch(r"[0-9a-f]{40,64}", sha):
            return sha, None
        return None, "producer git sha unavailable"
    except (OSError, subprocess.SubprocessError) as e:
        return None, f"producer git sha unavailable: {e}"


def _dump(obj):
    return (json.dumps(obj, indent=1, sort_keys=True) + "\n").encode()


# ---- manifest ----
def _valid_rel(rel):
    if not isinstance(rel, str) or not rel or "\\" in rel or "\x00" in rel:
        return False
    p = Path(rel)
    if p.is_absolute() or len(p.parts) < 2 and p.name != OBS:
        return False
    if any(part in ("", ".", "..") for part in rel.split("/")):
        return False
    return True


def _check_manifest(m):
    if not isinstance(m, dict):
        raise EvidenceError("manifest is not an object")
    for k in ("run_id", "name", "date"):
        if not isinstance(m.get(k), str) or not m[k]:
            raise EvidenceError(f"manifest field {k} missing")
    if m.get("scope") not in SCOPES:
        raise EvidenceError("manifest scope invalid")
    if not isinstance(m.get("sealed"), bool):
        raise EvidenceError("manifest sealed flag missing")
    files = m.get("files")
    if not isinstance(files, dict):
        raise EvidenceError("manifest files missing")
    for rel, meta in files.items():
        if not _valid_rel(rel):
            raise EvidenceError(f"manifest path not allowed: {rel!r}")
        if (not isinstance(meta, dict) or not isinstance(meta.get("sha256"), str) or not _HEX64.fullmatch(meta["sha256"])
                or not isinstance(meta.get("bytes"), int) or isinstance(meta["bytes"], bool) or meta["bytes"] < 0):
            raise EvidenceError(f"manifest entry invalid: {rel!r}")
    if m["sealed"] and (not isinstance(m.get("sealed_at"), str) or OBS not in files):
        raise EvidenceError("manifest seal incomplete")
    return m


def _load_manifest(run_dir):
    p = Path(run_dir) / MANIFEST
    try:
        st = os.lstat(p)
    except FileNotFoundError:
        raise EvidenceError("manifest.json missing")
    if not stat.S_ISREG(st.st_mode):
        raise EvidenceError("manifest.json is not a regular file")
    try:
        m = json.loads(p.read_bytes())
    except ValueError:
        raise EvidenceError("manifest.json unreadable")
    return _check_manifest(m)


def _inventory(run_dir):
    """{relpath: (sha, bytes)} for every artifact, never following links; raises on a link or odd file."""
    run_dir = Path(run_dir)
    inv = {}

    def walk(d, prefix):
        with os.scandir(d) as it:
            entries = sorted(it, key=lambda e: e.name)
        for e in entries:
            rel = prefix + e.name
            if e.is_symlink():
                raise EvidenceError(f"symlink in run: {rel}")
            if e.is_dir(follow_symlinks=False):
                walk(e.path, rel + "/")
            elif e.is_file(follow_symlinks=False):
                if prefix == "" and e.name in (MANIFEST, LOCKNAME):
                    continue
                if e.name.startswith(".") and e.name.endswith(".tmp"):
                    continue
                sha, size, nlink = _hash_regular(e.path)
                if nlink > 1:
                    raise EvidenceError(f"file has more than one link: {rel}")
                inv[rel] = (sha, size)
            else:
                raise EvidenceError(f"not a regular file or directory: {rel}")

    walk(run_dir, "")
    return inv


class Run:
    def __init__(self, path, base=None):
        base = check_root(base) if base is not None else root()
        p = Path(os.path.abspath(path))
        try:
            rel = p.relative_to(base)
        except ValueError:
            try:
                rel = (p.parent.resolve() / p.name).relative_to(base)
            except ValueError:
                raise EvidenceError(f"{path} is outside the evidence root {base}")
        self.base = base
        self.path = safe_join(base, *rel.parts)

    @contextlib.contextmanager
    def _locked(self, shared=False):
        safe_join(self.base, *self.path.relative_to(self.base).parts)
        fd = open_private(self.path / LOCKNAME)
        try:
            with locked(fd, shared=shared):
                yield
        finally:
            os.close(fd)

    def _load(self):
        return _load_manifest(self.path)

    @property
    def sealed(self):
        return self._load()["sealed"]

    def append(self, observation):
        """Append one observation line (append-only). The seal check and the write share one lock."""
        if not isinstance(observation, dict):
            raise EvidenceError("observation must be an object")
        line = _dump_line(observation)
        with self._locked():
            if self._load()["sealed"]:
                raise EvidenceError(f"run {self.path} is sealed; no new writes")
            _no_git(self.path)
            fd = open_private(self.path / OBS, os.O_WRONLY | os.O_APPEND | os.O_CREAT)
            try:
                _append_fd(fd, line)
            finally:
                os.close(fd)

    def write(self, relpath, data):
        """Write bytes atomically under raw/, shots/ or out/ and record sha256 and size in the manifest."""
        if not isinstance(data, (bytes, bytearray)):
            raise EvidenceError("write takes bytes")
        if not isinstance(relpath, str) or "\\" in relpath or "\x00" in relpath:
            raise EvidenceError(f"bad relpath {relpath!r}")
        parts = relpath.split("/")
        if (relpath.startswith("/") or len(parts) < 2 or parts[0].lower() not in ARTIFACT_DIRS or parts[0] != parts[0].lower()
                or any(p in ("", ".", "..") or p.startswith(".") or p.lower().endswith(".tmp") for p in parts)):
            raise EvidenceError(f"bad relpath {relpath!r}: files go under {', '.join(ARTIFACT_DIRS)}/, no dot names, no .tmp")
        with self._locked():
            m = self._load()
            if m["sealed"]:
                raise EvidenceError(f"run {self.path} is sealed; no new writes")
            target = safe_join(self.path, *parts)
            if os.path.lexists(target):
                st = os.lstat(target)
                if not stat.S_ISREG(st.st_mode) or st.st_nlink > 1:
                    raise EvidenceError(f"refusing to replace {relpath}: not a plain single-link file")
            atomic_write(target, bytes(data))
            m["files"][relpath] = {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
            atomic_write(self.path / MANIFEST, _dump(m))

    def seal(self):
        """Final manifest over every file in the run; files become read-only. Idempotent; a retry repairs a half seal."""
        with self._locked():
            m = self._load()
            if m["sealed"]:
                return m
            inv = _inventory(self.path)
            for rel, meta in m["files"].items():
                if inv.get(rel) != (meta["sha256"], meta["bytes"]):
                    raise EvidenceError(f"{rel} changed or vanished since it was written; seal refused")
            for rel in inv:
                fd = os.open(self.path / rel, os.O_RDONLY | os.O_NOFOLLOW)
                try:
                    os.fchmod(fd, 0o400)
                finally:
                    os.close(fd)
            m["files"] = {rel: {"sha256": s, "bytes": b} for rel, (s, b) in inv.items()}
            m["sealed_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            m["sealed"] = True
            _check_manifest(m)
            atomic_write(self.path / MANIFEST, _dump(m))
            os.chmod(self.path / MANIFEST, 0o400)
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
    run_id = f"{time.strftime('%H%M%S', time.gmtime())}-{uuid.uuid4().hex[:6]}"
    path = safe_join(base, scope, name, "runs", date, run_id, create=True)
    for d in ARTIFACT_DIRS:
        safe_join(path, d, create=True)
    fd = open_private(path / OBS)
    os.close(fd)
    sha, warn = _git_sha()
    manifest = {"run_id": run_id, "scope": scope, "name": name, "date": date, "sealed": False, "files": {},
                "tool_versions": {"zs_aeo": __version__, "python": sys.version.split()[0]},
                "producer_git_sha": sha}
    if warn:
        manifest["warnings"] = [warn]
        print(f"warning: {warn}", file=sys.stderr)
    atomic_write(path / MANIFEST, _dump(manifest))
    return Run(path, base)


def verify(run_dir, base=None, require_sealed=True):
    """Re-hash a run against its manifest. Returns the list of mismatches (empty means intact)."""
    try:
        run = Run(run_dir, base)
        with run._locked(shared=True):
            m = _load_manifest(run.path)
            if require_sealed and not m["sealed"]:
                return ["run is not sealed"]
            inv = _inventory(run.path)
    except EvidenceError as e:
        return [str(e)]
    except OSError as e:
        return [f"cannot read run: {e.strerror}"]
    bad = []
    for rel, meta in sorted(m["files"].items()):
        got = inv.get(rel)
        if got is None:
            bad.append(f"{rel}: missing")
        elif got != (meta["sha256"], meta["bytes"]):
            bad.append(f"{rel}: hash or size mismatch")
    if m["sealed"]:
        for rel in sorted(set(inv) - set(m["files"])):
            bad.append(f"{rel}: not in manifest")
    return bad
