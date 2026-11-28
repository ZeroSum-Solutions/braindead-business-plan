"""Parse answers copied from web UIs in EGO Lite (Perplexity free, Google AI Mode).

Page text holds navigation, banners, related questions and a sources block. Only the answer is scored.
Page links are matched by exact hostname. See ego/*.mjs for the capture scripts.
"""
import re

from . import google


def perplexity_answer(page_text: str, q: str = None):
    """Answer = text after a line that is exactly 'Finished' (after the prompt line when `q` is given), up to
    the sources or related block. A sidebar entry such as 'Finished goods automation' is not a boundary.
    Returns (text, complete)."""
    start = 0
    if q:
        hits = [m.end() for m in re.finditer(r"^" + re.escape(q.strip()) + r"\s*$", page_text, re.M)]
        if not hits:
            return "", False  # the page does not show this prompt: fail closed
        start = hits[-1]
    m = re.compile(r"^Finished\s*$", re.M).search(page_text, start)
    if not m:
        return "", False  # no answer boundary: fail closed
    body = page_text[m.end():]
    body = re.sub(r"^\s*\d+s\n", "", body)
    cut = len(body)
    for pat in (r"^\d+ sources?$", r"^Sources$", r"^Ask a follow-up", r"^Related$"):
        c = re.search(pat, body, re.M)
        if c:
            cut = min(cut, c.start())
    body = body[:cut].strip()
    return body, bool(body)


def google_ai_mode_answer(page_text: str, q: str = None):
    """Answer = text after the 'AI Mode reply for <q>' line, before the first footer marker."""
    m = re.search(r"^AI Mode reply for (.*)$", page_text, re.M)
    if not m:
        return "", False
    if q and " ".join(m.group(1).split()) != " ".join(q.split()):
        return "", False  # the reply is for another question
    body = page_text[m.end():]
    for pat in (r"^Try without personalization$", r"^Skip to previous prompt$", r"^AI Mode response is ready$"):
        c = re.search(pat, body, re.M)
        if c:
            body = body[:c.start()]
    body = body.strip()
    return body, bool(body)


def google_ai_overview_answer(page_text: str, q: str = None):
    """Page text alone cannot show that the Overview was fully expanded, that its block is bounded or that the page is
    not a CAPTCHA, so a text-only row never scores. Capture rows (with `state` and `html`) go through
    `zs_aeo.google.ai_overview`."""
    return "", False


PARSERS = {"perplexity": perplexity_answer, "google_ai_mode": google_ai_mode_answer,
           "google_ai_overview": google_ai_overview_answer}
GOOGLE_SURFACES = {"google_ai_overview": google.ai_overview, "google_ai_mode": google.ai_mode}


def load_ui_rows(engine: str, rows: list, base=None, cell=None):
    """rows: [{id, q, text|answer, links, captcha?}] -> [{id, q, text, links, complete, captcha}].
    A row is complete only with a found answer boundary, a non-empty answer and no CAPTCHA.

    Every Google-surface row that has a `state` is judged by `zs_aeo.google` (a row with no saved page is `incomplete`);
    only a row with no `state` (an EGO capture) takes the legacy text parser. `base` is the evidence run root that the
    row's `html` path is relative to. `cell` is the capture summary's cell (`raw["capture"]["cell"]`); None means unknown
    and the row is `incomplete`. Those rows also carry `surface_state` (answer | no_ai_overview | incomplete),
    `n_shown` and `reason`."""
    parse = PARSERS[engine]
    out = []
    for r in rows:
        if engine in GOOGLE_SURFACES and isinstance(r, dict) and "state" in r:
            g = GOOGLE_SURFACES[engine](r, base, cell)
            ok = g["state"] == "answer"
            out.append({"id": r["id"], "q": r.get("q", ""), "text": g["text"] if ok else "", "links": g["links"] if ok else [],
                        "complete": ok, "captcha": g["captcha"], "surface_state": g["state"], "n_shown": g["n_shown"] if ok else 0,
                        "reason": g["reason"]})
            continue
        if "answer" in r:
            text, ok = r["answer"] or "", bool(r.get("complete", True))
        else:
            text, ok = parse(r.get("text", ""), r.get("q"))
        captcha = bool(r.get("captcha"))
        ok = ok and bool(text.strip()) and not captcha
        out.append({"id": r["id"], "q": r.get("q", ""), "text": text if ok else "", "links": r.get("links", []) if ok else [],
                    "complete": ok, "captcha": captcha})
    return out
