"""Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.

The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
report of itself.
"""
from __future__ import annotations

import json
import re
import shutil
import statistics
import sys
import tempfile
from pathlib import Path

PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?(?:\s*[:\-]?\s+(.*))?\s*$")


class MeasureError(RuntimeError):
    """A measurement command failed (missing file, non-zero exit, timeout). Raised so the check scores 0 instead of reading
    an empty result as a clean one."""


def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail.
    A command that failed (non-zero exit, timeout) or printed no part line adds a failing part."""
    out: list[tuple[str, bool, str]] = []
    lines = cmd.lines()
    for i, ln in enumerate(lines):
        m = PART.match(ln)
        if not m:
            continue
        tag, name = m.group(1).upper(), (m.group(2) or "").strip() or "(unnamed)"
        if tag == "WARN" and not warn_ok:
            ok = False
        else:
            ok = tag in ("PASS", "OK", "WARN")
        detail = ""
        if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
            detail = lines[i + 1].strip()
        out.append((name[:140], ok, detail[:240]))
    if not out:
        out.append(("the command printed PASS/FAIL lines", False, f"no part line; exit {cmd.rc}"))
    if not cmd.ok:
        out.append(("the command finished with exit 0", False, f"exit {cmd.rc}{' (timed out)' if cmd.timed_out else ''}"))
    return out


def probe(ctx, path) -> dict | None:
    """ffprobe the file ourselves (not the pipeline's report)."""
    p = ctx.path(path)
    if not p.is_file():
        return None
    ctx.sha(p)
    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    if not c.ok:
        return None
    try:
        return json.loads(c.out[c.out.find("{"):])
    except ValueError:
        return None


def video_stream(pr: dict) -> dict:
    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})


def audio_stream(pr: dict) -> dict:
    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})


def fps(stream: dict) -> float | None:
    try:
        a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
        return int(a) / int(b) if int(b) else None
    except (ValueError, ZeroDivisionError):
        return None


def loudness(ctx, path) -> dict | None:
    """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    p = ctx.path(path)
    if not p.is_file():
        return None
    ctx.sha(p)
    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    if not c.ok:
        return None
    tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    if not i:
        return None
    return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}


def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines. An empty
    list means the filter ran over the whole file and found nothing; a missing file or a failed run raises MeasureError."""
    p = ctx.path(path)
    if not p.is_file():
        raise MeasureError(f"{filt.split('=')[0]}: {ctx.rel(p)} does not exist")
    ctx.sha(p)
    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
    if not c.ok:
        raise MeasureError(f"{filt.split('=')[0]} on {ctx.rel(p)} failed: exit {c.rc}; {c.out.strip()[-200:]}")
    return [ln for ln in c.lines() if re.search(rx, ln)]


def median(xs):
    return statistics.median(xs) if xs else None


def tempdir(prefix: str = "verify-") -> Path:
    return Path(tempfile.mkdtemp(prefix=prefix))


def rmtree(p: Path) -> None:
    shutil.rmtree(p, ignore_errors=True)


def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
    return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]


def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
    es = qc_checks(qc, *rubrics)
    bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
    return (bool(es) and not bad), bad


def count_words(s: str) -> int:
    return len(re.findall(r"[A-Za-z0-9'’\-]+", s))


