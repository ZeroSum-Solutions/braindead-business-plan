"""I4: authenticated independent evidence reads, fresh all-or-nothing scores, and explained row-by-row comparisons."""
import hashlib
import json
import re
import shlex
import shutil
import subprocess
import tempfile
from pathlib import Path

from verify import astra, codegate, ctx as ctxmod, index as idx, runner, vrubric
from _lib.hashing import sha256_file

MODEL = "gpt-6.2-astra"       # RUBRIC I4 names GPT-6.2 Astra
# Codex 0.170.0's Astra instructions_template, independently checked against its model catalogue.
BUILTIN_SHA256 = "b311e82e86c45fc267d48e27e0fd14917be2ed01b4a7d1ce36bc16e69df80be9"
TOOL_PATH = "/opt/homebrew/bin:/usr/bin:/bin"


def _header(text):
    """The Codex session header: the lines between the first two `--------` rulers."""
    parts = text.split("\n--------\n", 2)
    return parts[1] if len(parts) == 3 else ""


def _evidence_path(value):
    p = re.sub(r"(:\d+(?:-\d+)?|#.*)$", "", str(value).strip().strip("`"))
    for alias, prefix in (("O/", "07-outputs/acceptance-01/"), ("A/", "08-audit/acceptance-01/")):
        if p.startswith(alias):
            p = prefix + p[2:]
    if not p or Path(p).is_absolute() or ".." in Path(p).parts or Path(p).as_posix() != p:
        raise ValueError("evidence must name a relative file")
    return p


def _snapshot(root, cwd):
    """The launcher must retain a separate, link-free snapshot plus its path/SHA manifest for authentication."""
    root, base = Path(root).resolve(), Path(cwd).resolve()
    if base.is_relative_to(root) or root.is_relative_to(base):
        raise ValueError("session needs a separate allowlisted evidence snapshot")
    mp = base / "evidence-snapshot.json"
    if not mp.is_file() or mp.is_symlink():
        raise ValueError("no evidence snapshot manifest")
    manifest = json.loads(mp.read_text(encoding="utf-8"))
    files = manifest.get("files")
    if manifest.get("schema") != "astra-evidence-v1" or not isinstance(files, dict) or "01-plan/RUBRIC.md" not in files:
        raise ValueError("invalid evidence snapshot manifest")
    actual = set()
    for p in base.rglob("*"):
        if p.is_symlink() or (p.is_file() and p.stat().st_nlink != 1):
            raise ValueError("evidence snapshot contains a link")
        if p.is_file() and p != mp:
            actual.add(p.relative_to(base).as_posix())
    if actual != set(files):
        raise ValueError("evidence snapshot has missing or unlisted files")
    for rel, sha in files.items():
        if _evidence_path(rel) != rel:
            raise ValueError("noncanonical snapshot path")
        allowed = rel in ("01-plan/RUBRIC.md", "01-plan/SPEC.md", "README.md", ".gitignore", "assets/INDEX.json", astra.DECISIONS)
        allowed |= any(rel.startswith(tree + "/") for tree in (*astra.EVIDENCE_TREES, "07-outputs/acceptance-01"))
        denied = bool(set(Path(rel).parts) & (astra.GENERATED_DIRS | {"score.json", "scorecard.md", "astra-scorecard.md"}))
        denied |= rel in ("07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json")
        if not allowed or denied or rel.startswith(astra.GENERATED_PREFIX) or rel.endswith(astra.GENERATED_SUFFIX):
            raise ValueError("snapshot contains evidence outside the allowlist")
        src, copy = root / rel, base / rel
        if src.resolve() != src or not src.is_file() or sha256_file(copy) != sha:
            raise ValueError("snapshot evidence is linked, missing or changed")
        if rel == astra.RUNLOG:
            raw = copy.read_bytes()
            current = b"".join(src.read_bytes().splitlines(keepends=True)[:len(raw.splitlines())])
            equal = raw == current
        else:
            equal = sha256_file(src) == sha
        if not equal:
            raise ValueError("snapshot evidence differs from the repository bytes")
    return base, files


