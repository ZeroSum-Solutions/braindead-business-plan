"""Parse answers copied from web UIs in EGO Lite (Perplexity free, Google AI Mode).

Page text holds navigation, banners, related questions and a sources block. Only the answer is scored.
Page links are matched by exact hostname. See ego/*.mjs for the capture scripts.
"""
import re


def perplexity_answer(page_text: str):
    """Answer = text after the 'Finished' marker up to the sources or related block. Returns (text, complete)."""
    i = page_text.find("\nFinished")
    if i < 0:
        return "", False  # no answer boundary: fail closed
    body = page_text[i + len("\nFinished"):]
    body = re.sub(r"^\s*\d+s\n", "", body)
    cut = len(body)
    for pat in (r"^\d+ sources?$", r"^Sources$", r"^Ask a follow-up", r"^Related$"):
        m = re.search(pat, body, re.M)
        if m:
            cut = min(cut, m.start())
    return body[:cut].strip(), True


def google_ai_mode_answer(page_text: str):
    m = re.search(r"^AI Mode reply for .*$", page_text, re.M)
    if not m:
        return "", False
    body = page_text[m.end():]
    for pat in (r"^Try without personalization$", r"^Skip to previous prompt$", r"^AI Mode response is ready$"):
        c = re.search(pat, body, re.M)
        if c:
            body = body[:c.start()]
    return body.strip(), True


PARSERS = {"perplexity": perplexity_answer, "google_ai_mode": google_ai_mode_answer}


def load_ui_rows(engine: str, rows: list):
    """rows: [{id, q, text|answer, links}] -> [{id, q, text, links, complete}]."""
    parse = PARSERS[engine]
    out = []
    for r in rows:
        if "answer" in r:
            text, ok = r["answer"], r.get("complete", True)
        else:
            text, ok = parse(r.get("text", ""))
        out.append({"id": r["id"], "q": r["q"], "text": text, "links": r.get("links", []), "complete": ok})
    return out
