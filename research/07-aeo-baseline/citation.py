#!/usr/bin/env python3
"""Strict citation and mention scoring (ZAB-6). Since audit 2 (2026-11-19) this is a thin wrapper over the
shared scorer in tools/aeo/zs_aeo/citation.py, so the baseline and the tool cannot drift apart.
See that module for the rules (denials, echoes, lookalike hosts, root echoes after a denial)."""
import _shared
from zs_aeo import citation as _c

DOMAIN = _shared.BRAND.domain
EMAIL, URL, DENIAL = _c.EMAIL, _c.URL, _c.DENIAL
extract_urls, hostname_of, strip_emails, split_sentences = _c.extract_urls, _c.hostname_of, _c.strip_emails, _c.split_sentences


def host_matches(host: str, domain: str = DOMAIN) -> bool:
    return _c.host_matches(host, domain)


def score_answer(text: str, links=None, branded: bool = False) -> dict:
    """Score one answer (the answer text only, never the prompt) for the configured brand."""
    return _c.score_answer(text, _shared.BRAND, links, branded=branded)