def _read_args(pl, base):
    """One literal command, without shell composition, expansion, or a cwd override."""
    if pl.get("type") == "function_call" and pl.get("name") in ("exec_command", "functions.exec_command"):
        raw = pl.get("arguments")
    elif pl.get("type") == "custom_tool_call" and pl.get("name") == "exec":
        m = re.fullmatch(r"text\(\(await tools\.exec_command\((\{.*\})\)\)\.output\);?", pl.get("input", "").strip(), re.S)
        raw = m.group(1) if m else ""
    else:
        raise ValueError("session used a tool outside the evidence reader")
    args = json.loads(raw)
    if not isinstance(args, dict) or set(args) - {"cmd", "workdir", "shell", "login", "yield_time_ms", "max_output_tokens"}:
        raise ValueError("unsupported evidence reader arguments")
    if args.get("login") is not False or args.get("shell") != "/bin/sh" or Path(args.get("workdir", "")).resolve() != base:
        raise ValueError("evidence reader must use a non-login shell in the snapshot")
    cmd = args.get("cmd", "")
    argv = shlex.split(cmd)
    token = r'''(?:[A-Za-z0-9_./:=,+%@-]+|'[^']*'|"[^"$`\\]*")'''
    if not argv or not re.fullmatch(token + r"(?:[ \t]+" + token + r")*", cmd):
        raise ValueError("evidence command is not literal")
    return argv


def _read_call(pl, base, files):
    """Supported protocol: cat, wc counts, jq field inspection, and offline ffprobe metadata."""
    argv = _read_args(pl, base)
    tool, args = Path(argv[0]).name, argv[1:]
    executable = shutil.which(tool, path=TOOL_PATH)
    if not executable or argv[0] not in (tool, executable, "/bin/cat", "/usr/bin/wc"):
        raise ValueError("untrusted evidence reader executable")
    if tool == "cat":
        paths = args[1:] if args[:1] == ["--"] else args
    elif tool == "wc":
        while args and re.fullmatch(r"-[lcmw]+", args[0]):
            args = args[1:]
        paths = args[1:] if args[:1] == ["--"] else args
    elif tool == "jq":
        while args and args[0] in ("-c", "-r", "-e"):
            args = args[1:]
        if not args or not re.fullmatch(r"\.(?:[A-Za-z_]\w*)?(?:\.[A-Za-z_]\w*|\[\d*\])*(?:\s*\|\s*(?:length|keys|type))?", args[0]):
            raise ValueError("unsupported jq inspection filter")
        paths = args[1:]
    elif tool == "ffprobe":
        while len(args) > 1:
            flag = args[0]
            if flag in ("-show_format", "-show_streams", "-count_frames", "-count_packets"):
                args = args[1:]
            elif len(args) > 2 and ((flag in ("-v", "-loglevel") and args[1] == "error")
                    or (flag in ("-of", "-print_format") and args[1] == "json")
                    or (flag in ("-select_streams", "-show_entries") and re.fullmatch(r"[A-Za-z0-9_=,:]+", args[1]))):
                args = args[2:]
            else:
                raise ValueError("unsupported ffprobe inspection option")
        paths = args
    else:
        raise ValueError("unsupported evidence reader")
    if not paths or any(p not in files for p in paths):
        raise ValueError("command is not an allowlisted snapshot read")
    return paths


