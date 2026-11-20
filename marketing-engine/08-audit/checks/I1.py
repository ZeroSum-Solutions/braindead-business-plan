"""I1 (CMD): judge calibration. Re-derives from the stored means: for each of the six asset types 3 anchors and 3 slop controls, each active judge ranks every anchor
above every slop control, a judge counts only after its last three runs under its current fingerprint were all valid, at least three families are active, every
dropped judge is logged, each judge's modality probe shows a real answer, the blind packs carry no model/vendor/QC names (own scan of every judge folder), the
key stays sealed until every ballot has a lock row, and the judge pipeline's tamper tests (removed ballot, changed candidate) pass."""
import hmac
import json
import re
import shutil
import zlib
from pathlib import Path

from verify import checklib

J = "04-agents/judges"
TYPES = ["video", "still", "script", "email", "aeo", "digest"]
BANNED = re.compile(r"\b(?:opus|sonnet|haiku|fable|claude|anthropic|gpt|chatgpt|openai|codex|gemini|grok|xai|deepseek|jev|typesafe)\b|\bqc\.json\b|\bsystem prompt\b", re.I)
TEXT = {".eml", ".txt", ".md", ".vtt", ".srt", ".json", ".jsonl", ".html", ".htm", ".yaml", ".yml", ".csv", ".xml", ".svg", ".toml", ".ini", ".css", ".js"}
PNG_CHUNKS = {b"IHDR": {13}, b"PLTE": range(3, 769, 3), b"IDAT": None, b"IEND": {0},
              b"tRNS": range(1, 257), b"cHRM": {32}, b"gAMA": {4}, b"sBIT": range(1, 5),
              b"sRGB": {1}, b"bKGD": {1, 2, 6}, b"pHYs": {9}, b"cICP": {4}}
INTERNAL = ("pack.json", "ledger.jsonl", ".ledger.lock", "calibration-result.json")   # pipeline records, never shown to a judge
IDENTITIES = {"codex": ("openai", r"gpt-[0-9][a-z0-9.-]*"),
              "claude": ("anthropic", r"claude-(?:opus|sonnet|haiku|fable)-[0-9][a-z0-9.-]*"),
              "agy": ("google", r"gemini-[0-9][a-z0-9.-]*"),
              "grok": ("xai", r"grok-[0-9][a-z0-9.-]*"),
              "deepseek": ("deepseek", r"deepseek-[a-z0-9][a-z0-9.-]*")}


def judge_family(cfg):
    family, pattern = IDENTITIES.get(cfg.get("backend"), (None, r"(?!)"))
    model = cfg.get("model")
    return family if family == cfg.get("family") and isinstance(model, str) and re.fullmatch(pattern, model) else None


def decode_text(data):
    encoding = ("utf-32" if data.startswith((b"\xff\xfe\x00\x00", b"\x00\x00\xfe\xff")) else
                "utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig")
    text = data.decode(encoding)
    if "\x00" in text:
        raise ValueError("NUL in text or wide encoding without a BOM")
    return text


