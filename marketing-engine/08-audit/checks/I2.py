"""I2 (PANEL): every required, judged and shipped example has a newest blind verdict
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
                "aeo": {"aeo-page": r"aeo/(?:page\.md|answer\.html|pages/[a-z0-9-]+(?:/index\.html)?)"}, "digest": {"digest-2026-W47": r"intel/digest\.md"},
                "still": {"carousel": r"stills/slide-0[1-6]\.png", "covers": r"stills/cover-0[1-3]\.png"},
                "video": {"day01-video": r"day01/(?:v\d+/)?final-9x16\.mp4", "product-film": r"product/(?:v\d+/)?film-(?:16x9|1x1)\.mp4"}}
SHIPPED = {"script": r"week/(?:[^/]+/)*[^/]+\.(?i:md|txt)", "email": r"email/(?:[^/]+/)*[^/]+\.(?i:eml|html?|md|txt)",
           "aeo": r"aeo/(?:[^/]+/)*(?:[^/]+\.(?i:html?|md|txt)|[^/.]+)", "digest": r"intel/digest\.md",
           "still": r".+\.(?i:png|jpe?g|webp|gif|svg|avif|bmp|tiff?|heic)",
           "video": r".+\.(?i:mp4|mov|webm|m4v|mkv)"}
MODALITIES = {k: {"frames", "video"} if k == "video" else {"frames"} if k == "still" else {"text"} for k in SHIPPED}


def _internal(rel):
    return (any(p.startswith((".", "_")) for p in rel.split("/"))
            or re.match(r"(?:stills/(?:source|readback)|email/(?:src|bad|evidence)|aeo/(?:preview|site-fixes|evidence)"
                        r"|(?:day\d+|product)/(?:v\d+/)?(?:capture|jev-frames|seeded)"
                        r"|(?:stills|week|email|aeo|day\d+|product)/(?:v\d+/)?(?:tests?|fixtures?))/", rel)
            or re.fullmatch(r"(?:[^/]+/)*(?:(?:original-)?proxy(?:-[^/]+)?|original-excerpts(?:-[^/]+)?)\.(?i:mp4|mov|webm|m4v|mkv)", rel)
            or re.fullmatch(r"day\d+/(?:v\d+/)?proof-shot\.png", rel)
            or re.fullmatch(r"week/(?:batch|brief(?:-[^/]+)?)\.(?i:md|txt)", rel)
            or re.fullmatch(r"aeo/(?:[^/]+/)*(?:claims|evidence)\.(?i:md|txt)", rel))


def _rule(kind, example):
    pinned = MIN_REQUIRED.get(kind, {}).get(example)
    day = re.fullmatch(r"day(\d+)(?:-[a-z0-9-]+)?", example) if kind == "script" else None
    return pinned or (re.escape(f"week/day-{int(day[1]):02d}.md") if day else
                      SHIPPED["aeo"] + r"|aeo/pages/[a-z0-9-]+" if kind == "aeo" else SHIPPED.get(kind))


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


def _paired(key, kind, example, src, pairings):
    items = key.get("items") or {}
    want = {"type": kind, "example_id": example, "candidate_source_path": src,
            "candidate_sha256": (items.get("candidate") or {}).get("source_sha256"),
            "brief_sha256": key.get("brief_sha256"),
            "comparison_sha256": (items.get("comparison") or {}).get("source_sha256")}
    hashes = (want[k] for k in ("candidate_sha256", "brief_sha256", "comparison_sha256"))
    return (all(isinstance(h, str) and re.fullmatch(r"[0-9a-f]{64}", h) for h in hashes)
            and isinstance(pairings, list) and any(isinstance(p, dict) and all(p.get(k) == v for k, v in want.items()) for p in pairings))


def _carousel(ctx, pack, key, src, out, judges):
    from PIL import Image

    slides = [f"{out}/stills/slide-{i:02}.png" for i in range(1, 7)]
    frames = [f"frames/{i:03}.png" for i in range(1, 7)]
    shown = key["items"]["candidate"].get("shown") or {}
    labels = key.get("labels") or {}
    originals = sorted(p for p in ctx.path(src).iterdir() if p.is_file() and p.suffix.lower() in (".png", ".jpg", ".jpeg"))
    if (sorted(f for f in shown if f.startswith("frames/")) != frames or len(originals) != 6
            or not judges or set(labels) != set(judges)
            or any(not ctx.path(s).resolve().is_relative_to(ctx.path(out).resolve()) for s in slides)):
        return set()
    images = [originals]
    for judge in judges:
        candidate = [label for label, role in labels[judge].items() if role == "candidate"]
        if len(candidate) != 1:
            return set()
        paths = [pack / "judges" / judge / "items" / candidate[0] / f for f in frames]
        if any(ctx.sha(p) != shown[f] for p, f in zip(paths, frames)):
            return set()
        images.append(paths)
    for paths in images:
        for slide, path in zip(slides, paths):
            if not path.resolve().is_relative_to(ctx.root.resolve()):
                return set()
            ctx.sha(slide)
            with Image.open(ctx.path(slide)) as current, Image.open(path) as judged:
                if current.size != judged.size or current.convert("RGBA").tobytes() != judged.convert("RGBA").tobytes():
                    return set()
    return set(slides) | {f"{src}/{p.name}" for p in originals}


def _read_run(ctx, core, runs, d, kind, pairings, registry, mod_ok):
    pack = d / "pack"
    v = ctx.json(ctx.rel(d / "verdict.json"), {}) or {}
    pub = ctx.json(ctx.rel(pack / "pack.json"), {}) or {}
    key = ctx.json(ctx.rel(pack / "sealed/key.opened.json"), {}) or {}
    res, why, act = {}, "", []
    # The open-file/open-event precondition keeps check_pack read-only.
    opened = (pack / "sealed/key.opened.json").is_file() and any(e.get("event") == "open" for e in _ledger(core, pack))
    if not opened:
        why = "the key of this pack is not opened (verdicts not locked)"
    elif registry is not None:
        try:
            ptype = pub["type"]
            act, _ = runs.active_judges(ptype, registry)
            res = core.check_pack(pack, active={ptype: sorted(act)}, modality_ok=mod_ok, registry=registry)
        except Exception as e:
            why = f"cannot recompute: {type(e).__name__}: {str(e)[:80]}"
    candidate = (key.get("items") or {}).get("candidate") or {}
    subject = candidate.get("note") or pub.get("subject_id") or v.get("subject_id") or d.name
    identity = ""
    if not isinstance(subject, str) or not subject.strip():
        identity, subject = "invalid run subject", d.name
    default, revision = runs.example_of(subject)
    ex = pub.get("example_id", v.get("example_id", default))
    if not isinstance(ex, str) or not ex:
        identity, ex = "invalid example ID", default
    expected = {"subject_id": subject, "example_id": ex, "revision": revision}
    if any(k in doc and (doc[k] != value or (k == "revision" and type(doc[k]) is not int))
           for doc in (pub, v) for k, value in expected.items()):
        identity = "public and verdict identities must agree with the sealed subject and its numeric revision"
    if (not isinstance(candidate.get("note"), str) or not candidate["note"].strip() or not res.get("candidate_sha256")
            or any(t != kind for t in (key.get("type"), pub.get("type"), res.get("type")))
            or res.get("candidate_sha256") != candidate.get("source_sha256")
            or (v and (res.get("candidate_sha256") != v.get("candidate_sha256") or res.get("pack_id") != v.get("pack_id")))
            or ("pack_id" in pub and res.get("pack_id") != pub["pack_id"])):
        identity = identity or "run identity is not bound to the recomputed pack and sealed candidate subject"
    elif not _paired(key, kind, ex, candidate.get("source_path"), pairings):
        identity = identity or "no registered matched comparison binds this run to its example ID"
    return ex, revision, (v, key, pub, res, act, why, identity)


def run(ctx):
    parts = []
    from judge import core, panel, runs
    B = f"08-audit/{ctx.shared.acceptance}/blind"          # the selected run's verdicts and outputs, never a fixed run
    O = f"07-outputs/{ctx.shared.acceptance}"
    pairs = ctx.json("04-agents/judges/matched-comparisons.json", {}) or {}
    pairings = pairs.get("pairings") if isinstance(pairs, dict) else None
    req = (ctx.json("04-agents/judges/required-examples.json", {}) or {}).get("required", {}) or {}
    if not isinstance(req, dict) or any(not isinstance(v, list) or not all(isinstance(e, str) and e for e in v) for v in req.values()):
        return ctx.failed("required examples must map types to lists of nonempty example IDs")
    for k, exs in MIN_REQUIRED.items():
        req[k] = list(dict.fromkeys(req.get(k, []) + list(exs)))
    try:
        registry = panel.load_registry()
        mod_ok = runs.modality_ok_map(runs.modality_doc(), registry)
    except Exception as e:
        registry, mod_ok = None, None
        parts.append(("the judge registry and modality probe load", False, f"{type(e).__name__}: {str(e)[:80]}"))
    grouped = {}
    for kind in req:
        grouped[kind] = {}
        base = ctx.path(f"{B}/{kind}")
        for d in sorted(base.iterdir()) if base.is_dir() else []:
            if d.is_dir() and (not d.name.startswith("_") or (d / "verdict.json").is_file() or (d / "pack").is_dir()):
                ex, revision, evidence = _read_run(ctx, core, runs, d, kind, pairings, registry, mod_ok)
                grouped[kind].setdefault(ex, []).append((revision, d.name, evidence, d / "verdict.json"))
                if ex not in req[kind]:
                    req[kind].append(ex)
    shipped = {k: set() for k in SHIPPED}
    for p in ctx.path(O).rglob("*"):
        if p.is_symlink() and p.is_dir():
            parts.append(("shipped inventory contains no directory symlinks", False, f"{O}/{p.relative_to(ctx.path(O)).as_posix()}"))
        elif p.is_file():
            rel = p.relative_to(ctx.path(O)).as_posix()
            for kind, rule in SHIPPED.items():
                if not _internal(rel) and re.fullmatch(rule, rel):
                    shipped[kind].add(f"{O}/{rel}")
    covered = {k: set() for k in SHIPPED}
    summ = ctx.json(f"{B}/summary.json", {}) or {}
    short = [t for t in RUBRIC_TYPES if not (isinstance(req.get(t), list) and req.get(t))]
    parts.append(("the required-example list names at least one example of every rubric type (video, still, script, email, AEO)", not short, f"types with no example {short}; listed {sum(len(v) for v in req.values() if isinstance(v, list))}"))
    for kind, ids in req.items():
        for ex in ids:
            vs = grouped[kind].get(ex, [])
            if not vs:
                parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families)", False, "no verdict.json: not judged yet"))
                continue
            if len({v[0] for v in vs}) != len(vs):
                parts.append((f"{kind}/{ex}: newest blind verdict is unambiguous", False, f"duplicate numeric revisions: {[(v[0], v[1]) for v in vs]}"))
                continue
            _, sub, evidence, p = max(vs, key=lambda v: v[0])
            v, key, pub, res, act, why, identity = evidence
            if identity:
                parts.append((f"registered run identity: {kind}/{sub}", False, identity))
            if not v:
                parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families)", False, f"{sub} has no verdict.json: not judged yet"))
                continue
            pack = p.parent / "pack"
            why = why or identity
            ok, bad, fam = verdict_ok(res) if res else (False, [], set())
            ok = ok and not identity and bool(res.get("passed")) and res.get("candidate_sha256") == v.get("candidate_sha256") and res.get("pack_id") == v.get("pack_id")
            # bind the pack to this example: the pack's type is the example's kind, and its candidate is a file or folder of the
            # shipped deliverable named for this example whose bytes today equal what the panel judged
            bound, carousel_files = "", set()
            try:
                modality = key.get("modality")
                src = str(((key.get("items") or {}).get("candidate") or {}).get("source_path") or "")
                carousel = kind == "still" and ex == "carousel" and ctx.path(src).is_dir()
                want = _rule(kind, ex)
                prefix = f"{O}/"
                if any(t != kind for t in (key.get("type"), pub.get("type"), res.get("type"))):
                    bound = f"sealed, public and recomputed pack types must all be {kind!r}"
                elif modality not in MODALITIES.get(kind, set()) or pub.get("modality") != modality or res.get("modality") != modality:
                    bound = f"pack modality must be {sorted(MODALITIES.get(kind, set()))} for {kind}, consistent with sealed and recomputed evidence"
                elif not want:
                    bound = f"{ex} has no shipped-candidate rule in this check"
                elif not (carousel or (src.startswith(prefix) and not _internal(src[len(prefix):]) and re.fullmatch(want, src[len(prefix):]))):
                    bound = f"candidate {src or '?'} is not the shipped {want}"
                elif set(res.get("judges") or {}) != set(act):
                    bound = f"the pack was judged by {sorted(res.get('judges') or {})}, not every active judge {sorted(act)}"
                elif not src or ".." in src.split("/") or src.startswith("/"):
                    bound = "the pack names no shipped candidate"
                elif carousel and (not ctx.path(src).resolve().is_relative_to(ctx.root.resolve())
                                   or ctx.path(src).resolve().is_relative_to((ctx.root / "08-audit").resolve())):
                    bound = "the carousel source must resolve inside the repo and outside the audit tree"
                elif not carousel and not ctx.path(src).resolve().is_relative_to(ctx.path(O).resolve()):
                    bound = "the candidate resolves outside the shipped outputs"
                elif not _paired(key, kind, ex, src, pairings):
                    bound = "no registered matched comparison binds this candidate path, source hash and sealed brief hash to the judged comparison hash"
                else:
                    now = checklib._asset_digest(ctx, core, src)
                    if not now or now != res.get("candidate_sha256") or now != key["items"]["candidate"].get("source_sha256"):
                        bound = f"the shipped bytes of {src} changed since the panel judged them"
                    elif carousel:
                        carousel_files = _carousel(ctx, pack, key, src, O, act)
                        if not carousel_files:
                            bound = "the carousel frames do not match all six current shipped slides in order for every judge"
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
                if bj.get("modality") != key.get("modality") or (bj.get("inputs_consumed") or {}).get("modality") != key.get("modality"):
                    cite_bad.append(f"{b.stem}: ballot modality differs from sealed evidence")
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
            if ok and not cite_bad and ballots:
                covered[kind].update(carousel_files or {s for s in shipped[kind] if s == src or (ctx.path(src).is_dir() and s.startswith(src + "/"))})
    for kind, files in shipped.items():
        missing = sorted(files - covered[kind])
        parts.append((f"every shipped {kind} example has passing, byte-bound panel evidence", not missing, f"uncovered {missing}"))
    parts.append(("summary.json agrees: i2_all_types_pass is true", summ.get("i2_all_types_pass") is True, f"recorded {summ.get('i2_all_types_pass')}"))
    return ctx.all_of(parts)


def _ledger(core, pack):
    try:
        return core.ledger_read(pack)
    except Exception:
        return []
