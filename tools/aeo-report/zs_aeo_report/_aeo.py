"""The one place that puts tools/aeo on sys.path (the tools/aeo-fix pattern: zs_aeo is imported by path, not installed)."""
import os
import sys

AEO_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "aeo")
if AEO_DIR not in sys.path:
    sys.path.insert(0, AEO_DIR)

from zs_aeo import __version__ as AEO_VERSION  # noqa: E402,F401
from zs_aeo import contract, evidence, google, track, uiimport  # noqa: E402,F401
from zs_aeo.brand import Brand  # noqa: E402,F401
