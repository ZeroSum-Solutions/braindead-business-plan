#!/usr/bin/env python3
"""Page checks (ZAB-6). Since audit 2 (2026-11-19) a re-export of tools/aeo/zs_aeo/htmlparse.py."""
import _shared  # noqa: F401
from zs_aeo.htmlparse import *  # noqa: F401,F403
from zs_aeo.htmlparse import analyze_page, parse_jsonld  # noqa: F401