def opening_problem(core, pack, pub, key, rows):
    """Check the complete authenticated roster, without opening or writing the key."""
    ok, why = core.ledger_verify(rows)
    if not ok:
        return f"ledger {why}"
    pid, roster = pub["pack_id"], key["roster"]
    if not roster or key.get("pack_id") != pid or core.sha256_json(key) != pub.get("key_commitment"):
        return "sealed key differs from its pack commitment"
    heads = [r for r in rows if r.get("event") == "pack"]
    expected = (heads[0].get("data") or {}).get("expected", []) if len(heads) == 1 else []
    if (len(expected) != len(roster) or {e["judge"]: e["family"] for e in expected} != roster
            or set(key["labels"]) != set(roster)):
        return "pack event or label maps differ from the sealed roster"
    opened = [r for r in rows if r.get("event") == "open"]
    opened_file = pack / "sealed/key.opened.json"
    if not opened and not opened_file.exists():
        return None
    if len(opened) != 1 or not opened_file.is_file():
        return "opening needs both one ledger event and the opened key"
    if core.sha256_json(json.loads(opened_file.read_text("utf-8"))) != core.sha256_json(key):
        return "opened key differs from the sealed key"
    before = opened[0]["seq"]
    narrowed, locks = set(), {}
    for row in rows:
        data = row.get("data") or {}
        if row.get("event") == "narrow" and row["seq"] < before:
            if key.get("kind") != "calibration":
                return "only calibration packs may narrow the sealed roster"
            dropped = sorted(data.get("dropped_for_no_ballot", []))
            want = core._event_mac(pid, "narrow", pid, ",".join(dropped))
            if want and hmac.compare_digest(str(data.get("mac") or ""), want):
                if not set(dropped) <= set(roster):
                    return "narrowing names a judge outside the sealed roster"
                narrowed.update(dropped)
        if row.get("event") == "lock":
            judge = data["judge"]
            if judge not in roster or judge in locks or row["seq"] >= before:
                return "unexpected, repeated or late ballot lock"
            locks[judge] = data
    if set(roster) - narrowed - set(locks):
        return "key opened before every sealed-roster judge locked or was authentically narrowed"
    hashes = core.sealed_pack_hashes(pack, key, rows)
    for judge, lock in locks.items():
        ballot = json.loads((pack / "ballots" / f"{judge}.json").read_text("utf-8"))
        digest = core.sha256_json(ballot)
        want = core._lock_mac(pid, judge, digest)
        if digest != lock.get("ballot_sha256") or not want or not hmac.compare_digest(str(lock.get("mac") or ""), want):
            return f"{judge}: ballot differs from its authenticated lock"
        jdir, labels = pack / "judges" / judge, key["labels"][judge]
        if (ballot.get("judge") != judge or ballot.get("family") != roster[judge] or ballot.get("pack_id") != pid
                or ballot.get("modality") != key["modality"]
                or (ballot.get("inputs_consumed") or {}).get("modality") != key["modality"]):
            return f"{judge}: authenticated ballot identity or modality differs from the sealed pack"
        if core.pack_sha256(jdir) != hashes.get(judge) or ballot.get("pack_sha256") != hashes.get(judge):
            return f"{judge}: current folder differs from the sealed or authenticated ballot hash"
        if sorted(labels.values()) != sorted(key["items"]):
            return f"{judge}: label map does not cover the sealed items"
        if any(core.tree_files(jdir / "items" / label) != key["items"][role]["shown"] for label, role in labels.items()):
            return f"{judge}: input bytes differ from the sealed item commitments"
        if key.get("brief_sha256") and core.sha256_bytes((jdir / "brief.md").read_bytes()) != key["brief_sha256"]:
            return f"{judge}: brief differs from the sealed commitment"
        errs = core.validate_ballot(ballot, labels=list(labels), extents=core.extents_for_judge(jdir))
        if errs:
            return f"{judge}: ballot is not valid for its folder: {errs[0][:80]}"
    return None


def valid_png(ctx, path):
    data, pos, kinds = path.read_bytes(), 8, []
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return False
    while pos + 12 <= len(data):
        size = int.from_bytes(data[pos:pos + 4], "big")
        end, kind = pos + 12 + size, data[pos + 4:pos + 8]
        if (end > len(data) or kind not in PNG_CHUNKS
                or (PNG_CHUNKS[kind] is not None and size not in PNG_CHUNKS[kind])
                or zlib.crc32(data[pos + 4:end - 4]) != int.from_bytes(data[end - 4:end], "big")):
            return False
        kinds.append(kind)
        if (len(kinds) == 1 and (kind != b"IHDR" or size != 13)) or (kind == b"IHDR" and len(kinds) != 1):
            return False
        pos = end
        if kind == b"IEND":
            if size or pos != len(data) or b"IDAT" not in kinds:
                return False
            decoded = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-err_detect", "explode", "-c:v", "png",
                              "-i", str(path), "-frames:v", "1", "-f", "null", "-"], timeout=120)
            return decoded.ok and not decoded.out.strip()
    return False