def _inspection(pl, base, paths):
    """Reproduce bounded reads in a temporary copy. Counts/projections do not prove complete supporting reads."""
    argv = _read_args(pl, base)
    tool = Path(argv[0]).name
    if tool == "cat":
        return "".join((base / p).read_bytes().decode("utf-8") for p in paths), paths
    argv[0] = shutil.which(tool, path=TOOL_PATH)
    if tool == "ffprobe":
        # No playlists, devices, nested protocols, external references, or report-file switches.
        argv[1:1] = ["-protocol_whitelist", "file", "-format_whitelist",
                     "mov,matroska,avi,wav,mp3,flac,ogg,png_pipe,jpeg_pipe,webp_pipe"]
    with tempfile.TemporaryDirectory(prefix="i4-inspect-") as tmp:
        for rel in paths:
            dest = Path(tmp) / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(base / rel, dest)
        proc = subprocess.run(argv, cwd=tmp, env={"PATH": TOOL_PATH, "HOME": tmp, "TMPDIR": tmp, "LC_ALL": "C"},
                              stdin=subprocess.DEVNULL, capture_output=True, timeout=120)
    if proc.returncode or proc.stderr:
        raise ValueError("evidence inspection could not be reproduced")
    complete = ((tool == "ffprobe" and {"-show_format", "-show_streams"} <= set(argv)
                 and not {"-show_entries", "-select_streams"} & set(argv)) or (tool == "jq" and "." in argv[1:]))
    return proc.stdout.decode("utf-8"), paths if complete else []


def _read_output(value):
    if isinstance(value, list):                 # the exact exec wrapper above prints only Cmd.output
        if (not value or any(not isinstance(v, dict) or v.get("type") != "input_text" or not isinstance(v.get("text"), str) for v in value)
                or not re.fullmatch(r"Script completed\nWall time [\d.]+ seconds\nOutput:\n", value[0]["text"])):
            raise ValueError("evidence read did not complete")
        return "".join(v["text"] for v in value[1:])
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except ValueError:
            header, sep, body = value.partition("\nFinal output:\n")
            if sep and "Process exited with code 0" in header and not re.search(r"truncat|running", header, re.I):
                return body
            raise ValueError("evidence read has no successful result")
    if isinstance(value, dict) and type(value.get("exit_code")) is int and value["exit_code"] == 0 and not value.get("truncated"):
        return value.get("output")
    raise ValueError("evidence read failed or was truncated")


def _session_records(txt):
    m = re.search(r"^session id:\s*([0-9a-f-]{36})\s*$", txt[:4000], re.M)
    if not m:
        raise ValueError("no session id")
    base = codegate._sessions_dir()
    hits = sorted(base.glob(f"*/*/*/rollout-*-{m.group(1)}.jsonl")) if base.is_dir() else []
    if len(hits) != 1:
        raise ValueError("session not in the store")
    with hits[0].open(encoding="utf-8") as fh:
        for ln in fh:
            yield json.loads(ln)


def _extra_instructions(value):
    if isinstance(value, dict):
        return any(((key == "instructions" or key.endswith("_instructions")) and item not in (None, ""))
                   or _extra_instructions(item) for key, item in value.items())
    return isinstance(value, list) and any(_extra_instructions(item) for item in value)


def _prompt_problems(root, txt, ids):
    """Only the canonical section prompt is approved; metadata and resumed history cannot supply instructions."""
    try:
        prompt = astra.PROMPT.format(rows=astra._rows_text(vrubric.load(root), ids))
        messages, events, reading = 0, 0, False
        for r in _session_records(txt):
            pl = r.get("payload") or {}
            if r.get("type") in ("session_meta", "turn_context"):
                if r.get("type") == "session_meta" and pl.get("base_instructions") not in (None, ""):
                    builtin = pl["base_instructions"]
                    if (not isinstance(builtin, dict) or set(builtin) != {"text"} or not isinstance(builtin["text"], str)
                            or pl.get("cli_version") != "0.170.0"
                            or hashlib.sha256(builtin["text"].encode()).hexdigest() != BUILTIN_SHA256):
                        raise ValueError("unrecognised Codex built-in instructions")
                    pl = {k: v for k, v in pl.items() if k != "base_instructions"}
                if _extra_instructions(pl):
                    raise ValueError("unapproved instruction metadata")
            elif r.get("type") == "compacted":
                raise ValueError("compacted instruction history cannot be authenticated")
            elif r.get("type") == "response_item":
                if pl.get("type") == "message":
                    if pl.get("role") not in ("user", "assistant"):
                        raise ValueError("unapproved instruction role")
                    if pl.get("role") == "user":
                        if reading or pl.get("content") != [{"type": "input_text", "text": prompt}]:
                            raise ValueError("noncanonical user input")
                        messages += 1
                elif str(pl.get("type", "")).endswith("_call"):
                    if messages != 1:
                        raise ValueError("read without the canonical scoring prompt")
                    reading = True
            elif r.get("type") == "event_msg" and pl.get("type") == "user_message":
                if reading or pl.get("message") != prompt or any(pl.get(k) for k in ("images", "local_images", "text_elements")):
                    raise ValueError("additional user input")
                events += 1
        if messages != 1 or events > 1:
            raise ValueError("scoring needs exactly one canonical user prompt")
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        return ["session lacks a single authenticated canonical scoring prompt without supplemental instructions or compacted history"]
    return []


