"""HG9 (CMD plus HUMAN): independent review done. Recompiles 08-audit/findings.jsonl from the review files and compares it with the file on
disk, checks every package's Sol review is a complete read-only gpt-6.1-sol session with the transcript bytes on record, finds no open BLOCK,
checks that each tracked BLOCK names a rubric row that exists, re-verifies the CODE gate for every check file and the verifier core, and
waits for Devin's record that he has read the findings. This check runs after every other check of the run."""
import json
import re

from verify import codegate, findings
from _lib.hashing import sha256_file


def run(ctx):
    parts = []
    sh = ctx.shared
    root = ctx.root
    disk = findings.read(root)
    # every non-empty line of the file on disk is a JSON object (a torn or malformed line fails here, it is not skipped)
    raw = [ln for ln in ctx.text(findings.FINDINGS).splitlines() if ln.strip()]
    strict = ctx.jsonl(findings.FINDINGS, strict=False)
    fresh = findings.compile_findings(root)
    key = lambda rows: sorted(json.dumps({k: v for k, v in r.items()}, sort_keys=True) for r in rows)
    parts.append(("08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses",
                  bool(disk) and len(raw) == len(strict) == len(disk) and key(disk) == key(fresh),
                  f"{len(raw)} lines, {len(strict)} parse, {len(disk)} rows read, {len(fresh)} compiled"))
    sev_ok, st_ok = {"BLOCK", "WARN", "NIT"}, {"fixed", "false", "tracked", "open", "partial", "no_change_needed"}
    odd = [str(r.get("id")) for r in fresh + disk if r.get("kind") != "review" and (r.get("severity") not in sev_ok or r.get("status") not in st_ok)]
    parts.append(("every finding row has a known severity (BLOCK, WARN, NIT) and a known status, spelled exactly", not odd, f"unknown {odd[:3]}"))
    s = findings.summary(fresh)
    reviews = [r for r in fresh if r.get("kind") == "review"]
    bad = []
    for r in reviews:
        p = root / str(r.get("transcript") or "")
        if not (r.get("complete") and r.get("model_ok") and r.get("read_only") and r.get("exit") == 0 and r.get("final_answer")) \
                or not r.get("transcript") or not p.is_file() or sha256_file(p) != r.get("transcript_sha256"):
            bad.append(r.get("package"))
    pk = sorted(str(r.get("package")) for r in reviews)
    parts.append(("P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, and the transcript hashes as recorded",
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
    ps = findings.summary(plant)
    parts.append(("planted: one open and one fixed BLOCK are told apart by this check's summary", ps["open_block"] == ["X-B1"], str(ps["open_block"])))
    return checklib_human(ctx, parts)


def checklib_human(ctx, parts):
    from verify import checklib
    return checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")