def calibration_order(ctx, core, calls, judges):
    """Inventory sealed packs independently of the editable history; linked calls supply their order."""
    ordered = {(t, j): [] for t in TYPES for j in judges}
    problems, seen = [], set()
    invoked = {(c.get("data") or {}).get("pack_id") for c in calls
               if c.get("event") == "model_call" and c.get("pipeline") == "judge"
               and isinstance((c.get("data") or {}).get("pack_id"), str)}
    publics = set(ctx.root.rglob("pack.json")) | {p.parent.parent / "pack.json" for p in ctx.root.rglob("key.enc.json")
                                               if p.parent.name == "sealed"}
    for public in sorted(publics):
        pack = public.parent
        try:
            pub = ctx.json(public, {}) or {}
            pid = pub.get("pack_id") if isinstance(pub, dict) else None
            if (not any((pack / p).exists() for p in ("judges", "sealed/key.enc.json", "sealed/key.opened.json"))
                    and (not isinstance(pid, str) or pid not in invoked)):
                continue
            sealed = ctx.json(pack / "sealed/key.enc.json", {}) or {}
            key = core._unseal_key(sealed, pub["pack_id"])
            if key.get("kind") != "calibration":
                continue
            t, pid = key["type"], key["pack_id"]
            if (t not in TYPES or pid != pub["pack_id"] or pid in seen
                    or core.sha256_json(key) != pub.get("key_commitment")):
                raise ValueError("calibration identity or commitment differs or is repeated")
            seen.add(pid)
            rows = core.ledger_read(pack)
            problem = opening_problem(core, pack, pub, key, rows)
            if problem:
                raise ValueError(problem)
            for j, cfg in judges.items():
                if key["roster"].get(j) != cfg.get("family"):
                    continue
                ballot = ctx.json(pack / "ballots" / f"{j}.json")
                if ballot is not None:
                    lock = next((r["data"] for r in rows if r.get("event") == "lock"
                                 and r.get("data", {}).get("judge") == j), {})
                    digest = core.sha256_json(ballot)
                    mac = core._lock_mac(pid, j, digest)
                    if digest != lock.get("ballot_sha256") or not mac or not hmac.compare_digest(str(lock.get("mac") or ""), mac):
                        raise ValueError(f"{j}: unauthenticated calibration ballot")
                    if ballot.get("model") != cfg.get("model"):
                        continue
                linked = [(n, c) for n, c in enumerate(calls) if c.get("event") == "model_call"
                          and c.get("pipeline") == "judge" and c.get("step") == f"score:{j}"
                          and (c.get("run_id") == ballot.get("run_id") if ballot is not None else
                               ((c.get("data") or {}).get("pack_id") == pid
                                and (c.get("data") or {}).get("pack_sha256") == core.sealed_pack_hashes(pack, key, rows).get(j)))]
                if not linked or (ballot is not None and len(linked) != 1):
                    raise ValueError(f"{j}: no unique invocation order for calibration")
                current = [(n, c) for n, c in linked if c.get("models") == [cfg.get("model")]
                           and (c.get("data") or {}).get("backend") == cfg.get("backend")]
                if ballot is None and not current:
                    continue
                if len(current) != len(linked):
                    raise ValueError(f"{j}: conflicting calibration fingerprints")
                if all(c.get("rehearsal") is True for _, c in linked):
                    continue
                if any(c.get("rehearsal") is not False for _, c in linked):
                    raise ValueError(f"{j}: ambiguous live calibration evidence")
                ordered[t, j].append((linked[-1][0], {"schema": 2, "type": t, "judge": j,
                    "fingerprint": {k: cfg.get(k) for k in ("backend", "family", "model")},
                    "pack": ctx.rel(pack), "pack_id": pid, "rehearsal": False}))
        except (OSError, ValueError, KeyError, TypeError, core.JudgeError) as e:
            problems.append(f"{ctx.rel(pack)}: calibration order unreadable ({type(e).__name__})")
    if any(str((c.get("data") or {}).get("pack_id", "")).startswith("calibration-")
           and (c.get("data") or {}).get("pack_id") not in seen for c in calls
           if c.get("event") == "model_call" and c.get("pipeline") == "judge" and c.get("rehearsal") is False):
        problems.append("a live invocation refers to a missing authenticated calibration pack")
    return {k: [h for _, h in sorted(v, key=lambda x: x[0])] for k, v in ordered.items()}, problems


def scoring_prompts(core, pack, j, pub, cfg, calls, run_id):
    from judge import panel
    folder = pack / "judges" / j
    inline = pub["modality"] == "text" and sum(p.stat().st_size for p in folder.rglob("content.txt")) <= panel.INLINE_LIMIT
    prompt = panel.build_prompt(type_=pub["type"], modality=pub["modality"],
                                brief=(folder / "brief.md").read_text("utf-8"), judge_dir=folder, inline=inline)
    digest = lambda text: core.sha256_bytes(text.encode("utf-8"))
    allowed = {digest(prompt), digest(prompt + "\n\nYour previous reply was not valid. Reply with the JSON object only.")}
    replies = {core.sha256_file(p): p for p in (pack / "ballots").rglob("*.reply.txt")}
    for call in calls:
        if call.get("event") != "model_call":
            continue
        if call.get("run_id") == run_id:
            break
        data = call.get("data") or {}
        if (call.get("pipeline") != "judge" or call.get("step") != f"score:{j}"
                or call.get("models") != [cfg["model"]] or data.get("backend") != cfg["backend"]
                or call.get("rehearsal") is not False or call.get("status") != "ok"
                or call.get("exit_code") != 0 or call.get("error")
                or data.get("pack_id") != pub["pack_id"] or data.get("pack_sha256") != core.pack_sha256(folder)
                or data.get("prompt_sha256") not in allowed or data.get("output_sha256") not in replies):
            continue
        raw = replies[data["output_sha256"]].read_bytes().decode("utf-8")
        if len(raw) != data.get("output_chars"):
            continue
        try:
            parsed = panel.parse_ballot(raw)
        except core.JudgeError:
            continue
        errs = core.validate_ballot({**parsed, "ranking": parsed.get("ranking")},
                                    labels=sorted(p.name for p in (folder / "items").iterdir() if p.is_dir()),
                                    extents=core.extents_for_judge(folder))
        if errs:
            allowed.add(digest(prompt + "\n\nYour previous reply was rejected: " + "; ".join(errs[:3])
                               + "\nReply again with the complete JSON object only."))
    return allowed


