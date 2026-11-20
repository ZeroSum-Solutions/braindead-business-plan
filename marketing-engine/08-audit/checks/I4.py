"""I4 (ASTRA): an independent scorer read the evidence and scored the rubric. This check reads Astra's scorecard data block and
its transcripts, tests that the scorecard is not stale (the outputs digest and the rubric SHA-256 equal what is on disk now),
that each of its eight sections was a complete read-only gpt-6.2-astra session (RUBRIC I4; `astra.MODEL`) that never touched a verifier output, then
compares Astra's total with the code's total over the other 98 points, row by row. It runs after every other check and writes
the comparison with a reason for every difference to checks/I4-comparison.md."""
import json
import re
from pathlib import Path

from verify import astra, codegate, index as idx, runner, vrubric
from _lib.hashing import sha256_file

MODEL = "gpt-6.2-astra"       # RUBRIC I4 names GPT-6.2 Astra


def _header(text):
    """The Codex session header: the lines between the first two `--------` rulers."""
    parts = text.split("\n--------\n", 2)
    return parts[1] if len(parts) == 3 else ""


def _session_problems(root, txt):
    """The stored Codex session is the trusted record (the repo transcript file is typed text a builder could edit): it ran in this
    repository, and none of its own tool calls named or printed a verifier output."""
    m = re.search(r"^session id:\s*([0-9a-f-]{36})\s*$", txt[:4000], re.M)
    if not m:
        return ["no session id"]
    base = codegate._sessions_dir()
    hits = sorted(base.glob(f"*/*/*/rollout-*-{m.group(1)}.jsonl")) if base.is_dir() else []
    if len(hits) != 1:
        return ["session not in the store"]
    cwd, bad, calls = None, [], 0
    try:
        with hits[0].open(encoding="utf-8") as fh:
            for ln in fh:
                try:
                    r = json.loads(ln)
                except ValueError:
                    continue
                pl = r.get("payload") or {}
                if r.get("type") == "session_meta":
                    cwd = pl.get("cwd")
                elif r.get("type") == "response_item" and pl.get("type") in ("custom_tool_call", "function_call", "local_shell_call"):
                    calls += 1
                    body = json.dumps(pl, ensure_ascii=False)
                    if astra._FORBID_CMD.search(body) or any(f in body for f in astra.FORBIDDEN):
                        bad.append(body[:140])
                elif r.get("type") == "response_item" and str(pl.get("type") or "").endswith("_output"):
                    out = pl.get("output")                              # what a tool printed back: a verifier output that reached the session through a search
                    out = out if isinstance(out, str) else json.dumps(out, ensure_ascii=False)
                    if any(astra._FORBID_OUT.search(ln) for ln in out.replace("\\n", "\n").splitlines()):
                        bad.append("tool output: " + out[:120])
    except OSError as exc:
        return [f"session unreadable: {exc}"]
    out = []
    if not cwd or Path(cwd).resolve() != Path(root).resolve():
        out.append(f"the session ran in {cwd!r}, not this repository")
    if calls == 0:
        out.append("the session made no tool calls: nothing was read from the evidence")
    if bad:
        out.append(f"the stored session's own tool calls touched a verifier output: {bad[:1]}")
    return out


_EV = {}


def _evidence_now(root, runs_lines):
    """The evidence digest on disk now over the first `runs_lines` lines of the append-only run log (the count kept at launch)."""
    k = (str(root), runs_lines)
    if k not in _EV:
        _EV[k] = astra.evidence_digest(root, runs_lines)
    return _EV[k]


def transcript_problems(root, name, ids, t, now):
    """Re-derive a section's properties from the transcript bytes and the runner's receipt on disk; the scorecard's own
    flags are not trusted. Returns a list of problems (empty = a complete independent session)."""
    why = []
    want = f"{astra.TRANSCRIPTS}/{name}.md"
    if t.get("path") != want:
        why.append(f"path {t.get('path')!r} is not {want}")
    p = Path(root) / want
    try:
        rp = p.resolve(strict=True)
    except OSError:
        return why + ["no transcript file"]
    base = (Path(root) / astra.TRANSCRIPTS).resolve()
    if p.is_symlink() or rp.parent != base:
        why.append("the transcript is a link or lies outside the transcripts folder")
    if sha256_file(rp) != t.get("sha256"):
        why.append("the transcript changed since the scorecard")
    text = rp.read_text(encoding="utf-8", errors="replace")
    head = _header(text)
    models = re.findall(r"^model: (\S+)\s*$", head, re.M)
    if models != [MODEL]:
        why.append(f"header model {models} is not [{MODEL}]")
    if re.findall(r"^sandbox: (\S+)\s*$", head, re.M) != ["read-only"]:
        why.append("header sandbox is not read-only")
    ok_s, why_s = codegate._authenticate_session(text, root, model_expected=MODEL)     # a real Codex session in the store, not a typed file
    if not ok_s:
        why.append(f"not an authenticated {MODEL} session: {why_s}")
    if ok_s:
        why += _session_problems(root, text)
    bad = astra.independence(text)
    if bad:
        why.append(f"touched a verifier output: {bad[:2]}")
    tail = astra.final_answer(text)
    if "tokens used" not in tail:
        why.append("the session did not finish (no `tokens used` after the last message)")
    ans = astra.parse_answer(tail)
    got = {str(r.get("id")) for r in (ans or {}).get("rows") or [] if isinstance(r, dict)}
    if not ans or set(ids) - got:
        why.append(f"the final answer lacks rows {sorted(set(ids) - got)[:6] if ans else 'all (no JSON answer)'}")
    rc = astra._read_receipt(root, name)
    if rc.get("exit") != 0:
        why.append(f"runner receipt exit {rc.get('exit')!r} (needs a recorded 0)")
    if rc.get("model") not in (None, MODEL):
        why.append(f"receipt model {rc.get('model')}")
    if (rc.get("o_digest"), rc.get("rubric_sha256"), rc.get("evidence_digest")) != (now[0], now[1], _evidence_now(root, rc.get("runs_lines"))):
        why.append("the receipt names other outputs, rubric or evidence bytes")
    return why


