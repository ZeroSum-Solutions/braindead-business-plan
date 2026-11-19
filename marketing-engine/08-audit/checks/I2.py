"""I2 (PANEL): every required example (04-agents/judges/required-examples.json: script, email x2, aeo, digest, still x2, video x2) has a newest blind verdict
that this check recomputes from each judge's raw numbers: mean 4.4 or more, every dimension 4.0 or more, candidate strictly above the matched comparison and every
slop control, three families. A tie, a missing score or a missing verdict fails. Each ballot cites every dimension and one observation from the last third."""
import json
import re

from verify import checklib

B = "08-audit/acceptance-01/blind"
RUBRIC_TYPES = ("video", "still", "script", "email", "aeo")      # RUBRIC I2: every video, still, script, email and AEO example


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def verdict_ok(v):
    bad, fam = [], set()
    for jn, j in (v.get("judges") or {}).items():
        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
        others = [x for r, x in roles.items() if r != "candidate"]
        need = {"comparison", "slop-1", "slop-2", "slop-3"}
        if (_num(m) and len(dims) >= 6 and all(_num(x) for x in dims.values()) and m >= 4.4 and all(x >= 4.0 for x in dims.values())
                and set(roles) == need | {"candidate"} and all(_num(x) for x in roles.values()) and roles["candidate"] > max(others) and j.get("family")):
            fam.add(j.get("family"))
        else:
            bad.append(f"{jn}")
    return not bad and len(fam) >= 3, bad, fam


def run(ctx):
    parts = []
    from judge import core, panel, runs
    req = (ctx.json("04-agents/judges/required-examples.json", {}) or {}).get("required", {}) or {}
    summ = ctx.json(f"{B}/summary.json", {}) or {}
    short = [t for t in RUBRIC_TYPES if not (isinstance(req.get(t), list) and req.get(t))]
    parts.append(("the required-example list names at least one example of every rubric type (video, still, script, email, AEO)", not short, f"types with no example {short}; listed {sum(len(v) for v in req.values() if isinstance(v, list))}"))
    try:
        registry = panel.load_registry()
        mod_ok = runs.modality_ok_map(runs.modality_doc(), registry)
    except Exception as e:
        registry, mod_ok = None, None
        parts.append(("the judge registry and modality probe load", False, f"{type(e).__name__}: {str(e)[:80]}"))
    for kind, ids in req.items():
        for ex in ids:
            vs = []
            for p in ctx.path(f"{B}/{kind}").glob("*/verdict.json") if ctx.path(f"{B}/{kind}").is_dir() else []:
                sub = p.parent.name
                if re.fullmatch(re.escape(ex) + r"(?:-r\d+)?", sub):
                    vs.append((sub, ctx.json(ctx.rel(p), {}) or {}, p))
            vs.sort(key=lambda x: x[1].get("checked_at", ""))
            if not vs:
                parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families)", False, "no verdict.json: not judged yet"))
                continue
            sub, v, p = vs[-1]
            pack = p.parent / "pack"
            # recompute from bytes: the pass rule run here on the pack (ledger, lock MACs, ballots against locks, the
            # candidate source re-hashed, means and roles from the ballots); only on an opened key, so nothing is written
            opened = (pack / "sealed" / "key.opened.json").is_file() and any(e.get("event") == "open" for e in _ledger(core, pack))
            res, why = {}, ""
            if not opened:
                why = "the key of this pack is not opened (verdicts not locked)"
            elif registry is not None:
                try:
                    ptype = core.load_pack(pack)["type"]
                    act, _ = runs.active_judges(ptype, registry)
                    res = core.check_pack(pack, active={ptype: sorted(act)}, modality_ok=mod_ok, registry=registry)
                except Exception as e:
                    why = f"cannot recompute: {type(e).__name__}: {str(e)[:80]}"
            ok, bad, fam = verdict_ok(res) if res else (False, [], set())
            ok = ok and bool(res.get("passed")) and res.get("candidate_sha256") == v.get("candidate_sha256") and res.get("pack_id") == v.get("pack_id")
            ballots = sorted((pack / "ballots").glob("*.json")) if (pack / "ballots").is_dir() else []
            cite_bad = []
            for b in ballots:
                try:
                    bj = json.loads(b.read_text())
                except ValueError:
                    cite_bad.append(f"{b.stem} unreadable")
                    continue
                items = bj.get("items") or {}
                if len(items) != len(core.ROLES_PACK):
                    cite_bad.append(f"{b.stem}: {len(items)} items, not {len(core.ROLES_PACK)}")
                for lab, it in items.items():
                    if not (isinstance(it.get("last_third"), str) and it["last_third"].strip()) or it.get("last_third_at") in (None, ""):
                        cite_bad.append(f"{b.stem}/{lab} no last-third observation")
                    cites = it.get("cites") or {}
                    for d in core.DIMENSIONS:
                        c = cites.get(d)
                        if not isinstance(c, dict) or c.get("at") in (None, "") or not (isinstance(c.get("note"), str) and c["note"].strip()):
                            cite_bad.append(f"{b.stem}/{lab}/{d}")
            failures = (res.get("failures") or [])[:2] if res else []
            parts.append((f"{kind}/{ex}: newest blind verdict passes when this check recomputes it from the pack (mean 4.4+, dimensions 4.0+, candidate strictly above comparison and all three slop controls, three families, candidate bytes unchanged) and every ballot cites each of the six dimensions plus one last-third observation",
                          ok and not cite_bad and bool(ballots), f"{sub}: {why or 'recomputed'}; failures {failures}; judges failing {bad}; families passing {sorted(f for f in fam if f)}; citation gaps {cite_bad[:2]}; ballots {len(ballots)}"))
    parts.append(("summary.json agrees: i2_all_types_pass is true", summ.get("i2_all_types_pass") is True, f"recorded {summ.get('i2_all_types_pass')}"))
    return ctx.all_of(parts)


def _ledger(core, pack):
    try:
        return core.ledger_read(pack)
    except Exception:
        return []