def recompute_run(ctx, core, sha256_json, h, j, anchor_ids, slop_ids, cfg=None, calls=None):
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
        # authenticate against the sealed copy (needs the escrow secret, which a file writer does not have), not only the public hash
        try:
            sealed = core._unseal_key(json.loads((pack / "sealed" / "key.enc.json").read_text("utf-8")), pub["pack_id"])
        except Exception as e:
            return None, f"sealed key cannot be authenticated: {type(e).__name__}"
        if sealed.get("pack_id") != pub["pack_id"] or sha256_json(sealed) != sha256_json(key):
            return None, "opened key differs from the sealed key"
        problem = opening_problem(core, pack, pub, sealed, rows)
        if problem:
            return None, problem
        t = key.get("type")
        rubric = ctx.json(f"{J}/{t}/rubric.json", {}) or {}
        modality = rubric.get("modality")
        if (t not in TYPES or h.get("type") != t or pub.get("type") != t or rubric.get("type") != t
                or key.get("kind") != "calibration" or pub.get("kind") != "calibration"
                or modality not in core.MODALITIES or key.get("modality") != modality or pub.get("modality") != modality):
            return None, "calibration pack type or modality differs from its asset rubric"
        if sorted(key.get("items", {})) != sorted(core.ROLES_CALIBRATION):
            return None, f"roles {sorted(key.get('items', {}))}"
        ids = {r: str(v.get("note", "")).split(" | ")[0] for r, v in key["items"].items()}
        a_ids = [ids[r] for r in sorted(ids) if r.startswith("anchor")]
        s_ids = [ids[r] for r in sorted(ids) if r.startswith("slop")]
        a_src = {str(v.get("source_sha256") or "") for r, v in key["items"].items() if r.startswith("anchor")}
        s_src = {str(v.get("source_sha256") or "") for r, v in key["items"].items() if r.startswith("slop")}
        # three distinct declared ids and three distinct source files per side (a set compare alone would let one id fill three roles)
        if (len(set(a_ids)) != 3 or len(set(s_ids)) != 3 or set(a_ids) != anchor_ids or set(s_ids) != slop_ids
                or len(a_src) != 3 or len(s_src) != 3 or "" in a_src | s_src):
            return None, "the pack's anchors or slop controls are not the declared, distinct ones"
        current = {}
        for folder, filename, field, entries, declared in (
                (f"{J}/{t}", "anchors.json", "private", "anchors", anchor_ids),
                (f"{J}/{t}/slop", "slop.json", "file", "controls", slop_ids)):
            sources = (ctx.json(f"{folder}/{filename}", {}) or {}).get(entries, [])
            if len(sources) != 3 or {s.get("id") for s in sources} != declared:
                return None, "current source declarations differ from the calibration"
            for s in sources:
                if not isinstance(s.get(field), str) or not s[field]:
                    return None, "a declared calibration source has no path"
                source = ctx.path(folder) / s[field]
                if not source.exists():
                    return None, "a declared calibration source is missing"
                current[s["id"]] = core.source_digest(source)
        if any(current.get(ids[r]) != v.get("source_sha256") for r, v in key["items"].items()):
            return None, "current anchor or control digest differs from the authenticated calibration"
        lock = next((e for e in rows if e.get("event") == "lock" and e.get("data", {}).get("judge") == j), None)
        opened = next((e for e in rows if e.get("event") == "open"), None)
        if not lock or not opened or lock["seq"] > opened["seq"]:
            return None, "no lock row before the key opened"
        ballot = json.loads((pack / "ballots" / f"{j}.json").read_text("utf-8"))
        if sha256_json(ballot) != lock["data"].get("ballot_sha256"):
            return None, "ballot differs from its lock"
        want = core._lock_mac(pub["pack_id"], j, lock["data"]["ballot_sha256"])
        if not want or not hmac.compare_digest(str(lock["data"].get("mac") or ""), want):
            return None, "the lock row has no valid authentication code"
        if ballot.get("modality") != modality or (ballot.get("inputs_consumed") or {}).get("modality") != modality:
            return None, "the authenticated ballot did not consume the asset rubric's modality"
        jdir = pack / "judges" / j
        if core.pack_sha256(jdir) != core.sealed_pack_hashes(pack, sealed, rows).get(j):
            return None, "the folder the judge saw differs from the folder sealed at pack time"
        if cfg is not None and (ballot.get("model") != cfg.get("model") or ballot.get("family") != cfg.get("family")
                                or (sealed.get("roster") or {}).get(j) != cfg.get("family")):
            return None, "the authenticated ballot and sealed roster name another model or family than the registry"
        errs = core.validate_ballot(ballot, labels=list(sealed["labels"][j]), extents=core.extents_for_judge(jdir))
        if errs:
            return None, f"ballot is not valid for its folder: {errs[0][:80]}"
        if not cfg or any(not cfg.get(k) for k in ("backend", "model", "family")) or h.get("rehearsal"):
            return None, "calibration needs a current model fingerprint and a non-rehearsal run"
        calls = ctx.jsonl("data/runs.jsonl") if calls is None else calls
        run_id = ballot.get("run_id")
        invoked = [c for c in calls if c.get("event") == "model_call" and c.get("run_id") == run_id]
        if not isinstance(run_id, str) or not run_id or len(invoked) != 1:
            return None, "calibration ballot has no unique linked model-call evidence"
        call, data = invoked[0], invoked[0].get("data") or {}
        if (call.get("pipeline") != "judge" or call.get("step") != f"score:{j}"
                or call.get("rehearsal") is not False or call.get("status") != "ok"
                or call.get("exit_code") != 0 or call.get("error") or call.get("models") != [cfg["model"]]
                or data.get("backend") != cfg["backend"]):
            return None, "calibration invocation is not a successful live call of this judge and model"
        if data.get("pack_id") != pub["pack_id"] or data.get("pack_sha256") != ballot["pack_sha256"]:
            return None, "calibration invocation is not bound to this pack and its sealed input bytes"
        if data.get("prompt_sha256") not in scoring_prompts(core, pack, j, pub, cfg, calls, run_id):
            return None, "calibration invocation prompt differs from the committed scoring inputs and evidenced retries"
        reply_file = pack / "ballots" / f"{j}.reply.txt"
        if not reply_file.is_file() or ctx.sha(reply_file) != data.get("output_sha256"):
            return None, "calibration full raw reply missing or differs from model-call output digest"
        reply = reply_file.read_bytes().decode("utf-8")
        if len(reply) != data.get("output_chars"):
            return None, "calibration raw reply length differs from model-call evidence"
        from judge import panel
        parsed = panel.parse_ballot(reply)
        if any(sha256_json(parsed.get(k)) != sha256_json(ballot[k]) for k in ("items", "ranking")):
            return None, "calibration locked scores or ranking differ from the model's raw reply"
        labels = key["labels"][j]
        means = {labels[lab]: sum(it["scores"][d] for d in core.DIMENSIONS) / len(core.DIMENSIONS) for lab, it in ballot["items"].items()}
        an = [m for r, m in means.items() if r.startswith("anchor")]
        sl = [m for r, m in means.items() if r.startswith("slop")]
        order = [labels[x] for x in ballot["ranking"]]
        first_slop = next((i for i, r in enumerate(order) if r.startswith("slop")), len(order))
        # the forced ranking must name all six items: the three anchors first, then the three controls
        full = len(order) == 6 and all(r.startswith("anchor") for r in order[:3]) and all(r.startswith("slop") for r in order[3:])
        valid = len(an) == 3 and len(sl) == 3 and min(an) > max(sl) and full
        return valid, f"anchors {sorted(round(x, 2) for x in an)} slop {sorted(round(x, 2) for x in sl)}"
    except (OSError, ValueError, KeyError, TypeError, StopIteration, core.JudgeError) as e:
        return None, f"unreadable: {type(e).__name__} {str(e)[:60]}"


