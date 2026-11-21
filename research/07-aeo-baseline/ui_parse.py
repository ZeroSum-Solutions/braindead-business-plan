#!/usr/bin/env python3
"""Parse and score answers copied from web UIs in EGO Lite (Perplexity free, Google AI Mode).
Since audit 2 (2026-11-19) a thin wrapper over tools/aeo/zs_aeo/uiimport.py and the shared scorer."""
import _shared  # noqa: F401
from zs_aeo.uiimport import google_ai_mode_answer, perplexity_answer  # noqa: F401
from citation import host_matches, hostname_of, score_answer


def score_ui(answer: str, links, complete: bool = True, branded: bool = False, captcha: bool = False):
    """Score a UI answer plus its source links. Fails closed on a CAPTCHA or an incomplete or empty capture."""
    links = list(links or [])
    if captcha or not complete or not (answer or "").strip():
        s = score_answer("")
        s.update({"error": "captcha" if captcha else "incomplete capture: no answer", "complete": False,
                  "source_links": 0, "source_links_ours": [], "source_hosts": []})
        return s
    s = score_answer(answer, links, branded=branded)
    s["source_links"] = len(links)
    s["source_links_ours"] = sorted({u for u in links if host_matches(hostname_of(u))})
    s["source_hosts"] = sorted({h for h in map(hostname_of, links) if h})
    s["complete"] = True
    return s
