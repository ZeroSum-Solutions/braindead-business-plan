"""Path setup: the baseline scripts use the shared scorer and parsers in tools/aeo (one copy, no drift)."""
import os
import sys

TOOLS_AEO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "aeo"))
if TOOLS_AEO not in sys.path:
    sys.path.insert(0, TOOLS_AEO)

from zs_aeo.brand import load_brand  # noqa: E402

BRAND = load_brand(os.path.join(TOOLS_AEO, "configs", "zerosumsolutions.json"))