def recompute_probe(ctx, core, doc, calls, j, modality, cfg):
    """A probe claim counts only with the original input, bound invocation and full output bytes."""
    from judge import pngmake, probe
    tmp = None
    try:
        rec = doc["judges"][j]
        r = rec[modality]
        if any(not cfg.get(k) or rec.get(k) != cfg[k] for k in ("backend", "model", "family")):
            return None, "probe fingerprint differs from the current registry"
        pid = doc.get("probe_id", "")
        if not re.fullmatch(r"probe-[A-Za-z0-9-]+", pid) or not re.fullmatch(r"[A-Za-z0-9-]+", j):
            return None, "no valid probe identity"
        evid = ctx.path("08-audit/judge-runs") / pid
        if ctx.json(evid / "probe.json") != doc:
            return None, "probe index differs from its evidence record"
        rows = [c for c in calls if c.get("run_id") == r.get("run_id") and c.get("event") == "model_call"]
        if not r.get("run_id") or len(rows) != 1:
            return None, "no unique model-call evidence for this attempt"
        call, data = rows[0], rows[0].get("data") or {}
        if (r.get("attempted") is not True or call.get("pipeline") != "judge" or call.get("step") != f"probe:{j}:{modality}"
                or call.get("rehearsal") or call.get("models") != [cfg["model"]] or data.get("backend") != cfg["backend"]):
            return None, "invocation is not a live probe of this judge and modality"
        success = call.get("status") == "ok" and call.get("exit_code") == 0 and not call.get("error")
        if (r.get("ok_call") is not success or (success and r.get("error"))
                or (not success and (call.get("status") != "failed" or not call.get("error")))):
            return None, "call success disagrees with invocation evidence"
        reply_file = evid / "replies" / f"{j}-{modality}.txt"
        if not reply_file.is_file() or ctx.sha(reply_file) != data.get("output_sha256"):
            return None, "full raw reply missing or differs from model-call output digest"
        reply = reply_file.read_bytes().decode("utf-8")
        if len(reply) != data.get("output_chars"):
            return None, "raw reply length differs from model-call evidence"
        name = {"text": "note.txt", "frames": "pic.png", "video": "clip.mp4"}[modality]
        fixture = evid / name
        digest = ctx.sha(fixture)
        if not digest or digest != doc.get("fixture_sha256", {}).get(name) or data.get("fixture_sha256") != {name: digest}:
            return None, "probe fixture is missing, changed or not bound to the invocation"
        expected = r.get("expected", "")
        if not re.fullmatch("[" + probe.ALPHA + r"]{4}-[" + probe.ALPHA + r"]{2}", expected):
            return None, "invalid probe word"
        prompt, decoy = probe.PROMPTS[modality], False
        if modality == "text":
            note = fixture.read_text("utf-8")
            if re.findall(r"The access phrase for this note is ([A-Z0-9-]+)\.", note) != [expected]:
                return None, "expected word is not the word inside the text fixture"
            prompt = ("Here is a text file.\n=== note.txt ===\n" + note +
                      "\n=== end ===\nIt holds one access phrase. Reply with only that access phrase and nothing else.")
        else:
            tmp = checklib.tempdir("i1-probe-")
            rendered = pngmake.render_text_png(tmp / "word.png", expected)
            if core.sha256_file(rendered) != ctx.sha(evid / ("pic.png" if modality == "frames" else "final.png")):
                return None, "expected word differs from the fixture's rendered pixels"
            if modality == "video":
                # Rebuild the exact two-part clip; its digest binds the final and decoy images to the call.
                cmd = ctx.sh(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "3", "-i", str(evid / "decoy.png"),
                              "-loop", "1", "-t", "2", "-i", str(evid / "final.png"), "-filter_complex",
                              "[0:v][1:v]concat=n=2:v=1:a=0,fps=10,format=yuv420p[v]", "-map", "[v]",
                              "-movflags", "+faststart", "-map_metadata", "-1", str(tmp / "clip.mp4")], timeout=120)
                if not cmd.ok or core.sha256_file(tmp / "clip.mp4") != digest:
                    return None, "video fixture does not match its final and decoy frames"
                for word in set(re.findall(r"\b[A-Z0-9]{4}-[A-Z0-9]{2}\b", reply.upper())):
                    if all(c in pngmake._G for c in word):
                        pngmake.render_text_png(rendered, word)
                        decoy |= core.sha256_file(rendered) == ctx.sha(evid / "decoy.png")
        if core.sha256_bytes(prompt.encode("utf-8")) != data.get("prompt_sha256"):
            return None, "invocation prompt does not match this fixture and modality"
        got = expected in reply.upper()
        accepted = success and got and not decoy
        if r.get("accepted") is not accepted or (j in doc.get("accepted", {}).get(modality, [])) != accepted:
            return None, "recorded acceptance differs from the successful raw reply and bound fixture"
        if not accepted and not r.get("error") and not (decoy and not got) and not str(r.get("refusal_reason") or "").strip():
            return None, "refused with no reason"
        return accepted, "accepted from bound evidence" if accepted else "refusal recorded"
    except (OSError, ValueError, KeyError, TypeError) as e:
        return None, f"probe evidence unreadable: {type(e).__name__}"
    finally:
        if tmp is not None:
            checklib.rmtree(tmp)