def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = (), require: tuple = ()) -> tuple[str, bool, str]:
    """Run installed pytest over `paths`, offline with temporary caches, and return a part. It passes only when pytest exits 0, at least `min_tests`
    passed, NO test was skipped, expected-failed, deselected or errored (a green run that did not run a test proves nothing
    about it), and every name in `require` is the name of a test that PASSED in this run. A `require` entry is a test
    function name, or a node-id fragment such as `test_b2.py::VersionTwo::test_x`. A caller that knows which tests its row
    needs names them: fifteen unrelated passing tests cannot stand in for the planted-mutation tests (RUBRIC B1 to B5)."""
    # Create scratch in the child so wrappers that set TMPDIR or sandbox writes keep it inside their own boundary.
    launch = '''import os, runpy, tempfile
with tempfile.TemporaryDirectory(prefix="verify-pytest-") as scratch:
    for name, subdir in {"TMPDIR": "", "UV_CACHE_DIR": "uv-cache", "UV_PYTHON_INSTALL_DIR": "python",
                         "XDG_CACHE_HOME": "cache", "PIP_CACHE_DIR": "pip-cache", "PYTHONUSERBASE": "user"}.items():
        os.environ[name] = os.path.join(scratch, subdir)
    os.environ.update(UV_OFFLINE="1", UV_PYTHON_DOWNLOADS="never", PIP_NO_INDEX="1", PYTHONDONTWRITEBYTECODE="1")
    tempfile.tempdir = scratch
    runpy.run_module("pytest", run_name="__main__")
'''
    argv = [sys.executable, "-B", "-c", launch, "-q", "-p", "no:cacheprovider",
            "-rA", *extra, *paths]
    c = ctx.sh(argv, timeout=900)
    # Captured test stdout precedes pytest's own final report and proves no result.
    headers = list(re.finditer(r"^=+ short test summary info =+[ \t]*$", c.out, re.M))
    report = c.out[headers[-1].end():] if headers else ""
    summaries = re.findall(r"^(?:=+ )?\d+ [^\n]+ in \d+(?:\.\d+)?s[^\n]*$", report, re.M)
    summary = summaries[-1] if summaries else ""
    m = re.search(r"(\d+) passed", summary)
    f = re.search(r"(\d+) failed", summary)
    n = int(m.group(1)) if m else 0
    failed = re.findall(r"^FAILED (\S+)", report, re.M)
    passed_ids = re.findall(r"^PASSED (\S+)", report, re.M)
    passed_names = {i.split("[", 1)[0].split("::")[-1] for i in passed_ids}
    not_run = {k: int(v) for v, k in re.findall(r"(\d+) (skipped|xfailed|xpassed|deselected|errors?)\b", summary)}
    missing = [r for r in require if r not in passed_names and not ("::" in r and any(
        re.search(r"(?:^|/|::)" + re.escape(r) + r"(?=$|::)", i.split("[", 1)[0]) for i in passed_ids))]
    ok = c.ok and n >= min_tests and not f and not not_run and not missing
    detail = f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "")
    if not_run:
        detail += f"; not run or not clean: {not_run}"
    if require:
        detail += f"; named tests passed {len(require) - len(missing)}/{len(require)}" + (f", missing {missing[:4]}" if missing else "")
    return (name, ok, detail + f"; exit {c.rc}" + ("; timed out" if c.timed_out else "") + ("; truncated" if c.truncated else ""))


def cmd_json(cmd):
    """The first JSON object in a command's output, or {}."""
    out = cmd.out
    i = out.find("{")
    if i < 0:
        return {}
    try:
        return json.loads(out[i:])
    except ValueError:
        dec = json.JSONDecoder()
        try:
            return dec.raw_decode(out[i:])[0]
        except ValueError:
            return {}


def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
    return (name, bool(ok), detail[:240])


