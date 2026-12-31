"""Accessibility (WCAG 2.2 AA) audit and fix kit. Reuses tools/aeo's fetcher."""
import os
import sys

_AEO = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "aeo")
if _AEO not in sys.path:   # tools/aeo's zs_aeo package (SSRF-guarded fetcher) sits next to this tool
    sys.path.insert(0, _AEO)
