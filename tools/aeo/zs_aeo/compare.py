"""Compare two runs or a run against a baseline: per-engine counts side by side, rescored with the same strict logic."""
from .citation import score_answer


def rescore(rows, brand):
    """Rescore with the current scorer. A UI row (model "ui") without saved source links is flagged
    `missing_source_links`, because its citations cannot be reproduced from the text alone."""
    out = []
    for r in rows:
        links = r.get("source_links") if "source_links" in r else r.get("links")
        s = score_answer(r.get("text", ""), brand, links, branded=r.get("type") == "branded")
        extra = {"missing_source_links": True} if r.get("model") == "ui" and links is None else {}
        out.append({**r, **s, **extra})
    return out


def table(old_rows, new_rows, brand):
    from .track import summarize
    a, b = summarize(rescore(old_rows, brand)), summarize(rescore(new_rows, brand))
    lines = ["| Engine | Run | Category visible | Branded visible | Brand mention (all) | Citation (all) | Denial (all) |", "|---|---|---|---|---|---|---|"]
    for tag, s in (("baseline", a), ("new", b)):
        for e, d in s.items():
            lines.append(f"| {e} | {tag} | {d['category']['visible']}/{d['category']['n']} | {d['branded']['visible']}/{d['branded']['n']} | "
                         f"{d['all']['brand_mention']}/{d['all']['n']} | {d['all']['citation']}/{d['all']['n']} | {d['all']['denial']}/{d['all']['n']} |")
    missing = sum(1 for r in rescore(old_rows, brand) + rescore(new_rows, brand) if r.get("missing_source_links"))
    if missing:
        lines.append(f"\nWarning: {missing} UI rows have no saved source links; their citations are undercounted. Re-run import-ui.")
    return "\n".join(lines)