def _session_problems(root, txt):
    """Validate reads in the authenticated session store, never the editable transcript's claimed tool history."""
    base, files, pending, read = None, {}, {}, set()
    try:
        for r in _session_records(txt):
            pl = r.get("payload") or {}
            if r.get("type") == "session_meta":
                base, files = _snapshot(root, pl.get("cwd"))
            elif r.get("type") == "turn_context":
                if pl.get("model") != MODEL or (pl.get("sandbox_policy") or {}).get("type") != "read-only":
                    raise ValueError("every scorer turn must use Astra read-only")
            elif r.get("type") == "response_item" and str(pl.get("type", "")).endswith("_call"):
                cid = pl.get("call_id")
                if base is None or not cid or cid in pending:
                    raise ValueError("unbound evidence read")
                pending[cid] = (pl, _read_call(pl, base, files))
            elif r.get("type") == "response_item" and str(pl.get("type", "")).endswith("_output"):
                call = pending.pop(pl.get("call_id"), None)
                if call is None:
                    raise ValueError("unbound evidence output")
                expected, complete = _inspection(call[0], base, call[1])
                if _read_output(pl.get("output")) != expected:
                    raise ValueError("stored output does not prove a complete snapshot read")
                read.update(complete)
        if base is None or pending or "01-plan/RUBRIC.md" not in read:
            raise ValueError("no completed stored read of the rubric")
        answer = astra.parse_answer(astra.final_answer(txt)) or {}
        for row in answer.get("rows", []):
            cited = {_evidence_path(p) for p in row.get("evidence", [])}
            if len(cited) < 2 or not cited <= read:
                raise ValueError("a row cites supporting evidence without completed stored reads")
    except (OSError, ValueError, TypeError, KeyError, AttributeError, subprocess.SubprocessError):
        return ["session lacks verified rubric/supporting reads confined to an allowlisted evidence snapshot"]
    return []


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
        why += _prompt_problems(root, text, ids)
        why += _session_problems(root, text)
    bad = astra.independence(text)
    if bad:
        why.append(f"touched a verifier output: {bad[:2]}")
    tail = astra.final_answer(text)
    if "tokens used" not in tail:
        why.append("the session did not finish (no `tokens used` after the last message)")
    ans = astra.parse_answer(tail)
    answer_rows = (ans or {}).get("rows") or []
    got = [r.get("id") for r in answer_rows if isinstance(r, dict) and isinstance(r.get("id"), str)]
    if len(got) != len(answer_rows) or len(got) != len(set(got)) or set(got) - set(ids):
        why.append("the final answer has duplicate, unexpected or malformed row IDs")
    if not ans or set(ids) - set(got):
        why.append(f"the final answer lacks rows {sorted(set(ids) - set(got))[:6] if ans else 'all (no JSON answer)'}")
    rc = astra._read_receipt(root, name)
    if rc.get("exit") != 0:
        why.append(f"runner receipt exit {rc.get('exit')!r} (needs a recorded 0)")
    if rc.get("model") not in (None, MODEL):
        why.append(f"receipt model {rc.get('model')}")
    if (rc.get("o_digest"), rc.get("rubric_sha256"), rc.get("evidence_digest")) != (now[0], now[1], _evidence_now(root, rc.get("runs_lines"))):
        why.append("the receipt names other outputs, rubric or evidence bytes")
    return why


