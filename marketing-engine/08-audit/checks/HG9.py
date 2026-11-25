"""HG9 (CMD plus HUMAN): independent review done. Recompiles 08-audit/findings.jsonl from the review files and compares it with the file on
disk, checks every package's Sol review is a complete read-only gpt-6.1-sol session with the transcript bytes on record, finds no open BLOCK,
checks that each tracked BLOCK names a rubric row that exists, re-verifies the CODE gate for every check file and the verifier core, and
waits for Devin's record that he has read the findings. This check runs after every other check of the run."""
import json
import re

from verify import codegate, findings

CLOSED = frozenset(codegate.CLOSED) | {"closed-after-escalation"}
STATUSES = CLOSED | {"tracked", "open", "partial"}
NATIVE = re.compile(r"audit-(carbon|grok)-[A-Za-z0-9_-]+")


def _provenance(row, ledger, title):
    bases = [r for r in ledger if all(r.get(k) == row[k] for k in ("id", "package", "severity"))
             and findings._same_finding(str(r.get("title") or ""), row["title"])]
    if len(bases) != 1:
        return {}
    base, out = bases[0], {}
    file, loc = base.get("file"), findings._LOCATION.search(title)
    if isinstance(file, str) and not file.startswith("/") and ".." not in file.split("/") and loc \
            and (file == loc.group(1) or file.endswith("/" + loc.group(1))):
        out["file"] = file
    ids = base.get("finding_ids")
    if isinstance(ids, list) and ids and all(isinstance(i, str) and i.strip() for i in ids) and len(set(ids)) == len(ids):
        out["finding_ids"] = ids
    if base.get("fingerprint") == findings.finding_fingerprint(row["severity"], title):
        out["fingerprint"] = base["fingerprint"]
    return out


def _supplemental(ctx, p, text):
    try:
        doc = json.loads(text)
        body = doc.get("text", "") if isinstance(doc, dict) else ""
        body = body if isinstance(body, str) else ""
    except ValueError:
        doc, body = None, text
    native = NATIVE.fullmatch(p.stem)
    if not native:
        return body, False
    if native.group(1) == "grok":
        usage = doc.get("modelUsage") if isinstance(doc, dict) else None
        if not (isinstance(doc, dict) and isinstance(doc.get("text"), str) and doc.get("stopReason") == "end_turn"
                and isinstance(usage, dict) and usage and all(isinstance(k, str) and k.startswith("grok-")
                    and isinstance(v, dict) and type(v.get("modelCalls")) is int and v["modelCalls"] > 0
                    for k, v in usage.items())):
            return body, False
    elif doc is not None:
        return body, False
    # Native archives have no Codex session: bind both their bytes and successful receipt to the committed archive.
    for path in (p, p.with_suffix(".exit")):
        rel = path.relative_to(ctx.root.resolve()).as_posix()
        if codegate._transcript_path(ctx.root, {"transcript": rel}) != path or not path.is_file():
            return body, False
        current = ctx.text(rel)
        saved = ctx.sh(["git", "cat-file", "blob", f"HEAD:./{rel}"], timeout=30)
        if not saved.ok or saved.stdout != current or (path != p and current.strip() != "0"):
            return body, False
    return body, True


