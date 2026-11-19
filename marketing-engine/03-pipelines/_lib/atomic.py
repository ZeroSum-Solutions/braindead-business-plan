"""Staged writes: write to a temp file in the same folder, fsync, then rename (SPEC 4.4)."""
from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any, Callable

from .hashing import sha256_file


class VerifyError(Exception):
    """A staged file failed its decode or checksum check; the destination is untouched."""


def fsync_dir(directory: Path) -> None:
    try:
        fd = os.open(directory, os.O_RDONLY)
    except OSError:
        return
    try:
        os.fsync(fd)
    except OSError:
        pass
    finally:
        os.close(fd)


def atomic_write_bytes(path: str | Path, data: bytes) -> Path:
    dest = Path(path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=f".{dest.name}.", suffix=".tmp", dir=dest.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, dest)
    except BaseException:
        try:
            os.unlink(tmp)
        except FileNotFoundError:
            pass
        raise
    fsync_dir(dest.parent)
    return dest


def atomic_write_text(path: str | Path, text: str) -> Path:
    return atomic_write_bytes(path, text.encode("utf-8"))


def atomic_write_json(path: str | Path, obj: Any, *, indent: int = 2) -> Path:
    text = json.dumps(obj, indent=indent, sort_keys=True, ensure_ascii=False) + "\n"
    return atomic_write_text(path, text)


def publish(staged: str | Path, dest: str | Path, *, expect_sha256: str | None = None,
            decode: Callable[[Path], None] | None = None) -> Path:
    """Move a staged file into place only after checksum and decode checks pass.

    `decode` raises on a bad file (for example an ffprobe call). On failure the staged file is
    left where it is for inspection and the destination keeps its prior artifact.
    """
    staged_p, dest_p = Path(staged), Path(dest)
    if not staged_p.is_file() or staged_p.stat().st_size == 0:
        raise VerifyError(f"staged file missing or empty: {staged_p}")
    if expect_sha256 is not None and sha256_file(staged_p) != expect_sha256:
        raise VerifyError(f"checksum mismatch for {staged_p}")
    if decode is not None:
        try:
            decode(staged_p)
        except Exception as exc:  # noqa: BLE001 - any decode failure blocks publish
            raise VerifyError(f"decode failed for {staged_p}: {exc}") from exc
    dest_p.parent.mkdir(parents=True, exist_ok=True)
    os.replace(staged_p, dest_p)
    fsync_dir(dest_p.parent)
    return dest_p