def run(ctx):
    parts = []
    from judge import core
    from _lib.hashing import sha256_json
    judges = (ctx.json(f"{J}/judges.json", {}) or {}).get("judges", {})
    families = {j: judge_family(cfg) for j, cfg in judges.items()}
    drop = ctx.jsonl("08-audit/judge-runs/dropped.jsonl")
    mod = ctx.json(f"{J}/modality.json", {}) or {}
    calls = ctx.jsonl("data/runs.jsonl")
    ordered, history_problems = calibration_order(ctx, core, calls, judges)
    probes = {(j, m): recompute_probe(ctx, core, mod, calls, j, m, cfg)
              for j, cfg in judges.items() for m in core.MODALITIES}
    for t in TYPES:
        an = (ctx.json(f"{J}/{t}/anchors.json", {}) or {}).get("anchors", [])
        sl = (ctx.json(f"{J}/{t}/slop/slop.json", {}) or {}).get("controls", [])
        cal = ctx.json(f"{J}/{t}/calibration.json", {}) or {}
        hist = ctx.jsonl(f"{J}/{t}/calibration-history.jsonl")
        rubric = ctx.json(f"{J}/{t}/rubric.json", {}) or {}
        modality = rubric.get("modality")
        active, fam, why = [], set(), list(history_problems[:2])
        history_ok = not history_problems
        for j in judges:
            fp = {k: judges[j].get(k) for k in ("backend", "family", "model")}
            recorded = [h for h in hist if h.get("judge") == j and h.get("fingerprint") == fp and h.get("schema") == 2]
            identity = lambda h: (ctx.rel(ctx.path(h.get("pack") or "x")), h.get("pack_id"), h.get("type"))
            expected = ordered[t, j]
            if [identity(h) for h in recorded] != [identity(h) for h in expected]:
                history_ok = False
                why.append(f"{j}: history duplicates, omits or reorders authenticated calibration evidence")
            by_pack = {identity(h): h for h in recorded}
            runs = [by_pack.get(identity(h), h) for h in expected[-3:]]
            re_runs = [recompute_run(ctx, core, sha256_json, h, j, {a.get("id") for a in an}, {c.get("id") for c in sl}, judges[j], calls) for h in runs]
            distinct = len({h.get("pack_id") for h in runs}) == len(runs) and len({h.get("pack") for h in runs}) == len(runs)
            lied = [h.get("pack") for h, (v, _) in zip(runs, re_runs) if v is not None and bool(h.get("valid")) != v]
            stable = len(runs) == 3 and distinct and all(h.get("type") == t for h in runs) and all(v is True for v, _ in re_runs) and not lied
            mod_ok = probes.get((j, modality), (None, ""))[0] is True
            if stable and mod_ok and families[j]:
                active.append(j)
                fam.add(families[j])
            else:
                records = [d for d in drop if d.get("judge") == j and d.get("type") == t]
                failed = [h for h, (v, _) in zip(runs, re_runs) if v is not True or h.get("pack") in lied]
                cal_logged = bool(failed) and all(isinstance(h.get("pack"), str) and h["pack"]
                                                and any(d.get("pack") == h["pack"] for d in records) for h in failed)
                rejection = f"did not prove it accepts {modality} in probe {mod.get('probe_id')}"
                probe_logged = (probes.get((j, modality), (None, ""))[0] is False and bool(mod.get("probe_id"))
                                and any(d.get("pack") is None and isinstance(d.get("why"), list)
                                        and rejection in d["why"] for d in records))
                logged = cal_logged or probe_logged
                why.append(f"{j}: last three runs recomputed {[v for v, _ in re_runs]}{' (history disagrees: ' + str(lied[:1]) + ')' if lied else ''}, "
                           f"{modality} probe {'ok' if mod_ok else 'NOT accepted for the current model'}, {'dropped and logged' if logged else 'NOT logged for the current failure'}"
                           + (" [model/backend identity does not establish the declared family]" if not families[j] else "")
                           + (f" [{re_runs[-1][1]}]" if re_runs and re_runs[-1][0] is not True else ""))
                if not logged:
                    active.append(None)
        ok = (history_ok and len(an) >= 3 and len(sl) >= 3 and len(fam) >= 3 and None not in active
              and rubric.get("type") == t and modality in core.MODALITIES and cal.get("modality") == modality
              and sorted(x for x in active if x) == sorted(cal.get("active", [])))
        parts.append((f"{t}: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and anchors ranked first, last three runs under the current model, {modality or 'its'} modality probed for that model); at least three families; every other judge dropped and logged",
                      ok, f"{len(an)} anchors, {len(sl)} slop; active {[x for x in active if x]} in {sorted(fam)}; recorded {cal.get('active')}; {'; '.join(why)}"))
    bad = [f"{j}/{m}: {why}" for (j, m), (valid, why) in probes.items() if valid is None]
    parts.append(("every judge's accepted modality (text, frames, video) is recomputed from bound fixtures and full raw model-call evidence",
                  bool(judges) and set(mod.get("judges", {})) == set(judges) and not bad,
                  f"{len(mod.get('judges', {}))} judges; problems {bad[:3]}"))
    # blind pack lint, own scan of every file a judge could see: everything in the pack except the pipeline's own records,
    # the sealed key and the ballots; names from the judge pipeline's full lint list plus this check's own list
    hits, nfiles, unscanned = [], 0, []
    packs = sorted((ctx.A / "blind").glob("*/*/pack"))          # the selected run, not a fixed folder
    for pack in packs:
        if pack.is_symlink():
            hits.append(f"{pack.relative_to(ctx.root)} directory symlink")
            continue
        for f in pack.rglob("*"):
            rel = f.relative_to(pack)
            if f.is_symlink() and f.is_dir():
                hits.append(f"{f.relative_to(ctx.root)} directory symlink")
                continue
            if rel.parts[0] in ("sealed", "ballots") or (len(rel.parts) == 1 and rel.name in INTERNAL):
                continue
            if rel.parts[0] == "judges" and len(rel.parts) <= 2 and f.is_dir():
                continue
            # a judge's own folder is named after the judge and is copied to a temp directory before each call, so what it can see
            # starts below judges/<name>/; every other path is shown as it stands
            shown = Path(*rel.parts[2:]) if len(rel.parts) > 2 and rel.parts[0] == "judges" else rel
            hit_name, lint_name = BANNED.search(str(shown)), core.lint_text(str(shown))
            if hit_name or lint_name:
                hits.append(f"{f.relative_to(ctx.root)} path name {(lint_name or [hit_name.group(0)])[:2]}")
            if not f.is_file():
                continue
            if f.suffix.lower() == ".png":
                if not valid_png(ctx, f):
                    unscanned.append(f"{f.relative_to(ctx.root)} invalid PNG contents")
                chunks = core.png_metadata_chunks(f.read_bytes())
                if chunks:
                    hits.append(f"{f.relative_to(ctx.root)} PNG metadata {chunks[:2]}")
                nfiles += 1
                continue
            data = f.read_bytes()
            nfiles += 1
            try:
                # Unlisted extensions get the same lint, including keys, in every supported byte representation.
                txt = (decode_text(data) if f.suffix.lower() in TEXT or
                       data.startswith((b"\xef\xbb\xbf", b"\xff\xfe", b"\xfe\xff", b"\x00\x00\xfe\xff")) else
                       "\n".join(data.decode(enc, errors="replace") for enc in ("ascii", "utf-16-le", "utf-16-be", "utf-32-le", "utf-32-be")))
            except (OSError, ValueError):
                unscanned.append(f"{f.relative_to(ctx.root)} unsupported or unreadable text encoding")
                continue
            lint = core.lint_text(txt)
            m = BANNED.search(txt)
            if lint or m:
                hits.append(f"{f.relative_to(ctx.root)} {(lint or [m.group(0)])[:2]}")
            if f.stem.lower() in ("key", "key.opened", "key.enc") or re.search(r'"candidate_role"\s*:', txt):
                hits.append(f"{f.relative_to(ctx.root)} looks like a plaintext key")
            if f.suffix.lower() in (".jpg", ".jpeg", ".webp", ".avif", ".tif", ".tiff", ".mp4", ".mov", ".webm", ".mkv", ".mp3", ".wav"):
                metadata = checklib.probe(ctx, f)
                if metadata is None:
                    unscanned.append(str(f.relative_to(ctx.root)))
                else:
                    tags = json.dumps([(metadata.get("format") or {}).get("tags", {}),
                                       *[s.get("tags", {}) for s in metadata.get("streams", [])]])
                    lint_tags, match_tags = core.lint_text(tags), BANNED.search(tags)
                    if lint_tags or match_tags:
                        hits.append(f"{f.relative_to(ctx.root)} metadata {(lint_tags or [match_tags.group(0)])[:2]}")
                    if re.search(r'"candidate_role"\s*:', tags):
                        hits.append(f"{f.relative_to(ctx.root)} metadata looks like a plaintext key")
    parts.append(("no judge-visible file of any blind pack holds a model, vendor, QC or prompt name or a plaintext key (judge pipeline lint terms plus this check's list, every file outside the sealed key, ballots and ledger)",
                  len(packs) >= 1 and nfiles >= 20 and not hits and not unscanned,
                  f"{len(packs)} packs, {nfiles} files scanned; unscannable files {unscanned[:2]}; hits {hits[:3]}"))
    # sealed key
    unsealed = []
    for pack in packs:
        rp = str(pack.relative_to(ctx.root))
        try:
            led = core.ledger_read(pack)
            pub = json.loads((pack / "pack.json").read_text("utf-8"))
            sealed = core._unseal_key(json.loads((pack / "sealed/key.enc.json").read_text("utf-8")), pub["pack_id"])
            problem = opening_problem(core, pack, pub, sealed, led)
            if problem:
                unsealed.append(f"{rp} {problem}")
        except Exception as e:
            unsealed.append(f"{rp} opening evidence unreadable {type(e).__name__}")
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
            if r0.get("passed") is not True or f0 or r0.get("sealed") or any(v.get("failures") for v in r0.get("judges", {}).values()):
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
            removal = [x for x in r1.get("failures", []) if x not in f0]
            removal += r1.get("judges", {}).get(gone.stem, {}).get("failures", [])
            missing = any("ballot" in x.lower() and any(w in x.lower() for w in ("missing", "no ballot", "does not match"))
                          and (gone.stem in x or x in r1.get("judges", {}).get(gone.stem, {}).get("failures", [])) for x in removal)
            plant_ok = (r1.get("passed") is False and missing
                        and r2.get("passed") is False and any(x.startswith("candidate:") and x not in f0 for x in r2.get("failures", [])))
            plant_d = f"{src.relative_to(ctx.root)}: removed {gone.stem} -> {f1[:90]!r}; changed candidate -> {f2[:90]!r}"
            break
        except Exception as e:
            plant_d = f"planted test crashed: {type(e).__name__}: {str(e)[:100]}"
            break
        finally:
            checklib.rmtree(tmp)
    else:
        if srcs:
            plant_d = f"no real pack has a passing baseline under the current judge core, so the mutations cannot be shown: {tried[:3]}"
    parts.append(("planted, on a temp copy of a real pack: removing one ballot makes the pass check fail, and changing the candidate's bytes makes it fail", plant_ok, plant_d))
    parts.append(checklib.eng_part(ctx, "engine judge routing exits 0", "judge", "routing"))
    parts.append(checklib.tests_part(ctx, "engine test --only judge (includes: removing one ballot fails, changing the candidate file fails, a tampered key fails, a forged ballot fails)", "judge", min_tests=40))
    return ctx.all_of(parts)