def _compile(ctx):
    root = ctx.root.resolve()
    managed = set(findings.PACKAGES) | {f"{pk}R" for pk in findings.RERUNS}
    # The core independently compiles packages, but carries other rounds over from the ledger.
    rows = [r for r in findings.compile_findings(root) if r.get("package") in managed
            and (str(r.get("id", "")).startswith(r["package"] + "-")
                 or r["package"] in findings.RERUNS and str(r.get("id", "")).startswith(r["package"] + "R-"))]
    sources = {p: p.stem.removesuffix("-sol") for p in (root / findings.REVIEWS).glob("*-sol.md")
               if p.stem.removesuffix("-sol") not in findings.PACKAGES}
    reruns = {root / rel for rel in findings.RERUNS.values()}
    archives = {p for p in (root / codegate.REVIEWS / "transcripts").glob("*.md") if p not in reruns}
    sources.update({p: p.stem for p in archives})
    ledger = findings.read(root)
    registered = {p for r in ledger for rel in str(r.get("source") or "").split(";")
                  if (p := codegate._transcript_path(root, {"transcript": rel.strip()}))}
    registered_rounds = {r.get("package") for r in ledger if isinstance(r.get("package"), str)}
    confirmations = {}
    for rp in (root / codegate.REVIEWS).glob("*.json"):
        rec = ctx.json(rp, {})
        if not isinstance(rec, dict):
            continue
        for field in ("transcript", "confirm_transcript"):
            p = codegate._transcript_path(root, rec, field)
            if p and p.is_file() and p not in reruns and p.stem.removesuffix("-sol") not in findings.PACKAGES:
                registered.add(p)
                sources.setdefault(p, p.stem.removesuffix("-sol"))
                if field == "confirm_transcript" or rec.get("verdict") == "clean":
                    members = rec.get("files") if rp.stem == "_core" else {rec.get("path"): rec.get("sha256")}
                    valid = isinstance(members, dict) and all(isinstance(k, str) and isinstance(v, str)
                            and re.fullmatch(r"[0-9a-f]{64}", v) for k, v in members.items())
                    tokens = [codegate.token(k, v) for k, v in members.items()] if valid else []
                    confirmations.setdefault(p, []).append((rec, field, tokens))
    fixes = {p.stem.removesuffix("-fixes"): p for p in (root / findings.REVIEWS).glob("*-fixes.md")
             if p.stem.removesuffix("-fixes") not in managed}
    errors, seen = [], set()
    bound = all(r.get("source_bound") for r in rows if r.get("kind") == "review")
    for p, pk in sorted(sources.items()):
        rel = p.relative_to(root).as_posix()
        text = ctx.text(rel)
        native = p in archives and NATIVE.fullmatch(p.stem)
        body = text if native else findings.final_answer(text)
        if not native and p in archives and p.resolve() not in registered and pk not in registered_rounds and pk not in fixes \
                and ctx.text(p.with_suffix(".exit")).strip() != "0":
            # Only the trusted session store can establish an unfinished attempt.
            model = re.search(r"^model:\s*(\S+)\s*$", text[:4000], re.M)
            ok, why = codegate._authenticate_session(text, root, model_expected=model.group(1) if model else "")
            if not ok and why == "the stored session never completed with a final message":
                continue
        if pk in seen:
            errors.append(f"duplicate review round {pk}")
        seen.add(pk)
        if native:
            body, ok = _supplemental(ctx, p, text)
            if not ok:
                errors.append(f"{rel}: no valid committed native archive")
        elif p.name.endswith("-sol.md") or re.search(r"^model: gpt-6\.1-sol\s*$", text[:4000], re.M):
            ok, why = codegate._check_transcript(root, {"transcript": rel, "transcript_sha256": ctx.sha(rel)}, None)
            if not ok:
                errors.append(f"{rel}: {why}")
        elif "\ncodex\n" in text:
            model = re.search(r"^model:\s*(\S+)\s*$", text[:4000], re.M)
            ok, why = codegate._authenticate_session(text, root, model_expected=model.group(1) if model else "")
            if not ok or ctx.text(p.with_suffix(".exit")).strip() != "0":
                errors.append(f"{rel}: {why}; requires exit 0")
        else:
            body, ok = _supplemental(ctx, p, text)
            if p not in archives or not ok:
                errors.append(f"{rel}: no authenticated review transcript or valid committed native archive")
        bullets = list(findings._BULLET.finditer(body))
        if not bullets and not findings._NONE.search(body):
            fingerprints = re.findall(r"[\w./-]+@[0-9a-f]{16}\b", body)
            rec = {"transcript": rel, "transcript_sha256": ctx.sha(rel)}
            proofs = confirmations.get(p.resolve(), [(rec, "transcript", fingerprints[:1])])
            if not any(tokens and all(codegate._check_transcript(root, rec, token, field)[0] for token in tokens)
                       for rec, field, tokens in proofs):
                errors.append(f"{rel}: no review findings or authenticated clean answer")
        fp = fixes.get(pk)
        dispositions = findings.parse_fixes(ctx.text(fp), pk) if fp else []
        by_id, duplicates = {}, set()
        for r in dispositions:
            if r["id"] in by_id:
                errors.append(f"{pk}: duplicate disposition {r['id']}")
                duplicates.add(r["id"])
            by_id[r["id"]] = r
        matches = [[rid for rid, r in by_id.items() if r["severity"] == m.group(1)
                    and findings._disposition_matches(r, m.group(1), m.group(2))] for m in bullets]
        uses = {rid: sum(rid in candidates for candidates in matches) for rid in by_id}
        counts, used = {"BLOCK": 0, "WARN": 0, "NIT": 0}, set()
        for m, candidates in zip(bullets, matches):
            sev = m.group(1)
            counts[sev] += 1
            fix = by_id[candidates[0]] if len(candidates) == 1 and uses[candidates[0]] == 1 \
                and candidates[0] not in duplicates else None
            if candidates and fix is None:
                errors.append(f"{pk}: ambiguous disposition for {sev} finding {counts[sev]}")
            rid = fix["id"] if fix else f"{pk}-{sev[0]}{counts[sev]}"
            # Unmatched dispositions are retained below; they must not overwrite an open reviewer finding.
            while fix is None and rid in by_id:
                rid += "-unaccounted"
            row = {"id": rid, "package": pk, "severity": sev, "title": m.group(2),
                   "status": "open", "verdict": "no disposition recorded", "fix": "", "source": rel}
            row.update(_provenance(row, ledger, m.group(2)))
            if fix:
                used.add(rid)
                row.update({k: fix[k] for k in ("status", "verdict", "fix")})
                closure = fix["verdict"].strip().lower()
                if closure in CLOSED and fix["fix"].strip():
                    row["status"] = closure
                row["source"] = fp.relative_to(root).as_posix()
                if findings.ROUND_FIXES.get(pk) == row["source"]:
                    row["original_status"] = "open"
            rows.append(row)
        unmatched = sorted(set(by_id) - used)
        if unmatched:
            errors.append(f"{pk}: dispositions without matching reviewer findings {unmatched[:3]}")
            rows.extend(dict(by_id[rid], source=fp.relative_to(root).as_posix()) for rid in unmatched)
    for pk in sorted(set(fixes) - seen):
        errors.append(f"{pk}: dispositions have no review transcript")
        fp = fixes[pk]
        rows.extend(dict(r, source=fp.relative_to(root).as_posix()) for r in findings.parse_fixes(ctx.text(fp), pk))
    owners = {}
    for row in rows:
        if row.get("kind") != "review":
            rid, pk = row.get("id"), row.get("package")
            # Rerun originals and their dispositions belong to the same review round.
            if pk in findings.RERUNS and row.get("source") == findings.RERUNS[pk]:
                pk += "R"
            owner = owners.setdefault(rid, pk)
            if owner != pk:
                errors.append(f"finding ID {rid} is shared by review rounds {owner} and {pk}")
        if row.get("id") in findings.SOURCE_BINDING and row.get("status") in CLOSED and not bound:
            row["status"] = "open"
            row["verdict"] = "needs a valid confirmation record for every package"
    return rows, errors


