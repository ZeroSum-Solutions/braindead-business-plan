"""08-audit/findings.jsonl: every Sol review finding for the build, with its severity and its state.

The source is what each package builder wrote after its Sol review: `08-audit/reviews/Pnn-sol.md` (the transcript, kept
verbatim, with an `.exit` file) and `Pnn-fixes.md` (one row per finding: verdict and fix). `compile_findings` reads those
files and writes one row per finding and one `review` row per package. Rows for packages outside P01..P12 (this
package's own review rounds) are kept as they are.

Status of a finding:
  fixed      the fix is in the tree and a test or a command covers it.
  false      the builder showed the finding is wrong (the reason is in the fixes file).
  tracked    a BLOCK whose remainder is a named rubric row that is scored on its own (a person's record, a panel run).
             It stays visible here and cannot hide: the row scores 0 until the remainder is done.
  open       anything else. An open BLOCK fails hard gate HG9.

Round fixes: findings of a review round outside P01..P12 (P13, this build's own rounds) live in the ledger as they were
written. `08-audit/reviews/P13-fixes.md` (same table layout as Pnn-fixes.md, one row per finding id) updates them: a row
replaces the status, verdict and fix only for the same id, severity and cause (or fingerprint). Duplicate dispositions are refused.

Source binding: a Sol review is bound to the bytes it reviewed by `08-audit/reviews/confirm/Pnn-confirm.json`
(`review-confirm-v1`): a file-hash manifest taken at review time and a read-only gpt-6.1-sol transcript that prints the
manifest token (`manifest@<16 hex>`) in its own answer and ends `VERDICT: CLEAN`. `confirmation()` reads and enforces
it: every listed file must still hash as recorded, and the transcript must pass the same checks as a CODE gate record.
`SOURCE_BINDING` findings close only when all twelve packages hold a valid record.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from _lib.atomic import atomic_write_bytes
from _lib.hashing import canonical_json, sha256_file, sha256_json

from .disposition_migrations import MIGRATED_DISPOSITIONS

REVIEWS = "08-audit/reviews"
CONFIRM = "08-audit/reviews/confirm"
# review rounds outside P01..P12 whose rows live in the ledger; `<round>-fixes.md` updates them by id
ROUND_FIXES = {"P13": "08-audit/reviews/P13-fixes.md"}
# findings that say "the reviews are not bound to the reviewed bytes"; they close only when every package has a valid confirmation
SOURCE_BINDING = ("P13-HGb-9.3", "P13-find-source-binding", "P13S-B5")
FINDINGS = "08-audit/findings.jsonl"
PACKAGES = [f"P{n:02d}" for n in range(1, 13)]

# A BLOCK that is fixed as far as the code can go and whose rest is a scored rubric row. Source: the Pnn-fixes.md verdict
# PARTIAL, which names the row. Each entry is checked against the file text by `compile_findings` (the id must exist).
TRACKED: dict[str, list[str]] = {
    "P03-B5": ["C1"],      # watchlist approval is a person's reply; hooks need spoken openers
    "P03-B6": ["C4"],      # the digest panel is scored by C4 and I2
    "P04-B3": ["C2"],      # DeepSeek spend approval: without one the pipeline uses Sonnet
    "P04-B7": ["C2", "I2"],  # the script panel is P10's, scored by C2 and I2
}

_SEV = {"B": "BLOCK", "W": "WARN", "N": "NIT"}

# P11's first Sol run (08-audit/reviews/P11-sol.md) ended with a transcript only: no findings, no exit file. This package ran
# the same review again; the rerun is the P11 review record and its bullets are findings that stay open until a fix is recorded.
RERUNS = {"P11": "08-audit/checks/reviews/transcripts/P11-sol.md"}


def _sev_from(text: str) -> str | None:
    m = re.search(r"\b(BLOCK|WARN|NIT)\b", text)
    return m.group(1) if m else None


_UNRESOLVED = re.compile(r"\b(not|un)\s*-?(fixed|resolved|closed|mine)\b|\bunresolved\b|\bopen\b|\bpending\b|\bdeferred\b|\btodo\b"
                         r"|\bwon'?t fix\b|\bperson\b|\bnot (yet )?done\b")


def _status(verdict: str) -> str:
    """Map a builder's verdict to a state. Only the leading verdict word decides false/real; a qualifier that says the
    fix is partial or not done (\"REAL (partly)\", \"CONFIRMED, not fixed\", \"REAL, PERSON\") never reads as fixed."""
    v = re.sub(r"\s+", " ", verdict.lower()).strip(" .*_")
    head = re.match(r"(false|partial|partly|real|confirmed|fixed)\b", v)
    if not head:
        return "open"
    word = head.group(1)
    if word == "false":
        return "false"
    if word in ("partial", "partly") or re.search(r"\bpart(ial|ly)\b", v):
        return "partial"
    if _UNRESOLVED.search(v):
        return "open"
    return "fixed"


def _cells(line: str) -> list[str]:
    safe = line.strip().replace("\\|", "\x00")      # an escaped pipe (`\|`) is text, not a column break
    return [c.replace("\x00", "|").strip() for c in safe.strip("|").split("|")]


def parse_fixes(text: str, package: str) -> list[dict]:
    """Rows of one Pnn-fixes.md. Handles the three layouts the builders used: a table with a header, a table whose
    header is `Finding | Verdict | ...`, and `B1 file:line text. VERDICT.` paragraphs."""
    rows: list[dict] = []
    lines = text.splitlines()
    heading_sev: str | None = None
    cols: list[str] | None = None
    seq = 0
    last_para: dict | None = None
    for ln in lines:
        if last_para is not None and ln.startswith("Fix:"):
            last_para["fix"] = ln[4:].strip()[:300]
            last_para = None
            continue
        h = re.match(r"^#{1,4}\s*(.*)$", ln)
        if h:
            heading_sev = _sev_from(h.group(1).upper()) or heading_sev
            cols = None
            continue
        if ln.startswith("|"):
            cs = _cells(ln)
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cs):
                continue
            low = [c.lower() for c in cs]
            if any(c in ("finding", "#") for c in low[:2]) and "verdict" in low:
                cols = low
                continue
            if cols is None and not re.match(r"^[BWN]-?\d+$", cs[0]):
                continue
            row = dict(zip(cols or ["#", "finding", "verdict", "fix"], cs))   # headerless: id | finding | verdict | fix
            raw_id = cs[0]
            title = row.get("finding") or (cs[1] if len(cs) > 1 else "")
            if not title and "#" in row:
                title = cs[1]
            verdict = row.get("verdict", "")
            sev = _sev_from((row.get("sev", "") or "").upper()) or _sev_from(verdict.upper()) or heading_sev
            m = re.match(r"^([BWN])-?(\d+)\b", raw_id)
            if m:
                sev = _SEV[m.group(1)]
                rid = f"{package}-{m.group(1)}{int(m.group(2))}"
            else:
                seq += 1
                rid = f"{package}-{(sev or 'X')[0]}{raw_id}" if raw_id.isdigit() else f"{package}-{raw_id}"
            rows.append({"id": rid, "package": package, "severity": sev or "WARN", "title": title,
                         "status": _status(verdict), "verdict": verdict[:60], "fix": (row.get("fix") or "")[:300],
                         "disposition_sha256": sha256_json(row),
                         **({"fingerprint": row["fingerprint"]} if "fingerprint" in row else {})})
            continue
        m = re.match(r"^([BWN])(\d+)\s+(.+?)\s+((?:CONFIRMED|PARTLY|PARTIAL|FALSE|REAL|FIXED)\b.*?)\.?\s*$", ln)
        if m:
            last_para = {"id": f"{package}-{m.group(1)}{int(m.group(2))}", "package": package, "severity": _SEV[m.group(1)],
                         "title": m.group(3), "status": _status(m.group(4)), "verdict": m.group(4)[:60], "fix": ""}
            rows.append(last_para)
    # A table with no header row whose rows start with a finding id (`| B1 | text | VERDICT |`) is read as
    # id | finding | verdict | fix. A verdict that reads as fixed but records no fix stays open: the fix is the proof.
    for r in rows:
        if r["status"] == "fixed" and not str(r.get("fix") or "").strip():
            r["status"] = "open"
    return rows