def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing).

    Only a record that `decisions.status` re-verified on Slack (state `recorded` in `ctx.shared.dec`, see
    decisions.verify_row) clears the wait. A call that names no record id cannot pass: a bare ledger row such as
    {"decision": "approve", "carrier": "slack_thread"} is not a signed record.

    A record whose carrier is another pipeline (the gate ledger for B3 and D6, the product tick for E2, the watchlist
    approval for C1) is passed as `external=True` only when the check itself just re-verified that carrier from the
    live thread and bytes; a check that has no pending item and did not verify its carrier cannot pass by saying so."""
    r = ctx.all_of(parts)
    if not r["passed"]:
        return r
    dec = getattr(ctx.shared, "dec", {}) or {}
    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
    if not record_ids and not external and not pending:
        pending = ["no re-verified signed record is named for this row (a ledger row alone does not count; the check must "
                   "name a decisions record id)"]
    if pending:
        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
    return r


def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
    import subprocess
    from _lib import envsafe
    if len(images) != 1 or not questions:          # the questions name one state key `frame`: one image per call
        return None
    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
                          "images": {k: str(v) for k, v in images.items()}})
    env, _ = envsafe.clean_env(keep=("TYPESAFE_API_KEY",))        # no billed key or posting token reaches the child
    try:
        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
        if not isinstance(ans, dict) or not set(questions) <= set(ans):
            return None
        return {q: float(ans[q]["noul"]) for q in questions}
    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
        return None


def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
    """Re-hash every output and every hashed input listed in `<reldir>/manifest.json` from the bytes. Paths resolve
    against the manifest's own folder only; a listed output, or a listed input that carries a sha256, that is missing
    fails. An input without a path (an asset id) is not a file to re-hash."""
    man = ctx.json(f"{reldir}/{fname}", {}) or {}
    if not isinstance(man, dict):
        man = {}
    base = ctx.path(reldir)
    bad, n = [], 0
    for side in ("outputs", "inputs"):
        for e in man.get(side, []) or []:
            if not isinstance(e, dict):
                bad.append(f"{side} entry {str(e)[:40]} is not an object")
                continue
            p = e.get("path") or ""
            if not p:
                if side == "outputs":
                    bad.append("an output has no path")
                continue
            f = base / p
            if not f.is_file():
                if side == "outputs" or e.get("sha256"):
                    bad.append(f"{p} missing")
                continue
            n += 1
            if ctx.sha(f) != e.get("sha256"):
                bad.append(f"{p} changed since the manifest")
    outs = len(man.get("outputs", []) or [])
    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")


def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
    r = ctx.engine(*args, timeout=timeout)
    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")


def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran and were not skipped."""
    r = ctx.engine("test", "--only", pipeline, timeout=900)
    n = sum(int(x) for x in re.findall(r"Ran (\d+) tests?", r.out))
    skipped = sum(int(x) for x in re.findall(r"skipped=(\d+)", r.out))
    xfail = sum(int(x) for x in re.findall(r"expected failures=(\d+)", r.out))
    real = n - skipped - xfail
    return (name, r.ok and real >= min_tests, f"ran {n} tests, {skipped} skipped, {xfail} expected failures; exit {r.rc}")


def _num(x) -> float | None:
    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else None


DIMENSIONS = ("opening_clarity", "truthful_proof", "visual_continuity", "phone_readability", "pacing_structure", "voice")
ROLES = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")


def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
    """Recompute one judge's rule from the raw ballot (SPEC 6.3): the ballot must be valid for the folder the judge saw (all six
    dimensions as integers 1-5, a citation per dimension that points inside the item, a note, a last-third observation), the
    candidate's mean 4.4+, every dimension 4+, strictly above the comparison and all three slop controls, and ranked first."""
    labels = {str(k): str(v) for k, v in (labels or {}).items()}
    if sorted(labels.values()) != sorted(ROLES):
        return False, f"{judge}: the key's labels do not name exactly {list(ROLES)}"
    if not family or ballot.get("family") != family:
        return False, f"{judge}: ballot family {ballot.get('family')!r}, roster {family!r}"
    if (ballot.get("inputs_consumed") or {}).get("modality") != modality or ballot.get("modality") != modality:
        return False, f"{judge}: the ballot does not record the {modality} modality it consumed"
    try:
        errs = core.validate_ballot(ballot, labels=list(labels), extents=core.extents_for_judge(jdir))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        return False, f"{judge}: cannot validate the ballot against its folder ({type(exc).__name__}: {str(exc)[:80]})"
    if errs:
        return False, f"{judge}: ballot invalid: {errs[0][:140]}"
    means = core.ballot_means(ballot)
    by_role = {labels[lab]: m for lab, m in means.items()}
    cl = next(lab for lab, r in labels.items() if r == "candidate")
    cs = ballot["items"][cl]["scores"]
    fails = []
    if by_role["candidate"] < 4.4:
        fails.append(f"mean {by_role['candidate']}")
    low = [d for d in DIMENSIONS if cs[d] < 4]
    if low:
        fails.append(f"dimensions under 4: {low}")
    ties = [r for r in ROLES[1:] if not by_role["candidate"] > by_role[r]]
    if ties:
        fails.append(f"candidate not strictly above {ties}")
    rk = ballot["ranking"]
    if rk[0] != cl:
        fails.append("candidate not ranked first")
    return (not fails), f"{judge}: " + ("; ".join(fails) or f"mean {by_role['candidate']:.2f} ok")