def _summary(rows):
    s = findings.summary(rows)
    s["open_block"] = [i for i, r in findings.current(rows).items() if r.get("severity") == "BLOCK"
                       and r.get("status") not in CLOSED | {"tracked"}]
    return s


def run(ctx):
    parts = []
    sh = ctx.shared
    root = ctx.root
    disk = findings.read(root)
    # every non-empty line of the file on disk is a JSON object (a torn or malformed line fails here, it is not skipped)
    raw = [ln for ln in ctx.text(findings.FINDINGS).splitlines() if ln.strip()]
    strict = ctx.jsonl(findings.FINDINGS, strict=False)
    fresh, round_errors = _compile(ctx)
    key = lambda rows: sorted(json.dumps({k: v for k, v in r.items()}, sort_keys=True) for r in rows)
    parts.append(("08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses",
                  bool(disk) and len(raw) == len(strict) == len(disk) and key(disk) == key(fresh),
                  f"{len(raw)} lines, {len(strict)} parse, {len(disk)} rows read, {len(fresh)} compiled"))
    parts.append(("every review round is reconstructed from its transcript and dispositions independently of findings.jsonl",
                  not round_errors, f"source errors {round_errors[:3]}"))
    sev_ok = {"BLOCK", "WARN", "NIT"}
    odd = [str(r.get("id")) for r in fresh + disk if r.get("kind") != "review" and
           (not isinstance(r.get("id"), str) or not r["id"].strip() or
            r.get("severity") not in sev_ok or r.get("status") not in STATUSES)]
    parts.append(("every finding row has a nonempty string ID, a known severity (BLOCK, WARN, NIT) and a known status, spelled exactly", not odd, f"invalid {odd[:3]}"))
    s = _summary(fresh)
    reviews = [r for r in fresh if r.get("kind") == "review"]
    bad = []
    for r in reviews:
        ok, why = codegate._check_transcript(root, r, None)
        if not (r.get("complete") and r.get("model_ok") and r.get("read_only") and r.get("exit") == 0 and r.get("final_answer")) \
                or not ok:
            bad.append(f"{r.get('package')}: {why}")
    pk = sorted(str(r.get("package")) for r in reviews)
    parts.append(("P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, transcript hashes as recorded, and authentication against the trusted Codex session store",
                  pk == [f"P{i:02d}" for i in range(1, 13)] and not bad, f"{len(reviews)} reviews ({', '.join(pk[:3])}...); incomplete {bad}"))
    parts.append(("no BLOCK finding is open or partial in findings.jsonl (read here)", not s["open_block"], f"open BLOCKs {s['open_block']}; fixed {s['by_severity']['BLOCK']['fixed']}, false {s['by_severity']['BLOCK']['false']}, tracked {len(s['tracked_block'])}"))
    rub = ctx.text("01-plan/RUBRIC.md")
    ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", rub, re.M))
    cur = findings.current(fresh)
    bad_t = [i for i in s["tracked_block"] if not cur[i].get("tracked_by") or not set(cur[i]["tracked_by"]) <= ids]
    parts.append(("every tracked BLOCK names rubric rows that exist in RUBRIC.md (it stays visible; the named row scores 0 until it is done)", not bad_t, f"tracked {s['tracked_block']}; bad {bad_t}"))
    # the CODE gate, re-verified here for every check file
    # every rubric row and every check file on disk, this one and I4 included
    rows = [r for r in getattr(sh, "rows", [])]
    on_disk = sorted(p.stem for p in (root / "08-audit" / "checks").glob("*.py") if re.fullmatch(r"[A-Z]+\d+", p.stem))
    want = sorted(ids | set(on_disk) | {r.id for r in rows})
    miss, blocked = [], []
    for rid in want:
        v = codegate.check_record(root, rid, f"08-audit/checks/{rid}.py")
        if not v.ok:
            miss.append(f"{rid}: {v.reason[:50]}")
            continue
        # a clean record whose reviewer still listed a BLOCK is not clean
        rec = v.record or {}
        if rec.get("verdict") == "clean":
            tp = root / str(rec.get("transcript", ""))
            body = findings.final_answer(tp.read_text(encoding="utf-8", errors="replace")) if tp.is_file() else ""
            if re.search(r"(?m)^\s*[-*]\s*\**BLOCK\b", body):
                blocked.append(rid)
    core = codegate.check_core(root)
    parts.append(("every rubric row's check file (HG9 and I4 included) has a valid Sol review record (bytes, transcript, token in the model's own output), no clean record hides a BLOCK, and so has the verifier core",
                  len(ids) >= 40 and set(ids) <= set(on_disk) and not miss and not blocked and core.ok,
                  f"{len(ids)} rubric rows, {len(on_disk)} check files; without a valid record {len(miss)} {miss[:2]}; clean with a BLOCK {blocked[:3]}; core: {core.reason[:60]}"))
    # planted: an open BLOCK must be seen as open
    plant = [{"id": "X-B1", "severity": "BLOCK", "status": "open", "package": "X"}, {"id": "X-B2", "severity": "BLOCK", "status": "fixed", "package": "X"}]
    ps = _summary(plant)
    parts.append(("planted: one open and one fixed BLOCK are told apart by this check's summary", ps["open_block"] == ["X-B1"], str(ps["open_block"])))
    return checklib_human(ctx, parts)


def checklib_human(ctx, parts):
    from verify import checklib
    result = checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")
    if result.get("passed"):
        return ctx.waiting(result["observed"], "Devin: HG9-findings-accepted", parts=result.get("parts"))
    return result