def final_answer(text: str) -> str:
    """The model's last answer in a codex transcript: the text after the last `codex` line up to `tokens used`, or, when
    that is empty, the text codex prints after the `tokens used` count. Prompt text and tool output are never in it."""
    i = text.rfind("\ncodex\n")
    if i < 0:
        return ""
    body = text[i + len("\ncodex\n"):]
    j = body.find("\ntokens used")
    if j < 0:
        return body if not body.startswith("tokens used") else re.sub(r"^tokens used\n[\d,]*\n?", "", body)
    before = body[:j] if not body.startswith("tokens used") else ""
    if before.strip():
        return before
    after = body[j + 1:] if not body.startswith("tokens used") else body
    return re.sub(r"^tokens used\n[\d,]*\n?", "", after)


_NONE = re.compile(r"(?im)^\W*no (blocking )?(findings|issues|problems)( found)?\b")
_BULLET = re.compile(r"(?m)^\s*[-*]\s*\**(BLOCK|WARN|NIT)\b\**\s*(.+)$")


def sol_counts(root: Path, package: str) -> dict[str, int]:
    """How many BLOCK, WARN and NIT bullets the package's Sol final answer holds (the reviewer's own list)."""
    p = Path(root) / REVIEWS / f"{package}-sol.md"
    n = {"BLOCK": 0, "WARN": 0, "NIT": 0}
    if p.is_file():
        for m in _BULLET.finditer(final_answer(p.read_text(encoding="utf-8", errors="replace"))):
            n[m.group(1)] += 1
    return n


