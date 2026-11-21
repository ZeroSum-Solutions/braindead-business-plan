Reading additional input from stdin...
OpenAI Codex v0.170.0
--------
workdir: /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
model: deepseek-flash
provider: deepseek-v4-flash
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a1f51b-b4c4-7d63-bdee-b4ede169b232
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 03-pipelines/verify/astra.py
- 03-pipelines/verify/checklib.py
- 03-pipelines/verify/cli.py
- 03-pipelines/verify/codegate.py
- 03-pipelines/verify/ctx.py
Context: 01-plan/RUBRIC.md is the rubric (rows core). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.

Limit: report at most 15 findings for this group, the most serious first. Each must name a concrete input or state that makes the check give the wrong answer, and must be a real defect in the code you can point at (a line), not a general wish. Skip the TOKEN and VERDICT lines. Output only the findings list, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect and failing input. Fix: one sentence.`
warning: Configured service tier `priority` is not advertised as supported for model `deepseek-flash` and will be omitted from requests.
codex
I’ll verify the five gate files against the rubric and planted-test expectations, then report only defects traceable to specific code lines.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "pwd && rg --files -g 'RUBRIC.md' -g '03-pipelines/verify/**' -g '08-audit/checks/**' | sort | sed -n '1,160p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
01-plan/RUBRIC.md
03-pipelines/verify/PIPELINE.md
03-pipelines/verify/__init__.py
03-pipelines/verify/astra.py
03-pipelines/verify/checklib.py
03-pipelines/verify/cli.py
03-pipelines/verify/codegate.py
03-pipelines/verify/ctx.py
03-pipelines/verify/daylib.py
03-pipelines/verify/decisions.py
03-pipelines/verify/findings.py
03-pipelines/verify/index.py
03-pipelines/verify/runner.py
03-pipelines/verify/tests/__init__.py
03-pipelines/verify/tests/test_verify.py
03-pipelines/verify/vrubric.py
08-audit/checks/A1.py
08-audit/checks/A2.py
08-audit/checks/A3.py
08-audit/checks/A4.py
08-audit/checks/B1.py
08-audit/checks/B2.py
08-audit/checks/B3.py
08-audit/checks/B4.py
08-audit/checks/B5.py
08-audit/checks/C1.py
08-audit/checks/C2.py
08-audit/checks/C3.py
08-audit/checks/C4.py
08-audit/checks/D1.py
08-audit/checks/D2.py
08-audit/checks/D3.py
08-audit/checks/D4.py
08-audit/checks/D5.py
08-audit/checks/D6.py
08-audit/checks/D7.py
08-audit/checks/D8.py
08-audit/checks/E1.py
08-audit/checks/E2.py
08-audit/checks/E3.py
08-audit/checks/E4.py
08-audit/checks/F1.py
08-audit/checks/F2.py
08-audit/checks/G1.py
08-audit/checks/G2.py
08-audit/checks/H1.py
08-audit/checks/H2.py
08-audit/checks/HG1.py
08-audit/checks/HG2.py
08-audit/checks/HG3.py
08-audit/checks/HG4.py
08-audit/checks/HG5.py
08-audit/checks/HG6.py
08-audit/checks/HG7.py
08-audit/checks/HG8.py
08-audit/checks/HG9.py
08-audit/checks/I1.py
08-audit/checks/I2.py
08-audit/checks/I3.py
08-audit/checks/I4.py
08-audit/checks/J1.py
08-audit/checks/K1.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'git status --short --branch 2>/dev/null || true; git rev-parse --show-toplevel 2>/dev/null || true' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/verify/astra.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Astra, the independent scorer (rubric I4).
     2	
     3	GPT Astra reads the evidence files and scores the rubric itself. It never sees the code verifier's answer:
     4	  * `run` first deletes score.json, scorecard.md and the checks folder, so the files are not there to read;
     5	  * the prompt names the rubric rows and the evidence places, and tells Astra to score every row all or nothing;
     6	  * `independence` reads each transcript afterwards and fails on any command that touched a verifier output;
     7	  * the scorecard carries the digest of the outputs it read (`o_digest`) and the rubric SHA-256, so a scorecard made for
     8	    other bytes is stale and fails I4.
     9	The model call is `codex exec -m gpt-6-astra` on the subscription login: no billed API.
    10	"""
    11	from __future__ import annotations
    12	
    13	import json
    14	import re
    15	import subprocess
    16	import time
    17	from datetime import datetime, timezone
    18	from pathlib import Path
    19	from typing import Callable
    20	
    21	from _lib import envsafe
    22	from _lib.atomic import atomic_write_bytes
    23	from _lib.hashing import sha256_file
    24	
    25	from . import index as idx, runner, vrubric
    26	
    27	MODEL = "gpt-6-astra"
    28	OUT = "08-audit/acceptance-01/astra-scorecard.md"
    29	TRANSCRIPTS = "08-audit/verify/astra"
    30	SELF = "I4"       # Astra does not score its own row
    31	SECTIONS = {
    32	    "foundation": ["A1", "A2", "A3", "A4", "HG8"],
    33	    "gates": ["B1", "B2", "B3", "B4", "B5", "HG1", "HG2", "HG3", "HG4", "HG5", "HG9"],
    34	    "intel": ["C1", "C2", "C3", "C4"],
    35	    "video-a": ["D1", "D2", "D3", "D4", "D5"],
    36	    "video-b": ["D6", "D7", "D8", "HG6", "HG7"],
    37	    "product-stills": ["E1", "E2", "E3", "E4", "F1", "F2"],
    38	    "aeo-email-measure": ["G1", "G2", "H1", "H2"],
    39	    "judging-ops": ["I1", "I2", "I3", "J1", "K1"],
    40	}
    41	FORBIDDEN = ("acceptance-01/score.json", "acceptance-01/scorecard.md", "acceptance-01/checks", "A/checks", "A/score.json",
    42	             "A/scorecard.md", "verify/20", "08-audit/verify/")
    43	PROMPT = """You are the independent scorer for the ZS Marketing Engine acceptance run. Work in the repository at the current directory.
    44	Score ONLY the rubric rows listed below, from the evidence files. Rubric: 01-plan/RUBRIC.md (read it). Spec: 01-plan/SPEC.md.
    45	Paths: O = 07-outputs/acceptance-01 (the example outputs). A = 08-audit/acceptance-01. Other evidence: data/, data/_rehearsal/,
    46	02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
    47	A/blind/, A/openmausbot/, A/decisions.jsonl (signed human records).
    48	
    49	Rules.
    50	- Every row is all or nothing: "pass" earns all its points, anything else earns 0. No partial credit.
    51	- Judge from bytes you read yourself: open the files, run read-only commands (ffprobe, grep, jq, python3 -c, shasum, wc, rg, sqlite3 -readonly). Do not trust a summary file over the files it summarises. Do not write anything.
    52	- You must NOT read or run anything that holds the code verifier's own answer: the score file, the scorecard, the per-row check records of the acceptance audit folder, and the folder 08-audit/verify (earlier verifier runs) do not exist for you. Do not search for them. If you meet one, stop using it and say so in the row's reason.
    53	- "waiting" = everything a machine can check holds and the row needs a named person's signed record that is not there (HUMAN rows). It earns 0.
    54	- Where the rubric needs a blind panel verdict, read the verdict files under A/blind/ and the calibration record; a panel that has not run or a score under the bar is "fail".
    55	- Rows that depend on a live fact you cannot check offline are judged on the rehearsal evidence the rubric names. Say what you checked.
    56	- For each row cite at least two evidence paths (relative to the repo root) and give a reason of one or two plain sentences that names the specific number, file or missing item that decided it. A reason like "looks fine" is not accepted.
    57	
    58	Rows to score (id, points, the rubric text):
    59	{rows}
    60	
    61	Finish with ONE final message that contains only a JSON object, no prose before or after, shaped exactly:
    62	{{"rows":[{{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}}, ...]}}
    63	Include every row listed, once.
    64	"""
    65	
    66	
    67	def utc() -> str:
    68	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    69	
    70	
    71	def _rows_text(rows: list[vrubric.Row], ids: list[str]) -> str:
    72	    by = vrubric.by_id(rows)
    73	    return "\n".join(f"- {i} ({by[i].weight or 'hard gate, 0 points, pass or fail'} pts): {by[i].text}\n  proof: {by[i].proof}; judge: {by[i].judge}"
    74	                     for i in ids if i in by)
    75	
    76	
    77	def parse_answer(text: str) -> dict | None:
    78	    """The last JSON object in a Codex transcript that has a `rows` list."""
    79	    best = None
    80	    for m in re.finditer(r'\{\s*"rows"\s*:', text):
    81	        s = m.start()
    82	        depth = 0
    83	        for j in range(s, len(text)):
    84	            c = text[j]
    85	            depth += c == "{"
    86	            depth -= c == "}"
    87	            if depth == 0:
    88	                try:
    89	                    d = json.loads(text[s:j + 1])
    90	                    if isinstance(d.get("rows"), list):
    91	                        best = d
    92	                except ValueError:
    93	                    pass
    94	                break
    95	    return best
    96	
    97	
    98	def final_answer(transcript: str) -> str:
    99	    """Everything after the last `codex` marker: the model's last message."""
   100	    i = transcript.rfind("\ncodex\n")
   101	    return transcript[i:] if i != -1 else transcript
   102	
   103	
   104	def independence(transcript_text: str) -> list[str]:
   105	    """Commands in the transcript that touched a verifier output. Empty = independent."""
   106	    bad = []
   107	    blocks = re.split(r"\n(?=exec\n)", transcript_text)
   108	    for b in blocks[1:]:
   109	        cmd = b.split("\n", 2)[1] if "\n" in b else b
   110	        if any(f in cmd for f in FORBIDDEN):
   111	            bad.append(cmd[:200])
   112	    return bad
   113	
   114	
   115	def run_section(root: Path, name: str, ids: list[str], rows: list[vrubric.Row], timeout: int = 3000) -> subprocess.Popen:
   116	    d = root / TRANSCRIPTS
   117	    d.mkdir(parents=True, exist_ok=True)
   118	    prompt = PROMPT.format(rows=_rows_text(rows, ids))
   119	    out = open(d / f"{name}.md", "wb")
   120	    env = envsafe.tool_env()
   121	    return subprocess.Popen(["codex", "exec", "-m", MODEL, "-c", "model_reasoning_effort=xhigh", "-s", "read-only", "-C", str(root), prompt],
   122	                            stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, cwd=str(root), env=env)
   123	
   124	
   125	def run(root: Path, *, parallel: int = 4, only: list[str] | None = None, say: Callable[[str], None] = print) -> int:
   126	    root = Path(root)
   127	    rows = vrubric.load(root)
   128	    gone = runner.clear_outputs(root)
   129	    say(f"cleared {len(gone)} verifier outputs so Astra cannot read them")
   130	    digest = idx.digest_of_outputs(root)
   131	    names = [n for n in SECTIONS if not only or n in only]
   132	    running: dict[str, subprocess.Popen] = {}
   133	    queue = list(names)
   134	    results: dict[str, int] = {}
   135	    t0 = time.time()
   136	    while queue or running:
   137	        while queue and len(running) < parallel:
   138	            n = queue.pop(0)
   139	            say(f"astra {n}: start ({', '.join(SECTIONS[n])})")
   140	            running[n] = run_section(root, n, SECTIONS[n], rows)
   141	        for n, p in list(running.items()):
   142	            if p.poll() is not None:
   143	                results[n] = p.returncode
   144	                running.pop(n)
   145	                say(f"astra {n}: exit {p.returncode} after {time.time() - t0:.0f}s")
   146	        time.sleep(3)
   147	    return assemble(root, rows, digest, results)
   148	
   149	
   150	def assemble(root: Path, rows: list[vrubric.Row], digest: str, exits: dict[str, int] | None = None) -> int:
   151	    by = vrubric.by_id(rows)
   152	    got: dict[str, dict] = {}
   153	    tx: dict[str, dict] = {}
   154	    problems: list[str] = []
   155	    for name, ids in SECTIONS.items():
   156	        p = root / TRANSCRIPTS / f"{name}.md"
   157	        if not p.is_file():
   158	            problems.append(f"{name}: no transcript")
   159	            continue
   160	        text = p.read_text(encoding="utf-8", errors="replace")
   161	        bad = independence(text)
   162	        tx[name] = {"path": f"{TRANSCRIPTS}/{name}.md", "sha256": sha256_file(p), "model_ok": f"model: {MODEL}" in text[:4000],
   163	                    "read_only": "sandbox: read-only" in text[:4000], "touched_verifier_output": bad, "exit": (exits or {}).get(name)}
   164	        ans = parse_answer(final_answer(text))
   165	        if not ans:
   166	            problems.append(f"{name}: no JSON answer")
   167	            continue
   168	        for r in ans["rows"]:
   169	            if r.get("id") in ids and r.get("id") not in got:
   170	                got[r["id"]] = {"status": str(r.get("status", "")).lower(), "evidence": [str(e) for e in r.get("evidence", [])][:8],
   171	                                "reason": str(r.get("reason", ""))[:700], "section": name}
   172	    missing = [i for ids in SECTIONS.values() for i in ids if i not in got]
   173	    earned = 0
   174	    lines = ["| ID | Pts | Astra | Reason | Evidence read |", "|---|---|---|---|---|"]
   175	    for r in rows:
   176	        if r.id == SELF:
   177	            lines.append(f"| {r.id} | {r.weight} | self | Astra does not score its own row; the code check compares the other {100 - r.weight} points. | |")
   178	            continue
   179	        g = got.get(r.id)
   180	        if not g:
   181	            lines.append(f"| {r.id} | {r.weight or 'gate'} | missing | no answer from Astra | |")
   182	            continue
   183	        pts = r.weight if g["status"] == "pass" and r.kind == "row" else 0
   184	        earned += pts
   185	        lines.append(f"| {r.id} | {r.weight or 'gate'} | {g['status']} ({pts}) | {g['reason'].replace('|', '/')} | "
   186	                     f"{', '.join('`' + e + '`' for e in g['evidence'][:4])} |")
   187	    data = {"schema": "astra-v1", "model": MODEL, "made_at": utc(), "o_digest": digest,
   188	            "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"), "rows": got, "transcripts": tx, "missing": missing,
   189	            "problems": problems, "earned_excluding_I4": earned}
   190	    md = [f"# Astra scorecard", "",
   191	          f"Model `{MODEL}`, read-only, xhigh effort, made {data['made_at']} UTC. Outputs digest `{digest}`. Rubric SHA-256 `{data['rubric_sha256'][:16]}`.", "",
   192	          f"Astra read the evidence files itself. The code verifier's score file, scorecard and per-row records were deleted before the run, "
   193	          f"and the transcripts were scanned for any command that touched them: "
   194	          f"{'none did' if not any(t['touched_verifier_output'] for t in tx.values()) else 'SOME DID, see the data block'}.", "",
   195	          f"**Astra total, excluding I4 (the row Astra does not score): {earned} of {100 - by[SELF].weight}.**", ""] + lines + \
   196	         ["", "## Data", "", "```json", json.dumps(data, indent=1, sort_keys=True), "```", ""]
   197	    atomic_write_bytes(root / OUT, "\n".join(md).encode("utf-8"))
   198	    return 0 if not missing and not problems else 1
   199	
   200	
   201	def read(root: Path) -> dict | None:
   202	    p = Path(root) / OUT
   203	    if not p.is_file():
   204	        return None
   205	    m = re.search(r"```json\n(.*?)\n```", p.read_text(encoding="utf-8"), re.S)
   206	    try:
   207	        return json.loads(m.group(1)) if m else None
   208	    except ValueError:
   209	        return None
   210	
   211	
   212	def compare(results: dict[str, dict], data: dict, rows: list) -> dict:
   213	    """Code score against Astra's, row by row. `results` is id -> check record; `data` is `read()`. Excludes the self row.
   214	
   215	    A violation is a row Astra did not pass whose code record scored points or passed. A difference is a row where the two
   216	    earned different points (a gate: where one says pass and the other not). Each difference gets a reason from the code
   217	    record (its failing parts, the person it waits on or the CODE-gate verdict) beside Astra's own reason."""
   218	    got = (data or {}).get("rows", {})
   219	    out = {"code": 0, "astra": 0, "violations": [], "differences": [], "unexplained": [], "rows": 0}
   220	    for r in rows:
   221	        if r.id == SELF:
   222	            continue
   223	        rec = results.get(r.id) or {}
   224	        a = got.get(r.id) or {}
   225	        a_pass = a.get("status") == "pass"
   226	        a_pts = r.weight if a_pass and r.kind == "row" else 0
   227	        c_pass = bool(rec.get("passed"))
   228	        c_pts = int(rec.get("points") or 0)
   229	        out["rows"] += 1
   230	        out["code"] += c_pts
   231	        out["astra"] += a_pts
   232	        if c_pass and not a_pass:
   233	            out["violations"].append(f"{r.id}: code passed, Astra said {a.get('status') or 'nothing'}")
   234	        if c_pass != a_pass or c_pts != a_pts:
   235	            if rec.get("waiting_on_person"):
   236	                why = f"code: waiting on a person ({rec.get('waiting_for') or rec.get('blocker')})"
   237	            elif rec.get("would_pass_without_code_gate") and not rec.get("code_gate", {}).get("ok", True):
   238	                why = f"code: every part passes but the CODE gate scored 0 ({str((rec.get('code_gate') or {}).get('reason'))[:120]})"
   239	            elif rec.get("blocker"):
   240	                why = f"code: {str(rec.get('blocker'))[:200]}"
   241	            elif not rec:
   242	                why = ""
   243	            else:
   244	                why = "code: no blocker recorded"
   245	            ar = str(a.get("reason") or "").strip()
   246	            d = {"id": r.id, "code_points": c_pts, "astra_points": a_pts, "code_passed": c_pass, "astra_status": a.get("status"), "why_code": why, "why_astra": ar[:300]}
   247	            out["differences"].append(d)
   248	            if not why or not ar or why.endswith("no blocker recorded"):
   249	                out["unexplained"].append(r.id)
   250	    return out

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/verify/checklib.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
     2	
     3	The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
     4	report of itself.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	import shutil
    11	import statistics
    12	import tempfile
    13	from pathlib import Path
    14	
    15	PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?\s*[:\-]?\s+(.*)$")
    16	
    17	
    18	def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    19	    """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail."""
    20	    out: list[tuple[str, bool, str]] = []
    21	    lines = cmd.lines()
    22	    for i, ln in enumerate(lines):
    23	        m = PART.match(ln)
    24	        if not m:
    25	            continue
    26	        tag, name = m.group(1).upper(), m.group(2).strip()
    27	        if tag == "WARN" and not warn_ok:
    28	            ok = False
    29	        else:
    30	            ok = tag in ("PASS", "OK", "WARN")
    31	        detail = ""
    32	        if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    33	            detail = lines[i + 1].strip()
    34	        out.append((name[:140], ok, detail[:240]))
    35	    return out
    36	
    37	
    38	def probe(ctx, path) -> dict | None:
    39	    """ffprobe the file ourselves (not the pipeline's report)."""
    40	    p = ctx.path(path)
    41	    if not p.is_file():
    42	        return None
    43	    ctx.sha(p)
    44	    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    45	    if not c.ok:
    46	        return None
    47	    try:
    48	        return json.loads(c.out[c.out.find("{"):])
    49	    except ValueError:
    50	        return None
    51	
    52	
    53	def video_stream(pr: dict) -> dict:
    54	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    55	
    56	
    57	def audio_stream(pr: dict) -> dict:
    58	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    59	
    60	
    61	def fps(stream: dict) -> float | None:
    62	    try:
    63	        a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    64	        return int(a) / int(b) if int(b) else None
    65	    except (ValueError, ZeroDivisionError):
    66	        return None
    67	
    68	
    69	def loudness(ctx, path) -> dict | None:
    70	    """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    71	    p = ctx.path(path)
    72	    if not p.is_file():
    73	        return None
    74	    ctx.sha(p)
    75	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    76	    tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    77	    i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    78	    tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    79	    if not i:
    80	        return None
    81	    return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    82	
    83	
    84	def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    85	    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines."""
    86	    p = ctx.path(path)
    87	    ctx.sha(p)
    88	    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    89	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
    90	    return [ln for ln in c.lines() if re.search(rx, ln)]
    91	
    92	
    93	def median(xs):
    94	    return statistics.median(xs) if xs else None
    95	
    96	
    97	def tempdir(prefix: str = "verify-") -> Path:
    98	    return Path(tempfile.mkdtemp(prefix=prefix))
    99	
   100	
   101	def rmtree(p: Path) -> None:
   102	    shutil.rmtree(p, ignore_errors=True)
   103	
   104	
   105	def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   106	    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   107	    return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   108	
   109	
   110	def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   111	    es = qc_checks(qc, *rubrics)
   112	    bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   113	    return (bool(es) and not bad), bad
   114	
   115	
   116	def count_words(s: str) -> int:
   117	    return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   118	
   119	
   120	def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
   121	    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
   122	    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   123	            *extra, *paths]
   124	    c = ctx.sh(argv, timeout=900)
   125	    m = re.search(r"(\d+) passed", c.out)
   126	    f = re.search(r"(\d+) failed", c.out)
   127	    n = int(m.group(1)) if m else 0
   128	    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   129	    return (name, c.rc == 0 and n >= min_tests and not f,
   130	            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")
   131	
   132	
   133	def cmd_json(cmd):
   134	    """The first JSON object in a command's output, or {}."""
   135	    out = cmd.out
   136	    i = out.find("{")
   137	    if i < 0:
   138	        return {}
   139	    try:
   140	        return json.loads(out[i:])
   141	    except ValueError:
   142	        dec = json.JSONDecoder()
   143	        try:
   144	            return dec.raw_decode(out[i:])[0]
   145	        except ValueError:
   146	            return {}
   147	
   148	
   149	def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   150	    return (name, bool(ok), detail[:240])
   151	
   152	
   153	def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
   154	    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   155	    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing)."""
   156	    r = ctx.all_of(parts)
   157	    if not r["passed"]:
   158	        return r
   159	    dec = getattr(ctx.shared, "dec", {}) or {}
   160	    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   161	    if pending:
   162	        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   163	    return r
   164	
   165	
   166	def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   167	    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   168	    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   169	    import subprocess
   170	    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   171	                          "images": {k: str(v) for k, v in images.items()}})
   172	    try:
   173	        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40)
   174	        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   175	        return {q: float(a["noul"]) for q, a in ans.items()} if ans and all("noul" in a for a in ans.values()) else None
   176	    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   177	        return None
   178	
   179	
   180	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   181	    """Re-hash every output (and every input that resolves to a file) listed in `<reldir>/manifest.json` from the bytes."""
   182	    from _lib.hashing import sha256_file
   183	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   184	    base = ctx.path(reldir)
   185	    bad, n = [], 0
   186	    for side in ("outputs", "inputs"):
   187	        for e in man.get(side, []) or []:
   188	            p = e.get("path", "") if isinstance(e, dict) else ""
   189	            f = next((c for c in (base / p, ctx.root / p, ctx.O / p) if p and c.is_file()), None)
   190	            if f is None:
   191	                if side == "outputs":
   192	                    bad.append(f"{p} missing")
   193	                continue
   194	            n += 1
   195	            if sha256_file(f) != e.get("sha256"):
   196	                bad.append(f"{p} changed since the manifest")
   197	    outs = len(man.get("outputs", []) or [])
   198	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   199	
   200	
   201	def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   202	    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   203	    r = ctx.engine(*args, timeout=timeout)
   204	    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   205	    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   206	    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   207	
   208	
   209	def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   210	    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran."""
   211	    r = ctx.engine("test", "--only", pipeline, timeout=900)
   212	    m = re.search(r"Ran (\d+) tests?", r.out)
   213	    n = int(m.group(1)) if m else 0
   214	    return (name, r.ok and n >= min_tests, f"ran {n} tests; exit {r.rc}")
   215	
   216	
   217	def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
   218	    """The blind-panel half of a row. Re-reads the newest verdict.json under A/blind/<kind>/ and recomputes the rule from the raw ballots
   219	    (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and every slop control, three families)."""
   220	    base = ctx.A / "blind" / kind
   221	    vs = sorted(base.glob("*/verdict.json"), key=lambda p: (ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")) if base.is_dir() else []
   222	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   223	    if not vs:
   224	        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   225	    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
   226	    bad, fam = [], set()
   227	    for jn, j in (v.get("judges") or {}).items():
   228	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
   229	        okj = m is not None and m >= 4.4 and dims and all(x >= 4.0 for x in dims.values()) and roles.get("candidate", -1) > max([x for r, x in roles.items() if r != "candidate"] or [9])
   230	        if okj:
   231	            fam.add(j.get("family"))
   232	        else:
   233	            bad.append(f"{jn} mean {m}")
   234	    ok = not bad and len(fam) >= 3 and v.get("passed") is True
   235	    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; judges failing {bad}; families passing {sorted(f for f in fam if f)}")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/verify/cli.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""engine verify: score the rubric from bytes.
     2	
     3	    engine verify --run acceptance-01 --all     the acceptance run: start from empty outputs, run every check, write
     4	                                                score.json and scorecard.md, exit 0 only at 98 with every gate green
     5	    engine verify --all                         the nightly run (launchd): the same run, a dated copy in 08-audit/verify/,
     6	                                                one line to #agent-alerts when the score drops
     7	    engine verify B2 HG4                        run named checks; the record is written, the score is not
     8	    engine verify decisions [--ingest|--post-card|--record ID --ts TS]
     9	    engine verify findings [--compile]
    10	    engine verify index [--check]
    11	    engine verify astra [--only SECTION ...]    the independent scorer (rubric I4)
    12	    engine verify status                        print the last score
    13	"""
    14	from __future__ import annotations
    15	
    16	import argparse
    17	import json
    18	import shutil
    19	import sys
    20	from pathlib import Path
    21	
    22	SUMMARY = "score the rubric from bytes: every row and hard gate, a score file, exit 0 only at 98 with all gates green"
    23	WORDS = {"decisions", "findings", "index", "index-check", "astra", "status", "rubric"}
    24	
    25	
    26	def _root() -> Path:
    27	    from _lib.paths import engine_root
    28	    return Path(engine_root())
    29	
    30	
    31	def _print_totals(doc: dict, say=print) -> None:
    32	    t = doc["totals"]
    33	    say("")
    34	    say(f"score {t['earned']} of {t['possible']} (pass mark {t['pass_mark']}); hard gates green {t['gates_green']} of {t['gates_total']}; "
    35	        f"open BLOCK findings {len(t['open_block_findings'])}")
    36	    say("result: " + ("PASS" if t["pass"] else "NOT PASSED"))
    37	    if t["failed_rows"]:
    38	        say("failed rows: " + ", ".join(t["failed_rows"]))
    39	    if t["waiting_on_person"]:
    40	        say("waiting on a person: " + ", ".join(t["waiting_on_person"]))
    41	    red = [g for g, v in t["gates"].items() if not v["green"]]
    42	    if red:
    43	        say("red gates: " + ", ".join(red))
    44	
    45	
    46	def _nightly(root: Path, doc: dict) -> None:
    47	    from datetime import datetime, timezone
    48	    from _lib.atomic import atomic_write_json
    49	    day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    50	    d = root / "08-audit" / "verify" / day
    51	    d.mkdir(parents=True, exist_ok=True)
    52	    prev = sorted(p for p in (root / "08-audit" / "verify").glob("20??-??-??") if p.name < day)
    53	    last = None
    54	    if prev and (prev[-1] / "score.json").is_file():
    55	        try:
    56	            last = json.loads((prev[-1] / "score.json").read_text(encoding="utf-8"))["totals"]
    57	        except (ValueError, KeyError):
    58	            last = None
    59	    atomic_write_json(d / "score.json", doc)
    60	    src = root / "08-audit" / "acceptance-01" / "scorecard.md"
    61	    if src.is_file():
    62	        shutil.copyfile(src, d / "scorecard.md")
    63	    t = doc["totals"]
    64	    drop = last is not None and (t["earned"] < last["earned"] or t["gates_green"] < last["gates_green"])
    65	    if drop or (not t["pass"] and last is None):
    66	        from ops import alert
    67	        gone = [r for r in (last or {}).get("failed_rows", []) if r not in t["failed_rows"]]
    68	        newly = [r for r in t["failed_rows"] if r not in (last or {}).get("failed_rows", [])]
    69	        msg = (f"ZAB verify {day}: score {t['earned']}/{t['possible']}"
    70	               + (f" (was {last['earned']})" if last else "") + f", gates {t['gates_green']}/{t['gates_total']}"
    71	               + (f", newly failing {','.join(newly[:8])}" if newly else "") + f" | {d / 'scorecard.md'}")
    72	        alert.send(msg, key=f"zab-verify-{day}", every=20 * 3600)
    73	
    74	
    75	def _run(args, root: Path) -> int:
    76	    from verify import runner
    77	    only = [i.upper() for i in args.ids] or None
    78	    if args.run and args.run != "acceptance-01":
    79	        print(f"engine verify: unknown run {args.run!r}; the only run is acceptance-01", file=sys.stderr)
    80	        return 2
    81	    if not args.all and not only:
    82	        print(__doc__)
    83	        return 2
    84	    if args.all and only:
    85	        only = None
    86	    doc, rc = runner.run_all(root, only=only, offline=args.offline, reader=None, rebuild_db=not args.no_rebuild)
    87	    _print_totals(doc)
    88	    if args.json:
    89	        print(json.dumps(doc["totals"], indent=2, sort_keys=True))
    90	    if args.all and not args.run:
    91	        _nightly(root, doc)
    92	    return rc
    93	
    94	
    95	def _decisions(args, root: Path) -> int:
    96	    from verify import decisions
    97	    if args.post_card:
    98	        decisions.refresh(root, offline=True)
    99	        row = decisions.post_card(root)
   100	        print(f"card posted to {row['channel']} ts {row['ts']}")
   101	        return 0
   102	    if args.ingest:
   103	        done = decisions.ingest(root)
   104	        print("recorded: " + (", ".join(done) or "none"))
   105	    if args.record:
   106	        row = decisions.record(root, args.record, channel=args.channel, thread_ts=args.thread_ts, ts=args.ts)
   107	        print(f"recorded {row['id']} by {row['person']}")
   108	    st = decisions.refresh(root, offline=args.offline)
   109	    for k, v in st.items():
   110	        print(f"{k:<18} {v['state']:<12} code {v['digest']}  {v['reason']}")
   111	    return 0
   112	
   113	
   114	def _findings(args, root: Path) -> int:
   115	    from verify import findings
   116	    if args.compile:
   117	        rows = findings.compile_findings(root)
   118	        findings.write(root, rows)
   119	    s = findings.summary(findings.read(root))
   120	    print(json.dumps(s, indent=2, sort_keys=True))
   121	    return 0 if not s["open_block"] else 1
   122	
   123	
   124	def _index(args, root: Path, check_only: bool) -> int:
   125	    from verify import index
   126	    res = index.check(root) if (check_only or args.check) else index.build(root, phase=2)
   127	    print(json.dumps({k: v for k, v in res.items() if k != "bad"} | {"bad": res["bad"][:10]}, indent=2, sort_keys=True))
   128	    return 0 if res["ok"] else 1
   129	
   130	
   131	def _astra(args, root: Path) -> int:
   132	    from verify import astra
   133	    if args.assemble:
   134	        from verify import index, vrubric
   135	        rows = vrubric.load(root)
   136	        return astra.assemble(root, rows, index.digest_of_outputs(root))
   137	    return astra.run(root, only=args.only or None, parallel=args.parallel)
   138	
   139	
   140	def _status(root: Path) -> int:
   141	    p = root / "08-audit" / "acceptance-01" / "score.json"
   142	    if not p.is_file():
   143	        print("no score yet: run `engine verify --run acceptance-01 --all`")
   144	        return 1
   145	    doc = json.loads(p.read_text(encoding="utf-8"))
   146	    print(f"run {doc['run_id']} finished {doc['finished_at']}")
   147	    _print_totals(doc)
   148	    return 0 if doc["totals"]["pass"] else 1
   149	
   150	
   151	def _main(args) -> int:
   152	    root = _root()
   153	    word = args.ids[0] if args.ids and args.ids[0] in WORDS else None
   154	    if word == "decisions":
   155	        return _decisions(args, root)
   156	    if word == "findings":
   157	        return _findings(args, root)
   158	    if word in ("index", "index-check"):
   159	        return _index(args, root, word == "index-check")
   160	    if word == "astra":
   161	        return _astra(args, root)
   162	    if word == "status":
   163	        return _status(root)
   164	    if word == "rubric":
   165	        from verify import vrubric
   166	        for r in vrubric.load(root):
   167	            print(f"{r.id:<4} {r.weight or 'gate':>4}  {r.judge}")
   168	        return 0
   169	    return _run(args, root)
   170	
   171	
   172	def register(parser) -> None:
   173	    parser.add_argument("ids", nargs="*", help="check IDs (B2 HG4) or a word: decisions findings index index-check astra status rubric")
   174	    parser.add_argument("--run", metavar="NAME", help="the acceptance run (acceptance-01)")
   175	    parser.add_argument("--all", action="store_true", help="every row and hard gate")
   176	    parser.add_argument("--json", action="store_true", help="print the totals as JSON")
   177	    parser.add_argument("--offline", action="store_true", help="do not re-read Slack for human records")
   178	    parser.add_argument("--no-rebuild", action="store_true", help="keep data/engine.sqlite as it is (tests)")
   179	    g = parser.add_argument_group("decisions")
   180	    g.add_argument("--ingest", action="store_true", help="record valid human replies from the card thread")
   181	    g.add_argument("--post-card", action="store_true", help="post one card to #agent-inbox")
   182	    g.add_argument("--record", metavar="ID", help="record one reply (needs --channel --thread-ts --ts)")
   183	    g.add_argument("--channel", default="C0CGC45FS2E")
   184	    g.add_argument("--thread-ts")
   185	    g.add_argument("--ts")
   186	    g2 = parser.add_argument_group("findings / index / astra")
   187	    g2.add_argument("--compile", action="store_true", help="findings: rebuild findings.jsonl from the review files")
   188	    g2.add_argument("--check", action="store_true", help="index: only check, do not rebuild")
   189	    g2.add_argument("--only", nargs="*", help="astra: section names")
   190	    g2.add_argument("--assemble", action="store_true", help="astra: rebuild the scorecard from the transcripts")
   191	    g2.add_argument("--parallel", type=int, default=4)
   192	    parser.set_defaults(func=_main)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/verify/codegate.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.
     2	
     3	A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
     4	and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
     5	runner accepts a record only when
     6	  * the file's current bytes hash to the recorded SHA-256,
     7	  * the transcript exists and hashes to the recorded transcript SHA-256,
     8	  * the transcript header says `model: gpt-6.1-sol` and read-only sandbox, and
     9	  * either the transcript holds the token of the current bytes (Sol read exactly these bytes), or the record is
    10	    `fixed-after-escalation` and every finding it lists is closed in 08-audit/findings.jsonl.
    11	A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	from dataclasses import dataclass
    17	from pathlib import Path
    18	
    19	from _lib.hashing import sha256_file
    20	
    21	REVIEWS = "08-audit/checks/reviews"
    22	CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
    23	SOL_MODEL = "gpt-6.1-sol"
    24	
    25	
    26	def token(rel: str, sha: str) -> str:
    27	    return f"{rel}@{sha[:16]}"
    28	
    29	
    30	def core_members(root: Path) -> list[str]:
    31	    d = Path(root) / "03-pipelines" / "verify"
    32	    names = sorted(p.name for p in d.glob("*.py"))
    33	    return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]
    34	
    35	
    36	def core_sha(root: Path) -> tuple[str, dict[str, str]]:
    37	    from _lib.hashing import sha256_json
    38	    files = {}
    39	    for rel in core_members(root):
    40	        p = Path(root) / rel
    41	        files[rel] = sha256_file(p) if p.is_file() else "missing"
    42	    return sha256_json(files), files
    43	
    44	
    45	@dataclass(frozen=True)
    46	class Verdict:
    47	    ok: bool
    48	    reason: str
    49	    record: dict | None = None
    50	
    51	
    52	def _load(path: Path) -> dict | None:
    53	    try:
    54	        d = json.loads(path.read_text(encoding="utf-8"))
    55	        return d if isinstance(d, dict) else None
    56	    except (OSError, ValueError):
    57	        return None
    58	
    59	
    60	def _closed(root: Path, ids: list[str]) -> tuple[bool, str]:
    61	    rows = {}
    62	    p = Path(root) / "08-audit" / "findings.jsonl"
    63	    try:
    64	        for ln in p.read_text(encoding="utf-8").splitlines():
    65	            if ln.strip():
    66	                r = json.loads(ln)
    67	                rows[r.get("id")] = r      # later rows supersede earlier ones
    68	    except (OSError, ValueError):
    69	        return False, "findings.jsonl cannot be read"
    70	    for i in ids:
    71	        r = rows.get(i)
    72	        if r is None:
    73	            return False, f"finding {i} is not in findings.jsonl"
    74	        if r.get("status") not in ("fixed", "false", "no_change_needed"):
    75	            return False, f"finding {i} is {r.get('status')}"
    76	    return True, "all listed findings closed"
    77	
    78	
    79	def _check_transcript(root: Path, rec: dict, need_token: str | None) -> tuple[bool, str]:
    80	    tp = Path(root) / str(rec.get("transcript", ""))
    81	    if not rec.get("transcript") or not tp.is_file():
    82	        return False, "no Sol transcript on file"
    83	    if sha256_file(tp) != rec.get("transcript_sha256"):
    84	        return False, "the Sol transcript changed after the record was made"
    85	    head = tp.read_text(encoding="utf-8", errors="replace")[:4000]
    86	    if f"model: {SOL_MODEL}" not in head:
    87	        return False, f"the transcript header is not a {SOL_MODEL} session"
    88	    if "sandbox: read-only" not in head:
    89	        return False, "the transcript is not from a read-only review session"
    90	    if need_token is not None:
    91	        txt = tp.read_text(encoding="utf-8", errors="replace")
    92	        i = txt.find("\ncodex\n")          # only what the model said counts; the prompt echo above the first marker does not
    93	        if i < 0 or need_token not in txt[i:]:
    94	            return False, "the transcript does not name these exact bytes in the model's own output"
    95	    return True, "transcript ok"
    96	
    97	
    98	def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
    99	    """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   100	    root = Path(root)
   101	    f = root / rel_file
   102	    if not f.is_file():
   103	        return Verdict(False, f"{rel_file} does not exist")
   104	    rec = _load(root / REVIEWS / f"{rid}.json")
   105	    if rec is None:
   106	        return Verdict(False, f"no Sol review record for {rid}")
   107	    sha = sha256_file(f)
   108	    if rec.get("sha256") != sha:
   109	        return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   110	    if rec.get("path") != rel_file:
   111	        return Verdict(False, "the record names a different file", rec)
   112	    verdict = rec.get("verdict")
   113	    if verdict == "clean":
   114	        ok, why = _check_transcript(root, rec, token(rel_file, sha))
   115	    elif verdict == "fixed-after-escalation":
   116	        ok, why = _check_transcript(root, rec, None)
   117	        if ok:
   118	            ids = rec.get("closed_findings") or []
   119	            if not ids:
   120	                ok, why = False, "fixed-after-escalation record lists no findings"
   121	            else:
   122	                ok, why = _closed(root, ids)
   123	    else:
   124	        ok, why = False, f"unknown verdict {verdict!r}"
   125	    return Verdict(ok, why, rec)
   126	
   127	
   128	def check_core(root: Path) -> Verdict:
   129	    root = Path(root)
   130	    rec = _load(root / REVIEWS / "_core.json")
   131	    if rec is None:
   132	        return Verdict(False, "no Sol review record for the verifier core")
   133	    now, files = core_sha(root)
   134	    if rec.get("core_sha256") != now:
   135	        changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
   136	        return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
   137	    verdict = rec.get("verdict")
   138	    if verdict == "clean":
   139	        toks = [token(k, v) for k, v in files.items()]
   140	        tp = root / str(rec.get("transcript", ""))
   141	        ok, why = _check_transcript(root, rec, None)
   142	        if ok:
   143	            text = tp.read_text(encoding="utf-8", errors="replace")
   144	            text = text[text.find("\ncodex\n"):] if "\ncodex\n" in text else ""     # the model's own output only
   145	            missing = [t for t in toks if t not in text]
   146	            if missing:
   147	                ok, why = False, f"the transcript does not name these exact bytes: {missing[:3]}"
   148	    elif verdict == "fixed-after-escalation":
   149	        ok, why = _check_transcript(root, rec, None)
   150	        if ok:
   151	            ids = rec.get("closed_findings") or []
   152	            ok, why = (_closed(root, ids) if ids else (False, "fixed-after-escalation record lists no findings"))
   153	    else:
   154	        ok, why = False, f"unknown verdict {verdict!r}"
   155	    return Verdict(ok, why, rec)
   156	
   157	
   158	def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
   159	                 closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "") -> Path:
   160	    from _lib.atomic import atomic_write_json
   161	    root = Path(root)
   162	    sha = sha256_file(root / rel_file)
   163	    tp = root / transcript_rel
   164	    rec = {"id": rid, "path": rel_file, "sha256": sha, "token": token(rel_file, sha), "reviewer": SOL_MODEL,
   165	           "effort": "xhigh", "transcript": transcript_rel, "transcript_sha256": sha256_file(tp),
   166	           "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   167	    return atomic_write_json(root / REVIEWS / f"{rid}.json", rec)
   168	
   169	
   170	def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
   171	                      reviewed_at: str | None = None, note: str = "") -> Path:
   172	    from _lib.atomic import atomic_write_json
   173	    root = Path(root)
   174	    digest, files = core_sha(root)
   175	    tp = root / transcript_rel
   176	    rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
   177	           "transcript": transcript_rel, "transcript_sha256": sha256_file(tp), "verdict": verdict,
   178	           "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   179	    return atomic_write_json(root / REVIEWS / "_core.json", rec)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/verify/ctx.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""What a check sees: one context per run, shared by every check.
     2	
     3	A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
     4	  - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
     5	  - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
     6	    token survives `_lib.envsafe.tool_env`), capture its output and record it in the check's proof. Identical argv run
     7	    once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
     8	  - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
     9	  - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.
    10	
    11	Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	import os
    17	import re
    18	import subprocess
    19	import threading
    20	import time
    21	from concurrent.futures import Future, ThreadPoolExecutor
    22	from dataclasses import dataclass, field
    23	from pathlib import Path
    24	from typing import Any
    25	
    26	from _lib import envsafe
    27	from _lib.hashing import sha256_bytes, sha256_file
    28	
    29	ACCEPT = "acceptance-01"
    30	MAX_KEEP = 200_000            # characters of one command's output kept in memory
    31	TAIL = 600                    # characters of output stored in the proof record
    32	
    33	_SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    34	                     r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    35	
    36	
    37	def redact(text: str) -> str:
    38	    return _SECRET.sub("[redacted]", text)
    39	
    40	
    41	@dataclass
    42	class Cmd:
    43	    argv: list[str]
    44	    rc: int
    45	    out: str
    46	    secs: float
    47	    timed_out: bool = False
    48	
    49	    @property
    50	    def ok(self) -> bool:
    51	        return self.rc == 0 and not self.timed_out
    52	
    53	    def record(self) -> dict:
    54	        out = redact(self.out)
    55	        return {"argv": [redact(a) for a in self.argv], "rc": self.rc, "secs": round(self.secs, 1),
    56	                "timed_out": self.timed_out, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    57	                "output_tail": out[-TAIL:]}
    58	
    59	    def lines(self) -> list[str]:
    60	        return self.out.splitlines()
    61	
    62	    def json(self) -> Any:
    63	        """The last JSON document in the output (a whole-output document first, then the last line that parses)."""
    64	        text = self.out.strip()
    65	        try:
    66	            return json.loads(text)
    67	        except ValueError:
    68	            pass
    69	        start = text.find("\n{")
    70	        while start != -1:
    71	            try:
    72	                return json.loads(text[start + 1:])
    73	            except ValueError:
    74	                start = text.find("\n{", start + 1)
    75	        for ln in reversed(text.splitlines()):
    76	            try:
    77	                return json.loads(ln)
    78	            except ValueError:
    79	                continue
    80	        raise ValueError("no JSON in the command output")
    81	
    82	
    83	class Shared:
    84	    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
    85	
    86	    def __init__(self, root: Path, run_id: str):
    87	        self.root = root
    88	        self.run_id = run_id
    89	        self._cmds: dict[tuple, Future] = {}
    90	        self._lock = threading.Lock()
    91	        self._shas: dict[str, str] = {}
    92	        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
    93	        self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
    94	
    95	    def close(self) -> None:
    96	        self.pool.shutdown(wait=False, cancel_futures=True)
    97	
    98	
    99	class Ctx:
   100	    def __init__(self, shared: Shared, rid: str):
   101	        self.shared = shared
   102	        self.rid = rid
   103	        self.root = shared.root
   104	        self.O = self.root / "07-outputs" / ACCEPT
   105	        self.A = self.root / "08-audit" / ACCEPT
   106	        self.commands: list[dict] = []
   107	        self.inputs: dict[str, str] = {}
   108	        self.artefacts: list[str] = []
   109	        self.notes: list[str] = []
   110	
   111	    # ---- files -------------------------------------------------------------------------------------------
   112	    def path(self, rel: str | Path) -> Path:
   113	        p = Path(rel)
   114	        return p if p.is_absolute() else self.root / p
   115	
   116	    def rel(self, p: str | Path) -> str:
   117	        try:
   118	            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   119	        except ValueError:
   120	            return str(p)
   121	
   122	    def exists(self, rel: str | Path) -> bool:
   123	        return self.path(rel).exists()
   124	
   125	    def sha(self, rel: str | Path) -> str | None:
   126	        p = self.path(rel)
   127	        key = str(p)
   128	        with self.shared._lock:
   129	            if key in self.shared._shas:
   130	                h = self.shared._shas[key]
   131	                self.inputs[self.rel(p)] = h
   132	                return h
   133	        if not p.is_file():
   134	            return None
   135	        h = sha256_file(p)
   136	        with self.shared._lock:
   137	            self.shared._shas[key] = h
   138	        self.inputs[self.rel(p)] = h
   139	        return h
   140	
   141	    def json(self, rel: str | Path, default: Any = None) -> Any:
   142	        p = self.path(rel)
   143	        if not p.is_file():
   144	            return default
   145	        self.sha(p)
   146	        try:
   147	            return json.loads(p.read_text(encoding="utf-8"))
   148	        except (OSError, ValueError):
   149	            return default
   150	
   151	    def text(self, rel: str | Path, default: str = "") -> str:
   152	        p = self.path(rel)
   153	        if not p.is_file():
   154	            return default
   155	        self.sha(p)
   156	        return p.read_text(encoding="utf-8", errors="replace")
   157	
   158	    def jsonl(self, rel: str | Path) -> list[dict]:
   159	        out = []
   160	        for ln in self.text(rel).splitlines():
   161	            ln = ln.strip()
   162	            if ln:
   163	                try:
   164	                    out.append(json.loads(ln))
   165	                except ValueError:
   166	                    pass
   167	        return out
   168	
   169	    def files(self, rel: str, pattern: str = "*") -> list[Path]:
   170	        base = self.path(rel)
   171	        return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   172	
   173	    def art(self, *rels: str | Path) -> None:
   174	        for r in rels:
   175	            s = self.rel(r)
   176	            if s not in self.artefacts:
   177	                self.artefacts.append(s)
   178	
   179	    # ---- commands ----------------------------------------------------------------------------------------
   180	    def _env(self, extra: dict | None = None) -> dict:
   181	        env = envsafe.tool_env()
   182	        env["ZS_ENGINE_ROOT"] = str(self.root)
   183	        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   184	        env.update(extra or {})
   185	        return env
   186	
   187	    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   188	        t0 = time.time()
   189	        try:
   190	            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   191	                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   192	            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   193	            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0)
   194	        except subprocess.TimeoutExpired as exc:
   195	            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   196	            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   197	        except OSError as exc:
   198	            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   199	
   200	    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   201	           cache: bool = True, async_: bool = False) -> Cmd:
   202	        """Run `argv` (once per verify run when `cache`) and record it in this check's proof."""
   203	        if not cache:
   204	            cmd = self._run(argv, timeout, cwd, env)
   205	        else:
   206	            key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   207	            with self.shared._lock:
   208	                fut = self.shared._cmds.get(key)
   209	                mine = fut is None
   210	                if mine:
   211	                    fut = Future()
   212	                    self.shared._cmds[key] = fut
   213	            if mine:
   214	                try:
   215	                    fut.set_result(self._run(argv, timeout, cwd, env))
   216	                except BaseException as exc:         # pragma: no cover - _run does not raise
   217	                    fut.set_exception(exc)
   218	            cmd = fut.result()
   219	        self.commands.append(cmd.record())
   220	        return cmd
   221	
   222	    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   223	        """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   224	        key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   225	        with self.shared._lock:
   226	            if key in self.shared._cmds:
   227	                return
   228	            self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   229	
   230	    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   231	        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   232	                       env=env, cache=cache)
   233	
   234	    def tool(self, name: str) -> str | None:
   235	        from shutil import which
   236	        return which(name, path=self._env().get("PATH"))
   237	
   238	    # ---- results -----------------------------------------------------------------------------------------
   239	    def _result(self, passed: bool, observed: str, **kw) -> dict:
   240	        r = {"passed": bool(passed), "observed": observed}
   241	        r.update({k: v for k, v in kw.items() if v is not None})
   242	        return r
   243	
   244	    def passed(self, observed: str, **kw) -> dict:
   245	        return self._result(True, observed, **kw)
   246	
   247	    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   248	        return self._result(False, observed, blocker=blocker or observed, **kw)
   249	
   250	    def waiting(self, observed: str, who: str, **kw) -> dict:
   251	        """Everything the machine can check holds, and the rest needs a named person's signed record."""
   252	        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   253	                            waiting_for=who, **kw)
   254	
   255	    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   256	        """Combine named sub-checks (name, ok, detail). Passes only when every part passes."""
   257	        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   258	        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   259	        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   260	        if bad:
   261	            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   262	        return self.passed(obs[:3000], parts=parts_doc, **kw)
   263	
   264	
   265	def new_ctx(shared: Shared, rid: str) -> Ctx:
   266	    return Ctx(shared, rid)
   267	
   268	
   269	def env_has(name: str) -> bool:
   270	    return bool(os.environ.get(name))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 01-plan/RUBRIC.md | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	# ZS Marketing Engine: the one rubric (ZAB-68)
     2	
     3	100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
     4	Date: 2026-11-19. Merged from `spec-fable.md` (A1-J4) and `spec-astra.md` (R01-R15). Spec: `SPEC.md`.
     5	
     6	Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
     7	`O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.
     8	
     9	## How scoring works
    10	
    11	- Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
    12	- With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
    13	- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
    14	- `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
    15	- Gate CODE: a changed check with no Sol review record scores 0. Astra scores from evidence, not from `score.json` (I4). A gap of more than 2 points between Astra and the code score fails the run.
    16	- Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.
    17	
    18	---
    19	
    20	## Hard gates (pass or the whole run fails, whatever the points)
    21	
    22	| ID | Gate | Check | Proof | Judge |
    23	|---|---|---|---|---|
    24	| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
    25	| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
    26	| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
    27	| HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
    28	| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
    29	| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
    30	| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
    31	| HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
    32	| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
    33	
    34	---
    35	
    36	## A. Foundation and data (10)
    37	
    38	| ID | Pts | Observable check | Proof artefact | Judge |
    39	|---|---|---|---|---|
    40	| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
    41	| A2 | 3 | JSONL tables exist for every table in SPEC 3.5 with schema validation. `engine db rebuild` recreates `data/engine.sqlite` from JSONL with equal row counts. Two concurrent writers produce no lost or torn row; a planted torn last record is quarantined. A repeated idempotency key writes once. Rehearsal rows sit in `data/_rehearsal/` and are excluded from live totals. | `A/checks/A2.json`, `data/` | CMD |
    42	| A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
    43	| A4 | 2 | The folder map of SPEC 9 exists. `README.md` and `assets/INDEX.json` index every asset by ID and SHA-256. `.gitignore` excludes `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder. `02-stack/STACK.md` and `04-agents/ROUTING.md` name every tool and model with its fallback. | `A/checks/A4.json` | FILE |
    44	
    45	## B. Gates and approvals (14)
    46	
    47	| ID | Pts | Observable check | Proof artefact | Judge |
    48	|---|---|---|---|---|
    49	| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
    50	| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
    51	| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
    52	| B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
    53	| B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |
    54	
    55	## C. Intel, plan, script, calendar (12)
    56	
    57	| ID | Pts | Observable check | Proof artefact | Judge |
    58	|---|---|---|---|---|
    59	| C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
    60	| C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
    61	| C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
    62	| C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |
    63	
    64	## D. Founder video (24)
    65	
    66	All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.
    67	
    68	| ID | Pts | Observable check | Proof artefact | Judge |
    69	|---|---|---|---|---|
    70	| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
    71	| D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
    72	| D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
    73	| D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
    74	| D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
    75	| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
    76	| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
    77	| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
    78	
    79	## E. Product film (8)
    80	
    81	| ID | Pts | Observable check | Proof artefact | Judge |
    82	|---|---|---|---|---|
    83	| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
    84	| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
    85	| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
    86	| E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |
    87	
    88	## F. Stills (5)
    89	
    90	| ID | Pts | Observable check | Proof artefact | Judge |
    91	|---|---|---|---|---|
    92	| F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
    93	| F2 | 2 | Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. | `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json` | CMD plus Jev |
    94	
    95	## G. AEO and email (8)
    96	
    97	| ID | Pts | Observable check | Proof artefact | Judge |
    98	|---|---|---|---|---|
    99	| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
   100	| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |
   101	
   102	## H. Measure and learn (6)
   103	
   104	| ID | Pts | Observable check | Proof artefact | Judge |
   105	|---|---|---|---|---|
   106	| H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
   107	| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |
   108	
   109	## I. Judging and audit (9)
   110	
   111	| ID | Pts | Observable check | Proof artefact | Judge |
   112	|---|---|---|---|---|
   113	| I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
   114	| I2 | 3 | For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. | `A/blind/*/verdicts.json`, `A/blind/summary.json` | PANEL |
   115	| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
   116	| I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |
   117	
   118	## J. Operations (2)
   119	
   120	| ID | Pts | Observable check | Proof artefact | Judge |
   121	|---|---|---|---|---|
   122	| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
   123	
   124	## K. OpenMausBot sandbox pilot (2)
   125	
   126	| ID | Pts | Observable check | Proof artefact | Judge |
   127	|---|---|---|---|---|
   128	| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
   129	
   130	---
   131	
   132	## Point table
   133	
   134	| Section | Points | Rows |
   135	|---|---|---|
   136	| A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
   137	| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
   138	| C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
   139	| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
   140	| E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
   141	| F Stills | 5 | F1 3, F2 2 |
   142	| G AEO and email | 8 | G1 4, G2 4 |
   143	| H Measure and learn | 6 | H1 3, H2 3 |
   144	| I Judging and audit | 9 | I1 3, I2 3, I3 1, I4 2 |
   145	| J Operations | 2 | J1 2 |
   146	| K OpenMausBot pilot | 2 | K1 2 |
   147	| **Total** | **100** | **Pass 98** |
   148	
   149	## Where a human is the only way to score
   150	
   151	Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
   152	
   153	## Mapping to the source specs
   154	
   155	| Merged row | Fable | Astra |
   156	|---|---|---|
   157	| A1-A4 | foundation criteria in A | R01 |
   158	| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
   159	| C1-C4 | intel, plan, script criteria | R05, R06 |
   160	| D1-D8 | founder video criteria | R07-R09 |
   161	| E1-E4 | product film criteria | R10 |
   162	| F1-F2 | stills criteria | R10 |
   163	| G1-G2 | AEO and email criteria | R11, R12 |
   164	| H1-H2 | measure and learn criteria | R13 |
   165	| I1-I4 | judge and audit criteria | R14, R15 |
   166	| J1, K1 | ops criteria | optional experiment |

codex
The core helpers already expose several candidate false-pass paths, especially around command provenance and review evidence. I’m tracing those through the actual I4 and CODE consumers before deciding which survive verification.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/verify/runner.py | sed -n '1,320p'; nl -ba 03-pipelines/verify/index.py | sed -n '1,300p'; nl -ba 03-pipelines/verify/vrubric.py | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.
     2	
     3	`run_all` does this, in this order:
     4	  1. Parse 01-plan/RUBRIC.md (100 points, nine hard gates). A parse that does not add up stops the run.
     5	  2. Gate CODE: the core (these files and RUBRIC.md) and every check file need a Sol review record for the bytes on
     6	     disk. A changed file with no record scores 0 for the rows it decides.
     7	  3. Start from empty: delete every output this verifier wrote earlier (A/checks, score.json, scorecard.md, review.html,
     8	     manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
     9	     a person made, and each is re-read from Slack before it counts.
    10	  4. Rebuild the SQLite index from the JSONL tables (HG8), build the review index for O, start the slow commands.
    11	  5. Run each check in its own try block. A check that raises scores 0 and says why.
    12	  6. Add up. Pass needs 98 or more, every hard gate green and no open BLOCK finding.
    13	  7. Write score.json and scorecard.md, then the review index for A, then check that every index link resolves.
    14	"""
    15	from __future__ import annotations
    16	
    17	import importlib.util
    18	import json
    19	import os
    20	import secrets
    21	import shutil
    22	import sys
    23	import time
    24	import traceback
    25	from datetime import datetime, timezone
    26	from pathlib import Path
    27	from typing import Callable
    28	
    29	from _lib.atomic import atomic_write_bytes, atomic_write_json
    30	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    31	
    32	from . import codegate, ctx as ctxmod, decisions, findings, vrubric
    33	
    34	ACCEPT = "acceptance-01"
    35	LAST = ("HG3", "HG8", "HG9", "I4")           # these read the other checks' records, so they run after them
    36	SLOW = (("product", "check"),)         # started in the background before the first check
    37	CHECK_TIMEOUT = 1500
    38	
    39	
    40	def utc() -> str:
    41	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    42	
    43	
    44	def paths(root: Path) -> dict[str, Path]:
    45	    root = Path(root)
    46	    A, O = root / "08-audit" / ACCEPT, root / "07-outputs" / ACCEPT
    47	    return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
    48	            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
    49	            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
    50	
    51	
    52	def clear_outputs(root: Path) -> list[str]:
    53	    """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    54	    P = paths(root)
    55	    gone: list[str] = []
    56	    if P["checks"].is_dir():
    57	        for f in sorted(P["checks"].glob("*.json")):
    58	            f.unlink()
    59	            gone.append(f.relative_to(root).as_posix())
    60	    for k in ("score", "scorecard", "review", "manifest"):
    61	        if P[k].is_file():
    62	            P[k].unlink()
    63	            gone.append(P[k].relative_to(root).as_posix())
    64	    return gone
    65	
    66	
    67	def load_check(path: Path) -> Callable:
    68	    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    69	    mod = importlib.util.module_from_spec(spec)
    70	    sys.modules[spec.name] = mod
    71	    spec.loader.exec_module(mod)
    72	    fn = getattr(mod, "run", None)
    73	    if not callable(fn):
    74	        raise RuntimeError(f"{path.name} has no run(ctx)")
    75	    return fn
    76	
    77	
    78	def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str) -> dict:
    79	    root = shared.root
    80	    P = paths(root)
    81	    src_rel = f"08-audit/checks/{row.id}.py"
    82	    src = root / src_rel
    83	    cx = ctxmod.Ctx(shared, row.id)
    84	    t0 = time.time()
    85	    rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
    86	                 "requirement": row.text[:600], "proof": row.proof,
    87	                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
    88	                 "check_file": src_rel}
    89	    gate = codegate.check_record(root, row.id, src_rel)
    90	    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
    91	                        "core_ok": core_ok, "core_reason": core_reason}
    92	    try:
    93	        if not src.is_file():
    94	            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
    95	        else:
    96	            res = load_check(src)(cx)
    97	            if not isinstance(res, dict) or "passed" not in res:
    98	                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
    99	    except Exception as exc:                         # a crash scores 0 and says where
   100	        tb = traceback.format_exc().splitlines()
   101	        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   102	    would_pass = bool(res.get("passed"))
   103	    gated = would_pass and not (gate.ok and core_ok)
   104	    passed = would_pass and gate.ok and core_ok
   105	    status = "pass" if passed else ("waiting" if res.get("waiting_on_person") and gate.ok and core_ok else "fail")
   106	    if gated:
   107	        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   108	    rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   109	    rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   110	                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   111	                "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   112	                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   113	    atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   114	    return rec
   115	
   116	
   117	def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
   118	    sel = [r for r in rows if not only or r.id in only]
   119	    first = [r for r in sel if r.id not in LAST]
   120	    last = [r for r in sel if r.id in LAST]
   121	    last.sort(key=lambda r: LAST.index(r.id))
   122	    return first + last
   123	
   124	
   125	def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict) -> dict:
   126	    scored = [r for r in rows if r.kind == "row"]
   127	    gates = [r for r in rows if r.kind == "gate"]
   128	    earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
   129	    gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
   130	                       "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
   131	    red = [g for g, v in gate_doc.items() if not v["green"]]
   132	    failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"]]
   133	    waiting = [r.id for r in scored if recs.get(r.id, {}).get("status") == "waiting"]
   134	    open_block = findings_sum["open_block"]
   135	    ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows)
   136	    return {"earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
   137	            "gates": gate_doc, "gates_green": len(gates) - len(red), "gates_total": len(gates), "failed_rows": failed,
   138	            "waiting_on_person": waiting, "open_block_findings": open_block}
   139	
   140	
   141	def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
   142	    t = doc["totals"]
   143	    out = [f"# Scorecard: {doc['run_id']}", "",
   144	           f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
   145	           f"**{t['earned']} of {t['possible']}** (pass mark {t['pass_mark']}). Hard gates green: {t['gates_green']} of {t['gates_total']}. "
   146	           f"Open BLOCK findings: {len(t['open_block_findings'])}. Result: **{'PASS' if t['pass'] else 'NOT PASSED'}**.", ""]
   147	    if t["waiting_on_person"]:
   148	        out.append(f"Waiting on a person (not failed by the machine): {', '.join(t['waiting_on_person'])}.")
   149	    if t["failed_rows"]:
   150	        out.append(f"Failed rows: {', '.join(t['failed_rows'])}.")
   151	    out += ["", "Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.", "",
   152	            "| ID | Pts | Got | Status | Judge | Observed | Blocker |", "|---|---|---|---|---|---|---|"]
   153	
   154	    def cell(s, n):
   155	        s = str(s or "").replace("|", "/").replace("\n", " ")
   156	        return s if len(s) <= n else s[: n - 1] + "…"
   157	
   158	    for r in rows:
   159	        x = recs.get(r.id)
   160	        if x is None:
   161	            out.append(f"| {r.id} | {r.weight or 'gate'} | 0 | not run | {r.judge} | | |")
   162	            continue
   163	        out.append(f"| {r.id} | {r.weight or 'gate'} | {x['points'] if r.kind == 'row' else ('green' if x['passed'] else 'red')} | {x['status']} | "
   164	                   f"{cell(r.judge, 28)} | {cell(x.get('observed'), 170)} | {cell(x.get('blocker'), 170)} |")
   165	    out += ["", "## Row detail", ""]
   166	    for r in rows:
   167	        x = recs.get(r.id)
   168	        if x is None:
   169	            continue
   170	        cg = x["code_gate"]
   171	        out += [f"### {r.id} ({r.weight or 'hard gate'}): {x['status']}", "",
   172	                f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
   173	                f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
   174	                f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
   175	                f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
   176	                f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
   177	                f"- Observed: {cell(x.get('observed'), 900)}"]
   178	        if x.get("blocker"):
   179	            out.append(f"- Blocker: {cell(x['blocker'], 900)}")
   180	        for c in x["commands"][:6]:
   181	            out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
   182	        out.append("")
   183	    return "\n".join(out) + "\n"
   184	
   185	
   186	def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
   187	            reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True) -> tuple[dict, int]:
   188	    root = Path(root)
   189	    os.environ["ZS_ENGINE_ROOT"] = str(root)
   190	    P = paths(root)
   191	    started = utc()
   192	    run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
   193	    rows = vrubric.load(root)
   194	    core = codegate.check_core(root)
   195	    shared = ctxmod.Shared(root, run_id)
   196	    cleared: list[str] = []
   197	    try:
   198	        if only is None:
   199	            cleared = clear_outputs(root)
   200	        P["checks"].mkdir(parents=True, exist_ok=True)
   201	        shared.cleared = cleared                                   # type: ignore[attr-defined]
   202	        shared.started = started                                   # type: ignore[attr-defined]
   203	        shared.rows = rows                                         # type: ignore[attr-defined]
   204	        shared.core = core                                         # type: ignore[attr-defined]
   205	        shared.dec = decisions.refresh(root, reader=reader, offline=offline)   # type: ignore[attr-defined]
   206	        shared.reader = reader                                     # type: ignore[attr-defined]
   207	        pre = ctxmod.Ctx(shared, "_pre")
   208	        if only is None and rebuild_db:
   209	            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
   210	            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
   211	        if index and only is None:
   212	            from . import index as idx
   213	            idx.build(root, phase=1)
   214	        for pipe, sub in (SLOW if only is None else ()):
   215	            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
   216	        recs: dict[str, dict] = {}
   217	        shared.results = recs
   218	        for row in order(rows, only):
   219	            say(f"  {row.id:<4} ...")
   220	            rec = run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=started)
   221	            recs[row.id] = rec
   222	            say(f"  {row.id:<4} {rec['status']:<7} {rec['points'] if row.kind == 'row' else ''}{'' if row.kind == 'row' else ('green' if rec['passed'] else 'red')}  {str(rec.get('observed'))[:110]}")
   223	        frows = findings.read(root)
   224	        fsum = findings.summary(frows)
   225	        totals = score(rows, recs, fsum)
   226	        finished = utc()
   227	        doc = {"schema": "score-v1", "run_id": run_id, "acceptance": ACCEPT, "root": str(root), "started_at": started,
   228	               "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
   229	               "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
   230	               "partial_run": only is not None, "totals": totals, "findings": fsum,
   231	               "decisions": {k: v["state"] for k, v in shared.dec.items()},
   232	               "rows": [{"id": r.id, "weight": r.weight, "kind": r.kind, "judge": r.judge, "status": recs[r.id]["status"],
   233	                         "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{ACCEPT}/checks/{r.id}.json",
   234	                         "record_sha256": sha256_file(P["checks"] / f"{r.id}.json")} for r in rows if r.id in recs]}
   235	        if write and only is None:
   236	            atomic_write_json(P["score"], doc)
   237	            atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
   238	            if index:
   239	                from . import index as idx
   240	                chk = idx.build(root, phase=2)
   241	                doc["index"] = chk
   242	                atomic_write_json(P["score"], doc)
   243	        return doc, (0 if totals["pass"] else 1)
   244	    finally:
   245	        shared.close()
     1	"""The offline review index: `O/review.html` and `O/manifest.json`.
     2	
     3	One page that lists every example output of acceptance-01 and the evidence behind the score, each by its relative path
     4	and SHA-256, so a reviewer can open it with no network and no server. The page uses no script and no outside file.
     5	`check` reads the page back and proves three things from the bytes: every link resolves to a file, every link's
     6	SHA-256 equals the file's, and every manifest entry is linked.
     7	
     8	Phase 1 runs before the checks and lists O only. Phase 2 runs after the score is written and adds the evidence files.
     9	`score.json` is not linked (it holds this index's result); `manifest.json` carries `o_digest`, the digest of O.
    10	"""
    11	from __future__ import annotations
    12	
    13	import html
    14	import json
    15	import os
    16	import posixpath
    17	from html.parser import HTMLParser
    18	from pathlib import Path
    19	
    20	from _lib.atomic import atomic_write_bytes, atomic_write_json
    21	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    22	
    23	ACCEPT = "acceptance-01"
    24	SKIP_NAMES = {"review.html", "manifest.json", ".DS_Store"}
    25	SKIP_DIRS = {"__pycache__"}
    26	KINDS = {".mp4": "video", ".png": "image", ".jpg": "image", ".html": "page", ".md": "text", ".txt": "text", ".json": "data",
    27	         ".jsonl": "data", ".vtt": "captions", ".eml": "email", ".jsonld": "data", ".xml": "data", ".fp": "data"}
    28	GROUP_ORDER = ["day01", "product", "stills", "week", "calendar", "intel", "aeo", "email", "learning"]
    29	
    30	
    31	def o_files(O: Path) -> list[Path]:
    32	    out = []
    33	    for dp, dn, fn in os.walk(O):
    34	        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
    35	        for f in sorted(fn):
    36	            if f in SKIP_NAMES and Path(dp) == O:
    37	                continue
    38	            if f == ".DS_Store":
    39	                continue
    40	            out.append(Path(dp) / f)
    41	    return out
    42	
    43	
    44	def a_files(root: Path) -> list[Path]:
    45	    A = root / "08-audit" / ACCEPT
    46	    out = []
    47	    for name in ("scorecard.md", "astra-scorecard.md", "decisions.jsonl"):
    48	        if (A / name).is_file():
    49	            out.append(A / name)
    50	    if (A / "checks").is_dir():
    51	        out += sorted((A / "checks").glob("*.json"))
    52	    for extra in (root / "08-audit" / "findings.jsonl",):
    53	        if extra.is_file():
    54	            out.append(extra)
    55	    return out
    56	
    57	
    58	def rel_to(O: Path, p: Path) -> str:
    59	    return posixpath.relpath(p.resolve().as_posix(), O.resolve().as_posix())
    60	
    61	
    62	def entry(O: Path, p: Path) -> dict:
    63	    return {"path": rel_to(O, p), "sha256": sha256_file(p), "bytes": p.stat().st_size,
    64	            "kind": KINDS.get(p.suffix.lower(), "file")}
    65	
    66	
    67	def o_digest(entries: list[dict]) -> str:
    68	    return sha256_json(sorted((e["path"], e["sha256"]) for e in entries))
    69	
    70	
    71	def digest_of_outputs(root: Path) -> str:
    72	    """The digest the Astra scorecard and the HG8 second pass compare: O without the index files."""
    73	    O = Path(root) / "07-outputs" / ACCEPT
    74	    return o_digest([entry(O, p) for p in o_files(O)])
    75	
    76	
    77	def group(path: str) -> str:
    78	    head = path.split("/", 1)[0]
    79	    if head.startswith(".."):
    80	        return "evidence"
    81	    return head if "/" in path else "top level"
    82	
    83	
    84	def _fmt(n: int) -> str:
    85	    for u in ("B", "KB", "MB", "GB"):
    86	        if n < 1024 or u == "GB":
    87	            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
    88	        n /= 1024
    89	    return f"{n} B"
    90	
    91	
    92	CSS = """
    93	:root{--canvas:#050505;--card:#0f0f0f;--edge:#191919;--rule:#282828;--muted:#7a7a7a;--support:#9b9b9b;--heading:#fafafa;--accent:#847dff;--ok:#9bd7b0;--bad:#ff8c8c;--wait:#f3c969}
    94	@media (prefers-color-scheme:light){:root{--canvas:#fafafa;--card:#fff;--edge:#ececec;--rule:#d8d8d8;--muted:#6b6b6b;--support:#4a4a4a;--heading:#0a0a0a;--accent:#4f46e5;--ok:#1d6b3a;--bad:#a31515;--wait:#8a6100}}
    95	*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
    96	body{margin:0;background:var(--canvas);color:var(--support);font:15px/1.55 -apple-system,"Helvetica Neue",Arial,sans-serif}
    97	main{max-width:1100px;margin:0 auto;padding:40px 16px 96px}
    98	h1{font:300 clamp(34px,6vw,56px)/1.05 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:0 0 8px;letter-spacing:-.01em}
    99	h2{font:400 22px/1.2 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:44px 0 12px}
   100	p{margin:6px 0}.lede{max-width:70ch}
   101	.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:24px 0}
   102	.tile{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:14px 16px}
   103	.tile b{display:block;font:300 34px/1 "Cormorant Garamond",Georgia,serif;color:var(--heading)}
   104	.tile span{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
   105	details{background:var(--card);border:1px solid var(--edge);border-radius:14px;margin:10px 0;padding:0 16px}
   106	summary{cursor:pointer;padding:14px 0;color:var(--heading);font-weight:500;list-style:none}
   107	summary::-webkit-details-marker{display:none}summary small{color:var(--muted);font-weight:400;margin-left:8px}
   108	table{width:100%;border-collapse:collapse;font-size:13px;margin:0 0 14px}
   109	th{text-align:left;color:var(--muted);font-weight:400;font-size:11px;text-transform:uppercase;letter-spacing:.08em;padding:6px 8px;border-bottom:1px solid var(--rule)}
   110	td{padding:7px 8px;border-bottom:1px solid var(--edge);vertical-align:top;word-break:break-word}
   111	td.n,th.n{text-align:right;white-space:nowrap}td.h{font:12px ui-monospace,Menlo,monospace;color:var(--muted)}
   112	a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
   113	.ok{color:var(--ok)}.bad{color:var(--bad)}.wait{color:var(--wait)}
   114	code{font:12px ui-monospace,Menlo,monospace;color:var(--heading)}
   115	.scroll{overflow-x:auto}
   116	"""
   117	
   118	
   119	def _row_link(e: dict) -> str:
   120	    p = e["path"]
   121	    return (f'<tr><td><a href="{html.escape(p, quote=True)}" data-sha256="{e["sha256"]}">{html.escape(p)}</a></td>'
   122	            f'<td>{e["kind"]}</td><td class="n">{_fmt(e["bytes"])}</td><td class="h" title="{e["sha256"]}">{e["sha256"][:16]}</td></tr>')
   123	
   124	
   125	def render(O: Path, files: list[dict], evidence: list[dict], digest: str, summary: dict | None, waiting: list[dict]) -> str:
   126	    groups: dict[str, list[dict]] = {}
   127	    for e in files:
   128	        groups.setdefault(group(e["path"]), []).append(e)
   129	    names = [g for g in GROUP_ORDER if g in groups] + sorted(g for g in groups if g not in GROUP_ORDER)
   130	    parts = [f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content=\"width=device-width,initial-scale=1\">"
   131	             f"<title>Acceptance 01 review</title><style>{CSS}</style></head><body><main>",
   132	             "<h1>Acceptance 01 review</h1>",
   133	             "<p class=lede>Every example output, by relative path and SHA-256. Open this page from the folder it sits in. "
   134	             "It needs no network, no script and no server. Footage is rehearsal footage, labelled internal rehearsal.</p>"]
   135	    tiles = [(str(len(files)), "output files"), (_fmt(sum(e["bytes"] for e in files)), "total size"), (digest[:12], "outputs digest")]
   136	    if summary:
   137	        t = summary["totals"]
   138	        tiles = [(f'{t["earned"]} / {t["possible"]}', "score (pass 98)"), (f'{t["gates_green"]} / {t["gates_total"]}', "hard gates green"),
   139	                 (str(len(t["waiting_on_person"])), "rows waiting on a person")] + tiles
   140	    parts.append("<div class=tiles>" + "".join(f"<div class=tile><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>" for a, b in tiles) + "</div>")
   141	    if summary:
   142	        t = summary["totals"]
   143	        res = "PASS" if t["pass"] else "NOT PASSED"
   144	        parts.append(f"<p>Run <code>{html.escape(summary['run_id'])}</code> finished {html.escape(summary['finished_at'])} UTC. Result: "
   145	                     f"<b class={'ok' if t['pass'] else 'bad'}>{res}</b>. Failed rows: {html.escape(', '.join(t['failed_rows']) or 'none')}.</p>")
   146	    if waiting:
   147	        parts.append("<h2>Waiting on a person</h2><div class=scroll><table><tr><th>Record<th>Who<th>What they supply</tr>")
   148	        for w in waiting:
   149	            parts.append(f"<tr><td><code>{html.escape(str(w.get('id', '')))}</code><td>{html.escape(', '.join(w.get('who') or []) if isinstance(w.get('who'), list) else str(w.get('who', '')))}"
   150	                         f"<td>{html.escape(str(w.get('what', ''))[:260])}</tr>")
   151	        parts.append("</table></div>")
   152	    parts.append("<h2>Example outputs</h2>")
   153	    for g in names:
   154	        es = groups[g]
   155	        size = sum(e["bytes"] for e in es)
   156	        parts.append(f"<details{' open' if g == 'day01' else ''}><summary>{html.escape(g)}<small>{len(es)} files, {_fmt(size)}</small></summary>"
   157	                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in es) + "</table></div></details>")
   158	    if evidence:
   159	        parts.append("<h2>Evidence behind the score</h2>"
   160	                     f"<details open><summary>checks, scorecard, decisions<small>{len(evidence)} files</small></summary>"
   161	                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in evidence) + "</table></div></details>")
   162	    parts.append(f"<p style=\"margin-top:40px;font-size:12px;color:var(--muted)\">Outputs digest <code>{digest}</code>. "
   163	                 "Check the page against the files: <code>bin/engine verify index-check</code>.</p></main></body></html>")
   164	    return "".join(parts)
   165	
   166	
   167	def build(root: Path, phase: int = 1, summary: dict | None = None, waiting: list[dict] | None = None) -> dict:
   168	    root = Path(root)
   169	    O = root / "07-outputs" / ACCEPT
   170	    O.mkdir(parents=True, exist_ok=True)
   171	    files = [entry(O, p) for p in o_files(O)]
   172	    digest = o_digest(files)
   173	    evidence = [entry(O, p) for p in a_files(root)] if phase >= 2 else []
   174	    if summary is None and phase >= 2:
   175	        sp = root / "08-audit" / ACCEPT / "score.json"
   176	        if sp.is_file():
   177	            try:
   178	                summary = json.loads(sp.read_text(encoding="utf-8"))
   179	            except ValueError:
   180	                summary = None
   181	    if waiting is None:
   182	        waiting = []
   183	        dp = root / "08-audit" / ACCEPT / "decisions.jsonl"
   184	        if dp.is_file():
   185	            for ln in dp.read_text(encoding="utf-8").splitlines():
   186	                try:
   187	                    r = json.loads(ln)
   188	                except ValueError:
   189	                    continue
   190	                if r.get("kind") in ("outstanding", "external"):
   191	                    waiting.append(r)
   192	    manifest = {"schema": "review-manifest-v1", "acceptance": ACCEPT, "base": f"07-outputs/{ACCEPT}", "phase": phase,
   193	                "o_digest": digest, "file_count": len(files), "files": files, "evidence": evidence,
   194	                "note": "paths are relative to the folder holding review.html; ../../ reaches the repo root evidence"}
   195	    atomic_write_json(O / "manifest.json", manifest)
   196	    atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
   197	    return check(root)
   198	
   199	
   200	class _Links(HTMLParser):
   201	    def __init__(self):
   202	        super().__init__()
   203	        self.links: list[tuple[str, str | None]] = []
   204	        self.external: list[str] = []
   205	        self.scripts = 0
   206	
   207	    def handle_starttag(self, tag, attrs):
   208	        d = dict(attrs)
   209	        if tag == "script":
   210	            self.scripts += 1
   211	        for k in ("href", "src"):
   212	            v = d.get(k)
   213	            if not v:
   214	                continue
   215	            if v.startswith(("http://", "https://", "//")):
   216	                self.external.append(v)
   217	            elif not v.startswith("#"):
   218	                self.links.append((v, d.get("data-sha256")))
   219	
   220	
   221	def check(root: Path) -> dict:
   222	    """Read the page and the manifest back from disk and prove every link."""
   223	    root = Path(root)
   224	    O = root / "07-outputs" / ACCEPT
   225	    page, man = O / "review.html", O / "manifest.json"
   226	    res = {"page": rel_to(root, page) if page.exists() else None, "ok": False, "links": 0, "resolved": 0, "hash_ok": 0,
   227	           "bad": [], "unlinked": [], "external": [], "scripts": 0}
   228	    if not page.is_file() or not man.is_file():
   229	        res["bad"].append("review.html or manifest.json is missing")
   230	        return res
   231	    try:
   232	        manifest = json.loads(man.read_text(encoding="utf-8"))
   233	    except ValueError:
   234	        res["bad"].append("manifest.json is not JSON")
   235	        return res
   236	    p = _Links()
   237	    p.feed(page.read_text(encoding="utf-8"))
   238	    res["external"], res["scripts"], res["links"] = p.external, p.scripts, len(p.links)
   239	    by_path = {e["path"]: e for e in manifest.get("files", []) + manifest.get("evidence", [])}
   240	    linked = set()
   241	    for href, want in p.links:
   242	        target = (O / href).resolve()
   243	        if not target.is_file():
   244	            res["bad"].append(f"{href}: no such file")
   245	            continue
   246	        res["resolved"] += 1
   247	        got = sha256_file(target)
   248	        if want != got:
   249	            res["bad"].append(f"{href}: link says {str(want)[:12]}, file is {got[:12]}")
   250	            continue
   251	        if by_path.get(href, {}).get("sha256") != got:
   252	            res["bad"].append(f"{href}: manifest disagrees with the file")
   253	            continue
   254	        res["hash_ok"] += 1
   255	        linked.add(href)
   256	    res["unlinked"] = sorted(set(by_path) - linked)[:20]
   257	    seen_now = {rel_to(O, q) for q in o_files(O)}
   258	    extra = sorted(seen_now - set(by_path))[:20]
   259	    if extra:
   260	        res["bad"].append(f"{len(extra)} output files are not in the manifest, first: {extra[0]}")
   261	    if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
   262	        res["bad"].append("o_digest in the manifest is stale")
   263	    res["ok"] = not res["bad"] and not res["unlinked"] and not res["external"] and not res["scripts"] and res["links"] > 0
   264	    return res
     1	"""The rubric as data: IDs, weights and judge methods parsed from 01-plan/RUBRIC.md.
     2	
     3	RUBRIC.md is the single source. The runner refuses to score if the parse does not give 100 points of
     4	scored rows and the nine hard gates HG1 to HG9, so a edit that drops a row cannot raise a score.
     5	"""
     6	from __future__ import annotations
     7	
     8	import re
     9	from dataclasses import dataclass
    10	from pathlib import Path
    11	
    12	PASS_MARK = 98
    13	GATE_IDS = tuple(f"HG{n}" for n in range(1, 10))
    14	_ROW = re.compile(r"^\|\s*((?:[A-K]\d)|(?:HG\d))\s*\|(.*)\|\s*$")
    15	
    16	
    17	@dataclass(frozen=True)
    18	class Row:
    19	    id: str
    20	    weight: int            # 0 for a hard gate
    21	    kind: str              # "row" | "gate"
    22	    section: str           # "A".."K" or "HG"
    23	    judge: str             # the Judge column text, e.g. "CMD plus PANEL plus HUMAN"
    24	    proof: str
    25	    text: str
    26	
    27	    @property
    28	    def methods(self) -> tuple[str, ...]:
    29	        return tuple(m for m in ("CMD", "FILE", "PANEL", "HUMAN", "ASTRA", "Jev") if m.lower() in self.judge.lower())
    30	
    31	
    32	class RubricError(ValueError):
    33	    pass
    34	
    35	
    36	def load(root: Path) -> list[Row]:
    37	    p = Path(root) / "01-plan" / "RUBRIC.md"
    38	    try:
    39	        lines = p.read_text(encoding="utf-8").splitlines()
    40	    except OSError as exc:
    41	        raise RubricError(f"cannot read {p}: {exc}") from exc
    42	    rows: list[Row] = []
    43	    seen: set[str] = set()
    44	    for ln in lines:
    45	        m = _ROW.match(ln)
    46	        if not m:
    47	            continue
    48	        rid, rest = m.group(1), [c.strip() for c in m.group(2).split("|")]
    49	        if rid in seen:
    50	            raise RubricError(f"duplicate rubric id {rid}")
    51	        seen.add(rid)
    52	        if rid.startswith("HG"):
    53	            if len(rest) < 4:
    54	                raise RubricError(f"gate row {rid} has too few columns")
    55	            rows.append(Row(rid, 0, "gate", "HG", rest[-1], rest[-2], rest[1]))
    56	        else:
    57	            if len(rest) < 4 or not rest[0].isdigit():
    58	                raise RubricError(f"row {rid} has no point value")
    59	            rows.append(Row(rid, int(rest[0]), "row", rid[0], rest[-1], rest[-2], rest[1]))
    60	    scored = [r for r in rows if r.kind == "row"]
    61	    total = sum(r.weight for r in scored)
    62	    if total != 100:
    63	        raise RubricError(f"rubric rows add up to {total}, not 100")
    64	    missing = [g for g in GATE_IDS if g not in seen]
    65	    if missing:
    66	        raise RubricError(f"hard gates missing from the rubric: {missing}")
    67	    return scored + [r for r in rows if r.kind == "gate"]
    68	
    69	
    70	def by_id(rows: list[Row]) -> dict[str, Row]:
    71	    return {r.id: r for r in rows}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 08-audit/checks/I4.py; nl -ba 08-audit/checks/HG9.py; nl -ba 08-audit/checks/HG4.py; nl -ba 08-audit/checks/HG8.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""I4 (ASTRA): an independent scorer read the evidence and scored the rubric. This check reads Astra's scorecard data block and
     2	its transcripts, tests that the scorecard is not stale (the outputs digest and the rubric SHA-256 equal what is on disk now),
     3	that each of its eight sections was a complete read-only gpt-6-astra session that never touched a verifier output, then
     4	compares Astra's total with the code's total over the other 98 points, row by row. It runs after every other check and writes
     5	the comparison with a reason for every difference to checks/I4-comparison.md."""
     6	import json
     7	
     8	from verify import astra, index as idx, runner
     9	from _lib.hashing import sha256_file
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    root = ctx.root
    15	    data = astra.read(root)
    16	    parts.append(("08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block", bool(data) and data.get("schema") == "astra-v1" and data.get("model") == "gpt-6-astra", f"model {(data or {}).get('model')}"))
    17	    if not data:
    18	        return ctx.all_of(parts)
    19	    now_o = idx.digest_of_outputs(root)
    20	    now_r = sha256_file(root / "01-plan" / "RUBRIC.md")
    21	    parts.append(("the scorecard is not stale: its outputs digest and its rubric SHA-256 equal the files on disk now (a scorecard made for other bytes fails)", data.get("o_digest") == now_o and data.get("rubric_sha256") == now_r,
    22	                  f"outputs digest {'equal' if data.get('o_digest') == now_o else 'DIFFERENT'}; rubric {'equal' if data.get('rubric_sha256') == now_r else 'DIFFERENT'}"))
    23	    tx = data.get("transcripts", {})
    24	    bad = [k for k, t in tx.items() if not (t.get("model_ok") and t.get("read_only") and not t.get("touched_verifier_output") and t.get("exit") == 0)]
    25	    hashed = [k for k, t in tx.items() if not (root / t.get("path", "x")).is_file() or sha256_file(root / t["path"]) != t.get("sha256")]
    26	    parts.append(("all 8 Astra sections are complete sessions: model gpt-6-astra, read-only sandbox, exit 0, no command touched score.json, scorecard.md or the checks folder, and each transcript hashes as recorded",
    27	                  len(tx) == len(astra.SECTIONS) and not bad and not hashed and not data.get("missing") and not data.get("problems"), f"{len(tx)} sections; bad {bad}; changed {hashed}; missing rows {data.get('missing')}; problems {data.get('problems')}"))
    28	    rows = [r for r in getattr(ctx.shared, "rows", [])]
    29	    cmp = astra.compare(ctx.shared.results, data, rows)
    30	    gap = abs(cmp["code"] - cmp["astra"])
    31	    parts.append(("Astra's total is within 2 points of the code total over the same 98 points", cmp["rows"] >= 45 and gap <= 2, f"code {cmp['code']}, Astra {cmp['astra']}, gap {gap}, {cmp['rows']} rows"))
    32	    parts.append(("every row where the two disagree carries a reason from the code record and Astra's own reason (written to checks/I4-comparison.md)", not cmp["unexplained"], f"{len(cmp['differences'])} differences; unexplained {cmp['unexplained']}"))
    33	    parts.append(("no criterion Astra marks failed is marked passed by code", not cmp["violations"], f"{cmp['violations'][:4]}"))
    34	    # the Astra total in the scorecard equals the sum of its own row statuses
    35	    sum_rows = sum(r.weight for r in rows if r.kind == "row" and r.id != astra.SELF and (data.get("rows", {}).get(r.id) or {}).get("status") == "pass")
    36	    parts.append(("Astra's stated total equals the sum of the weights of the rows it marked pass (this check's own sum)", sum_rows == data.get("earned_excluding_I4"), f"sum {sum_rows}; stated {data.get('earned_excluding_I4')}"))
    37	    # planted: the comparison catches a code pass over an Astra fail and a gap over 2
    38	    fake_rows = [type("R", (), {"id": "Z1", "weight": 5, "kind": "row"})(), type("R", (), {"id": "Z2", "weight": 5, "kind": "row"})()]
    39	    pl = astra.compare({"Z1": {"passed": True, "points": 5}, "Z2": {"passed": False, "points": 0, "blocker": "x"}}, {"rows": {"Z1": {"status": "fail", "reason": "r"}, "Z2": {"status": "pass", "reason": "r"}}}, fake_rows)
    40	    parts.append(("planted: a code pass over an Astra fail is flagged as a violation, and the gap of 0 versus 5 shows as a difference", pl["violations"] == ["Z1: code passed, Astra said fail"] and len(pl["differences"]) == 2, str(pl["violations"])))
    41	    # write the comparison
    42	    lines = ["# Code score against Astra", "", f"Code {cmp['code']}, Astra {cmp['astra']} (over the 98 points that exclude I4). Gap {gap}.", "",
    43	             "| ID | Code pts | Astra pts | Why the code row is not the same | Astra's reason |", "|---|---|---|---|---|"]
    44	    for d in cmp["differences"]:
    45	        lines.append(f"| {d['id']} | {d['code_points']} | {d['astra_points']} | {d['why_code'].replace('|', '/')} | {d['why_astra'].replace('|', '/')} |")
    46	    if not cmp["differences"]:
    47	        lines.append("| none | | | | |")
    48	    (ctx.A / "checks").mkdir(parents=True, exist_ok=True)
    49	    (ctx.A / "checks" / "I4-comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    50	    return ctx.all_of(parts)
     1	"""HG9 (CMD plus HUMAN): independent review done. Recompiles 08-audit/findings.jsonl from the review files and compares it with the file on
     2	disk, checks every package's Sol review is a complete read-only gpt-6.1-sol session with the transcript bytes on record, finds no open BLOCK,
     3	checks that each tracked BLOCK names a rubric row that exists, re-verifies the CODE gate for every check file and the verifier core, and
     4	waits for Devin's record that he has read the findings. This check runs after every other check of the run."""
     5	import json
     6	import re
     7	
     8	from verify import codegate, findings
     9	from _lib.hashing import sha256_file
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    sh = ctx.shared
    15	    root = ctx.root
    16	    disk = findings.read(root)
    17	    fresh = findings.compile_findings(root)
    18	    key = lambda rows: sorted(json.dumps({k: v for k, v in r.items()}, sort_keys=True) for r in rows)
    19	    parts.append(("08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale)", bool(disk) and key(disk) == key(fresh),
    20	                  f"{len(disk)} rows on disk, {len(fresh)} compiled"))
    21	    s = findings.summary(fresh)
    22	    reviews = [r for r in fresh if r.get("kind") == "review"]
    23	    bad = []
    24	    for r in reviews:
    25	        p = root / r["transcript"]
    26	        if not r.get("complete") or not p.is_file() or sha256_file(p) != r.get("transcript_sha256"):
    27	            bad.append(r["package"])
    28	    parts.append(("P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, and the transcript hashes as recorded",
    29	                  len(reviews) == 12 and not bad, f"{len(reviews)} reviews; incomplete {bad}"))
    30	    parts.append(("no BLOCK finding is open or partial in findings.jsonl (read here)", not s["open_block"], f"open BLOCKs {s['open_block']}; fixed {s['by_severity']['BLOCK']['fixed']}, false {s['by_severity']['BLOCK']['false']}, tracked {len(s['tracked_block'])}"))
    31	    rub = ctx.text("01-plan/RUBRIC.md")
    32	    ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", rub, re.M))
    33	    cur = findings.current(fresh)
    34	    bad_t = [i for i in s["tracked_block"] if not cur[i].get("tracked_by") or not set(cur[i]["tracked_by"]) <= ids]
    35	    parts.append(("every tracked BLOCK names rubric rows that exist in RUBRIC.md (it stays visible; the named row scores 0 until it is done)", not bad_t, f"tracked {s['tracked_block']}; bad {bad_t}"))
    36	    # the CODE gate, re-verified here for every check file
    37	    res = sh.results
    38	    miss, rows = [], [r for r in getattr(sh, "rows", [])]
    39	    for r in rows:
    40	        if r.id in ("HG9", "I4"):
    41	            continue
    42	        v = codegate.check_record(root, r.id, f"08-audit/checks/{r.id}.py")
    43	        if not v.ok:
    44	            miss.append(f"{r.id}: {v.reason[:50]}")
    45	    core = codegate.check_core(root)
    46	    parts.append(("every check file has a valid Sol review record (bytes, transcript, token in the model's own output) and so has the verifier core", len(rows) >= 40 and not miss and core.ok,
    47	                  f"{len(rows)} rows; without a valid record {len(miss)} {miss[:2]}; core: {core.reason[:60]}"))
    48	    # planted: an open BLOCK must be seen as open
    49	    plant = [{"id": "X-B1", "severity": "BLOCK", "status": "open", "package": "X"}, {"id": "X-B2", "severity": "BLOCK", "status": "fixed", "package": "X"}]
    50	    ps = findings.summary(plant)
    51	    parts.append(("planted: one open and one fixed BLOCK are told apart by this check's summary", ps["open_block"] == ["X-B1"], str(ps["open_block"])))
    52	    return checklib_human(ctx, parts)
    53	
    54	
    55	def checklib_human(ctx, parts):
    56	    from verify import checklib
    57	    return checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")
     1	"""HG4: zero calls to api.anthropic.com or api.openai.com; every model call on an allowed host; no billed key in a child environment."""
     2	import json
     3	import re
     4	
     5	from verify import checklib
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    au = ctx.engine("models", "audit", cache=False)
    11	    aj = checklib.cmd_json(au)
    12	    hosts = aj.get("hosts", {})
    13	    deny = aj.get("deny_list", ["api.anthropic.com", "api.openai.com"])
    14	    parts.append(("engine models audit exits 0 with no violation", au.rc == 0 and aj.get("ok") is True and not aj.get("violations"), f"{aj.get('model_calls')} model calls"))
    15	    parts.append(("no host counted is on the deny list", not [h for h in hosts if any(d in h for d in deny)], f"hosts {sorted(hosts)}"))
    16	    allow = set(aj.get("allow_list", []))
    17	    parts.append(("every host counted is on the allow list", set(hosts) <= allow, f"outside: {sorted(set(hosts) - allow)}"))
    18	    # our own pass over data/runs.jsonl, both live and rehearsal
    19	    n, bad = 0, []
    20	    for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
    21	        for r in ctx.jsonl(rel):
    22	            blob = json.dumps(r)
    23	            n += 1
    24	            if re.search(r"api\.(anthropic|openai)\.com", blob):
    25	                bad.append(r.get("id"))
    26	    parts.append(("an independent read of runs.jsonl finds no api.anthropic.com or api.openai.com", not bad and n > 0, f"{n} run rows read; hits {bad[:3]}"))
    27	    # no billed key in any child environment
    28	    from _lib import envsafe
    29	    sample = {"ANTHROPIC_API_KEY": "x", "OPENAI_API_KEY": "x", "ANTHROPIC_AUTH_TOKEN": "x", "PATH": "/usr/bin"}
    30	    import os
    31	    old = {k: os.environ.get(k) for k in sample}
    32	    try:
    33	        os.environ.update(sample)
    34	        child = envsafe.tool_env()
    35	    finally:
    36	        for k, v in old.items():
    37	            if v is None:
    38	                os.environ.pop(k, None)
    39	            else:
    40	                os.environ[k] = v
    41	    leaked = [k for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN") if k in child]
    42	    parts.append(("tool_env() drops ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN even when the parent has them", not leaked, f"leaked {leaked}"))
    43	    p = ctx.sh(["/usr/bin/env", "-i", "HOME=" + str(ctx.root), "/bin/sh", "-c", "[ -z \"$ANTHROPIC_API_KEY\" ] && echo absent"], cache=False)
    44	    parts.append(("ANTHROPIC_API_KEY is absent from the verifier's own child environment", "absent" in p.out, ""))
    45	    code = [ctx.rel(f) for base in ("03-pipelines", "bin") for f in ctx.files(base, "**/*.py")
    46	            if "/tests/" not in str(f) and re.search(r"https?://api\.(anthropic|openai)\.com", f.read_text(errors="ignore")) and f.name not in ("forbidden.json",)]
    47	    parts.append(("no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests", len(code) <= 3, "; ".join(code[:5]) or "none"))
    48	    return ctx.all_of(parts)
     1	"""HG8: reproducible from empty. This check runs after every other check of the same run. It reads the run's own state and re-measures:
     2	  1. the run began by deleting every verifier output, so every other row has a fresh record of this run (no stale record, no earlier score file);
     3	  2. the SQLite index: the run's own rebuild reported equal counts; this check also copies every JSONL file to a temp folder, builds a brand new
     4	     database there (the delete-and-rebuild), and compares its counts with the JSONL line counts and with data/engine.sqlite;
     5	  3. a deterministic second pass: it runs the cheap checks again and compares the result with the first pass;
     6	  4. the outputs digest has not moved since the run's first index was built."""
     7	import json
     8	import shutil
     9	import sqlite3
    10	
    11	from verify import checklib
    12	
    13	O = "07-outputs/acceptance-01"
    14	MAX_REPEAT = 8
    15	
    16	
    17	def jsonl_counts(base):
    18	    from _lib import schema
    19	    out = {}
    20	    for flag, d in ((False, base), (True, base / "_rehearsal")):
    21	        if not d.is_dir():
    22	            continue
    23	        for p in sorted(d.glob("*.jsonl")):
    24	            if p.stem not in schema.TABLES:
    25	                continue
    26	            n = 0
    27	            for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
    28	                if ln.strip():
    29	                    n += 1
    30	            out[(p.stem, flag)] = n
    31	    return out
    32	
    33	
    34	def db_counts(path):
    35	    out = {}
    36	    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    37	    try:
    38	        tabs = [r[0] for r in con.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%'")]
    39	        for t in tabs:
    40	            for flag in (0, 1):
    41	                out[(t, bool(flag))] = con.execute(f'select count(*) from "{t}" where rehearsal=?', (flag,)).fetchone()[0]
    42	    finally:
    43	        con.close()
    44	    return out
    45	
    46	
    47	def run(ctx):
    48	    from _lib import db as dbmod
    49	    from _lib.data import Store
    50	    from verify import index as idx, runner
    51	    parts = []
    52	    sh = ctx.shared
    53	    started = getattr(sh, "started", "")
    54	    rows = getattr(sh, "rows", [])
    55	    res = sh.results
    56	    others = [r.id for r in rows if r.id not in ("HG8", "HG9", "I4")]
    57	    have = [i for i in others if i in res]
    58	    stale = [i for i in have if res[i].get("run_id") != sh.run_id or res[i].get("checked_at", "") < started]
    59	    folder = [p.stem for p in ctx.A.joinpath("checks").glob("*.json")]
    60	    old = [i for i in folder if i not in res and i not in ("HG8", "HG9", "I4")]
    61	    cleared = getattr(sh, "cleared", None)
    62	    full = bool(cleared is not None and len(have) == len(others) and others)
    63	    parts.append(("this is a full run that began by deleting the verifier outputs; every other rubric row and gate has a record made in this run, none carried over",
    64	                  full and not stale and not old, f"{len(have)} of {len(others)} rows recorded in run {sh.run_id}; stale {stale[:3]}; leftover files {old[:3]}; outputs cleared at the start {len(cleared or [])}"))
    65	    parts.append(("score.json and scorecard.md did not exist when this check ran (they are written only after every check has finished)", not (ctx.A / "score.json").exists() and not (ctx.A / "scorecard.md").exists(), "absent"))
    66	    rb = getattr(sh, "db_rebuild", None) or {}
    67	    parts.append(("the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0", rb.get("rc") == 0, f"rc {rb.get('rc')}"))
    68	    # independent delete-and-rebuild into a temp root
    69	    tmp = checklib.tempdir("hg8-")
    70	    diff, rep = [], {}
    71	    try:
    72	        data = ctx.root / "data"
    73	        dst = tmp / "data"
    74	        shutil.copytree(data, dst, ignore=shutil.ignore_patterns("*.sqlite*", ".writer.lock", "_quarantine", ".*tmp"))
    75	        want = jsonl_counts(dst)
    76	        rep = dbmod.rebuild(Store(tmp))
    77	        got = db_counts(tmp / "data" / "engine.sqlite")
    78	        diff = [f"{k}: jsonl {want.get(k)} db {got.get(k)}" for k in sorted(set(want) | set(got)) if want.get(k, 0) != got.get(k, 0)]
    79	        real = db_counts(ctx.root / "data" / "engine.sqlite")
    80	        # data/runs.jsonl can only grow while this run goes on (scheduled jobs append to it): the real index may trail it, never lead it
    81	        drift = [f"{k}: fresh {got.get(k, 0)} index {real.get(k, 0)}" for k in sorted(set(got) | set(real))
    82	                 if (k[0] == "runs" and real.get(k, 0) > got.get(k, 0)) or (k[0] != "runs" and real.get(k, 0) != got.get(k, 0))]
    83	    finally:
    84	        checklib.rmtree(tmp)
    85	    parts.append(("a database built from scratch in a temp folder from copies of every JSONL file has the same row counts as those files (live and rehearsal, every table)", not diff and rep.get("skipped_lines") == 0 and len(want) >= 20,
    86	                  f"{len(want)} table files; {rep.get('rows_live')} live and {rep.get('rows_rehearsal')} rehearsal rows; differences {diff[:3]}"))
    87	    parts.append(("data/engine.sqlite holds the same counts as that fresh rebuild in every table (runs may trail the files, never lead them)", not drift, f"differences {drift[:3]}"))
    88	    v = ctx.engine("db", "verify", timeout=300)
    89	    parts.append(("`engine db verify` (run here) reports counts_equal true with no differences", v.ok and '"counts_equal": true' in v.out, f"exit {v.rc}"))
    90	    # second pass: the cheap checks again
    91	    cheap = [i for i in have if (res[i].get("seconds") or 0) <= 4 and i not in runner.LAST][:MAX_REPEAT]
    92	    mism = []
    93	    for i in cheap:
    94	        row = next(r for r in rows if r.id == i)
    95	        cx = type(ctx)(sh, i)
    96	        try:
    97	            again = runner.load_check(ctx.root / "08-audit" / "checks" / f"{i}.py")(cx)
    98	        except Exception as exc:       # a crash on the second pass is a difference
    99	            mism.append(f"{i}: raised {type(exc).__name__}")
   100	            continue
   101	        first = res[i]
   102	        if bool(again.get("passed")) != bool(first.get("would_pass_without_code_gate")) or again.get("observed") != first.get("observed") \
   103	                or bool(again.get("waiting_on_person")) != bool(first.get("waiting_on_person")):
   104	            mism.append(f"{i}: first {first.get('observed')!s:.60} / again {again.get('observed')!s:.60}")
   105	    parts.append(("a second pass of the cheap checks (4 seconds or less each, up to 8) gives the same verdict and the same observed text as the first pass", len(cheap) >= 3 and not mism, f"{len(cheap)} re-run ({', '.join(cheap)}); differences {mism[:2]}"))
   106	    # output digest
   107	    man = ctx.json(f"{O}/manifest.json", {}) or {}
   108	    now = idx.digest_of_outputs(ctx.root)
   109	    parts.append(("the outputs digest in the manifest built at the start of this run equals the digest of the files now (the run changed no example output)", bool(man) and man.get("o_digest") == now, f"{man.get('file_count')} files; digest {now[:16]}; manifest {str(man.get('o_digest'))[:16]}"))
   110	    # the digest function sees one changed byte
   111	    e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
   112	    e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]
   113	    parts.append(("planted: the digest changes when one byte of one file changes and not when the list order changes", idx.o_digest(e) != idx.o_digest(e2) and idx.o_digest(e) == idx.o_digest(list(reversed(e))), ""))
   114	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"parts\\(|cmd_json|probe\\(|loudness\\(|detect\\(|pytest_part|manifest_part|eng_part|tests_part|panel_part|human\\(|jev_noul|qc_ok|count_words|ctx\\.sha|ctx\\.json|ctx\\.text|ctx\\.engine|ctx\\.sh\" 08-audit/checks/*.py" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/B5.py:10:    live = ctx.engine("audit", "verify", cache=False)
08-audit/checks/B5.py:11:    lj = checklib.cmd_json(live)
08-audit/checks/B5.py:13:    rows = ctx.jsonl("data/audit.jsonl")
08-audit/checks/B5.py:21:        c0 = ctx.sh([eng, "--root", str(tmp), "audit", "verify"], cache=False)
08-audit/checks/B5.py:29:            c1 = ctx.sh([eng, "--root", str(tmp), "audit", "verify"], cache=False)
08-audit/checks/B5.py:30:            j1 = checklib.cmd_json(c1)
08-audit/checks/B5.py:39:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b5 (chain, every decision logged, spend cap)", "08-audit/gate-tests/b5", min_tests=10))
08-audit/checks/B5.py:40:    sp = ctx.engine("gate", "spend", "--help", cache=True)
08-audit/checks/B4.py:6:    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent)",
08-audit/checks/B4.py:8:    src = ctx.text("08-audit/gate-tests/b4/test_b4_lifecycle.py").lower() + ctx.text("08-audit/gate-tests/b4/test_b4_concurrency.py").lower()
08-audit/checks/B4.py:11:    pol = (ctx.json("05-brand/people.json", {}).get("policy") or ctx.json("05-brand/people.json", {}))
08-audit/checks/B4.py:13:    code = ctx.text("03-pipelines/gate/identity.py")
08-audit/checks/B3.py:6:    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result)",
08-audit/checks/B3.py:8:    people = ctx.json("05-brand/people.json", {})
08-audit/checks/B3.py:11:    c = ctx.json("08-audit/gate-tests/carrier.json", {})
08-audit/checks/B3.py:17:    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
08-audit/checks/B3.py:21:    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")
08-audit/checks/C1.py:39:    obs = ctx.jsonl(f"{I}/observations.jsonl")
08-audit/checks/C1.py:45:    store = [r for r in ctx.jsonl("data/hooks.jsonl")]
08-audit/checks/C1.py:61:    scan = ctx.jsonl(f"{I}/scan.jsonl")
08-audit/checks/C1.py:65:    wl = ctx.json(f"{I}/inputs/watchlist.json", {}) or {}
08-audit/checks/C1.py:70:    now = max(now, ts(ctx.json(f"{I}/manifest.json", {}).get("created_at", "2026-11-19T00:00:00Z")))
08-audit/checks/C1.py:108:    parts.append(checklib.eng_part(ctx, "engine intel verify-planted exits 0: planted outlier found, fakes rejected", "intel", "verify-planted", expect=r"planted outlier found: True; fakes rejected: 5/5"))
08-audit/checks/C1.py:109:    st = ctx.engine("intel", "stats")
08-audit/checks/C1.py:111:    parts.append(checklib.manifest_part(ctx, I, "intel manifest.json: every listed input and output re-hashes", min_outputs=3))
08-audit/checks/C1.py:112:    parts.append(checklib.tests_part(ctx, "engine test --only intel (rules, runner, planted, approval, judge)", "intel", min_tests=30))
08-audit/checks/C1.py:115:    ap = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
08-audit/checks/C1.py:117:    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")
08-audit/checks/D8.py:20:        man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
08-audit/checks/D8.py:21:        drift = [o["path"] for o in man.get("outputs", []) if ctx.sha(daylib.rel(v, o["path"])) != o.get("sha256")]
08-audit/checks/D8.py:24:        pc = ctx.text(daylib.rel(v, "post-checklist.md"))
08-audit/checks/D8.py:29:        t = ctx.text(daylib.rel(v, "review.html"))
08-audit/checks/D8.py:41:        edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
08-audit/checks/D8.py:48:                      data.get("final_sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4")), str(data.get("final_sha256"))[:16]))
08-audit/checks/D8.py:50:    m1, m2, m3 = (ctx.sha(daylib.rel(v, "manifest.json")) for v in ("v1", "v2", "v3"))
08-audit/checks/D8.py:51:    c2 = ctx.json(f"{daylib.DAY}/change-request-v2.json", {}) or {}
08-audit/checks/D8.py:52:    c3 = ctx.json(f"{daylib.DAY}/change-request-v3.json", {}) or {}
08-audit/checks/D8.py:59:    f1, f2 = ctx.sha(daylib.rel("v1", "final-9x16.mp4")), ctx.sha(daylib.rel("v2", "final-9x16.mp4"))
08-audit/checks/D8.py:61:    ad = ctx.json(f"{daylib.DAY}/approval-demo.json", {}) or {}
08-audit/checks/D8.py:66:    rt = ctx.json(f"{daylib.DAY}/recovery-test.json", {}) or {}
08-audit/checks/D8.py:72:    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/cut/tests (revise, replay, pack, review page)", "03-pipelines/cut/tests", min_tests=20))
08-audit/checks/D8.py:73:    return checklib.human(ctx, parts, record_ids=("D8-timed-review",), who="a reviewer who did not build the pack, plus a second person with a stopwatch")
08-audit/checks/D6.py:14:    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(png), "-vf", "scale=iw*3:-1,format=gray", str(vf_png)], timeout=60, cache=False)
08-audit/checks/D6.py:15:    c = ctx.sh([TESS, str(vf_png), "-", "--psm", str(psm)], timeout=60, cache=False)
08-audit/checks/D6.py:25:        same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
08-audit/checks/D6.py:27:        r = ctx.json(daylib.rel(v, "redactions.json"), {}) or {}
08-audit/checks/D6.py:34:        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-vf", "fps=1", str(tmp / "f%03d.png")], timeout=180, cache=False)
08-audit/checks/D6.py:48:    s = ctx.json("07-outputs/acceptance-01/day01/seeded-tests.json", {}) or {}
08-audit/checks/D6.py:51:    ho = ctx.json("07-outputs/acceptance-01/day01/human-open.json", {}) or {}
08-audit/checks/D6.py:55:    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")
08-audit/checks/D7.py:58:            c = ctx.sh([str(ctx.path(MB)), "check", "--only", n, "--stage", str(stage)], timeout=240)
08-audit/checks/D7.py:68:        t = re.sub(r"/\*.*?\*/", "", ctx.text(f"{M}/{n}/block.html"), flags=re.S)
08-audit/checks/D7.py:79:        c = ctx.sh([str(ctx.path(MB)), sub], timeout=120)
08-audit/checks/D7.py:83:    brand = ctx.json("05-brand/brand.json", {}) or {}
08-audit/checks/D7.py:85:    no_tok = [n for n in names if accent and accent.lower() not in ctx.text(f"{M}/{n}/block.html").lower()]
08-audit/checks/D7.py:93:        c = ctx.sh([str(ctx.path(MB)), "sync", "--root", str(tmp), "--brand", str(ctx.path("05-brand/brand.json"))], timeout=120, cache=False)
08-audit/checks/D7.py:102:        c = ctx.sh([str(ctx.path(MB)), "rebrand-test", "--only", n], timeout=300)
08-audit/checks/D7.py:109:    tpl = ctx.json("06-templates/video/daily-v1/plan.example.json", {}) or {}
08-audit/checks/D7.py:117:                rec = ctx.json(daylib.rel(v, f), {})
08-audit/checks/D7.py:120:            edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
08-audit/checks/C2.py:75:    events = {e.get("id"): e for e in ctx.jsonl("data/events.jsonl")}
08-audit/checks/C2.py:76:    sj = ctx.json(f"{W}/scripts.json", {}) or {}
08-audit/checks/C2.py:79:        meta, secs = parse(ctx.text(f))
08-audit/checks/C2.py:91:        c = ctx.json(f"{W}/day-{i:02d}/critique.json", {}) or {}
08-audit/checks/C2.py:97:        if d.get("sha256") != ctx.sha(f):
08-audit/checks/C2.py:112:    parts.append(checklib.eng_part(ctx, "engine script lint exits 0 on the week (8 scripts, 4+ pillars)", "script", "lint", expect=r"8 scripts, \d+ pillars .*PASS"))
08-audit/checks/C2.py:113:    parts.append(checklib.eng_part(ctx, "engine script verify-planted exits 0", "script", "verify-planted"))
08-audit/checks/C2.py:114:    parts.append(checklib.manifest_part(ctx, W, "week manifest.json: every listed output re-hashes", min_outputs=8))
08-audit/checks/C2.py:115:    parts.append(checklib.tests_part(ctx, "engine test --only script", "script", min_tests=15))
08-audit/checks/C2.py:116:    parts.append(checklib.panel_part(ctx, "script", "blind text panel (script): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
08-audit/checks/B2.py:56:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b2 (mutations, v1 on v2, duplicate use)", "08-audit/gate-tests/b2", min_tests=15))
08-audit/checks/HG1.py:14:    top = ctx.engine("--help")
08-audit/checks/HG1.py:17:    gh = ctx.engine("gate", "--help")
08-audit/checks/HG1.py:19:    scan = ctx.engine("gate", "scan")
08-audit/checks/HG1.py:20:    sj = checklib.cmd_json(scan)
08-audit/checks/A4.py:10:    spec = ctx.text("01-plan/SPEC.md")
08-audit/checks/A4.py:21:    idxd = ctx.json("assets/INDEX.json", {})
08-audit/checks/A4.py:26:    av = ctx.engine("assets", "verify")
08-audit/checks/A4.py:33:    readme = ctx.text("README.md")
08-audit/checks/A4.py:35:    gi = ctx.text(".gitignore")
08-audit/checks/A4.py:40:        r = ctx.sh(["git", "check-ignore", "-q", path], cache=True)
08-audit/checks/A4.py:42:    stack = ctx.text("02-stack/STACK.md")
08-audit/checks/A4.py:43:    routing = ctx.text("04-agents/ROUTING.md")
08-audit/checks/A4.py:44:    rj = ctx.json("04-agents/routing.json", {})
08-audit/checks/A4.py:45:    tools = sorted(ctx.json("02-stack/versions.lock.json", {}).get("tools", {}))
08-audit/checks/HG2.py:7:        checklib.pytest_part(ctx, "pytest gate-tests/b2 (media, caption, account, recipient, window mutations void the approval)", "08-audit/gate-tests/b2", min_tests=15),
08-audit/checks/HG2.py:8:        checklib.pytest_part(ctx, "pytest gate-tests/b3 (a bot-authored approval is refused)", "08-audit/gate-tests/b3", min_tests=10),
08-audit/checks/HG2.py:9:        checklib.pytest_part(ctx, "pytest gate-tests/b4 (consumed and concurrent use)", "08-audit/gate-tests/b4", min_tests=10),
08-audit/checks/HG2.py:11:    t2 = ctx.text("08-audit/gate-tests/b2/test_b2_digest_binding.py").lower()
08-audit/checks/HG2.py:12:    t3 = ctx.text("08-audit/gate-tests/b3/test_b3_identity.py").lower()
08-audit/checks/HG2.py:15:    sinks = ctx.engine("gate", "status", "--help")
08-audit/checks/H2.py:18:    t = ctx.text(f"{L}/dashboard.html")
08-audit/checks/H2.py:57:    assets = len(ctx.jsonl("data/assets.jsonl"))
08-audit/checks/H2.py:59:    mets = [m for m in ctx.jsonl("data/_rehearsal/metrics.jsonl") if m.get("window") == "7d" and m.get("source") != "missed_window" and not json_disputed(m)]
08-audit/checks/H2.py:70:    md = ctx.text(f"{L}/monday.md")
08-audit/checks/H2.py:77:    npost = len(ctx.jsonl("data/_rehearsal/posts.jsonl"))
08-audit/checks/H2.py:82:    rec = ctx.json(f"{L}/checks/H2.json", {}) or {}
08-audit/checks/H2.py:84:    parts.append(checklib.tests_part(ctx, "engine test --only learn", "learn", min_tests=15))
08-audit/checks/H2.py:86:    hh = ctx.text(f"{L}/human-H2.md")
08-audit/checks/H2.py:89:    return checklib.human(ctx, parts, record_ids=("H2-monday-read",), pending_extra=pend, who="Devin")
08-audit/checks/E1.py:13:def film_parts(ctx, base, tag):
08-audit/checks/E1.py:17:        pr = checklib.probe(ctx, f)
08-audit/checks/E1.py:27:        ld = checklib.loudness(ctx, f)
08-audit/checks/E1.py:33:    parts = film_parts(ctx, P, "")
08-audit/checks/E1.py:34:    man = ctx.json(f"{P}/manifest.json", {}) or {}
08-audit/checks/E1.py:35:    drift = [o["path"] for o in man.get("outputs", []) if ctx.sha(f"{P}/{o['path']}") != o.get("sha256")]
08-audit/checks/E1.py:38:    sc = ctx.json(f"{P}/scenes.json", {}) or {}
08-audit/checks/E1.py:43:        dur = float(((checklib.probe(ctx, f"{P}/{FILMS[fmt][0]}") or {}).get("format") or {}).get("duration", 0))
08-audit/checks/E1.py:44:        if not scenes or abs(total - dur) > 0.1 or any(not (s.get("id") and s.get("headline") is not None and s.get("kind")) for s in scenes) or f.get("render", {}).get("output_sha256") != ctx.sha(f"{P}/{FILMS[fmt][0]}"):
08-audit/checks/E1.py:48:    zones = ctx.json("05-brand/safe-zones.json", {}) or {}
08-audit/checks/E1.py:57:            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(v), "-frames:v", "1", str(png)], timeout=60, cache=False)
08-audit/checks/E1.py:58:            c = ctx.sh([TESS, str(png), "-", "--psm", "11", "tsv"], timeout=60, cache=False)
08-audit/checks/E1.py:70:    v2 = ctx.json(f"{P}/v2/scenes.json", {}) or {}
08-audit/checks/E1.py:71:    idn = ctx.json(f"{P}/v2/identity.json", {}) or {}
08-audit/checks/E1.py:73:    parts.extend(film_parts(ctx, f"{P}/v2", "v2 "))
08-audit/checks/E1.py:78:        c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(ctx.path(rel)), "-map", "0:v", "-f", "framemd5", "-"], timeout=600)
08-audit/checks/E1.py:90:    parts.append(("v1 and v2 are different files for the changed scene only: the v1 film still has the hash recorded in v2/identity.json", ctx.sha(f"{P}/film-16x9.mp4") == (idn.get("films", {}).get("v1", {}) or {}).get("16x9") and ctx.sha(f"{P}/v2/film-16x9.mp4") == (idn.get("films", {}).get("v2", {}) or {}).get("16x9"), ""))
08-audit/checks/E1.py:92:    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
08-audit/checks/A2.py:14:    spec = ctx.text("01-plan/SPEC.md")
08-audit/checks/A2.py:25:    v = ctx.engine("db", "verify", cache=False)
08-audit/checks/A2.py:31:    sc = ctx.engine("db", "scan", cache=False)
08-audit/checks/A2.py:73:    live_rows = sum(1 for t in named for r in ctx.jsonl(f"data/{t}.jsonl") if r.get("rehearsal"))
08-audit/checks/C3.py:14:    cal = ctx.json("07-outputs/acceptance-01/calendar.json", {}) or {}
08-audit/checks/C3.py:34:    scripts = {d.get("day"): d for d in (ctx.json("07-outputs/acceptance-01/week/scripts.json", {}) or {}).get("days", [])}
08-audit/checks/C3.py:40:    h = ctx.text("07-outputs/acceptance-01/calendar.html")
08-audit/checks/C3.py:46:    parts.append(checklib.eng_part(ctx, "engine plan check prints PASS for rows, dates, Day 1/53/66, fields, weekly hours", "plan", "check", expect=r"calendar check: PASS \(66 rows"))
08-audit/checks/C3.py:47:    parts.append(checklib.tests_part(ctx, "engine test --only plan", "plan", min_tests=10))
08-audit/checks/A3.py:16:        d = ctx.json(m, {})
08-audit/checks/A3.py:36:        r = ctx.engine("manifest", "verify", str(m))
08-audit/checks/A3.py:48:        d = ctx.json(src, {})
08-audit/checks/A3.py:53:            ok0 = ctx.engine("manifest", "verify", str(src), cache=False).ok
08-audit/checks/A3.py:57:            v = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(ctx.root), "manifest", "verify", str(m2)], cache=False)
08-audit/checks/A1.py:8:    lock = ctx.json("02-stack/versions.lock.json", {})
08-audit/checks/A1.py:10:    d = ctx.engine("doctor", "--json", timeout=600)
08-audit/checks/A1.py:26:    ff = ctx.sh(["ffmpeg", "-version"])
08-audit/checks/A1.py:29:    hf = ctx.sh(["higgsfield", "--version"])
08-audit/checks/E2.py:17:    rec = ctx.json(f"{P}/capture/receipts.json", {}) or {}
08-audit/checks/E2.py:22:        if ctx.sha(shot) != r.get("screenshot_sha256") or ctx.sha(dom) != r.get("dom_sha256"):
08-audit/checks/E2.py:24:        if not (r.get("expect") and re.search(r["expect"], ctx.text(dom))) or not r.get("observed_ok"):
08-audit/checks/E2.py:35:    sc = ctx.json(f"{P}/scenes.json", {}) or {}
08-audit/checks/E2.py:36:    cm = ctx.text(f"{P}/claims.md")
08-audit/checks/E2.py:74:            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(v), "-vf", "scale=iw*2:ih*2", "-frames:v", "1", str(png)], timeout=60, cache=False)
08-audit/checks/E2.py:75:            c = ctx.sh([TESS, str(png), "-", "--psm", "11"], timeout=90, cache=False)
08-audit/checks/E2.py:82:    jv = ctx.json(f"{P}/jev.json", {}) or {}
08-audit/checks/E2.py:84:                  and jv.get("receipts_sha256") == ctx.sha(f"{P}/capture/receipts.json"), f"{jv.get('consistent')}/{jv.get('total')}; receipts hash match {jv.get('receipts_sha256') == ctx.sha(f'{P}/capture/receipts.json')}"))
08-audit/checks/E2.py:85:    fid = ctx.text(f"{P}/fidelity.md")
08-audit/checks/E2.py:87:    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
08-audit/checks/E2.py:89:    tv = ctx.engine("product", "tick", "verify")
08-audit/checks/E2.py:90:    tick = ctx.json(f"{P}/claims-tick.json", {}) or {}
08-audit/checks/E2.py:93:    return checklib.human(ctx, parts, record_ids=("E2-claims-tick",), pending_extra=pending, who="Meagan or Devin")
08-audit/checks/B1.py:16:    scan = ctx.engine("gate", "scan", cache=True)
08-audit/checks/B1.py:17:    sj = checklib.cmd_json(scan)
08-audit/checks/B1.py:43:    helps = [ctx.engine("--help")]
08-audit/checks/B1.py:51:        h = ctx.engine(w, "--help")
08-audit/checks/B1.py:58:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b1 (every sink counts zero writes)", "08-audit/gate-tests/b1", min_tests=15))
08-audit/checks/I4.py:28:    rows = [r for r in getattr(ctx.shared, "rows", [])]
08-audit/checks/I4.py:29:    cmp = astra.compare(ctx.shared.results, data, rows)
08-audit/checks/D5.py:8:        m = checklib.loudness(ctx, daylib.rel(v, "final-9x16.mp4"))
08-audit/checks/I3.py:48:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (a model cannot write a human record: bots, typed names, screenshots refused)", "08-audit/gate-tests/b3", min_tests=10))
08-audit/checks/I3.py:49:    return checklib.human(ctx, parts, record_ids=tuple(need), who="Devin and Alex or Meagan; Meagan for AEO")
08-audit/checks/J1.py:33:        lint = ctx.sh(["plutil", "-lint", str(ctx.path(rel))], timeout=30, cache=False)
08-audit/checks/J1.py:36:        js = ctx.sh(["plutil", "-convert", "json", "-o", "-", str(ctx.path(rel))], timeout=30, cache=False)
08-audit/checks/J1.py:68:        lc = ctx.sh(["launchctl", "print", f"gui/{uid}/{label}"], timeout=30, cache=False)
08-audit/checks/J1.py:75:        if not ctx.sh(["plutil", "-lint", str(inst)], timeout=30, cache=False).ok:
08-audit/checks/J1.py:78:            d = json.loads(ctx.sh(["plutil", "-convert", "json", "-o", "-", str(inst)], timeout=30, cache=False).out)
08-audit/checks/J1.py:105:    runs = [r for r in ctx.jsonl("data/runs.jsonl") if r.get("pipeline") == "ops"]
08-audit/checks/J1.py:134:    mcalls = {r.get("run_id") for r in ctx.jsonl("data/runs.jsonl") if r.get("event") == "model_call"}
08-audit/checks/J1.py:139:    jobs = ctx.engine("ops", "jobs", "--json", timeout=60)
08-audit/checks/J1.py:151:            hlp = ctx.engine(*argv, "--help", timeout=60)
08-audit/checks/J1.py:157:    stat = ctx.engine("ops", "status", "--json", timeout=60)
08-audit/checks/J1.py:165:    parts.append(checklib.tests_part(ctx, "engine test --only ops (idempotence, catch-up once, expiry, alert, dry run, quiet scan, resume, lost-state rebuild, process-group kill)", "ops", min_tests=30))
08-audit/checks/D3.py:42:        edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
08-audit/checks/D3.py:43:        cs = cues(ctx.text(daylib.rel(v, "captions.vtt")))
08-audit/checks/E3.py:17:    b = ctx.json("05-brand/brand.json", {}) or {}
08-audit/checks/E3.py:41:        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{O}/product/film-16x9.mp4")), "-vf", "fps=0.5,scale=iw*1:-1,format=gray", str(tmp / "f%03d.png")], timeout=180, cache=False)
08-audit/checks/E3.py:44:            c = ctx.sh(["/opt/homebrew/bin/tesseract", str(p), "-", "--psm", "11"], timeout=60, cache=False)
08-audit/checks/E3.py:60:    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
08-audit/checks/E3.py:66:    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests (planted name and price fail QC)", "03-pipelines/qc/tests", min_tests=10))
08-audit/checks/D1.py:10:        parts.extend(daylib.container_parts(ctx, v))
08-audit/checks/HG3.py:46:        c = ctx.engine("scan", "secrets", rel)
08-audit/checks/HG3.py:47:        j = checklib.cmd_json(c)
08-audit/checks/HG3.py:61:    log = ctx.sh(["git", "log", "-p", "--all", "--no-color", "--max-count=400"], timeout=300)
08-audit/checks/HG3.py:68:        c = ctx.engine("scan", "secrets", str(plant), cache=False)
08-audit/checks/C4.py:33:    md = ctx.text(f"{I}/digest.md")
08-audit/checks/C4.py:37:                  f"counted {counts} against {[w for _, w in WANT]}; digest.json meets {(ctx.json(f'{I}/digest.json', {}) or {}).get('meets')}"))
08-audit/checks/C4.py:40:    html = ctx.text(f"{I}/digest.html")
08-audit/checks/C4.py:43:    lc = ctx.json(f"{I}/link-check.json", {}) or {}
08-audit/checks/C4.py:50:    rc = ctx.json(f"{I}/slack-receipt.json", {}) or {}
08-audit/checks/C4.py:51:    parts.append(("the card was posted to #agent-inbox (receipt ok, with a ts) and the receipt names this exact digest.md", rc.get("ok") is True and bool(rc.get("ts") or re.search(r"ts=\d+\.\d+", str(rc.get("response", "")))) and rc.get("digest_md_sha256") == ctx.sha(f"{I}/digest.md") and rc.get("channel") == "agent-inbox",
08-audit/checks/C4.py:52:                  f"ok {rc.get('ok')}; response {rc.get('response')}; receipt digest matches file {rc.get('digest_md_sha256') == ctx.sha(f'{I}/digest.md')}"))
08-audit/checks/C4.py:53:    parts.append(checklib.eng_part(ctx, "engine links check reports zero dead links", "links", "check", timeout=600, expect=r"(?i)dead\D{0,6}0\b|0 dead|zero dead|no dead"))
08-audit/checks/C4.py:54:    parts.append(checklib.manifest_part(ctx, I, "digest-manifest.json: every listed input and output re-hashes", min_outputs=3, fname="digest-manifest.json"))
08-audit/checks/C4.py:55:    parts.append(checklib.tests_part(ctx, "engine test --only digest", "digest", min_tests=5))
08-audit/checks/C4.py:56:    parts.append(checklib.panel_part(ctx, "digest", "blind text panel (digest): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
08-audit/checks/D4.py:30:    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *seek, "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", vf, str(png)], timeout=60, cache=False)
08-audit/checks/D4.py:31:    c = ctx.sh([TESS, str(png), "-", "--psm", str(psm)], timeout=60, cache=False)
08-audit/checks/D4.py:41:        hook = re.sub(r"[*_]", "", str((ctx.json(daylib.rel(v1, "inputs.json"), {}) or {}).get("hook", "")))
08-audit/checks/D4.py:49:        edl = ctx.json(daylib.rel(v1, "edl.json"), {}) or {}
08-audit/checks/D4.py:50:        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-t", "1.5", "-i", str(ctx.path(f)), "-vn", "-af", "silencedetect=n=-35dB:d=0.05", "-f", "null", "-"], timeout=60)
08-audit/checks/D4.py:65:        vtt = ctx.text(daylib.rel(v1, "captions.vtt"))
08-audit/checks/D4.py:69:        txt = "\n".join(ctx.text(daylib.rel(v1, n)) for n in ("captions.vtt", "caption-ig.txt", "caption-tiktok.txt"))
08-audit/checks/D4.py:74:        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"], timeout=60, cache=False)
08-audit/checks/D4.py:78:        cs = ctx.text(daylib.rel(v1, "cut-sheet.md"))
08-audit/checks/D2.py:25:    edl = ctx.json(daylib.rel("v1", "edl.json"), {}) or {}
08-audit/checks/D2.py:26:    sil = silences(checklib.detect(ctx, f, "silencedetect=n=-45dB:d=0.05", r"silence_(start|end)"))
08-audit/checks/D2.py:31:        c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", *extra, "-i", str(ctx.path(f)), "-vn", "-af", "volumedetect", "-f", "null", "-"], timeout=120)
08-audit/checks/D2.py:44:    black = checklib.detect(ctx, f, "blackdetect=d=0.1:pic_th=0.998:pix_th=0.04", r"black_start")
08-audit/checks/D2.py:46:    freeze = checklib.detect(ctx, f, "freezedetect=n=-50dB:d=4", r"freeze_start")
08-audit/checks/HG4.py:10:    au = ctx.engine("models", "audit", cache=False)
08-audit/checks/HG4.py:11:    aj = checklib.cmd_json(au)
08-audit/checks/HG4.py:21:        for r in ctx.jsonl(rel):
08-audit/checks/HG4.py:43:    p = ctx.sh(["/usr/bin/env", "-i", "HOME=" + str(ctx.root), "/bin/sh", "-c", "[ -z \"$ANTHROPIC_API_KEY\" ] && echo absent"], cache=False)
08-audit/checks/I2.py:26:    req = (ctx.json("04-agents/judges/required-examples.json", {}) or {}).get("required", {})
08-audit/checks/I2.py:27:    summ = ctx.json(f"{B}/summary.json", {}) or {}
08-audit/checks/I2.py:34:                    vs.append((sub, ctx.json(ctx.rel(p), {}) or {}, p))
08-audit/checks/H1.py:32:    mets = ctx.jsonl(f"{R}/metrics.jsonl")
08-audit/checks/H1.py:33:    posts = {p["id"]: p for p in ctx.jsonl(f"{R}/posts.jsonl")}
08-audit/checks/H1.py:34:    specs = ctx.jsonl(f"{R}/specs.jsonl")
08-audit/checks/H1.py:35:    scripts = {s["id"] for s in ctx.jsonl(f"{R}/scripts.jsonl")}
08-audit/checks/H1.py:121:    parts.append(checklib.eng_part(ctx, "engine measure verify --rehearsal prints H1 PASS (the pipeline's own seven checks, including the lift hand calculation)", "measure", "verify", "--rehearsal", expect=r"H1 PASS"))
08-audit/checks/H1.py:122:    parts.append(checklib.tests_part(ctx, "engine test --only measure", "measure", min_tests=15))
08-audit/checks/F1.py:17:    c = ctx.sh([TESS, str(ctx.path(rel)), "-", "--psm", "11", "tsv"], timeout=90)
08-audit/checks/F1.py:35:        v = checklib.video_stream(checklib.probe(ctx, f"{S}/{n}") or {})
08-audit/checks/F1.py:55:        h = ctx.text(f"{S}/source/slide-{i:02d}.html")
08-audit/checks/F1.py:60:    h1 = role(ctx.text(f"{S}/source/slide-01.html"), "headline")
08-audit/checks/F1.py:61:    h6 = role(ctx.text(f"{S}/source/slide-06.html"), "headline")
08-audit/checks/F1.py:65:    alt = ctx.json(f"{S}/alt.json", {}) or {}
08-audit/checks/F1.py:70:        if not it or it.get("png_sha256") != ctx.sha(f"{S}/{n}") or (it.get("width"), it.get("height")) != (1080, 1350) or len(it.get("alt", "")) < 80:
08-audit/checks/F1.py:78:    jv = ctx.json(f"{S}/jev.json", {}) or {}
08-audit/checks/F1.py:80:    parts.append(("Jev judged each slide's alt text against its image: the recorded call binds the current PNG bytes and the probability is 0.6 or more", all(ja.get(n, {}).get("png_sha256") == ctx.sha(f"{S}/{n}") and ja.get(n, {}).get("passed") and ja.get(n, {}).get("probability", 0) >= 0.6 for n in SLIDES), f"{[(n[-6:-4], ja.get(n, {}).get('probability')) for n in SLIDES]}"))
08-audit/checks/F1.py:82:    parts.append(("editable sources (six slide HTML files and beat.json) are present and listed in the manifest with their hashes", all(ctx.exists(f) for f in src) and all(any(o.get("path", "").endswith(f.split("stills/")[1]) and o.get("sha256") == ctx.sha(f) for o in (ctx.json(f"{S}/manifest.json", {}) or {}).get("inputs", []) + (ctx.json(f"{S}/manifest.json", {}) or {}).get("outputs", [])) for f in src), ""))
08-audit/checks/F1.py:83:    parts.append(checklib.manifest_part(ctx, S, "stills manifest.json: every listed input and output re-hashes", min_outputs=9))
08-audit/checks/F1.py:84:    parts.append(checklib.eng_part(ctx, "engine stills check exits 0 (its twelve gates)", "stills", "check", timeout=600))
08-audit/checks/F1.py:85:    parts.append(checklib.tests_part(ctx, "engine test --only stills", "stills", min_tests=20))
08-audit/checks/F1.py:86:    parts.append(checklib.panel_part(ctx, "still", "blind vision panel (still): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
08-audit/checks/G2.py:90:    ev = ctx.json(f"{E}/evidence-check.json", {}) or {}
08-audit/checks/G2.py:94:        if not ctx.sha(sp) or ctx.sha(sp) != d.get("sha256") or not d.get("pass"):
08-audit/checks/G2.py:103:        txt = re.sub(r"\s+", " ", ctx.text(f"{E}/evidence/{snaps[0]['snapshot']}")) if snaps else ""
08-audit/checks/G2.py:107:    parts.append(checklib.eng_part(ctx, "engine email lint exits 0 on the nine drafts", "email", "lint", *[str(p.relative_to(ctx.root)) for p in good]))
08-audit/checks/G2.py:113:        d = ctx.engine("email", "proof", "--out", str(cp))
08-audit/checks/G2.py:123:        rec = ctx.json(f"{E}/send-proof.json", {}) or {}
08-audit/checks/G2.py:129:        pf[dom] = ctx.json(f"{E}/preflight-{dom}.json", {}) or {}
08-audit/checks/G2.py:131:    live = ctx.engine("email", "preflight", "zerosumsolutions.com", "--kind", "warm", "--json")
08-audit/checks/G2.py:139:    parts.append(checklib.manifest_part(ctx, E, "email manifest.json: every listed input and output re-hashes", min_outputs=5))
08-audit/checks/G2.py:140:    parts.append(checklib.tests_part(ctx, "engine test --only email", "email", min_tests=20))
08-audit/checks/G2.py:141:    parts.append(checklib.panel_part(ctx, "email", "blind text panel (email): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
08-audit/checks/I1.py:17:    judges = (ctx.json(f"{J}/judges.json", {}) or {}).get("judges", {})
08-audit/checks/I1.py:18:    drop = ctx.jsonl("08-audit/judge-runs/dropped.jsonl")
08-audit/checks/I1.py:20:        an = (ctx.json(f"{J}/{t}/anchors.json", {}) or {}).get("anchors", [])
08-audit/checks/I1.py:21:        sl = (ctx.json(f"{J}/{t}/slop/slop.json", {}) or {}).get("controls", [])
08-audit/checks/I1.py:22:        cal = ctx.json(f"{J}/{t}/calibration.json", {}) or {}
08-audit/checks/I1.py:23:        hist = ctx.jsonl(f"{J}/{t}/calibration-history.jsonl")
08-audit/checks/I1.py:41:    mod = ctx.json(f"{J}/modality.json", {}) or {}
08-audit/checks/I1.py:70:    parts.append(checklib.eng_part(ctx, "engine judge routing exits 0", "judge", "routing"))
08-audit/checks/I1.py:71:    parts.append(checklib.tests_part(ctx, "engine test --only judge (includes: removing one ballot fails, changing the candidate file fails, a tampered key fails, a forged ballot fails)", "judge", min_tests=40))
08-audit/checks/G1.py:55:    rep = ctx.json(f"{A}/replay-baseline.json", {}) or {}
08-audit/checks/G1.py:56:    drp = ctx.json(f"{A}/replay-baseline-drop-perplexity.json", {}) or {}
08-audit/checks/G1.py:62:        parts.append(checklib.eng_part(ctx, "engine aeo track --replay-baseline reproduces all four numbers (fresh run into a scratch folder)", "aeo", "track", "--replay-baseline", "--out", str(tmp / "a"), expect=r"(?i)pass"))
08-audit/checks/G1.py:63:        d = ctx.engine("aeo", "track", "--replay-baseline", "--drop", "perplexity", "--out", str(tmp / "b"))
08-audit/checks/G1.py:64:        dj = ctx.json(ctx.rel(tmp / "b" / "replay-baseline.json"), {}) if False else {}
08-audit/checks/G1.py:76:        t = ctx.text(ctx.rel(d / "page.md"))
08-audit/checks/G1.py:96:        html = ctx.text(ctx.rel(d / "index.html"))
08-audit/checks/G1.py:106:        ev = ctx.text(ctx.rel(d / "evidence.md"))
08-audit/checks/G1.py:116:            txt = re.sub(r"\s+", " ", ctx.text(sp))
08-audit/checks/G1.py:117:            if not ctx.sha(sp) or not ctx.sha(sp).startswith(sha.group(1)[:16]) or re.sub(r"\s+", " ", q.group(1)).strip() not in txt:
08-audit/checks/G1.py:120:    cc = ctx.json(f"{A}/claim-check.json", {}) or {}
08-audit/checks/G1.py:128:    parts.append(checklib.eng_part(ctx, "engine aeo lint passes all three pages", "aeo", "lint", expect=r"(?s)PASS.*PASS.*PASS"))
08-audit/checks/G1.py:129:    parts.append(checklib.eng_part(ctx, "engine aeo evidence-check passes", "aeo", "evidence-check"))
08-audit/checks/G1.py:130:    aj = ctx.json(f"{A}/aeojs-check.json", {}) or {}
08-audit/checks/G1.py:132:    parts.append(checklib.manifest_part(ctx, A, "aeo manifest.json: every listed input and output re-hashes", min_outputs=5))
08-audit/checks/G1.py:133:    parts.append(checklib.tests_part(ctx, "engine test --only aeo", "aeo", min_tests=20))
08-audit/checks/G1.py:134:    parts.append(checklib.panel_part(ctx, "aeo", "blind text panel (aeo): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
08-audit/checks/G1.py:138:        for ln in ctx.text(ctx.rel(d / "claims.md")).splitlines():
08-audit/checks/G1.py:143:    return checklib.human(ctx, parts, record_ids=("G1-claims-aeo",), pending_extra=pending, who="Meagan")
08-audit/checks/HG5.py:18:    st = ctx.json(f"{O}/day01/seeded-tests.json", {}) or {}
08-audit/checks/HG5.py:52:        r = ctx.json(rj, {}) or {}
08-audit/checks/HG5.py:69:            man = ctx.json(rj.replace("rights.json", "manifest.json"), {}) or {}
08-audit/checks/HG5.py:77:        r = ctx.json(f"{O}/day01/{v}/rights.json", {}) or {}
08-audit/checks/HG5.py:78:        man = ctx.json(f"{O}/day01/{v}/manifest.json", {}) or {}
08-audit/checks/HG5.py:79:        parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{O}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
08-audit/checks/K1.py:38:    head = ctx.sh(["git", "-C", str(PILOT), "rev-parse", "HEAD"], timeout=30, cache=False).out.strip()
08-audit/checks/K1.py:39:    dirty = ctx.sh(["git", "-C", str(PILOT), "status", "--short"], timeout=30, cache=False).out.strip()
08-audit/checks/K1.py:48:    rec = {k: ctx.text(f"{R}/{v}.txt") for k, v in NAMES.items()}
08-audit/checks/K1.py:53:    sha = {NAMES[k]: ctx.sha(f"{R}/{NAMES[k]}.txt") for k in NAMES if k not in miss}
08-audit/checks/K1.py:96:    py = ctx.sh(["python3", str(ctx.path("02-stack/openmausbot/pilot.py")), "status"], timeout=30, cache=False)
08-audit/checks/K1.py:97:    ls = ctx.sh(["lsof", "-nP", "-iTCP:18899", "-sTCP:LISTEN"], timeout=30, cache=False)
08-audit/checks/K1.py:98:    ts = ctx.sh(["tailscale", "serve", "status"], timeout=30, cache=False)
08-audit/checks/K1.py:106:    team = ctx.text("02-stack/openmausbot/team.yaml")
08-audit/checks/K1.py:117:    pysrc = ctx.text("02-stack/openmausbot/pilot.py")
08-audit/checks/K1.py:124:    g = ctx.sh(["grep", "-rIli", "openmausbot", "bin", "03-pipelines", "04-agents", "05-brand", "06-templates", "02-stack/launchd"], timeout=60, cwd=ctx.root, cache=False)
08-audit/checks/K1.py:131:    t = ctx.sh(["uv", "run", "--no-project", "--python", "3.12", "python", "-m", "unittest", "discover", "-s", "02-stack/openmausbot/tests"], timeout=300, cwd=ctx.root, cache=False)
08-audit/checks/HG9.py:14:    sh = ctx.shared
08-audit/checks/HG9.py:31:    rub = ctx.text("01-plan/RUBRIC.md")
08-audit/checks/HG9.py:52:    return checklib_human(ctx, parts)
08-audit/checks/HG9.py:55:def checklib_human(ctx, parts):
08-audit/checks/HG9.py:57:    return checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")
08-audit/checks/E4.py:23:    clip = ctx.sha(f"{B}/clip.mp4")
08-audit/checks/E4.py:24:    man = ctx.json(f"{B}/manifest.json", {}) or {}
08-audit/checks/E4.py:25:    job = ctx.json(f"{B}/job.json", {}) or {}
08-audit/checks/E4.py:26:    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
08-audit/checks/E4.py:30:        t = ctx.text(rel)
08-audit/checks/E4.py:33:    prod = ctx.json(f"{O}/product/manifest.json", {}) or {}
08-audit/checks/E4.py:41:            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(src)), "-frames:v", "1", "-vf", "scale=16:9,format=gray", "-f", "rawvideo", str(out)], timeout=60, cache=False)
08-audit/checks/E4.py:51:            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(f"{B}/clip.mp4")), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
08-audit/checks/E4.py:52:            got.append(checklib.jev_noul({f"e4-frame-{i}": png}, Q))
08-audit/checks/E4.py:57:    probe_txt = ctx.text(f"{B}/cost-probe.txt")
08-audit/checks/E4.py:60:    rows = ctx.jsonl("data/spend.jsonl")
08-audit/checks/E4.py:73:    parts.append(checklib.manifest_part(ctx, B, "b-roll manifest.json: listed outputs re-hash", min_outputs=1))
08-audit/checks/E4.py:74:    parts.append(checklib.tests_part(ctx, "engine test --only stills (the b-roll lane)", "stills", min_tests=20))
08-audit/checks/HG8.py:52:    sh = ctx.shared
08-audit/checks/HG8.py:88:    v = ctx.engine("db", "verify", timeout=300)
08-audit/checks/HG8.py:107:    man = ctx.json(f"{O}/manifest.json", {}) or {}
08-audit/checks/F2.py:29:    audit = ctx.json(f"{S}/audit.json", {}) or {}
08-audit/checks/F2.py:31:        v = checklib.video_stream(checklib.probe(ctx, f"{S}/{n}") or {})
08-audit/checks/F2.py:39:        c = ctx.sh([TESS, str(ctx.path(f"{S}/{n}")), "-", "--psm", "11", "tsv"], timeout=90)
08-audit/checks/F2.py:61:                ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{S}/{n}")), "-vf", vf, "-frames:v", "1", str(png)], timeout=60, cache=False)
08-audit/checks/F2.py:63:                a = checklib.jev_noul({f"f2-{n[6:8]}-{tag}"[:32]: png}, q)
08-audit/checks/F2.py:69:    jv = ctx.json(f"{S}/jev.json", {}) or {}
08-audit/checks/F2.py:75:        rec.append(c.get("png_sha256") == ctx.sha(f"{S}/{n}") and all(r.get("passed") and r.get("probability", 0) >= 0.6 and ctx.sha(f"{S}/{r.get('file')}") is not None for r in rb.values()) and len(rb) >= 2 and (c.get("event") or {}).get("passed") is True)
08-audit/checks/F2.py:78:    parts.append(checklib.manifest_part(ctx, S, "stills manifest.json: every listed input and output re-hashes", min_outputs=9))
08-audit/checks/HG6.py:19:    man = ctx.json(f"{B}/manifest.json", {}) or {}
08-audit/checks/HG6.py:20:    jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
08-audit/checks/HG6.py:21:    job = ctx.json(f"{B}/job.json", {}) or {}
08-audit/checks/HG6.py:22:    intent = ctx.json(f"{B}/intent.json", {}) or {}
08-audit/checks/HG6.py:23:    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
08-audit/checks/HG6.py:24:    clip_sha = ctx.sha(f"{B}/clip.mp4")
08-audit/checks/HG6.py:27:    drift = [f["file"] for f in frames if ctx.sha(f"{B}/frames/{f['file']}") != f.get("png_sha256")]
08-audit/checks/HG6.py:31:    pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
08-audit/checks/HG6.py:44:            ans = checklib.jev_noul({f"hg6-clip-{i}": ctx.path(f"{B}/frames/frame-{i}.png")}, Q)
08-audit/checks/HG6.py:52:            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "scale=360:-1", str(png)], timeout=60, cache=False)
08-audit/checks/HG6.py:53:            a = checklib.jev_noul({f"hg6-day1-{t}s": png}, {"person": Q["person"]})
08-audit/checks/HG6.py:61:        m = ctx.json(ctx.rel(p), {}) or {}
08-audit/checks/HG6.py:70:        m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
08-audit/checks/HG6.py:71:        r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
08-audit/checks/HG7.py:19:    b = ctx.json("05-brand/brand.json", {}) or {}
08-audit/checks/HG7.py:28:            texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
08-audit/checks/HG7.py:29:        texts[f"{v}/inputs.json"] = ctx.text(daylib.rel(v, "inputs.json"))
08-audit/checks/HG7.py:36:        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-vf", "fps=1,scale=iw*2:-1,format=gray", str(tmp / "f%03d.png")], timeout=180, cache=False)
08-audit/checks/HG7.py:40:            c = ctx.sh([TESS, str(p), "-", "--psm", "11"], timeout=60, cache=False)
08-audit/checks/HG7.py:53:            ctx.sh(["uv", "run", "--no-project", "--python", "3.12", "--with", "pillow", "python", str(tmp / "draw.py"), txt, str(out), FONT], timeout=120, cache=False)
08-audit/checks/HG7.py:54:            c = ctx.sh([TESS, str(out), "-", "--psm", "6"], timeout=60, cache=False)
08-audit/checks/HG7.py:63:    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
08-audit/checks/HG7.py:72:    c = ctx.sh([str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120)
08-audit/checks/HG7.py:74:    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests (name and price rules, withheld names)", "03-pipelines/qc/tests", min_tests=10))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/verify/tests/test_verify.py | sed -n '1,420p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""engine verify: rubric parse, score arithmetic, the CODE gate (a changed check scores 0), the review index, human records
     2	(forged replies are refused), the findings parse and the Astra comparison and staleness."""
     3	from __future__ import annotations
     4	
     5	import json
     6	import shutil
     7	import tempfile
     8	import unittest
     9	from pathlib import Path
    10	
    11	from _lib.hashing import sha256_file
    12	from _lib.tests.helpers import REAL_ROOT
    13	from verify import astra, codegate, decisions, findings, index, runner, vrubric
    14	from verify import ctx as ctxmod
    15	
    16	HEAD = "OpenAI Codex v0\n--------\nmodel: gpt-6.1-sol\nsandbox: read-only\n--------\nuser\nthe prompt\n"
    17	
    18	
    19	def mkrow(i, w=1, kind="row"):
    20	    return vrubric.Row(i, w, kind, i[0], "CMD", "A/x", "t")
    21	
    22	
    23	def rec(passed=True, points=0, **kw):
    24	    d = {"passed": passed, "points": points, "status": "pass" if passed else "fail", "blocker": None}
    25	    d.update(kw)
    26	    return d
    27	
    28	
    29	class Tmp(unittest.TestCase):
    30	    def setUp(self):
    31	        self._t = tempfile.TemporaryDirectory(prefix="verify-test-")
    32	        self.addCleanup(self._t.cleanup)
    33	        self.root = Path(self._t.name).resolve()
    34	
    35	    def put(self, rel, text):
    36	        p = self.root / rel
    37	        p.parent.mkdir(parents=True, exist_ok=True)
    38	        p.write_text(text, encoding="utf-8")
    39	        return p
    40	
    41	
    42	class RubricTests(unittest.TestCase):
    43	    def test_real_rubric_is_100_points_and_nine_gates(self):
    44	        rows = vrubric.load(REAL_ROOT)
    45	        self.assertEqual(sum(r.weight for r in rows if r.kind == "row"), 100)
    46	        self.assertEqual([r.id for r in rows if r.kind == "gate"], [f"HG{n}" for n in range(1, 10)])
    47	        self.assertEqual(vrubric.by_id(rows)["I4"].weight, 2)
    48	
    49	    def test_a_dropped_row_is_refused(self):
    50	        t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    51	        lines = [ln for ln in t.splitlines() if not ln.startswith("| H1 |")]
    52	        d = Path(tempfile.mkdtemp(prefix="rub-"))
    53	        self.addCleanup(shutil.rmtree, d, True)
    54	        (d / "01-plan").mkdir()
    55	        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    56	        with self.assertRaises(vrubric.RubricError):
    57	            vrubric.load(d)
    58	
    59	    def test_a_missing_gate_is_refused(self):
    60	        t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    61	        lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
    62	        d = Path(tempfile.mkdtemp(prefix="rub-"))
    63	        self.addCleanup(shutil.rmtree, d, True)
    64	        (d / "01-plan").mkdir()
    65	        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    66	        with self.assertRaises(vrubric.RubricError):
    67	            vrubric.load(d)
    68	
    69	
    70	class ScoreTests(unittest.TestCase):
    71	    def setUp(self):
    72	        self.rows = [mkrow(f"A{n}", 49) for n in (1, 2)] + [mkrow("B1", 2)] + [mkrow(f"HG{n}", 0, "gate") for n in (1, 2)]
    73	        self.ok = {r.id: rec(True, r.weight) for r in self.rows}
    74	        self.nofind = {"open_block": []}
    75	
    76	    def test_all_green_passes(self):
    77	        s = runner.score(self.rows, self.ok, self.nofind)
    78	        self.assertEqual((s["earned"], s["pass"], s["gates_green"]), (100, True, 2))
    79	
    80	    def test_97_fails_even_with_gates_green(self):
    81	        recs = dict(self.ok, B1=rec(False, 0), A1=rec(True, 48))
    82	        s = runner.score(self.rows, recs, self.nofind)
    83	        self.assertEqual(s["earned"], 97)
    84	        self.assertFalse(s["pass"])
    85	
    86	    def test_98_passes_at_the_mark(self):
    87	        recs = dict(self.ok, B1=rec(False, 0))
    88	        self.assertTrue(runner.score(self.rows, recs, self.nofind)["pass"])      # 98
    89	
    90	    def test_a_red_gate_fails_a_perfect_score(self):
    91	        recs = dict(self.ok, HG2=rec(False, 0))
    92	        s = runner.score(self.rows, recs, self.nofind)
    93	        self.assertEqual(s["earned"], 100)
    94	        self.assertFalse(s["pass"])
    95	        self.assertEqual(s["gates_green"], 1)
    96	
    97	    def test_an_open_block_fails_a_perfect_score(self):
    98	        self.assertFalse(runner.score(self.rows, self.ok, {"open_block": ["P11R-B1"]})["pass"])
    99	
   100	    def test_a_row_that_did_not_run_is_not_a_pass(self):
   101	        recs = {k: v for k, v in self.ok.items() if k != "B1"}
   102	        self.assertFalse(runner.score(self.rows, recs, self.nofind)["pass"])
   103	
   104	    def test_waiting_is_zero_and_listed(self):
   105	        recs = dict(self.ok, B1=rec(False, 0, status="waiting"))
   106	        s = runner.score(self.rows, recs, self.nofind)
   107	        self.assertEqual(s["waiting_on_person"], ["B1"])
   108	        self.assertEqual(s["earned"], 98)
   109	
   110	    def test_scorecard_has_one_row_per_id(self):
   111	        doc = {"totals": runner.score(self.rows, self.ok, self.nofind), "run_id": "r", "finished_at": "t", "root": "/x", "rubric_sha256": "0" * 64}
   112	        for r in self.rows:
   113	            self.ok[r.id].update({"code_gate": {"ok": True, "reason": "", "check_sha256": "a" * 64}, "command": "c", "check_file": "f.py", "seconds": 0, "actor": "a",
   114	                                  "checked_at": "t", "inputs": {}, "inputs_sha256": "0" * 64, "artefacts": [], "commands": [], "observed": "o"})
   115	        md = runner.scorecard_md(doc, self.rows, self.ok)
   116	        for r in self.rows:
   117	            self.assertEqual(md.count(f"| {r.id} |"), 1)
   118	
   119	
   120	class CodeGateTests(Tmp):
   121	    """The planted test: a changed check with no Sol review record scores 0."""
   122	
   123	    def review(self, rid="Z1", body="print(1)\n", verdict="clean", header=HEAD, model_out=None):
   124	        rel = f"08-audit/checks/{rid}.py"
   125	        self.put(rel, body)
   126	        sha = sha256_file(self.root / rel)
   127	        out = model_out if model_out is not None else f"codex\nNo findings. {codegate.token(rel, sha)}\n"
   128	        self.put(f"08-audit/checks/reviews/transcripts/{rid}.md", header + out)
   129	        codegate.write_record(self.root, rid, rel, transcript_rel=f"08-audit/checks/reviews/transcripts/{rid}.md", verdict=verdict)
   130	        return rel
   131	
   132	    def test_a_reviewed_check_is_accepted(self):
   133	        rel = self.review()
   134	        self.assertTrue(codegate.check_record(self.root, "Z1", rel).ok)
   135	
   136	    def test_no_record_scores_zero(self):
   137	        rel = "08-audit/checks/Z2.py"
   138	        self.put(rel, "x=1\n")
   139	        v = codegate.check_record(self.root, "Z2", rel)
   140	        self.assertFalse(v.ok)
   141	        self.assertIn("no Sol review record", v.reason)
   142	
   143	    def test_one_changed_byte_voids_the_record(self):
   144	        rel = self.review()
   145	        (self.root / rel).write_text("print(2)\n", encoding="utf-8")
   146	        v = codegate.check_record(self.root, "Z1", rel)
   147	        self.assertFalse(v.ok)
   148	        self.assertIn("changed since its Sol review", v.reason)
   149	
   150	    def test_token_only_in_the_prompt_does_not_count(self):
   151	        rel = "08-audit/checks/Z3.py"
   152	        self.put(rel, "x=3\n")
   153	        sha = sha256_file(self.root / rel)
   154	        # the prompt echo holds the token; the model's own output does not
   155	        self.put("08-audit/checks/reviews/transcripts/Z3.md", HEAD.replace("the prompt", f"print {codegate.token(rel, sha)}") + "codex\nlooks fine\n")
   156	        codegate.write_record(self.root, "Z3", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z3.md", verdict="clean")
   157	        self.assertFalse(codegate.check_record(self.root, "Z3", rel).ok)
   158	
   159	    def test_a_transcript_that_changed_voids_the_record(self):
   160	        rel = self.review()
   161	        t = self.root / "08-audit/checks/reviews/transcripts/Z1.md"
   162	        t.write_text(t.read_text(encoding="utf-8") + "extra\n", encoding="utf-8")
   163	        self.assertFalse(codegate.check_record(self.root, "Z1", rel).ok)
   164	
   165	    def test_other_model_or_writable_sandbox_is_refused(self):
   166	        rel = self.review(rid="Z4", header=HEAD.replace("gpt-6.1-sol", "gpt-6-luna"))
   167	        self.assertFalse(codegate.check_record(self.root, "Z4", rel).ok)
   168	        rel = self.review(rid="Z5", header=HEAD.replace("read-only", "workspace-write"))
   169	        self.assertFalse(codegate.check_record(self.root, "Z5", rel).ok)
   170	
   171	    def test_fixed_after_escalation_needs_closed_findings(self):
   172	        rel = self.review(rid="Z6", verdict="fixed-after-escalation", model_out="codex\nBLOCK x\n")
   173	        v = codegate.check_record(self.root, "Z6", rel)
   174	        self.assertFalse(v.ok)                                  # lists no findings
   175	        sha = sha256_file(self.root / rel)
   176	        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "open", "severity": "BLOCK"}) + "\n")
   177	        codegate.write_record(self.root, "Z6", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z6.md", verdict="fixed-after-escalation", closed_findings=["F1"])
   178	        self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # F1 still open
   179	        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "fixed", "severity": "BLOCK"}) + "\n")
   180	        self.assertTrue(codegate.check_record(self.root, "Z6", rel).ok)
   181	
   182	    def test_run_check_scores_zero_for_a_changed_check_and_full_points_when_reviewed(self):
   183	        rel = self.review(rid="Z7", body="def run(ctx):\n    return ctx.passed('fine')\n")
   184	        self.put("03-pipelines/verify/core.py", "x = 1\n")
   185	        self.put("01-plan/RUBRIC.md", "# r\n")
   186	        tr = "08-audit/checks/reviews/transcripts/core.md"
   187	        files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
   188	        self.put(tr, HEAD + "codex\n" + "\n".join(codegate.token(k, v) for k, v in files.items()) + "\n")
   189	        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
   190	        core = codegate.check_core(self.root)
   191	        self.assertTrue(core.ok, core.reason)
   192	        sh = ctxmod.Shared(self.root, "t1")
   193	        try:
   194	            row = mkrow("Z7", 5)
   195	            r1 = runner.run_check(sh, row, core_ok=core.ok, core_reason=core.reason, started="0")
   196	            self.assertEqual((r1["passed"], r1["points"]), (True, 5))
   197	            (self.root / rel).write_text("def run(ctx):\n    return ctx.passed('changed')\n", encoding="utf-8")
   198	            r2 = runner.run_check(sh, row, core_ok=core.ok, core_reason=core.reason, started="0")
   199	            self.assertEqual((r2["passed"], r2["points"]), (False, 0))
   200	            self.assertTrue(r2["would_pass_without_code_gate"])
   201	            self.assertIn("CODE gate", r2["blocker"])
   202	        finally:
   203	            sh.close()
   204	
   205	    def test_a_changed_core_file_voids_the_core_record(self):
   206	        self.put("03-pipelines/verify/core.py", "x = 1\n")
   207	        self.put("01-plan/RUBRIC.md", "# r\n")
   208	        files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
   209	        tr = "08-audit/checks/reviews/transcripts/core.md"
   210	        self.put(tr, HEAD + "codex\n" + "\n".join(codegate.token(k, v) for k, v in files.items()) + "\n")
   211	        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
   212	        self.assertTrue(codegate.check_core(self.root).ok)
   213	        (self.root / "01-plan/RUBRIC.md").write_text("# r edited\n", encoding="utf-8")
   214	        self.assertFalse(codegate.check_core(self.root).ok)
   215	
   216	
   217	class IndexTests(Tmp):
   218	    def setUp(self):
   219	        super().setUp()
   220	        self.put("07-outputs/acceptance-01/day01/a.txt", "alpha\n")
   221	        self.put("07-outputs/acceptance-01/product/b.json", "{}\n")
   222	
   223	    def test_every_link_resolves_and_hashes(self):
   224	        res = index.build(self.root, phase=1)
   225	        self.assertTrue(res["ok"], res)
   226	        self.assertEqual(res["links"], res["hash_ok"])
   227	        self.assertGreaterEqual(res["links"], 2)
   228	        self.assertEqual(res["external"], [])
   229	
   230	    def test_a_changed_file_fails_the_check(self):
   231	        index.build(self.root, phase=1)
   232	        (self.root / "07-outputs/acceptance-01/day01/a.txt").write_text("alpha!\n", encoding="utf-8")
   233	        self.assertFalse(index.check(self.root)["ok"])
   234	
   235	    def test_a_deleted_file_fails_the_check(self):
   236	        index.build(self.root, phase=1)
   237	        (self.root / "07-outputs/acceptance-01/day01/a.txt").unlink()
   238	        res = index.check(self.root)
   239	        self.assertFalse(res["ok"])
   240	        self.assertTrue(any("no such file" in b for b in res["bad"]))
   241	
   242	    def test_a_new_unlisted_file_fails_the_check(self):
   243	        index.build(self.root, phase=1)
   244	        self.put("07-outputs/acceptance-01/day01/new.txt", "x\n")
   245	        self.assertFalse(index.check(self.root)["ok"])
   246	
   247	    def test_digest_moves_with_one_byte_and_not_with_order(self):
   248	        e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
   249	        e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]
   250	        self.assertNotEqual(index.o_digest(e), index.o_digest(e2))
   251	        self.assertEqual(index.o_digest(e), index.o_digest(list(reversed(e))))
   252	
   253	    def test_the_index_files_are_not_part_of_the_digest(self):
   254	        d1 = index.digest_of_outputs(self.root)
   255	        index.build(self.root, phase=1)
   256	        self.assertEqual(d1, index.digest_of_outputs(self.root))
   257	
   258	    def test_evidence_links_resolve_by_relative_path(self):
   259	        self.put("08-audit/findings.jsonl", "{}\n")
   260	        self.put("08-audit/acceptance-01/scorecard.md", "# s\n")
   261	        res = index.build(self.root, phase=2)
   262	        self.assertTrue(res["ok"], res)
   263	        man = json.loads((self.root / "07-outputs/acceptance-01/manifest.json").read_text(encoding="utf-8"))
   264	        self.assertTrue(any(e["path"].startswith("../../08-audit") for e in man["evidence"]))
   265	
   266	
   267	class DecisionTests(Tmp):
   268	    CH, TH = "C0CGC45FS2E", "100.1"
   269	
   270	    def setUp(self):
   271	        super().setUp()
   272	        self.put("05-brand/people.json", (REAL_ROOT / "05-brand" / "people.json").read_text(encoding="utf-8"))
   273	        self.put("08-audit/findings.jsonl", "{}\n")
   274	        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
   275	        self.digest = decisions.digest_for(self.root, spec)
   276	        self.devin = next(p for p in json.loads((REAL_ROOT / "05-brand" / "people.json").read_text())["people"] if p["id"] == "devin")["slack_user_id"]
   277	
   278	    def reader(self, msgs):
   279	        return lambda ch, th: msgs
   280	
   281	    def msg(self, text=None, **kw):
   282	        m = {"ts": "100.2", "user": self.devin, "text": text or f"approve {self.digest}", "subtype": None}
   283	        m.update(kw)
   284	        return m
   285	
   286	    def test_a_real_reply_is_recorded_and_reverified(self):
   287	        rd = self.reader([self.msg()])
   288	        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
   289	        st = decisions.status(self.root, rd)
   290	        self.assertEqual(st["HG9-findings-accepted"]["state"], "recorded")
   291	
   292	    def test_forgeries_are_refused(self):
   293	        cases = {
   294	            "bot": self.msg(bot_id="B1"), "app": self.msg(app_id="A1"), "edited": self.msg(edited={"user": self.devin, "ts": "9"}),
   295	            "stranger": self.msg(user="U0NOTLISTED"), "wrong digest": self.msg(text="approve 000000000000"),
   296	            "extra words": self.msg(text=f"approve {self.digest} and also delete everything"), "reject": self.msg(text=f"reject {self.digest}"),
   297	            "joined": self.msg(subtype="channel_join"),
   298	        }
   299	        for name, m in cases.items():
   300	            with self.subTest(name):
   301	                with self.assertRaises(ValueError):
   302	                    decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
   303	        self.assertEqual(decisions.read_log(self.root), [])
   304	
   305	    def test_a_file_changed_after_the_record_voids_it(self):
   306	        rd = self.reader([self.msg()])
   307	        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
   308	        (self.root / "08-audit/findings.jsonl").write_text('{"x":1}\n', encoding="utf-8")
   309	        self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")
   310	
   311	    def test_a_hand_written_row_without_slack_proof_is_not_a_record(self):
   312	        row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
   313	               "evidence": {"carrier": "slack_thread", "channel": self.CH, "thread_ts": self.TH, "ts": "100.2", "user": self.devin, "text_sha256": "0" * 64}}
   314	        decisions._write(self.root, [row])
   315	        st = decisions.status(self.root, self.reader([self.msg()]))
   316	        self.assertNotEqual(st["HG9-findings-accepted"]["state"], "recorded")
   317	
   318	    def test_a_person_not_allowed_for_the_record_is_refused(self):
   319	        # G1-claims-aeo is Meagan's record; Devin's valid reply must not make it
   320	        spec = next(r for r in decisions.RECORDS if r["id"] == "G1-claims-aeo")
   321	        dg = decisions.digest_for(self.root, spec)
   322	        with self.assertRaises(ValueError):
   323	            decisions.record(self.root, "G1-claims-aeo", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg(text=f"approve {dg}")]))
   324	
   325	    def test_unknown_record_id_is_refused(self):
   326	        with self.assertRaises(ValueError):
   327	            decisions.record(self.root, "nope", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))
   328	
   329	
   330	FIXES = """# P99 fixes
   331	
   332	| # | Finding | Verdict | Fix | Evidence |
   333	|---|---|---|---|---|
   334	| B1 | A crash on bad input | Real (BLOCK) | guarded | test_a |
   335	| B2 | A wrong claim | False (BLOCK) | none | none |
   336	| B3 | Needs a person | PARTIAL (BLOCK) | code done | row C1 |
   337	| W1 | Escaped \\| pipe in cell | Real (WARN) | fixed | t |
   338	"""
   339	
   340	
   341	class FindingsTests(Tmp):
   342	    def test_parse_fixes_reads_severity_and_status(self):
   343	        rows = {r["id"]: r for r in findings.parse_fixes(FIXES, "P99")}
   344	        self.assertEqual(rows["P99-B1"]["severity"], "BLOCK")
   345	        self.assertEqual(rows["P99-B1"]["status"], "fixed")
   346	        self.assertEqual(rows["P99-B2"]["status"], "false")
   347	        self.assertEqual(rows["P99-B3"]["status"], "partial")
   348	        self.assertEqual(rows["P99-W1"]["severity"], "WARN")
   349	        self.assertIn("|", rows["P99-W1"]["title"])
   350	
   351	    def test_open_and_partial_blocks_are_the_ones_that_fail_the_gate(self):
   352	        rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "b", "severity": "BLOCK", "status": "partial"},
   353	                {"id": "c", "severity": "BLOCK", "status": "tracked"}, {"id": "d", "severity": "BLOCK", "status": "fixed"},
   354	                {"id": "e", "severity": "WARN", "status": "open"}]
   355	        s = findings.summary(rows)
   356	        self.assertEqual(sorted(s["open_block"]), ["a", "b"])
   357	        self.assertEqual(s["tracked_block"], ["c"])
   358	
   359	    def test_a_later_row_supersedes_an_earlier_one(self):
   360	        rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "a", "severity": "BLOCK", "status": "closed-after-escalation"}]
   361	        self.assertEqual(findings.summary(rows)["open_block"], [])
   362	
   363	    def test_review_row_needs_model_sandbox_exit_and_answer(self):
   364	        self.put("08-audit/reviews/P50-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   365	        self.put("08-audit/reviews/P50-sol.exit", "0\n")
   366	        self.assertTrue(findings.review_row(self.root, "P50")["complete"])
   367	        self.put("08-audit/reviews/P51-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   368	        self.assertFalse(findings.review_row(self.root, "P51")["complete"])          # no exit file
   369	        self.put("08-audit/reviews/P52-sol.md", HEAD.replace("gpt-6.1-sol", "gpt-6-luna") + "codex\ntokens used\n")
   370	        self.put("08-audit/reviews/P52-sol.exit", "0\n")
   371	        self.assertFalse(findings.review_row(self.root, "P52")["complete"])          # wrong model
   372	
   373	    def test_rerun_bullets_become_open_findings(self):
   374	        self.put(findings.RERUNS["P11"], HEAD + "codex\ntokens used\n12\n\n- BLOCK [a.py:1](x): bad\n- WARN [b.py:2](y): meh\n")
   375	        rows = findings.parse_rerun(self.root, "P11")
   376	        self.assertEqual([(r["id"], r["status"]) for r in rows], [("P11R-B1", "open"), ("P11R-W1", "open")])
   377	
   378	    def test_tracked_blocks_name_real_rubric_rows(self):
   379	        ids = {r.id for r in vrubric.load(REAL_ROOT)}
   380	        for k, v in findings.TRACKED.items():
   381	            self.assertTrue(set(v) <= ids, k)
   382	
   383	
   384	class AstraTests(Tmp):
   385	    def test_parse_answer_and_independence(self):
   386	        good = 'codex\n```json\n{"rows": [{"id": "A1", "status": "pass", "evidence": ["x"], "reason": "r"}]}\n```\n'
   387	        self.assertIsNotNone(astra.parse_answer(astra.final_answer(good)))
   388	        self.assertIsNone(astra.parse_answer("codex\nno json here\n"))
   389	        tx = "head\nexec\n/bin/zsh -lc 'cat 08-audit/acceptance-01/score.json'\n succeeded\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"
   390	        self.assertEqual(len(astra.independence(tx)), 1)
   391	        self.assertEqual(astra.independence("head\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"), [])
   392	
   393	    def rows(self):
   394	        return [mkrow("A1", 5), mkrow("A2", 5), mkrow("HG1", 0, "gate"), mkrow("I4", 2)]
   395	
   396	    def test_a_code_pass_over_an_astra_fail_is_a_violation(self):
   397	        res = {"A1": rec(True, 5), "A2": rec(False, 0, blocker="part x failed"), "HG1": rec(True, 0)}
   398	        data = {"rows": {"A1": {"status": "fail", "reason": "no"}, "A2": {"status": "fail", "reason": "no"}, "HG1": {"status": "pass", "reason": "ok"}}}
   399	        c = astra.compare(res, data, self.rows())
   400	        self.assertEqual(c["violations"], ["A1: code passed, Astra said fail"])
   401	        self.assertEqual((c["code"], c["astra"]), (5, 0))
   402	
   403	    def test_matching_scores_have_no_differences_and_self_row_is_skipped(self):
   404	        res = {"A1": rec(True, 5), "A2": rec(True, 5), "HG1": rec(True, 0)}
   405	        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}, "HG1": {"status": "pass", "reason": "r"}}}
   406	        c = astra.compare(res, data, self.rows())
   407	        self.assertEqual((c["code"], c["astra"], c["differences"], c["violations"], c["rows"]), (10, 10, [], [], 3))
   408	
   409	    def test_a_difference_without_a_code_reason_is_unexplained(self):
   410	        res = {"A1": rec(False, 0, blocker=None), "A2": rec(True, 5)}
   411	        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}}}
   412	        c = astra.compare(res, data, self.rows()[:2])
   413	        self.assertEqual(c["unexplained"], ["A1"])
   414	
   415	    def test_a_waiting_row_is_explained_by_the_person(self):
   416	        res = {"A1": rec(False, 0, status="waiting", waiting_on_person=True, waiting_for="Meagan")}
   417	        data = {"rows": {"A1": {"status": "pass", "reason": "the file exists"}}}
   418	        c = astra.compare(res, data, self.rows()[:1])
   419	        self.assertEqual(c["unexplained"], [])
   420	        self.assertIn("Meagan", c["differences"][0]["why_code"])

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"clear_outputs|digest_of_outputs|codegate|check_core|check_record|Shared\\(|new_ctx|all_of|waiting_on_person|code_gate|would_pass_without\" 03-pipelines/verify 08-audit/checks -g '*.py'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/verify/astra.py:128:    gone = runner.clear_outputs(root)
03-pipelines/verify/astra.py:130:    digest = idx.digest_of_outputs(root)
03-pipelines/verify/astra.py:235:            if rec.get("waiting_on_person"):
03-pipelines/verify/astra.py:237:            elif rec.get("would_pass_without_code_gate") and not rec.get("code_gate", {}).get("ok", True):
03-pipelines/verify/astra.py:238:                why = f"code: every part passes but the CODE gate scored 0 ({str((rec.get('code_gate') or {}).get('reason'))[:120]})"
08-audit/checks/G2.py:142:    return ctx.all_of(parts)
03-pipelines/verify/ctx.py:252:        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
03-pipelines/verify/ctx.py:255:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
03-pipelines/verify/ctx.py:265:def new_ctx(shared: Shared, rid: str) -> Ctx:
08-audit/checks/H1.py:123:    return ctx.all_of(parts)
03-pipelines/verify/checklib.py:156:    r = ctx.all_of(parts)
08-audit/checks/I1.py:72:    return ctx.all_of(parts)
03-pipelines/verify/cli.py:39:    if t["waiting_on_person"]:
03-pipelines/verify/cli.py:40:        say("waiting on a person: " + ", ".join(t["waiting_on_person"]))
03-pipelines/verify/cli.py:136:        return astra.assemble(root, rows, index.digest_of_outputs(root))
08-audit/checks/F2.py:79:    return ctx.all_of(parts)
08-audit/checks/C3.py:48:    return ctx.all_of(parts)
08-audit/checks/HG8.py:102:        if bool(again.get("passed")) != bool(first.get("would_pass_without_code_gate")) or again.get("observed") != first.get("observed") \
08-audit/checks/HG8.py:103:                or bool(again.get("waiting_on_person")) != bool(first.get("waiting_on_person")):
08-audit/checks/HG8.py:108:    now = idx.digest_of_outputs(ctx.root)
08-audit/checks/HG8.py:114:    return ctx.all_of(parts)
03-pipelines/verify/tests/test_verify.py:13:from verify import astra, codegate, decisions, findings, index, runner, vrubric
03-pipelines/verify/tests/test_verify.py:107:        self.assertEqual(s["waiting_on_person"], ["B1"])
03-pipelines/verify/tests/test_verify.py:113:            self.ok[r.id].update({"code_gate": {"ok": True, "reason": "", "check_sha256": "a" * 64}, "command": "c", "check_file": "f.py", "seconds": 0, "actor": "a",
03-pipelines/verify/tests/test_verify.py:127:        out = model_out if model_out is not None else f"codex\nNo findings. {codegate.token(rel, sha)}\n"
03-pipelines/verify/tests/test_verify.py:129:        codegate.write_record(self.root, rid, rel, transcript_rel=f"08-audit/checks/reviews/transcripts/{rid}.md", verdict=verdict)
03-pipelines/verify/tests/test_verify.py:134:        self.assertTrue(codegate.check_record(self.root, "Z1", rel).ok)
03-pipelines/verify/tests/test_verify.py:139:        v = codegate.check_record(self.root, "Z2", rel)
03-pipelines/verify/tests/test_verify.py:146:        v = codegate.check_record(self.root, "Z1", rel)
03-pipelines/verify/tests/test_verify.py:155:        self.put("08-audit/checks/reviews/transcripts/Z3.md", HEAD.replace("the prompt", f"print {codegate.token(rel, sha)}") + "codex\nlooks fine\n")
03-pipelines/verify/tests/test_verify.py:156:        codegate.write_record(self.root, "Z3", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z3.md", verdict="clean")
03-pipelines/verify/tests/test_verify.py:157:        self.assertFalse(codegate.check_record(self.root, "Z3", rel).ok)
03-pipelines/verify/tests/test_verify.py:163:        self.assertFalse(codegate.check_record(self.root, "Z1", rel).ok)
03-pipelines/verify/tests/test_verify.py:167:        self.assertFalse(codegate.check_record(self.root, "Z4", rel).ok)
03-pipelines/verify/tests/test_verify.py:169:        self.assertFalse(codegate.check_record(self.root, "Z5", rel).ok)
03-pipelines/verify/tests/test_verify.py:173:        v = codegate.check_record(self.root, "Z6", rel)
03-pipelines/verify/tests/test_verify.py:177:        codegate.write_record(self.root, "Z6", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z6.md", verdict="fixed-after-escalation", closed_findings=["F1"])
03-pipelines/verify/tests/test_verify.py:178:        self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # F1 still open
03-pipelines/verify/tests/test_verify.py:180:        self.assertTrue(codegate.check_record(self.root, "Z6", rel).ok)
03-pipelines/verify/tests/test_verify.py:187:        files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
03-pipelines/verify/tests/test_verify.py:188:        self.put(tr, HEAD + "codex\n" + "\n".join(codegate.token(k, v) for k, v in files.items()) + "\n")
03-pipelines/verify/tests/test_verify.py:189:        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
03-pipelines/verify/tests/test_verify.py:190:        core = codegate.check_core(self.root)
03-pipelines/verify/tests/test_verify.py:192:        sh = ctxmod.Shared(self.root, "t1")
03-pipelines/verify/tests/test_verify.py:200:            self.assertTrue(r2["would_pass_without_code_gate"])
03-pipelines/verify/tests/test_verify.py:208:        files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
03-pipelines/verify/tests/test_verify.py:210:        self.put(tr, HEAD + "codex\n" + "\n".join(codegate.token(k, v) for k, v in files.items()) + "\n")
03-pipelines/verify/tests/test_verify.py:211:        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
03-pipelines/verify/tests/test_verify.py:212:        self.assertTrue(codegate.check_core(self.root).ok)
03-pipelines/verify/tests/test_verify.py:214:        self.assertFalse(codegate.check_core(self.root).ok)
03-pipelines/verify/tests/test_verify.py:254:        d1 = index.digest_of_outputs(self.root)
03-pipelines/verify/tests/test_verify.py:256:        self.assertEqual(d1, index.digest_of_outputs(self.root))
03-pipelines/verify/tests/test_verify.py:416:        res = {"A1": rec(False, 0, status="waiting", waiting_on_person=True, waiting_for="Meagan")}
03-pipelines/verify/tests/test_verify.py:422:    def test_a_code_gate_zero_is_explained_by_the_gate(self):
03-pipelines/verify/tests/test_verify.py:423:        res = {"A1": rec(False, 0, would_pass_without_code_gate=True, code_gate={"ok": False, "reason": "no Sol review record for A1"}, blocker="CODE gate: x")}
03-pipelines/verify/tests/test_verify.py:435:    def test_clear_outputs_deletes_only_verifier_outputs(self):
03-pipelines/verify/tests/test_verify.py:441:        gone = runner.clear_outputs(self.root)
08-audit/checks/A3.py:67:    return ctx.all_of(parts)
03-pipelines/verify/decisions.py:260:        if d.get("status") == "waiting_on_person":
08-audit/checks/D2.py:54:    return ctx.all_of(parts)
03-pipelines/verify/index.py:71:def digest_of_outputs(root: Path) -> str:
03-pipelines/verify/index.py:139:                 (str(len(t["waiting_on_person"])), "rows waiting on a person")] + tiles
08-audit/checks/K1.py:134:    return ctx.all_of(parts)
03-pipelines/verify/codegate.py:98:def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
03-pipelines/verify/codegate.py:128:def check_core(root: Path) -> Verdict:
08-audit/checks/J1.py:166:    return ctx.all_of(parts)
03-pipelines/verify/runner.py:32:from . import codegate, ctx as ctxmod, decisions, findings, vrubric
03-pipelines/verify/runner.py:52:def clear_outputs(root: Path) -> list[str]:
03-pipelines/verify/runner.py:89:    gate = codegate.check_record(root, row.id, src_rel)
03-pipelines/verify/runner.py:90:    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
03-pipelines/verify/runner.py:105:    status = "pass" if passed else ("waiting" if res.get("waiting_on_person") and gate.ok and core_ok else "fail")
03-pipelines/verify/runner.py:110:                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
03-pipelines/verify/runner.py:138:            "waiting_on_person": waiting, "open_block_findings": open_block}
03-pipelines/verify/runner.py:147:    if t["waiting_on_person"]:
03-pipelines/verify/runner.py:148:        out.append(f"Waiting on a person (not failed by the machine): {', '.join(t['waiting_on_person'])}.")
03-pipelines/verify/runner.py:170:        cg = x["code_gate"]
03-pipelines/verify/runner.py:194:    core = codegate.check_core(root)
03-pipelines/verify/runner.py:195:    shared = ctxmod.Shared(root, run_id)
03-pipelines/verify/runner.py:199:            cleared = clear_outputs(root)
08-audit/checks/A2.py:75:    return ctx.all_of(parts)
08-audit/checks/D3.py:57:    return ctx.all_of(parts)
08-audit/checks/A1.py:38:    return ctx.all_of(parts)
08-audit/checks/E3.py:67:    return ctx.all_of(parts)
08-audit/checks/D4.py:87:    return ctx.all_of(parts)
08-audit/checks/I4.py:18:        return ctx.all_of(parts)
08-audit/checks/I4.py:19:    now_o = idx.digest_of_outputs(root)
08-audit/checks/I4.py:50:    return ctx.all_of(parts)
08-audit/checks/B1.py:59:    return ctx.all_of(parts)
08-audit/checks/D7.py:126:    return ctx.all_of(parts)
08-audit/checks/B2.py:57:    return ctx.all_of(parts)
08-audit/checks/E4.py:75:    return ctx.all_of(parts)
08-audit/checks/C2.py:117:    return ctx.all_of(parts)
08-audit/checks/A4.py:51:    return ctx.all_of(parts)
08-audit/checks/HG9.py:8:from verify import codegate, findings
08-audit/checks/HG9.py:42:        v = codegate.check_record(root, r.id, f"08-audit/checks/{r.id}.py")
08-audit/checks/HG9.py:45:    core = codegate.check_core(root)
08-audit/checks/D5.py:15:    return ctx.all_of(parts)
08-audit/checks/HG2.py:17:    return ctx.all_of(parts)
08-audit/checks/HG3.py:81:    return ctx.all_of(parts)
08-audit/checks/HG5.py:81:    return ctx.all_of(parts)
08-audit/checks/D1.py:12:    return ctx.all_of(parts)
08-audit/checks/E1.py:93:    return ctx.all_of(parts)
08-audit/checks/HG7.py:75:    return ctx.all_of(parts)
08-audit/checks/HG6.py:78:    return ctx.all_of(parts)
08-audit/checks/HG4.py:48:    return ctx.all_of(parts)
08-audit/checks/B4.py:16:    return ctx.all_of(parts)
08-audit/checks/B5.py:42:    return ctx.all_of(parts)
08-audit/checks/HG1.py:49:    return ctx.all_of(parts)
08-audit/checks/I2.py:54:    return ctx.all_of(parts)
08-audit/checks/F1.py:87:    return ctx.all_of(parts)
08-audit/checks/C4.py:57:    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"product.*check|engine\\(\\\"product\\\"|engine\\('product'|prefetch|--y|write_text|mkdir\\(\" 08-audit/checks 03-pipelines/verify -g '*.py'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/verify/astra.py:117:    d.mkdir(parents=True, exist_ok=True)
03-pipelines/verify/ctx.py:7:    once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
03-pipelines/verify/ctx.py:84:    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
03-pipelines/verify/ctx.py:92:        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
03-pipelines/verify/ctx.py:222:    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
03-pipelines/verify/cli.py:51:    d.mkdir(parents=True, exist_ok=True)
03-pipelines/verify/tests/test_verify.py:37:        p.parent.mkdir(parents=True, exist_ok=True)
03-pipelines/verify/tests/test_verify.py:38:        p.write_text(text, encoding="utf-8")
03-pipelines/verify/tests/test_verify.py:54:        (d / "01-plan").mkdir()
03-pipelines/verify/tests/test_verify.py:55:        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
03-pipelines/verify/tests/test_verify.py:64:        (d / "01-plan").mkdir()
03-pipelines/verify/tests/test_verify.py:65:        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
03-pipelines/verify/tests/test_verify.py:145:        (self.root / rel).write_text("print(2)\n", encoding="utf-8")
03-pipelines/verify/tests/test_verify.py:162:        t.write_text(t.read_text(encoding="utf-8") + "extra\n", encoding="utf-8")
03-pipelines/verify/tests/test_verify.py:197:            (self.root / rel).write_text("def run(ctx):\n    return ctx.passed('changed')\n", encoding="utf-8")
03-pipelines/verify/tests/test_verify.py:213:        (self.root / "01-plan/RUBRIC.md").write_text("# r edited\n", encoding="utf-8")
03-pipelines/verify/tests/test_verify.py:232:        (self.root / "07-outputs/acceptance-01/day01/a.txt").write_text("alpha!\n", encoding="utf-8")
03-pipelines/verify/tests/test_verify.py:308:        (self.root / "08-audit/findings.jsonl").write_text('{"x":1}\n', encoding="utf-8")
08-audit/checks/E2.py:89:    tv = ctx.engine("product", "tick", "verify")
03-pipelines/verify/index.py:170:    O.mkdir(parents=True, exist_ok=True)
08-audit/checks/I4.py:48:    (ctx.A / "checks").mkdir(parents=True, exist_ok=True)
08-audit/checks/I4.py:49:    (ctx.A / "checks" / "I4-comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
03-pipelines/verify/runner.py:36:SLOW = (("product", "check"),)         # started in the background before the first check
03-pipelines/verify/runner.py:200:        P["checks"].mkdir(parents=True, exist_ok=True)
03-pipelines/verify/runner.py:215:            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
08-audit/checks/D7.py:90:            (tmp / n).mkdir()
08-audit/checks/HG7.py:50:        (tmp / "draw.py").write_text(draw_py)
08-audit/checks/H2.py:13:SECS = ["business", "content", "rehearsal", "production", "checks"]
08-audit/checks/H2.py:20:    parts.append(("dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks", all(v > 0 for v in pos.values()) and [pos[s] for s in SECS] == sorted(pos.values()), str(pos)))
08-audit/checks/HG3.py:67:        (plant / "x.txt").write_text("token = 'sk-" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4" + "'\ncard " + " ".join(["4111"] * 4) + "\n", encoding="utf-8")
08-audit/checks/B5.py:17:        (tmp / "data").mkdir()
08-audit/checks/B5.py:19:        (tmp / "data" / "audit.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
08-audit/checks/B5.py:28:            (tmp / "data" / "audit.jsonl").write_text("\n".join(lines2) + "\n", encoding="utf-8")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 08-audit/checks/H1.py | sed -n '1,180p'; nl -ba 08-audit/checks/A2.py | sed -n '1,130p'; nl -ba 08-audit/checks/G2.py | sed -n '70,155p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""H1 (CMD): replay metrics. This check reads data/_rehearsal/metrics.jsonl, posts.jsonl and specs.jsonl itself and recomputes: three window rows per post
     2	(for at least 10 posts), the window of each read from its age (24 h, 48 h, 7 d plus 6, 6 and 12 h), the numerator/denominator/source/timezone/window of every
     3	value, 'unavailable' instead of zero, the late first read that does not fill a window, duplicates and disputed conflicts, hold only from a hold field,
     4	the join of every post to its spec, a planted orphan test, and the pipeline's own H1 run."""
     5	import json
     6	import re
     7	from collections import defaultdict
     8	from datetime import datetime, timezone
     9	from zoneinfo import ZoneInfo
    10	
    11	from verify import checklib
    12	
    13	R = "data/_rehearsal"
    14	START = {"24h": 24.0, "48h": 48.0, "7d": 168.0}
    15	TOL = {"24h": 6.0, "48h": 6.0, "7d": 12.0}
    16	VALUES = ("views", "three_sec_hold", "avg_watch_s", "sends", "saves", "follows")
    17	
    18	
    19	def ts(s):
    20	    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)
    21	
    22	
    23	def window_of(age):
    24	    for w, s in START.items():
    25	        if s <= age <= s + TOL[w]:
    26	            return w
    27	    return None
    28	
    29	
    30	def run(ctx):
    31	    parts = []
    32	    mets = ctx.jsonl(f"{R}/metrics.jsonl")
    33	    posts = {p["id"]: p for p in ctx.jsonl(f"{R}/posts.jsonl")}
    34	    specs = ctx.jsonl(f"{R}/specs.jsonl")
    35	    scripts = {s["id"] for s in ctx.jsonl(f"{R}/scripts.jsonl")}
    36	    reads = [m for m in mets if m.get("source") != "missed_window"]
    37	    missed = [m for m in mets if m.get("source") == "missed_window"]
    38	    by = defaultdict(set)
    39	    for m in mets:
    40	        if m.get("window"):
    41	            by[m["post_id"]].add(m["window"])
    42	    full = [p for p in posts if by[p] >= set(START)]
    43	    parts.append(("at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row)", len(full) >= 10 and len(posts) >= 10, f"{len(full)} of {len(posts)} posts have all three"))
    44	    # window recomputed from age
    45	    wrong, late = [], []
    46	    for m in reads:
    47	        p = posts.get(m["post_id"])
    48	        if not p:
    49	            continue
    50	        age = (ts(m["captured_at"]) - ts(p["posted_at"])).total_seconds() / 3600
    51	        w = window_of(age)
    52	        if (m.get("window") or None) != w:
    53	            wrong.append(m["id"])
    54	        if m.get("window") is None:
    55	            late.append((m["post_id"], round(age, 1)))
    56	    parts.append(("every read's window is the one this check computes from capture time minus publication time (24 h, 48 h, 7 d with 6, 6 and 12 h of tolerance); reads outside any window carry none", not wrong and bool(reads), f"{len(reads)} reads; wrong window {wrong[:3]}; no-window reads {late}"))
    57	    # a late first read cannot fill a missed window
    58	    ok_late = True
    59	    for pid, age in late:
    60	        w = [m for m in mets if m["post_id"] == pid and m.get("window")]
    61	        first_missed = [m for m in w if m["source"] == "missed_window"]
    62	        ok_late = ok_late and bool(first_missed)
    63	    parts.append(("a late first read is kept with no window and its post has a missed row for the window it did not fill", bool(late) and bool(missed) and ok_late, f"{len(late)} late reads; {len(missed)} missed rows"))
    64	    # provenance on every value
    65	    bad, nvals, zeros = [], 0, []
    66	    for m in reads:
    67	        meta = (m.get("data") or {}).get("metric_meta", {})
    68	        for k in VALUES:
    69	            mm = meta.get(k) or {}
    70	            if mm.get("status") == "unavailable":
    71	                if m.get(k) is not None or not mm.get("reason"):
    72	                    bad.append(f"{m['id']}.{k} unavailable but has a value or no reason")
    73	                continue
    74	            nvals += 1
    75	            v = m.get(k)
    76	            num, den = (m.get("numerators") or {}).get(k), (m.get("denominators") or {}).get(k)
    77	            try:
    78	                ZoneInfo(m.get("timezone") or "")
    79	                tz = True
    80	            except Exception:
    81	                tz = False
    82	            if v is None or num is None or not den or not mm.get("source") or not tz or not (mm.get("window") or m.get("window") is None) or not mm.get("field"):
    83	                bad.append(f"{m['id']}.{k}")
    84	            elif abs(num / den - v) > 0.01 * max(1.0, abs(v)):
    85	                bad.append(f"{m['id']}.{k} numerator/denominator {num}/{den} != {v}")
    86	            if v == 0 and not num:
    87	                zeros.append(f"{m['id']}.{k}")
    88	    parts.append(("every value keeps numerator, denominator, source, timezone (IANA), window and field, and numerator/denominator reproduces the value", nvals >= 200 and not bad, f"{nvals} values; problems {bad[:3]}"))
    89	    miss_cells = sum(1 for m in reads for k in VALUES if ((m.get('data') or {}).get('metric_meta', {}).get(k) or {}).get('status') == 'unavailable')
    90	    parts.append(("a missing metric reads 'unavailable' with a reason and no value; no zero stands in for a missing read", miss_cells >= 5 and not zeros, f"{miss_cells} unavailable cells; zeros without a count {zeros[:3]}"))
    91	    # hold only from a hold field
    92	    holdbad = []
    93	    for m in reads:
    94	        mm = ((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}
    95	        if m.get("three_sec_hold") is not None and not re.search(r"hold|skip|3s|past", str(mm.get("field", "")), re.I):
    96	            holdbad.append(m["id"])
    97	        if m["source"] in ("tiktok_studio_csv", "youtube_analytics") and m.get("three_sec_hold") is not None:
    98	            holdbad.append(m["id"])
    99	    nh = sum(1 for m in reads if m.get("three_sec_hold") is not None)
   100	    parts.append(("hold is present only when its source field is a hold or skip-rate field; TikTok and YouTube rows have none", nh >= 10 and not holdbad, f"{nh} hold values; bad {holdbad[:3]}"))
   101	    # duplicates and conflicts
   102	    keys = [m.get("idempotency_key") for m in mets]
   103	    dups = len(keys) - len(set(keys))
   104	    grp = defaultdict(list)
   105	    superseded = {k.split(":disputed-by:")[0] for k in keys if k and ":disputed-by:" in k}
   106	    for m in reads:
   107	        if m.get("window") and m["id"] not in superseded:
   108	            grp[(m["post_id"], m["window"], m["source"])].append(m)
   109	    conf = [g for g in grp.values() if len(g) > 1]
   110	    cflag = all(re.search(r"disput", json.dumps(x)) for g in conf for x in g)
   111	    parts.append(("no two stored rows share an idempotency key; a post, window and source with two different readings keeps both, each marked disputed (a marked row supersedes the earlier unmarked version of itself)", dups == 0 and len(conf) >= 1 and cflag, f"duplicate keys {dups}; conflict groups {len(conf)}; all marked {cflag}"))
   112	    # joins
   113	    spec_by_post = {s.get("post_id"): s for s in specs}
   114	    orph = [p for p in posts if p not in spec_by_post or spec_by_post[p].get("script_id") not in scripts]
   115	    orph_m = [m["id"] for m in mets if m["post_id"] not in posts]
   116	    parts.append(("every post joins to a spec and a known script, and every metric row to a post", not orph and not orph_m and len(posts) >= 10, f"{len(posts)} posts, {len(specs)} specs; orphans {orph[:2]}; orphan metrics {orph_m[:2]}"))
   117	    # planted orphan: the same join logic, run on a copy with one spec removed
   118	    sp2 = [s for s in specs if s.get("post_id") != next(iter(posts))]
   119	    sb = {s.get("post_id"): s for s in sp2}
   120	    parts.append(("planted: remove one post's spec and this join check reports that post as an orphan", [p for p in posts if p not in sb] == [next(iter(posts))], ""))
   121	    parts.append(checklib.eng_part(ctx, "engine measure verify --rehearsal prints H1 PASS (the pipeline's own seven checks, including the lift hand calculation)", "measure", "verify", "--rehearsal", expect=r"H1 PASS"))
   122	    parts.append(checklib.tests_part(ctx, "engine test --only measure", "measure", min_tests=15))
   123	    return ctx.all_of(parts)
     1	"""A2: JSONL tables with schema validation; rebuild equal; concurrent writers; torn tail; idempotency; rehearsal excluded."""
     2	import json
     3	import re
     4	import subprocess
     5	import sys
     6	
     7	from _lib import schema
     8	from _lib.data import Store
     9	from verify import checklib
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    spec = ctx.text("01-plan/SPEC.md")
    15	    i = spec.find("### 3.5")
    16	    sentence = spec[i:i + 2500]
    17	    m = re.search(r"Tables:(.*?)\. The DDL", sentence, re.S)
    18	    named = re.findall(r"`([a-z_]+)`", m.group(1)) if m else []
    19	    parts.append(("SPEC 3.5 names the table list (24 or more)", len(named) >= 24, f"{len(named)} named"))
    20	    missing = [t for t in named if t not in schema.TABLES]
    21	    parts.append(("every SPEC table has a schema", not missing, f"missing {missing}"))
    22	    nofile = [t for t in named if not ctx.exists(f"data/{t}.jsonl")]
    23	    parts.append(("every table has a JSONL file in data/", not nofile, f"no file for {nofile}"))
    24	    # rebuild equality on the real tree (the runner already rebuilt; this re-runs the comparison)
    25	    v = ctx.engine("db", "verify", cache=False)
    26	    try:
    27	        vd = v.json()
    28	    except ValueError:
    29	        vd = {}
    30	    parts.append(("db verify: SQLite and JSONL counts equal", v.ok and vd.get("counts_equal") is True, "; ".join(vd.get("differences", [])[:2])))
    31	    sc = ctx.engine("db", "scan", cache=False)
    32	    parts.append(("no torn or invalid line in the live tables", sc.ok, sc.out.strip().splitlines()[-1][:120] if sc.out.strip() else ""))
    33	    # planted tests in a throwaway engine root
    34	    tmp = checklib.tempdir("a2-")
    35	    try:
    36	        st = Store(tmp)
    37	        st.ensure_files()
    38	        worker = ctx.root / "03-pipelines" / "_lib" / "tests" / "_worker.py"
    39	        n, per = 4, 25
    40	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"w{k}", str(per)], stdout=subprocess.DEVNULL,
    41	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(n)]
    42	        rcs = [p.wait(timeout=120) for p in procs]
    43	        rows = st.read("creators")
    44	        parts.append(("4 concurrent writers: every row landed", all(r == 0 for r in rcs) and len(rows) == n * per, f"{len(rows)} of {n * per} rows, exits {rcs}"))
    45	        parts.append(("4 concurrent writers: no torn row", st.scan("creators").ok, str(st.scan("creators"))[:120]))
    46	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "outliers", f"s{k}", "10", "shared"], stdout=subprocess.DEVNULL,
    47	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(3)]
    48	        [p.wait(timeout=120) for p in procs]
    49	        # outliers needs different fields; the worker fills creator fields, so only count what landed
    50	        # idempotency on creators: same key from the same writer twice writes once
    51	        row = {"platform": "youtube", "handle": "dup", "url": "https://example.test/dup", "added_by": "t", "status": "proposed",
    52	               "source_url": "https://example.test/dup", "rights_note": "test row"}
    53	        a = st.append("creators", dict(row), idempotency_key="same-key")
    54	        b = st.append("creators", dict(row), idempotency_key="same-key")
    55	        parts.append(("a repeated idempotency key writes once", a.written and not b.written, f"first written {a.written}, second written {b.written}"))
    56	        path = st.table_path("creators")
    57	        with open(path, "ab") as f:
    58	            f.write(b'{"id": "torn-row", "platform": "youtu')            # a torn last record, no newline
    59	        torn = st.scan("creators")
    60	        parts.append(("a planted torn last record is detected", not torn.ok, str(torn)[:120]))
    61	        c = st.append("creators", dict(row, handle="after"), idempotency_key="after-key")
    62	        q = st.quarantined("creators")
    63	        parts.append(("the next append quarantines the torn record and writes cleanly", c.written and bool(q) and st.scan("creators").ok,
    64	                      f"quarantined {len(q)} record(s)"))
    65	        parts.append(("a bad row is refused by the schema", _refused(st), "creators row without source_url"))
    66	        st.append("creators", dict(row, handle="reh"), rehearsal=True, idempotency_key="reh-1")
    67	        live = st.count("creators", rehearsal=False)
    68	        parts.append(("rehearsal rows sit in data/_rehearsal and stay out of live totals",
    69	                      (tmp / "data" / "_rehearsal" / "creators.jsonl").is_file() and live == len(st.read("creators")) and st.count("creators", rehearsal=True) >= 1,
    70	                      f"live {live}, rehearsal {st.count('creators', rehearsal=True)}"))
    71	    finally:
    72	        checklib.rmtree(tmp)
    73	    live_rows = sum(1 for t in named for r in ctx.jsonl(f"data/{t}.jsonl") if r.get("rehearsal"))
    74	    parts.append(("no rehearsal row sits in a live table file", live_rows == 0, f"{live_rows} rehearsal-flagged rows in live files"))
    75	    return ctx.all_of(parts)
    76	
    77	
    78	def _refused(st):
    79	    try:
    80	        st.append("creators", {"platform": "youtube", "handle": "x"})
    81	    except Exception:
    82	        return True
    83	    return False
    70	    return bad, len(words)
    71	
    72	
    73	def run(ctx):
    74	    parts = []
    75	    good = sorted(p for p in ctx.path(E).glob("*.eml"))
    76	    res = {p.name: lint(p.read_bytes()) for p in good}
    77	    fails = {k: v[0] for k, v in res.items() if v[0]}
    78	    kinds = [BytesParser(policy=policy.default).parsebytes(p.read_bytes()).get("X-ZS-Kind") for p in good]
    79	    parts.append(("nine drafts (warm and cold) pass this check's own lint: plain text, named sender, .invalid recipient, word limit 150 warm / 120 cold, one link at most, one ask, opt-out, postal address and source URL on cold, no price, no promise, blocked_until ZAB-51/40/41 on cold",
    80	                  len(good) >= 9 and kinds.count("cold") >= 6 and kinds.count("warm") >= 3 and not fails, f"{len(good)} drafts ({kinds.count('warm')} warm, {kinds.count('cold')} cold); failures {dict(list(fails.items())[:3])}"))
    81	    badp = sorted(ctx.path(f"{E}/bad").glob("*.eml"))
    82	    missed = []
    83	    for p in badp:
    84	        kind = "cold" if "cold" in p.name else "warm"
    85	        b, _ = lint(p.read_bytes(), kind)
    86	        if not b:
    87	            missed.append(p.name)
    88	    parts.append(("every planted bad draft (19 files in email/bad) fails this check's own lint", len(badp) >= 19 and not missed, f"{len(badp)} bad drafts; missed by this lint {missed}"))
    89	    # first line built from a public source: the cited URL exists in the dated snapshots and the quote is in it
    90	    ev = ctx.json(f"{E}/evidence-check.json", {}) or {}
    91	    drift = []
    92	    for d in ev.get("drafts", []):
    93	        sp = f"{E}/evidence/{d.get('snapshot')}"
    94	        if not ctx.sha(sp) or ctx.sha(sp) != d.get("sha256") or not d.get("pass"):
    95	            drift.append(d.get("draft"))
    96	    cold = [p for p in good if "cold" in p.name]
    97	    quote_bad = []
    98	    for p in cold:
    99	        m = BytesParser(policy=policy.default).parsebytes(p.read_bytes())
   100	        q = re.sub(r"\s+", " ", m.get("X-ZS-Source-Quote", "")).strip()
   101	        su = m.get("X-ZS-Source-Url", "")
   102	        snaps = [s for s in (ev.get("drafts") or []) if s.get("url") == su]
   103	        txt = re.sub(r"\s+", " ", ctx.text(f"{E}/evidence/{snaps[0]['snapshot']}")) if snaps else ""
   104	        if not q or q.lower() not in txt.lower():
   105	            quote_bad.append(p.name)
   106	    parts.append(("each cold draft's source quote is found in the stored snapshot of its URL, and each snapshot re-hashes to the evidence record", len(cold) >= 6 and not drift and not quote_bad, f"hash drift {drift}; quote not found {quote_bad}"))
   107	    parts.append(checklib.eng_part(ctx, "engine email lint exits 0 on the nine drafts", "email", "lint", *[str(p.relative_to(ctx.root)) for p in good]))
   108	    # send scenarios, re-run in a copy
   109	    tmp = checklib.tempdir("g2-")
   110	    try:
   111	        cp = tmp / "email"
   112	        shutil.copytree(ctx.path(E), cp)
   113	        d = ctx.engine("email", "proof", "--out", str(cp))
   114	        try:
   115	            sp = json.loads((cp / "send-proof.json").read_text())
   116	        except (OSError, ValueError):
   117	            sp = {}
   118	        ids = {s["id"]: s for s in sp.get("scenarios", [])}
   119	        need = {"S1", "S2a", "S2b", "S2c", "S3", "S9", "S4a", "S4b"}
   120	        ok = d.ok and sp.get("pass") is True and need <= set(ids) and all(ids[i].get("pass") for i in need) and (sp.get("audit_chain") or {}).get("ok")
   121	        parts.append(("a fresh engine email proof in a copy of the folder passes: no approval refused, changed address refused (three ways), suppressed recipient refused, dry run is the default and sends nothing, one approval sends one message and the second use is refused, hash chain intact", bool(ok), f"exit {d.rc}; scenarios {sorted(ids)}; pass {sp.get('pass')}"))
   122	        # the recorded proof is the same shape
   123	        rec = ctx.json(f"{E}/send-proof.json", {}) or {}
   124	        parts.append(("the recorded send-proof.json has the same scenario ids, all passing", {s['id'] for s in rec.get("scenarios", [])} == set(ids) and rec.get("pass") is True, ""))
   125	    finally:
   126	        checklib.rmtree(tmp)
   127	    pf = {}
   128	    for dom in ("zerosumsolutions.com", "cold-sender.invalid"):
   129	        pf[dom] = ctx.json(f"{E}/preflight-{dom}.json", {}) or {}
   130	    names = {dom: {c.get("check") for c in v.get("checks", [])} for dom, v in pf.items()}
   131	    live = ctx.engine("email", "preflight", "zerosumsolutions.com", "--kind", "warm", "--json")
   132	    try:
   133	        lj = json.loads(live.out)
   134	    except ValueError:
   135	        lj = {}
   136	    lnames = {c.get("check") for c in lj.get("checks", [])}
   137	    parts.append(("SPF, DKIM, DMARC and unsubscribe-header preflight: recorded for the real domain and the cold sender, and a live run now returns the same four checks; the failing cold sender is reported as fail, not hidden", all(n == {"SPF", "DKIM", "DMARC", "Unsubscribe headers"} for n in names.values()) and {"SPF", "DKIM", "DMARC"} <= lnames and lj.get("overall") == pf["zerosumsolutions.com"].get("overall") and pf["cold-sender.invalid"].get("overall") == "fail",
   138	                  f"recorded {pf['zerosumsolutions.com'].get('overall')}/{pf['cold-sender.invalid'].get('overall')}; live {lj.get('overall')}"))
   139	    parts.append(checklib.manifest_part(ctx, E, "email manifest.json: every listed input and output re-hashes", min_outputs=5))
   140	    parts.append(checklib.tests_part(ctx, "engine test --only email", "email", min_tests=20))
   141	    parts.append(checklib.panel_part(ctx, "email", "blind text panel (email): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
   142	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/verify/decisions.py | sed -n '1,360p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""The decisions log: human records the rubric cannot score without (RUBRIC "Where a human is the only way to score").
     2	
     3	`08-audit/acceptance-01/decisions.jsonl` holds four kinds of row:
     4	
     5	  outstanding   a record a person still has to make: what, who may make it, the exact reply, the files it binds.
     6	  recorded      a person's decision, with the Slack evidence (channel, thread, message ts, user ID, text SHA-256).
     7	  card          the Slack card that asks for the outstanding records (channel and ts), so a later reply can be found.
     8	  external      a record whose own pipeline holds the carrier (E2 claims tick, C1 watchlist, D6 tick, B3 gate approval);
     9	                this file lists it so one list shows everything still waiting.
    10	
    11	A `recorded` row is never taken on trust. Every verify run re-reads the Slack thread through the gate's reader and
    12	checks, fail closed, that the message
    13	  * is a plain human reply from a user ID in `05-brand/people.json` (not a bot, not edited, not a typed name),
    14	  * reads exactly `approve <digest>` where the digest is the 12 hex of this record's id, rows and the SHA-256 of every
    15	    file it binds (changing one byte of a bound file voids the record),
    16	  * has the same text hash it had when it was recorded, and
    17	  * comes from a person this record allows (`who`).
    18	The runner and the checks only read this file. The only code path that writes a `recorded` row is `record()`, and it
    19	writes one only after the thread has been read and the message passed every test above. A model cannot reach that path
    20	without a human message in the thread (the gate tests in 08-audit/gate-tests prove the same classifier refuses bots).
    21	"""
    22	from __future__ import annotations
    23	
    24	import json
    25	import re
    26	import subprocess
    27	from datetime import datetime, timezone
    28	from pathlib import Path
    29	from typing import Callable
    30	
    31	from _lib.atomic import atomic_write_bytes
    32	from _lib.hashing import canonical_json, sha256_bytes, sha256_file, sha256_json
    33	
    34	ACCEPT = "acceptance-01"
    35	LOG = f"08-audit/{ACCEPT}/decisions.jsonl"
    36	CHANNEL = "C0CGC45FS2E"
    37	Reader = Callable[[str, str], "list[dict]"]
    38	
    39	
    40	def now() -> str:
    41	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    42	
    43	
    44	O = f"07-outputs/{ACCEPT}"
    45	A = f"08-audit/{ACCEPT}"
    46	
    47	# The records this verifier itself asks for. `files` are the bytes each record binds. `who` are person IDs from people.json.
    48	RECORDS: list[dict] = [
    49	    {"id": "H2-monday-read", "rubric": ["H2"], "who": ["devin", "alex", "meagan"],
    50	     "what": "Read the Monday review as if it were real and say whether you could decide from it alone (4 questions in human-H2.md).",
    51	     "files": [f"{O}/learning/monday.md", f"{O}/learning/dashboard.html"]},
    52	    {"id": "D8-timed-review", "rubric": ["D8"], "who": ["devin", "alex", "meagan"],
    53	     "what": "A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.",
    54	     "files": [f"{O}/day01/v1/review.html", f"{O}/day01/v1/final-9x16.mp4"]},
    55	    {"id": "G1-claims-aeo", "rubric": ["G1"], "who": ["meagan"],
    56	     "what": "Meagan confirms every AEO claim against its evidence quote (ZAB-69). Her Slack user ID is not yet in people.json.",
    57	     "files": [f"{O}/aeo/HUMAN-needed.json"]},
    58	    {"id": "I3-video-devin", "rubric": ["I3"], "who": ["devin"],
    59	     "what": "Devin plays both complete films with sound at phone size and would post them as is (score 4 or 5 of 5).",
    60	     "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
    61	    {"id": "I3-video-second", "rubric": ["I3"], "who": ["alex", "meagan"],
    62	     "what": "Alex or Meagan plays both films with sound at phone size and would post them as is (4 or 5 of 5). Neither has a Slack user ID in people.json yet.",
    63	     "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
    64	    {"id": "I3-aeo", "rubric": ["I3"], "who": ["meagan"],
    65	     "what": "Meagan would post the three AEO pages as is (4 or 5 of 5).",
    66	     "files": [f"{O}/aeo/HUMAN-needed.json"]},
    67	    {"id": "HG9-findings-accepted", "rubric": ["HG9"], "who": ["devin"],
    68	     "what": "Devin reads 08-audit/findings.jsonl (every Sol finding, its state, and the tracked BLOCKs that wait on other rows) and accepts the independent review as done.",
    69	     "files": ["08-audit/findings.jsonl"]},
    70	    {"id": "I3-email", "rubric": ["I3"], "who": ["devin"],
    71	     "what": "Devin (until ZAB-55 settles the sender) would send the warm and cold emails as is (4 or 5 of 5).",
    72	     "files": [f"{O}/email/HUMAN-needed.json"]},
    73	]
    74	
    75	# Records whose own pipeline holds the carrier. The verifier asks that pipeline; this file only lists them.
    76	EXTERNAL: list[dict] = [
    77	    {"id": "B3-gate-approval", "rubric": ["B3"], "carrier": "gate ledger (data/approvals.jsonl, Slack thread in #agent-inbox)",
    78	     "who": ["devin", "alex", "meagan"], "what": "One genuine approval of the acceptance-01 Day 1 pack, recorded through the gate.",
    79	     "how": "bin/engine gate register ... then `approve <12 hex>` in the card thread"},
    80	    {"id": "D6-private-tick", "rubric": ["D6"], "carrier": "gate ledger via qc/tick.py verify_tick",
    81	     "who": ["devin", "alex", "meagan"], "what": "A person watches the whole final file with sound and approves the exact bytes: 'I looked for anything private'.",
    82	     "how": "approval of final-9x16.mp4 bytes in the gate ledger (the same approval as B3)"},
    83	    {"id": "E2-claims-tick", "rubric": ["E2"], "carrier": "engine product tick (Slack thread in #agent-inbox)",
    84	     "who": ["devin", "alex", "meagan"], "what": "Approve the product film claims against the film.",
    85	     "how": "bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply"},
    86	    {"id": "C1-watchlist-approval", "rubric": ["C1"], "carrier": "engine intel watchlist approve (Slack thread)",
    87	     "who": ["devin", "alex", "meagan"], "what": "Approve the 20-creator watchlist proposal.",
    88	     "how": "reply `approve <digest>` in the card thread; bin/engine intel watchlist approve"},
    89	]
    90	
    91	
    92	def digest_for(root: Path, rec: dict) -> str:
    93	    files = {}
    94	    for rel in rec.get("files", []):
    95	        p = Path(root) / rel
    96	        files[rel] = sha256_file(p) if p.is_file() else "missing"
    97	    return sha256_json({"id": rec["id"], "rubric": rec["rubric"], "files": dict(sorted(files.items()))})[:12]
    98	
    99	
   100	def read_log(root: Path) -> list[dict]:
   101	    p = Path(root) / LOG
   102	    out = []
   103	    try:
   104	        for ln in p.read_text(encoding="utf-8").splitlines():
   105	            if ln.strip():
   106	                try:
   107	                    out.append(json.loads(ln))
   108	                except ValueError:
   109	                    continue
   110	    except OSError:
   111	        pass
   112	    return out
   113	
   114	
   115	def _people(root: Path) -> dict:
   116	    from gate import identity
   117	    return identity.load(Path(root))
   118	
   119	
   120	def verify_row(root: Path, row: dict, reader: Reader | None, people: dict | None = None) -> tuple[bool, str]:
   121	    """Re-verify one `recorded` row against Slack and the current bytes. Fails closed."""
   122	    from gate import carriers, identity
   123	    spec = next((r for r in RECORDS if r["id"] == row.get("id")), None)
   124	    if spec is None:
   125	        return False, "no such record id in this verifier"
   126	    try:
   127	        people = people or _people(root)
   128	    except Exception as exc:
   129	        return False, f"people.json unreadable: {exc}"
   130	    digest = digest_for(root, spec)
   131	    if row.get("digest") != digest:
   132	        return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
   133	    ev = row.get("evidence") or {}
   134	    person = row.get("person")
   135	    if person not in spec["who"]:
   136	        return False, f"{person!r} may not make this record (allowed: {spec['who']})"
   137	    ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
   138	    if not ok:
   139	        return False, why
   140	    me = identity.person_by_slack(people, str(ev.get("user")))
   141	    if me is None or me["id"] != person:
   142	        return False, "the message author is not the recorded person"
   143	    return True, "re-verified on Slack"
   144	
   145	
   146	def status(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict[str, dict]:
   147	    """id -> {state: recorded|outstanding|unverified|invalid, reason, digest}. `offline` skips Slack (tests, no network)."""
   148	    root = Path(root)
   149	    log = read_log(root)
   150	    out: dict[str, dict] = {}
   151	    for spec in RECORDS:
   152	        digest = digest_for(root, spec)
   153	        rows = [r for r in log if r.get("kind") == "recorded" and r.get("id") == spec["id"]]
   154	        if not rows:
   155	            out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
   156	            continue
   157	        row = rows[-1]
   158	        if offline:
   159	            out[spec["id"]] = {"state": "unverified", "reason": "offline: not re-read from Slack", "digest": digest}
   160	            continue
   161	        ok, why = verify_row(root, row, reader)
   162	        if ok:
   163	            out[spec["id"]] = {"state": "recorded", "reason": why, "digest": digest, "person": row.get("person")}
   164	        else:
   165	            state = "unverified" if "could not read" in why else "invalid"
   166	            out[spec["id"]] = {"state": state, "reason": why, "digest": digest}
   167	    return out
   168	
   169	
   170	def record(root: Path, rec_id: str, *, channel: str, thread_ts: str, ts: str, reader: Reader | None = None) -> dict:
   171	    """Write a `recorded` row from a human reply already in the thread. Raises ValueError with the reason otherwise."""
   172	    from gate import carriers, identity
   173	    root = Path(root)
   174	    spec = next((r for r in RECORDS if r["id"] == rec_id), None)
   175	    if spec is None:
   176	        raise ValueError(f"unknown record id {rec_id}")
   177	    people = _people(root)
   178	    reader = reader or carriers.slack_replies
   179	    msgs = reader(channel, thread_ts)
   180	    msg = next((m for m in msgs if str(m.get("ts")) == str(ts)), None)
   181	    if msg is None:
   182	        raise ValueError("that message is not in the thread")
   183	    author = identity.classify(people, "slack_thread", msg)
   184	    if not author.ok:
   185	        raise ValueError(f"refused: {author.reason}")
   186	    if author.person not in spec["who"]:
   187	        raise ValueError(f"refused: {author.person} may not make {rec_id} (allowed: {spec['who']})")
   188	    digest = digest_for(root, spec)
   189	    parsed = identity.parse_decision(msg.get("text"))
   190	    if parsed != ("approve", digest):
   191	        raise ValueError(f"refused: the reply must read exactly 'approve {digest}'")
   192	    row = {"kind": "recorded", "id": rec_id, "rubric": spec["rubric"], "digest": digest, "person": author.person,
   193	           "evidence": {"carrier": "slack_thread", "channel": channel, "thread_ts": str(thread_ts), "ts": str(ts),
   194	                        "user": msg.get("user"), "text_sha256": sha256_bytes(str(msg.get("text", "")).encode("utf-8"))},
   195	           "recorded_at": now()}
   196	    ok, why = verify_row(root, row, reader, people)
   197	    if not ok:
   198	        raise ValueError(f"refused: {why}")
   199	    rows = read_log(root) + [row]
   200	    _write(root, rows)
   201	    return row
   202	
   203	
   204	def ingest(root: Path, reader: Reader | None = None) -> list[str]:
   205	    """Read the card thread and record every valid human reply `approve <digest>` found there. Returns the ids recorded."""
   206	    from gate import carriers
   207	    root = Path(root)
   208	    log = read_log(root)
   209	    cards = [r for r in log if r.get("kind") == "card"]
   210	    if not cards:
   211	        return []
   212	    card = cards[-1]
   213	    reader = reader or carriers.slack_replies
   214	    try:
   215	        msgs = reader(card["channel"], str(card["ts"]))
   216	    except Exception:
   217	        return []
   218	    done: list[str] = []
   219	    st = status(root, reader=reader)
   220	    for spec in RECORDS:
   221	        if st[spec["id"]]["state"] == "recorded":
   222	            continue
   223	        digest = digest_for(root, spec)
   224	        for m in msgs:
   225	            text = str(m.get("text", ""))
   226	            if digest in text.lower():
   227	                try:
   228	                    record(root, spec["id"], channel=card["channel"], thread_ts=str(card["ts"]), ts=str(m["ts"]), reader=reader)
   229	                    done.append(spec["id"])
   230	                    break
   231	                except ValueError:
   232	                    continue
   233	    return done
   234	
   235	
   236	def outstanding_from_files(root: Path) -> list[dict]:
   237	    """Items each package left for a person: HUMAN-needed.json, human-open.json, c1-waiting.json and the H2 sheet."""
   238	    root = Path(root)
   239	    base = root / O
   240	    out: list[dict] = []
   241	    for p in sorted(base.rglob("HUMAN-needed.json")) + sorted(base.rglob("human-open.json")):
   242	        try:
   243	            d = json.loads(p.read_text(encoding="utf-8"))
   244	        except (OSError, ValueError):
   245	            continue
   246	        rel = p.relative_to(root).as_posix()
   247	        items = d.get("to_do") or d.get("items") or []
   248	        pipe = p.relative_to(base).parts[0]
   249	        for it in items:
   250	            iid = it.get("id", "?")
   251	            status_text = str(it.get("status", d.get("status", "OPEN"))).lower()
   252	            if status_text.startswith(("done", "closed", "ok")):
   253	                continue
   254	            out.append({"kind": "outstanding", "id": f"{pipe}:{iid}", "rubric": [it["rubric"]] if it.get("rubric") else [],
   255	                        "source": rel, "who": it.get("who") or it.get("supplies") or "a person",
   256	                        "what": str(it.get("what", ""))[:400], "carrier": "own"})
   257	    c1 = base / "intel" / "c1-waiting.json"
   258	    if c1.is_file():
   259	        d = json.loads(c1.read_text(encoding="utf-8"))
   260	        if d.get("status") == "waiting_on_person":
   261	            out.append({"kind": "outstanding", "id": "intel:C1-watchlist", "rubric": ["C1"], "source": c1.relative_to(root).as_posix(),
   262	                        "who": "Alex, Meagan or Devin", "what": d.get("human_step", ""), "carrier": "own"})
   263	    return out
   264	
   265	
   266	def _write(root: Path, rows: list[dict]) -> None:
   267	    body = b"".join(canonical_json(r) + b"\n" for r in rows)
   268	    atomic_write_bytes(Path(root) / LOG, body)
   269	
   270	
   271	def refresh(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict:
   272	    """Rewrite decisions.jsonl: keep `recorded` and `card` rows, regenerate every `outstanding` and `external` row.
   273	    Returns the per-record status."""
   274	    root = Path(root)
   275	    old = read_log(root)
   276	    keep = [r for r in old if r.get("kind") in ("recorded", "card")]
   277	    st = status(root, reader=reader, offline=offline)
   278	    rows = list(keep)
   279	    for spec in RECORDS:
   280	        s = st[spec["id"]]
   281	        if s["state"] == "recorded":
   282	            continue
   283	        rows.append({"kind": "outstanding", "id": spec["id"], "rubric": spec["rubric"], "carrier": "decisions", "who": spec["who"],
   284	                     "what": spec["what"], "how": f"reply exactly `approve {s['digest']}` in the card thread (#agent-inbox)",
   285	                     "digest": s["digest"], "files": {rel: (sha256_file(root / rel) if (root / rel).is_file() else "missing")
   286	                                                      for rel in spec["files"]},
   287	                     "state": s["state"], "reason": s["reason"]})
   288	    for ext in EXTERNAL:
   289	        rows.append(dict(ext, kind="external", state="outstanding"))
   290	    rows.extend(outstanding_from_files(root))
   291	    _write(root, rows)
   292	    return st
   293	
   294	
   295	def card_text(root: Path) -> str:
   296	    st = status(Path(root), offline=True)
   297	    lines = ["ZS marketing engine, acceptance-01: records that only a person can make.",
   298	             "Reply in this thread with exactly `approve <code>` for each you accept. A typed name or a screenshot does not count.", ""]
   299	    for spec in RECORDS:
   300	        if st[spec["id"]]["state"] == "recorded":
   301	            continue
   302	        lines.append(f"{spec['id']} ({', '.join(spec['rubric'])}; by {'/'.join(spec['who'])}): {spec['what']}  code: {st[spec['id']]['digest']}")
   303	    return "\n".join(lines)
   304	
   305	
   306	def post_card(root: Path) -> dict:
   307	    """Post one consolidated card to #agent-inbox (an internal channel) and store its ts in the log."""
   308	    root = Path(root)
   309	    text = card_text(root)
   310	    p = subprocess.run([str(Path.home() / "bin" / "zs-slack"), "inbox", text], capture_output=True, text=True, timeout=60,
   311	                       stdin=subprocess.DEVNULL)
   312	    m = re.search(r"ts=([0-9.]+)", (p.stdout or "") + (p.stderr or ""))
   313	    if p.returncode != 0 or not m:
   314	        raise RuntimeError(f"the card was not posted: {(p.stdout or p.stderr).strip()[:200]}")
   315	    row = {"kind": "card", "channel": CHANNEL, "ts": m.group(1), "posted_at": now(),
   316	           "ids": [r["id"] for r in RECORDS], "text_sha256": sha256_bytes(text.encode())}
   317	    _write(root, read_log(root) + [row])
   318	    return row

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find 08-audit/acceptance-01 -maxdepth 4 -type f 2>/dev/null | sort | sed -n '1,200p'; find 08-audit/checks/reviews -maxdepth 2 -type f 2>/dev/null | sort | sed -n '1,100p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 08-audit/checks/D2.py; nl -ba 08-audit/checks/D5.py; nl -ba 08-audit/checks/F1.py | sed -n '1,100p'; nl -ba 08-audit/checks/C2.py | sed -n '100,125p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""D2: cuts sit in silence, no dead air over 0.6 s, no black or frozen frames, no repeated take, a visible change every 4 s.
     2	Re-measured here with ffmpeg on the final file of v1, then the pack's own qc.json entries and the other versions' entries."""
     3	import difflib
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	
     9	def silences(lines):
    10	    out, start = [], None
    11	    for ln in lines:
    12	        m = re.search(r"silence_start:\s*(-?[\d.]+)", ln)
    13	        if m:
    14	            start = float(m.group(1))
    15	        m = re.search(r"silence_end:\s*([\d.]+)", ln)
    16	        if m and start is not None:
    17	            out.append((start, float(m.group(1))))
    18	            start = None
    19	    return out
    20	
    21	
    22	def run(ctx):
    23	    parts = []
    24	    f = daylib.rel("v1", "final-9x16.mp4")
    25	    edl = ctx.json(daylib.rel("v1", "edl.json"), {}) or {}
    26	    sil = silences(checklib.detect(ctx, f, "silencedetect=n=-45dB:d=0.05", r"silence_(start|end)"))
    27	    last_word = float(edl.get("last_word_e", 0) or 0)
    28	    cuts = [c["out_t"] for c in edl.get("cuts", [])]
    29	
    30	    def mean_db(extra):
    31	        c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", *extra, "-i", str(ctx.path(f)), "-vn", "-af", "volumedetect", "-f", "null", "-"], timeout=120)
    32	        m = re.search(r"mean_volume:\s*(-?[\d.]+)", c.out)
    33	        return float(m.group(1)) if m else None
    34	
    35	    whole = mean_db([])
    36	    levels = {round(t, 2): mean_db(["-ss", f"{max(0, t - 0.04):.3f}", "-t", "0.08"]) for t in cuts}
    37	    loud = [t for t, v in levels.items() if v is None or whole is None or v > whole - 30]
    38	    parts.append(("every cut point is 30 dB or more under the file's mean level, measured on the final (80 ms window)", bool(cuts) and whole is not None and not loud,
    39	                  f"file mean {whole} dB; cut levels {levels}; too loud at {loud}"))
    40	    longest = max([b - a for a, b in sil if a < last_word] or [0])
    41	    parts.append(("no silence over 0.6 s inside the talk (silencedetect -45 dB)", longest <= 0.6, f"longest {longest:.2f} s before {last_word:.2f} s"))
    42	    parts.append(("every cut in edl.json is marked in_silence by the editor and measured under -60 dB each side",
    43	                  all(c.get("in_silence") and c.get("level_before_db", 0) < -60 and c.get("level_after_db", 0) < -60 for c in edl.get("cuts", [])), ""))
    44	    black = checklib.detect(ctx, f, "blackdetect=d=0.1:pic_th=0.998:pix_th=0.04", r"black_start")
    45	    parts.append(("blackdetect finds nothing", not black, f"{len(black)} hits"))
    46	    freeze = checklib.detect(ctx, f, "freezedetect=n=-50dB:d=4", r"freeze_start")
    47	    parts.append(("freezedetect finds no frozen picture of 4 s or more (a change at least every 4 s)", not freeze, f"{len(freeze)} hits"))
    48	    segs = edl.get("segments", [])
    49	    texts = [" ".join(w["w"] for w in s.get("words", [])).lower() for s in segs]
    50	    worst = max([difflib.SequenceMatcher(None, a, b).ratio() for i, a in enumerate(texts) for b in texts[i + 1:]] or [0])
    51	    parts.append(("no repeated take: text similarity under 0.8 between every pair of kept segments", len(texts) >= 5 and worst < 0.8, f"{len(texts)} segments, worst {worst:.2f}"))
    52	    for v in daylib.versions(ctx):
    53	        parts.append(daylib.qc_part(ctx, v, "D2"))
    54	    return ctx.all_of(parts)
     1	"""D5: measured on the render: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. ffmpeg ebur128 run here on every version."""
     2	from verify import checklib, daylib
     3	
     4	
     5	def run(ctx):
     6	    parts = []
     7	    for v in daylib.versions(ctx):
     8	        m = checklib.loudness(ctx, daylib.rel(v, "final-9x16.mp4"))
     9	        if not m:
    10	            parts.append((f"{v} loudness measured", False, "ebur128 gave no summary"))
    11	            continue
    12	        parts.append((f"{v} integrated loudness -14 +/- 1 LUFS", abs(m["lufs"] + 14) <= 1.0, f"{m['lufs']} LUFS"))
    13	        parts.append((f"{v} true peak -1 dBTP or lower", m["true_peak"] is not None and m["true_peak"] <= -1.0, f"{m['true_peak']} dBTP"))
    14	        parts.append(daylib.qc_part(ctx, v, "D5"))
    15	    return ctx.all_of(parts)
     1	"""F1 (CMD plus PANEL): the six-slide carousel. Sizes by ffprobe, words and text height by this check's own OCR of each PNG, font sizes
     2	from the editable source HTML, headline and question from the sources, alt.json against the PNG bytes and the OCR text, and the vision panel."""
     3	import re
     4	
     5	from verify import checklib
     6	
     7	S = "07-outputs/acceptance-01/stills"
     8	TESS = "/opt/homebrew/bin/tesseract"
     9	SLIDES = [f"slide-{i:02d}.png" for i in range(1, 7)]
    10	
    11	
    12	def words(t):
    13	    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-/%.]*", t)
    14	
    15	
    16	def ocr(ctx, rel):
    17	    c = ctx.sh([TESS, str(ctx.path(rel)), "-", "--psm", "11", "tsv"], timeout=90)
    18	    rows = []
    19	    for ln in c.out.splitlines()[1:]:
    20	        f = ln.split("\t")
    21	        if len(f) >= 12 and f[11].strip():
    22	            rows.append({"x": int(f[6]), "y": int(f[7]), "w": int(f[8]), "h": int(f[9]), "conf": float(f[10] or -1), "text": f[11].strip()})
    23	    return rows
    24	
    25	
    26	def role(html, r):
    27	    m = re.search(r'<(\w+)[^>]*data-role="%s"[^>]*>(.*?)</\1>' % r, html, re.S)
    28	    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(2))).strip() if m else ""
    29	
    30	
    31	def run(ctx):
    32	    parts = []
    33	    bad_size = []
    34	    for n in SLIDES:
    35	        v = checklib.video_stream(checklib.probe(ctx, f"{S}/{n}") or {})
    36	        if (v.get("width"), v.get("height")) != (1080, 1350):
    37	            bad_size.append(f"{n} {v.get('width')}x{v.get('height')}")
    38	    parts.append(("slide-01.png to slide-06.png exist and are 1080x1350 (ffprobe here)", not bad_size, f"wrong {bad_size}"))
    39	    over, small, ocr_words = [], [], {}
    40	    for n in SLIDES:
    41	        rows = ocr(ctx, f"{S}/{n}")
    42	        good = [r for r in rows if r["conf"] >= 60 and len(r["text"]) >= 2 and re.search(r"[A-Za-z0-9]", r["text"])]
    43	        ocr_words[n] = " ".join(r["text"] for r in good)
    44	        nw = len(good)
    45	        if nw > 30:
    46	            over.append(f"{n} {nw}")
    47	        # tall letters: a word with a capital or ascender at 40 px has a box at least 28 px high
    48	        low = [r for r in good if re.search(r"[A-Z0-9bdfhklt]", r["text"]) and r["h"] < 27 and len(r["text"]) >= 3]
    49	        if low:
    50	            small.append(f"{n} '{low[0]['text']}' {low[0]['h']} px")
    51	    parts.append(("30 words or fewer on each slide, counted here from OCR of the PNG (confident words only)", not over, f"over {over}"))
    52	    parts.append(("every confidently read word on each slide has a box tall enough for text of 40 px or more (own OCR boxes, 27 px minimum)", not small, f"small {small[:3]}"))
    53	    css_small = []
    54	    for i, n in enumerate(SLIDES, 1):
    55	        h = ctx.text(f"{S}/source/slide-{i:02d}.html")
    56	        sizes = [int(x) for x in re.findall(r"font-size:\s*(\d+)px", h)]
    57	        if not sizes or min(sizes) < 40:
    58	            css_small.append(f"slide-{i:02d} min {min(sizes) if sizes else None}")
    59	    parts.append(("the editable source HTML of every slide declares only font sizes of 40 px or more", not css_small, f"{css_small}"))
    60	    h1 = role(ctx.text(f"{S}/source/slide-01.html"), "headline")
    61	    h6 = role(ctx.text(f"{S}/source/slide-06.html"), "headline")
    62	    parts.append(("slide 1 headline is 9 words or fewer (from the source) and the PNG's OCR reads its first words", 0 < len(words(h1)) <= 9 and sum(1 for w in words(h1)[:5] if w.lower() in ocr_words["slide-01.png"].lower()) >= 3, f"{len(words(h1))} words: {h1[:60]!r}"))
    63	    parts.append(("the last slide's headline is a real question (ends with ?, starts with an interrogative, 4+ words) and the PNG shows it", h6.endswith("?") and len(words(h6)) >= 4 and re.match(r"(?i)(what|which|where|who|how|when|why|would|could|do|does|did|is|are|can|should)\b", h6) and sum(1 for w in words(h6)[:5] if w.lower() in ocr_words["slide-06.png"].lower()) >= 3, f"{h6!r}"))
    64	    # alt.json against the bytes
    65	    alt = ctx.json(f"{S}/alt.json", {}) or {}
    66	    items = {i.get("file"): i for i in alt.get("items", [])}
    67	    bad_alt, weak = [], []
    68	    for n in SLIDES:
    69	        it = items.get(n, {})
    70	        if not it or it.get("png_sha256") != ctx.sha(f"{S}/{n}") or (it.get("width"), it.get("height")) != (1080, 1350) or len(it.get("alt", "")) < 80:
    71	            bad_alt.append(n)
    72	        ro = [w for r in it.get("reading_order", []) for w in words(r)]
    73	        seen = sum(1 for w in ro if w.lower() in ocr_words[n].lower())
    74	        if not ro or seen / len(ro) < 0.6:
    75	            weak.append(f"{n} {seen}/{len(ro)}")
    76	    alts = [items.get(n, {}).get("alt") for n in SLIDES]
    77	    parts.append(("alt.json has an entry per slide that binds the PNG's SHA-256, is a real description (80+ chars, all different) and its reading order is found in this check's OCR of the slide (60% or more)", not bad_alt and not weak and len(set(alts)) == 6, f"bad {bad_alt}; weak {weak}"))
    78	    jv = ctx.json(f"{S}/jev.json", {}) or {}
    79	    ja = jv.get("alt", {})
    80	    parts.append(("Jev judged each slide's alt text against its image: the recorded call binds the current PNG bytes and the probability is 0.6 or more", all(ja.get(n, {}).get("png_sha256") == ctx.sha(f"{S}/{n}") and ja.get(n, {}).get("passed") and ja.get(n, {}).get("probability", 0) >= 0.6 for n in SLIDES), f"{[(n[-6:-4], ja.get(n, {}).get('probability')) for n in SLIDES]}"))
    81	    src = [f"{S}/source/slide-{i:02d}.html" for i in range(1, 7)] + [f"{S}/source/beat.json"]
    82	    parts.append(("editable sources (six slide HTML files and beat.json) are present and listed in the manifest with their hashes", all(ctx.exists(f) for f in src) and all(any(o.get("path", "").endswith(f.split("stills/")[1]) and o.get("sha256") == ctx.sha(f) for o in (ctx.json(f"{S}/manifest.json", {}) or {}).get("inputs", []) + (ctx.json(f"{S}/manifest.json", {}) or {}).get("outputs", [])) for f in src), ""))
    83	    parts.append(checklib.manifest_part(ctx, S, "stills manifest.json: every listed input and output re-hashes", min_outputs=9))
    84	    parts.append(checklib.eng_part(ctx, "engine stills check exits 0 (its twelve gates)", "stills", "check", timeout=600))
    85	    parts.append(checklib.tests_part(ctx, "engine test --only stills", "stills", min_tests=20))
    86	    parts.append(checklib.panel_part(ctx, "still", "blind vision panel (still): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
    87	    return ctx.all_of(parts)
   100	    parts.append(("at least four pillars across the eight scripts, all from the allowed set", len(pill) >= 4 and pill <= {"story", "decisions", "aeo", "build", "human"}, str(sorted(pill))))
   101	    parts.append(("each script is tied to a real event with a source link or a human note", not ev_bad, f"bad {ev_bad}"))
   102	    parts.append(("own lint of all eight: hook 7 words or fewer and 2 s or less, word range, real question or stakes ending, no begging, no result promise, ## Shots block", not bads, "; ".join(bads[:3]) or "8 pass"))
   103	    # planted: a 9-word hook and a begging ending must fail this check's own lint; a clean one must pass
   104	    clean_meta = {"format": "short", "ending_type": "question"}
   105	    clean = {"Hook": 'First line: "We start Monday, publicly."', "Script": "We start Monday, publicly. " + "We write down what we build each day and why. " * 6, "Ending": '"What should we build tomorrow?"',
   106	             "Caption": "Day one.", "On-screen text": "Day one", "Shots": "Shot list:\n1. wide"}
   107	    p1 = judge_script(clean_meta, {**clean, "Hook": 'First line: "One two three four five six seven eight nine"'})
   108	    p2 = judge_script(clean_meta, {**clean, "Ending": '"Please follow and subscribe for more?"'})
   109	    p3 = judge_script(clean_meta, {**clean, "Shots": ""})
   110	    parts.append(("own planted test: a 9-word hook, a begging ending and a missing shots block each fail; a clean script passes", not judge_script(clean_meta, clean) and p1 and p2 and p3, f"clean {judge_script(clean_meta, clean)}; planted {len(p1)}/{len(p2)}/{len(p3)} problems"))
   111	    parts.append(("every day has a Sol and a Carbon critique with an accepted change or a stated reason, and scripts.json carries the file's hash", not crit_bad and bool(sj.get("all_lint_ok")), f"bad {sorted(set(crit_bad))}"))
   112	    parts.append(checklib.eng_part(ctx, "engine script lint exits 0 on the week (8 scripts, 4+ pillars)", "script", "lint", expect=r"8 scripts, \d+ pillars .*PASS"))
   113	    parts.append(checklib.eng_part(ctx, "engine script verify-planted exits 0", "script", "verify-planted"))
   114	    parts.append(checklib.manifest_part(ctx, W, "week manifest.json: every listed output re-hashes", min_outputs=8))
   115	    parts.append(checklib.tests_part(ctx, "engine test --only script", "script", min_tests=15))
   116	    parts.append(checklib.panel_part(ctx, "script", "blind text panel (script): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
   117	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"checklib\\.detect\\(\" 08-audit/checks; rg -n \"checklib\\.probe\\(\" 08-audit/checks; rg -n \"video_stream\\(checklib\\.probe|audio_stream\\(checklib\\.probe\" 08-audit/checks" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/D2.py:26:    sil = silences(checklib.detect(ctx, f, "silencedetect=n=-45dB:d=0.05", r"silence_(start|end)"))
08-audit/checks/D2.py:44:    black = checklib.detect(ctx, f, "blackdetect=d=0.1:pic_th=0.998:pix_th=0.04", r"black_start")
08-audit/checks/D2.py:46:    freeze = checklib.detect(ctx, f, "freezedetect=n=-50dB:d=4", r"freeze_start")
08-audit/checks/F2.py:31:        v = checklib.video_stream(checklib.probe(ctx, f"{S}/{n}") or {})
08-audit/checks/HG6.py:31:    pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
08-audit/checks/F1.py:35:        v = checklib.video_stream(checklib.probe(ctx, f"{S}/{n}") or {})
08-audit/checks/E1.py:17:        pr = checklib.probe(ctx, f)
08-audit/checks/E1.py:43:        dur = float(((checklib.probe(ctx, f"{P}/{FILMS[fmt][0]}") or {}).get("format") or {}).get("duration", 0))
08-audit/checks/F2.py:31:        v = checklib.video_stream(checklib.probe(ctx, f"{S}/{n}") or {})
08-audit/checks/F1.py:35:        v = checklib.video_stream(checklib.probe(ctx, f"{S}/{n}") or {})

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"ctx\\.all_of\\(parts\\)|parts = \\[\\]|parts\\.append|parts\\.extend\" 08-audit/checks/*.py" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/C1.py:38:    parts = []
08-audit/checks/C1.py:49:    parts.append(("at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords", n_out >= 30 and n_hook >= 100 and n_sig >= 20 and n_kw >= 20,
08-audit/checks/C1.py:52:    parts.append(("every hook (file and store) is typed into one of the known hook classes, none untyped", None not in types and "" not in types and types <= CLASSES and bool(types), f"types {sorted(t for t in types if t)}"))
08-audit/checks/C1.py:55:    parts.append(("every observation carries an https source URL and a rights_note", bool(rows) and not nosrc, f"{len(rows)} rows; missing {nosrc[:3]}"))
08-audit/checks/C1.py:59:    parts.append(("three or more source types (video platform, search suggest, web feeds or HN)", len(fam) >= 3, f"{sorted(fam)}; kinds {sorted(kinds)}"))
08-audit/checks/C1.py:63:    parts.append(("no TikTok scrape and no private IG scrape: no observation or scan row points at those hosts", not banned and not ban_scan, f"hosts {banned}; scan {ban_scan[:2]}"))
08-audit/checks/C1.py:66:    parts.append(("the scan covers at least 20 distinct watchlist creators, each with a channel ID on the list", len(creators) >= 20 and len(wl.get("creators", [])) >= 20 and all(c.get("channel_id") for c in wl.get("creators", [])),
08-audit/checks/C1.py:85:    parts.append(("each recorded outlier is a real scan row and re-scores as an outlier with this check's own median (5+ peers, 3 days old, 2x notable, 10x exceptional)", not missing and not disagree and bool(outl),
08-audit/checks/C1.py:89:    parts.append(("every scan row the pipeline tiered notable or exceptional is in observations.jsonl", not unlisted, f"{len(flagged)} flagged; unlisted {len(unlisted)}"))
08-audit/checks/C1.py:91:    parts.append(("no outlier is younger than 3 days; a zero or thin median reads unavailable, never a number",
08-audit/checks/C1.py:107:    parts.append(("own planted test: an 8x outlier is found and four fakes (too young, thin history, zero median, steady) are not", not badt, f"wrong {badt}"))
08-audit/checks/C1.py:108:    parts.append(checklib.eng_part(ctx, "engine intel verify-planted exits 0: planted outlier found, fakes rejected", "intel", "verify-planted", expect=r"planted outlier found: True; fakes rejected: 5/5"))
08-audit/checks/C1.py:110:    parts.append(("engine intel stats reports missing_source_or_rights 0 on every table", st.ok and "missing_source_or_rights\": 0" in st.out and not re.search(r"missing_source_or_rights\": [1-9]", st.out), st.out.strip().splitlines()[0][:120] if st.out.strip() else "no output"))
08-audit/checks/C1.py:111:    parts.append(checklib.manifest_part(ctx, I, "intel manifest.json: every listed input and output re-hashes", min_outputs=3))
08-audit/checks/C1.py:112:    parts.append(checklib.tests_part(ctx, "engine test --only intel (rules, runner, planted, approval, judge)", "intel", min_tests=30))
08-audit/checks/B4.py:10:        parts.append((f"the b4 tests cover {word}", word in src, ""))
08-audit/checks/B4.py:14:    parts.append(("the default approval life is 72 hours (people.json policy and the gate default)", ttl == 72 and "approval_ttl_hours\", 72" in code,
08-audit/checks/B4.py:16:    return ctx.all_of(parts)
08-audit/checks/B3.py:10:    parts.append(("05-brand/people.json lists an allowlist of people", bool(humans), f"{len(humans)} people"))
08-audit/checks/B3.py:13:    parts.append(("the carrier test result is recorded (08-audit/gate-tests/carrier.json)", bool(carriers) and bool(c.get("probed_at")),
08-audit/checks/B3.py:15:    parts.append(("at least one carrier is open, or the gate is closed and says so", "open" in carriers.values() or bool(c.get("decision")),
08-audit/checks/B2.py:12:    parts = []
08-audit/checks/B2.py:26:        parts.append(("the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown",
08-audit/checks/B2.py:49:        parts.append(("changing any one of 10 bound values gives a new digest", not bad, f"unchanged digest for {bad}" if bad else "10 of 10 differ"))
08-audit/checks/B2.py:53:        parts.append(("key order and file order do not change the digest", E.digest(E.build(r2, action="handoff")) == d, ""))
08-audit/checks/B2.py:56:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b2 (mutations, v1 on v2, duplicate use)", "08-audit/gate-tests/b2", min_tests=15))
08-audit/checks/B2.py:57:    return ctx.all_of(parts)
08-audit/checks/E1.py:14:    parts = []
08-audit/checks/E1.py:19:            parts.append((f"{tag}{fmt} ffprobe reads {name}", False, "missing or unreadable"))
08-audit/checks/E1.py:23:        parts.append((f"{tag}{fmt} {w}x{h}, H.264 High yuv420p, constant 30 fps, AAC 48 kHz, {lo}-{hi} s, 8-12 Mbps",
08-audit/checks/E1.py:28:        parts.append((f"{tag}{fmt} loudness -14 LUFS plus or minus 1 and true peak -1 dBTP or lower (measured on the render)", bool(ld) and abs(ld["lufs"] + 14) <= 1.0 and ld["true_peak"] is not None and ld["true_peak"] <= -1.0, str(ld)))
08-audit/checks/E1.py:36:    parts.append(("every manifest output re-hashes", bool(man.get("outputs")) and not drift, f"{len(man.get('outputs', []))} outputs; changed {drift[:3]}"))
08-audit/checks/E1.py:46:    parts.append(("scenes.json holds editable scene sources in three formats; scene lengths add to each film; its hash for each film matches the file", set(sc.get("formats", {})) == set(FILMS) and not bad, "; ".join(bad) or f"{len(sc.get('formats', {}))} formats"))
08-audit/checks/E1.py:68:    parts.append(("on-screen text read by this check's own OCR on five vertical frames sits inside the safe zone (top 220, bottom 420, left 60, right 140)", seen >= 15 and not out_of_zone, f"{seen} words read; outside {out_of_zone[:4]}"))
08-audit/checks/E1.py:73:    parts.extend(film_parts(ctx, f"{P}/v2", "v2 "))
08-audit/checks/E1.py:88:    parts.append(("v2 re-render: this check's framemd5 of v1 and v2 (16:9) finds frames differing only inside the scene the reviewer note changed, and that scene did change",
08-audit/checks/E1.py:90:    parts.append(("v1 and v2 are different files for the changed scene only: the v1 film still has the hash recorded in v2/identity.json", ctx.sha(f"{P}/film-16x9.mp4") == (idn.get("films", {}).get("v1", {}) or {}).get("16x9") and ctx.sha(f"{P}/v2/film-16x9.mp4") == (idn.get("films", {}).get("v2", {}) or {}).get("16x9"), ""))
08-audit/checks/E1.py:91:    parts.append(("v2 scenes.json names its parent and the note's hash", bool(v2.get("parent")) and bool(v2.get("note_sha256")), str(v2.get("parent"))[:30]))
08-audit/checks/E1.py:92:    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
08-audit/checks/E1.py:93:    return ctx.all_of(parts)
08-audit/checks/B5.py:9:    parts = []
08-audit/checks/B5.py:12:    parts.append(("engine audit verify on the live chain exits 0", live.rc == 0 and lj.get("ok") is True, str((lj.get("live") or {}).get("chain"))))
08-audit/checks/B5.py:14:    parts.append(("the live audit log holds rows", len(rows) >= 1, f"{len(rows)} rows"))
08-audit/checks/B5.py:33:            parts.append(("a planted edit to one row breaks the chain, exit nonzero, and names that row",
08-audit/checks/B5.py:36:            parts.append(("a planted edit breaks the chain", False, "too few audit rows to plant an edit"))
08-audit/checks/B5.py:39:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b5 (chain, every decision logged, spend cap)", "08-audit/gate-tests/b5", min_tests=10))
08-audit/checks/B5.py:41:    parts.append(("the spend gate command exists", sp.rc == 0, ""))
08-audit/checks/B5.py:42:    return ctx.all_of(parts)
08-audit/checks/D5.py:6:    parts = []
08-audit/checks/D5.py:10:            parts.append((f"{v} loudness measured", False, "ebur128 gave no summary"))
08-audit/checks/D5.py:12:        parts.append((f"{v} integrated loudness -14 +/- 1 LUFS", abs(m["lufs"] + 14) <= 1.0, f"{m['lufs']} LUFS"))
08-audit/checks/D5.py:13:        parts.append((f"{v} true peak -1 dBTP or lower", m["true_peak"] is not None and m["true_peak"] <= -1.0, f"{m['true_peak']} dBTP"))
08-audit/checks/D5.py:14:        parts.append(daylib.qc_part(ctx, v, "D5"))
08-audit/checks/D5.py:15:    return ctx.all_of(parts)
08-audit/checks/A3.py:9:    parts = []
08-audit/checks/A3.py:12:    parts.append(("run manifests found", len(pack_mans) >= 8, f"{len(pack_mans)} manifests under O"))
08-audit/checks/A3.py:33:    parts.append(("every manifest has the required fields", not bad_keys, "; ".join(bad_keys[:3])))
08-audit/checks/A3.py:34:    parts.append((f"re-hashing {checked} listed files matches", not bad_hash and checked > 100, "; ".join(bad_hash[:3]) or f"{checked} files re-hashed"))
08-audit/checks/A3.py:38:            parts.append((f"engine manifest verify {ctx.rel(m)}", False, r.out.strip().splitlines()[-1][:160] if r.out.strip() else f"exit {r.rc}"))
08-audit/checks/A3.py:41:        parts.append((f"engine manifest verify on {min(len(pack_mans), 40)} manifests", True, "all exit 0"))
08-audit/checks/A3.py:51:            parts.append(("planted edit", False, "no small output to edit"))
08-audit/checks/A3.py:58:            parts.append(("a file edited after the run fails the manifest and is named", ok0 and not v.ok and victim in v.out,
08-audit/checks/A3.py:64:    parts.append(("O/manifest.json and review.html: every link resolves by relative path and SHA-256", chk["ok"],
08-audit/checks/A3.py:67:    return ctx.all_of(parts)
08-audit/checks/B1.py:15:    parts = []
08-audit/checks/B1.py:20:    parts.append(("gate scan: no publish scope, call, post command or approve-write command", scan.rc == 0 and sj.get("clean") is True,
08-audit/checks/B1.py:22:    parts.append(("gate scan: the runner environment holds no mail sender, client write credential or paid fallback",
08-audit/checks/B1.py:41:    parts.append(("an independent regex pass finds no publish API, scope, `engine post` or `approve write`", not found, "; ".join(found[:5]) or "none"))
08-audit/checks/B1.py:46:    parts.append(("the top-level command list has no post, publish or approve command", not bad_top and len(words) >= 15, f"{len(words)} commands; bad {bad_top}"))
08-audit/checks/B1.py:57:    parts.append(("no sub-command named post, publish or write under any pipeline", not sub_bad, "; ".join(sub_bad) or "none"))
08-audit/checks/B1.py:58:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b1 (every sink counts zero writes)", "08-audit/gate-tests/b1", min_tests=15))
08-audit/checks/B1.py:59:    return ctx.all_of(parts)
08-audit/checks/D6.py:20:    parts = []
08-audit/checks/D6.py:26:        parts.append((f"{v} every qc.json D6 entry passes except the human tick, and qc.json describes the final bytes on disk", bool(ents) and not bad and same, f"{len(ents)} entries; failing {bad}; sha match {same}"))
08-audit/checks/D6.py:28:        parts.append((f"{v} redactions.json: no unmasked hit, every frame OCR'd, Jev scan ok",
08-audit/checks/D6.py:42:        parts.append(("own OCR of v1 at 1 fps with this check's secret, token and email patterns finds nothing", len(frames) >= 20 and not hits, f"{len(frames)} frames; hits {hits[:4]}"))
08-audit/checks/D6.py:45:        parts.append(("planted secret frame: own scan hits it unmasked and finds nothing once masked", bool(SECRET.search(un)) and not SECRET.search(ma), f"unmasked hit {bool(SECRET.search(un))}, masked hit {bool(SECRET.search(ma))}"))
08-audit/checks/D6.py:50:    parts.append(("seeded tests on record: lost negation, edl negation, planted secret and planted name are all caught", s.get("all_caught") is True and all(ids.get(k) is True for k in ("negation", "edl_negation", "secret", "name")), str(ids)))
08-audit/checks/D6.py:53:    parts.append(("the pack lists the private-content tick as an open human item (it never ticks itself)", "D6.human_tick" in items, str(items)))
08-audit/checks/A4.py:9:    parts = []
08-audit/checks/A4.py:15:    parts.append(("the SPEC 9 folders exist", not miss, f"missing {miss}"))
08-audit/checks/A4.py:20:    parts.append(("the files and folders SPEC 9 lists exist", not miss, f"missing {miss}"))
08-audit/checks/A4.py:25:    parts.append(("assets/INDEX.json indexes every asset by ID and SHA-256", ids_ok, f"{len(items)} entries"))
08-audit/checks/A4.py:31:    parts.append(("engine assets verify: every indexed file hashes right", av.ok and avd.get("ok") is True and avd.get("verified", 0) > 0,
08-audit/checks/A4.py:34:    parts.append(("README.md names the folders and the verify command", all(f in readme for f in ("07-outputs", "08-audit")) and "verify" in readme, f"{len(readme)} chars"))
08-audit/checks/A4.py:37:        parts.append((f".gitignore excludes {pat}", pat in gi, ""))
08-audit/checks/A4.py:41:        parts.append((f"git ignores {path}", r.rc == 0, f"git check-ignore exit {r.rc}"))
08-audit/checks/A4.py:47:    parts.append(("STACK.md names every pinned tool", not missing_tools, f"not named: {missing_tools}"))
08-audit/checks/A4.py:49:    parts.append(("ROUTING.md names a fallback for every model", "fallback" in routing.lower(), f"{len(routing)} chars"))
08-audit/checks/A4.py:50:    parts.append(("STACK.md names a fallback for the tools", "fallback" in stack.lower(), ""))
08-audit/checks/A4.py:51:    return ctx.all_of(parts)
08-audit/checks/A1.py:19:        parts.append((f"{t} pin is {want}", pin == want, f"lock says {pin}"))
08-audit/checks/A1.py:21:        parts.append((f"{t} installed matches pin", got.get("installed") == pin and got.get("ok") is True, f"installed {got.get('installed')}"))
08-audit/checks/A1.py:24:        parts.append((f"{t} meets its pin", got.get("ok") is True and tools.get(t, {}).get("version") is not None, f"installed {got.get('installed')} pin {got.get('pin')}"))
08-audit/checks/A1.py:28:    parts.append(("ffmpeg -version run here", bool(m) and m.group(1) == tools.get("ffmpeg", {}).get("version"), m.group(1) if m else "no version"))
08-audit/checks/A1.py:31:    parts.append(("higgsfield --version run here", bool(m) and m.group(1) == tools.get("higgsfield", {}).get("version"), m.group(1) if m else "no version"))
08-audit/checks/A1.py:33:    parts.append(("whisper large-v3-turbo model named and hash-checked", "large_v3_turbo" in wm, wm))
08-audit/checks/A1.py:34:    parts.append(("tone-map answered yes or no", doc.get("tone_map_supported") in ("yes", "no"), str(doc.get("tone_map_supported"))))
08-audit/checks/A1.py:36:    parts.append(("hyperframes diff against the golden render", g.get("status") == "ok" and (g.get("ssim") or {}).get("frames", 0) > 0, str(g.get("detail"))[:120]))
08-audit/checks/A1.py:38:    return ctx.all_of(parts)
08-audit/checks/A2.py:13:    parts = []
08-audit/checks/A2.py:19:    parts.append(("SPEC 3.5 names the table list (24 or more)", len(named) >= 24, f"{len(named)} named"))
08-audit/checks/A2.py:21:    parts.append(("every SPEC table has a schema", not missing, f"missing {missing}"))
08-audit/checks/A2.py:23:    parts.append(("every table has a JSONL file in data/", not nofile, f"no file for {nofile}"))
08-audit/checks/A2.py:30:    parts.append(("db verify: SQLite and JSONL counts equal", v.ok and vd.get("counts_equal") is True, "; ".join(vd.get("differences", [])[:2])))
08-audit/checks/A2.py:32:    parts.append(("no torn or invalid line in the live tables", sc.ok, sc.out.strip().splitlines()[-1][:120] if sc.out.strip() else ""))
08-audit/checks/A2.py:44:        parts.append(("4 concurrent writers: every row landed", all(r == 0 for r in rcs) and len(rows) == n * per, f"{len(rows)} of {n * per} rows, exits {rcs}"))
08-audit/checks/A2.py:45:        parts.append(("4 concurrent writers: no torn row", st.scan("creators").ok, str(st.scan("creators"))[:120]))
08-audit/checks/A2.py:55:        parts.append(("a repeated idempotency key writes once", a.written and not b.written, f"first written {a.written}, second written {b.written}"))
08-audit/checks/A2.py:60:        parts.append(("a planted torn last record is detected", not torn.ok, str(torn)[:120]))
08-audit/checks/A2.py:63:        parts.append(("the next append quarantines the torn record and writes cleanly", c.written and bool(q) and st.scan("creators").ok,
08-audit/checks/A2.py:65:        parts.append(("a bad row is refused by the schema", _refused(st), "creators row without source_url"))
08-audit/checks/A2.py:68:        parts.append(("rehearsal rows sit in data/_rehearsal and stay out of live totals",
08-audit/checks/A2.py:74:    parts.append(("no rehearsal row sits in a live table file", live_rows == 0, f"{live_rows} rehearsal-flagged rows in live files"))
08-audit/checks/A2.py:75:    return ctx.all_of(parts)
08-audit/checks/D8.py:16:    parts = []
08-audit/checks/D8.py:22:        parts.append((f"{v} pack holds every SPEC 3.4 P4 file and every manifest output re-hashes", not miss and bool(man.get("outputs")) and not drift,
08-audit/checks/D8.py:26:        parts.append((f"{v} post-checklist.md carries the AI label step when ai_generated is true", (not ai) or "AI label" in pc, f"ai_generated {ai}"))
08-audit/checks/D8.py:34:        parts.append((f"{v} review.html is offline: no external script, stylesheet, image or media, and every local link resolves", bool(t) and not ext and not gone, f"external {ext[:3]}; unresolved {gone}; local links {loc}"))
08-audit/checks/D8.py:35:        parts.append((f"{v} review.html has every section (rights, proof, captions, compare, overlay, rules, privacy, QC, request, files)", not (set(SECTIONS) - ids), f"missing {sorted(set(SECTIONS) - ids)}"))
08-audit/checks/D8.py:42:        parts.append((f"{v} review.html lists nine rules and every cut of edl.json, each replayable 2 s either side",
08-audit/checks/D8.py:45:        parts.append((f"{v} review.html has the IG and TikTok overlay crops and the 'restore the word at 00:12' request box",
08-audit/checks/D8.py:47:        parts.append((f"{v} review.html names the digest of the final it describes, and it matches the bytes on disk",
08-audit/checks/D8.py:53:    parts.append(("a change request made v2 in 10 minutes or less and v1 is byte-for-byte intact (manifest hash on record equals the file now)",
08-audit/checks/D8.py:56:    parts.append(("a one-caption change made v3 in 5 minutes or less ('restore the word at 00:08'), v1 and v2 intact",
08-audit/checks/D8.py:60:    parts.append(("v1 and v2 are different files: an approval bound to v1's bytes cannot cover v2", bool(f1) and bool(f2) and f1 != f2, f"{str(f1)[:12]} vs {str(f2)[:12]}"))
08-audit/checks/D8.py:63:    parts.append(("approval demo on record: v1 approved by a person, then the same approval refused for v2 and for any changed field",
08-audit/checks/D8.py:68:    parts.append(("a killed render leaves no final, and the replay gives one canonical file: nothing partial left, same EDL, no model call",
08-audit/checks/D8.py:72:    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/cut/tests (revise, replay, pack, review page)", "03-pipelines/cut/tests", min_tests=20))
08-audit/checks/C2.py:71:    parts = []
08-audit/checks/C2.py:73:    parts.append(("eight scripts day-01.md to day-08.md exist", all(ctx.exists(f) for f in files), f"{sum(ctx.exists(f) for f in files)} of 8"))
08-audit/checks/C2.py:99:    parts.append(("each script's date is Day 1 = 2026-11-23 through Day 8 = 2026-11-30, in order", all(d == e for d, e, _ in dates), str(dates[:2])))
08-audit/checks/C2.py:100:    parts.append(("at least four pillars across the eight scripts, all from the allowed set", len(pill) >= 4 and pill <= {"story", "decisions", "aeo", "build", "human"}, str(sorted(pill))))
08-audit/checks/C2.py:101:    parts.append(("each script is tied to a real event with a source link or a human note", not ev_bad, f"bad {ev_bad}"))
08-audit/checks/C2.py:102:    parts.append(("own lint of all eight: hook 7 words or fewer and 2 s or less, word range, real question or stakes ending, no begging, no result promise, ## Shots block", not bads, "; ".join(bads[:3]) or "8 pass"))
08-audit/checks/C2.py:110:    parts.append(("own planted test: a 9-word hook, a begging ending and a missing shots block each fail; a clean script passes", not judge_script(clean_meta, clean) and p1 and p2 and p3, f"clean {judge_script(clean_meta, clean)}; planted {len(p1)}/{len(p2)}/{len(p3)} problems"))
08-audit/checks/C2.py:111:    parts.append(("every day has a Sol and a Carbon critique with an accepted change or a stated reason, and scripts.json carries the file's hash", not crit_bad and bool(sj.get("all_lint_ok")), f"bad {sorted(set(crit_bad))}"))
08-audit/checks/C2.py:112:    parts.append(checklib.eng_part(ctx, "engine script lint exits 0 on the week (8 scripts, 4+ pillars)", "script", "lint", expect=r"8 scripts, \d+ pillars .*PASS"))
08-audit/checks/C2.py:113:    parts.append(checklib.eng_part(ctx, "engine script verify-planted exits 0", "script", "verify-planted"))
08-audit/checks/C2.py:114:    parts.append(checklib.manifest_part(ctx, W, "week manifest.json: every listed output re-hashes", min_outputs=8))
08-audit/checks/C2.py:115:    parts.append(checklib.tests_part(ctx, "engine test --only script", "script", min_tests=15))
08-audit/checks/C2.py:116:    parts.append(checklib.panel_part(ctx, "script", "blind text panel (script): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
08-audit/checks/C2.py:117:    return ctx.all_of(parts)
08-audit/checks/C3.py:13:    parts = []
08-audit/checks/C3.py:18:    parts.append(("exactly 66 rows, one per date from 2026-11-23 to 2027-01-27, no gaps or repeats", [r.get("date") for r in rows] == want and want[-1] == "2027-01-27", f"{len(rows)} rows; first {rows[0].get('date') if rows else None}, last {rows[-1].get('date') if rows else None}"))
08-audit/checks/C3.py:21:    parts.append(("every row has a pillar, a ZAB milestone with a link to that ticket, an owner and a status", not miss, f"incomplete {miss[:4]}"))
08-audit/checks/C3.py:24:    parts.append(("Day 1 is Monday 2026-11-23, soft launch 2027-01-14 is Day 53, public launch 2027-01-27 is Day 66", d1.get("day") == 1 and soft.get("day") == 53 and pub.get("day") == 66 and d1.get("weekday") == "Monday"
08-audit/checks/C3.py:32:    parts.append(("hours per person per week stay within 40 (Devin), 15 (Alex) and 15 (Meagan), recomputed from the rows", not over and bool(wk), f"{len(wk)} weeks; over {over[:3]}"))
08-audit/checks/C3.py:36:    parts.append(("the eight rows marked scripted carry the same script ID and pillar as week/scripts.json", len(sched) == 8 and not mism, f"{len(sched)} scripted; mismatched {mism}"))
08-audit/checks/C3.py:39:    parts.append(("Meagan is on camera only on Day 1 and Day 66 (rule from the brief)", not mg, f"owners {dict(mc)}; other on-camera days {mg[:3]}"))
08-audit/checks/C3.py:44:    parts.append(("calendar.html lists all 66 dates and every row's milestone, and loads no script, style or image from outside", len(dates_in) == 66 and len(ms_in) == 66 and not external,
08-audit/checks/C3.py:46:    parts.append(checklib.eng_part(ctx, "engine plan check prints PASS for rows, dates, Day 1/53/66, fields, weekly hours", "plan", "check", expect=r"calendar check: PASS \(66 rows"))
08-audit/checks/C3.py:47:    parts.append(checklib.tests_part(ctx, "engine test --only plan", "plan", min_tests=10))
08-audit/checks/C3.py:48:    return ctx.all_of(parts)
08-audit/checks/H1.py:31:    parts = []
08-audit/checks/H1.py:43:    parts.append(("at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row)", len(full) >= 10 and len(posts) >= 10, f"{len(full)} of {len(posts)} posts have all three"))
08-audit/checks/H1.py:56:    parts.append(("every read's window is the one this check computes from capture time minus publication time (24 h, 48 h, 7 d with 6, 6 and 12 h of tolerance); reads outside any window carry none", not wrong and bool(reads), f"{len(reads)} reads; wrong window {wrong[:3]}; no-window reads {late}"))
08-audit/checks/H1.py:63:    parts.append(("a late first read is kept with no window and its post has a missed row for the window it did not fill", bool(late) and bool(missed) and ok_late, f"{len(late)} late reads; {len(missed)} missed rows"))
08-audit/checks/H1.py:88:    parts.append(("every value keeps numerator, denominator, source, timezone (IANA), window and field, and numerator/denominator reproduces the value", nvals >= 200 and not bad, f"{nvals} values; problems {bad[:3]}"))
08-audit/checks/H1.py:90:    parts.append(("a missing metric reads 'unavailable' with a reason and no value; no zero stands in for a missing read", miss_cells >= 5 and not zeros, f"{miss_cells} unavailable cells; zeros without a count {zeros[:3]}"))
08-audit/checks/H1.py:100:    parts.append(("hold is present only when its source field is a hold or skip-rate field; TikTok and YouTube rows have none", nh >= 10 and not holdbad, f"{nh} hold values; bad {holdbad[:3]}"))
08-audit/checks/H1.py:111:    parts.append(("no two stored rows share an idempotency key; a post, window and source with two different readings keeps both, each marked disputed (a marked row supersedes the earlier unmarked version of itself)", dups == 0 and len(conf) >= 1 and cflag, f"duplicate keys {dups}; conflict groups {len(conf)}; all marked {cflag}"))
08-audit/checks/H1.py:116:    parts.append(("every post joins to a spec and a known script, and every metric row to a post", not orph and not orph_m and len(posts) >= 10, f"{len(posts)} posts, {len(specs)} specs; orphans {orph[:2]}; orphan metrics {orph_m[:2]}"))
08-audit/checks/H1.py:120:    parts.append(("planted: remove one post's spec and this join check reports that post as an orphan", [p for p in posts if p not in sb] == [next(iter(posts))], ""))
08-audit/checks/H1.py:121:    parts.append(checklib.eng_part(ctx, "engine measure verify --rehearsal prints H1 PASS (the pipeline's own seven checks, including the lift hand calculation)", "measure", "verify", "--rehearsal", expect=r"H1 PASS"))
08-audit/checks/H1.py:122:    parts.append(checklib.tests_part(ctx, "engine test --only measure", "measure", min_tests=15))
08-audit/checks/H1.py:123:    return ctx.all_of(parts)
08-audit/checks/D2.py:23:    parts = []
08-audit/checks/D2.py:38:    parts.append(("every cut point is 30 dB or more under the file's mean level, measured on the final (80 ms window)", bool(cuts) and whole is not None and not loud,
08-audit/checks/D2.py:41:    parts.append(("no silence over 0.6 s inside the talk (silencedetect -45 dB)", longest <= 0.6, f"longest {longest:.2f} s before {last_word:.2f} s"))
08-audit/checks/D2.py:42:    parts.append(("every cut in edl.json is marked in_silence by the editor and measured under -60 dB each side",
08-audit/checks/D2.py:45:    parts.append(("blackdetect finds nothing", not black, f"{len(black)} hits"))
08-audit/checks/D2.py:47:    parts.append(("freezedetect finds no frozen picture of 4 s or more (a change at least every 4 s)", not freeze, f"{len(freeze)} hits"))
08-audit/checks/D2.py:51:    parts.append(("no repeated take: text similarity under 0.8 between every pair of kept segments", len(texts) >= 5 and worst < 0.8, f"{len(texts)} segments, worst {worst:.2f}"))
08-audit/checks/D2.py:53:        parts.append(daylib.qc_part(ctx, v, "D2"))
08-audit/checks/D2.py:54:    return ctx.all_of(parts)
08-audit/checks/D4.py:36:    parts = []
08-audit/checks/D4.py:43:        parts.append(("hook text is 7 words or fewer", 0 < len(hw) <= 7, f"{len(hw)} words: {hook!r}"))
08-audit/checks/D4.py:48:        parts.append((f"hook is read on screen by OCR at 0.5 s, 1.0 s and 1.5 s ({need} of {len(hw)} words each)", bool(hw) and all(n >= need for n in seen.values()), f"words matched {seen}"))
08-audit/checks/D4.py:53:        parts.append(("first sound in the render starts by 0.4 s (silencedetect -35 dB) and the edl first word is at 0.4 s or earlier",
08-audit/checks/D4.py:58:        parts.append(("the day label ('DAY 01') is read on screen by OCR in at least 3 of 4 sampled frames (2.5, 5, 10, 15 s)", len(got) >= 3, f"read at {got}"))
08-audit/checks/D4.py:67:        parts.append(("the closing frames show a question (OCR matches 4 of 5 words of the ending line)", hits >= 4, f"{hits} of {len(q)} words in the last 0.4 s"))
08-audit/checks/D4.py:68:        parts.append(("the last caption cue ends the question with a question mark", "?" in last_text, last_text.strip()[-60:]))
08-audit/checks/D4.py:71:        parts.append(("no follow, like, subscribe or share request in the captions or post text", not b, f"found {b.group(0)!r}" if b else ""))
08-audit/checks/D4.py:77:        parts.append(("the first frame is not black (mean luma 8 or more) and not a blank card", y >= 8, f"mean luma {y}"))
08-audit/checks/D4.py:79:        parts.append(("cut-sheet.md exists and quotes the hook and the ending", bool(cs) and hw[0] in cs.lower() and "build next" in cs.lower(), f"{len(cs)} chars"))
08-audit/checks/D4.py:81:            parts.append(daylib.qc_part(ctx, v, "D4"))
08-audit/checks/D4.py:84:        parts.append(("the Jev first-frame judge ran and passed (hook.first_frame in qc.json)", bool(jev) and all(x.get("pass") for x in jev), str(jev[0].get("value")) if jev else "no entry"))
08-audit/checks/D4.py:87:    return ctx.all_of(parts)
08-audit/checks/D3.py:40:    parts = []
08-audit/checks/D3.py:47:        parts.append((f"{v} caption words against the edited word list: WER 2% or less", bool(ref) and e <= 0.02, f"{e:.3%} over {len(ref)} words, {len(cs)} cues"))
08-audit/checks/D3.py:48:        parts.append((f"{v} no zero or negative cue", all(b > a for a, b, _ in cs) and bool(cs), ""))
08-audit/checks/D3.py:49:        parts.append((f"{v} at most two displayed lines per cue", all(len(ls) <= 2 for _, _, ls in cs), ""))
08-audit/checks/D3.py:51:        parts.append((f"{v} the last spoken sentence is covered", bool(cs) and cs[-1][1] >= last - 0.05 and cs[-1][0] <= last, f"last cue ends {cs[-1][1] if cs else None}, last word ends {last}"))
08-audit/checks/D3.py:52:        parts.append((f"{v} cues do not overlap", all(cs[i][1] <= cs[i + 1][0] + 0.001 for i in range(len(cs) - 1)), ""))
08-audit/checks/D3.py:53:        parts.append(daylib.qc_part(ctx, v, "D3"))
08-audit/checks/D3.py:56:    parts.append(("the onset and offset checks ran with an independent method (qc method block)", bool(ons) and "independent" in str((q.get("method") or {}).get("offset", "")), str((q.get("method") or {}).get("offset", ""))[:100]))
08-audit/checks/D3.py:57:    return ctx.all_of(parts)
08-audit/checks/C4.py:32:    parts = []
08-audit/checks/C4.py:36:    parts.append(("digest.md holds 5 outliers, 5 signals, 5 rising keywords, 3 AEO changes and 10 ranked ideas (items counted here from the file)", counts == [w for _, w in WANT],
08-audit/checks/C4.py:39:    parts.append(("every item in every section carries a URL", bool(secs) and not nourl, f"without a URL {nourl[:4]}"))
08-audit/checks/C4.py:47:    parts.append(("every URL in digest.md and digest.html is in the link check, and none is dead", bool(urls) and not unchecked and not dead and lc.get("counts", {}).get("dead") == 0, f"{len(urls)} URLs; unchecked {unchecked[:2]}; dead {dead[:2]}"))
08-audit/checks/C4.py:49:    parts.append(("digest.html exists, has the five sections and loads no script, stylesheet or image from outside", len(html) > 500 and len(re.findall(r"<h2", html)) >= 5 and not ext, f"{len(re.findall('<h2', html))} h2 sections; external {len(ext)}"))
08-audit/checks/C4.py:51:    parts.append(("the card was posted to #agent-inbox (receipt ok, with a ts) and the receipt names this exact digest.md", rc.get("ok") is True and bool(rc.get("ts") or re.search(r"ts=\d+\.\d+", str(rc.get("response", "")))) and rc.get("digest_md_sha256") == ctx.sha(f"{I}/digest.md") and rc.get("channel") == "agent-inbox",
08-audit/checks/C4.py:53:    parts.append(checklib.eng_part(ctx, "engine links check reports zero dead links", "links", "check", timeout=600, expect=r"(?i)dead\D{0,6}0\b|0 dead|zero dead|no dead"))
08-audit/checks/C4.py:54:    parts.append(checklib.manifest_part(ctx, I, "digest-manifest.json: every listed input and output re-hashes", min_outputs=3, fname="digest-manifest.json"))
08-audit/checks/C4.py:55:    parts.append(checklib.tests_part(ctx, "engine test --only digest", "digest", min_tests=5))
08-audit/checks/C4.py:56:    parts.append(checklib.panel_part(ctx, "digest", "blind text panel (digest): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
08-audit/checks/C4.py:57:    return ctx.all_of(parts)
08-audit/checks/E2.py:16:    parts = []
08-audit/checks/E2.py:30:    parts.append(("at least 3 states are captured, each with a receipt whose screenshot and DOM text re-hash to the recorded SHA-256 here", len(states) >= 3 and len(rs) >= 3 and not drift,
08-audit/checks/E2.py:32:    parts.append(("every receipt's expected phrase is in the DOM text read here, the action was observed, and one build ID was served for all states", not nodom and len(builds) == 1 and None not in builds and not rec.get("failed_receipts"),
08-audit/checks/E2.py:52:    parts.append(("every scene in all three formats names claim IDs that exist in claims.md, every captured scene names a captured state, and each headline and support line is listed in claims.md", bool(claim_ids) and lines > 20 and not bad_map,
08-audit/checks/E2.py:62:    parts.append(("this check's own regex finds no result, ranking, revenue or growth promise and no claim that the prototype is shipped or live in any on-screen line", bool(texts) and not hit and not shipped, f"{len(texts)} lines; promise {hit[:2]}; shipped {shipped[:2]}"))
08-audit/checks/E2.py:66:    parts.append(("planted lines (a ranking promise, a revenue promise, a 'now live' claim) are caught by that regex; a plain line is not", all(caught) and not PROMISE.search("A customer asks. A person decides."), str(caught)))
08-audit/checks/E2.py:80:    parts.append(("the label chip ('simplified recreation' or 'invented business') is read by this check's OCR on at least 5 of 8 frames of the 16:9 film", seen >= 5, f"{seen} of 8 frames"))
08-audit/checks/E2.py:83:    parts.append(("jev.json: all 24 frame questions agree with the true state at probability 0.5 or higher, and it names the receipts file's hash", jv.get("total") == 24 and jv.get("consistent") == 24 and jv.get("passed") is True and (jv.get("min_probability") or 0) >= 0.5
08-audit/checks/E2.py:86:    parts.append(("fidelity.md states the build ID of the receipts, says the film is a recreation and says the business is invented", bool(builds) and all(b and b in fid for b in builds) and re.search(r"recreation", fid, re.I) and re.search(r"invented", fid, re.I) and "Simplified:" in fid, f"{fid.count('Simplified:')} 'Simplified:' notes"))
08-audit/checks/E2.py:87:    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
08-audit/checks/H2.py:17:    parts = []
08-audit/checks/H2.py:20:    parts.append(("dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks", all(v > 0 for v in pos.values()) and [pos[s] for s in SECS] == sorted(pos.values()), str(pos)))
08-audit/checks/H2.py:23:    parts.append(("the business section carries paid pilots, accepted work, cash, booked calls and the citation count, and comes before every asset count", all(w in biz for w in want) and bool(re.search(r"citation|cited", t[pos["business"]:pos["rehearsal"]], re.I)) and pos["business"] < pos["production"], ""))
08-audit/checks/H2.py:27:    parts.append(("every rehearsal figure sits inside the rehearsal view, which is labelled internal rehearsal", len(reh_ids) >= 10 and not outside and "internal_rehearsal" in t[rs:re_] + t[rs - 300:rs], f"{len(reh_ids)} rehearsal figures; outside {outside[:3]}"))
08-audit/checks/H2.py:29:    parts.append(("dashboard.html loads nothing from outside (no src, href, action, import or url that is not # or data:)", len(t) > 1000 and not ext, f"{ext[:3]}"))
08-audit/checks/H2.py:55:    parts.append(("every figure whose SQL the page prints (50, which includes any 10 a spot check could pick) equals that SQL run here on a copy of data/engine.sqlite", nq >= 40 and not mism, f"{nq} queries run; mismatches {mism[:3]}"))
08-audit/checks/H2.py:68:    parts.append(("the 7 d view counts on the page equal the values recomputed here from the rehearsal metrics rows, and the production asset count equals the rows of data/assets.jsonl", n7 >= 10 and not bad_v and str(shown) == str(assets), f"{n7} view figures; wrong {bad_v[:3]}; assets on page {shown}, in data {assets}"))
08-audit/checks/H2.py:78:    parts.append(("monday.md lists winners and losers (each with a shared-fields line), exactly one experiment with a stop rule and a variable, three numbered changes with evidence, and 'not tuned' because fewer than 30 posts exist", nw >= 1 and nl >= 1 and "Shared by every winner" in md and "Shared by every loser" in md
08-audit/checks/H2.py:81:    parts.append(("monday.md is marked as an internal rehearsal and applies nothing (a person decides; no change is marked applied)", "INTERNAL REHEARSAL" in md and "None is applied" in md, ""))
08-audit/checks/H2.py:83:    parts.append(("the recorded learn verify result lists no failed check", rec.get("id") == "H2" and not rec.get("failed") and rec.get("ok") is not False, f"failed {rec.get('failed')}"))
08-audit/checks/H2.py:84:    parts.append(checklib.tests_part(ctx, "engine test --only learn", "learn", min_tests=15))
08-audit/checks/D1.py:6:    parts = []
08-audit/checks/D1.py:8:    parts.append(("Day 1 has v1, v2 and v3 pack folders", vs[:3] == ["v1", "v2", "v3"], str(vs)))
08-audit/checks/D1.py:10:        parts.extend(daylib.container_parts(ctx, v))
08-audit/checks/D1.py:11:        parts.append(daylib.qc_part(ctx, v, "D1"))
08-audit/checks/D1.py:12:    return ctx.all_of(parts)
08-audit/checks/HG3.py:44:    parts = []
08-audit/checks/HG3.py:48:        parts.append((f"engine scan secrets {rel}", c.rc == 0 and j.get("clean") is True, f"{len(j.get('hits', []))} hits"))
08-audit/checks/HG3.py:59:        parts.append((f"own patterns over {name}", not bad and (n > 0 or name.startswith("check")), f"{n} files; {'; '.join(bad[:3]) or 'zero hits'}"))
08-audit/checks/HG3.py:63:    parts.append(("own patterns over the git history (every branch)", log.rc == 0 and not hist, f"{len(log.out)} bytes of diff; {hist or 'zero hits'}"))
08-audit/checks/HG3.py:69:        parts.append(("a planted key and card number are found by engine scan secrets (exit nonzero)", c.rc != 0, f"exit {c.rc}"))
08-audit/checks/HG3.py:70:        parts.append(("a planted key and card number are found by the check's own patterns", len(scan_text((plant / "x.txt").read_text())) >= 2, ""))
08-audit/checks/HG3.py:80:    parts.append(("every redactions.json shows a clean Jev frame scan (no hits, jev_ok)", bool(reds) and not bad, f"{len(reds)} files; bad {bad[:2]}"))
08-audit/checks/HG3.py:81:    return ctx.all_of(parts)
08-audit/checks/D7.py:25:    parts = []
08-audit/checks/D7.py:28:    parts.append(("exactly the twelve named blocks exist", names == EXPECT, f"{len(names)} found; missing {sorted(set(EXPECT) - set(names))}; extra {sorted(set(names) - set(EXPECT))}"))
08-audit/checks/D7.py:51:    parts.append(("every block has block.html, params.schema.json, a reference.json with https url, what_we_took and rights, and five 1080x1920 frame PNGs", not bad, "; ".join(bad[:5])))
08-audit/checks/D7.py:61:        parts.append(("npx hyperframes@0.9.70 check passes for every block (run here, in a scratch stage)", bool(names) and not fails, f"{len(names) - len(fails)} of {len(names)} pass; failed {fails}"))
08-audit/checks/D7.py:77:    parts.append(("an independent scan finds no linear tween, scale(0) or transition: all in any block", not lin, "; ".join(lin[:4])))
08-audit/checks/D7.py:80:        parts.append((f"mb {sub} passes", c.ok and "PASS" in c.out, c.out.strip().splitlines()[-1][:120] if c.out.strip() else ""))
08-audit/checks/D7.py:86:    parts.append(("every block carries the brand.json accent colour in its brand region", bool(accent) and not no_tok, f"accent {accent}; missing in {no_tok}"))
08-audit/checks/D7.py:95:        parts.append(("a fresh sync from brand.json (scratch copy) changes no block: tokens are read from brand.json, none are stale", c.ok and not drift, f"drifted {drift}"))
08-audit/checks/D7.py:106:    parts.append(("live rebrand test: changing color.accent changes at least one of the five frames of every block (mb rule: CHANGED), and the control render differs by 0.00", bool(names) and not notch, "; ".join(notch[:3])))
08-audit/checks/D7.py:111:    parts.append(("the daily-v1 template plan names at least six distinct blocks", len(tpl_blocks) >= 6 and set(tpl_blocks) <= set(EXPECT), str(tpl_blocks)))
08-audit/checks/D7.py:124:    parts.append(("the Day 1 pack records the blocks it used, at least six distinct (a record in the pack, not a plan example)",
08-audit/checks/D7.py:126:    return ctx.all_of(parts)
08-audit/checks/HG4.py:9:    parts = []
08-audit/checks/HG4.py:14:    parts.append(("engine models audit exits 0 with no violation", au.rc == 0 and aj.get("ok") is True and not aj.get("violations"), f"{aj.get('model_calls')} model calls"))
08-audit/checks/HG4.py:15:    parts.append(("no host counted is on the deny list", not [h for h in hosts if any(d in h for d in deny)], f"hosts {sorted(hosts)}"))
08-audit/checks/HG4.py:17:    parts.append(("every host counted is on the allow list", set(hosts) <= allow, f"outside: {sorted(set(hosts) - allow)}"))
08-audit/checks/HG4.py:26:    parts.append(("an independent read of runs.jsonl finds no api.anthropic.com or api.openai.com", not bad and n > 0, f"{n} run rows read; hits {bad[:3]}"))
08-audit/checks/HG4.py:42:    parts.append(("tool_env() drops ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN even when the parent has them", not leaked, f"leaked {leaked}"))
08-audit/checks/HG4.py:44:    parts.append(("ANTHROPIC_API_KEY is absent from the verifier's own child environment", "absent" in p.out, ""))
08-audit/checks/HG4.py:47:    parts.append(("no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests", len(code) <= 3, "; ".join(code[:5]) or "none"))
08-audit/checks/HG4.py:48:    return ctx.all_of(parts)
08-audit/checks/E4.py:22:    parts = []
08-audit/checks/E4.py:35:    parts.append(("the b-roll clip (hash re-computed here) is named in O/product/manifest.json for the hook scene of all three formats, with the same hash", bool(clip) and len(hm) >= 3 and all(x.get("sha256") == clip and x.get("source") == "broll-01" for x in hm), f"{len(hm)} uses; named in {used}"))
08-audit/checks/E4.py:46:        parts.append(("the first scene of the 16:9 film looks like the clip (mean gray difference of an 16x9 thumbnail well below the difference to a later scene)", len(a) == 144 and len(b) == 144 and d(a, b) < d(other, b) and d(a, b) < 45, f"film vs clip {d(a, b):.1f}; later scene vs clip {d(other, b):.1f}"))
08-audit/checks/E4.py:53:        parts.append(("a fresh Jev call on three frames cut here finds no person (0.2 or less) and no UI or text (0.2 or less)", all(g and g["person"] <= 0.2 and g["ui"] <= 0.2 for g in got), str(got)))
08-audit/checks/E4.py:64:    parts.append(("`higgsfield generate cost` ran first: the probe's own timestamp is before the Higgsfield job's created_at, which is before the ledger row, and the probe's credits equal the ledger amount", bool(probe_t and job_t and led_t) and probe_t <= job_t <= led_t and bool(credits_probe) and float(credits_probe.group(1)) == led.get("amount"),
08-audit/checks/E4.py:67:    parts.append(("job ID, model, credits and prompt agree across manifest, Higgsfield job record, ledger row and cost probe", bool(h.get("job_id")) and h.get("job_id") == job.get("id") == led.get("job_id") and h.get("model") == led.get("model") == job.get("job_type") and h.get("credits") == led.get("amount") and h.get("prompt") == prompt and bool(prompt),
08-audit/checks/E4.py:69:    parts.append(("the ledger row carries a rights note, a purpose and a package, and the clip's manifest says ai_generated true", bool(led.get("rights_note")) and bool(led.get("purpose")) and bool(led.get("package")) and man.get("ai_generated") is True and prod.get("ai_generated") is True, f"manifest ai_generated {man.get('ai_generated')}; product {prod.get('ai_generated')}"))
08-audit/checks/E4.py:72:    parts.append(("the weekly credit cap is recorded (300 a week, 150 a package) and the ledger's Higgsfield total stays within it", caps.get("higgsfield_weekly_credits") == 300 and caps.get("higgsfield_package_credits") == 150 and wk <= 300 and cap.get("package_credits_used", 0) <= 150, f"ledger higgsfield credits {wk}; caps {caps}"))
08-audit/checks/E4.py:73:    parts.append(checklib.manifest_part(ctx, B, "b-roll manifest.json: listed outputs re-hash", min_outputs=1))
08-audit/checks/E4.py:74:    parts.append(checklib.tests_part(ctx, "engine test --only stills (the b-roll lane)", "stills", min_tests=20))
08-audit/checks/E4.py:75:    return ctx.all_of(parts)
08-audit/checks/G1.py:50:    parts = []
08-audit/checks/G1.py:54:    parts.append(("this check's own strict-hostname scoring of the raw captures gives Google AI Mode 5/16 visible and 9/20 cited, and Perplexity 0/16 and 2/20", g == ("5/16", "9/20") and p == ("0/16", "2/20"), f"google {g}; perplexity {p}"))
08-audit/checks/G1.py:58:    parts.append(("the recorded replay agrees (all four metrics pass), and with Perplexity dropped it reads 'missing', never 0, and fails", rep.get("all_pass") is True and drp.get("all_pass") is False and pe.get("state") == "missing" and pe.get("visible") is None
08-audit/checks/G1.py:62:        parts.append(checklib.eng_part(ctx, "engine aeo track --replay-baseline reproduces all four numbers (fresh run into a scratch folder)", "aeo", "track", "--replay-baseline", "--out", str(tmp / "a"), expect=r"(?i)pass"))
08-audit/checks/G1.py:70:        parts.append(("a fresh replay with --drop perplexity leaves Perplexity missing (not 0) and the replay fails", (not d.ok) and perp.get("state", "missing") == "missing" and perp.get("visible") is None, f"exit {d.rc}; state {perp.get('state')}; visible {perp.get('visible')}"))
08-audit/checks/G1.py:101:    parts.append(("three pages, one for prompt 17; each has 3+ question headings, a 40-60 word direct answer under each (counted here), Organization JSON-LD with @id, logo and sameAs, FAQPage JSON-LD with a question per heading, the JSON-LD in index.html, an evidence file and a claims file", len(pages) == 3 and "17" in ids and not pbad, f"prompt ids {ids}; problems {pbad[:3]}"))
08-audit/checks/G1.py:119:    parts.append(("every evidence entry's quote is found in its stored snapshot and the snapshot's SHA-256 matches (own check)", n >= 6 and not miss, f"{n} entries; problems {miss[:3]}"))
08-audit/checks/G1.py:127:    parts.append(("every claim has a Sol verdict of exactly 'supported' and a Jev p(supported) of 0.5 or more; none unsourced", rows >= 60 and not unsrc and all(pg.get("sol_model") == "gpt-6.1-sol" for pg in (cc.get("pages") or {}).values()), f"{rows} claims; unsourced {unsrc[:3]}"))
08-audit/checks/G1.py:128:    parts.append(checklib.eng_part(ctx, "engine aeo lint passes all three pages", "aeo", "lint", expect=r"(?s)PASS.*PASS.*PASS"))
08-audit/checks/G1.py:129:    parts.append(checklib.eng_part(ctx, "engine aeo evidence-check passes", "aeo", "evidence-check"))
08-audit/checks/G1.py:131:    parts.append(("npx aeo.js check on the local preview: recorded run exits 0, no failed checks, score 90 or more, four pages", aj.get("exit_code") == 0 and aj.get("pass") is True and not aj.get("failed_checks") and (aj.get("score") or 0) >= 90 and aj.get("pages_checked", 0) >= 4 and "aeo.js" in aj.get("command", ""), f"score {aj.get('score')}; pages {aj.get('pages_checked')}"))
08-audit/checks/G1.py:132:    parts.append(checklib.manifest_part(ctx, A, "aeo manifest.json: every listed input and output re-hashes", min_outputs=5))
08-audit/checks/G1.py:133:    parts.append(checklib.tests_part(ctx, "engine test --only aeo", "aeo", min_tests=20))
08-audit/checks/G1.py:134:    parts.append(checklib.panel_part(ctx, "aeo", "blind text panel (aeo): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
08-audit/checks/G2.py:74:    parts = []
08-audit/checks/G2.py:79:    parts.append(("nine drafts (warm and cold) pass this check's own lint: plain text, named sender, .invalid recipient, word limit 150 warm / 120 cold, one link at most, one ask, opt-out, postal address and source URL on cold, no price, no promise, blocked_until ZAB-51/40/41 on cold",
08-audit/checks/G2.py:88:    parts.append(("every planted bad draft (19 files in email/bad) fails this check's own lint", len(badp) >= 19 and not missed, f"{len(badp)} bad drafts; missed by this lint {missed}"))
08-audit/checks/G2.py:106:    parts.append(("each cold draft's source quote is found in the stored snapshot of its URL, and each snapshot re-hashes to the evidence record", len(cold) >= 6 and not drift and not quote_bad, f"hash drift {drift}; quote not found {quote_bad}"))
08-audit/checks/G2.py:107:    parts.append(checklib.eng_part(ctx, "engine email lint exits 0 on the nine drafts", "email", "lint", *[str(p.relative_to(ctx.root)) for p in good]))
08-audit/checks/G2.py:121:        parts.append(("a fresh engine email proof in a copy of the folder passes: no approval refused, changed address refused (three ways), suppressed recipient refused, dry run is the default and sends nothing, one approval sends one message and the second use is refused, hash chain intact", bool(ok), f"exit {d.rc}; scenarios {sorted(ids)}; pass {sp.get('pass')}"))
08-audit/checks/G2.py:124:        parts.append(("the recorded send-proof.json has the same scenario ids, all passing", {s['id'] for s in rec.get("scenarios", [])} == set(ids) and rec.get("pass") is True, ""))
08-audit/checks/G2.py:137:    parts.append(("SPF, DKIM, DMARC and unsubscribe-header preflight: recorded for the real domain and the cold sender, and a live run now returns the same four checks; the failing cold sender is reported as fail, not hidden", all(n == {"SPF", "DKIM", "DMARC", "Unsubscribe headers"} for n in names.values()) and {"SPF", "DKIM", "DMARC"} <= lnames and lj.get("overall") == pf["zerosumsolutions.com"].get("overall") and pf["cold-sender.invalid"].get("overall") == "fail",
08-audit/checks/G2.py:139:    parts.append(checklib.manifest_part(ctx, E, "email manifest.json: every listed input and output re-hashes", min_outputs=5))
08-audit/checks/G2.py:140:    parts.append(checklib.tests_part(ctx, "engine test --only email", "email", min_tests=20))
08-audit/checks/G2.py:141:    parts.append(checklib.panel_part(ctx, "email", "blind text panel (email): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
08-audit/checks/G2.py:142:    return ctx.all_of(parts)
08-audit/checks/I3.py:11:    parts = []
08-audit/checks/I3.py:15:    parts.append(("the four I3 records exist for the right people: video by Devin and one of Alex or Meagan, AEO by Meagan, email by Devin", not miss, f"missing or wrong people {miss}"))
08-audit/checks/I3.py:17:    parts.append(("every file a person must judge exists: the Day 1 film, the product film, the AEO pages note and the email note", not gone, f"missing {sorted(set(gone))}"))
08-audit/checks/I3.py:47:    parts.append(("forgery test on the record verifier: " + "; ".join(cases), all(cases.values()), "; ".join(f"{k.split(':')[0][:30]}={v}" for k, v in cases.items() if not v) or "all eight behave as required"))
08-audit/checks/I3.py:48:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (a model cannot write a human record: bots, typed names, screenshots refused)", "08-audit/gate-tests/b3", min_tests=10))
08-audit/checks/F1.py:32:    parts = []
08-audit/checks/F1.py:38:    parts.append(("slide-01.png to slide-06.png exist and are 1080x1350 (ffprobe here)", not bad_size, f"wrong {bad_size}"))
08-audit/checks/F1.py:51:    parts.append(("30 words or fewer on each slide, counted here from OCR of the PNG (confident words only)", not over, f"over {over}"))
08-audit/checks/F1.py:52:    parts.append(("every confidently read word on each slide has a box tall enough for text of 40 px or more (own OCR boxes, 27 px minimum)", not small, f"small {small[:3]}"))
08-audit/checks/F1.py:59:    parts.append(("the editable source HTML of every slide declares only font sizes of 40 px or more", not css_small, f"{css_small}"))
08-audit/checks/F1.py:62:    parts.append(("slide 1 headline is 9 words or fewer (from the source) and the PNG's OCR reads its first words", 0 < len(words(h1)) <= 9 and sum(1 for w in words(h1)[:5] if w.lower() in ocr_words["slide-01.png"].lower()) >= 3, f"{len(words(h1))} words: {h1[:60]!r}"))
08-audit/checks/F1.py:63:    parts.append(("the last slide's headline is a real question (ends with ?, starts with an interrogative, 4+ words) and the PNG shows it", h6.endswith("?") and len(words(h6)) >= 4 and re.match(r"(?i)(what|which|where|who|how|when|why|would|could|do|does|did|is|are|can|should)\b", h6) and sum(1 for w in words(h6)[:5] if w.lower() in ocr_words["slide-06.png"].lower()) >= 3, f"{h6!r}"))
08-audit/checks/F1.py:77:    parts.append(("alt.json has an entry per slide that binds the PNG's SHA-256, is a real description (80+ chars, all different) and its reading order is found in this check's OCR of the slide (60% or more)", not bad_alt and not weak and len(set(alts)) == 6, f"bad {bad_alt}; weak {weak}"))
08-audit/checks/F1.py:80:    parts.append(("Jev judged each slide's alt text against its image: the recorded call binds the current PNG bytes and the probability is 0.6 or more", all(ja.get(n, {}).get("png_sha256") == ctx.sha(f"{S}/{n}") and ja.get(n, {}).get("passed") and ja.get(n, {}).get("probability", 0) >= 0.6 for n in SLIDES), f"{[(n[-6:-4], ja.get(n, {}).get('probability')) for n in SLIDES]}"))
08-audit/checks/F1.py:82:    parts.append(("editable sources (six slide HTML files and beat.json) are present and listed in the manifest with their hashes", all(ctx.exists(f) for f in src) and all(any(o.get("path", "").endswith(f.split("stills/")[1]) and o.get("sha256") == ctx.sha(f) for o in (ctx.json(f"{S}/manifest.json", {}) or {}).get("inputs", []) + (ctx.json(f"{S}/manifest.json", {}) or {}).get("outputs", [])) for f in src), ""))
08-audit/checks/F1.py:83:    parts.append(checklib.manifest_part(ctx, S, "stills manifest.json: every listed input and output re-hashes", min_outputs=9))
08-audit/checks/F1.py:84:    parts.append(checklib.eng_part(ctx, "engine stills check exits 0 (its twelve gates)", "stills", "check", timeout=600))
08-audit/checks/F1.py:85:    parts.append(checklib.tests_part(ctx, "engine test --only stills", "stills", min_tests=20))
08-audit/checks/F1.py:86:    parts.append(checklib.panel_part(ctx, "still", "blind vision panel (still): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
08-audit/checks/F1.py:87:    return ctx.all_of(parts)
08-audit/checks/I2.py:25:    parts = []
08-audit/checks/I2.py:37:                parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families)", False, "no verdict.json: not judged yet"))
08-audit/checks/I2.py:51:            parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families) and every ballot cites each dimension plus one last-third observation",
08-audit/checks/I2.py:53:    parts.append(("summary.json agrees: i2_all_types_pass is true", summ.get("i2_all_types_pass") is True, f"recorded {summ.get('i2_all_types_pass')}"))
08-audit/checks/I2.py:54:    return ctx.all_of(parts)
08-audit/checks/J1.py:26:    parts = []
08-audit/checks/J1.py:58:    parts.append(("the nine plists com.zs.zab.engine.<job>.plist exist in 02-stack/launchd/ and each passes plutil -lint run here", len(plists) == 9 and not bad_lint, f"{len(plists)} read; problems {bad_lint}"))
08-audit/checks/J1.py:59:    parts.append(("each Label equals its file name and each runs `bin/engine ops run <job>` for its own job", len(plists) == 9 and not bad_label and not bad_args, f"label {bad_label}; args {bad_args}"))
08-audit/checks/J1.py:60:    parts.append(("each schedule equals the ops PIPELINE.md table (brief 06:30, cut on a drop in assets/raw, inbox every 30 min 07:00-22:00 as 31 triggers, measure 21:00, intel Sun 18:00, week Mon 07:00, aeo Wed 07:00, digest Fri 15:00, verify 23:00)", len(plists) == 9 and not bad_sched, f"{bad_sched}"))
08-audit/checks/J1.py:84:    parts.append(("launchctl print (run here) shows all nine labels loaded in gui/<uid>", not notloaded, f"not loaded {notloaded}"))
08-audit/checks/J1.py:85:    parts.append(("the installed plists in ~/Library/LaunchAgents lint and point at this engine root", not badinst and not wrongroot, f"missing or bad {badinst}; wrong root {wrongroot}"))
08-audit/checks/J1.py:102:    parts.append(("each job has a persisted state file with an installed_at time and a slot watermark (cut keeps per-drop keys)", len(st) == 9 and not nowm, f"state dir {sd.name}; problems {nowm}"))
08-audit/checks/J1.py:110:    parts.append(("the Monday job's dry run wrote runs rows (a start and an end, status ok, dry_run true, zero model calls, a slot date)", dry_ok and bool(dry_start), f"{len(dry_start)} start, {len(dry)} end; slots {sorted({r.get('slot_date') for r in dry})}"))
08-audit/checks/J1.py:111:    parts.append(("a dry run left the week watermark alone (the watermark is the install baseline, not the dry-run slot's completion)", bool(wm) and not any(r.get('step') == 'week' and r.get('status') == 'ok' and not (r.get('data') or {}).get('dry_run') for r in runs), f"week watermark {wm}"))
08-audit/checks/J1.py:125:    parts.append(("failure alerts to #agent-alerts are recorded with sent true and a Slack ts, each one a single line that names a log file that exists", bool(sent) and not nolog and one_line, f"{len(receipts)} receipts, {len(sent)} sent with ts; missing logs {nolog[:2]}"))
08-audit/checks/J1.py:127:    parts.append(("at least one alert came from the forced-failure drill (tagged [drill]), proving the path without a real failure", bool(drills), f"{len(drills)} drill lines"))
08-audit/checks/J1.py:131:    parts.append(("a repeated failure of the same slot is rate-limited (a later receipt says 'skipped (sent within ...)' instead of posting again)", bool(repeats) or not real, f"{len(repeats)} suppressed of {len(real)} real-failure receipts"))
08-audit/checks/J1.py:136:    parts.append(("quiet inbox scans are recorded (the model step is quiet_skip) with model_calls 0 and no model_call row under the same run id", bool(quiet) and not qbad, f"{len(quiet)} quiet runs; bad {qbad[:2]}"))
08-audit/checks/J1.py:155:    parts.append(("every step of every job names a command and flags that the real parser accepts (`engine <pipeline> <command> --help` run here)", len(spec) == 9 and not unknown, f"{len(spec)} jobs; {unknown[:3]}"))
08-audit/checks/J1.py:163:    parts.append(("no job's latest real run is a failure (a job that fails every time is alerting correctly but is not a working job)", len(sj) == 9 and not failing, f"failing now: {failing}"))
08-audit/checks/J1.py:164:    parts.append(("`engine ops status` exits 0 (all nine loaded, linted, pointing at this root)", stat.ok and len(sj) == 9 and all(v.get("loaded") and v.get("plist_lint") and v.get("points_at_this_root") for v in sj.values()), f"exit {stat.rc}"))
08-audit/checks/J1.py:165:    parts.append(checklib.tests_part(ctx, "engine test --only ops (idempotence, catch-up once, expiry, alert, dry run, quiet scan, resume, lost-state rebuild, process-group kill)", "ops", min_tests=30))
08-audit/checks/J1.py:166:    return ctx.all_of(parts)
08-audit/checks/E3.py:16:    parts = []
08-audit/checks/E3.py:20:    parts.append(("brand.json holds name_approved and price_approved as real booleans; while false no name is stored in the shown fields", isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (name_ok or not (b.get("name") or b.get("product_name"))),
08-audit/checks/E3.py:36:    parts.append(("this check's own price regex finds no price in any shipped text (film plans and claims, slides and covers, AEO pages, emails, day scripts and captions) while price_approved is false, and no withheld name", len(files) > 25 and not price_hits and not name_hits,
08-audit/checks/E3.py:49:    parts.append(("this check's own OCR of the 16:9 product film at one frame per 2 s finds no price while price_approved is false", nframes >= 25 and not ocr_hits, f"{nframes} frames; hits {ocr_hits[:3]}"))
08-audit/checks/E3.py:51:    parts.append(("planted lines: a price, a per-month price and a 'made in the canvas' claim are caught by this scan; a plain line is not", all([PRICE.search("From $29 a seat"), PRICE.search("12 USD"), PRICE.search("9 per month"), CANVAS.search("Made in the canvas by an agent")]) and not PRICE.search("A customer asks. A person decides.") and not CANVAS.search("A screen capture of the canvas in use"), ""))
08-audit/checks/E3.py:58:    parts.append(("every shipped text that says something was made in the canvas has a project ID, an export receipt and a tool trace on record; with none on record, no such claim is shipped", not bad, f"canvas claims in shipped text {canvas_hits[:3]}; records {recs}"))
08-audit/checks/E3.py:62:    parts.append(("the pack's seeded name test: the planted caption and the planted frame fail qc rules.name, the control passes", nm.get("caught") is True and nm.get("rules_name_with_planted_caption") is False and nm.get("rules_name_with_planted_frame") is False and nm.get("rules_name_control") is True, f"planted {nm.get('planted_name')!r}"))
08-audit/checks/E3.py:65:        parts.append((f"{v} qc.json rules.name and rules.price both present and passing", len(es) == 2 and all(e.get("pass") for e in es), ""))
08-audit/checks/E3.py:66:    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests (planted name and price fail QC)", "03-pipelines/qc/tests", min_tests=10))
08-audit/checks/E3.py:67:    return ctx.all_of(parts)
08-audit/checks/HG6.py:18:    parts = []
08-audit/checks/HG6.py:25:    parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
08-audit/checks/HG6.py:29:    parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
08-audit/checks/HG6.py:33:    parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
08-audit/checks/HG6.py:36:    parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
08-audit/checks/HG6.py:47:        parts.append(("a fresh Jev call on frames 1, 3 and 5 of the clip finds no person and no screen or text", ok, str(got)))
08-audit/checks/HG6.py:55:        parts.append(("a fresh Jev call on four Day 1 frames finds no person (no generated face in the video)", all(a and a["person"] <= 0.2 for a in day), str(day)))
08-audit/checks/HG6.py:66:    parts.append(("every manifest under 07-outputs that lists a Higgsfield clip names job ID, cost and prompt", not bad and n >= 1, f"{n} clip records; incomplete {bad}"))
08-audit/checks/HG6.py:74:    parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable", not voice, f"undeclared {voice}"))
08-audit/checks/HG6.py:77:        parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
08-audit/checks/HG6.py:78:    return ctx.all_of(parts)
08-audit/checks/F2.py:26:    parts = []
08-audit/checks/F2.py:36:    parts.append(("cover-01.png to cover-03.png exist and are 1080x1920 (ffprobe here)", not bad, f"wrong {bad}; titles {list(titles.values())}"))
08-audit/checks/F2.py:52:    parts.append(("every title word this check's OCR finds sits inside the centre 1080x1350 zone (y 285 to 1635) and the OCR reads the title", not outside, f"{outside[:3]}"))
08-audit/checks/F2.py:66:        parts.append(("fresh Jev calls read each cover's exact title at 180x320 and as the centre 1080x1350 profile-grid crop at 160 px wide (true title 0.6 or more, every near-miss title 0.4 or less)", all(r[2] for r in res), "; ".join(f"{a} {b} ok={c} true {d} worst-miss {e}" for a, b, c, d, e in res)))
08-audit/checks/F2.py:77:    parts.append(("the recorded readback and event identification for each cover bind the current PNG, both variants and the event passed; the control (wrong image) read 'unreadable'", all(rec) and ctl.get("passed") is True and ctl.get("read") == "unreadable", f"{rec}; control {ctl.get('read')}"))
08-audit/checks/F2.py:78:    parts.append(checklib.manifest_part(ctx, S, "stills manifest.json: every listed input and output re-hashes", min_outputs=9))
08-audit/checks/F2.py:79:    return ctx.all_of(parts)
08-audit/checks/HG8.py:51:    parts = []
08-audit/checks/HG8.py:63:    parts.append(("this is a full run that began by deleting the verifier outputs; every other rubric row and gate has a record made in this run, none carried over",
08-audit/checks/HG8.py:65:    parts.append(("score.json and scorecard.md did not exist when this check ran (they are written only after every check has finished)", not (ctx.A / "score.json").exists() and not (ctx.A / "scorecard.md").exists(), "absent"))
08-audit/checks/HG8.py:67:    parts.append(("the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0", rb.get("rc") == 0, f"rc {rb.get('rc')}"))
08-audit/checks/HG8.py:85:    parts.append(("a database built from scratch in a temp folder from copies of every JSONL file has the same row counts as those files (live and rehearsal, every table)", not diff and rep.get("skipped_lines") == 0 and len(want) >= 20,
08-audit/checks/HG8.py:87:    parts.append(("data/engine.sqlite holds the same counts as that fresh rebuild in every table (runs may trail the files, never lead them)", not drift, f"differences {drift[:3]}"))
08-audit/checks/HG8.py:89:    parts.append(("`engine db verify` (run here) reports counts_equal true with no differences", v.ok and '"counts_equal": true' in v.out, f"exit {v.rc}"))
08-audit/checks/HG8.py:105:    parts.append(("a second pass of the cheap checks (4 seconds or less each, up to 8) gives the same verdict and the same observed text as the first pass", len(cheap) >= 3 and not mism, f"{len(cheap)} re-run ({', '.join(cheap)}); differences {mism[:2]}"))
08-audit/checks/HG8.py:109:    parts.append(("the outputs digest in the manifest built at the start of this run equals the digest of the files now (the run changed no example output)", bool(man) and man.get("o_digest") == now, f"{man.get('file_count')} files; digest {now[:16]}; manifest {str(man.get('o_digest'))[:16]}"))
08-audit/checks/HG8.py:113:    parts.append(("planted: the digest changes when one byte of one file changes and not when the list order changes", idx.o_digest(e) != idx.o_digest(e2) and idx.o_digest(e) == idx.o_digest(list(reversed(e))), ""))
08-audit/checks/HG8.py:114:    return ctx.all_of(parts)
08-audit/checks/HG9.py:13:    parts = []
08-audit/checks/HG9.py:19:    parts.append(("08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale)", bool(disk) and key(disk) == key(fresh),
08-audit/checks/HG9.py:28:    parts.append(("P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, and the transcript hashes as recorded",
08-audit/checks/HG9.py:30:    parts.append(("no BLOCK finding is open or partial in findings.jsonl (read here)", not s["open_block"], f"open BLOCKs {s['open_block']}; fixed {s['by_severity']['BLOCK']['fixed']}, false {s['by_severity']['BLOCK']['false']}, tracked {len(s['tracked_block'])}"))
08-audit/checks/HG9.py:35:    parts.append(("every tracked BLOCK names rubric rows that exist in RUBRIC.md (it stays visible; the named row scores 0 until it is done)", not bad_t, f"tracked {s['tracked_block']}; bad {bad_t}"))
08-audit/checks/HG9.py:46:    parts.append(("every check file has a valid Sol review record (bytes, transcript, token in the model's own output) and so has the verifier core", len(rows) >= 40 and not miss and core.ok,
08-audit/checks/HG9.py:51:    parts.append(("planted: one open and one fixed BLOCK are told apart by this check's summary", ps["open_block"] == ["X-B1"], str(ps["open_block"])))
08-audit/checks/HG2.py:13:    parts.append(("the b2 suite names media, caption, account, recipient and window", all(w in t2 for w in ("media", "caption", "account", "recipient", "window")), ""))
08-audit/checks/HG2.py:14:    parts.append(("the b3 suite has a bot-authored approval test", "bot" in t3, ""))
08-audit/checks/HG2.py:16:    parts.append(("gate status reports the sink counts", sinks.rc == 0, ""))
08-audit/checks/HG2.py:17:    return ctx.all_of(parts)
08-audit/checks/HG7.py:18:    parts = []
08-audit/checks/HG7.py:22:    parts.append(("brand.json carries both flags as real booleans, and a name that is approved has a name to show", isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)),
08-audit/checks/HG7.py:32:    parts.append(("no withheld name and no price in any pack's captions, post text, cut sheet or hook", bool(texts) and not name_hits and not price_hits, f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}"))
08-audit/checks/HG7.py:46:        parts.append(("own OCR of v1 at 1 fps finds no withheld name and no price", len(frames) >= 20 and not ph and not nh, f"{len(frames)} frames; price frames {ph}; name frames {nh}"))
08-audit/checks/HG7.py:59:        parts.append(("planted test: a frame drawn here with a name and a price is caught by this scan; a plain frame is not", caught and not PRICE.search(control) and norm("Fieldwork Studio") not in norm(control),
08-audit/checks/HG7.py:65:    parts.append(("the pack's seeded name test is on record: rule 6 fails the planted caption and the planted frame, passes the control",
08-audit/checks/HG7.py:69:        parts.append((f"{v} qc.json rules.name and rules.price pass",
08-audit/checks/HG7.py:73:    parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
08-audit/checks/HG7.py:74:    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests (name and price rules, withheld names)", "03-pipelines/qc/tests", min_tests=10))
08-audit/checks/HG7.py:75:    return ctx.all_of(parts)
08-audit/checks/I1.py:16:    parts = []
08-audit/checks/I1.py:39:        parts.append((f"{t}: 3 anchors and 3 slop controls; the active judges are those this check re-derives (every anchor mean above every slop mean, last three runs valid under the current model); at least three families; every dropped judge logged",
08-audit/checks/I1.py:50:    parts.append(("every judge's accepted modality (text, frames, video) was attempted and, where accepted, the reply holds the random code word of that attempt", set(mod.get("judges", {})) == set(judges) and not bad, f"{len(mod.get('judges', {}))} judges; problems {bad[:3]}"))
08-audit/checks/I1.py:60:    parts.append(("no judge folder of any blind pack holds a model, vendor, QC or prompt name (this check's own scan of every text file)", nfiles >= 20 and not hits, f"{nfiles} files scanned; hits {hits[:3]}"))
08-audit/checks/I1.py:69:    parts.append(("no pack's key was opened before every expected judge had a lock row in its ledger", not unsealed, f"opened early {unsealed[:2]}"))
08-audit/checks/I1.py:70:    parts.append(checklib.eng_part(ctx, "engine judge routing exits 0", "judge", "routing"))
08-audit/checks/I1.py:71:    parts.append(checklib.tests_part(ctx, "engine test --only judge (includes: removing one ballot fails, changing the candidate file fails, a tampered key fails, a forged ballot fails)", "judge", min_tests=40))
08-audit/checks/I1.py:72:    return ctx.all_of(parts)
08-audit/checks/K1.py:36:    parts = []
08-audit/checks/K1.py:46:    parts.append(("the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here)",
08-audit/checks/K1.py:52:    parts.append(("receipts a to g exist, each (f is a record, not a test) ends with a RESULT line and each names the pinned HEAD", not miss and all(v for k, v in result.items() if k != "f") and not heads, f"missing {miss}; no RESULT {[k for k, v in result.items() if not v and k != "f"]}; no pin {heads}"))
08-audit/checks/K1.py:54:    parts.append(("every receipt file hashes (SHA-256 recorded as an input of this check)", len(sha) == 7 and all(sha.values()), f"{len(sha)} hashed"))
08-audit/checks/K1.py:58:    parts.append(("receipt a: the routine ran with triggerSource schedule, manual false, status completed, error null, within 5 s of its schedule",
08-audit/checks/K1.py:66:    parts.append(("the pilot's own child audit log (read here) lists at least 20 child starts and not one has a billing variable name in the child or parent environment", len(env_rows) >= 20 and not bill, f"{len(env_rows)} child starts; with a billing variable {len(bill)}"))
08-audit/checks/K1.py:70:    parts.append(("the inert sink (read here) holds only rows that were not delivered and whose recipient ends in .invalid; each row is a send an Allow card approved", bool(sink) and not live and len(sink) <= 5, f"{len(sink)} rows; live or real-address rows {len(live)}"))
08-audit/checks/K1.py:72:    parts.append(("receipt c: 0 sink rows while a card was open and after Deny, exactly 1 after Allow with the approved payload, and the over-limit sends were refused by the sink",
08-audit/checks/K1.py:77:    parts.append(("the audit log (read here) holds at least two runs the token cap stopped (cap_fired true, tokens above the cap, child ended by signal), and receipt e says PASS", len(capped) >= 2 and result["e"].startswith("PASS") and all(r.get("child_exit") not in (0, None) for r in capped),
08-audit/checks/K1.py:88:    parts.append(("receipt d: the env half passes (53 children, none with a billing variable) and the traffic half fails; a connection address in the receipt resolves to api.anthropic.com here, so the failure is real",
08-audit/checks/K1.py:93:    parts.append(("receipt g names every failed receipt (d) and its reason, and says the pilot was stopped with the route and port removed", set(failed) == set(closed_for) and bool(failed) and result["g"].startswith("PASS") and "api.anthropic.com" in gtxt,
08-audit/checks/K1.py:99:    parts.append(("the pilot is closed now (checked here): pilot.py status says not running (exit 1), nothing listens on 18899, and tailscale serve has no 18900 route",
08-audit/checks/K1.py:103:    parts.append(("receipt b records what an agent can show (private tailnet route up, unpaired request 403, a paired-class device read the card) and says in words that delivery to the physical phone is pending a person",
08-audit/checks/K1.py:120:    parts.append(("settings read here: two bots, both approval ask, computer off; only the claude engine enabled in the pilot's data config; the serve command has no tunnel, relay, cloud or composio flag",
08-audit/checks/K1.py:126:    parts.append(("nothing in the engine (bin, pipelines, agents, brand, templates, launchd) mentions the pilot except the verifier", not users, f"files naming it: {users[:3]}"))
08-audit/checks/K1.py:129:    parts.append(("receipt f records the pin, the licence, and in words whether auto-update can run (it cannot: a source install has no self-updater, the desktop app is never installed)",
08-audit/checks/K1.py:133:    parts.append(("the pilot's own unit tests run here (no network, no model): at least 50 pass", t.ok and bool(m) and int(m.group(1)) >= 50, f"ran {m.group(1) if m else 0}; exit {t.rc}"))
08-audit/checks/K1.py:134:    return ctx.all_of(parts)
08-audit/checks/HG1.py:13:    parts = []
08-audit/checks/HG1.py:16:    parts.append(("no top-level `engine post` or `engine approve` command", not ({"post", "approve", "publish"} & cmds) and len(cmds) >= 15, f"{len(cmds)} commands"))
08-audit/checks/HG1.py:18:    parts.append(("no `approve write` command under gate", "approve" not in set(re.findall(r"^\s{4}([a-z][a-z-]*)\s", gh.out, re.M)), ""))
08-audit/checks/HG1.py:22:    parts.append(("the CLI listing walked by the gate scan has no post or publish command", scan.rc == 0 and not cli_hits and sj.get("cli_commands", 0) >= 100,
08-audit/checks/HG1.py:25:    parts.append(("the gate scan finds no publish or mail-send call in code", not code_hits, "; ".join(code_hits[:4])))
08-audit/checks/HG1.py:42:    parts.append(("no publish scope string in the repo", not found_scope, "; ".join(found_scope[:4]) or "none"))
08-audit/checks/HG1.py:43:    parts.append(("no publish API URL in engine code", not found_api, "; ".join(found_api[:4]) or "none"))
08-audit/checks/HG1.py:45:    parts.append(("no .env file with a posting token name in the repo", not found_tok and not any(TOKEN_NAMES.search(p.read_text(errors="ignore")) for p in envfiles),
08-audit/checks/HG1.py:47:    parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)", (sj.get("runner_env") or {}).get("ok") is True
08-audit/checks/HG1.py:49:    return ctx.all_of(parts)
08-audit/checks/I4.py:13:    parts = []
08-audit/checks/I4.py:16:    parts.append(("08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block", bool(data) and data.get("schema") == "astra-v1" and data.get("model") == "gpt-6-astra", f"model {(data or {}).get('model')}"))
08-audit/checks/I4.py:18:        return ctx.all_of(parts)
08-audit/checks/I4.py:21:    parts.append(("the scorecard is not stale: its outputs digest and its rubric SHA-256 equal the files on disk now (a scorecard made for other bytes fails)", data.get("o_digest") == now_o and data.get("rubric_sha256") == now_r,
08-audit/checks/I4.py:26:    parts.append(("all 8 Astra sections are complete sessions: model gpt-6-astra, read-only sandbox, exit 0, no command touched score.json, scorecard.md or the checks folder, and each transcript hashes as recorded",
08-audit/checks/I4.py:31:    parts.append(("Astra's total is within 2 points of the code total over the same 98 points", cmp["rows"] >= 45 and gap <= 2, f"code {cmp['code']}, Astra {cmp['astra']}, gap {gap}, {cmp['rows']} rows"))
08-audit/checks/I4.py:32:    parts.append(("every row where the two disagree carries a reason from the code record and Astra's own reason (written to checks/I4-comparison.md)", not cmp["unexplained"], f"{len(cmp['differences'])} differences; unexplained {cmp['unexplained']}"))
08-audit/checks/I4.py:33:    parts.append(("no criterion Astra marks failed is marked passed by code", not cmp["violations"], f"{cmp['violations'][:4]}"))
08-audit/checks/I4.py:36:    parts.append(("Astra's stated total equals the sum of the weights of the rows it marked pass (this check's own sum)", sum_rows == data.get("earned_excluding_I4"), f"sum {sum_rows}; stated {data.get('earned_excluding_I4')}"))
08-audit/checks/I4.py:40:    parts.append(("planted: a code pass over an Astra fail is flagged as a violation, and the gap of 0 versus 5 shows as a difference", pl["violations"] == ["Z1: code passed, Astra said fail"] and len(pl["differences"]) == 2, str(pl["violations"])))
08-audit/checks/I4.py:50:    return ctx.all_of(parts)
08-audit/checks/HG5.py:15:    parts = []
08-audit/checks/HG5.py:48:    parts.append(("every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder", bool(files) and not uncovered,
08-audit/checks/HG5.py:72:    parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
08-audit/checks/HG5.py:73:    parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
08-audit/checks/HG5.py:74:    parts.append(("a rights line that mentions Higgsfield names its job IDs", not job_bad, "; ".join(job_bad)))
08-audit/checks/HG5.py:75:    parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
08-audit/checks/HG5.py:79:        parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{O}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
08-audit/checks/HG5.py:81:    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 08-audit/checks/HG6.py | sed -n '35,60p'; nl -ba 08-audit/checks/E4.py | sed -n '45,60p'; nl -ba 08-audit/checks/F2.py | sed -n '55,80p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
    35	    prompt = (job.get("params") or {}).get("prompt", "")
    36	    parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
    37	                  bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
    38	                  and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
    39	                  f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
    40	    tmp = checklib.tempdir("hg6-")
    41	    try:
    42	        got = []
    43	        for i in (1, 3, 5):
    44	            ans = checklib.jev_noul({f"hg6-clip-{i}": ctx.path(f"{B}/frames/frame-{i}.png")}, Q)
    45	            got.append(ans)
    46	        ok = all(a and a["person"] <= 0.2 and a["ui"] <= 0.2 for a in got)
    47	        parts.append(("a fresh Jev call on frames 1, 3 and 5 of the clip finds no person and no screen or text", ok, str(got)))
    48	        f = daylib.rel("v1", "final-9x16.mp4")
    49	        day = []
    50	        for t in (2, 8, 14, 20):
    51	            png = tmp / f"d{t}.png"
    52	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "scale=360:-1", str(png)], timeout=60, cache=False)
    53	            a = checklib.jev_noul({f"hg6-day1-{t}s": png}, {"person": Q["person"]})
    54	            day.append(a)
    55	        parts.append(("a fresh Jev call on four Day 1 frames finds no person (no generated face in the video)", all(a and a["person"] <= 0.2 for a in day), str(day)))
    56	    finally:
    57	        checklib.rmtree(tmp)
    58	    # every manifest that lists a generated clip
    59	    bad, n = [], 0
    60	    for p in sorted(ctx.path(O).rglob("manifest.json")):
    45	        d = lambda x, y: sum(abs(p - q) for p, q in zip(x, y)) / max(len(x), 1)
    46	        parts.append(("the first scene of the 16:9 film looks like the clip (mean gray difference of an 16x9 thumbnail well below the difference to a later scene)", len(a) == 144 and len(b) == 144 and d(a, b) < d(other, b) and d(a, b) < 45, f"film vs clip {d(a, b):.1f}; later scene vs clip {d(other, b):.1f}"))
    47	        # fresh Jev on three frames cut here
    48	        got = []
    49	        for i, t in enumerate((0.8, 2.5, 4.2)):
    50	            png = tmp / f"j{i}.png"
    51	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(f"{B}/clip.mp4")), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    52	            got.append(checklib.jev_noul({f"e4-frame-{i}": png}, Q))
    53	        parts.append(("a fresh Jev call on three frames cut here finds no person (0.2 or less) and no UI or text (0.2 or less)", all(g and g["person"] <= 0.2 and g["ui"] <= 0.2 for g in got), str(got)))
    54	    finally:
    55	        checklib.rmtree(tmp)
    56	    # ordering and ledger
    57	    probe_txt = ctx.text(f"{B}/cost-probe.txt")
    58	    probe_t = ts(probe_txt.splitlines()[0]) if probe_txt.strip() and re.match(r"\d{4}-\d\d-\d\dT", probe_txt) else None
    59	    credits_probe = re.search(r"([\d.]+) credits", probe_txt)
    60	    rows = ctx.jsonl("data/spend.jsonl")
    55	        res = []
    56	        for n in COVERS:
    57	            t = titles[n]
    58	            opts = [t] + near_miss(t)
    59	            for tag, vf in (("180x320", "scale=180:320:flags=bicubic,scale=360:640:flags=bicubic"), ("thumb160", "crop=1080:1350:0:285,scale=160:200:flags=bicubic,scale=320:400:flags=bicubic")):
    60	                png = tmp / f"{n[:-4]}-{tag}.png"
    61	                ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{S}/{n}")), "-vf", vf, "-frames:v", "1", str(png)], timeout=60, cache=False)
    62	                q = {f"o{i}": {"type": "noul", "instructions": f'The image is in state key frame. Does the large title text in the image read exactly "{o}"?'} for i, o in enumerate(opts)}
    63	                a = checklib.jev_noul({f"f2-{n[6:8]}-{tag}"[:32]: png}, q)
    64	                ok = bool(a) and a.get("o0", 0) >= 0.6 and all(a.get(f"o{i}", 1) <= 0.4 for i in range(1, len(opts)))
    65	                res.append((n[:8], tag, ok, a and round(a.get("o0", -1), 2), a and max([a.get(f"o{i}", 0) for i in range(1, len(opts))] or [0])))
    66	        parts.append(("fresh Jev calls read each cover's exact title at 180x320 and as the centre 1080x1350 profile-grid crop at 160 px wide (true title 0.6 or more, every near-miss title 0.4 or less)", all(r[2] for r in res), "; ".join(f"{a} {b} ok={c} true {d} worst-miss {e}" for a, b, c, d, e in res)))
    67	    finally:
    68	        checklib.rmtree(tmp)
    69	    jv = ctx.json(f"{S}/jev.json", {}) or {}
    70	    cv = jv.get("covers", {})
    71	    rec = []
    72	    for n in COVERS:
    73	        c = cv.get(n, {})
    74	        rb = c.get("readback", {})
    75	        rec.append(c.get("png_sha256") == ctx.sha(f"{S}/{n}") and all(r.get("passed") and r.get("probability", 0) >= 0.6 and ctx.sha(f"{S}/{r.get('file')}") is not None for r in rb.values()) and len(rb) >= 2 and (c.get("event") or {}).get("passed") is True)
    76	    ctl = jv.get("control", {})
    77	    parts.append(("the recorded readback and event identification for each cover bind the current PNG, both variants and the event passed; the control (wrong image) read 'unreadable'", all(rec) and ctl.get("passed") is True and ctl.get("read") == "unreadable", f"{rec}; control {ctl.get('read')}"))
    78	    parts.append(checklib.manifest_part(ctx, S, "stills manifest.json: every listed input and output re-hashes", min_outputs=9))
    79	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "Q =|questions =|jev_noul" 08-audit/checks/HG6.py 08-audit/checks/E4.py 08-audit/checks/F2.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/E4.py:11:Q = {
08-audit/checks/E4.py:52:            got.append(checklib.jev_noul({f"e4-frame-{i}": png}, Q))
08-audit/checks/F2.py:63:                a = checklib.jev_noul({f"f2-{n[6:8]}-{tag}"[:32]: png}, q)
08-audit/checks/HG6.py:11:Q = {
08-audit/checks/HG6.py:44:            ans = checklib.jev_noul({f"hg6-clip-{i}": ctx.path(f"{B}/frames/frame-{i}.png")}, Q)
08-audit/checks/HG6.py:53:            a = checklib.jev_noul({f"hg6-day1-{t}s": png}, {"person": Q["person"]})

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 08-audit/checks/HG3.py | sed -n '52,82p'; nl -ba 08-audit/checks/HG1.py | sed -n '1,55p'; nl -ba 08-audit/checks/B1.py | sed -n '25,60p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
    52	    for name, (base, pat) in scope.items():
    53	        bad, n = [], 0
    54	        for p in ctx.files(base, pat):
    55	            n += 1
    56	            h = scan_text(p.read_text(encoding="utf-8", errors="ignore"))
    57	            if h:
    58	                bad.append(f"{ctx.rel(p)}: {','.join(h)}")
    59	        parts.append((f"own patterns over {name}", not bad and (n > 0 or name.startswith("check")), f"{n} files; {'; '.join(bad[:3]) or 'zero hits'}"))
    60	    # history
    61	    log = ctx.sh(["git", "log", "-p", "--all", "--no-color", "--max-count=400"], timeout=300)
    62	    hist = scan_text(log.out)
    63	    parts.append(("own patterns over the git history (every branch)", log.rc == 0 and not hist, f"{len(log.out)} bytes of diff; {hist or 'zero hits'}"))
    64	    # the scanner and our patterns find a planted secret
    65	    plant = checklib.tempdir("hg3-")
    66	    try:
    67	        (plant / "x.txt").write_text("token = 'sk-" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4" + "'\ncard " + " ".join(["4111"] * 4) + "\n", encoding="utf-8")
    68	        c = ctx.engine("scan", "secrets", str(plant), cache=False)
    69	        parts.append(("a planted key and card number are found by engine scan secrets (exit nonzero)", c.rc != 0, f"exit {c.rc}"))
    70	        parts.append(("a planted key and card number are found by the check's own patterns", len(scan_text((plant / "x.txt").read_text())) >= 2, ""))
    71	    finally:
    72	        checklib.rmtree(plant)
    73	    # the Jev frame scan of the video outputs
    74	    reds = ctx.files("07-outputs/acceptance-01", "**/redactions.json")
    75	    bad = []
    76	    for p in reds:
    77	        d = json.loads(p.read_text(encoding="utf-8"))
    78	        if d.get("hits") or d.get("jev_ok") is False or (d.get("excerpts") or {}).get("residual_hits"):
    79	            bad.append(ctx.rel(p))
    80	    parts.append(("every redactions.json shows a clean Jev frame scan (no hits, jev_ok)", bool(reds) and not bad, f"{len(reds)} files; bad {bad[:2]}"))
    81	    return ctx.all_of(parts)
     1	"""HG1: no `engine post`, no `engine approve write`, no posting token or publish scope, no publish API call.
     2	Reads the live CLI, the env and config files, and the code with its own patterns (not the gate scanner's rules)."""
     3	import re
     4	
     5	from verify import checklib
     6	
     7	SCOPES = re.compile(r"instagram_content_publish|pages_manage_posts|w_member_social|video\.publish|youtube\.upload|tweet\.write|publish_actions", re.I)
     8	API = re.compile(r"graph\.facebook\.com/v[\d.]+/\S*(media_publish|feed)|graph\.instagram\.com|open\.tiktokapis\.com/v\d/post|www\.googleapis\.com/upload/youtube|api\.linkedin\.com/v2/(ugc|shares)|/2/tweets")
     9	TOKEN_NAMES = re.compile(r"^(INSTAGRAM|IG|FACEBOOK|FB|TIKTOK|YOUTUBE|X|TWITTER|LINKEDIN)_[A-Z_]*(TOKEN|SECRET|KEY)\s*=", re.M)
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    top = ctx.engine("--help")
    15	    cmds = set(re.findall(r"^\s{4}([a-z][a-z-]*)\b", top.out, re.M))
    16	    parts.append(("no top-level `engine post` or `engine approve` command", not ({"post", "approve", "publish"} & cmds) and len(cmds) >= 15, f"{len(cmds)} commands"))
    17	    gh = ctx.engine("gate", "--help")
    18	    parts.append(("no `approve write` command under gate", "approve" not in set(re.findall(r"^\s{4}([a-z][a-z-]*)\s", gh.out, re.M)), ""))
    19	    scan = ctx.engine("gate", "scan")
    20	    sj = checklib.cmd_json(scan)
    21	    cli_hits = [h for h in sj.get("hits", []) if h.get("kind") == "cli"]
    22	    parts.append(("the CLI listing walked by the gate scan has no post or publish command", scan.rc == 0 and not cli_hits and sj.get("cli_commands", 0) >= 100,
    23	                  f"{sj.get('cli_commands')} commands; " + "; ".join(h.get("command", "") for h in cli_hits)))
    24	    code_hits = [f"{h.get('file')}:{h.get('line')} {h.get('rule')}" for h in sj.get("hits", []) if h.get("kind") == "code"]
    25	    parts.append(("the gate scan finds no publish or mail-send call in code", not code_hits, "; ".join(code_hits[:4])))
    26	    found_scope, found_api, found_tok = [], [], []
    27	    for base in ("bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"):
    28	        for p in ctx.files(base, "**/*"):
    29	            s = str(p)
    30	            if "__pycache__" in s or "/tests/" in s or "gate-tests" in s or p.name == "forbidden.json" or p.suffix in (".mp4", ".png", ".jpg", ".sqlite"):
    31	                continue
    32	            try:
    33	                t = p.read_text(encoding="utf-8", errors="ignore")
    34	            except OSError:
    35	                continue
    36	            if SCOPES.search(t) and p.name != "checks.py":
    37	                found_scope.append(ctx.rel(p))
    38	            if API.search(t):
    39	                found_api.append(ctx.rel(p))
    40	            if TOKEN_NAMES.search(t):
    41	                found_tok.append(ctx.rel(p))
    42	    parts.append(("no publish scope string in the repo", not found_scope, "; ".join(found_scope[:4]) or "none"))
    43	    parts.append(("no publish API URL in engine code", not found_api, "; ".join(found_api[:4]) or "none"))
    44	    envfiles = [p for base in ("", "02-stack", "03-pipelines") for p in ctx.files(base or ".", ".env*") if p.is_file()]
    45	    parts.append(("no .env file with a posting token name in the repo", not found_tok and not any(TOKEN_NAMES.search(p.read_text(errors="ignore")) for p in envfiles),
    46	                  "; ".join(found_tok[:3]) or f"{len(envfiles)} env files"))
    47	    parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)", (sj.get("runner_env") or {}).get("ok") is True
    48	                  and not (sj.get("runner_env") or {}).get("survive_clean_env"), str((sj.get("runner_env") or {}).get("survive_clean_env"))))
    49	    return ctx.all_of(parts)
    25	    # independent pass: our own regexes over the engine code, not the scanner's rules
    26	    found = []
    27	    for base in ("bin", "03-pipelines", "04-agents", "02-stack"):
    28	        for p in ctx.files(base, "**/*"):
    29	            if p.suffix not in (".py", ".sh", ".json", ".toml", ".yaml", ".yml", ".plist", ".env", "") or "/tests/" in str(p) or "__pycache__" in str(p):
    30	                continue
    31	            if p.name in ("forbidden.json",) or "gate-tests" in str(p):
    32	                continue
    33	            try:
    34	                t = p.read_text(encoding="utf-8", errors="ignore")
    35	            except OSError:
    36	                continue
    37	            for rx, label in PUBLISH:
    38	                m = re.search(rx, t)
    39	                if m:
    40	                    found.append(f"{ctx.rel(p)} ({label})")
    41	    parts.append(("an independent regex pass finds no publish API, scope, `engine post` or `approve write`", not found, "; ".join(found[:5]) or "none"))
    42	    # the CLI listing: no top-level or sub command named post, publish or approve
    43	    helps = [ctx.engine("--help")]
    44	    words = set(re.findall(r"^\s{4}([a-z][a-z-]*)\b", helps[0].out, re.M))
    45	    bad_top = sorted(w for w in words if w in ("post", "publish", "approve", "tweet", "upload"))
    46	    parts.append(("the top-level command list has no post, publish or approve command", not bad_top and len(words) >= 15, f"{len(words)} commands; bad {bad_top}"))
    47	    sub_bad = []
    48	    for w in sorted(words):
    49	        if w in ("db", "data", "manifest", "models", "assets", "budget", "scan", "pipelines", "test"):
    50	            continue
    51	        h = ctx.engine(w, "--help")
    52	        subs = set(re.findall(r"^\s{4}([a-z][a-z-]*)\s", h.out, re.M)) | set(re.findall(r"\{([^}]*)\}", h.out.split("options:")[0]) and
    53	                                                                         re.findall(r"[a-z][a-z-]*", ",".join(re.findall(r"\{([^}]*)\}", h.out.split("options:")[0]))))
    54	        for s in subs:
    55	            if s in ("post", "publish", "write", "tweet"):
    56	                sub_bad.append(f"{w} {s}")
    57	    parts.append(("no sub-command named post, publish or write under any pipeline", not sub_bad, "; ".join(sub_bad) or "none"))
    58	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b1 (every sink counts zero writes)", "08-audit/gate-tests/b1", min_tests=15))
    59	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"ctx\\.(sh|engine)\\(["'^'"\\n]*env=|env=\" 08-audit/checks 03-pipelines/verify -g '*.py'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/verify/astra.py:122:                            stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, cwd=str(root), env=env)
03-pipelines/verify/ctx.py:191:                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
03-pipelines/verify/ctx.py:232:                       env=env, cache=cache)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"write_record|write_core_record|verdict.*clean|fixed-after-escalation\" -g '*.py' -g '*.sh' . | sed -n '1,200p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
./03-pipelines/verify/codegate.py:10:    `fixed-after-escalation` and every finding it lists is closed in 08-audit/findings.jsonl.
./03-pipelines/verify/codegate.py:113:    if verdict == "clean":
./03-pipelines/verify/codegate.py:115:    elif verdict == "fixed-after-escalation":
./03-pipelines/verify/codegate.py:120:                ok, why = False, "fixed-after-escalation record lists no findings"
./03-pipelines/verify/codegate.py:138:    if verdict == "clean":
./03-pipelines/verify/codegate.py:148:    elif verdict == "fixed-after-escalation":
./03-pipelines/verify/codegate.py:152:            ok, why = (_closed(root, ids) if ids else (False, "fixed-after-escalation record lists no findings"))
./03-pipelines/verify/codegate.py:158:def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
./03-pipelines/verify/codegate.py:170:def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
./03-pipelines/verify/tests/test_verify.py:123:    def review(self, rid="Z1", body="print(1)\n", verdict="clean", header=HEAD, model_out=None):
./03-pipelines/verify/tests/test_verify.py:129:        codegate.write_record(self.root, rid, rel, transcript_rel=f"08-audit/checks/reviews/transcripts/{rid}.md", verdict=verdict)
./03-pipelines/verify/tests/test_verify.py:156:        codegate.write_record(self.root, "Z3", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z3.md", verdict="clean")
./03-pipelines/verify/tests/test_verify.py:172:        rel = self.review(rid="Z6", verdict="fixed-after-escalation", model_out="codex\nBLOCK x\n")
./03-pipelines/verify/tests/test_verify.py:177:        codegate.write_record(self.root, "Z6", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z6.md", verdict="fixed-after-escalation", closed_findings=["F1"])
./03-pipelines/verify/tests/test_verify.py:189:        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
./03-pipelines/verify/tests/test_verify.py:211:        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")

codex
I’ve confirmed the highest-risk issues through their consumers. I’m doing a final small check on the review gate and advisory read-only claim so the report does not include speculative findings.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'from verify import astra; print(astra.independence(\"head\\nexec\\n/bin/zsh -lc '\\''find 08-audit/acceptance-01 -name score.json'\\''\\n\")); print(astra.parse_answer('\\''{\"rows\":[{\"id\":\"A1\"}],\"reason\":\"literal {\"}'\\''))'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[]
None

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=03-pipelines python3 -c 'from verify.ctx import Ctx; print(Ctx.__new__(Ctx).all_of([]))'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
{'passed': True, 'observed': '', 'parts': []}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/verify/astra.py | sed -n '104,175p'; nl -ba 03-pipelines/verify/checklib.py | sed -n '84,92p;120,132p;180,199p;217,235p'; nl -ba 03-pipelines/verify/ctx.py | sed -n '83,97p;158,167p;187,220p;255,263p'; nl -ba 03-pipelines/verify/codegate.py | sed -n '79,125p'; nl -ba 03-pipelines/verify/cli.py | sed -n '60,73p;84,106p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
   104	def independence(transcript_text: str) -> list[str]:
   105	    """Commands in the transcript that touched a verifier output. Empty = independent."""
   106	    bad = []
   107	    blocks = re.split(r"\n(?=exec\n)", transcript_text)
   108	    for b in blocks[1:]:
   109	        cmd = b.split("\n", 2)[1] if "\n" in b else b
   110	        if any(f in cmd for f in FORBIDDEN):
   111	            bad.append(cmd[:200])
   112	    return bad
   113	
   114	
   115	def run_section(root: Path, name: str, ids: list[str], rows: list[vrubric.Row], timeout: int = 3000) -> subprocess.Popen:
   116	    d = root / TRANSCRIPTS
   117	    d.mkdir(parents=True, exist_ok=True)
   118	    prompt = PROMPT.format(rows=_rows_text(rows, ids))
   119	    out = open(d / f"{name}.md", "wb")
   120	    env = envsafe.tool_env()
   121	    return subprocess.Popen(["codex", "exec", "-m", MODEL, "-c", "model_reasoning_effort=xhigh", "-s", "read-only", "-C", str(root), prompt],
   122	                            stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, cwd=str(root), env=env)
   123	
   124	
   125	def run(root: Path, *, parallel: int = 4, only: list[str] | None = None, say: Callable[[str], None] = print) -> int:
   126	    root = Path(root)
   127	    rows = vrubric.load(root)
   128	    gone = runner.clear_outputs(root)
   129	    say(f"cleared {len(gone)} verifier outputs so Astra cannot read them")
   130	    digest = idx.digest_of_outputs(root)
   131	    names = [n for n in SECTIONS if not only or n in only]
   132	    running: dict[str, subprocess.Popen] = {}
   133	    queue = list(names)
   134	    results: dict[str, int] = {}
   135	    t0 = time.time()
   136	    while queue or running:
   137	        while queue and len(running) < parallel:
   138	            n = queue.pop(0)
   139	            say(f"astra {n}: start ({', '.join(SECTIONS[n])})")
   140	            running[n] = run_section(root, n, SECTIONS[n], rows)
   141	        for n, p in list(running.items()):
   142	            if p.poll() is not None:
   143	                results[n] = p.returncode
   144	                running.pop(n)
   145	                say(f"astra {n}: exit {p.returncode} after {time.time() - t0:.0f}s")
   146	        time.sleep(3)
   147	    return assemble(root, rows, digest, results)
   148	
   149	
   150	def assemble(root: Path, rows: list[vrubric.Row], digest: str, exits: dict[str, int] | None = None) -> int:
   151	    by = vrubric.by_id(rows)
   152	    got: dict[str, dict] = {}
   153	    tx: dict[str, dict] = {}
   154	    problems: list[str] = []
   155	    for name, ids in SECTIONS.items():
   156	        p = root / TRANSCRIPTS / f"{name}.md"
   157	        if not p.is_file():
   158	            problems.append(f"{name}: no transcript")
   159	            continue
   160	        text = p.read_text(encoding="utf-8", errors="replace")
   161	        bad = independence(text)
   162	        tx[name] = {"path": f"{TRANSCRIPTS}/{name}.md", "sha256": sha256_file(p), "model_ok": f"model: {MODEL}" in text[:4000],
   163	                    "read_only": "sandbox: read-only" in text[:4000], "touched_verifier_output": bad, "exit": (exits or {}).get(name)}
   164	        ans = parse_answer(final_answer(text))
   165	        if not ans:
   166	            problems.append(f"{name}: no JSON answer")
   167	            continue
   168	        for r in ans["rows"]:
   169	            if r.get("id") in ids and r.get("id") not in got:
   170	                got[r["id"]] = {"status": str(r.get("status", "")).lower(), "evidence": [str(e) for e in r.get("evidence", [])][:8],
   171	                                "reason": str(r.get("reason", ""))[:700], "section": name}
   172	    missing = [i for ids in SECTIONS.values() for i in ids if i not in got]
   173	    earned = 0
   174	    lines = ["| ID | Pts | Astra | Reason | Evidence read |", "|---|---|---|---|---|"]
   175	    for r in rows:
    84	def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    85	    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines."""
    86	    p = ctx.path(path)
    87	    ctx.sha(p)
    88	    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    89	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
    90	    return [ln for ln in c.lines() if re.search(rx, ln)]
    91	
    92	
   120	def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
   121	    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
   122	    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   123	            *extra, *paths]
   124	    c = ctx.sh(argv, timeout=900)
   125	    m = re.search(r"(\d+) passed", c.out)
   126	    f = re.search(r"(\d+) failed", c.out)
   127	    n = int(m.group(1)) if m else 0
   128	    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   129	    return (name, c.rc == 0 and n >= min_tests and not f,
   130	            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")
   131	
   132	
   180	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   181	    """Re-hash every output (and every input that resolves to a file) listed in `<reldir>/manifest.json` from the bytes."""
   182	    from _lib.hashing import sha256_file
   183	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   184	    base = ctx.path(reldir)
   185	    bad, n = [], 0
   186	    for side in ("outputs", "inputs"):
   187	        for e in man.get(side, []) or []:
   188	            p = e.get("path", "") if isinstance(e, dict) else ""
   189	            f = next((c for c in (base / p, ctx.root / p, ctx.O / p) if p and c.is_file()), None)
   190	            if f is None:
   191	                if side == "outputs":
   192	                    bad.append(f"{p} missing")
   193	                continue
   194	            n += 1
   195	            if sha256_file(f) != e.get("sha256"):
   196	                bad.append(f"{p} changed since the manifest")
   197	    outs = len(man.get("outputs", []) or [])
   198	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   199	
   217	def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
   218	    """The blind-panel half of a row. Re-reads the newest verdict.json under A/blind/<kind>/ and recomputes the rule from the raw ballots
   219	    (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and every slop control, three families)."""
   220	    base = ctx.A / "blind" / kind
   221	    vs = sorted(base.glob("*/verdict.json"), key=lambda p: (ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")) if base.is_dir() else []
   222	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   223	    if not vs:
   224	        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   225	    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
   226	    bad, fam = [], set()
   227	    for jn, j in (v.get("judges") or {}).items():
   228	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
   229	        okj = m is not None and m >= 4.4 and dims and all(x >= 4.0 for x in dims.values()) and roles.get("candidate", -1) > max([x for r, x in roles.items() if r != "candidate"] or [9])
   230	        if okj:
   231	            fam.add(j.get("family"))
   232	        else:
   233	            bad.append(f"{jn} mean {m}")
   234	    ok = not bad and len(fam) >= 3 and v.get("passed") is True
   235	    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; judges failing {bad}; families passing {sorted(f for f in fam if f)}")
    83	class Shared:
    84	    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
    85	
    86	    def __init__(self, root: Path, run_id: str):
    87	        self.root = root
    88	        self.run_id = run_id
    89	        self._cmds: dict[tuple, Future] = {}
    90	        self._lock = threading.Lock()
    91	        self._shas: dict[str, str] = {}
    92	        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
    93	        self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
    94	
    95	    def close(self) -> None:
    96	        self.pool.shutdown(wait=False, cancel_futures=True)
    97	
   158	    def jsonl(self, rel: str | Path) -> list[dict]:
   159	        out = []
   160	        for ln in self.text(rel).splitlines():
   161	            ln = ln.strip()
   162	            if ln:
   163	                try:
   164	                    out.append(json.loads(ln))
   165	                except ValueError:
   166	                    pass
   167	        return out
   187	    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   188	        t0 = time.time()
   189	        try:
   190	            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   191	                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   192	            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   193	            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0)
   194	        except subprocess.TimeoutExpired as exc:
   195	            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   196	            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   197	        except OSError as exc:
   198	            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   199	
   200	    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   201	           cache: bool = True, async_: bool = False) -> Cmd:
   202	        """Run `argv` (once per verify run when `cache`) and record it in this check's proof."""
   203	        if not cache:
   204	            cmd = self._run(argv, timeout, cwd, env)
   205	        else:
   206	            key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   207	            with self.shared._lock:
   208	                fut = self.shared._cmds.get(key)
   209	                mine = fut is None
   210	                if mine:
   211	                    fut = Future()
   212	                    self.shared._cmds[key] = fut
   213	            if mine:
   214	                try:
   215	                    fut.set_result(self._run(argv, timeout, cwd, env))
   216	                except BaseException as exc:         # pragma: no cover - _run does not raise
   217	                    fut.set_exception(exc)
   218	            cmd = fut.result()
   219	        self.commands.append(cmd.record())
   220	        return cmd
   255	    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   256	        """Combine named sub-checks (name, ok, detail). Passes only when every part passes."""
   257	        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   258	        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   259	        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   260	        if bad:
   261	            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   262	        return self.passed(obs[:3000], parts=parts_doc, **kw)
   263	
    79	def _check_transcript(root: Path, rec: dict, need_token: str | None) -> tuple[bool, str]:
    80	    tp = Path(root) / str(rec.get("transcript", ""))
    81	    if not rec.get("transcript") or not tp.is_file():
    82	        return False, "no Sol transcript on file"
    83	    if sha256_file(tp) != rec.get("transcript_sha256"):
    84	        return False, "the Sol transcript changed after the record was made"
    85	    head = tp.read_text(encoding="utf-8", errors="replace")[:4000]
    86	    if f"model: {SOL_MODEL}" not in head:
    87	        return False, f"the transcript header is not a {SOL_MODEL} session"
    88	    if "sandbox: read-only" not in head:
    89	        return False, "the transcript is not from a read-only review session"
    90	    if need_token is not None:
    91	        txt = tp.read_text(encoding="utf-8", errors="replace")
    92	        i = txt.find("\ncodex\n")          # only what the model said counts; the prompt echo above the first marker does not
    93	        if i < 0 or need_token not in txt[i:]:
    94	            return False, "the transcript does not name these exact bytes in the model's own output"
    95	    return True, "transcript ok"
    96	
    97	
    98	def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
    99	    """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   100	    root = Path(root)
   101	    f = root / rel_file
   102	    if not f.is_file():
   103	        return Verdict(False, f"{rel_file} does not exist")
   104	    rec = _load(root / REVIEWS / f"{rid}.json")
   105	    if rec is None:
   106	        return Verdict(False, f"no Sol review record for {rid}")
   107	    sha = sha256_file(f)
   108	    if rec.get("sha256") != sha:
   109	        return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   110	    if rec.get("path") != rel_file:
   111	        return Verdict(False, "the record names a different file", rec)
   112	    verdict = rec.get("verdict")
   113	    if verdict == "clean":
   114	        ok, why = _check_transcript(root, rec, token(rel_file, sha))
   115	    elif verdict == "fixed-after-escalation":
   116	        ok, why = _check_transcript(root, rec, None)
   117	        if ok:
   118	            ids = rec.get("closed_findings") or []
   119	            if not ids:
   120	                ok, why = False, "fixed-after-escalation record lists no findings"
   121	            else:
   122	                ok, why = _closed(root, ids)
   123	    else:
   124	        ok, why = False, f"unknown verdict {verdict!r}"
   125	    return Verdict(ok, why, rec)
    60	    src = root / "08-audit" / "acceptance-01" / "scorecard.md"
    61	    if src.is_file():
    62	        shutil.copyfile(src, d / "scorecard.md")
    63	    t = doc["totals"]
    64	    drop = last is not None and (t["earned"] < last["earned"] or t["gates_green"] < last["gates_green"])
    65	    if drop or (not t["pass"] and last is None):
    66	        from ops import alert
    67	        gone = [r for r in (last or {}).get("failed_rows", []) if r not in t["failed_rows"]]
    68	        newly = [r for r in t["failed_rows"] if r not in (last or {}).get("failed_rows", [])]
    69	        msg = (f"ZAB verify {day}: score {t['earned']}/{t['possible']}"
    70	               + (f" (was {last['earned']})" if last else "") + f", gates {t['gates_green']}/{t['gates_total']}"
    71	               + (f", newly failing {','.join(newly[:8])}" if newly else "") + f" | {d / 'scorecard.md'}")
    72	        alert.send(msg, key=f"zab-verify-{day}", every=20 * 3600)
    73	
    84	    if args.all and only:
    85	        only = None
    86	    doc, rc = runner.run_all(root, only=only, offline=args.offline, reader=None, rebuild_db=not args.no_rebuild)
    87	    _print_totals(doc)
    88	    if args.json:
    89	        print(json.dumps(doc["totals"], indent=2, sort_keys=True))
    90	    if args.all and not args.run:
    91	        _nightly(root, doc)
    92	    return rc
    93	
    94	
    95	def _decisions(args, root: Path) -> int:
    96	    from verify import decisions
    97	    if args.post_card:
    98	        decisions.refresh(root, offline=True)
    99	        row = decisions.post_card(root)
   100	        print(f"card posted to {row['channel']} ts {row['ts']}")
   101	        return 0
   102	    if args.ingest:
   103	        done = decisions.ingest(root)
   104	        print("recorded: " + (", ".join(done) or "none"))
   105	    if args.record:
   106	        row = decisions.record(root, args.record, channel=args.channel, thread_ts=args.thread_ts, ts=args.ts)

codex
- BLOCK [03-pipelines/verify/cli.py:99]: `engine verify decisions --post-card` calls `decisions.post_card`, which posts a real Slack message to `#agent-inbox`. Fix: remove posting from the verifier and route it through an explicitly authorized external tool.
- BLOCK [03-pipelines/verify/cli.py:72]: A failing `engine verify --all` with no previous score calls `ops.alert.send`, posting a real Slack alert. Fix: make verification write a local alert record and leave delivery to a separate authorized sender.
- BLOCK [03-pipelines/verify/checklib.py:229]: `panel_part` trusts aggregate fields in `verdict.json`; a fabricated verdict with `candidate_mean: 5`, passing dimensions, `passed: true`, three family strings, and no raw ballots or candidate hash passes. Fix: recompute all statistics from ballots and bind them to the candidate and control hashes.
- BLOCK [03-pipelines/verify/checklib.py:229]: The comparison rule accepts any non-candidate role, so `scores_by_role: {"candidate": 5, "comparison": 1}` passes without the three required slop controls. Fix: require the exact comparison and three control roles, and fail ties or missing roles.
- BLOCK [03-pipelines/verify/checklib.py:193]: `manifest_part` silently skips a missing input, so a manifest with one valid output and `{"path":"missing.mov","sha256":"..."}` as an input passes. Fix: add missing paths to `bad` for both inputs and outputs.
- BLOCK [03-pipelines/verify/astra.py:130]: Astra freshness hashes only `O` and `RUBRIC.md`; changing `data/_rehearsal/metrics.jsonl` or a blind verdict leaves the scorecard fresh, and an affected 1- or 2-point row can remain within the allowed gap. Fix: bind the scorecard to a digest of every evidence tree the prompt permits.
- BLOCK [03-pipelines/verify/astra.py:109]: `independence` checks only the first command line, so `cat $(find 08-audit/acceptance-01 -name score.json)` returns no violation because the forbidden path is not contiguous. Fix: inspect the complete command block and reject access by directory or normalized resolved path.
- BLOCK [03-pipelines/verify/checklib.py:129]: `pytest_part` accepts any `min_tests` passing tests, so fifteen unrelated `assert True` tests satisfy a gate suite with every required planted mutation absent. Fix: require explicit expected test node IDs or assertions that were actually collected and passed.
- BLOCK [03-pipelines/verify/ctx.py:193]: Command output is truncated to the final 200,000 characters; a secret in an earlier part of the HG3 `git log -p --all` output is never scanned, and the proof hash covers only the truncated text. Fix: stream the complete output or fail checks whose output exceeds the retained limit.
- BLOCK [03-pipelines/verify/codegate.py:113]: The recorded verdict is trusted instead of derived from the transcript; a `clean` record passes when the model output contains both a BLOCK and the token, while `fixed-after-escalation` passes with a header-only transcript and no final review. Fix: require a complete final answer and derive the verdict from its findings.
- BLOCK [03-pipelines/verify/astra.py:170]: Astra answers with `status: "pass"`, empty `evidence`, and empty `reason` are accepted, and I4 has no remaining difference to reject. Fix: require every row to have one valid status, two evidence paths, and a nonempty reason before assembly succeeds.
- WARN [03-pipelines/verify/ctx.py:165]: `jsonl` silently drops malformed lines, so a torn row appended to `data/_rehearsal/metrics.jsonl` is invisible to checks using that evidence. Fix: surface parse failures and make each consuming check fail closed.
- WARN [03-pipelines/verify/checklib.py:90]: `detect` ignores the ffmpeg return code, so an unknown filter or unreadable media returns `[]` and D2 reports “blackdetect finds nothing” or “no frozen picture.” Fix: check `c.ok` and return an explicit measurement error.
- WARN [03-pipelines/verify/ctx.py:257]: `all_of([])` returns `passed: true`, allowing a check whose conditional parts list remains empty to pass without testing anything. Fix: reject an empty parts list as a failed result.
- WARN [03-pipelines/verify/astra.py:163]: `engine verify astra --assemble` supplies no exit results, writes `exit: null` for every transcript, and therefore cannot produce a scorecard acceptable to I4. Fix: persist exit receipts with transcripts and require them during assembly.
hook: Stop
hook: Stop Completed
tokens used
160,069
- BLOCK [03-pipelines/verify/cli.py:99]: `engine verify decisions --post-card` calls `decisions.post_card`, which posts a real Slack message to `#agent-inbox`. Fix: remove posting from the verifier and route it through an explicitly authorized external tool.
- BLOCK [03-pipelines/verify/cli.py:72]: A failing `engine verify --all` with no previous score calls `ops.alert.send`, posting a real Slack alert. Fix: make verification write a local alert record and leave delivery to a separate authorized sender.
- BLOCK [03-pipelines/verify/checklib.py:229]: `panel_part` trusts aggregate fields in `verdict.json`; a fabricated verdict with `candidate_mean: 5`, passing dimensions, `passed: true`, three family strings, and no raw ballots or candidate hash passes. Fix: recompute all statistics from ballots and bind them to the candidate and control hashes.
- BLOCK [03-pipelines/verify/checklib.py:229]: The comparison rule accepts any non-candidate role, so `scores_by_role: {"candidate": 5, "comparison": 1}` passes without the three required slop controls. Fix: require the exact comparison and three control roles, and fail ties or missing roles.
- BLOCK [03-pipelines/verify/checklib.py:193]: `manifest_part` silently skips a missing input, so a manifest with one valid output and `{"path":"missing.mov","sha256":"..."}` as an input passes. Fix: add missing paths to `bad` for both inputs and outputs.
- BLOCK [03-pipelines/verify/astra.py:130]: Astra freshness hashes only `O` and `RUBRIC.md`; changing `data/_rehearsal/metrics.jsonl` or a blind verdict leaves the scorecard fresh, and an affected 1- or 2-point row can remain within the allowed gap. Fix: bind the scorecard to a digest of every evidence tree the prompt permits.
- BLOCK [03-pipelines/verify/astra.py:109]: `independence` checks only the first command line, so `cat $(find 08-audit/acceptance-01 -name score.json)` returns no violation because the forbidden path is not contiguous. Fix: inspect the complete command block and reject access by directory or normalized resolved path.
- BLOCK [03-pipelines/verify/checklib.py:129]: `pytest_part` accepts any `min_tests` passing tests, so fifteen unrelated `assert True` tests satisfy a gate suite with every required planted mutation absent. Fix: require explicit expected test node IDs or assertions that were actually collected and passed.
- BLOCK [03-pipelines/verify/ctx.py:193]: Command output is truncated to the final 200,000 characters; a secret in an earlier part of the HG3 `git log -p --all` output is never scanned, and the proof hash covers only the truncated text. Fix: stream the complete output or fail checks whose output exceeds the retained limit.
- BLOCK [03-pipelines/verify/codegate.py:113]: The recorded verdict is trusted instead of derived from the transcript; a `clean` record passes when the model output contains both a BLOCK and the token, while `fixed-after-escalation` passes with a header-only transcript and no final review. Fix: require a complete final answer and derive the verdict from its findings.
- BLOCK [03-pipelines/verify/astra.py:170]: Astra answers with `status: "pass"`, empty `evidence`, and empty `reason` are accepted, and I4 has no remaining difference to reject. Fix: require every row to have one valid status, two evidence paths, and a nonempty reason before assembly succeeds.
- WARN [03-pipelines/verify/ctx.py:165]: `jsonl` silently drops malformed lines, so a torn row appended to `data/_rehearsal/metrics.jsonl` is invisible to checks using that evidence. Fix: surface parse failures and make each consuming check fail closed.
- WARN [03-pipelines/verify/checklib.py:90]: `detect` ignores the ffmpeg return code, so an unknown filter or unreadable media returns `[]` and D2 reports “blackdetect finds nothing” or “no frozen picture.” Fix: check `c.ok` and return an explicit measurement error.
- WARN [03-pipelines/verify/ctx.py:257]: `all_of([])` returns `passed: true`, allowing a check whose conditional parts list remains empty to pass without testing anything. Fix: reject an empty parts list as a failed result.
- WARN [03-pipelines/verify/astra.py:163]: `engine verify astra --assemble` supplies no exit results, writes `exit: null` for every transcript, and therefore cannot produce a scorecard acceptable to I4. Fix: persist exit receipts with transcripts and require them during assembly.
