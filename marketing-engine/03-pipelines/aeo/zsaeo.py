"""Loader for the shared AEO scorer in tools/aeo (zs_aeo) and the 2026-11-19 baseline files.

Reuses `zs_aeo.citation` (strict hostname match: an email or a look-alike host never counts). Bytecode is
not written into tools/aeo, which is a tracked folder outside this pipeline.
"""
from __future__ import annotations

import importlib
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace

from _lib import paths

BASELINE_DATE = "2026-11-19"
UI_ENGINES = {"google_ai_mode": "raw-google-ai-mode", "perplexity": "raw-perplexity-free-ui"}


def tools_dir() -> Path:
    env = os.environ.get("ZS_AEO_TOOLS")
    return Path(env).resolve() if env else paths.engine_root().parent / "tools" / "aeo"


def baseline_dir() -> Path:
    env = os.environ.get("ZS_AEO_BASELINE")
    return Path(env).resolve() if env else paths.engine_root().parent / "research" / "07-aeo-baseline"


def load() -> SimpleNamespace:
    """Import zs_aeo (idempotent) and return its modules as attributes."""
    t = tools_dir()
    if not (t / "zs_aeo").is_dir():
        raise FileNotFoundError(f"zs_aeo not found under {t}; set ZS_AEO_TOOLS")
    if str(t) not in sys.path:
        sys.path.insert(0, str(t))
    old = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        mods = {n: importlib.import_module(f"zs_aeo.{n}") for n in ("brand", "citation", "engines", "track", "uiimport")}
    finally:
        sys.dont_write_bytecode = old
    return SimpleNamespace(**mods)


def brand(zs: SimpleNamespace | None = None):
    zs = zs or load()
    return zs.brand.load_brand(str(tools_dir() / "configs" / "zerosumsolutions.json"))


def prompts() -> dict[int, dict]:
    raw = json.loads((baseline_dir() / "prompts.json").read_text(encoding="utf-8"))
    return {int(p["id"]): {**p, "id": int(p["id"])} for p in raw}


def raw_ui(engine: str) -> tuple[Path, list[dict]]:
    f = baseline_dir() / f"{UI_ENGINES[engine]}-{BASELINE_DATE}.json"
    data = json.loads(f.read_text(encoding="utf-8"))
    rows = data["results"]
    for r in rows:
        r["id"] = int(r["id"])
    return f, rows


def raw_llm() -> tuple[Path, list[dict]]:
    f = baseline_dir() / f"raw-llm-isolated-{BASELINE_DATE}.json"
    data = json.loads(f.read_text(encoding="utf-8"))
    rows = data["results"]
    for r in rows:
        r["id"] = int(r["id"])
    return f, rows
