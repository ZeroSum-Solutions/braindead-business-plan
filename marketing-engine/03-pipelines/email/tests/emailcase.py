"""Shared bootstrap for the email tests.

The pipeline folder is named `email`, so it is loaded as the package `zsemail` (see cli.py `_pkg`).
"""
from __future__ import annotations

import importlib
import importlib.machinery
import importlib.util
import json
import sys
from pathlib import Path

from _lib import paths

HERE = Path(__file__).resolve().parent.parent
REAL_ROOT = paths.DEFAULT_ROOT
OUT = REAL_ROOT / "07-outputs" / "acceptance-01" / "email"


def pkg():
    if "zsemail" not in sys.modules:
        spec = importlib.machinery.ModuleSpec("zsemail", None, is_package=True)
        spec.submodule_search_locations = [str(HERE)]
        sys.modules["zsemail"] = importlib.util.module_from_spec(spec)
    return sys.modules["zsemail"]


def mod(name: str):
    pkg()
    return importlib.import_module(f"zsemail.{name}")


def sources() -> dict:
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((OUT / "src").glob("*.json"))}