def _asset_digest(ctx, core, rel: str) -> str | None:
    """Digest of a shipped asset (a file's SHA-256, a folder's tree digest), recorded as inputs of the check."""
    p = ctx.path(rel)
    if p.is_file():
        return ctx.sha(p)
    if p.is_dir():
        for f in sorted(p.rglob("*")):
            if f.is_file():
                ctx.sha(f)
        return core.tree_digest(p)
    return None


def _evaluate_pack(ctx, core, vdir: Path) -> dict:
    """Authenticate one blind pack from bytes and recompute its pass rule. Returns {passed, candidate, why, families}."""
    from _lib.hashing import canonical_json, sha256_bytes, sha256_json
    pack = vdir / "pack"
    out = {"passed": False, "candidate": None, "subject": None, "why": [], "families": set()}
    why = out["why"]
    try:
        rows = core.ledger_read(pack)
        ok, reason = core.ledger_verify(rows)
        if not ok:
            why.append(f"ledger: {reason}")
            return out
        head = next((e for e in rows if e.get("event") == "pack"), None)
        opened = next((e for e in rows if e.get("event") == "open"), None)
        keyf = pack / "sealed" / "key.opened.json"
        if not head or not opened or not keyf.is_file():
            why.append("no pack row, no open row or no opened key")
            return out
        ctx.sha(keyf)
        # The plaintext key and ledger hashes can both be rewritten. With the opened-file/open-event
        # precondition above, open_key only reads: it authenticates the sealed key and every lock MAC.
        for f in (pack / "pack.json", pack / "ledger.jsonl", pack / "sealed" / "key.enc.json"):
            ctx.sha(f)
        key = core.open_key(pack)
        kh = sha256_bytes(canonical_json(key))
        if kh != head["data"].get("key_commitment") or kh != opened["data"].get("key_sha256"):
            why.append("the opened key does not match the commitment in the hash-chained ledger")
            return out
        roster = key.get("roster") if isinstance(key.get("roster"), dict) else {}
        exp = {e["judge"]: e["family"] for e in head["data"].get("expected", [])}
        if not roster or roster != exp:
            why.append("the key's roster differs from the roster committed in the ledger")
            return out
        locks = {}
        for e in rows:
            if e.get("event") == "lock":
                locks.setdefault(e["data"]["judge"], e["data"]["ballot_sha256"])
        if sorted(key.get("items", {})) != sorted(ROLES) or key.get("candidate_role") != "candidate":
            why.append(f"the key must hold exactly {list(ROLES)}")
            return out
        cand = key["items"]["candidate"]
        out["candidate"] = cand.get("source_sha256")
        out["subject"] = cand.get("note")
        pack_hashes = core.sealed_pack_hashes(pack, key, rows)
        for judge, family in sorted(roster.items()):
            bp = pack / "ballots" / f"{judge}.json"
            if judge not in locks or not bp.is_file():
                why.append(f"{judge}: no locked ballot (missing data fails)")
                continue
            ctx.sha(bp)
            ballot = json.loads(bp.read_text("utf-8"))
            if sha256_json(ballot) != locks[judge]:
                why.append(f"{judge}: ballot bytes changed after the lock")
                continue
            jdir = pack / "judges" / judge
            seen = core.pack_sha256(jdir) if jdir.is_dir() else None
            if not seen or seen != pack_hashes.get(judge) or ballot.get("pack_sha256") != seen:
                why.append(f"{judge}: the folder the judge saw differs from the folder packed in the ledger")
                continue
            labels = (key.get("labels") or {}).get(judge) or {}
            if any(core.tree_files(jdir / "items" / lab) != key["items"].get(role, {}).get("shown") for lab, role in labels.items()):
                why.append(f"{judge}: an item differs from the item the key commits to")
                continue
            okj, msg = _judge_from_ballot(core, jdir, judge, ballot, labels, family, key.get("modality") or "")
            if okj:
                out["families"].add(family)
            else:
                why.append(msg)
    except (core.JudgeError, OSError, ValueError, KeyError, TypeError, StopIteration) as exc:
        why.append(f"pack unreadable ({type(exc).__name__}: {str(exc)[:80]})")
        return out
    out["passed"] = not why and len(out["families"]) >= 3
    if not why and len(out["families"]) < 3:
        why.append(f"only {len(out['families'])} family(ies) passed; three are needed")
    return out