_LOCATION = re.compile(r"([\w./-]+\.[\w-]+):(\d+)")


def finding_fingerprint(severity: str, title: str) -> str:
    """Stable identity from the reviewer's full finding, including locations and cause, without Markdown links."""
    plain = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", title)
    return sha256_json({"severity": severity, "finding": re.sub(r"\s+", " ", plain).strip()})


def _disposition_matches(row: dict, severity: str, title: str) -> bool:
    fingerprint = finding_fingerprint(severity, title)
    if "fingerprint" in row:
        return row["fingerprint"] == fingerprint
    migrated = MIGRATED_DISPOSITIONS.get(row["id"])
    if migrated is not None:
        return migrated == (fingerprint, row.get("disposition_sha256"))
    return _same_finding(row["title"], title)


def _same_finding(disposition: str, finding: str) -> bool:
    """Require the same cause as well as matching primary locations when both are supplied.
    Numbering and a shared file:line alone are not finding identity."""
    a, b = _LOCATION.search(disposition), _LOCATION.search(finding)
    if a and b:
        ap, bp = a.group(1), b.group(1)
        if a.group(2) != b.group(2) or not (ap == bp or ap.endswith("/" + bp) or bp.endswith("/" + ap)):
            return False

    def title(text):
        text = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", text)
        text = _LOCATION.sub("", text, count=1)
        text = re.sub(r"^[BWN]-?\d+\s+", "", text)
        return re.sub(r"\s+", " ", text).strip(" .:*`[]").casefold()

    return bool(title(disposition)) and title(disposition) == title(finding)


def manifest_for(root: Path, rels: list[str]) -> tuple[dict[str, str], str]:
    """The file-hash manifest of `rels` now and its token. The token goes into the reviewer's prompt before the review;
    a record is valid only when the reviewer's own answer prints it."""
    files = {rel: sha256_file(Path(root) / rel) for rel in sorted(set(rels))}
    return files, "manifest@" + sha256_json(files)[:16]


