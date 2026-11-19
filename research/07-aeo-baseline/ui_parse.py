#!/usr/bin/env python3
"""Parse and score answers copied from web UIs in EGO Lite (Perplexity free, Google AI Mode).

The raw page text holds navigation, cookie banners, related questions and "Sources" blocks. Scoring
the whole page would count the prompt echo, the sidebar history and the related-question chips as
answer text. This module cuts the page down to the answer, then scores it with citation.py.
Links from the page are matched by exact hostname (citation.host_matches).
"""
import re
from citation import score_answer, host_matches, hostname_of


def perplexity_answer(page_text: str):
    """Return (answer_text, complete). Answer = text after 'Finished' up to the sources or related block."""
    t = page_text
    i = t.find("\nFinished")
    body = t[i + len("\nFinished"):] if i >= 0 else t
    body = re.sub(r"^\s*\d+s\n", "", body)
    cut = len(body)
    for pat in (r"^\d+ sources?$", r"^Sources$", r"^Ask a follow-up", r"^Related$"):
        m = re.search(pat, body, re.M)
        if m:
            cut = min(cut, m.start())
    body = body[:cut].strip()
    complete = i >= 0  # the 'Finished' marker; spinner glyphs can stay on screen after the answer ends
    return body, complete


def google_ai_mode_answer(page_text: str):
    """Answer = text after the 'AI Mode reply for ...' line, before the source cards."""
    m = re.search(r"^AI Mode reply for .*$", page_text, re.M)
    body = page_text[m.end():] if m else page_text
    for pat in (r"^Try without personalization$", r"^Skip to previous prompt$", r"^AI Mode response is ready$"):
        c = re.search(pat, body, re.M)
        if c:
            body = body[:c.start()]
    return body.strip(), bool(m)


def score_ui(answer: str, links, complete: bool = True):
    s = score_answer(answer)
    link_hosts = [hostname_of(u) for u in links]
    ours = sorted({u for u in links if host_matches(hostname_of(u))})
    s["source_links"] = len(links)
    s["source_links_ours"] = ours
    s["citation"] = s["citation"] or bool(ours)
    s["visible"] = s["visible"] or bool(ours)
    s["complete"] = complete
    s["source_hosts"] = sorted({h for h in link_hosts if h})
    return s
