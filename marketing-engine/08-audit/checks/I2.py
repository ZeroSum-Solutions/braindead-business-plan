"""I2 (PANEL): every required example (04-agents/judges/required-examples.json: script, email x2, aeo, digest, still x2, video x2) has a newest blind verdict
that this check recomputes from each judge's raw numbers: mean 4.4 or more, every dimension 4.0 or more, candidate strictly above the matched comparison and every
slop control, three families. A tie, a missing score or a missing verdict fails. Each ballot cites every dimension and one observation from the last third."""
import json
import re

from verify import checklib

B = "08-audit/acceptance-01/blind"
RUBRIC_TYPES = ("video", "still", "script", "email", "aeo")      # RUBRIC I2: every video, still, script, email and AEO example
# The examples RUBRIC I2 names, kept here so deleting an entry from the editable 04-agents/judges/required-examples.json
# cannot excuse it. Each maps to the place in the shipped outputs its judged candidate must come from.
O = "07-outputs/acceptance-01"
MIN_REQUIRED = {"script": {"day1-who-we-are": r"week/day-01\.md"},
                "email": {"email-warm": r"email/warm\.eml", "email-cold": r"email/cold\.eml"},
                "aeo": {"aeo-page": r"aeo/pages/[a-z0-9-]+(?:/index\.html)?"}, "digest": {"digest-2026-W47": r"intel/digest\.md"},
                "still": {"carousel": r"stills/slide-0[1-6]\.png", "covers": r"stills/cover-0[1-3]\.png"},
                "video": {"day01-video": r"day01/v\d+/final-9x16\.mp4", "product-film": r"product/film-(?:16x9|1x1)\.mp4"}}
# a judged candidate must be exactly one of these shipped files (a full match, so a sibling such as week/day-01.md.bak or
# stills-other/x.png never binds), and the two still examples cannot share a file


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
    B = f"08-audit/{ctx.shared.acceptance}/blind"          # the selected run's verdicts and outputs, never a fixed run
    O = f"07-outputs/{ctx.shared.acceptance}"
    req = (ctx.json("04-agents/judges/required-examples.json", {}) or {}).get("required", {}) or {}
    for k, exs in MIN_REQUIRED.items():
        listed = req.get(k) if isinstance(req.get(k), list) else []
        req[k] = list(listed) + [e for e in exs if e not in listed]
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
            for d in ctx.path(f"{B}/{kind}").iterdir() if ctx.path(f"{B}/{kind}").is_dir() else []:
                m = re.fullmatch(re.escape(ex) + r"(?:-r(\d+))?", d.name)
                if m and d.is_dir():
                    p = d / "verdict.json"
                    vs.append((int(m.group(1) or 0), d.name, (ctx.json(ctx.rel(p), {}) or {}) if p.is_file() else {}, p))
            # the newest revision is the highest -rN number (the base folder is 0), not the latest editable timestamp; a newer
            # revision that has no verdict.json is the newest and fails
            vs.sort(key=lambda x: x[0])
            vs = [(x[1], x[2], x[3]) for x in vs]
            if vs and not vs[-1][2]:
                parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families)", False, f"{vs[-1][0]} has no verdict.json: not judged yet"))
                continue
            if not vs:
                parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families)", False, "no verdict.json: not judged yet"))
                continue
            sub, v, p = vs[-1]
            pack = p.parent / "pack"
            # recompute from bytes: the pass rule run here on the pack (ledger, lock MACs, ballots against locks, the
            # candidate source re-hashed, means and roles from the ballots); only on an opened key, so nothing is written
            opened = (pack / "sealed" / "key.opened.json").is_file() and any(e.get("event") == "open" for e in _ledger(core, pack))
            res, why, act = {}, "", []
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
            # bind the pack to this example: the pack's type is the example's kind, and its candidate is a file or folder of the
            # shipped deliverable named for this example whose bytes today equal what the panel judged
            bound = ""
            try:
                key = ctx.json(ctx.rel(pack / "sealed" / "key.opened.json"), {}) or {}
                src = str(((key.get("items") or {}).get("candidate") or {}).get("source_path") or "")
                want = (MIN_REQUIRED.get(kind) or {}).get(ex)
                prefix = f"{O}/"
                if core.load_pack(pack).get("type") != kind:
                    bound = f"pack type {core.load_pack(pack).get('type')!r} is not {kind!r}"
                elif not want:
                    bound = f"{ex} has no shipped-candidate rule in this check"
                elif not (src.startswith(prefix) and re.fullmatch(want, src[len(prefix):])):
                    bound = f"candidate {src or '?'} is not the shipped {want}"
                elif set(res.get("judges") or {}) != set(act):
                    bound = f"the pack was judged by {sorted(res.get('judges') or {})}, not every active judge {sorted(act)}"
                elif not src or ".." in src.split("/") or src.startswith("/"):
                    bound = "the pack names no shipped candidate"
                else:
                    now = checklib._asset_digest(ctx, core, src)
                    if not now or now != res.get("candidate_sha256"):
                        bound = f"the shipped bytes of {src} changed since the panel judged them"
            except Exception as e:
                bound = f"cannot bind the pack to the shipped file: {type(e).__name__}"
            ok = ok and not bound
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
                          ok and not cite_bad and bool(ballots), f"{sub}: {why or 'recomputed'}; failures {failures}; judges failing {bad}; families passing {sorted(f for f in fam if f)}; citation gaps {cite_bad[:2]}; ballots {len(ballots)}{'; ' + bound if bound else ''}"))
    parts.append(("summary.json agrees: i2_all_types_pass is true", summ.get("i2_all_types_pass") is True, f"recorded {summ.get('i2_all_types_pass')}"))
    return ctx.all_of(parts)


def _ledger(core, pack):
    try:
        return core.ledger_read(pack)
    except Exception:
        return []