def confirmation(root: Path, package: str) -> dict:
    """State of the review-confirm record of one package: {present, ok, reason, files}. A missing record is not ok and is
    not an error (nothing is bound yet); a present record that fails any test is an error the compile turns into an open BLOCK."""
    from . import codegate
    root = Path(root)
    p = root / CONFIRM / f"{package}-confirm.json"
    out = {"present": p.is_file(), "ok": False, "reason": "no confirmation record", "files": 0}
    if not p.is_file():
        return out
    try:
        rec = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        out["reason"] = "the confirmation record is not valid JSON"
        return out
    files = rec.get("files") if isinstance(rec, dict) else None
    if not isinstance(rec, dict) or rec.get("schema") != "review-confirm-v1" or rec.get("package") != package \
            or rec.get("verdict") != "clean" or not isinstance(files, dict) or not files:
        out["reason"] = "the record is not a review-confirm-v1 record for this package with a clean verdict and a file manifest"
        return out
    out["files"] = len(files)
    base = root.resolve()
    for rel, want in sorted(files.items()):
        if not isinstance(rel, str) or not isinstance(want, str) or Path(rel).is_absolute() or ".." in Path(rel).parts:
            out["reason"] = f"unsafe path or hash in the manifest: {str(rel)[:60]}"
            return out
        f = root / rel
        try:
            f.resolve().relative_to(base)
        except ValueError:
            out["reason"] = f"{rel} resolves outside the repo"
            return out
        if not f.is_file():
            out["reason"] = f"{rel} no longer exists"
            return out
        if sha256_file(f) != want:
            out["reason"] = f"{rel} changed after the reviewed bytes were recorded"
            return out
    if rec.get("manifest_sha256") != sha256_json(files):
        out["reason"] = "manifest_sha256 does not match the file list"
        return out
    ok, why = codegate._check_transcript(root, rec, "manifest@" + sha256_json(files)[:16],
                                       covered_files=list(files))
    out["ok"], out["reason"] = ok, why
    return out


def review_row(root: Path, package: str) -> dict:
    d = Path(root) / REVIEWS
    sol = d / f"{package}-sol.md"
    exitf = d / f"{package}-sol.exit"
    rel = f"{REVIEWS}/{package}-sol.md"
    if package in RERUNS and (Path(root) / RERUNS[package]).is_file():
        sol = Path(root) / RERUNS[package]
        exitf = sol.with_suffix(".exit")
        rel = RERUNS[package]
    row = {"kind": "review", "id": f"{package}-sol", "package": package, "transcript": rel,
           "transcript_sha256": sha256_file(sol) if sol.is_file() else None, "exit": None, "complete": False}
    if exitf.is_file():
        txt = exitf.read_text(encoding="utf-8").strip()
        m = re.search(r"-?\d+", txt)
        row["exit"] = int(m.group()) if m else None
    if sol.is_file():
        full = sol.read_text(encoding="utf-8", errors="replace")
        head = full[:4000]
        row["model_ok"] = "model: gpt-6.1-sol" in head
        row["read_only"] = "sandbox: read-only" in head
        fa = final_answer(full)
        # an answer is a BLOCK/WARN/NIT bullet list or an explicit "no findings" line, not just text after the usage footer
        row["final_answer"] = bool(_BULLET.search(fa) or _NONE.search(fa))
        row["complete"] = bool(row["model_ok"] and row["read_only"] and row["exit"] == 0 and row["final_answer"])
    if package in PACKAGES:
        c = confirmation(root, package)
        row["source_bound"], row["source_reason"] = c["ok"], c["reason"]
    return row


def parse_rerun(root: Path, package: str) -> list[dict]:
    """The bullets of the final answer of a rerun transcript: `- BLOCK [file:line](link): text`. All start open."""
    p = Path(root) / RERUNS[package]
    if not p.is_file():
        return []
    body = final_answer(p.read_text(encoding="utf-8", errors="replace"))
    rows, n = [], {"BLOCK": 0, "WARN": 0, "NIT": 0}
    for m in _BULLET.finditer(body):
        sev = m.group(1)
        n[sev] += 1
        txt = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", m.group(2))
        rows.append({"id": f"{package}R-{sev[0]}{n[sev]}", "package": package, "severity": sev, "title": txt,
                     "fingerprint": finding_fingerprint(sev, txt),
                     "status": "open", "verdict": "rerun finding, no fix recorded", "fix": "", "source": RERUNS[package]})
    return rows


def _unaccounted(pk: str, sev: str, k: int, why: str) -> dict:
    return {"id": f"{pk}-{sev[0]}-unaccounted-{k}", "package": pk, "severity": sev, "title": why, "status": "open",
            "verdict": "no disposition recorded", "fix": "", "source": f"{REVIEWS}/{pk}-sol.md"}


