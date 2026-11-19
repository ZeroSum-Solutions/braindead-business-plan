"""Compare two runs or a run against a baseline: per-engine counts side by side, rescored with the same strict logic."""
from .citation import score_answer


def rescore(rows, brand):
    out = []
    for r in rows:
        s = score_answer(r.get("text", ""), brand, r.get("source_links") or r.get("links"))
        out.append({**r, **s})
    return out


def table(old_rows, new_rows, brand):
    from .track import summarize
    a, b = summarize(rescore(old_rows, brand)), summarize(rescore(new_rows, brand))
    lines = ["| Engine | Run | Category visible | Branded visible | Brand mention (all) | Citation (all) | Denial (all) |", "|---|---|---|---|---|---|---|"]
    for tag, s in (("baseline", a), ("new", b)):
        for e, d in s.items():
            lines.append(f"| {e} | {tag} | {d['category']['visible']}/{d['category']['n']} | {d['branded']['visible']}/{d['branded']['n']} | "
                         f"{d['all']['brand_mention']}/{d['all']['n']} | {d['all']['citation']}/{d['all']['n']} | {d['all']['denial']}/{d['all']['n']} |")
    return "\n".join(lines)