def _record_stale(root, rid, rec):
    """A persisted code record is usable only when it was made from today's check file and today's input bytes."""
    try:
        cf = Path(root) / f"08-audit/checks/{rid}.py"
        if (rec.get("code_gate") or {}).get("check_sha256") != sha256_file(cf):
            return True
        if rec.get("passed") is True:                  # a cached pass is read only while the live CODE gate of its check file and the core are valid now
            if not codegate.check_record(root, rid, f"08-audit/checks/{rid}.py").ok or not codegate.check_core(root).ok:
                return True
        inputs = rec.get("inputs")
        if not isinstance(inputs, dict) or not inputs:          # a record that names no input bytes cannot be tied to today's files
            return True
        for path, sha in inputs.items():
            p = Path(path) if Path(path).is_absolute() else Path(root) / path
            if not p.is_file() or sha256_file(p) != sha:
                return True
    except (OSError, TypeError, ValueError):
        return True
    return False


def run(ctx):
    parts = []
    root = ctx.root
    data = astra.read(root)
    ctx.sha(astra.OUT)                                         # the scorecard and every transcript and receipt the verdict rests on
    for _name in astra.SECTIONS:                               # are recorded as this check's inputs
        for _rel in (f"{astra.TRANSCRIPTS}/{_name}.md", ctx.rel(astra._receipt_path(root, _name))):
            if ctx.path(_rel).is_file():
                ctx.sha(_rel)
    parts.append((f"08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block made by {MODEL} (the model RUBRIC I4 names; verify/astra.py runs {astra.MODEL})",
                  bool(data) and data.get("schema") == "astra-v1" and data.get("model") == MODEL and astra.MODEL == MODEL, f"scorecard model {(data or {}).get('model')}; astra.MODEL {astra.MODEL}"))
    if not data:
        return ctx.all_of(parts)
    now_o = idx.digest_of_outputs(root)
    now_r = sha256_file(root / "01-plan" / "RUBRIC.md")
    now_e = _evidence_now(root, data.get("runs_lines"))
    parts.append(("the scorecard is not stale: its outputs digest, rubric SHA-256 and evidence digest (rehearsal data, blind panels, judge runs, gate tests, signed records) equal the bytes on disk now (a scorecard made for other bytes fails)",
                  data.get("o_digest") == now_o and data.get("rubric_sha256") == now_r and data.get("evidence_digest") == now_e,
                  f"outputs digest {'equal' if data.get('o_digest') == now_o else 'DIFFERENT'}; rubric {'equal' if data.get('rubric_sha256') == now_r else 'DIFFERENT'}; "
                  f"evidence {'equal' if data.get('evidence_digest') == now_e else ('MISSING' if not data.get('evidence_digest') else 'DIFFERENT')}"))
    tx = data.get("transcripts") or {}
    now = (now_o, now_r, now_e)
    tbad = {k: transcript_problems(root, k, ids, tx.get(k) or {}, now) for k, ids in astra.SECTIONS.items()}
    tbad = {k: v for k, v in tbad.items() if v}
    shas = [(tx.get(k) or {}).get("sha256") for k in astra.SECTIONS]
    parts.append((f"the 8 Astra sections are exactly the section ids, each its own transcript file, and each transcript's own bytes show a complete {MODEL} session in the read-only sandbox, "
                  "a recorded exit 0, no command or output that touched a verifier output, and an answer for every row of its section (the scorecard's flags are not trusted)",
                  set(tx) == set(astra.SECTIONS) and len(set(shas)) == len(shas) and not tbad and not data.get("missing") and not data.get("problems"),
                  f"keys {sorted(set(tx) ^ set(astra.SECTIONS)) or 'ok'}; distinct {len(set(shas))}/{len(shas)}; "
                  f"{'; '.join(f'{k}: {v[:3]}' for k, v in list(tbad.items())[:4]) or 'transcripts ok'}; missing rows {data.get('missing')}; problems {(data.get('problems') or [])[:3]}"))
    rows = list(getattr(ctx.shared, "rows", None) or vrubric.load(root))
    expected = [r.id for r in rows if r.id != astra.SELF]
    arows = data.get("rows") or {}
    nojudge = [i for i in expected if not (isinstance(arows.get(i), dict) and arows[i].get("status") in astra.STATUSES and str(arows[i].get("reason") or "").strip())]
    parts.append(("Astra gave a judgment (pass, fail or waiting, with a reason) for every rubric row except I4, rebuilt from the transcripts",
                  bool(expected) and not nojudge, f"{len(expected) - len(nojudge)} of {len(expected)} rows judged; none for {nojudge[:8]}"))
    results = dict(getattr(ctx.shared, "results", None) or {})
    loaded = []
    for i in expected:
        if i not in results:            # a standalone `engine verify I4` has no other records in memory: use the persisted ones
            f = ctx.A / "checks" / f"{i}.json"
            try:
                results[i] = json.loads(f.read_text(encoding="utf-8"))
                loaded.append(i)
            except (OSError, ValueError):
                pass
    stale = [i for i in loaded if _record_stale(root, i, results[i])]     # a record read from disk must belong to today's check file and inputs
    for i in stale:
        results.pop(i, None)
    nocode = [i for i in expected if i not in results]
    cmp = astra.compare({k: v for k, v in results.items() if k in expected}, data, rows)
    gap = abs(cmp["code"] - cmp["astra"])
    parts.append(("Astra's total is within 2 points of the code total over the same 98 points, with a code record for every row",
                  cmp["rows"] == len(expected) and not nocode and not nojudge and gap <= 2,
                  f"code {cmp['code']}, Astra {cmp['astra']}, gap {gap}, {cmp['rows']} rows; no usable code record for {nocode[:6]}; {len(loaded) - len(stale)} fresh code records read from disk; stale {stale[:6]}"))
    parts.append(("every row where the two disagree carries a reason from the code record and Astra's own reason (written to checks/I4-comparison.md)", not cmp["unexplained"], f"{len(cmp['differences'])} differences; unexplained {cmp['unexplained']}"))
    parts.append(("no criterion Astra marks failed is marked passed by code", not cmp["violations"], f"{cmp['violations'][:4]}"))
    # the Astra total in the scorecard equals the sum of its own row statuses
    sum_rows = sum(r.weight for r in rows if r.kind == "row" and r.id != astra.SELF and (data.get("rows", {}).get(r.id) or {}).get("status") == "pass")
    parts.append(("Astra's stated total equals the sum of the weights of the rows it marked pass (this check's own sum)", sum_rows == data.get("earned_excluding_I4"), f"sum {sum_rows}; stated {data.get('earned_excluding_I4')}"))
    # planted: the comparison catches a code pass over an Astra fail and a gap over 2
    fake_rows = [type("R", (), {"id": "Z1", "weight": 5, "kind": "row"})(), type("R", (), {"id": "Z2", "weight": 5, "kind": "row"})()]
    pl = astra.compare({"Z1": {"passed": True, "points": 5}, "Z2": {"passed": False, "points": 0, "blocker": "x"}}, {"rows": {"Z1": {"status": "fail", "reason": "r"}, "Z2": {"status": "pass", "reason": "r"}}}, fake_rows)
    parts.append(("planted: a code pass over an Astra fail is flagged as a violation, and the gap of 0 versus 5 shows as a difference", pl["violations"] == ["Z1: code passed, Astra said fail"] and len(pl["differences"]) == 2, str(pl["violations"])))
    fake3 = [type("R", (), {"id": "Z3", "weight": 3, "kind": "row"})(), type("R", (), {"id": "Z4", "weight": 2, "kind": "row"})()]
    p3 = astra.compare({"Z3": {"passed": True, "points": 3, "blocker": None}, "Z4": {"passed": True, "points": 2}},
                       {"rows": {"Z3": {"status": "fail", "reason": "r"}, "Z4": {"status": "pass", "reason": "r"}}}, fake3)
    g3 = abs(p3["code"] - p3["astra"])
    parts.append(("planted: a code total 5 against an Astra total 2 gives a gap of 3, which the 2-point bar rejects", g3 == 3 and not g3 <= 2, f"planted gap {g3}"))
    # write the comparison (not on a dry run: the runner passes write=False and the acceptance tree stays untouched)
    lines = ["# Code score against Astra", "", f"Code {cmp['code']}, Astra {cmp['astra']} (over the 98 points that exclude I4). Gap {gap}.", "",
             "| ID | Code pts | Astra pts | Why the code row is not the same | Astra's reason |", "|---|---|---|---|---|"]
    for d in cmp["differences"]:
        lines.append(f"| {d['id']} | {d['code_points']} | {d['astra_points']} | {d['why_code'].replace('|', '/')} | {d['why_astra'].replace('|', '/')} |")
    if not cmp["differences"]:
        lines.append("| none | | | | |")
    if getattr(ctx.shared, "write", False):
        (ctx.A / "checks").mkdir(parents=True, exist_ok=True)
        (ctx.A / "checks" / "I4-comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        ctx.art(ctx.A / "checks" / "I4-comparison.md")       # an artefact of this check, listed in the review index
    return ctx.all_of(parts)
