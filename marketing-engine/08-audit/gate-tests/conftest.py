"""pytest setup for the gate tests: put 03-pipelines and this folder on sys.path, keep the engine root clean."""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINE = HERE.parents[1]
for p in (ENGINE / "03-pipelines", HERE):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

os.environ.pop("ZS_ENGINE_ROOT", None)
