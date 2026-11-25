"""Engine root and folder map (SPEC 9). Override the root with ZS_ENGINE_ROOT (tests do)."""
from __future__ import annotations

import os
import sys
from pathlib import Path

_THIS = Path(__file__).resolve()
DEFAULT_ROOT = _THIS.parents[2]  # .../marketing-engine

FOLDERS = (
    "bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates",
    "07-outputs", "08-audit", "data", "assets",
)


def engine_root() -> Path:
    override = os.environ.get("ZS_ENGINE_ROOT")
    return Path(override).resolve() if override else DEFAULT_ROOT


def pipelines_dir(root: Path | None = None) -> Path:
    return (root or engine_root()) / "03-pipelines"


def data_dir(root: Path | None = None) -> Path:
    return (root or engine_root()) / "data"


def bootstrap() -> Path:
    """Put 03-pipelines on sys.path so `import _lib` works from any script. Returns the root."""
    p = str(_THIS.parents[1])
    if p not in sys.path:
        sys.path.insert(0, p)
    return engine_root()


def rel_to_root(path: str | Path, root: Path | None = None) -> str:
    root = root or engine_root()
    p = Path(path)
    try:
        return p.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return p.as_posix()
