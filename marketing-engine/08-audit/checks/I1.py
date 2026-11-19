"""I1 (CMD): judge calibration. Re-derives from the stored means: for each of the six asset types 3 anchors and 3 slop controls, each active judge ranks every anchor
above every slop control, a judge counts only after its last three runs under its current fingerprint were all valid, at least three families are active, every
dropped judge is logged, each judge's modality probe shows a real answer, the blind packs carry no model/vendor/QC names (own scan of every judge folder), the
key stays sealed until every ballot has a lock row, and the judge pipeline's tamper tests (removed ballot, changed candidate) pass."""
import json
import re
import shutil

from verify import checklib

J = "04-agents/judges"
TYPES = ["video", "still", "script", "email", "aeo", "digest"]
BANNED = re.compile(r"\b(?:opus|sonnet|haiku|fable|claude|anthropic|gpt|chatgpt|openai|codex|gemini|grok|xai|deepseek|jev|typesafe)\b|\bqc\.json\b|\bsystem prompt\b", re.I)
TEXT = {".txt", ".md", ".vtt", ".srt", ".json", ".jsonl", ".html", ".htm", ".yaml", ".yml", ".csv", ".xml", ".svg", ".toml", ".ini", ".css", ".js"}
INTERNAL = ("pack.json", "ledger.jsonl", ".ledger.lock", "calibration-result.json")   # pipeline records, never shown to a judge


def recompute_run(ctx, core, sha256_json, h, j, anchor_ids, slop_ids):
    """Re-derive one calibration run of judge j from bytes: the ledger chain, the opened key against its commitment, the
    ballot against its lock row (locked before the key opened), the declared anchors and controls, and the anchor/slop order."""
    pack = ctx.path(h.get("pack") or "x")
    try:
        rows = core.ledger_read(pack)
        ok, why = core.ledger_verify(rows)
        if not ok:
            return None, f"ledger {why}"
        pub = json.loads((pack / "pack.json").read_text("utf-8"))
        key = json.loads((pack / "sealed" / "key.opened.json").read_text("utf-8"))
        if sha256_json(key) != pub.get("key_commitment") or key.get("pack_id") != h.get("pack_id"):
            return None, "opened key does not match its commitment"
        if sorted(key.get("items", {})) != sorted(core.ROLES_CALIBRATION):
            return None, f"roles {sorted(key.get('items', {}))}"
        ids = {r: str(v.get("note", "")).split(" | ")[0] for r, v in key["items"].items()}
        if {ids[r] for r in ids if r.startswith("anchor")} != anchor_ids or {ids[r] for r in ids if r.startswith("slop")} != slop_ids:
            return None, "the pack's anchors or slop controls are not the declared ones"
        lock = next((e for e in rows if e.get("event") == "lock" and e.get("data", {}).get("judge") == j), None)
        opened = next((e for e in rows if e.get("event") == "open"), None)
        if not lock or not opened or lock["seq"] > opened["seq"]:
            return None, "no lock row before the key opened"
        ballot = json.loads((pack / "ballots" / f"{j}.json").read_text("utf-8"))
        if sha256_json(ballot) != lock["data"].get("ballot_sha256"):
            return None, "ballot differs from its lock"
        labels = key["labels"][j]
        means = {labels[lab]: sum(it["scores"][d] for d in core.DIMENSIONS) / len(core.DIMENSIONS) for lab, it in ballot["items"].items()}
        an = [m for r, m in means.items() if r.startswith("anchor")]
        sl = [m for r, m in means.items() if r.startswith("slop")]
        order = [labels[x] for x in ballot["ranking"]]
        first_slop = next((i for i, r in enumerate(order) if r.startswith("slop")), len(order))
        valid = len(an) == 3 and len(sl) == 3 and min(an) > max(sl) and not any(r.startswith("anchor") for r in order[first_slop:])
        return valid, f"anchors {sorted(round(x, 2) for x in an)} slop {sorted(round(x, 2) for x in sl)}"
    except (OSError, ValueError, KeyError, TypeError, StopIteration) as e:
        return None, f"unreadable: {type(e).__name__} {str(e)[:60]}"