def _code_results(ctx, rows):
    """Trust only this runner's in-memory results. Re-run missing checks in an isolated copy; never load saved points."""
    results = {r.id: rec for r in rows if r.id != astra.SELF and isinstance(rec := ctx.shared.results.get(r.id), dict)
               and rec.get("id") == r.id and rec.get("run_id") == ctx.shared.run_id}
    missing = [r for r in runner.order(rows, None) if r.id != astra.SELF and r.id not in results]
    rerun = []
    if missing:
        core = codegate.check_core(ctx.root)
        for row in missing:
            gate = codegate.check_record(ctx.root, row.id, f"08-audit/checks/{row.id}.py")
            if core.ok and gate.ok:
                rerun.append(row)
            else:
                results[row.id] = {"passed": False, "blocker": f"CODE gate: {core.reason if not core.ok else gate.reason}"}
    if rerun:
        with tempfile.TemporaryDirectory(prefix="i4-code-") as tmp:
            root = Path(tmp) / "engine"
            shutil.copytree(ctx.root, root, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc", ".pytest_cache", ".venv", "node_modules"))
            shared = ctxmod.Shared(root, ctx.shared.run_id + "-i4", ctx.shared.acceptance)
            shared.rows, shared.write, shared.results = rows, False, dict(results)
            shared.dec = {}                     # a standalone comparison cannot inherit unverified human approvals
            try:
                for row in rerun:
                    rec = runner.run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=runner.utc(), write=False)
                    shared.results[row.id] = results[row.id] = rec
            finally:
                shared.close()
    return {r.id: dict(results[r.id], passed=(passed := results[r.id].get("passed") is True and not results[r.id].get("waiting_on_person")),
                       points=r.weight if passed and r.kind == "row" else 0)
            for r in rows if r.id != astra.SELF and r.id in results}, len(rerun)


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
                  "a recorded exit 0, stored reads of the rubric and every cited supporting file confined to an allowlisted snapshot, and an answer for every row of its section (the scorecard's flags are not trusted)",
                  set(tx) == set(astra.SECTIONS) and len(set(shas)) == len(shas) and not tbad and not data.get("missing") and not data.get("problems"),
                  f"keys {sorted(set(tx) ^ set(astra.SECTIONS)) or 'ok'}; distinct {len(set(shas))}/{len(shas)}; "
                  f"{'; '.join(f'{k}: {v[:3]}' for k, v in list(tbad.items())[:4]) or 'transcripts ok'}; missing rows {data.get('missing')}; problems {(data.get('problems') or [])[:3]}"))
    if tbad:
        return ctx.all_of(parts)
    rows = list(getattr(ctx.shared, "rows", None) or vrubric.load(root))
    expected = [r.id for r in rows if r.id != astra.SELF]
    arows = data.get("rows") or {}
    nojudge = [i for i in expected if not (isinstance(arows.get(i), dict) and arows[i].get("status") in astra.STATUSES and str(arows[i].get("reason") or "").strip())]
    parts.append(("Astra gave a judgment (pass, fail or waiting, with a reason) for every rubric row except I4, rebuilt from the transcripts",
                  bool(expected) and not nojudge, f"{len(expected) - len(nojudge)} of {len(expected)} rows judged; none for {nojudge[:8]}"))
    results, reran = _code_results(ctx, rows)
    nocode = [i for i in expected if i not in results]
    cmp = astra.compare({k: v for k, v in results.items() if k in expected}, data, rows)
    gap = abs(cmp["code"] - cmp["astra"])
    parts.append(("Astra's total is within 2 points of the code total over the same 98 points, with a code record for every row",
                  cmp["rows"] == len(expected) and not nocode and not nojudge and gap <= 2,
                  f"code {cmp['code']}, Astra {cmp['astra']}, gap {gap}, {cmp['rows']} rows; no usable code record for {nocode[:6]}; {reran} missing checks rerun in a temp copy"))
    parts.append(("every row where the two disagree carries a reason from the code record and Astra's own reason (included in this check's comparison record)", not cmp["unexplained"], f"{len(cmp['differences'])} differences; unexplained {cmp['unexplained']}"))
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
    return ctx.all_of(parts, comparison=cmp)
