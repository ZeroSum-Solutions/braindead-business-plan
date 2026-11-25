"""Pick which prompts get a page (SPEC 3.4 P7: gaps first, prompt 17 is the first page).

Gap = number of baseline engines (of six) that do not show the brand for that prompt. A prompt is a
candidate only when a public page supports an answer (evidence strength above 0) and it is not a price
question or a "best/top" ranking question (we may not promise a ranking or state a price).
Ranking: gap + strength, ties by lower prompt id. Prompt 17 is forced first.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from . import zsaeo

MAP_FILE = Path(__file__).with_name("evidence-map.json")
ENGINES = ("chatgpt", "claude", "claude_web", "gemini", "google_ai_mode", "perplexity")


def visibility_matrix() -> dict[int, dict[str, bool]]:
    """prompt id -> engine -> visible (strict rescoring of every baseline answer)."""
    zs = zsaeo.load()
    brand = zsaeo.brand(zs)
    m: dict[int, dict[str, bool]] = {}
    _, llm = zsaeo.raw_llm()
    for r in llm:
        s = zs.citation.score_answer(r["text"], brand, None)
        m.setdefault(r["id"], {})[r["engine"]] = bool(s["visible"])
    for eng in zsaeo.UI_ENGINES:
        _, raw = zsaeo.raw_ui(eng)
        for u in zs.uiimport.load_ui_rows(eng, raw):
            if not u["complete"]:
                continue
            s = zs.citation.score_answer(u["text"], brand, u["links"])
            m.setdefault(u["id"], {})[eng] = bool(s["visible"])
    return m


def rank(matrix: dict[int, dict[str, bool]] | None = None, emap: dict | None = None) -> dict:
    matrix = matrix if matrix is not None else visibility_matrix()
    emap = emap or json.loads(MAP_FILE.read_text(encoding="utf-8"))
    prompts = zsaeo.prompts()
    pats = {k: re.compile(v, re.I) for k, v in emap["excluded_patterns"].items()}
    rows = []
    for pid, p in sorted(prompts.items()):
        if p["type"] != "category":
            continue
        seen = [e for e in ENGINES if matrix.get(pid, {}).get(e)]
        unobserved = [e for e in ENGINES if e not in matrix.get(pid, {})]
        gap = len(ENGINES) - len(seen) - len(unobserved)          # engines observed where we are not shown
        ev = emap["prompts"].get(str(pid), {"strength": 0, "pages": []})
        why_not = [k for k, rx in pats.items() if rx.search(p["q"])]
        if ev["strength"] == 0:
            why_not.append("no public page supports an answer")
        rows.append({"prompt_id": pid, "q": p["q"], "visible_on": seen, "unobserved": unobserved, "gap": gap,
                     "evidence_strength": ev["strength"], "evidence_pages": ev["pages"],
                     "score": gap + ev["strength"], "eligible": not why_not, "excluded_because": why_not})
    elig = sorted((r for r in rows if r["eligible"] and r["prompt_id"] != emap["forced_first"]),
                  key=lambda r: (-r["score"], r["prompt_id"]))
    forced = next(r for r in rows if r["prompt_id"] == emap["forced_first"])
    picks = [dict(forced, reason="forced first page (SPEC 3.4 P7)")] + [dict(r, reason="highest gap plus evidence among eligible prompts") for r in elig[:2]]
    return {"engines": list(ENGINES), "ranked": sorted(rows, key=lambda r: (-r["score"], r["prompt_id"])), "picks": picks}
