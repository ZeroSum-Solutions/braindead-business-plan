"""Fix sprint tooling on top of tools/aeo (ZAB-113). Reads tools/aeo output and reuses its fetcher; changes nothing there."""
import os
import sys

_AEO = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "aeo")
if _AEO not in sys.path:   # tools/aeo's zs_aeo package sits next to this tool
    sys.path.insert(0, _AEO)