def compile_findings(root: Path) -> list[dict]:
    """Reviewer findings first: every BLOCK, WARN and NIT bullet in a package's Sol final answer must have a row in
    Pnn-fixes.md (B1..Bn, W1..Wn in Sol's order); one with no row is an open finding. A rerun's bullets start open and
    close only through a `PnnR-fixes.md` written the same way."""
    root = Path(root)
    out: list[dict] = []
    for pk in PACKAGES:
        out.append(review_row(root, pk))
        if pk in RERUNS:
            rr = parse_rerun(root, pk)
            out.extend(rr)
            rfx = root / REVIEWS / f"{pk}R-fixes.md"
            if rfx.is_file():
                fixes = parse_fixes(rfx.read_text(encoding="utf-8"), f"{pk}R")
                for r in fixes:
                    candidates = [f for f in rr if f["severity"] == r["severity"] and _disposition_matches(r, f["severity"], f["title"])]
                    if len(candidates) == 1 and candidates[0]["id"] == r["id"] and sum(f["id"] == r["id"] for f in fixes) == 1:
                        r["fingerprint"] = candidates[0]["fingerprint"]
                        r["source"] = f"{REVIEWS}/{pk}R-fixes.md"
                        out.append(r)
        fx = root / REVIEWS / f"{pk}-fixes.md"
        got: list[dict] = []
        if fx.is_file():
            got = parse_fixes(fx.read_text(encoding="utf-8"), pk)
        ids = [r["id"] for r in got]
        dup = sorted({i for i in ids if ids.count(i) > 1})
        for i in dup:                                # two rows with one id collapse to one in `current()`: reject them
            out.append({"id": f"{pk}-duplicate-{i.split('-', 1)[-1]}", "package": pk, "severity": "BLOCK", "status": "open",
                        "title": f"{pk}-fixes.md has {ids.count(i)} rows with the id {i}", "verdict": "duplicate disposition id",
                        "fix": "", "source": f"{REVIEWS}/{pk}-fixes.md"})
        unaccounted = []
        if pk not in RERUNS:
            sol = root / REVIEWS / f"{pk}-sol.md"
            bullets = list(_BULLET.finditer(final_answer(sol.read_text(encoding="utf-8", errors="replace")))) if sol.is_file() else []
            matches: dict[int, list[str]] = {}
            for r in got:
                if r["id"] in dup:
                    continue
                candidates = [i for i, b in enumerate(bullets)
                              if b.group(1) == r["severity"] and _disposition_matches(r, b.group(1), b.group(2))]
                if len(candidates) == 1:
                    matches.setdefault(candidates[0], []).append(r["id"])
                    b = bullets[candidates[0]]
                    r["fingerprint"] = finding_fingerprint(b.group(1), b.group(2))
            matched = {i for i, ids in matches.items() if len(ids) == 1}
            counts = {"BLOCK": 0, "WARN": 0, "NIT": 0}
            for i, b in enumerate(bullets):
                sev = b.group(1)
                counts[sev] += 1
                if i not in matched:
                    unaccounted.append(_unaccounted(pk, sev, counts[sev], f"No disposition matches Sol's {sev} finding: {b.group(2)[:200]}"))
        for r in got:
            r["source"] = f"{REVIEWS}/{pk}-fixes.md"
            if r["id"] in TRACKED and r["severity"] == "BLOCK" and r["status"] in ("partial", "open"):
                r["status"] = "tracked"
                r["tracked_by"] = TRACKED[r["id"]]
            out.append(r)
        out.extend(unaccounted)                      # a disposition cannot overwrite a synthetic open finding by reusing its id
    old = read(root)
    # a bad confirmation record is an open BLOCK; a missing one binds nothing and adds no row (the SOURCE_BINDING findings stay open)
    reviews = {r["package"]: r for r in out if r.get("kind") == "review"}
    for pk in PACKAGES:
        c = confirmation(root, pk)
        if c["present"] and not c["ok"]:
            out.append({"id": f"{pk}-confirm-invalid", "package": pk, "severity": "BLOCK", "status": "open", "fix": "",
                        "title": f"the review confirmation record of {pk} fails: {c['reason']}", "verdict": "invalid confirmation",
                        "source": f"{CONFIRM}/{pk}-confirm.json"})
    bound_all = all(reviews[pk].get("source_bound") for pk in PACKAGES if pk in reviews) and len(reviews) == len(PACKAGES)
    by_old = {}
    for r in old:
        by_old[r.get("id")] = r                       # the latest ledger row of an id is its base
    for pk, rel in ROUND_FIXES.items():
        fx = root / rel
        fixes = parse_fixes(fx.read_text(encoding="utf-8"), pk) if fx.is_file() else []
        by_id: dict[str, list[dict]] = {}
        for r in fixes:
            by_id.setdefault(r["id"], []).append(r)
        managed = set(by_id) | {rid for rid, base in by_old.items() if base.get("source") == rel}
        for rid in sorted(managed):
            base = by_old.get(rid)
            if base is None:
                continue                              # a round-fix row only updates a finding the ledger already holds
            row = dict(base)
            # Retain the pre-disposition state across compiles. Old compiled rows without this
            # field cannot authenticate a previous close after its disposition is removed.
            original = base.get("original_status", "open" if base.get("source") == rel else base.get("status", "open"))
            row.update({"original_status": original, "source": rel, "status": original,
                        "verdict": "no current round disposition", "fix": ""})
            candidates = by_id.get(rid, [])
            if candidates:
                r = candidates[0]
                if (len(candidates) == 1 and r["severity"] == base.get("severity")
                        and _disposition_matches(r, base["severity"], base.get("title", ""))):
                    row.update({"status": r["status"], "verdict": r["verdict"], "fix": r["fix"]})
                else:
                    row.update({"status": "open", "verdict": "round disposition rejected: duplicate id or different finding"})
            if row["id"] in SOURCE_BINDING and row["status"] in ("fixed", "false", "no_change_needed") and not bound_all:
                row["status"] = "open"
                row["verdict"] = "needs a valid confirmation record for every package"
            out.append(row)
    seen = {r["id"] for r in out if r.get("kind") != "review"}
    for tid in sorted(TRACKED):
        if tid not in seen:
            out.append({"id": tid, "package": tid.split("-")[0], "severity": "BLOCK", "status": "open", "fix": "",
                        "title": "TRACKED names a finding that is not in the fixes file", "verdict": "stale TRACKED entry",
                        "source": "03-pipelines/verify/findings.py"})
    prefixes = tuple(f"{pk}-" for pk in PACKAGES) + tuple(f"{pk}R-" for pk in RERUNS)
    keep = [r for r in old if r.get("package") not in PACKAGES and r.get("kind") != "review"
            and not str(r.get("id", "")).startswith(prefixes) and r.get("id") not in seen]
    return out + keep