def run(ctx):
    parts = []
    from judge import core
    from _lib.hashing import sha256_json
    judges = (ctx.json(f"{J}/judges.json", {}) or {}).get("judges", {})
    drop = ctx.jsonl("08-audit/judge-runs/dropped.jsonl")
    mod = ctx.json(f"{J}/modality.json", {}) or {}

    def probe_ok(j, modality):
        rec = (mod.get("judges") or {}).get(j) or {}
        cfg = judges.get(j) or {}
        return (j in (mod.get("accepted") or {}).get(modality, []) and (rec.get(modality) or {}).get("accepted") is True
                and rec.get("family") == cfg.get("family") and rec.get("model") == cfg.get("model") and rec.get("backend", cfg.get("backend")) == cfg.get("backend"))
    for t in TYPES:
        an = (ctx.json(f"{J}/{t}/anchors.json", {}) or {}).get("anchors", [])
        sl = (ctx.json(f"{J}/{t}/slop/slop.json", {}) or {}).get("controls", [])
        cal = ctx.json(f"{J}/{t}/calibration.json", {}) or {}
        hist = ctx.jsonl(f"{J}/{t}/calibration-history.jsonl")
        modality = cal.get("modality")
        active, fam, why = [], set(), []
        for j in judges:
            fp = {k: judges[j].get(k) for k in ("backend", "family", "model")}
            runs = [h for h in hist if h.get("judge") == j and h.get("fingerprint") == fp and h.get("schema") == 2][-3:]
            re_runs = [recompute_run(ctx, core, sha256_json, h, j, {a.get("id") for a in an}, {c.get("id") for c in sl}) for h in runs]
            lied = [h.get("pack") for h, (v, _) in zip(runs, re_runs) if v is not None and bool(h.get("valid")) != v]
            stable = len(runs) == 3 and all(v is True for v, _ in re_runs) and not lied
            mod_ok = probe_ok(j, modality)
            if stable and mod_ok:
                active.append(j)
                fam.add(judges[j]["family"])
            else:
                logged = any(d.get("judge") == j and d.get("type") == t for d in drop)
                why.append(f"{j}: last three runs recomputed {[v for v, _ in re_runs]}{' (history disagrees: ' + str(lied[:1]) + ')' if lied else ''}, "
                           f"{modality} probe {'ok' if mod_ok else 'NOT accepted for the current model'}, {'dropped and logged' if logged else 'NOT logged'}"
                           + (f" [{re_runs[-1][1]}]" if re_runs and re_runs[-1][0] is not True else ""))
                if not logged:
                    active.append(None)
        ok = len(an) >= 3 and len(sl) >= 3 and len(fam) >= 3 and None not in active and sorted(x for x in active if x) == sorted(cal.get("active", []))
        parts.append((f"{t}: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and anchors ranked first, last three runs under the current model, {modality or 'its'} modality probed for that model); at least three families; every other judge dropped and logged",
                      ok, f"{len(an)} anchors, {len(sl)} slop; active {[x for x in active if x]} in {sorted(fam)}; recorded {cal.get('active')}; {'; '.join(why)}"))
    bad = []
    for j, v in (mod.get("judges") or {}).items():
        for m in ("text", "frames", "video"):
            r = v.get(m) or {}
            if not r.get("attempted") or (r.get("accepted") and (not r.get("expected") or r.get("expected") not in str(r.get("reply_excerpt", "")))):
                bad.append(f"{j}/{m}")
            if not r.get("accepted") and not r.get("error") and not r.get("saw_decoy_only"):
                bad.append(f"{j}/{m} refused with no reason")
    parts.append(("every judge's accepted modality (text, frames, video) was attempted and, where accepted, the reply holds the random code word of that attempt", set(mod.get("judges", {})) == set(judges) and not bad, f"{len(mod.get('judges', {}))} judges; problems {bad[:3]}"))
    # blind pack lint, own scan of every file a judge could see: everything in the pack except the pipeline's own records,
    # the sealed key and the ballots; names from the judge pipeline's full lint list plus this check's own list
    hits, nfiles = [], 0
    packs = sorted(ctx.path("08-audit/acceptance-01/blind").glob("*/*/pack"))
    for pack in packs:
        for f in pack.rglob("*"):
            rel = f.relative_to(pack)
            if not f.is_file() or rel.parts[0] in ("sealed", "ballots") or (len(rel.parts) == 1 and rel.name in INTERNAL):
                continue
            nfiles += 1
            if f.suffix.lower() == ".png":
                chunks = core.png_metadata_chunks(f.read_bytes())
                if chunks:
                    hits.append(f"{f.relative_to(ctx.root)} PNG metadata {chunks[:2]}")
                continue
            if f.suffix.lower() not in TEXT:
                continue
            txt = f.read_text(errors="ignore")
            lint = core.lint_text(txt)
            m = BANNED.search(txt)
            if lint or m:
                hits.append(f"{f.relative_to(ctx.root)} {(lint or [m.group(0)])[:2]}")
            if f.stem.lower() in ("key", "key.opened", "key.enc") or re.search(r'"candidate_role"\s*:', txt):
                hits.append(f"{f.relative_to(ctx.root)} looks like a plaintext key")
    parts.append(("no judge-visible file of any blind pack holds a model, vendor, QC or prompt name or a plaintext key (judge pipeline lint terms plus this check's list, every file outside the sealed key, ballots and ledger)",
                  len(packs) >= 1 and nfiles >= 20 and not hits, f"{len(packs)} packs, {nfiles} files scanned; hits {hits[:3]}"))
    # sealed key
    unsealed = []
    for pack in packs:
        rp = str(pack.relative_to(ctx.root))
        try:
            led = core.ledger_read(pack)
        except Exception as e:
            unsealed.append(f"{rp} ledger unreadable {type(e).__name__}")
            continue
        chain_ok, chain_why = core.ledger_verify(led)
        opened_file = (pack / "sealed" / "key.opened.json").exists()
        open_seq = next((r["seq"] for r in led if r.get("event") == "open"), None)
        exp = {e.get("judge") for r in led if r.get("event") == "pack" for e in (r.get("data") or {}).get("expected", [])}
        narrowed = {j for r in led if r.get("event") == "narrow" for j in (r.get("data") or {}).get("dropped_for_no_ballot", [])}
        early = {(r.get("data") or {}).get("judge") for r in led if r.get("event") == "lock" and (open_seq is None or r["seq"] < open_seq)}
        if not chain_ok:
            unsealed.append(f"{rp} ledger chain broken: {chain_why}")
        elif not exp:
            unsealed.append(f"{rp} no pack event naming the expected judges")
        elif (opened_file or open_seq is not None) and not (opened_file and open_seq is not None and exp - narrowed <= early):
            unsealed.append(f"{rp} key opened without a lock row from {sorted(exp - narrowed - early)} first")
    parts.append(("every blind pack's ledger chain verifies and no key was opened before every expected judge had a lock row earlier in that ledger",
                  len(packs) >= 1 and not unsealed, f"{len(packs)} packs; problems {unsealed[:2]}"))
    # planted tamper test, run here on a temp copy of an opened text pack: remove a ballot, then change the candidate bytes.
    # The unchanged copy is checked first; a pack the current judge core cannot open (an older key format) cannot show
    # the mutations, so the next one is tried, and if none opens the part fails and says so.
    plant_ok, plant_d = False, "no opened text pack to copy"
    srcs = [pk for pk in packs if pk.parent.parent.name in ("script", "email", "aeo", "digest") and (pk / "sealed" / "key.opened.json").exists()
            and any((pk / "ballots").glob("*.json"))]
    tried = []
    for src in srcs:
        tmp = checklib.tempdir("i1-")
        try:
            base, a, b = tmp / "base" / "pack", tmp / "a" / "pack", tmp / "b" / "pack"
            for d in (base, a, b):
                shutil.copytree(src, d, ignore=shutil.ignore_patterns(".ledger.lock"))
            r0 = core.check_pack(base)
            f0 = r0.get("failures", [])
            if any(str(x).startswith(("key:", "ledger:")) for x in f0) or r0.get("sealed"):
                tried.append(f"{src.parent.name}: {str(f0[:1])[:70]}")
                continue
            gone = sorted((a / "ballots").glob("*.json"))[0]
            gone.unlink()
            r1 = core.check_pack(a)
            key = json.loads((b / "sealed" / "key.opened.json").read_text("utf-8"))
            cand = ctx.path(key["items"][key["candidate_role"]]["source_path"])
            fake = tmp / ("cand" + cand.suffix)
            fake.write_bytes(cand.read_bytes() + b"\n tampered\n") if cand.is_file() else fake.write_text("tampered")
            r2 = core.check_pack(b, candidate_path=fake)
            j1 = json.dumps(r1.get("judges", {}).get(gone.stem, {}).get("failures", []))
            f1, f2 = " ".join(r1.get("failures", [])) + " " + j1, " ".join(r2.get("failures", []))
            plant_ok = (not r1["passed"] and (gone.stem in f1 or "ballot" in f1)) and (not r2["passed"] and "candidate:" in f2 and "candidate:" not in " ".join(f0))
            plant_d = f"{src.relative_to(ctx.root)}: removed {gone.stem} -> {f1[:90]!r}; changed candidate -> {f2[:90]!r}"
            break
        except Exception as e:
            plant_d = f"planted test crashed: {type(e).__name__}: {str(e)[:100]}"
            break
        finally:
            checklib.rmtree(tmp)
    else:
        if srcs:
            plant_d = f"no real pack opens under the current judge core, so the mutations cannot be shown: {tried[:3]}"
    parts.append(("planted, on a temp copy of a real pack: removing one ballot makes the pass check fail, and changing the candidate's bytes makes it fail", plant_ok, plant_d))
    parts.append(checklib.eng_part(ctx, "engine judge routing exits 0", "judge", "routing"))
    parts.append(checklib.tests_part(ctx, "engine test --only judge (includes: removing one ballot fails, changing the candidate file fails, a tampered key fails, a forged ballot fails)", "judge", min_tests=40))
    return ctx.all_of(parts)