def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
    """The blind-panel half of a row (SPEC 6.3). Every pack under A/blind/<kind>/ is authenticated from bytes (hash-chained
    ledger, key commitment, locked ballots, the folder each judge saw) and its pass rule is recomputed from the raw ballots
    (checked against the judge package's own ballot validator: six dimensions, scores 1-5, citations that point inside the
    item, last-third note, forced ranking). `examples` lists the shipped assets that must each be covered: the newest pack
    whose candidate digest equals the asset's current bytes must pass, so one pack cannot stand in for eight scripts and a
    frozen copy of an asset cannot stand in for the asset. Without `examples` the pack's own candidate must be a file or folder
    inside the engine that still has the judged bytes (`allow_frozen` lets it sit under 08-audit)."""
    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
    if examples is not None and not examples:
        return (name, False, "no shipped example is named for this panel")
    try:
        from judge import core, runs
    except ImportError as exc:
        return (name, False, f"the judge package cannot be imported ({exc})")
    base = ctx.A / "blind" / kind
    evals, subjects = [], set()
    if base.is_dir():
        for d in sorted(p for p in base.iterdir() if p.is_dir()):
            v = d / "verdict.json"
            if not v.is_file() or not (d / "pack").is_dir():
                return (name, False, f"{d.name}: missing revision evidence (verdict.json or pack)")
            ctx.sha(v)
            if (v.parent / "pack").is_dir():
                ev = _evaluate_pack(ctx, core, v.parent)
                # The candidate note is authenticated by the sealed key. Neither a report date
                # nor renaming an older pack directory may invent a newer canonical revision.
                subject = ev.get("subject")
                if not isinstance(subject, str) or not subject or v.parent.name != subject.replace("/", "_"):
                    return (name, False, f"{v.parent.name}: no authenticated canonical subject matches the pack directory")
                example, revision = runs.example_of(subject)
                if (example, revision) in subjects:
                    return (name, False, f"{v.parent.name}: duplicate authenticated example revision")
                subjects.add((example, revision))
                evals.append((revision, v.parent, ev))
    evals.sort(key=lambda x: x[0])
    if not evals:
        return (name, False, f"no pack under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
    notes, bad = [], []
    if examples is None:
        at, d, ev = evals[-1]
        key = ctx.json(ctx.rel(d / "pack" / "sealed" / "key.opened.json"), {}) or {}
        src = str(((key.get("items") or {}).get("candidate") or {}).get("source_path") or "")
        frozen = src.startswith("08-audit/") or not src
        now = _asset_digest(ctx, core, src) if src and not Path(src).is_absolute() and ".." not in Path(src).parts else None
        if not now or now != ev["candidate"] or (frozen and not allow_frozen):
            bad.append(f"candidate {src or '?'} {'is a frozen audit copy' if now and frozen and not allow_frozen else 'bytes changed or not found'}")
        if not ev["passed"]:
            bad.append(f"{d.name}: {'; '.join(ev['why'][:3]) or 'not passing'}")
        notes.append(f"{d.name}: families {sorted(ev['families'])}")
    else:
        if not examples:
            bad.append("no shipped example is named for this panel")
        for ex in examples:
            dig = _asset_digest(ctx, core, ex)
            cover = [(at, d, ev) for at, d, ev in evals if dig and ev["candidate"] == dig]
            if not dig:
                bad.append(f"{ex} not found")
            elif not cover:
                bad.append(f"{ex}: no pack judged these bytes")
            elif not cover[-1][2]["passed"]:
                bad.append(f"{ex}: newest pack {cover[-1][1].name} fails: {'; '.join(cover[-1][2]['why'][:2]) or 'not passing'}")
            else:
                notes.append(f"{ex} ok via {cover[-1][1].name}")
    return (name, not bad, f"{len(evals)} packs authenticated; " + ("; ".join(bad[:4]) or "; ".join(notes[:4])))