def read(root: Path) -> list[dict]:
    p = Path(root) / FINDINGS
    rows = []
    try:
        text = p.read_text(encoding="utf-8")
    except OSError:
        return rows
    for n, ln in enumerate(text.splitlines(), 1):
        if not ln.strip():
            continue
        try:
            r = json.loads(ln)
        except ValueError:
            r = None
        if not isinstance(r, dict):                   # a damaged line fails closed: it reads as an open BLOCK
            r = {"id": f"{FINDINGS}:{n}", "severity": "BLOCK", "status": "open", "title": "line is not a JSON object"}
        rows.append(r)
    return rows


def write(root: Path, rows: list[dict]) -> Path:
    p = Path(root) / FINDINGS
    atomic_write_bytes(p, b"".join(canonical_json(r) + b"\n" for r in rows))
    return p


def current(rows: list[dict]) -> dict[str, dict]:
    """id -> latest row (a later row for the same id supersedes an earlier one)."""
    cur: dict[str, dict] = {}
    for r in rows:
        if r.get("kind") != "review" and r.get("id"):
            cur[r["id"]] = r
    return cur


def summary(rows: list[dict]) -> dict:
    cur = list(current(rows).values())
    by = {}
    for sev in ("BLOCK", "WARN", "NIT"):
        by[sev] = {s: sum(1 for r in cur if r.get("severity") == sev and r.get("status") == s)
                   for s in ("fixed", "false", "tracked", "partial", "open", "closed-after-escalation")}
    reviews = [r for r in rows if r.get("kind") == "review"]
    return {"findings": len(cur), "by_severity": by,
            "open_block": [r["id"] for r in cur if r.get("severity") == "BLOCK"
                           and r.get("status") not in ("fixed", "false", "tracked", "closed-after-escalation")],
            "tracked_block": [r["id"] for r in cur if r.get("severity") == "BLOCK" and r.get("status") == "tracked"],
            "reviews": len(reviews), "reviews_incomplete": [r["package"] for r in reviews if not r.get("complete")],
            "reviews_unbound": [r["package"] for r in reviews if not r.get("source_bound")]}
