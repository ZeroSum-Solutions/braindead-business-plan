Reading additional input from stdin...
OpenAI Codex v0.170.0
--------
workdir: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
model: gpt-6.1-sol
provider: openai
approval: never
sandbox: read-only
reasoning effort: xhigh
reasoning summaries: none
session id: 01a1f6a7-39b1-7481-be8d-67bf38e6c31c
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG9.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll compare HG9 with the rubric and tracked findings, then check its failure paths. I’ll use the masking reader for all repository content.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  ---
     2  name: using-superpowers
     3  description: Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions
     4  ---
     5  
     6  <SUBAGENT-STOP>
     7  If you were dispatched as a subagent to execute a specific task, ignore this skill.
     8  </SUBAGENT-STOP>
     9  
    10  <EXTREMELY-IMPORTANT>
    11  If you think there is even a 1% chance a skill might apply to what you are doing, you ABSOLUTELY MUST invoke the skill.
    12  
    13  IF A SKILL APPLIES TO YOUR TASK, YOU DO NOT HAVE A CHOICE. YOU MUST USE IT.
    14  
    15  This is not negotiable. You cannot rationalize your way out of this.
    16  </EXTREMELY-IMPORTANT>
    17  
    18  ## The Rule
    19  
    20  **Invoke relevant or requested skills BEFORE any response or action** — including clarifying questions, exploring the codebase, or checking files. If it turns out wrong for the situation, you don't have to use it.
    21  
    22  **Before entering plan mode:** if you haven't already brainstormed, invoke the brainstorming skill first.
    23  
    24  Then announce "Using [skill] to [purpose]" and follow the skill exactly. If it has a checklist, create a todo per item.
    25  
    26  ## Skill Priority
    27  
    28  When multiple skills apply, process skills come first — they set the approach, then implementation skills (frontend-design, etc.) carry it out. Brainstorming and systematic-debugging are Superpowers' most common process skills, but the rule holds for any of them.
    29  
    30  - "Let's build X" → superpowers:brainstorming first, then implementation skills.
    31  - "Fix this bug" → superpowers:systematic-debugging first, then domain skills.
    32  
    33  ## Red Flags
    34  
    35  These thoughts mean STOP—you're rationalizing:
    36  
    37  | Thought | Reality |
    38  |---------|---------|
    39  | "This is just a simple question" | Questions are tasks. Check for skills. |
    40  | "I need more context first" | Skill check comes BEFORE clarifying questions. |
    41  | "Let me explore the codebase first" | Skills tell you HOW to explore. Check first. |
    42  | "I can check git/files quickly" | Files lack conversation context. Check for skills. |
    43  | "Let me gather information first" | Skills tell you HOW to gather information. |
    44  | "This doesn't need a formal skill" | If a skill exists, use it. |
    45  | "I remember this skill" | Skills evolve. Read current version. |
    46  | "This doesn't count as a task" | Action = task. Check for skills. |
    47  | "The skill is overkill" | Simple things become complex. Use it. |
    48  | "I'll just do this one thing first" | Check BEFORE doing anything. |
    49  | "This feels productive" | Undisciplined action wastes time. Skills prevent this. |
    50  | "I know what that means" | Knowing the concept ≠ using the skill. Invoke it. |
    51  
    52  ## Platform Adaptation
    53  
    54  If your harness appears here, read its reference file for special instructions:
    55  
    56  - Claude Code: `references/claude-code-tools.md`
    57  - Codex: `references/codex-tools.md`
    58  - Pi: `references/pi-tools.md`
    59  - Antigravity: `references/antigravity-tools.md`
    60  - Hermes Agent: `references/hermes-tools.md`
    61  - Muse: `references/muse-tools.md`
    62  
    63  ## User Instructions
    64  
    65  User instructions (CLAUDE.md, AGENTS.md, GEMINI.md, etc, direct requests) take precedence over skills, which in turn override default behavior. Only skip skill workflows or instructions when your human partner has explicitly told you to.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -la;' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 24
drwxr-xr-x@ 17 zero-suminc.  staff   544 Nov 19 13:21 .
drwxr-xr-x@ 19 zero-suminc.  staff   608 Nov 19 02:25 ..
-rw-r--r--@  1 zero-suminc.  staff   832 Nov 19 13:21 .gitignore
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:18 .pytest_cache
drwxr-xr-x@ 11 zero-suminc.  staff   352 Nov 19 02:25 00-research
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 02:25 01-plan
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 03:52 02-stack
drwxr-xr-x@ 25 zero-suminc.  staff   800 Nov 19 09:03 03-pipelines
drwxr-xr-x@  7 zero-suminc.  staff   224 Nov 19 13:22 04-agents
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 03:25 05-brand
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 07:31 06-templates
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 07:31 07-outputs
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 17:37 08-audit
-rw-r--r--@  1 zero-suminc.  staff  5825 Nov 19 14:00 README.md
lrwxr-xr-x@  1 zero-suminc.  staff    70 Nov 19 02:25 assets -> /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 04:30 bin
drwxr-xr-x@ 34 zero-suminc.  staff  1088 Nov 19 16:50 data

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/checks/HG9.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """HG9 (CMD plus HUMAN): independent review done. Recompiles 08-audit/findings.jsonl from the review files and compares it with the file on
     2  disk, checks every package's Sol review is a complete read-only gpt-6.1-sol session with the transcript bytes on record, finds no open BLOCK,
     3  checks that each tracked BLOCK names a rubric row that exists, re-verifies the CODE gate for every check file and the verifier core, and
     4  waits for Devin's record that he has read the findings. This check runs after every other check of the run."""
     5  import json
     6  import re
     7  
     8  from verify import codegate, findings
     9  from _lib.hashing import sha256_file
    10  
    11  
    12  def run(ctx):
    13      parts = []
    14      sh = ctx.shared
    15      root = ctx.root
    16      disk = findings.read(root)
    17      # every non-empty line of the file on disk is a JSON object (a torn or malformed line fails here, it is not skipped)
    18      raw = [ln for ln in ctx.text(findings.FINDINGS).splitlines() if ln.strip()]
    19      strict = ctx.jsonl(findings.FINDINGS, strict=False)
    20      fresh = findings.compile_findings(root)
    21      key = lambda rows: sorted(json.dumps({k: v for k, v in r.items()}, sort_keys=True) for r in rows)
    22      parts.append(("08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses",
    23                    bool(disk) and len(raw) == len(strict) == len(disk) and key(disk) == key(fresh),
    24                    f"{len(raw)} lines, {len(strict)} parse, {len(disk)} rows read, {len(fresh)} compiled"))
    25      sev_ok, st_ok = {"BLOCK", "WARN", "NIT"}, {"fixed", "false", "tracked", "open", "partial", "no_change_needed"}
    26      odd = [str(r.get("id")) for r in fresh + disk if r.get("kind") != "review" and (r.get("severity") not in sev_ok or r.get("status") not in st_ok)]
    27      parts.append(("every finding row has a known severity (BLOCK, WARN, NIT) and a known status, spelled exactly", not odd, f"unknown {odd[:3]}"))
    28      s = findings.summary(fresh)
    29      reviews = [r for r in fresh if r.get("kind") == "review"]
    30      bad = []
    31      for r in reviews:
    32          p = root / str(r.get("transcript") or "")
    33          if not (r.get("complete") and r.get("model_ok") and r.get("read_only") and r.get("exit") == 0 and r.get("final_answer")) \
    34                  or not r.get("transcript") or not p.is_file() or sha256_file(p) != r.get("transcript_sha256"):
    35              bad.append(r.get("package"))
    36      pk = sorted(str(r.get("package")) for r in reviews)
    37      parts.append(("P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, and the transcript hashes as recorded",
    38                    pk == [f"P{i:02d}" for i in range(1, 13)] and not bad, f"{len(reviews)} reviews ({', '.join(pk[:3])}...); incomplete {bad}"))
    39      parts.append(("no BLOCK finding is open or partial in findings.jsonl (read here)", not s["open_block"], f"open BLOCKs {s['open_block']}; fixed {s['by_severity']['BLOCK']['fixed']}, false {s['by_severity']['BLOCK']['false']}, tracked {len(s['tracked_block'])}"))
    40      rub = ctx.text("01-plan/RUBRIC.md")
    41      ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", rub, re.M))
    42      cur = findings.current(fresh)
    43      bad_t = [i for i in s["tracked_block"] if not cur[i].get("tracked_by") or not set(cur[i]["tracked_by"]) <= ids]
    44      parts.append(("every tracked BLOCK names rubric rows that exist in RUBRIC.md (it stays visible; the named row scores 0 until it is done)", not bad_t, f"tracked {s['tracked_block']}; bad {bad_t}"))
    45      # the CODE gate, re-verified here for every check file
    46      # every rubric row and every check file on disk, this one and I4 included
    47      rows = [r for r in getattr(sh, "rows", [])]
    48      on_disk = sorted(p.stem for p in (root / "08-audit" / "checks").glob("*.py") if re.fullmatch(r"[A-Z]+\d+", p.stem))
    49      want = sorted(ids | set(on_disk) | {r.id for r in rows})
    50      miss, blocked = [], []
    51      for rid in want:
    52          v = codegate.check_record(root, rid, f"08-audit/checks/{rid}.py")
    53          if not v.ok:
    54              miss.append(f"{rid}: {v.reason[:50]}")
    55              continue
    56          # a clean record whose reviewer still listed a BLOCK is not clean
    57          rec = v.record or {}
    58          if rec.get("verdict") == "clean":
    59              tp = root / str(rec.get("transcript", ""))
    60              body = findings.final_answer(tp.read_text(encoding="utf-8", errors="replace")) if tp.is_file() else ""
    61              if re.search(r"(?m)^\s*[-*]\s*\**BLOCK\b", body):
    62                  blocked.append(rid)
    63      core = codegate.check_core(root)
    64      parts.append(("every rubric row's check file (HG9 and I4 included) has a valid Sol review record (bytes, transcript, token in the model's own output), no clean record hides a BLOCK, and so has the verifier core",
    65                    len(ids) >= 40 and set(ids) <= set(on_disk) and not miss and not blocked and core.ok,
    66                    f"{len(ids)} rubric rows, {len(on_disk)} check files; without a valid record {len(miss)} {miss[:2]}; clean with a BLOCK {blocked[:3]}; core: {core.reason[:60]}"))
    67      # planted: an open BLOCK must be seen as open
    68      plant = [{"id": "X-B1", "severity": "BLOCK", "status": "open", "package": "X"}, {"id": "X-B2", "severity": "BLOCK", "status": "fixed", "package": "X"}]
    69      ps = findings.summary(plant)
    70      parts.append(("planted: one open and one fixed BLOCK are told apart by this check's summary", ps["open_block"] == ["X-B1"], str(ps["open_block"])))
    71      return checklib_human(ctx, parts)
    72  
    73  
    74  def checklib_human(ctx, parts):
    75      from verify import checklib
    76      return checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'HG9|HG-9|HG 9' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
01-plan/RUBRIC.md:32:| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
08-audit/findings.jsonl:252:{"file":"08-audit/checks/HG9.py","finding_ids":["R150","R509"],"fix":"Support is built, the records are not: `findings.confirmation()` reads `08-audit/reviews/confirm/Pnn-confirm.json` (a file-hash manifest plus a read-only gpt-6.1-sol transcript that prints `manifest@<16 hex>` and ends VERDICT: CLEAN), enforces that every listed file still hashes as recorded, and `co","id":"P13-HGb-9.3","package"
08-audit/findings.jsonl:485:{"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the
08-audit/findings.jsonl:488:{"file":"08-audit/checks/HG9.py","finding_ids":["R148"],"fix":"compile_findings counts every BLOCK/WARN/NIT bullet in the Sol final answer and adds an open '-unaccounted-' row for each one that has no fixes row (findings.py compile_findings, the _unaccounted calls). A missing fixes file therefore yields open BLOCKs.","id":"P13-HGb-9.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/r
08-audit/findings.jsonl:489:{"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed finding
08-audit/findings.jsonl:490:{"file":"08-audit/checks/HG9.py","finding_ids":["R334","R698"],"fix":"The review package set must now equal P01..P12 exactly. Each row must carry model_ok, read_only, exit 0 and final_answer (which compile_findings re-derives from the transcript) as well as complete and a matching transcript hash. R334's source-digest half is open in 9.3.","id":"P13-HGb-9.4","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:491:{"file":"08-audit/checks/HG9.py","finding_ids":["R333"],"fix":"runner.held_tracked (runner.py:131) counts a tracked BLOCK as open unless every row it names passed in this run, and score() fails the run on open BLOCKs. This is the documented tracked state in findings.py; HG9 also checks the named rows exist.","id":"P13-HGb-9.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/tr
08-audit/findings.jsonl:492:{"file":"08-audit/checks/HG9.py","finding_ids":["R519"],"fix":"A new part fails any finding row, compiled or on disk, whose severity is not exactly BLOCK/WARN/NIT or whose status is not one of fixed/false/tracked/open/partial/no_change_needed.","id":"P13-HGb-9.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Unknow
08-audit/findings.jsonl:493:{"file":"08-audit/checks/HG9.py","finding_ids":["R151","R335","R520","R699"],"fix":"codegate.check_record now runs on the union of the RUBRIC.md IDs, every <ID>.py in 08-audit/checks and the loaded rows, I4 and HG9 included. Every rubric ID must also have a check file on disk.","id":"P13-HGb-9.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-aud
08-audit/findings.jsonl:494:{"file":"08-audit/checks/HG9.py","finding_ids":["R514"],"fix":"For each record with verdict clean, the Sol final answer (findings.final_answer) is parsed. A '- BLOCK' bullet there fails the part. No current record trips it.","id":"P13-HGb-9.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"A clean per-check record w
08-audit/findings.jsonl:495:{"file":"08-audit/checks/HG9.py","finding_ids":["R152"],"fix":"The rubric says a HUMAN row passes once a valid signed record exists. checklib.human requires decisions state 'recorded' (the Slack-thread check in decisions.py), not a bare ledger row.","id":"P13-HGb-9.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"HUMAN hal
08-audit/findings.jsonl:590:{"file":"03-pipelines/verify/findings.py","finding_ids":["R393","R217","R572"],"fix":"compile_findings reconciles Sol bullet counts per severity (sol_counts) against the fixes rows. Each shortfall becomes an open row {pk}-{S}-unaccounted-{k}. It counts per severity because P09/P12 number rows across severities. Test: Sol BLOCK with no fixes row is open. Real compile: no unaccounted rows. Note: fin
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares
08-audit/findings.jsonl:605:{"file":"03-pipelines/verify/runner.py","finding_ids":["R750"],"fix":"New runner.human_records_pending: a HUMAN row whose records are in decisions.RECORDS (D8, G1, H2, I3, HG9) is forced to waiting, 0 points, unless decisions.status re-verified every one on Slack (state recorded). B3, D6 and E2 carry their record in another pipeline's ledger and stay checked by their own checks through checklib.hu
08-audit/findings.jsonl:607:{"file":"03-pipelines/verify/runner.py","finding_ids":["R752"],"fix":"run_all already rebuilds with findings.compile_findings(root) from the review files; a missing or incomplete package review makes hard gate HG9 red (HG9.py review-completeness part), which fails the run.","id":"P13-B2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","statu
08-audit/findings.jsonl:622:{"file":"08-audit/checks/HG9.py","fix":"Real, not closable here: the reviewed-file manifests must come from the P01-P12 reviews made at the time; writing them now would be a made-up binding. Stays open as P13-HGb-9.3.","id":"P13S-B5","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"open","title":"P01-P12 reviews have no reviewed-so

 succeeded in 0ms:
     1  ---
     2  name: typesafe-jev
     3  description: "Use proactively, without being asked, whenever a step needs a typed judgment over text, structured data or images: classify or route items into a known set, triage, score against a rubric, rank candidates, pick one option, check whether evidence supports a claim (PR claims vs CI logs, docs vs code, answers vs sources), or judge screenshots and photos (build vs reference, missing element, classify an image). Calls TypeSafe Jev through the jev_evaluate MCP tool. NOT for generating text or code, maths, counting, date arithmetic, or open-ended reasoning."
     4  version: 1.3.0
     5  author: codex
     6  license: MIT
     7  platforms: [macos]
     8  metadata:
     9    hermes:
    10      tags: [jev, typesafe, decisions, evidence]
    11      related_skills: [zs-credential-access]
    12    zs:
    13      tier: [codex, claude-code, gemini]
    14      lane: curated
    15      origin: agent-created
    16      provenance: "2026-10-04 live Codex MCP checks and official TypeSafe documentation"
    17      crafted: true
    18  ---
    19  
    20  # TypeSafe Jev
    21  
    22  Use Jev for focused judgments over text, structured state and images; let the driver model handle reasoning, code, and prose.
    23  
    24  **Images (since 2026-10-25):** Jev 1.13+ reads PNG and JPEG images (TypeSafe calls it "dreamer-ready": fine for QA and prototypes, still changing). Pass `images: {"img-live": "/abs/path.png"}` to `jev_evaluate` (or `jev_client.evaluate(..., images=...)` / `jev-decide`) and write each reference where the image belongs. Limits, request shape, costs and calibration: [references/images.md](references/images.md).
    25  
    26  Devin's standing instruction (2026-10-05): reach for Jev automatically. Any time you are about to make the driver model pick a label, a route, a yes/no or a level for one or many items, send that step to Jev instead and act on its probabilities.
    27  
    28  ## When to use
    29  
    30  Use for claim support, passage relevance, explicit copy rubrics, or selection among known workflows. For request examples and application integration docs, read [references/usage.md](references/usage.md).
    31  
    32  Typical engineering uses: label many items in one call (one question per item, up to 32); route a task to a lane or handler; gate an action on a Noul threshold; check a PR description, changelog or report against its CI log or diff excerpt; rank search hits or files by relevance before reading them; score copy or UI text on separate rubric dimensions; compare a screenshot of a build with its reference (clone vs live, mock vs implementation) or classify images.
    33  
    34  ## When not to use
    35  
    36  Use code for exact calculations, counts, dates, and quote existence. Use pixel diffs for exact offsets and heights; Jev judges what a person would see, not pixel positions. Broad architectural analysis and explanations belong with a reasoning model.
    37  
    38  ## Connected tools
    39  
    40  In Claude Code the tool is `mcp__mishmash-jev__jev_evaluate` (load it with ToolSearch if deferred). In Codex, discover `mcp__mishmash_jev__jev_evaluate` and `mcp__mishmash_jev__jev_list_models`. In Antigravity (`agy`), the server is `mishmash-jev` in `~/.gemini/config/mcp_config.json` (added 2026-10-13). Other harnesses may expose the same suffixes under another server name. The local server ID is `mishmash-jev`; retain this compatibility name.
    41  
    42  The adapter at `/Users/zero-suminc./projects/tools/dsh-jev-mcp/bridge.mjs` resolves credentials through ZS Vault. Call the MCP tools without handling the key. Each evaluation makes one billable TypeSafe request: input tokens only, about $0.042 per million, so cost is not a reason to skip it. Limits per request: 64k tokens total, 32k for state plus the longest question. Local limits: 32 questions, 96 KB serialized JSON, 20-second API timeout. The byte limit does not prove compliance with provider token limits.
    43  
    44  ## Shape the judgment
    45  
    46  1. Supply relevant source excerpts, observed results, and draft claims as named fields in `state`. A URL alone supplies no document content. Mark absent test receipts as unverified before semantic review.
    47  2. Write one coherent judgment per question. Put its complete meaning in `instructions`; question IDs are lookup keys and do not enter inference. Refer to fields with backticked paths such as `claims[0]` and `sources[0].text`.
    48  3. Choose `choice` for competing categories, `noul` for probability of yes, or `score` for a single dimension on ordered descriptive levels. Include `insufficient_evidence` or `none` when appropriate. For claim checks, distinguish unsupported evidence from explicit contradiction.
    49  4. Batch independent questions sharing the same state. Each is isolated; it cannot read another answer. Make another call when new evidence or options depend on an earlier result.
    50  5. Inspect distributions and the actual returned model. Choice/Score confidence measures distribution concentration, not verified accuracy. Noul has no separate confidence; near 0.5 means uncertainty. Compute counts, composite scores, and weights in code.
    51  
    52  For unexpected results, inspect exact wording, field paths, evidence, and option order. A broad completeness Score can confuse discovery with evaluation; use separate evidence questions and combine their answers in code. Test consequential thresholds on representative cases. Cookbook thresholds are examples.
    53  
    54  Measured on Mishh (audit 2026-10-09, ~/Inbox/notes/mishmash/2026-10/2026-10-09-mishh-jev-audit.md): for PR-claim checks, put the diff hunks in state, not just file paths (path-only evidence scored a real claim at 0.72). Review-finding dedup with Jev beats keyword overlap; use it. Do not use Jev for CI failure triage when a deterministic rule covers the failure (every sampled Mishh failure was the draft-PR gate). Jev's own confidence can saturate at 1.0 on routing; gate on your threshold, not on its confidence field.
    55  
    56  Known jev-1.13 edges (docs page "Jev 1.13 jaggedness", reviewed 2026-10-05): it reads instructions literally, cannot count or compare numbers and dates, loses accuracy with irrelevant state, can lean toward the first Choice option, and can be steered by adversarial text in state. Filter state first, keep arithmetic in code, and reorder options to re-check a decision that matters.
    57  
    58  ## Local helpers (2026-10-12)
    59  
    60  All share `~/.claude/scripts/jev_client.py` (key from ZS Vault, fail-open errors that never print it). Each puts deterministic rules first and sends Jev only the judgment.
    61  
    62  - `jev-decide` — stdin `{"state","questions"}` → answers JSON; for scripts.
    63  - Done-claim Stop hook (`~/.claude/hooks/check-done-claims.py`, Claude and Codex) — blocks a stop once when a "tests pass / merged / pushed" claim has no or contradicting evidence in the transcript. Off: `ZS_DONE_CHECK=0`. Log: `~/.claude/logs/done-check.log`.
    64  - `review-triage sol=… grok=…` — dedups findings across reviewers (see `codex-senior-review`).
    65  - `gh-triage` — sorts unread GitHub notifications; CI by latest run in code, the rest by Jev; p < 0.75 → "unsure". Read-only unless `--mark-noise-read`.
    66  - `zs-skills curate-decide` (skills-curator), `zs-mine-jev` (weekly-mine, zs-evals), fleet-radar stuck-session triage, `zs-land` CI-failure triage.
    67  
    68  ## Authority / scope boundary
    69  
    70  Jev evaluates only supplied text, JSON and images. Preserve mechanical evidence status: an absent result stays unverified even if Jev labels it contradicted. Typed answers do not override observed facts or authorize actions. Keep execution and user authorization in the caller. A service error supplies no successful judgment.
    71  
    72  ## Completion criterion
    73  
    74  Report the bounded verdict, uncertainty, source IDs, returned model, and unresolved evidence. Keep synthetic checks distinct from real application verification.
    75  
    76  ## Verification
    77  
    78  For connection checks, call model discovery, then one small evaluation covering the needed primitives. For a new rubric, test supported, contradicted, and missing-evidence cases. Preserve exact requests, answers, and usage when the task needs an audit receipt. These checks establish connectivity and fixture behavior, not domain accuracy.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py ../BRIEF.md 1 160' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/findings.jsonl 248 254' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   248  {"file":"08-audit/checks/HG8.py","finding_ids":["R147","R508"],"fix":"`08-audit/checks/HG8.py` `empty_o_rebuild` runs two isolated copies of the engine tree in a temp folder (the real outputs are never touched). Copy A has no calendar, calendar page, manifest or review page and no audit folder: `plan build --no-themes` must exit 0 and rebuild a calendar equal to the r","id":"P13-HGb-8.1","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"No rebuild from an empty O/","verdict":"REAL"}
   249  {"file":"08-audit/checks/K1.py","finding_ids":["R364"],"fix":"`03-pipelines/verify/ctx.py`: `Shared(root, run_id, acceptance)` takes the run name and `ctx.A` and `ctx.O` are `08-audit/<name>` and `07-outputs/<name>` (the name is a lower-case slug, anything else raises). `runner.paths`, `runner.clear_outputs` and `runner.run_all(name=)` use it, and `engine veri","id":"P13-K1-1","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"receipt path hardcoded to acceptance-01 and lives inside ephemeral A/","verdict":"REAL"}
   250  {"file":"08-audit/checks/J1.py","finding_ids":["R179"],"fix":"`03-pipelines/ops/slack_read.py` and `bin/engine ops readback`: reads #agent-alerts with `conversations.history` (GET, read only, bot token from ZS Vault in a subprocess, never printed) and compares each sent receipt's ts and line with Slack's text. `J1.py` runs it as a part. Tests: `TestSlackReadba","id":"P13-J1-7","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"a fabricated sent=true receipt is not read back from Slack","verdict":"REAL"}
   251  {"file":"08-audit/checks/K1.py","finding_ids":["R731","R362"],"fix":"'Ask every time' is read from bots.json and the serve regex rejects only enabling flags (earlier round). Analytics off stays a named gap: PostHog is client side in the web UI and its opt-out is in the browser, so no byte on the server proves it; `pilot.py check` prints the gap and PILOT.md note 5 re","id":"P13-K1-13","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"partial","title":"analytics off and 'Ask every time' never read from the pilot's settings; serve flag regex false-fails --no-tunnel","verdict":"REAL (partly)"}
   252  {"file":"08-audit/checks/HG9.py","finding_ids":["R150","R509"],"fix":"Support is built, the records are not: `findings.confirmation()` reads `08-audit/reviews/confirm/Pnn-confirm.json` (a file-hash manifest plus a read-only gpt-6.1-sol transcript that prints `manifest@<16 hex>` and ends VERDICT: CLEAN), enforces that every listed file still hashes as recorded, and `co","id":"P13-HGb-9.3","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"open","title":"Package reviews are not bound to the current engine and gate file bytes","verdict":"REAL, open"}
   253  {"file":"03-pipelines/verify/findings.py","finding_ids":["R573"],"fix":"Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's.","id":"P13-find-source-binding","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"open","title":"Review records are not bound to the reviewed file hashes or commit","verdict":"REAL, open"}
   254  {"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record).","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 does not rebuild the outputs from empty","verdict":"REAL"}

 succeeded in 0ms:
     1  # ZS Agent Business — brief
     2  
     3  The anchor for the team and the agents. Read this first. When a ticket, plan or idea disagrees with
     4  this page, this page wins until the team changes it. Change it only through a logged decision
     5  (`plane/decide.sh`). Detail lives in `plans/v3-launch-plan-jan14.md`.
     6  
     7  Page view: `docs/brief.html` (regenerate it when this file changes).
     8  
     9  Last changed: 2026-11-19 (Savee reference board recorded; grill round 3, corrected after the recording audit). Status: **grill done; open items (⚠) go to the Mon Nov 23 review.**
    10  
    11  ## 1. Why we exist
    12  Small businesses can run on agents: they get found, booked and followed up without hiring.
    13  We prove it on ZeroSum first, then sell the same result to clients.
    14  
    15  ## 2. The launch
    16  **Date: Thursday 2027-01-14** (58 days from 2026-11-17).
    17  
    18  By the Jan 14 soft launch, these are true:
    19  1. The offer page is live on zerosumsolutions.com. (Agency booking goes live earlier.)
    20  2. The product is built: guided start-your-business flow, agency, enterprise option and canvas.
    21  3. Clients have used the agency, and at least one has accepted delivered work (numbers open, ZAB-53).
    22  4. Our canvas, MCP tools and agent team made the launch assets.
    23  
    24  ⚠ The public campaign date (video, social posts, AEO pages; ads tabled) is open (ZAB-53).
    25  
    26  **Jan 14: everything is built and soft-launched to friends and family. Jan 15–27: find and fix bugs.
    27  Jan 27: the public goes live** (ZAB-45). The portal is where people build their own business
    28  themselves. Until then the agency sells and delivers by hand, to earn money, test every step on real
    29  projects and show backers that people want it. The booking portal goes live earlier, for the agency
    30  (ZAB-44).
    31  
    32  ⚠ Launch targets: **numbers not set (ZAB-53, Nov 23 review).** We sell services, not the platform: each
    33  branch (AEO, websites, tools like the one built for Laura, smaller) is sold as a tool once it is tested
    34  and works. Earlier work does not count. First clients for the build may be free; built and vetted tools
    35  are always sold. Aim: about 20 free testers on the portal at once to see what breaks (ZAB-48).
    36  
    37  ## 3. What we sell
    38  **A one-stop shop for starting a business and running it on AI**, with the canvas behind it for
    39  marketing, video and websites (ZAB-1). Two versions: the agency (we do it, from now) and self-serve
    40  (the portal). Jan 14 v1 has everything live: the guided start-your-business flow (sign up, answer
    41  questions, agents draft a website, AEO starter pages and a booking page; the person edits and
    42  publishes), the agency, an enterprise option and the canvas. The agency delivers the websites we already build, plus AEO, plus the back-end
    43  systems (booking, CRM, follow-up). Fulfilled with tools we own: Mish (`od agency build`), zs-design,
    44  zs-business.
    45  
    46  **Prices for solo operators (ZAB-7):** agency Launch Kit **$1,500** one-off (site, portfolio, booking,
    47  AEO setup, social profiles); founding price **$750** for the first 3 clients in exchange for case-study
    48  rights (⚠ whether free build clients use these slots is open, ZAB-53); Care plan **$99/month**. Self-serve in three tiers: **Solo $49, Pro $99, Enterprise $499 a
    49  month** (the Enterprise figure is confirmed before it is published; the room said "500"), set by business size, features, seats and departments, with usage limits on image generation
    50  and agents. Meagan dissents: self-serve at $37 or less. No free trial: a 14-day money-back promise, no questions
    51  asked, and the account data is deleted on refund. The first month is the tier price. Devin drafts the
    52  tier limits (usage, seats, departments) by Dec 1.
    53  
    54  Price ladder for established businesses (sales kit of 2026-11-10, kept):
    55  $1,000 read-only check → website audit from $1,500 → assessment from $2,500 → first workflow from
    56  $5,000 → Care $750/month; Hub Studio $99/month, Pro $199/month. Floor: $200 per founder hour.
    57  
    58  **Who we serve: solo operators who sell online — products, or themselves as a service** (a physical
    59  service or what they know). Not narrowed to one niche. Mark (interior design) is an example and a possible free first client, not a
    60  confirmed prospect. Warm candidates named in the room are on ZAB-32. Target
    61  picks: build a data set of businesses ChatGPT and Claude recommend, study what the top ones do,
    62  and sell to similar businesses that are not featured yet (ZAB-50). Research:
    63  `research/04-solo-starters/segment-scores.md` (portfolio service solos score highest).
    64  
    65  ## 4. Three tracks, in parallel, no gates
    66  
    67  | Track | Outcome by launch | Owner | Tickets |
    68  |---|---|---|---|
    69  | A. Sell | Clients signed, delivered, paid; offer page live | Alex, Meagan | ZAB-1, 7, 32–38 |
    70  | B. Market | Launch campaign live; AEO pages ranking in AI answers | Meagan, Alex | ZAB-3, 4, 6, 17, 39–43 |
    71  | C. Canvas | Ships in the product on Jan 14; makes our launch assets (⚠ C-items due Dec 28 to confirm) | Alex, Devin | ZAB-8, 10–12, 22–31 |
    72  | Platform | Domain MCPs and agent roles (SEO/AEO, content, sales first) | Devin | ZAB-5, 14–16, 18, 21 |
    73  
    74  Weekly cycles W1 (Nov 17–23) to W10 (Jan 22–27) on the ZAB board. The board is set up (2026-11-17): 96 tickets, each
    75  with an owner, a module and a cycle; receipt `plane/setup-2026-11-17.receipt.json`. Soft-launch go/no-go: ZAB-44 on Jan 13. Backer: Devin raised it; no target, owner or timing yet (ZAB-48).
    76  Rhythm: Monday cycle review; a daily written check-in on the board (done, next, stuck); decisions
    77  logged the same day. Sell runs by email and text; no phone calls needed.
    78  Hours a week until Jan 27 (ZAB-46): Devin 40, Alex 15, Meagan 15 (minimum). About 70 plus AI.
    79  
    80  ## 5. The canvas (ZAB-8, changed in round 2)
    81  **Part of the product.** It must become lightweight and do everything a business needs to market
    82  itself: websites, video, 3D, not only site code. We also use it to market ourselves. Board view (Excalidraw) plus flow view
    83  (`@xyflow/react`), on Mish's media runtime (Higgsfield, HyperFrames, Kie) and `premium-video-engine`.
    84  Savee and Rebrand Gallery are live panels, links only. Paper is not used in this track.
    85  ⚠ Scope on Jan 14: nothing was cut ("we're gonna work hard, we got this"), but no feature list was
    86  stated. Devin confirms the Jan 14 canvas scope and the C-items due Dec 28 at the Nov 23 review (ZAB-22).
    87  Before it is sold, check that the media providers' terms allow customer-facing use (ZAB-56).
    88  
    89  **Savee reference board (ZAB-10, built 2026-11-19 through the Savee API, private).** Board "ZS Agent Business
    90  canvas refs": https://savee.com/devszerosum/boards/zs-agent-business-canvas-refs/ (board id
    91  `6afeaf823c9caf48bdf921d1`, short id `9pOJCIK`). Links only; nothing is copied into zs-design. Saves (id, Savee link, source):
    92  `6afeaf853c9caf48bdf9b7c7` https://savee.com/i/SWaEhDe/ (mobbin.com v0 web) ·
    93  `6afeaf853c9caf48bdf92bcb` https://savee.com/i/0xVT1jo/ (otm.work Tyler Mitchell) ·
    94  `6af3e4c43c9caf47285b1395` https://savee.com/i/1rWkOcU/ (equipo-exe.com editorial) ·
    95  `6afeaf853c9caf48bdf96855` https://savee.com/i/noUYkMn/ (land-book fernandopuente.es) ·
    96  `6afeaf853c9caf48bdf9ad35` https://savee.com/i/daWNMhN/ (Behance corporate site) ·
    97  `6afeaf853c9caf48bdf91f76` https://savee.com/i/IHzA9MA/ (Behance photographer landing) ·
    98  `6afeaf853c9caf48bdf94e27` https://savee.com/i/SaX9foN/ (ashfall.studio Raycash) ·
    99  `6afeaf853c9caf48bdf9ffde` https://savee.com/i/qCUeSHo/ (crsl.studio SWITCH) ·
   100  `6afeaf853c9caf48bdf971bc` https://savee.com/i/D3k_S4i/ (Framer, superpower). Connection code: `canvas/connectors/` (PR #1).
   101  
   102  
   103  ## 6. Rules that do not bend
   104  - A person approves every send to a real person, every public post and every new spend.
   105  - Agents read client data; they do not write it without approval of the exact action.
   106  - Client records and brand kits live in zs-business only.
   107  - Every shipped asset has a rights line: inputs, source, licence. A person checks every ad claim.
   108  - Higgsfield: log job IDs on the ticket. (The credit cap was removed in the grill, 2026-11-17.)
   109  - Spend approved in the grill: the Higgsfield Ultra plan at the Black Friday price (about 64% off);
   110    Devin confirms the exact amount before buying (ZAB-49).
   111  - Every ticket says what "done" looks like. One review round, then escalate.
   112  
   113  ## 7. What we do not do before launch
   114  MCP marketplaces, generic AI wrapper SaaS, faceless channels (AI avatars: open, ZAB-54), paid ads (tabled until the product is
   115  further along, checked every Monday; Devin said yes in principle, ZAB-47), copying third-party
   116  catalogues (Savee, Rebrand Gallery, Refero, 60fps).
   117  
   118  ## 7a. Marketing (ZAB-3)
   119  Channel 1: a build-in-public short vertical video on Instagram and TikTok every day
   120  ("Day 1 of 58: building a company that lets anyone build a business from nothing"), with b-roll of
   121  the build. No revenue promise in the hook. No director. Over the next few days the team builds the
   122  account, content pillars, scripts and calendar together; filming starts at the Nov 23 meeting, and the
   123  three of us film together each week when we meet (ZAB-17). Per-person "problem I hit today" videos are
   124  a content idea. Meagan does not want to be a public face; she may appear in the first or the last
   125  video. The first post date is open. Channel 2: warm email (approver and sender open, ZAB-55). AEO
   126  content runs alongside. Cold email after the name: each person brings 5 names to the Monday Nov 23
   127  review (Mishmash is out: a different company); we pick one and register the domain that day, then set
   128  up mailboxes, warm them up and send (ZAB-51, ZAB-40, ZAB-41). Send date, tool and spend cap are open.
   129  Devin's 3 existing addresses can be used to practise.
   130  
   131  ## 8. How we measure
   132  Paid pilots, accepted work, cash collected, booked calls, and AI-answer citations for our 20 target
   133  prompts. Not asset counts.
   134  
   135  ## 9. Where things are
   136  - Board: ZS LazyGurl → project ZAB (96 tickets, cycles W1–W10; set up 2026-11-17, receipt
   137    `plane/setup-2026-11-17.receipt.json`). CLI: `zs-plane list --project ZAB`.
   138  - Plan: `plans/v3-launch-plan-jan14.md` (v1 and v2 kept for reference).
   139  - Decisions: `meeting/decisions.md` (also posted on the tickets).
   140  - Research: `research/02-meeting-questions/answers.md`, `research/01-mcp-discovery/`.

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/codegate.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.
     2  
     3  A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
     4  and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
     5  runner accepts a record only when
     6    * the file's current bytes hash to the recorded SHA-256,
     7    * the transcript exists and hashes to the recorded transcript SHA-256,
     8    * the transcript lies inside the repo, its `.exit` file next to it reads 0, and its header says `model: gpt-6.1-sol` and
     9      read-only sandbox, and
    10    * either the record is `clean`: Sol's final message holds the token of the current bytes (Sol read exactly these
    11      bytes), lists no BLOCK or WARN, and the transcript ends with `VERDICT: CLEAN`; or the record is
    12      `fixed-after-escalation`: Sol's output names this file, every finding the record lists names this file and is closed
    13      in 08-audit/findings.jsonl, and no BLOCK finding that names this file is still open.
    14  A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.
    15  
    16  Two checks keep a builder from writing the evidence it is judged by:
    17    * the transcript's `session id:` must name a real session in the Codex session store (`~/.codex/sessions`, outside every
    18      audited file; `ZS_CODEX_SESSIONS` overrides it only in the engine test run): the stored session's model is Sol, its sandbox read-only, it
    19      completed, and its final message is the final message in the transcript;
    20    * a `fixed-after-escalation` record needs, besides the escalation transcript that closed the findings, a
    21      `confirm_transcript` of a Sol session whose final message names the token of the FINAL bytes and ends
    22      `VERDICT: CLEAN`. A later edit changes the token; the old transcript cannot cover it.
    23  """
    24  from __future__ import annotations
    25  
    26  import json
    27  import os
    28  import re
    29  from dataclasses import dataclass
    30  from pathlib import Path
    31  
    32  from _lib.hashing import sha256_file
    33  
    34  REVIEWS = "08-audit/checks/reviews"
    35  CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
    36  SOL_MODEL = "gpt-6.1-sol"
    37  CLOSED = ("fixed", "false", "no_change_needed")
    38  _FINDING_LINE = re.compile(r"^\s*-\s*\**(BLOCK|WARN)\b", re.M)
    39  
    40  
    41  def token(rel: str, sha: str) -> str:
    42      return f"{rel}@{sha[:16]}"
    43  
    44  
    45  def core_members(root: Path) -> list[str]:
    46      d = Path(root) / "03-pipelines" / "verify"
    47      names = sorted(p.name for p in d.glob("*.py"))
    48      return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]
    49  
    50  
    51  def core_sha(root: Path) -> tuple[str, dict[str, str]]:
    52      from _lib.hashing import sha256_json
    53      files = {}
    54      for rel in core_members(root):
    55          p = Path(root) / rel
    56          files[rel] = sha256_file(p) if p.is_file() else "missing"
    57      return sha256_json(files), files
    58  
    59  
    60  @dataclass(frozen=True)
    61  class Verdict:
    62      ok: bool
    63      reason: str
    64      record: dict | None = None
    65  
    66  
    67  def _load(path: Path) -> dict | None:
    68      try:
    69          d = json.loads(path.read_text(encoding="utf-8"))
    70          return d if isinstance(d, dict) else None
    71      except (OSError, ValueError):
    72          return None
    73  
    74  
    75  def _names(rels: list[str]) -> list[str]:
    76      """The ways a finding can name a file: the repo-relative path, or its last two parts (`verify/ctx.py`)."""
    77      out = []
    78      for r in rels:
    79          out.append(r)
    80          parts = r.split("/")
    81          if len(parts) > 2:
    82              out.append("/".join(parts[-2:]))
    83      return out
    84  
    85  
    86  def _mentions(row: dict, rels: list[str]) -> bool:
    87      if row.get("file") in rels:
    88          return True
    89      text = f"{row.get('file') or ''} {row.get('title') or ''}"
    90      return any(re.search(r"(?<![\w./-])" + re.escape(n) + r"(?![\w-])", text) for n in _names(rels))
    91  
    92  
    93  def _closed(root: Path, ids: list[str], rels: list[str] | None = None) -> tuple[bool, str]:
    94      """Every listed finding is closed (and, with `rels`, names one of those files), and no BLOCK finding that names one
    95      of those files is still open (a fix round cannot leave a BLOCK against the file behind and list only the rest)."""
    96      rows = {}
    97      p = Path(root) / "08-audit" / "findings.jsonl"
    98      try:
    99          for ln in p.read_text(encoding="utf-8").splitlines():
   100              if ln.strip():
   101                  r = json.loads(ln)
   102                  if isinstance(r, dict):
   103                      rows[r.get("id")] = r      # later rows supersede earlier ones
   104      except (OSError, ValueError):
   105          return False, "findings.jsonl cannot be read"
   106      for i in ids:
   107          r = rows.get(i)
   108          if r is None:
   109              return False, f"finding {i} is not in findings.jsonl"
   110          if r.get("status") not in CLOSED:
   111              return False, f"finding {i} is {r.get('status')}"
   112          if rels is not None and not _mentions(r, rels):
   113              return False, f"finding {i} does not name {rels[0] if len(rels) == 1 else 'a verifier core file'}"
   114      if rels is not None:
   115          still = [i for i, r in rows.items() if r.get("kind") != "review" and r.get("severity") == "BLOCK"
   116                   and r.get("status") not in CLOSED + ("tracked",) and _mentions(r, rels)]
   117          if still:
   118              return False, f"BLOCK findings against this file are still open: {still[:4]}"
   119      return True, "all listed findings closed"
   120  
   121  
   122  def _transcript_path(root: Path, rec: dict, field: str = "transcript") -> Path | None:
   123      rel = str(rec.get(field) or "")
   124      if not rel or Path(rel).is_absolute():
   125          return None
   126      tp = (Path(root) / rel).resolve()
   127      try:
   128          tp.relative_to(Path(root).resolve())
   129      except ValueError:
   130          return None
   131      return tp
   132  
   133  
   134  def _final(txt: str) -> str:
   135      """Sol's last message: everything after the last `codex` marker."""
   136      i = txt.rfind("\ncodex\n")
   137      return txt[i:] if i >= 0 else ""
   138  
   139  
   140  
   141  def _under_tests() -> bool:
   142      """True only when this process is the engine's own test run (`engine test`, `python -m unittest`). A verify run, a check
   143      or a script the builder starts never is, so the environment cannot swap in a store of fabricated sessions there."""
   144      import sys
   145      a = [os.path.basename(x) for x in sys.argv[:3]]
   146      return "unittest" in sys.modules and (a[:1] == ["unittest"] or a[:1] == ["__main__.py"] or "test" in a[1:2])
   147  
   148  
   149  def _sessions_dir() -> Path:
   150      """The Codex session store: `~/.codex/sessions`. `ZS_CODEX_SESSIONS` replaces it only inside the engine's own test run."""
   151      override = os.environ.get("ZS_CODEX_SESSIONS") if _under_tests() else None
   152      return Path(override or (Path.home() / ".codex" / "sessions"))
   153  
   154  
   155  def _inside(path: Path, root: Path | None) -> bool:
   156      """True when `path` (symlinks resolved) is the audited tree or sits under it. A session store a builder can write is not
   157      evidence, so a store, or one rollout file, that lives in the repo being audited is never accepted."""
   158      if root is None:
   159          return False
   160      try:
   161          Path(path).resolve().relative_to(Path(root).resolve())
   162      except ValueError:
   163          return False
   164      return True
   165  
   166  
   167  def _norm(s: str) -> str:
   168      return re.sub(r"\s+", " ", s or "").strip()
   169  
   170  
   171  def _authenticate_session(txt: str, root: Path | None = None, model_expected: str = SOL_MODEL) -> tuple[bool, str]:
   172      """The transcript is the record of a real Sol session: its session id exists in the Codex session store, the stored session
   173      ran gpt-6.1-sol in a read-only sandbox and completed, and the stored final message is the transcript's final message."""
   174      m = re.search(r"^session id:\s*([0-9a-f-]{36})\s*$", txt[:4000], re.M)
   175      if not m:
   176          return False, "the transcript header has no session id"
   177      sid = m.group(1)
   178      base = _sessions_dir()
   179      if _inside(base, root):
   180          return False, f"the Codex session store ({base}) is inside the audited repo: a store the builder can write proves nothing"
   181      hits = sorted(base.glob(f"*/*/*/rollout-*-{sid}.jsonl")) if base.is_dir() else []
   182      if len(hits) != 1:
   183          return False, f"session {sid[:8]} is not in the Codex session store ({base}): the review cannot be authenticated"
   184      if _inside(hits[0], root):
   185          return False, f"session {sid[:8]} resolves to a file inside the audited repo (a link out of the store): refused"
   186      model = sandbox = last = None
   187      done = False
   188      meta_id = None
   189      try:
   190          with hits[0].open(encoding="utf-8") as fh:
   191              for ln in fh:
   192                  try:
   193                      r = json.loads(ln)
   194                  except ValueError:
   195                      continue
   196                  pl = r.get("payload") or {}
   197                  if r.get("type") == "session_meta":
   198                      meta_id = pl.get("id")
   199                  elif r.get("type") == "turn_context":
   200                      model = pl.get("model")
   201                      sandbox = (pl.get("sandbox_policy") or {}).get("type")
   202                  elif r.get("type") == "event_msg" and pl.get("type") == "task_complete":
   203                      done = True
   204                      last = pl.get("last_agent_message")
   205      except OSError as exc:
   206          return False, f"the stored session cannot be read: {exc}"
   207      if meta_id != sid:
   208          return False, "the stored session id does not match the transcript"
   209      if model != model_expected or sandbox != "read-only":
   210          return False, f"the stored session ran {model!r} in {sandbox!r}, not {model_expected} read-only"
   211      if not done or not isinstance(last, str) or not last.strip():
   212          return False, "the stored session never completed with a final message"
   213      fin = _final(txt)[len("\ncodex\n"):]
   214      body, sep, tail = fin.partition("\ntokens used\n")
   215      body = re.sub(r"(?:\nhook: [^\n]*)+\s*$", "", body)                           # hook status lines `codex exec` prints after the message
   216      tail_msg = _norm(re.sub(r"^\s*[\d,]+\s*", "", tail)) if sep else ""      # `codex exec` repeats the message after the token count
   217      if _norm(body) != _norm(last) or tail_msg not in ("", _norm(last)):
   218          return False, "the transcript's final message is not exactly the final message of the stored session"
   219      return True, "session authenticated"
   220  
   221  def _check_transcript(root: Path, rec: dict, need_token: str | None, field: str = "transcript") -> tuple[bool, str]:
   222      tp = _transcript_path(root, rec, field)
   223      if tp is None or not tp.is_file():
   224          return False, "no Sol transcript on file inside the repo"
   225      if sha256_file(tp) != rec.get(f"{field}_sha256"):
   226          return False, "the Sol transcript changed after the record was made"
   227      ex = tp.with_suffix(".exit")
   228      try:
   229          code = ex.read_text(encoding="utf-8").strip()
   230      except OSError:
   231          code = None
   232      if code != "0":
   233          return False, f"the Sol review did not finish with exit 0 (exit file: {code if code is not None else 'missing'})"
   234      txt = tp.read_text(encoding="utf-8", errors="replace")
   235      head = txt[:4000]
   236      if f"model: {SOL_MODEL}" not in head:
   237          return False, f"the transcript header is not a {SOL_MODEL} session"
   238      if "sandbox: read-only" not in head:
   239          return False, "the transcript is not from a read-only review session"
   240      ok, why = _authenticate_session(txt, root)
   241      if not ok:
   242          return False, why
   243      if need_token is not None:
   244          fin = _final(txt)
   245          if not fin or need_token not in fin:
   246              return False, "Sol's final message does not name these exact bytes"
   247          if _FINDING_LINE.search(fin):
   248              return False, "Sol's final message lists BLOCK or WARN findings: the record cannot be clean"
   249          last = [ln.strip() for ln in txt.splitlines() if ln.strip()][-1:] or [""]
   250          if last[0] != "VERDICT: CLEAN":
   251              return False, f"the transcript does not end with `VERDICT: CLEAN` (last line {last[0][:40]!r})"
   252      return True, "transcript ok"
   253  
   254  
   255  def _names_file(root: Path, rec: dict, rels: list[str]) -> bool:
   256      """Sol's own output (below the prompt echo) names at least one of these files: the review covered it."""
   257      tp = _transcript_path(root, rec)
   258      txt = tp.read_text(encoding="utf-8", errors="replace") if tp and tp.is_file() else ""
   259      i = txt.find("\ncodex\n")
   260      out = txt[i:] if i >= 0 else ""
   261      return any(re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", out) for n in _names(rels))
   262  
   263  
   264  def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
   265      """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   266      root = Path(root)
   267      f = root / rel_file
   268      if not f.is_file():
   269          return Verdict(False, f"{rel_file} does not exist")
   270      rec = _load(root / REVIEWS / f"{rid}.json")
   271      if rec is None:
   272          return Verdict(False, f"no Sol review record for {rid}")
   273      sha = sha256_file(f)
   274      if rec.get("sha256") != sha:
   275          return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   276      if rec.get("path") != rel_file:
   277          return Verdict(False, "the record names a different file", rec)
   278      verdict = rec.get("verdict")
   279      if verdict == "clean":
   280          ok, why = _check_transcript(root, rec, token(rel_file, sha))
   281      elif verdict == "fixed-after-escalation":
   282          ok, why = _check_transcript(root, rec, None)
   283          if ok:
   284              ok, why = _check_transcript(root, rec, token(rel_file, sha), "confirm_transcript")
   285              why = f"confirmation review of the final bytes: {why}" if not ok else why
   286          if ok and not _names_file(root, rec, [rel_file]):
   287              ok, why = False, f"the Sol transcript never names {rel_file}: it did not review this file"
   288          if ok:
   289              ids = rec.get("closed_findings") or []
   290              if not ids:
   291                  ok, why = False, "fixed-after-escalation record lists no findings"
   292              else:
   293                  ok, why = _closed(root, ids, [rel_file])
   294      else:
   295          ok, why = False, f"unknown verdict {verdict!r}"
   296      return Verdict(ok, why, rec)
   297  
   298  
   299  def check_core(root: Path) -> Verdict:
   300      root = Path(root)
   301      rec = _load(root / REVIEWS / "_core.json")
   302      if rec is None:
   303          return Verdict(False, "no Sol review record for the verifier core")
   304      now, files = core_sha(root)
   305      if rec.get("core_sha256") != now:
   306          changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
   307          return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
   308      verdict = rec.get("verdict")
   309      toks = [token(k, v) for k, v in files.items()]
   310  
   311      def names_all(field: str) -> tuple[bool, str]:
   312          ok, why = _check_transcript(root, rec, toks[0] if toks else "", field)
   313          if ok:
   314              tp = _transcript_path(root, rec, field)
   315              text = _final(tp.read_text(encoding="utf-8", errors="replace"))     # Sol's final message only
   316              missing = [t for t in toks if t not in text]
   317              if missing:
   318                  ok, why = False, f"Sol's final message does not name these exact bytes: {missing[:3]}"
   319          return ok, why
   320  
   321      if verdict == "clean":
   322          ok, why = names_all("transcript")
   323      elif verdict == "fixed-after-escalation":
   324          members = list(files)
   325          ok, why = _check_transcript(root, rec, None)
   326          if ok:
   327              ok, why = names_all("confirm_transcript")
   328              why = f"confirmation review of the final bytes: {why}" if not ok else why
   329          if ok and not _names_file(root, rec, members):
   330              ok, why = False, "the Sol transcript names no verifier core file"
   331          if ok:
   332              ids = rec.get("closed_findings") or []
   333              ok, why = (_closed(root, ids, members) if ids else (False, "fixed-after-escalation record lists no findings"))
   334      else:
   335          ok, why = False, f"unknown verdict {verdict!r}"
   336      return Verdict(ok, why, rec)
   337  
   338  
   339  def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
   340                   closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "",
   341                   confirm_transcript_rel: str | None = None) -> Path:
   342      from _lib.atomic import atomic_write_json
   343      root = Path(root)
   344      sha = sha256_file(root / rel_file)
   345      tp = root / transcript_rel
   346      rec = {"id": rid, "path": rel_file, "sha256": sha, "review_token": token(rel_file, sha), "reviewer": SOL_MODEL,
   347             "effort": "xhigh", "transcript": transcript_rel, "transcript_sha256": sha256_file(tp),
   348             "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   349      if confirm_transcript_rel:
   350          rec["confirm_transcript"] = confirm_transcript_rel
   351          rec["confirm_transcript_sha256"] = sha256_file(root / confirm_transcript_rel)
   352      return atomic_write_json(root / REVIEWS / f"{rid}.json", rec)
   353  
   354  
   355  def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
   356                        reviewed_at: str | None = None, note: str = "", confirm_transcript_rel: str | None = None) -> Path:
   357      from _lib.atomic import atomic_write_json
   358      root = Path(root)
   359      digest, files = core_sha(root)
   360      tp = root / transcript_rel
   361      rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
   362             "transcript": transcript_rel, "transcript_sha256": sha256_file(tp), "verdict": verdict,
   363             "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   364      if confirm_transcript_rel:
   365          rec["confirm_transcript"] = confirm_transcript_rel
   366          rec["confirm_transcript_sha256"] = sha256_file(root / confirm_transcript_rel)
   367      return atomic_write_json(root / REVIEWS / "_core.json", rec)

 succeeded in 0ms:
     1  """Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
     2  
     3  The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
     4  report of itself.
     5  """
     6  from __future__ import annotations
     7  
     8  import json
     9  import re
    10  import shutil
    11  import statistics
    12  import tempfile
    13  from pathlib import Path
    14  
    15  PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?(?:\s*[:\-]?\s+(.*))?\s*$")
    16  
    17  
    18  class MeasureError(RuntimeError):
    19      """A measurement command failed (missing file, non-zero exit, timeout). Raised so the check scores 0 instead of reading
    20      an empty result as a clean one."""
    21  
    22  
    23  def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    24      """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail.
    25      A command that failed (non-zero exit, timeout) or printed no part line adds a failing part."""
    26      out: list[tuple[str, bool, str]] = []
    27      lines = cmd.lines()
    28      for i, ln in enumerate(lines):
    29          m = PART.match(ln)
    30          if not m:
    31              continue
    32          tag, name = m.group(1).upper(), (m.group(2) or "").strip() or "(unnamed)"
    33          if tag == "WARN" and not warn_ok:
    34              ok = False
    35          else:
    36              ok = tag in ("PASS", "OK", "WARN")
    37          detail = ""
    38          if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    39              detail = lines[i + 1].strip()
    40          out.append((name[:140], ok, detail[:240]))
    41      if not out:
    42          out.append(("the command printed PASS/FAIL lines", False, f"no part line; exit {cmd.rc}"))
    43      if not cmd.ok:
    44          out.append(("the command finished with exit 0", False, f"exit {cmd.rc}{' (timed out)' if cmd.timed_out else ''}"))
    45      return out
    46  
    47  
    48  def probe(ctx, path) -> dict | None:
    49      """ffprobe the file ourselves (not the pipeline's report)."""
    50      p = ctx.path(path)
    51      if not p.is_file():
    52          return None
    53      ctx.sha(p)
    54      c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    55      if not c.ok:
    56          return None
    57      try:
    58          return json.loads(c.out[c.out.find("{"):])
    59      except ValueError:
    60          return None
    61  
    62  
    63  def video_stream(pr: dict) -> dict:
    64      return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    65  
    66  
    67  def audio_stream(pr: dict) -> dict:
    68      return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    69  
    70  
    71  def fps(stream: dict) -> float | None:
    72      try:
    73          a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    74          return int(a) / int(b) if int(b) else None
    75      except (ValueError, ZeroDivisionError):
    76          return None
    77  
    78  
    79  def loudness(ctx, path) -> dict | None:
    80      """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    81      p = ctx.path(path)
    82      if not p.is_file():
    83          return None
    84      ctx.sha(p)
    85      c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    86      if not c.ok:
    87          return None
    88      tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    89      i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    90      tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    91      if not i:
    92          return None
    93      return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    94  
    95  
    96  def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    97      """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines. An empty
    98      list means the filter ran over the whole file and found nothing; a missing file or a failed run raises MeasureError."""
    99      p = ctx.path(path)
   100      if not p.is_file():
   101          raise MeasureError(f"{filt.split('=')[0]}: {ctx.rel(p)} does not exist")
   102      ctx.sha(p)
   103      flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
   104      c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
   105      if not c.ok:
   106          raise MeasureError(f"{filt.split('=')[0]} on {ctx.rel(p)} failed: exit {c.rc}; {c.out.strip()[-200:]}")
   107      return [ln for ln in c.lines() if re.search(rx, ln)]
   108  
   109  
   110  def median(xs):
   111      return statistics.median(xs) if xs else None
   112  
   113  
   114  def tempdir(prefix: str = "verify-") -> Path:
   115      return Path(tempfile.mkdtemp(prefix=prefix))
   116  
   117  
   118  def rmtree(p: Path) -> None:
   119      shutil.rmtree(p, ignore_errors=True)
   120  
   121  
   122  def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   123      """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   124      return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   125  
   126  
   127  def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   128      es = qc_checks(qc, *rubrics)
   129      bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   130      return (bool(es) and not bad), bad
   131  
   132  
   133  def count_words(s: str) -> int:
   134      return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   135  
   136  
   137  def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = (), require: tuple = ()) -> tuple[str, bool, str]:
   138      """Run pytest over `paths` (uv, python 3.12) and return a part. It passes only when pytest exits 0, at least `min_tests`
   139      passed, NO test was skipped, expected-failed, deselected or errored (a green run that did not run a test proves nothing
   140      about it), and every name in `require` is the name of a test that PASSED in this run. A `require` entry is a test
   141      function name, or a node-id fragment such as `test_b2.py::VersionTwo::test_x`. A caller that knows which tests its row
   142      needs names them: fifteen unrelated passing tests cannot stand in for the planted-mutation tests (RUBRIC B1 to B5)."""
   143      argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   144              "-rA", *extra, *paths]
   145      c = ctx.sh(argv, timeout=900)
   146      m = re.search(r"(\d+) passed", c.out)
   147      f = re.search(r"(\d+) failed", c.out)
   148      n = int(m.group(1)) if m else 0
   149      failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   150      passed_ids = re.findall(r"^PASSED (\S+)", c.out, re.M)
   151      passed_names = {i.split("::")[-1].split("[")[0] for i in passed_ids}
   152      not_run = {k: int(v) for v, k in re.findall(r"(\d+) (skipped|xfailed|xpassed|deselected|errors?)\b", c.out)}
   153      missing = [r for r in require if r not in passed_names and not any(r in i for i in passed_ids)]
   154      ok = c.rc == 0 and n >= min_tests and not f and not not_run and not missing
   155      detail = f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "")
   156      if not_run:
   157          detail += f"; not run or not clean: {not_run}"
   158      if require:
   159          detail += f"; named tests passed {len(require) - len(missing)}/{len(require)}" + (f", missing {missing[:4]}" if missing else "")
   160      return (name, ok, detail + f"; exit {c.rc}")
   161  
   162  
   163  def cmd_json(cmd):
   164      """The first JSON object in a command's output, or {}."""
   165      out = cmd.out
   166      i = out.find("{")
   167      if i < 0:
   168          return {}
   169      try:
   170          return json.loads(out[i:])
   171      except ValueError:
   172          dec = json.JSONDecoder()
   173          try:
   174              return dec.raw_decode(out[i:])[0]
   175          except ValueError:
   176              return {}
   177  
   178  
   179  def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   180      return (name, bool(ok), detail[:240])
   181  
   182  
   183  def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
   184      """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   185      record is missing the row is `waiting on a person` (earns 0, says exactly what is missing).
   186  
   187      Only a record that `decisions.status` re-verified on Slack (state `recorded` in `ctx.shared.dec`, see
   188      decisions.verify_row) clears the wait. A call that names no record id cannot pass: a bare ledger row such as
   189      {"decision": "approve", "carrier": "slack_thread"} is not a signed record.
   190  
   191      A record whose carrier is another pipeline (the gate ledger for B3 and D6, the product tick for E2, the watchlist
   192      approval for C1) is passed as `external=True` only when the check itself just re-verified that carrier from the
   193      live thread and bytes; a check that has no pending item and did not verify its carrier cannot pass by saying so."""
   194      r = ctx.all_of(parts)
   195      if not r["passed"]:
   196          return r
   197      dec = getattr(ctx.shared, "dec", {}) or {}
   198      pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   199      if not record_ids and not external and not pending:
   200          pending = ["no re-verified signed record is named for this row (a ledger row alone does not count; the check must "
   201                     "name a decisions record id)"]
   202      if pending:
   203          return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   204      return r
   205  
   206  
   207  def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   208      """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   209      [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   210      import subprocess
   211      from _lib import envsafe
   212      if len(images) != 1 or not questions:          # the questions name one state key `frame`: one image per call
   213          return None
   214      payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   215                            "images": {k: str(v) for k, v in images.items()}})
   216      env, _ = envsafe.clean_env(keep=("TYPESAFE_API_KEY",))        # no billed key or posting token reaches the child
   217      try:
   218          r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
   219          ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   220          if not isinstance(ans, dict) or not set(questions) <= set(ans):
   221              return None
   222          return {q: float(ans[q]["noul"]) for q in questions}
   223      except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   224          return None
   225  
   226  
   227  def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   228      """Re-hash every output and every hashed input listed in `<reldir>/manifest.json` from the bytes. Paths resolve
   229      against the manifest's own folder only; a listed output, or a listed input that carries a sha256, that is missing
   230      fails. An input without a path (an asset id) is not a file to re-hash."""
   231      man = ctx.json(f"{reldir}/{fname}", {}) or {}
   232      if not isinstance(man, dict):
   233          man = {}
   234      base = ctx.path(reldir)
   235      bad, n = [], 0
   236      for side in ("outputs", "inputs"):
   237          for e in man.get(side, []) or []:
   238              if not isinstance(e, dict):
   239                  bad.append(f"{side} entry {str(e)[:40]} is not an object")
   240                  continue
   241              p = e.get("path") or ""
   242              if not p:
   243                  if side == "outputs":
   244                      bad.append("an output has no path")
   245                  continue
   246              f = base / p
   247              if not f.is_file():
   248                  if side == "outputs" or e.get("sha256"):
   249                      bad.append(f"{p} missing")
   250                  continue
   251              n += 1
   252              if ctx.sha(f) != e.get("sha256"):
   253                  bad.append(f"{p} changed since the manifest")
   254      outs = len(man.get("outputs", []) or [])
   255      return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   256  
   257  
   258  def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   259      """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   260      r = ctx.engine(*args, timeout=timeout)
   261      ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   262      tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   263      return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   264  
   265  
   266  def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   267      """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran and were not skipped."""
   268      r = ctx.engine("test", "--only", pipeline, timeout=900)
   269      n = sum(int(x) for x in re.findall(r"Ran (\d+) tests?", r.out))
   270      skipped = sum(int(x) for x in re.findall(r"skipped=(\d+)", r.out))
   271      xfail = sum(int(x) for x in re.findall(r"expected failures=(\d+)", r.out))
   272      real = n - skipped - xfail
   273      return (name, r.ok and real >= min_tests, f"ran {n} tests, {skipped} skipped, {xfail} expected failures; exit {r.rc}")
   274  
   275  
   276  def _num(x) -> float | None:
   277      return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else None
   278  
   279  
   280  DIMENSIONS = ("opening_clarity", "truthful_proof", "visual_continuity", "phone_readability", "pacing_structure", "voice")
   281  ROLES = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
   282  
   283  
   284  def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
   285      """Recompute one judge's rule from the raw ballot (SPEC 6.3): the ballot must be valid for the folder the judge saw (all six
   286      dimensions as integers 1-5, a citation per dimension that points inside the item, a note, a last-third observation), the
   287      candidate's mean 4.4+, every dimension 4+, strictly above the comparison and all three slop controls, and ranked first."""
   288      labels = {str(k): str(v) for k, v in (labels or {}).items()}
   289      if sorted(labels.values()) != sorted(ROLES):
   290          return False, f"{judge}: the key's labels do not name exactly {list(ROLES)}"
   291      if not family or ballot.get("family") != family:
   292          return False, f"{judge}: ballot family {ballot.get('family')!r}, roster {family!r}"
   293      if (ballot.get("inputs_consumed") or {}).get("modality") != modality or ballot.get("modality") != modality:
   294          return False, f"{judge}: the ballot does not record the {modality} modality it consumed"
   295      try:
   296          errs = core.validate_ballot(ballot, labels=list(labels), extents=core.extents_for_judge(jdir))
   297      except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
   298          return False, f"{judge}: cannot validate the ballot against its folder ({type(exc).__name__}: {str(exc)[:80]})"
   299      if errs:
   300          return False, f"{judge}: ballot invalid: {errs[0][:140]}"
   301      means = core.ballot_means(ballot)
   302      by_role = {labels[lab]: m for lab, m in means.items()}
   303      cl = next(lab for lab, r in labels.items() if r == "candidate")
   304      cs = ballot["items"][cl]["scores"]
   305      fails = []
   306      if by_role["candidate"] < 4.4:
   307          fails.append(f"mean {by_role['candidate']}")
   308      low = [d for d in DIMENSIONS if cs[d] < 4]
   309      if low:
   310          fails.append(f"dimensions under 4: {low}")
   311      ties = [r for r in ROLES[1:] if not by_role["candidate"] > by_role[r]]
   312      if ties:
   313          fails.append(f"candidate not strictly above {ties}")
   314      rk = ballot["ranking"]
   315      if rk[0] != cl:
   316          fails.append("candidate not ranked first")
   317      return (not fails), f"{judge}: " + ("; ".join(fails) or f"mean {by_role['candidate']:.2f} ok")
   318  
   319  
   320  def _asset_digest(ctx, core, rel: str) -> str | None:
   321      """Digest of a shipped asset (a file's SHA-256, a folder's tree digest), recorded as inputs of the check."""
   322      p = ctx.path(rel)
   323      if p.is_file():
   324          return ctx.sha(p)
   325      if p.is_dir():
   326          for f in sorted(p.rglob("*")):
   327              if f.is_file():
   328                  ctx.sha(f)
   329          return core.tree_digest(p)
   330      return None
   331  
   332  
   333  def _evaluate_pack(ctx, core, vdir: Path) -> dict:
   334      """Authenticate one blind pack from bytes and recompute its pass rule. Returns {passed, candidate, why, families}."""
   335      from _lib.hashing import canonical_json, sha256_bytes, sha256_json
   336      pack = vdir / "pack"
   337      out = {"passed": False, "candidate": None, "why": [], "families": set()}
   338      why = out["why"]
   339      try:
   340          rows = core.ledger_read(pack)
   341          ok, reason = core.ledger_verify(rows)
   342          if not ok:
   343              why.append(f"ledger: {reason}")
   344              return out
   345          head = next((e for e in rows if e.get("event") == "pack"), None)
   346          opened = next((e for e in rows if e.get("event") == "open"), None)
   347          keyf = pack / "sealed" / "key.opened.json"
   348          if not head or not opened or not keyf.is_file():
   349              why.append("no pack row, no open row or no opened key")
   350              return out
   351          ctx.sha(keyf)
   352          key = json.loads(keyf.read_text("utf-8"))
   353          kh = sha256_bytes(canonical_json(key))
   354          if kh != head["data"].get("key_commitment") or kh != opened["data"].get("key_sha256"):
   355              why.append("the opened key does not match the commitment in the hash-chained ledger")
   356              return out
   357          roster = key.get("roster") if isinstance(key.get("roster"), dict) else {}
   358          exp = {e["judge"]: e["family"] for e in head["data"].get("expected", [])}
   359          if not roster or roster != exp:
   360              why.append("the key's roster differs from the roster committed in the ledger")
   361              return out
   362          locks = {}
   363          for e in rows:
   364              if e.get("event") == "lock":
   365                  locks.setdefault(e["data"]["judge"], e["data"]["ballot_sha256"])
   366          if sorted(key.get("items", {})) != sorted(ROLES) or key.get("candidate_role") != "candidate":
   367              why.append(f"the key must hold exactly {list(ROLES)}")
   368              return out
   369          cand = key["items"]["candidate"]
   370          out["candidate"] = cand.get("source_sha256")
   371          pack_hashes = head["data"].get("judge_pack_sha256") or {}
   372          for judge, family in sorted(roster.items()):
   373              bp = pack / "ballots" / f"{judge}.json"
   374              if judge not in locks or not bp.is_file():
   375                  why.append(f"{judge}: no locked ballot (missing data fails)")
   376                  continue
   377              ctx.sha(bp)
   378              ballot = json.loads(bp.read_text("utf-8"))
   379              if sha256_json(ballot) != locks[judge]:
   380                  why.append(f"{judge}: ballot bytes changed after the lock")
   381                  continue
   382              jdir = pack / "judges" / judge
   383              seen = core.pack_sha256(jdir) if jdir.is_dir() else None
   384              if not seen or seen != pack_hashes.get(judge) or ballot.get("pack_sha256") != seen:
   385                  why.append(f"{judge}: the folder the judge saw differs from the folder packed in the ledger")
   386                  continue
   387              labels = (key.get("labels") or {}).get(judge) or {}
   388              if any(core.tree_files(jdir / "items" / lab) != key["items"].get(role, {}).get("shown") for lab, role in labels.items()):
   389                  why.append(f"{judge}: an item differs from the item the key commits to")
   390                  continue
   391              okj, msg = _judge_from_ballot(core, jdir, judge, ballot, labels, family, key.get("modality") or "")
   392              if okj:
   393                  out["families"].add(family)
   394              else:
   395                  why.append(msg)
   396      except (OSError, ValueError, KeyError, TypeError, StopIteration) as exc:
   397          why.append(f"pack unreadable ({type(exc).__name__}: {str(exc)[:80]})")
   398          return out
   399      out["passed"] = not why and len(out["families"]) >= 3
   400      if not why and len(out["families"]) < 3:
   401          why.append(f"only {len(out['families'])} family(ies) passed; three are needed")
   402      return out
   403  
   404  
   405  def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
   406      """The blind-panel half of a row (SPEC 6.3). Every pack under A/blind/<kind>/ is authenticated from bytes (hash-chained
   407      ledger, key commitment, locked ballots, the folder each judge saw) and its pass rule is recomputed from the raw ballots
   408      (checked against the judge package's own ballot validator: six dimensions, scores 1-5, citations that point inside the
   409      item, last-third note, forced ranking). `examples` lists the shipped assets that must each be covered: the newest pack
   410      whose candidate digest equals the asset's current bytes must pass, so one pack cannot stand in for eight scripts and a
   411      frozen copy of an asset cannot stand in for the asset. Without `examples` the pack's own candidate must be a file or folder
   412      inside the engine that still has the judged bytes (`allow_frozen` lets it sit under 08-audit)."""
   413      name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   414      try:
   415          from judge import core
   416      except ImportError as exc:
   417          return (name, False, f"the judge package cannot be imported ({exc})")
   418      base = ctx.A / "blind" / kind
   419      packs = []
   420      if base.is_dir():
   421          for v in sorted(base.glob("*/verdict.json")):
   422              vj = ctx.json(ctx.rel(v), {}) or {}
   423              if (v.parent / "pack").is_dir():
   424                  packs.append((str(vj.get("checked_at", "")), v.parent))
   425      packs.sort(key=lambda x: x[0])
   426      if not packs:
   427          return (name, False, f"no pack under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   428      evals = [(at, d, _evaluate_pack(ctx, core, d)) for at, d in packs]
   429      notes, bad = [], []
   430      if examples is None:
   431          at, d, ev = evals[-1]
   432          key = ctx.json(ctx.rel(d / "pack" / "sealed" / "key.opened.json"), {}) or {}
   433          src = str(((key.get("items") or {}).get("candidate") or {}).get("source_path") or "")
   434          frozen = src.startswith("08-audit/") or not src
   435          now = _asset_digest(ctx, core, src) if src and not Path(src).is_absolute() and ".." not in Path(src).parts else None
   436          if not now or now != ev["candidate"] or (frozen and not allow_frozen):
   437              bad.append(f"candidate {src or '?'} {'is a frozen audit copy' if now and frozen and not allow_frozen else 'bytes changed or not found'}")
   438          if not ev["passed"]:
   439              bad.append(f"{d.name}: {'; '.join(ev['why'][:3]) or 'not passing'}")
   440          notes.append(f"{d.name}: families {sorted(ev['families'])}")
   441      else:
   442          if not examples:
   443              bad.append("no shipped example is named for this panel")
   444          for ex in examples:
   445              dig = _asset_digest(ctx, core, ex)
   446              cover = [(at, d, ev) for at, d, ev in evals if dig and ev["candidate"] == dig]
   447              if not dig:
   448                  bad.append(f"{ex} not found")
   449              elif not cover:
   450                  bad.append(f"{ex}: no pack judged these bytes")
   451              elif not cover[-1][2]["passed"]:
   452                  bad.append(f"{ex}: newest pack {cover[-1][1].name} fails: {'; '.join(cover[-1][2]['why'][:2]) or 'not passing'}")
   453              else:
   454                  notes.append(f"{ex} ok via {cover[-1][1].name}")
   455      return (name, not bad, f"{len(evals)} packs authenticated; " + ("; ".join(bad[:4]) or "; ".join(notes[:4])))

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """08-audit/findings.jsonl: every Sol review finding for the build, with its severity and its state.
     2  
     3  The source is what each package builder wrote after its Sol review: `08-audit/reviews/Pnn-sol.md` (the transcript, kept
     4  verbatim, with an `.exit` file) and `Pnn-fixes.md` (one row per finding: verdict and fix). `compile_findings` reads those
     5  files and writes one row per finding and one `review` row per package. Rows for packages outside P01..P12 (this
     6  package's own review rounds) are kept as they are.
     7  
     8  Status of a finding:
     9    fixed      the fix is in the tree and a test or a command covers it.
    10    false      the builder showed the finding is wrong (the reason is in the fixes file).
    11    tracked    a BLOCK whose remainder is a named rubric row that is scored on its own (a person's record, a panel run).
    12               It stays visible here and cannot hide: the row scores 0 until the remainder is done.
    13    open       anything else. An open BLOCK fails hard gate HG9.
    14  
    15  Round fixes: findings of a review round outside P01..P12 (P13, this build's own rounds) live in the ledger as they were
    16  written. `08-audit/reviews/P13-fixes.md` (same table layout as Pnn-fixes.md, one row per finding id) updates them: a row
    17  replaces the status, verdict and fix of the ledger row with the same id, so a close is a reviewed record and not a hand edit.
    18  
    19  Source binding: a Sol review is bound to the bytes it reviewed by `08-audit/reviews/confirm/Pnn-confirm.json`
    20  (`review-confirm-v1`): a file-hash manifest taken at review time and a read-only gpt-6.1-sol transcript that prints the
    21  manifest token (`manifest@<16 hex>`) in its own answer and ends `VERDICT: CLEAN`. `confirmation()` reads and enforces
    22  it: every listed file must still hash as recorded, and the transcript must pass the same checks as a CODE gate record.
    23  `SOURCE_BINDING` findings close only when all twelve packages hold a valid record.
    24  """
    25  from __future__ import annotations
    26  
    27  import json
    28  import re
    29  from pathlib import Path
    30  
    31  from _lib.atomic import atomic_write_bytes
    32  from _lib.hashing import canonical_json, sha256_file, sha256_json
    33  
    34  REVIEWS = "08-audit/reviews"
    35  CONFIRM = "08-audit/reviews/confirm"
    36  # review rounds outside P01..P12 whose rows live in the ledger; `<round>-fixes.md` updates them by id
    37  ROUND_FIXES = {"P13": "08-audit/reviews/P13-fixes.md"}
    38  # findings that say "the reviews are not bound to the reviewed bytes"; they close only when every package has a valid confirmation
    39  SOURCE_BINDING = ("P13-HGb-9.3", "P13-find-source-binding", "P13S-B5")
    40  FINDINGS = "08-audit/findings.jsonl"
    41  PACKAGES = [f"P{n:02d}" for n in range(1, 13)]
    42  
    43  # A BLOCK that is fixed as far as the code can go and whose rest is a scored rubric row. Source: the Pnn-fixes.md verdict
    44  # PARTIAL, which names the row. Each entry is checked against the file text by `compile_findings` (the id must exist).
    45  TRACKED: dict[str, list[str]] = {
    46      "P03-B5": ["C1"],      # watchlist approval is a person's reply; hooks need spoken openers
    47      "P03-B6": ["C4"],      # the digest panel is scored by C4 and I2
    48      "P04-B3": ["C2"],      # DeepSeek spend approval: without one the pipeline uses Sonnet
    49      "P04-B7": ["C2", "I2"],  # the script panel is P10's, scored by C2 and I2
    50  }
    51  
    52  _SEV = {"B": "BLOCK", "W": "WARN", "N": "NIT"}
    53  
    54  # P11's first Sol run (08-audit/reviews/P11-sol.md) ended with a transcript only: no findings, no exit file. This package ran
    55  # the same review again; the rerun is the P11 review record and its bullets are findings that stay open until a fix is recorded.
    56  RERUNS = {"P11": "08-audit/checks/reviews/transcripts/P11-sol.md"}
    57  
    58  
    59  def _sev_from(text: str) -> str | None:
    60      m = re.search(r"\b(BLOCK|WARN|NIT)\b", text)
    61      return m.group(1) if m else None
    62  
    63  
    64  _UNRESOLVED = re.compile(r"\b(not|un)\s*-?(fixed|resolved|closed|mine)\b|\bunresolved\b|\bopen\b|\bpending\b|\bdeferred\b|\btodo\b"
    65                           r"|\bwon'?t fix\b|\bperson\b|\bnot (yet )?done\b")
    66  
    67  
    68  def _status(verdict: str) -> str:
    69      """Map a builder's verdict to a state. Only the leading verdict word decides false/real; a qualifier that says the
    70      fix is partial or not done (\"REAL (partly)\", \"CONFIRMED, not fixed\", \"REAL, PERSON\") never reads as fixed."""
    71      v = re.sub(r"\s+", " ", verdict.lower()).strip(" .*_")
    72      head = re.match(r"(false|partial|partly|real|confirmed|fixed)\b", v)
    73      if not head:
    74          return "open"
    75      word = head.group(1)
    76      if word == "false":
    77          return "false"
    78      if word in ("partial", "partly") or re.search(r"\bpart(ial|ly)\b", v):
    79          return "partial"
    80      if _UNRESOLVED.search(v):
    81          return "open"
    82      return "fixed"
    83  
    84  
    85  def _cells(line: str) -> list[str]:
    86      safe = line.strip().replace("\\|", "\x00")      # an escaped pipe (`\|`) is text, not a column break
    87      return [c.replace("\x00", "|").strip() for c in safe.strip("|").split("|")]
    88  
    89  
    90  def parse_fixes(text: str, package: str) -> list[dict]:
    91      """Rows of one Pnn-fixes.md. Handles the three layouts the builders used: a table with a header, a table whose
    92      header is `Finding | Verdict | ...`, and `B1 file:line text. VERDICT.` paragraphs."""
    93      rows: list[dict] = []
    94      lines = text.splitlines()
    95      heading_sev: str | None = None
    96      cols: list[str] | None = None
    97      seq = 0
    98      last_para: dict | None = None
    99      for ln in lines:
   100          if last_para is not None and ln.startswith("Fix:"):
   101              last_para["fix"] = ln[4:].strip()[:300]
   102              last_para = None
   103              continue
   104          h = re.match(r"^#{1,4}\s*(.*)$", ln)
   105          if h:
   106              heading_sev = _sev_from(h.group(1).upper()) or heading_sev
   107              cols = None
   108              continue
   109          if ln.startswith("|"):
   110              cs = _cells(ln)
   111              if all(re.fullmatch(r":?-{2,}:?", c) for c in cs):
   112                  continue
   113              low = [c.lower() for c in cs]
   114              if any(c in ("finding", "#") for c in low[:2]) and "verdict" in low:
   115                  cols = low
   116                  continue
   117              if cols is None and not re.match(r"^[BWN]-?\d+$", cs[0]):
   118                  continue
   119              row = dict(zip(cols or ["#", "finding", "verdict", "fix"], cs))   # headerless: id | finding | verdict | fix
   120              raw_id = cs[0]
   121              title = row.get("finding") or (cs[1] if len(cs) > 1 else "")
   122              if not title and "#" in row:
   123                  title = cs[1]
   124              verdict = row.get("verdict", "")
   125              sev = _sev_from((row.get("sev", "") or "").upper()) or _sev_from(verdict.upper()) or heading_sev
   126              m = re.match(r"^([BWN])-?(\d+)\b", raw_id)
   127              if m:
   128                  sev = _SEV[m.group(1)]
   129                  rid = f"{package}-{m.group(1)}{int(m.group(2))}"
   130              else:
   131                  seq += 1
   132                  rid = f"{package}-{(sev or 'X')[0]}{raw_id}" if raw_id.isdigit() else f"{package}-{raw_id}"
   133              rows.append({"id": rid, "package": package, "severity": sev or "WARN", "title": title[:240],
   134                           "status": _status(verdict), "verdict": verdict[:60], "fix": (row.get("fix") or "")[:300]})
   135              continue
   136          m = re.match(r"^([BWN])(\d+)\s+(.+?)\s+((?:CONFIRMED|PARTLY|PARTIAL|FALSE|REAL|FIXED)\b.*?)\.?\s*$", ln)
   137          if m:
   138              last_para = {"id": f"{package}-{m.group(1)}{int(m.group(2))}", "package": package, "severity": _SEV[m.group(1)],
   139                           "title": m.group(3)[:240], "status": _status(m.group(4)), "verdict": m.group(4)[:60], "fix": ""}
   140              rows.append(last_para)
   141      # A table with no header row whose rows start with a finding id (`| B1 | text | VERDICT |`) is read as
   142      # id | finding | verdict | fix. A verdict that reads as fixed but records no fix stays open: the fix is the proof.
   143      for r in rows:
   144          if r["status"] == "fixed" and not str(r.get("fix") or "").strip():
   145              r["status"] = "open"
   146      return rows
   147  
   148  
   149  def final_answer(text: str) -> str:
   150      """The model's last answer in a codex transcript: the text after the last `codex` line up to `tokens used`, or, when
   151      that is empty, the text codex prints after the `tokens used` count. Prompt text and tool output are never in it."""
   152      i = text.rfind("\ncodex\n")
   153      if i < 0:
   154          return ""
   155      body = text[i + len("\ncodex\n"):]
   156      j = body.find("\ntokens used")
   157      if j < 0:
   158          return body if not body.startswith("tokens used") else re.sub(r"^tokens used\n[\d,]*\n?", "", body)
   159      before = body[:j] if not body.startswith("tokens used") else ""
   160      if before.strip():
   161          return before
   162      after = body[j + 1:] if not body.startswith("tokens used") else body
   163      return re.sub(r"^tokens used\n[\d,]*\n?", "", after)
   164  
   165  
   166  _NONE = re.compile(r"(?im)^\W*no (blocking )?(findings|issues|problems)( found)?\b")
   167  _BULLET = re.compile(r"(?m)^\s*[-*]\s*\**(BLOCK|WARN|NIT)\b\**\s*(.+)$")
   168  
   169  
   170  def sol_counts(root: Path, package: str) -> dict[str, int]:
   171      """How many BLOCK, WARN and NIT bullets the package's Sol final answer holds (the reviewer's own list)."""
   172      p = Path(root) / REVIEWS / f"{package}-sol.md"
   173      n = {"BLOCK": 0, "WARN": 0, "NIT": 0}
   174      if p.is_file():
   175          for m in _BULLET.finditer(final_answer(p.read_text(encoding="utf-8", errors="replace"))):
   176              n[m.group(1)] += 1
   177      return n
   178  
   179  
   180  def manifest_for(root: Path, rels: list[str]) -> tuple[dict[str, str], str]:
   181      """The file-hash manifest of `rels` now and its token. The token goes into the reviewer's prompt before the review;
   182      a record is valid only when the reviewer's own answer prints it."""
   183      files = {rel: sha256_file(Path(root) / rel) for rel in sorted(set(rels))}
   184      return files, "manifest@" + sha256_json(files)[:16]
   185  
   186  
   187  def confirmation(root: Path, package: str) -> dict:
   188      """State of the review-confirm record of one package: {present, ok, reason, files}. A missing record is not ok and is
   189      not an error (nothing is bound yet); a present record that fails any test is an error the compile turns into an open BLOCK."""
   190      from . import codegate
   191      root = Path(root)
   192      p = root / CONFIRM / f"{package}-confirm.json"
   193      out = {"present": p.is_file(), "ok": False, "reason": "no confirmation record", "files": 0}
   194      if not p.is_file():
   195          return out
   196      try:
   197          rec = json.loads(p.read_text(encoding="utf-8"))
   198      except (OSError, ValueError):
   199          out["reason"] = "the confirmation record is not valid JSON"
   200          return out
   201      files = rec.get("files") if isinstance(rec, dict) else None
   202      if not isinstance(rec, dict) or rec.get("schema") != "review-confirm-v1" or rec.get("package") != package \
   203              or rec.get("verdict") != "clean" or not isinstance(files, dict) or not files:
   204          out["reason"] = "the record is not a review-confirm-v1 record for this package with a clean verdict and a file manifest"
   205          return out
   206      out["files"] = len(files)
   207      base = root.resolve()
   208      for rel, want in sorted(files.items()):
   209          if not isinstance(rel, str) or not isinstance(want, str) or Path(rel).is_absolute() or ".." in Path(rel).parts:
   210              out["reason"] = f"unsafe path or hash in the manifest: {str(rel)[:60]}"
   211              return out
   212          f = root / rel
   213          try:
   214              f.resolve().relative_to(base)
   215          except ValueError:
   216              out["reason"] = f"{rel} resolves outside the repo"
   217              return out
   218          if not f.is_file():
   219              out["reason"] = f"{rel} no longer exists"
   220              return out
   221          if sha256_file(f) != want:
   222              out["reason"] = f"{rel} changed after the reviewed bytes were recorded"
   223              return out
   224      if rec.get("manifest_sha256") != sha256_json(files):
   225          out["reason"] = "manifest_sha256 does not match the file list"
   226          return out
   227      ok, why = codegate._check_transcript(root, rec, "manifest@" + sha256_json(files)[:16])
   228      out["ok"], out["reason"] = ok, why
   229      return out
   230  
   231  
   232  def review_row(root: Path, package: str) -> dict:
   233      d = Path(root) / REVIEWS
   234      sol = d / f"{package}-sol.md"
   235      exitf = d / f"{package}-sol.exit"
   236      rel = f"{REVIEWS}/{package}-sol.md"
   237      if package in RERUNS and (Path(root) / RERUNS[package]).is_file():
   238          sol = Path(root) / RERUNS[package]
   239          exitf = sol.with_suffix(".exit")
   240          rel = RERUNS[package]
   241      row = {"kind": "review", "id": f"{package}-sol", "package": package, "transcript": rel,
   242             "transcript_sha256": sha256_file(sol) if sol.is_file() else None, "exit": None, "complete": False}
   243      if exitf.is_file():
   244          txt = exitf.read_text(encoding="utf-8").strip()
   245          m = re.search(r"-?\d+", txt)
   246          row["exit"] = int(m.group()) if m else None
   247      if sol.is_file():
   248          full = sol.read_text(encoding="utf-8", errors="replace")
   249          head = full[:4000]
   250          row["model_ok"] = "model: gpt-6.1-sol" in head
   251          row["read_only"] = "sandbox: read-only" in head
   252          fa = final_answer(full)
   253          # an answer is a BLOCK/WARN/NIT bullet list or an explicit "no findings" line, not just text after the usage footer
   254          row["final_answer"] = bool(_BULLET.search(fa) or _NONE.search(fa))
   255          row["complete"] = bool(row["model_ok"] and row["read_only"] and row["exit"] == 0 and row["final_answer"])
   256      if package in PACKAGES:
   257          c = confirmation(root, package)
   258          row["source_bound"], row["source_reason"] = c["ok"], c["reason"]
   259      return row
   260  
   261  
   262  def parse_rerun(root: Path, package: str) -> list[dict]:
   263      """The bullets of the final answer of a rerun transcript: `- BLOCK [file:line](link): text`. All start open."""
   264      p = Path(root) / RERUNS[package]
   265      if not p.is_file():
   266          return []
   267      body = final_answer(p.read_text(encoding="utf-8", errors="replace"))
   268      rows, n = [], {"BLOCK": 0, "WARN": 0, "NIT": 0}
   269      for m in _BULLET.finditer(body):
   270          sev = m.group(1)
   271          n[sev] += 1
   272          txt = re.sub(r"\]\([^)]*\)", "]", m.group(2)).replace("[", "", 1)
   273          rows.append({"id": f"{package}R-{sev[0]}{n[sev]}", "package": package, "severity": sev, "title": txt[:240],
   274                       "status": "open", "verdict": "rerun finding, no fix recorded", "fix": "", "source": RERUNS[package]})
   275      return rows
   276  
   277  
   278  def _unaccounted(pk: str, sev: str, k: int, why: str) -> dict:
   279      return {"id": f"{pk}-{sev[0]}-unaccounted-{k}", "package": pk, "severity": sev, "title": why, "status": "open",
   280              "verdict": "no disposition recorded", "fix": "", "source": f"{REVIEWS}/{pk}-sol.md"}
   281  
   282  
   283  def compile_findings(root: Path) -> list[dict]:
   284      """Reviewer findings first: every BLOCK, WARN and NIT bullet in a package's Sol final answer must have a row in
   285      Pnn-fixes.md (B1..Bn, W1..Wn in Sol's order); one with no row is an open finding. A rerun's bullets start open and
   286      close only through a `PnnR-fixes.md` written the same way."""
   287      root = Path(root)
   288      out: list[dict] = []
   289      for pk in PACKAGES:
   290          out.append(review_row(root, pk))
   291          if pk in RERUNS:
   292              rr = parse_rerun(root, pk)
   293              out.extend(rr)
   294              rfx = root / REVIEWS / f"{pk}R-fixes.md"
   295              if rfx.is_file():
   296                  rids = {r["id"] for r in rr}
   297                  for r in parse_fixes(rfx.read_text(encoding="utf-8"), f"{pk}R"):
   298                      if r["id"] in rids:
   299                          r["source"] = f"{REVIEWS}/{pk}R-fixes.md"
   300                          out.append(r)
   301          fx = root / REVIEWS / f"{pk}-fixes.md"
   302          got: list[dict] = []
   303          if fx.is_file():
   304              got = parse_fixes(fx.read_text(encoding="utf-8"), pk)
   305          ids = [r["id"] for r in got]
   306          dup = sorted({i for i in ids if ids.count(i) > 1})
   307          for i in dup:                                # two rows with one id collapse to one in `current()`: reject them
   308              out.append({"id": f"{pk}-duplicate-{i.split('-', 1)[-1]}", "package": pk, "severity": "BLOCK", "status": "open",
   309                          "title": f"{pk}-fixes.md has {ids.count(i)} rows with the id {i}", "verdict": "duplicate disposition id",
   310                          "fix": "", "source": f"{REVIEWS}/{pk}-fixes.md"})
   311          if pk not in RERUNS:                         # the builders number rows per severity or across all rows: count DISTINCT ids
   312              for sev, n in sol_counts(root, pk).items():
   313                  have = len({r["id"] for r in got if r["severity"] == sev})
   314                  for k in range(have + 1, n + 1):
   315                      out.append(_unaccounted(pk, sev, k, f"Sol listed {n} {sev}; {pk}-fixes.md has rows for {have} distinct ids"))
   316          for r in got:
   317              r["source"] = f"{REVIEWS}/{pk}-fixes.md"
   318              if r["id"] in TRACKED and r["severity"] == "BLOCK" and r["status"] in ("partial", "open"):
   319                  r["status"] = "tracked"
   320                  r["tracked_by"] = TRACKED[r["id"]]
   321              out.append(r)
   322      old = read(root)
   323      # a bad confirmation record is an open BLOCK; a missing one binds nothing and adds no row (the SOURCE_BINDING findings stay open)
   324      reviews = {r["package"]: r for r in out if r.get("kind") == "review"}
   325      for pk in PACKAGES:
   326          c = confirmation(root, pk)
   327          if c["present"] and not c["ok"]:
   328              out.append({"id": f"{pk}-confirm-invalid", "package": pk, "severity": "BLOCK", "status": "open", "fix": "",
   329                          "title": f"the review confirmation record of {pk} fails: {c['reason']}", "verdict": "invalid confirmation",
   330                          "source": f"{CONFIRM}/{pk}-confirm.json"})
   331      bound_all = all(reviews[pk].get("source_bound") for pk in PACKAGES if pk in reviews) and len(reviews) == len(PACKAGES)
   332      by_old = {}
   333      for r in old:
   334          by_old[r.get("id")] = r                       # the latest ledger row of an id is its base
   335      for pk, rel in ROUND_FIXES.items():
   336          fx = root / rel
   337          if not fx.is_file():
   338              continue
   339          for r in parse_fixes(fx.read_text(encoding="utf-8"), pk):
   340              base = by_old.get(r["id"])
   341              if base is None:
   342                  continue                              # a round-fix row only updates a finding the ledger already holds
   343              row = dict(base)
   344              row.update({"status": r["status"], "verdict": r["verdict"], "fix": r["fix"], "source": rel})
   345              if row["id"] in SOURCE_BINDING and row["status"] in ("fixed", "false", "no_change_needed") and not bound_all:
   346                  row["status"] = "open"
   347                  row["verdict"] = "needs a valid confirmation record for every package"
   348              out.append(row)
   349      seen = {r["id"] for r in out if r.get("kind") != "review"}
   350      for tid in sorted(TRACKED):
   351          if tid not in seen:
   352              out.append({"id": tid, "package": tid.split("-")[0], "severity": "BLOCK", "status": "open", "fix": "",
   353                          "title": "TRACKED names a finding that is not in the fixes file", "verdict": "stale TRACKED entry",
   354                          "source": "03-pipelines/verify/findings.py"})
   355      prefixes = tuple(f"{pk}-" for pk in PACKAGES) + tuple(f"{pk}R-" for pk in RERUNS)
   356      keep = [r for r in old if r.get("package") not in PACKAGES and r.get("kind") != "review"
   357              and not str(r.get("id", "")).startswith(prefixes) and r.get("id") not in seen]
   358      return out + keep
   359  
   360  
   361  def read(root: Path) -> list[dict]:
   362      p = Path(root) / FINDINGS
   363      rows = []
   364      try:
   365          text = p.read_text(encoding="utf-8")
   366      except OSError:
   367          return rows
   368      for n, ln in enumerate(text.splitlines(), 1):
   369          if not ln.strip():
   370              continue
   371          try:
   372              r = json.loads(ln)
   373          except ValueError:
   374              r = None
   375          if not isinstance(r, dict):                   # a damaged line fails closed: it reads as an open BLOCK
   376              r = {"id": f"{FINDINGS}:{n}", "severity": "BLOCK", "status": "open", "title": "line is not a JSON object"}
   377          rows.append(r)
   378      return rows
   379  
   380  
   381  def write(root: Path, rows: list[dict]) -> Path:
   382      p = Path(root) / FINDINGS
   383      atomic_write_bytes(p, b"".join(canonical_json(r) + b"\n" for r in rows))
   384      return p
   385  
   386  
   387  def current(rows: list[dict]) -> dict[str, dict]:
   388      """id -> latest row (a later row for the same id supersedes an earlier one)."""
   389      cur: dict[str, dict] = {}
   390      for r in rows:
   391          if r.get("kind") != "review" and r.get("id"):
   392              cur[r["id"]] = r
   393      return cur
   394  
   395  
   396  def summary(rows: list[dict]) -> dict:
   397      cur = list(current(rows).values())
   398      by = {}
   399      for sev in ("BLOCK", "WARN", "NIT"):
   400          by[sev] = {s: sum(1 for r in cur if r.get("severity") == sev and r.get("status") == s)
   401                     for s in ("fixed", "false", "tracked", "partial", "open", "closed-after-escalation")}
   402      reviews = [r for r in rows if r.get("kind") == "review"]
   403      return {"findings": len(cur), "by_severity": by,
   404              "open_block": [r["id"] for r in cur if r.get("severity") == "BLOCK"
   405                             and r.get("status") not in ("fixed", "false", "tracked", "closed-after-escalation")],
   406              "tracked_block": [r["id"] for r in cur if r.get("severity") == "BLOCK" and r.get("status") == "tracked"],
   407              "reviews": len(reviews), "reviews_incomplete": [r["package"] for r in reviews if not r.get("complete")],
   408              "reviews_unbound": [r["package"] for r in reviews if not r.get("source_bound")]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep '"'^def human|all_of|HUMAN|waiting'"' 03-pipelines/verify/checklib.py 03-pipelines/verify/ctx.py;" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/findings.py 315 440' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/verify/checklib.py:183:def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
03-pipelines/verify/checklib.py:184:    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
03-pipelines/verify/checklib.py:185:    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing).
03-pipelines/verify/checklib.py:194:    r = ctx.all_of(parts)
03-pipelines/verify/checklib.py:203:        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
03-pipelines/verify/ctx.py:9:  - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.
03-pipelines/verify/ctx.py:161:        self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
03-pipelines/verify/ctx.py:218:        `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
03-pipelines/verify/ctx.py:326:    def waiting(self, observed: str, who: str, **kw) -> dict:
03-pipelines/verify/ctx.py:328:        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
03-pipelines/verify/ctx.py:329:                            waiting_for=who, **kw)
03-pipelines/verify/ctx.py:331:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:

 succeeded in 0ms:
   315                      out.append(_unaccounted(pk, sev, k, f"Sol listed {n} {sev}; {pk}-fixes.md has rows for {have} distinct ids"))
   316          for r in got:
   317              r["source"] = f"{REVIEWS}/{pk}-fixes.md"
   318              if r["id"] in TRACKED and r["severity"] == "BLOCK" and r["status"] in ("partial", "open"):
   319                  r["status"] = "tracked"
   320                  r["tracked_by"] = TRACKED[r["id"]]
   321              out.append(r)
   322      old = read(root)
   323      # a bad confirmation record is an open BLOCK; a missing one binds nothing and adds no row (the SOURCE_BINDING findings stay open)
   324      reviews = {r["package"]: r for r in out if r.get("kind") == "review"}
   325      for pk in PACKAGES:
   326          c = confirmation(root, pk)
   327          if c["present"] and not c["ok"]:
   328              out.append({"id": f"{pk}-confirm-invalid", "package": pk, "severity": "BLOCK", "status": "open", "fix": "",
   329                          "title": f"the review confirmation record of {pk} fails: {c['reason']}", "verdict": "invalid confirmation",
   330                          "source": f"{CONFIRM}/{pk}-confirm.json"})
   331      bound_all = all(reviews[pk].get("source_bound") for pk in PACKAGES if pk in reviews) and len(reviews) == len(PACKAGES)
   332      by_old = {}
   333      for r in old:
   334          by_old[r.get("id")] = r                       # the latest ledger row of an id is its base
   335      for pk, rel in ROUND_FIXES.items():
   336          fx = root / rel
   337          if not fx.is_file():
   338              continue
   339          for r in parse_fixes(fx.read_text(encoding="utf-8"), pk):
   340              base = by_old.get(r["id"])
   341              if base is None:
   342                  continue                              # a round-fix row only updates a finding the ledger already holds
   343              row = dict(base)
   344              row.update({"status": r["status"], "verdict": r["verdict"], "fix": r["fix"], "source": rel})
   345              if row["id"] in SOURCE_BINDING and row["status"] in ("fixed", "false", "no_change_needed") and not bound_all:
   346                  row["status"] = "open"
   347                  row["verdict"] = "needs a valid confirmation record for every package"
   348              out.append(row)
   349      seen = {r["id"] for r in out if r.get("kind") != "review"}
   350      for tid in sorted(TRACKED):
   351          if tid not in seen:
   352              out.append({"id": tid, "package": tid.split("-")[0], "severity": "BLOCK", "status": "open", "fix": "",
   353                          "title": "TRACKED names a finding that is not in the fixes file", "verdict": "stale TRACKED entry",
   354                          "source": "03-pipelines/verify/findings.py"})
   355      prefixes = tuple(f"{pk}-" for pk in PACKAGES) + tuple(f"{pk}R-" for pk in RERUNS)
   356      keep = [r for r in old if r.get("package") not in PACKAGES and r.get("kind") != "review"
   357              and not str(r.get("id", "")).startswith(prefixes) and r.get("id") not in seen]
   358      return out + keep
   359  
   360  
   361  def read(root: Path) -> list[dict]:
   362      p = Path(root) / FINDINGS
   363      rows = []
   364      try:
   365          text = p.read_text(encoding="utf-8")
   366      except OSError:
   367          return rows
   368      for n, ln in enumerate(text.splitlines(), 1):
   369          if not ln.strip():
   370              continue
   371          try:
   372              r = json.loads(ln)
   373          except ValueError:
   374              r = None
   375          if not isinstance(r, dict):                   # a damaged line fails closed: it reads as an open BLOCK
   376              r = {"id": f"{FINDINGS}:{n}", "severity": "BLOCK", "status": "open", "title": "line is not a JSON object"}
   377          rows.append(r)
   378      return rows
   379  
   380  
   381  def write(root: Path, rows: list[dict]) -> Path:
   382      p = Path(root) / FINDINGS
   383      atomic_write_bytes(p, b"".join(canonical_json(r) + b"\n" for r in rows))
   384      return p
   385  
   386  
   387  def current(rows: list[dict]) -> dict[str, dict]:
   388      """id -> latest row (a later row for the same id supersedes an earlier one)."""
   389      cur: dict[str, dict] = {}
   390      for r in rows:
   391          if r.get("kind") != "review" and r.get("id"):
   392              cur[r["id"]] = r
   393      return cur
   394  
   395  
   396  def summary(rows: list[dict]) -> dict:
   397      cur = list(current(rows).values())
   398      by = {}
   399      for sev in ("BLOCK", "WARN", "NIT"):
   400          by[sev] = {s: sum(1 for r in cur if r.get("severity") == sev and r.get("status") == s)
   401                     for s in ("fixed", "false", "tracked", "partial", "open", "closed-after-escalation")}
   402      reviews = [r for r in rows if r.get("kind") == "review"]
   403      return {"findings": len(cur), "by_severity": by,
   404              "open_block": [r["id"] for r in cur if r.get("severity") == "BLOCK"
   405                             and r.get("status") not in ("fixed", "false", "tracked", "closed-after-escalation")],
   406              "tracked_block": [r["id"] for r in cur if r.get("severity") == "BLOCK" and r.get("status") == "tracked"],
   407              "reviews": len(reviews), "reviews_incomplete": [r["package"] for r in reviews if not r.get("complete")],
   408              "reviews_unbound": [r["package"] for r in reviews if not r.get("source_bound")]}

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/codegate.py 1 240' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.
     2  
     3  A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
     4  and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
     5  runner accepts a record only when
     6    * the file's current bytes hash to the recorded SHA-256,
     7    * the transcript exists and hashes to the recorded transcript SHA-256,
     8    * the transcript lies inside the repo, its `.exit` file next to it reads 0, and its header says `model: gpt-6.1-sol` and
     9      read-only sandbox, and
    10    * either the record is `clean`: Sol's final message holds the token of the current bytes (Sol read exactly these
    11      bytes), lists no BLOCK or WARN, and the transcript ends with `VERDICT: CLEAN`; or the record is
    12      `fixed-after-escalation`: Sol's output names this file, every finding the record lists names this file and is closed
    13      in 08-audit/findings.jsonl, and no BLOCK finding that names this file is still open.
    14  A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.
    15  
    16  Two checks keep a builder from writing the evidence it is judged by:
    17    * the transcript's `session id:` must name a real session in the Codex session store (`~/.codex/sessions`, outside every
    18      audited file; `ZS_CODEX_SESSIONS` overrides it only in the engine test run): the stored session's model is Sol, its sandbox read-only, it
    19      completed, and its final message is the final message in the transcript;
    20    * a `fixed-after-escalation` record needs, besides the escalation transcript that closed the findings, a
    21      `confirm_transcript` of a Sol session whose final message names the token of the FINAL bytes and ends
    22      `VERDICT: CLEAN`. A later edit changes the token; the old transcript cannot cover it.
    23  """
    24  from __future__ import annotations
    25  
    26  import json
    27  import os
    28  import re
    29  from dataclasses import dataclass
    30  from pathlib import Path
    31  
    32  from _lib.hashing import sha256_file
    33  
    34  REVIEWS = "08-audit/checks/reviews"
    35  CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
    36  SOL_MODEL = "gpt-6.1-sol"
    37  CLOSED = ("fixed", "false", "no_change_needed")
    38  _FINDING_LINE = re.compile(r"^\s*-\s*\**(BLOCK|WARN)\b", re.M)
    39  
    40  
    41  def token(rel: str, sha: str) -> str:
    42      return f"{rel}@{sha[:16]}"
    43  
    44  
    45  def core_members(root: Path) -> list[str]:
    46      d = Path(root) / "03-pipelines" / "verify"
    47      names = sorted(p.name for p in d.glob("*.py"))
    48      return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]
    49  
    50  
    51  def core_sha(root: Path) -> tuple[str, dict[str, str]]:
    52      from _lib.hashing import sha256_json
    53      files = {}
    54      for rel in core_members(root):
    55          p = Path(root) / rel
    56          files[rel] = sha256_file(p) if p.is_file() else "missing"
    57      return sha256_json(files), files
    58  
    59  
    60  @dataclass(frozen=True)
    61  class Verdict:
    62      ok: bool
    63      reason: str
    64      record: dict | None = None
    65  
    66  
    67  def _load(path: Path) -> dict | None:
    68      try:
    69          d = json.loads(path.read_text(encoding="utf-8"))
    70          return d if isinstance(d, dict) else None
    71      except (OSError, ValueError):
    72          return None
    73  
    74  
    75  def _names(rels: list[str]) -> list[str]:
    76      """The ways a finding can name a file: the repo-relative path, or its last two parts (`verify/ctx.py`)."""
    77      out = []
    78      for r in rels:
    79          out.append(r)
    80          parts = r.split("/")
    81          if len(parts) > 2:
    82              out.append("/".join(parts[-2:]))
    83      return out
    84  
    85  
    86  def _mentions(row: dict, rels: list[str]) -> bool:
    87      if row.get("file") in rels:
    88          return True
    89      text = f"{row.get('file') or ''} {row.get('title') or ''}"
    90      return any(re.search(r"(?<![\w./-])" + re.escape(n) + r"(?![\w-])", text) for n in _names(rels))
    91  
    92  
    93  def _closed(root: Path, ids: list[str], rels: list[str] | None = None) -> tuple[bool, str]:
    94      """Every listed finding is closed (and, with `rels`, names one of those files), and no BLOCK finding that names one
    95      of those files is still open (a fix round cannot leave a BLOCK against the file behind and list only the rest)."""
    96      rows = {}
    97      p = Path(root) / "08-audit" / "findings.jsonl"
    98      try:
    99          for ln in p.read_text(encoding="utf-8").splitlines():
   100              if ln.strip():
   101                  r = json.loads(ln)
   102                  if isinstance(r, dict):
   103                      rows[r.get("id")] = r      # later rows supersede earlier ones
   104      except (OSError, ValueError):
   105          return False, "findings.jsonl cannot be read"
   106      for i in ids:
   107          r = rows.get(i)
   108          if r is None:
   109              return False, f"finding {i} is not in findings.jsonl"
   110          if r.get("status") not in CLOSED:
   111              return False, f"finding {i} is {r.get('status')}"
   112          if rels is not None and not _mentions(r, rels):
   113              return False, f"finding {i} does not name {rels[0] if len(rels) == 1 else 'a verifier core file'}"
   114      if rels is not None:
   115          still = [i for i, r in rows.items() if r.get("kind") != "review" and r.get("severity") == "BLOCK"
   116                   and r.get("status") not in CLOSED + ("tracked",) and _mentions(r, rels)]
   117          if still:
   118              return False, f"BLOCK findings against this file are still open: {still[:4]}"
   119      return True, "all listed findings closed"
   120  
   121  
   122  def _transcript_path(root: Path, rec: dict, field: str = "transcript") -> Path | None:
   123      rel = str(rec.get(field) or "")
   124      if not rel or Path(rel).is_absolute():
   125          return None
   126      tp = (Path(root) / rel).resolve()
   127      try:
   128          tp.relative_to(Path(root).resolve())
   129      except ValueError:
   130          return None
   131      return tp
   132  
   133  
   134  def _final(txt: str) -> str:
   135      """Sol's last message: everything after the last `codex` marker."""
   136      i = txt.rfind("\ncodex\n")
   137      return txt[i:] if i >= 0 else ""
   138  
   139  
   140  
   141  def _under_tests() -> bool:
   142      """True only when this process is the engine's own test run (`engine test`, `python -m unittest`). A verify run, a check
   143      or a script the builder starts never is, so the environment cannot swap in a store of fabricated sessions there."""
   144      import sys
   145      a = [os.path.basename(x) for x in sys.argv[:3]]
   146      return "unittest" in sys.modules and (a[:1] == ["unittest"] or a[:1] == ["__main__.py"] or "test" in a[1:2])
   147  
   148  
   149  def _sessions_dir() -> Path:
   150      """The Codex session store: `~/.codex/sessions`. `ZS_CODEX_SESSIONS` replaces it only inside the engine's own test run."""
   151      override = os.environ.get("ZS_CODEX_SESSIONS") if _under_tests() else None
   152      return Path(override or (Path.home() / ".codex" / "sessions"))
   153  
   154  
   155  def _inside(path: Path, root: Path | None) -> bool:
   156      """True when `path` (symlinks resolved) is the audited tree or sits under it. A session store a builder can write is not
   157      evidence, so a store, or one rollout file, that lives in the repo being audited is never accepted."""
   158      if root is None:
   159          return False
   160      try:
   161          Path(path).resolve().relative_to(Path(root).resolve())
   162      except ValueError:
   163          return False
   164      return True
   165  
   166  
   167  def _norm(s: str) -> str:
   168      return re.sub(r"\s+", " ", s or "").strip()
   169  
   170  
   171  def _authenticate_session(txt: str, root: Path | None = None, model_expected: str = SOL_MODEL) -> tuple[bool, str]:
   172      """The transcript is the record of a real Sol session: its session id exists in the Codex session store, the stored session
   173      ran gpt-6.1-sol in a read-only sandbox and completed, and the stored final message is the transcript's final message."""
   174      m = re.search(r"^session id:\s*([0-9a-f-]{36})\s*$", txt[:4000], re.M)
   175      if not m:
   176          return False, "the transcript header has no session id"
   177      sid = m.group(1)
   178      base = _sessions_dir()
   179      if _inside(base, root):
   180          return False, f"the Codex session store ({base}) is inside the audited repo: a store the builder can write proves nothing"
   181      hits = sorted(base.glob(f"*/*/*/rollout-*-{sid}.jsonl")) if base.is_dir() else []
   182      if len(hits) != 1:
   183          return False, f"session {sid[:8]} is not in the Codex session store ({base}): the review cannot be authenticated"
   184      if _inside(hits[0], root):
   185          return False, f"session {sid[:8]} resolves to a file inside the audited repo (a link out of the store): refused"
   186      model = sandbox = last = None
   187      done = False
   188      meta_id = None
   189      try:
   190          with hits[0].open(encoding="utf-8") as fh:
   191              for ln in fh:
   192                  try:
   193                      r = json.loads(ln)
   194                  except ValueError:
   195                      continue
   196                  pl = r.get("payload") or {}
   197                  if r.get("type") == "session_meta":
   198                      meta_id = pl.get("id")
   199                  elif r.get("type") == "turn_context":
   200                      model = pl.get("model")
   201                      sandbox = (pl.get("sandbox_policy") or {}).get("type")
   202                  elif r.get("type") == "event_msg" and pl.get("type") == "task_complete":
   203                      done = True
   204                      last = pl.get("last_agent_message")
   205      except OSError as exc:
   206          return False, f"the stored session cannot be read: {exc}"
   207      if meta_id != sid:
   208          return False, "the stored session id does not match the transcript"
   209      if model != model_expected or sandbox != "read-only":
   210          return False, f"the stored session ran {model!r} in {sandbox!r}, not {model_expected} read-only"
   211      if not done or not isinstance(last, str) or not last.strip():
   212          return False, "the stored session never completed with a final message"
   213      fin = _final(txt)[len("\ncodex\n"):]
   214      body, sep, tail = fin.partition("\ntokens used\n")
   215      body = re.sub(r"(?:\nhook: [^\n]*)+\s*$", "", body)                           # hook status lines `codex exec` prints after the message
   216      tail_msg = _norm(re.sub(r"^\s*[\d,]+\s*", "", tail)) if sep else ""      # `codex exec` repeats the message after the token count
   217      if _norm(body) != _norm(last) or tail_msg not in ("", _norm(last)):
   218          return False, "the transcript's final message is not exactly the final message of the stored session"
   219      return True, "session authenticated"
   220  
   221  def _check_transcript(root: Path, rec: dict, need_token: str | None, field: str = "transcript") -> tuple[bool, str]:
   222      tp = _transcript_path(root, rec, field)
   223      if tp is None or not tp.is_file():
   224          return False, "no Sol transcript on file inside the repo"
   225      if sha256_file(tp) != rec.get(f"{field}_sha256"):
   226          return False, "the Sol transcript changed after the record was made"
   227      ex = tp.with_suffix(".exit")
   228      try:
   229          code = ex.read_text(encoding="utf-8").strip()
   230      except OSError:
   231          code = None
   232      if code != "0":
   233          return False, f"the Sol review did not finish with exit 0 (exit file: {code if code is not None else 'missing'})"
   234      txt = tp.read_text(encoding="utf-8", errors="replace")
   235      head = txt[:4000]
   236      if f"model: {SOL_MODEL}" not in head:
   237          return False, f"the transcript header is not a {SOL_MODEL} session"
   238      if "sandbox: read-only" not in head:
   239          return False, "the transcript is not from a read-only review session"
   240      ok, why = _authenticate_session(txt, root)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 03-pipelines/verify; ls 08-audit/checks/reviews; ls 03-pipelines; ls ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
PIPELINE.md
__init__.py
__pycache__
astra.py
capmeasure.py
checklib.py
cli.py
codegate.py
ctx.py
daylib.py
decisions.py
findings.py
index.py
runner.py
tests
vrubric.py
A1.json
A2.json
A3.json
A4.json
B1.json
B2.json
B3.json
B4.json
B5.json
C1.json
C2.json
C3.json
C4.json
D1.json
D2.json
D3.json
D4.json
D5.json
D6.json
D7.json
D8.json
E1.json
E2.json
E3.json
E4.json
F1.json
F2.json
G1.json
G2.json
H1.json
H2.json
HG1.json
HG2.json
HG3.json
HG4.json
HG5.json
HG6.json
HG7.json
HG8.json
HG9.json
I1.json
I2.json
I3.json
I4.json
J1.json
K1.json
_core.json
transcripts
_lib
aeo
audit
calendar
cut
digest
doctor
email
gate
handoff
intel
judge
learn
links
measure
ops
plan
product
qc
script
send
stills
verify
AGENTS.md
BRIEF.md
CLAUDE.md
README.md
canvas
docs
market
marketing-engine
meeting
plane
plans
research
sell
tools

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/codegate.py 240 400' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/checklib.py 175 211' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   175          except ValueError:
   176              return {}
   177  
   178  
   179  def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   180      return (name, bool(ok), detail[:240])
   181  
   182  
   183  def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
   184      """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   185      record is missing the row is `waiting on a person` (earns 0, says exactly what is missing).
   186  
   187      Only a record that `decisions.status` re-verified on Slack (state `recorded` in `ctx.shared.dec`, see
   188      decisions.verify_row) clears the wait. A call that names no record id cannot pass: a bare ledger row such as
   189      {"decision": "approve", "carrier": "slack_thread"} is not a signed record.
   190  
   191      A record whose carrier is another pipeline (the gate ledger for B3 and D6, the product tick for E2, the watchlist
   192      approval for C1) is passed as `external=True` only when the check itself just re-verified that carrier from the
   193      live thread and bytes; a check that has no pending item and did not verify its carrier cannot pass by saying so."""
   194      r = ctx.all_of(parts)
   195      if not r["passed"]:
   196          return r
   197      dec = getattr(ctx.shared, "dec", {}) or {}
   198      pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   199      if not record_ids and not external and not pending:
   200          pending = ["no re-verified signed record is named for this row (a ledger row alone does not count; the check must "
   201                     "name a decisions record id)"]
   202      if pending:
   203          return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   204      return r
   205  
   206  
   207  def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   208      """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   209      [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   210      import subprocess
   211      from _lib import envsafe

 succeeded in 0ms:
   240      ok, why = _authenticate_session(txt, root)
   241      if not ok:
   242          return False, why
   243      if need_token is not None:
   244          fin = _final(txt)
   245          if not fin or need_token not in fin:
   246              return False, "Sol's final message does not name these exact bytes"
   247          if _FINDING_LINE.search(fin):
   248              return False, "Sol's final message lists BLOCK or WARN findings: the record cannot be clean"
   249          last = [ln.strip() for ln in txt.splitlines() if ln.strip()][-1:] or [""]
   250          if last[0] != "VERDICT: CLEAN":
   251              return False, f"the transcript does not end with `VERDICT: CLEAN` (last line {last[0][:40]!r})"
   252      return True, "transcript ok"
   253  
   254  
   255  def _names_file(root: Path, rec: dict, rels: list[str]) -> bool:
   256      """Sol's own output (below the prompt echo) names at least one of these files: the review covered it."""
   257      tp = _transcript_path(root, rec)
   258      txt = tp.read_text(encoding="utf-8", errors="replace") if tp and tp.is_file() else ""
   259      i = txt.find("\ncodex\n")
   260      out = txt[i:] if i >= 0 else ""
   261      return any(re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", out) for n in _names(rels))
   262  
   263  
   264  def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
   265      """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   266      root = Path(root)
   267      f = root / rel_file
   268      if not f.is_file():
   269          return Verdict(False, f"{rel_file} does not exist")
   270      rec = _load(root / REVIEWS / f"{rid}.json")
   271      if rec is None:
   272          return Verdict(False, f"no Sol review record for {rid}")
   273      sha = sha256_file(f)
   274      if rec.get("sha256") != sha:
   275          return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   276      if rec.get("path") != rel_file:
   277          return Verdict(False, "the record names a different file", rec)
   278      verdict = rec.get("verdict")
   279      if verdict == "clean":
   280          ok, why = _check_transcript(root, rec, token(rel_file, sha))
   281      elif verdict == "fixed-after-escalation":
   282          ok, why = _check_transcript(root, rec, None)
   283          if ok:
   284              ok, why = _check_transcript(root, rec, token(rel_file, sha), "confirm_transcript")
   285              why = f"confirmation review of the final bytes: {why}" if not ok else why
   286          if ok and not _names_file(root, rec, [rel_file]):
   287              ok, why = False, f"the Sol transcript never names {rel_file}: it did not review this file"
   288          if ok:
   289              ids = rec.get("closed_findings") or []
   290              if not ids:
   291                  ok, why = False, "fixed-after-escalation record lists no findings"
   292              else:
   293                  ok, why = _closed(root, ids, [rel_file])
   294      else:
   295          ok, why = False, f"unknown verdict {verdict!r}"
   296      return Verdict(ok, why, rec)
   297  
   298  
   299  def check_core(root: Path) -> Verdict:
   300      root = Path(root)
   301      rec = _load(root / REVIEWS / "_core.json")
   302      if rec is None:
   303          return Verdict(False, "no Sol review record for the verifier core")
   304      now, files = core_sha(root)
   305      if rec.get("core_sha256") != now:
   306          changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
   307          return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
   308      verdict = rec.get("verdict")
   309      toks = [token(k, v) for k, v in files.items()]
   310  
   311      def names_all(field: str) -> tuple[bool, str]:
   312          ok, why = _check_transcript(root, rec, toks[0] if toks else "", field)
   313          if ok:
   314              tp = _transcript_path(root, rec, field)
   315              text = _final(tp.read_text(encoding="utf-8", errors="replace"))     # Sol's final message only
   316              missing = [t for t in toks if t not in text]
   317              if missing:
   318                  ok, why = False, f"Sol's final message does not name these exact bytes: {missing[:3]}"
   319          return ok, why
   320  
   321      if verdict == "clean":
   322          ok, why = names_all("transcript")
   323      elif verdict == "fixed-after-escalation":
   324          members = list(files)
   325          ok, why = _check_transcript(root, rec, None)
   326          if ok:
   327              ok, why = names_all("confirm_transcript")
   328              why = f"confirmation review of the final bytes: {why}" if not ok else why
   329          if ok and not _names_file(root, rec, members):
   330              ok, why = False, "the Sol transcript names no verifier core file"
   331          if ok:
   332              ids = rec.get("closed_findings") or []
   333              ok, why = (_closed(root, ids, members) if ids else (False, "fixed-after-escalation record lists no findings"))
   334      else:
   335          ok, why = False, f"unknown verdict {verdict!r}"
   336      return Verdict(ok, why, rec)
   337  
   338  
   339  def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
   340                   closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "",
   341                   confirm_transcript_rel: str | None = None) -> Path:
   342      from _lib.atomic import atomic_write_json
   343      root = Path(root)
   344      sha = sha256_file(root / rel_file)
   345      tp = root / transcript_rel
   346      rec = {"id": rid, "path": rel_file, "sha256": sha, "review_token": token(rel_file, sha), "reviewer": SOL_MODEL,
   347             "effort": "xhigh", "transcript": transcript_rel, "transcript_sha256": sha256_file(tp),
   348             "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   349      if confirm_transcript_rel:
   350          rec["confirm_transcript"] = confirm_transcript_rel
   351          rec["confirm_transcript_sha256"] = sha256_file(root / confirm_transcript_rel)
   352      return atomic_write_json(root / REVIEWS / f"{rid}.json", rec)
   353  
   354  
   355  def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
   356                        reviewed_at: str | None = None, note: str = "", confirm_transcript_rel: str | None = None) -> Path:
   357      from _lib.atomic import atomic_write_json
   358      root = Path(root)
   359      digest, files = core_sha(root)
   360      tp = root / transcript_rel
   361      rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
   362             "transcript": transcript_rel, "transcript_sha256": sha256_file(tp), "verdict": verdict,
   363             "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   364      if confirm_transcript_rel:
   365          rec["confirm_transcript"] = confirm_transcript_rel
   366          rec["confirm_transcript_sha256"] = sha256_file(root / confirm_transcript_rel)
   367      return atomic_write_json(root / REVIEWS / "_core.json", rec)

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/runner.py 60 218' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    60          for f in sorted(P["checks"].glob("*.json")):
    61              f.unlink()
    62              gone.append(f.relative_to(root).as_posix())
    63      for k in ("score", "scorecard", "review", "manifest"):
    64          if P[k].is_file():
    65              P[k].unlink()
    66              gone.append(P[k].relative_to(root).as_posix())
    67      return gone
    68  
    69  
    70  def load_check(path: Path) -> Callable:
    71      spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    72      mod = importlib.util.module_from_spec(spec)
    73      sys.modules[spec.name] = mod
    74      spec.loader.exec_module(mod)
    75      fn = getattr(mod, "run", None)
    76      if not callable(fn):
    77          raise RuntimeError(f"{path.name} has no run(ctx)")
    78      return fn
    79  
    80  
    81  def human_records_pending(shared, row: vrubric.Row) -> list[str]:
    82      """The decisions records this row needs (decisions.RECORDS naming the row) that `decisions.status` did not re-verify
    83      on Slack in this run. A HUMAN row whose carrier is another pipeline's ledger (decisions.EXTERNAL) is checked by its
    84      own check through that pipeline's verifier."""
    85      if "HUMAN" not in row.methods:
    86          return []
    87      dec = getattr(shared, "dec", None) or {}
    88      need = [r["id"] for r in decisions.RECORDS if row.id in r.get("rubric", [])]
    89      return [i for i in need if (dec.get(i) or {}).get("state") != "recorded"]
    90  
    91  
    92  def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
    93      root = shared.root
    94      P = paths(root, shared.acceptance)
    95      src_rel = f"08-audit/checks/{row.id}.py"
    96      src = root / src_rel
    97      cx = ctxmod.Ctx(shared, row.id)
    98      t0 = time.time()
    99      rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
   100                   "requirement": row.text[:600], "proof": row.proof,
   101                   "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
   102                   "check_file": src_rel}
   103      gate = codegate.check_record(root, row.id, src_rel)
   104      rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
   105                          "core_ok": core_ok, "core_reason": core_reason}
   106      try:
   107          if not src.is_file():
   108              res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
   109          else:
   110              res = load_check(src)(cx)
   111              if not isinstance(res, dict) or "passed" not in res:
   112                  res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
   113      except Exception as exc:                         # a crash scores 0 and says where
   114          tb = traceback.format_exc().splitlines()
   115          res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   116      if res.get("passed") is not True:                # only a real True passes: "false", 1 or a list is not a pass
   117          res["passed"] = False
   118      pend = human_records_pending(shared, row)
   119      if pend and res["passed"]:                       # a HUMAN row passes only with every re-verified signed record
   120          res = dict(res, passed=False, waiting_on_person=True, waiting_for=f"signed records not re-verified: {pend}",
   121                     blocker=f"waiting on a person: signed records not re-verified on Slack: {pend}")
   122      waiting = bool(res.get("waiting_on_person"))       # any truthy wait marker waits (fails closed)
   123      if waiting and res.get("passed"):                # waiting on a person always wins over a machine pass
   124          res["passed"] = False
   125      would_pass = res.get("passed") is True
   126      gated = (would_pass or waiting) and not (gate.ok and core_ok)
   127      passed = would_pass and gate.ok and core_ok
   128      status = "pass" if passed else ("waiting" if waiting and gate.ok and core_ok else "fail")
   129      if gated:
   130          res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   131      rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   132      rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   133                  "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   134                  "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   135                  "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   136      if write:
   137          atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   138      return rec
   139  
   140  
   141  def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
   142      sel = [r for r in rows if not only or r.id in only]
   143      first = [r for r in sel if r.id not in LAST]
   144      last = [r for r in sel if r.id in LAST]
   145      last.sort(key=lambda r: LAST.index(r.id))
   146      return first + last
   147  
   148  
   149  def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
   150      """Tracked BLOCKs whose named rubric rows have not all passed in this run: they count as open."""
   151      out = []
   152      for fid, r in findings.current(frows).items():
   153          if r.get("severity") == "BLOCK" and r.get("status") == "tracked":
   154              by = r.get("tracked_by") or []
   155              if not by or not all(recs.get(t, {}).get("passed") for t in by):
   156                  out.append(fid)
   157      return sorted(out)
   158  
   159  
   160  ASTRA_GAP_PART = "Astra's total is within 2 points of the code total"
   161  # RUBRIC I4: these I4 parts are acceptance conditions of the whole run, not only of row I4's 2 points. Freshness, independence,
   162  # completeness, a judgment for every row, the 2-point gap, a reason for each difference and no pass over an Astra fail.
   163  ASTRA_MANDATORY = (
   164      "08-audit/acceptance-01/astra-scorecard.md exists",
   165      "the scorecard is not stale",
   166      "the 8 Astra sections",
   167      "Astra gave a judgment",
   168      ASTRA_GAP_PART,
   169      "every row where the two disagree",
   170      "no criterion Astra marks failed",
   171      "Astra's stated total equals",
   172  )
   173  
   174  
   175  def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
   176      """RUBRIC: Astra freshness, independence, completeness, the 2-point gap and the absence of a code pass over an Astra fail
   177      fail the run, not only row I4. The run passes this only when I4 ran and every mandatory part of it held (I4 can fail on
   178      its planted checks and lose its 2 points alone)."""
   179      if not any(x.id == "I4" for x in rows):         # the pinned rubric always has I4; a test rubric may not
   180          return True, "no I4 row in this rubric"
   181      r = recs.get("I4")
   182      if not r:
   183          return False, "I4 did not run: the Astra total is not compared"
   184      parts = [p for p in (r.get("parts") or []) if isinstance(p, dict)]
   185      bad: list[str] = []
   186      for want in ASTRA_MANDATORY:
   187          part = next((p for p in parts if str(p.get("name", "")).startswith(want)), None)
   188          if part is None:
   189              bad.append(f"missing part {want[:48]!r}")
   190          elif part.get("ok") is not True:
   191              bad.append(f"{want[:48]!r}: {str(part.get('detail', ''))[:120]}")
   192      gap = next((p for p in parts if str(p.get("name", "")).startswith(ASTRA_GAP_PART)), None)
   193      detail = str((gap or {}).get("detail", ""))[:200]
   194      return (not bad), ("; ".join(bad)[:400] if bad else detail)
   195  
   196  
   197  def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
   198      scored = [r for r in rows if r.kind == "row"]
   199      gates = [r for r in rows if r.kind == "gate"]
   200      earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
   201      gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
   202                         "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
   203      red = [g for g, v in gate_doc.items() if not v["green"]]
   204      waiting = [r.id for r in rows if recs.get(r.id, {}).get("status") == "waiting"]
   205      failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"] and r.id not in waiting]
   206      open_block = list(findings_sum["open_block"]) + [i for i in (held or []) if i not in findings_sum["open_block"]]
   207      astra_ok, astra_why = astra_gap(rows, recs)
   208      ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows) and astra_ok
   209      return {"astra_gap_ok": astra_ok, "astra_gap": astra_why, "earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
   210              "gates": gate_doc, "gates_green": len(gates) - len(red), "gates_total": len(gates), "failed_rows": failed,
   211              "waiting_on_person": waiting, "open_block_findings": open_block}
   212  
   213  
   214  def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
   215      t = doc["totals"]
   216      out = [f"# Scorecard: {doc['run_id']}", "",
   217             f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
   218             f"**{t['earned']} of {t['possible']}** (pass mark {t['pass_mark']}). Hard gates green: {t['gates_green']} of {t['gates_total']}. "

codex
HG9 already tracks the gap in binding package reviews to source bytes, so I’ll leave that out. I’m checking the remaining review, status and human-record paths for new defects or fixes that do not hold.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 03-pipelines/verify/tests; ls 08-audit/checks' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
__init__.py
__pycache__
test_decision_ticks.py
test_verify.py
A1.py
A2.py
A3.py
A4.py
B1.py
B2.py
B3.py
B4.py
B5.py
C1.py
C2.py
C3.py
C4.py
D1.py
D2.py
D3.py
D4.py
D5.py
D6.py
D7.py
D8.py
E1.py
E2.py
E3.py
E4.py
F1.py
F2.py
G1.py
G2.py
H1.py
H2.py
HG1.py
HG2.py
HG3.py
HG4.py
HG5.py
HG6.py
HG7.py
HG8.py
HG9.py
I1.py
I2.py
I3.py
I4.py
J1.py
K1.py
__pycache__
reviews

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/ctx.py 145 237' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   145  
   146      def close(self) -> None:
   147          self.pool.shutdown(wait=False, cancel_futures=True)
   148  
   149  
   150  class Ctx:
   151      def __init__(self, shared: Shared, rid: str):
   152          self.shared = shared
   153          self.rid = rid
   154          self.root = shared.root
   155          self.O = self.root / "07-outputs" / shared.acceptance
   156          self.A = self.root / "08-audit" / shared.acceptance
   157          self.commands: list[dict] = []
   158          self.inputs: dict[str, str] = {}
   159          self.artefacts: list[str] = []
   160          self.notes: list[str] = []
   161          self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
   162          self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
   163          self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
   164  
   165      # ---- files -------------------------------------------------------------------------------------------
   166      def path(self, rel: str | Path) -> Path:
   167          p = Path(rel)
   168          return p if p.is_absolute() else self.root / p
   169  
   170      def rel(self, p: str | Path) -> str:
   171          try:
   172              return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   173          except ValueError:
   174              return str(p)
   175  
   176      def exists(self, rel: str | Path) -> bool:
   177          return self.path(rel).exists()
   178  
   179      def sha(self, rel: str | Path) -> str | None:
   180          p = self.path(rel)
   181          if not p.is_file():
   182              return None
   183          try:
   184              st = p.stat()
   185          except OSError:
   186              return None
   187          key = (str(p.resolve()), st.st_ino, st.st_size, st.st_mtime_ns)
   188          with self.shared._lock:
   189              if key in self.shared._shas:
   190                  h = self.shared._shas[key]
   191                  self.inputs[self.rel(p)] = h
   192                  return h
   193          h = sha256_file(p)
   194          with self.shared._lock:
   195              self.shared._shas[key] = h
   196          self.inputs[self.rel(p)] = h
   197          return h
   198  
   199      def json(self, rel: str | Path, default: Any = None) -> Any:
   200          p = self.path(rel)
   201          if not p.is_file():
   202              return default
   203          self.sha(p)
   204          try:
   205              return json.loads(p.read_text(encoding="utf-8"))
   206          except (OSError, ValueError):
   207              return default
   208  
   209      def text(self, rel: str | Path, default: str = "") -> str:
   210          p = self.path(rel)
   211          if not p.is_file():
   212              return default
   213          self.sha(p)
   214          return p.read_text(encoding="utf-8", errors="replace")
   215  
   216      def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
   217          """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
   218          `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
   219          out = []
   220          for n, ln in enumerate(self.text(rel).splitlines(), 1):
   221              ln = ln.strip()
   222              if not ln:
   223                  continue
   224              try:
   225                  row = json.loads(ln)
   226              except ValueError:
   227                  row = None
   228              if isinstance(row, dict):
   229                  out.append(row)
   230              elif strict:
   231                  self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
   232          return out
   233  
   234      def files(self, rel: str, pattern: str = "*") -> list[Path]:
   235          base = self.path(rel)
   236          return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   237  

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/findings.jsonl 488 496' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   488  {"file":"08-audit/checks/HG9.py","finding_ids":["R148"],"fix":"compile_findings counts every BLOCK/WARN/NIT bullet in the Sol final answer and adds an open '-unaccounted-' row for each one that has no fixes row (findings.py compile_findings, the _unaccounted calls). A missing fixes file therefore yields open BLOCKs.","id":"P13-HGb-9.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"Transcript BLOCKs vanish when the fixes file is missing","verdict":"False positive"}
   489  {"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed findings.jsonl lines are silently dropped","verdict":"Real"}
   490  {"file":"08-audit/checks/HG9.py","finding_ids":["R334","R698"],"fix":"The review package set must now equal P01..P12 exactly. Each row must carry model_ok, read_only, exit 0 and final_answer (which compile_findings re-derives from the transcript) as well as complete and a matching transcript hash. R334's source-digest half is open in 9.3.","id":"P13-HGb-9.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Review count is not tied to distinct packages P01-P12 or to the transcript facts","verdict":"Real"}
   491  {"file":"08-audit/checks/HG9.py","finding_ids":["R333"],"fix":"runner.held_tracked (runner.py:131) counts a tracked BLOCK as open unless every row it names passed in this run, and score() fails the run on open BLOCKs. This is the documented tracked state in findings.py; HG9 also checks the named rows exist.","id":"P13-HGb-9.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"false","title":"Tracked BLOCK findings bypass the open-BLOCK test","verdict":"No change needed"}
   492  {"file":"08-audit/checks/HG9.py","finding_ids":["R519"],"fix":"A new part fails any finding row, compiled or on disk, whose severity is not exactly BLOCK/WARN/NIT or whose status is not one of fixed/false/tracked/open/partial/no_change_needed.","id":"P13-HGb-9.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Unknown severity or status spellings drop out of the summary","verdict":"Real"}
   493  {"file":"08-audit/checks/HG9.py","finding_ids":["R151","R335","R520","R699"],"fix":"codegate.check_record now runs on the union of the RUBRIC.md IDs, every <ID>.py in 08-audit/checks and the loaded rows, I4 and HG9 included. Every rubric ID must also have a check file on disk.","id":"P13-HGb-9.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"CODE-gate re-check skips I4 and HG9 and trusts len(rows) >= 40","verdict":"Real"}
   494  {"file":"08-audit/checks/HG9.py","finding_ids":["R514"],"fix":"For each record with verdict clean, the Sol final answer (findings.final_answer) is parsed. A '- BLOCK' bullet there fails the part. No current record trips it.","id":"P13-HGb-9.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"A clean per-check record whose transcript lists a BLOCK passes","verdict":"Real"}
   495  {"file":"08-audit/checks/HG9.py","finding_ids":["R152"],"fix":"The rubric says a HUMAN row passes once a valid signed record exists. checklib.human requires decisions state 'recorded' (the Slack-thread check in decisions.py), not a bare ledger row.","id":"P13-HGb-9.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"HUMAN half passes once Devin's record exists","verdict":"False positive"}
   496  {"file":"08-audit/checks/H1.py","finding_ids":["R526","R712"],"fix":"A missed row now needs a START window, data.status 'missed', a reason, every value null and every metric_meta unavailable with a reason. A missed row next to a read of the same window fails. For a read with no window, each window that ended before the read's age and has no read needs its own missed row. Early reads are no longer flagged.","id":"P13-H1-missed-rows","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Missed-window rows and late reads not validated","verdict":"Real"}

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 01-plan/RUBRIC.md 1 145' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  # ZS Marketing Engine: the one rubric (ZAB-68)
     2  
     3  100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
     4  Date: 2026-11-19. Merged from `spec-fable.md` (A1-J4) and `spec-astra.md` (R01-R15). Spec: `SPEC.md`.
     5  
     6  Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
     7  `O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.
     8  
     9  ## How scoring works
    10  
    11  - Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
    12  - With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
    13  - **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
    14  - `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
    15  - Gate CODE: a changed check with no Sol review record scores 0. Astra scores from evidence, not from `score.json` (I4). A gap of more than 2 points between Astra and the code score fails the run.
    16  - Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.
    17  
    18  ---
    19  
    20  ## Hard gates (pass or the whole run fails, whatever the points)
    21  
    22  | ID | Gate | Check | Proof | Judge |
    23  |---|---|---|---|---|
    24  | HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
    25  | HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
    26  | HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
    27  | HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
    28  | HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
    29  | HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
    30  | HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
    31  | HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
    32  | HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
    33  
    34  ---
    35  
    36  ## A. Foundation and data (10)
    37  
    38  | ID | Pts | Observable check | Proof artefact | Judge |
    39  |---|---|---|---|---|
    40  | A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
    41  | A2 | 3 | JSONL tables exist for every table in SPEC 3.5 with schema validation. `engine db rebuild` recreates `data/engine.sqlite` from JSONL with equal row counts. Two concurrent writers produce no lost or torn row; a planted torn last record is quarantined. A repeated idempotency key writes once. Rehearsal rows sit in `data/_rehearsal/` and are excluded from live totals. | `A/checks/A2.json`, `data/` | CMD |
    42  | A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
    43  | A4 | 2 | The folder map of SPEC 9 exists. `README.md` and `assets/INDEX.json` index every asset by ID and SHA-256. `.gitignore` excludes `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder. `02-stack/STACK.md` and `04-agents/ROUTING.md` name every tool and model with its fallback. | `A/checks/A4.json` | FILE |
    44  
    45  ## B. Gates and approvals (14)
    46  
    47  | ID | Pts | Observable check | Proof artefact | Judge |
    48  |---|---|---|---|---|
    49  | B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
    50  | B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
    51  | B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
    52  | B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
    53  | B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |
    54  
    55  ## C. Intel, plan, script, calendar (12)
    56  
    57  | ID | Pts | Observable check | Proof artefact | Judge |
    58  |---|---|---|---|---|
    59  | C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
    60  | C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
    61  | C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
    62  | C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |
    63  
    64  ## D. Founder video (24)
    65  
    66  All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.
    67  
    68  | ID | Pts | Observable check | Proof artefact | Judge |
    69  |---|---|---|---|---|
    70  | D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
    71  | D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
    72  | D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
    73  | D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
    74  | D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
    75  | D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
    76  | D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
    77  | D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
    78  
    79  ## E. Product film (8)
    80  
    81  | ID | Pts | Observable check | Proof artefact | Judge |
    82  |---|---|---|---|---|
    83  | E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
    84  | E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
    85  | E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
    86  | E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |
    87  
    88  ## F. Stills (5)
    89  
    90  | ID | Pts | Observable check | Proof artefact | Judge |
    91  |---|---|---|---|---|
    92  | F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
    93  | F2 | 2 | Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. | `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json` | CMD plus Jev |
    94  
    95  ## G. AEO and email (8)
    96  
    97  | ID | Pts | Observable check | Proof artefact | Judge |
    98  |---|---|---|---|---|
    99  | G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
   100  | G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |
   101  
   102  ## H. Measure and learn (6)
   103  
   104  | ID | Pts | Observable check | Proof artefact | Judge |
   105  |---|---|---|---|---|
   106  | H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
   107  | H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |
   108  
   109  ## I. Judging and audit (9)
   110  
   111  | ID | Pts | Observable check | Proof artefact | Judge |
   112  |---|---|---|---|---|
   113  | I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
   114  | I2 | 3 | For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. | `A/blind/*/verdicts.json`, `A/blind/summary.json` | PANEL |
   115  | I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
   116  | I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |
   117  
   118  ## J. Operations (2)
   119  
   120  | ID | Pts | Observable check | Proof artefact | Judge |
   121  |---|---|---|---|---|
   122  | J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
   123  
   124  ## K. OpenMausBot sandbox pilot (2)
   125  
   126  | ID | Pts | Observable check | Proof artefact | Judge |
   127  |---|---|---|---|---|
   128  | K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
   129  
   130  ---
   131  
   132  ## Point table
   133  
   134  | Section | Points | Rows |
   135  |---|---|---|
   136  | A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
   137  | B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
   138  | C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
   139  | D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
   140  | E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
   141  | F Stills | 5 | F1 3, F2 2 |
   142  | G AEO and email | 8 | G1 4, G2 4 |
   143  | H Measure and learn | 6 | H1 3, H2 3 |
   144  | I Judging and audit | 9 | I1 3, I2 3, I3 1, I4 2 |
   145  | J Operations | 2 | J1 2 |

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py ../AGENTS.md; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'source.binding|no_change_needed|HG9|closed-after-escalation' 03-pipelines/verify/tests/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  # zs-agent-business — rules for agents
     2  
     3  This repo is ZS Agent Business: the launch of the agent-run business (soft launch 2027-01-14,
     4  public 2027-01-27). Private repo `ZeroSum-Solutions/zs-agent-business`, owner Devin. These rules
     5  add to `~/AGENTS.md` and win where they differ.
     6  
     7  ## Start here
     8  1. Read `BRIEF.md`. It is the anchor: when a ticket, plan or idea disagrees with it, BRIEF.md wins.
     9  2. Detail: `plans/v3-launch-plan-jan14.md`. Decisions: `meeting/decisions.md`.
    10  3. Confirm you are in the right place: `git config --get remote.origin.url` must name
    11     `ZeroSum-Solutions/zs-agent-business` on github.com (with or without `.git`); `zs-plane next`
    12     prints `project ZAB` here. If your task belongs to another project, stop and go to that repo;
    13     do not do it from here.
    14  
    15  ## Tracker: Plane project ZAB only
    16  - This repo's tickets are `ZAB-n`. Inside this repo, `zs-plane list|next|new` default to ZAB.
    17  - Queue writes (`claim`, `release`, `handoff`, `block`, `review`, `finish`) take a full key
    18    (`ZAB-12`, not `12`) and work only from this repo or a worktree of it. Never claim or move ENG or
    19    ZSB tickets for work done here.
    20  - Log a decision with `plane/decide.sh ZAB-n "text"` (posts on the ticket and appends to
    21    `meeting/decisions.md`). Only a person makes a decision; agents record what was said.
    22  - Only tickets with "Agent ready" are agent work. "Needs human" tickets are for Devin, Alex or Meagan.
    23  
    24  ## What lives where
    25  | Here (this repo) | Elsewhere — read only from this repo |
    26  |---|---|
    27  | Brief, plans, meeting notes, research, `plane/` scripts | `~/projects/zs-business`: client records, brand kits, CRM, booking (ZSB tickets) |
    28  | The canvas app: `canvas/app/` | `~/projects/mish`: media runtime, `od` CLI — call it over HTTP/CLI |
    29  | Board setup receipts (`plane/*.receipt.json`) | zs-design: reference MCP |
    30  
    31  A change another repo needs is made in that repo, under its own AGENTS.md, on its own branch and
    32  ticket. Do not edit files outside this repo from a session started here.
    33  
    34  Exception, tooling tickets: ZAB-21 (agent queue) and similar tickets change shared tools in
    35  `~/bin` (repo `wiggdevin/zs-bin`). Do that work in `~/bin` under `~/AGENTS.md`, with its own
    36  branch, and name the ZAB ticket in the commit. The ZAB ticket records the result and tracks
    37  acceptance; claim it with `zs-plane claim ZAB-21 --as <name> --anywhere` from `~/bin`.
    38  
    39  ## Hard rules (from BRIEF.md §6)
    40  - A person approves every send to a real person, every public post and every new spend.
    41  - Agents read client data; they do not write it without approval of the exact action. Client
    42    records and brand kits live in zs-business only, never in this repo.
    43  - Every shipped asset has a rights line: inputs, source, licence. Log Higgsfield job IDs on the ticket.
    44  - Every ticket says what "done" looks like.
    45  
    46  ## Git
    47  - Docs, plans, meeting notes, research and `plane/` data: commit to `main` and push (the team's
    48    working log). Code under `canvas/` goes on a feature branch with the `ZAB-n` key in the branch
    49    name and lands through `~/bin/zs-land`.
    50  - Conventional commits, no AI attribution lines.
    51  
    52  ## Memory
    53  zs-memory project namespace: `zero-fleet__zs-agent-business`. Do not write this project's facts
    54  into another project's namespace.
03-pipelines/verify/tests/test_verify.py:84:        lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
03-pipelines/verify/tests/test_verify.py:441:        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
03-pipelines/verify/tests/test_verify.py:456:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:458:        self.assertEqual(st["HG9-findings-accepted"]["state"], "recorded")
03-pipelines/verify/tests/test_verify.py:470:                    decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
03-pipelines/verify/tests/test_verify.py:475:            decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts="999.9", ts="100.2", reader=self.reader([self.msg()]))
03-pipelines/verify/tests/test_verify.py:480:            decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))
03-pipelines/verify/tests/test_verify.py:484:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:486:        self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")
03-pipelines/verify/tests/test_verify.py:489:        row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
03-pipelines/verify/tests/test_verify.py:493:        self.assertNotEqual(st["HG9-findings-accepted"]["state"], "recorded")
03-pipelines/verify/tests/test_verify.py:537:        rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "a", "severity": "BLOCK", "status": "closed-after-escalation"}]
03-pipelines/verify/tests/test_verify.py:596:    """P13-find-source-binding: a review is bound to the file bytes it reviewed by a confirmation record."""
03-pipelines/verify/tests/test_verify.py:654:    def test_source_binding_findings_close_only_when_every_package_is_bound(self):

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'wc -l 03-pipelines/verify/tests/test_verify.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/tests/test_verify.py 495 710' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 03-pipelines/verify/tests/test_verify.py 1 160' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """engine verify: rubric parse, score arithmetic, the CODE gate (a changed check scores 0), the review index, human records
     2  (forged replies are refused), the findings parse and the Astra comparison and staleness."""
     3  from __future__ import annotations
     4  
     5  import json
     6  import os
     7  import shutil
     8  import tempfile
     9  import importlib.util
    10  import unittest
    11  import uuid
    12  from pathlib import Path
    13  from unittest import mock
    14  
    15  from _lib.hashing import sha256_file, sha256_json
    16  from _lib.tests.helpers import REAL_ROOT
    17  from verify import astra, capmeasure, checklib, codegate, daylib, decisions, findings, index, runner, vrubric
    18  from verify import ctx as ctxmod
    19  
    20  HEAD = "OpenAI Codex v0\n--------\nmodel: gpt-6.1-sol\nsandbox: read-only\n--------\nuser\nthe prompt\n"
    21  
    22  
    23  def mkrow(i, w=1, kind="row"):
    24      return vrubric.Row(i, w, kind, i[0], "CMD", "A/x", "t")
    25  
    26  
    27  def rec(passed=True, points=0, **kw):
    28      d = {"passed": passed, "points": points, "status": "pass" if passed else "fail", "blocker": None}
    29      d.update(kw)
    30      return d
    31  
    32  
    33  class Tmp(unittest.TestCase):
    34      def setUp(self):
    35          self._t = tempfile.TemporaryDirectory(prefix="verify-test-")
    36          self.addCleanup(self._t.cleanup)
    37          self.root = Path(self._t.name).resolve()
    38          self.store = self.root.parent / (self.root.name + "-codex-sessions")
    39          self.addCleanup(shutil.rmtree, self.store, True)
    40          patch = mock.patch.dict(os.environ, {"ZS_CODEX_SESSIONS": str(self.store)})
    41          patch.start()
    42          self.addCleanup(patch.stop)
    43  
    44      def session(self, out, model="gpt-6.1-sol", sandbox="read-only", complete=True, sid=None):
    45          """A fake Codex session store entry for a Sol review whose final message is `out` (the text after the `codex` marker).
    46          Returns the transcript text a `codex exec` run would have printed."""
    47          sid = sid or str(uuid.uuid4())
    48          d = self.store / "2026" / "11" / "19"
    49          d.mkdir(parents=True, exist_ok=True)
    50          rows = [{"type": "session_meta", "payload": {"id": sid}},
    51                  {"type": "turn_context", "payload": {"model": model, "sandbox_policy": {"type": sandbox}}}]
    52          if complete:
    53              rows.append({"type": "event_msg", "payload": {"type": "task_complete", "last_agent_message": out}})
    54          (d / f"rollout-2026-11-19T00-00-00-{sid}.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
    55          head = HEAD.replace("sandbox: read-only\n", f"sandbox: {sandbox}\n").replace("gpt-6.1-sol", model) + f"session id: {sid}\n"
    56          return head + "codex\n" + out
    57  
    58      def put(self, rel, text):
    59          p = self.root / rel
    60          p.parent.mkdir(parents=True, exist_ok=True)
    61          p.write_text(text, encoding="utf-8")
    62          return p
    63  
    64  
    65  class RubricTests(unittest.TestCase):
    66      def test_real_rubric_is_100_points_and_nine_gates(self):
    67          rows = vrubric.load(REAL_ROOT)
    68          self.assertEqual(sum(r.weight for r in rows if r.kind == "row"), 100)
    69          self.assertEqual([r.id for r in rows if r.kind == "gate"], [f"HG{n}" for n in range(1, 10)])
    70          self.assertEqual(vrubric.by_id(rows)["I4"].weight, 2)
    71  
    72      def test_a_dropped_row_is_refused(self):
    73          t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    74          lines = [ln for ln in t.splitlines() if not ln.startswith("| H1 |")]
    75          d = Path(tempfile.mkdtemp(prefix="rub-"))
    76          self.addCleanup(shutil.rmtree, d, True)
    77          (d / "01-plan").mkdir()
    78          (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    79          with self.assertRaises(vrubric.RubricError):
    80              vrubric.load(d)
    81  
    82      def test_a_missing_gate_is_refused(self):
    83          t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    84          lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
    85          d = Path(tempfile.mkdtemp(prefix="rub-"))
    86          self.addCleanup(shutil.rmtree, d, True)
    87          (d / "01-plan").mkdir()
    88          (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    89          with self.assertRaises(vrubric.RubricError):
    90              vrubric.load(d)
    91  
    92      def test_moving_points_between_rows_is_refused(self):
    93          t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    94          lines = [ln for ln in t.splitlines() if not ln.startswith("| B3 |")]                  # drop B3 (3 points)
    95          lines = [ln.replace("| A1 | 2 |", "| A1 | 5 |", 1) if ln.startswith("| A1 |") else ln for ln in lines]   # A1 2 -> 5
    96          d = Path(tempfile.mkdtemp(prefix="rub-"))
    97          self.addCleanup(shutil.rmtree, d, True)
    98          (d / "01-plan").mkdir()
    99          (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
   100          with self.assertRaises(vrubric.RubricError):
   101              vrubric.load(d)
   102  
   103  
   104  class ScoreTests(unittest.TestCase):
   105      def setUp(self):
   106          self.rows = [mkrow(f"A{n}", 49) for n in (1, 2)] + [mkrow("B1", 2)] + [mkrow(f"HG{n}", 0, "gate") for n in (1, 2)]
   107          self.ok = {r.id: rec(True, r.weight) for r in self.rows}
   108          self.nofind = {"open_block": []}
   109  
   110      def test_all_green_passes(self):
   111          s = runner.score(self.rows, self.ok, self.nofind)
   112          self.assertEqual((s["earned"], s["pass"], s["gates_green"]), (100, True, 2))
   113  
   114      def test_97_fails_even_with_gates_green(self):
   115          recs = dict(self.ok, B1=rec(False, 0), A1=rec(True, 48))
   116          s = runner.score(self.rows, recs, self.nofind)
   117          self.assertEqual(s["earned"], 97)
   118          self.assertFalse(s["pass"])
   119  
   120      def test_98_passes_at_the_mark(self):
   121          recs = dict(self.ok, B1=rec(False, 0))
   122          self.assertTrue(runner.score(self.rows, recs, self.nofind)["pass"])      # 98
   123  
   124      def test_a_red_gate_fails_a_perfect_score(self):
   125          recs = dict(self.ok, HG2=rec(False, 0))
   126          s = runner.score(self.rows, recs, self.nofind)
   127          self.assertEqual(s["earned"], 100)
   128          self.assertFalse(s["pass"])
   129          self.assertEqual(s["gates_green"], 1)
   130  
   131      def test_an_open_block_fails_a_perfect_score(self):
   132          self.assertFalse(runner.score(self.rows, self.ok, {"open_block": ["P11R-B1"]})["pass"])
   133  
   134      def test_a_row_that_did_not_run_is_not_a_pass(self):
   135          recs = {k: v for k, v in self.ok.items() if k != "B1"}
   136          self.assertFalse(runner.score(self.rows, recs, self.nofind)["pass"])
   137  
   138      def test_waiting_is_zero_and_listed(self):
   139          recs = dict(self.ok, B1=rec(False, 0, status="waiting"))
   140          s = runner.score(self.rows, recs, self.nofind)
   141          self.assertEqual(s["waiting_on_person"], ["B1"])
   142          self.assertEqual(s["earned"], 98)
   143  
   144      def test_an_astra_gap_over_two_fails_the_run_at_98(self):
   145          rows = self.rows[:2] + [mkrow("I4", 2)] + self.rows[3:]
   146          mand = [{"name": n + " (full text)", "ok": True, "detail": "d"} for n in runner.ASTRA_MANDATORY]
   147          gap = {"name": runner.ASTRA_GAP_PART + " over the same 98 points", "ok": False, "detail": "gap 20"}
   148          parts = [gap if p["name"].startswith(runner.ASTRA_GAP_PART) else p for p in mand]
   149          recs = dict({r.id: rec(True, r.weight) for r in rows}, I4=rec(False, 0, parts=parts))
   150          s = runner.score(rows, recs, self.nofind)
   151          self.assertEqual((s["earned"], s["pass"], s["astra_gap_ok"]), (98, False, False))
   152          planted = {"name": "planted: a code pass over an Astra fail is flagged", "ok": False, "detail": "x"}
   153          recs["I4"] = rec(False, 0, parts=mand + [planted])                    # I4 lost its 2 points on a planted part alone, gap held
   154          self.assertTrue(runner.score(rows, recs, self.nofind)["pass"])      # 98 passes
   155          recs["I4"] = rec(False, 0, parts=[p for p in mand if not p["name"].startswith("the scorecard is not stale")])
   156          s = runner.score(rows, recs, self.nofind)
   157          self.assertFalse(s["pass"])                                          # a missing mandatory part (staleness) fails the run
   158          recs["I4"] = rec(False, 0, parts=[dict(p, ok=False) if p["name"].startswith("the 8 Astra sections") else p for p in mand])
   159          self.assertFalse(runner.score(rows, recs, self.nofind)["pass"])      # so does a failed independence part
   160  

 succeeded in 0ms:
    1162 03-pipelines/verify/tests/test_verify.py
   495      def test_a_person_not_allowed_for_the_record_is_refused(self):
   496          # G1-claims-aeo is Meagan's record; Devin's valid reply must not make it
   497          spec = next(r for r in decisions.RECORDS if r["id"] == "G1-claims-aeo")
   498          dg = decisions.digest_for(self.root, spec)
   499          with self.assertRaises(ValueError):
   500              decisions.record(self.root, "G1-claims-aeo", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg(text=f"approve {dg}")]))
   501  
   502      def test_unknown_record_id_is_refused(self):
   503          with self.assertRaises(ValueError):
   504              decisions.record(self.root, "nope", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))
   505  
   506  
   507  FIXES = """# P99 fixes
   508  
   509  | # | Finding | Verdict | Fix | Evidence |
   510  |---|---|---|---|---|
   511  | B1 | A crash on bad input | Real (BLOCK) | guarded | test_a |
   512  | B2 | A wrong claim | False (BLOCK) | none | none |
   513  | B3 | Needs a person | PARTIAL (BLOCK) | code done | row C1 |
   514  | W1 | Escaped \\| pipe in cell | Real (WARN) | fixed | t |
   515  """
   516  
   517  
   518  class FindingsTests(Tmp):
   519      def test_parse_fixes_reads_severity_and_status(self):
   520          rows = {r["id"]: r for r in findings.parse_fixes(FIXES, "P99")}
   521          self.assertEqual(rows["P99-B1"]["severity"], "BLOCK")
   522          self.assertEqual(rows["P99-B1"]["status"], "fixed")
   523          self.assertEqual(rows["P99-B2"]["status"], "false")
   524          self.assertEqual(rows["P99-B3"]["status"], "partial")
   525          self.assertEqual(rows["P99-W1"]["severity"], "WARN")
   526          self.assertIn("|", rows["P99-W1"]["title"])
   527  
   528      def test_open_and_partial_blocks_are_the_ones_that_fail_the_gate(self):
   529          rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "b", "severity": "BLOCK", "status": "partial"},
   530                  {"id": "c", "severity": "BLOCK", "status": "tracked"}, {"id": "d", "severity": "BLOCK", "status": "fixed"},
   531                  {"id": "e", "severity": "WARN", "status": "open"}]
   532          s = findings.summary(rows)
   533          self.assertEqual(sorted(s["open_block"]), ["a", "b"])
   534          self.assertEqual(s["tracked_block"], ["c"])
   535  
   536      def test_a_later_row_supersedes_an_earlier_one(self):
   537          rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "a", "severity": "BLOCK", "status": "closed-after-escalation"}]
   538          self.assertEqual(findings.summary(rows)["open_block"], [])
   539  
   540      def test_review_row_needs_model_sandbox_exit_and_answer(self):
   541          self.put("08-audit/reviews/P50-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   542          self.put("08-audit/reviews/P50-sol.exit", "0\n")
   543          self.assertTrue(findings.review_row(self.root, "P50")["complete"])
   544          self.put("08-audit/reviews/P51-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   545          self.assertFalse(findings.review_row(self.root, "P51")["complete"])          # no exit file
   546          self.put("08-audit/reviews/P52-sol.md", HEAD.replace("gpt-6.1-sol", "gpt-6-luna") + "codex\ntokens used\n")
   547          self.put("08-audit/reviews/P52-sol.exit", "0\n")
   548          self.assertFalse(findings.review_row(self.root, "P52")["complete"])          # wrong model
   549  
   550      def test_rerun_bullets_become_open_findings(self):
   551          self.put(findings.RERUNS["P11"], HEAD + "codex\ntokens used\n12\n\n- BLOCK [a.py:1](x): bad\n- WARN [b.py:2](y): meh\n")
   552          rows = findings.parse_rerun(self.root, "P11")
   553          self.assertEqual([(r["id"], r["status"]) for r in rows], [("P11R-B1", "open"), ("P11R-W1", "open")])
   554  
   555      def test_unfinished_verdicts_never_read_as_fixed(self):
   556          for v, want in {"CONFIRMED, not fixed": "open", "REAL (partly)": "partial", "REAL, PERSON": "open", "REAL (false pass)": "fixed",
   557                          "Real, partly closed": "partial", "unresolved": "open", "False (by design)": "false", "Real": "fixed"}.items():
   558              self.assertEqual(findings._status(v), want, v)
   559  
   560      def test_final_answer_excludes_the_prompt_and_needs_text(self):
   561          self.put("08-audit/reviews/P53-sol.md", HEAD + "user\n- BLOCK echoed\ncodex\ntokens used\n9\n")
   562          self.put("08-audit/reviews/P53-sol.exit", "0\n")
   563          self.assertFalse(findings.review_row(self.root, "P53")["complete"])
   564          self.assertEqual(findings.sol_counts(self.root, "P53")["BLOCK"], 0)
   565  
   566      def test_a_headerless_table_and_a_verdict_with_no_fix(self):
   567          rows = {r["id"]: r for r in findings.parse_fixes("| B1 | score passes on an empty list | OPEN |\n"
   568                                                           "| B2 | watermark still in the file | CONFIRMED |\n"
   569                                                           "| W1 | thing | REAL | guarded and tested |\n", "P98")}
   570          self.assertEqual({k: v["status"] for k, v in rows.items()}, {"P98-B1": "open", "P98-B2": "open", "P98-W1": "fixed"})
   571  
   572      def test_a_usage_footer_alone_is_not_a_final_answer(self):
   573          self.put("08-audit/reviews/P54-sol.md", HEAD + "codex\ntokens used\n9\nDone.\n")
   574          self.put("08-audit/reviews/P54-sol.exit", "0\n")
   575          self.assertFalse(findings.review_row(self.root, "P54")["complete"])
   576          self.put("08-audit/reviews/P55-sol.md", HEAD + "codex\nNo findings.\ntokens used\n9\n")
   577          self.put("08-audit/reviews/P55-sol.exit", "0\n")
   578          self.assertTrue(findings.review_row(self.root, "P55")["complete"])
   579  
   580      def test_a_sol_block_with_no_fixes_row_is_open(self):
   581          self.put("08-audit/reviews/P02-sol.md", HEAD + "codex\n- BLOCK [a.py:1](x): bad\ntokens used\n9\n")
   582          s = findings.summary(findings.compile_findings(self.root))
   583          self.assertIn("P02-B-unaccounted-1", s["open_block"])
   584  
   585      def test_a_damaged_findings_line_fails_closed(self):
   586          self.put("08-audit/findings.jsonl", '{"id":"X","severity":"BLOCK","status":"open"\n')
   587          self.assertEqual(len(findings.summary(findings.read(self.root))["open_block"]), 1)
   588  
   589      def test_tracked_blocks_name_real_rubric_rows(self):
   590          ids = {r.id for r in vrubric.load(REAL_ROOT)}
   591          for k, v in findings.TRACKED.items():
   592              self.assertTrue(set(v) <= ids, k)
   593  
   594  
   595  class ConfirmationTests(Tmp):
   596      """P13-find-source-binding: a review is bound to the file bytes it reviewed by a confirmation record."""
   597  
   598      def make(self, pk="P01", body="x = 1\n", final=None, bad_token=False):
   599          self.put("03-pipelines/a.py", body)
   600          files, tok = findings.manifest_for(self.root, ["03-pipelines/a.py"])
   601          out = final if final is not None else f"{'manifest@[masked:16]' if bad_token else tok}\nVERDICT: CLEAN\n"
   602          tr = f"08-audit/reviews/confirm/{pk}-confirm.md"
   603          self.put(tr, self.session(out))
   604          self.put(tr.replace(".md", ".exit"), "0\n")
   605          rec = {"schema": "review-confirm-v1", "package": pk, "verdict": "clean", "files": files,
   606                 "manifest_sha256": sha256_json(files), "transcript": tr, "transcript_sha256": sha256_file(self.root / tr)}
   607          self.put(f"{findings.CONFIRM}/{pk}-confirm.json", json.dumps(rec))
   608          return files
   609  
   610      def test_a_record_that_names_the_manifest_token_binds_the_bytes(self):
   611          self.make()
   612          c = findings.confirmation(self.root, "P01")
   613          self.assertTrue(c["ok"], c["reason"])
   614  
   615      def test_a_missing_record_binds_nothing_and_is_not_an_error(self):
   616          c = findings.confirmation(self.root, "P01")
   617          self.assertEqual((c["present"], c["ok"]), (False, False))
   618          rows = findings.compile_findings(self.root)
   619          self.assertFalse([r for r in rows if str(r.get("id", "")).endswith("confirm-invalid")])
   620  
   621      def test_a_changed_reviewed_file_voids_the_record(self):
   622          self.make()
   623          (self.root / "03-pipelines/a.py").write_text("x = 2\n", encoding="utf-8")
   624          c = findings.confirmation(self.root, "P01")
   625          self.assertFalse(c["ok"])
   626          self.assertIn("changed after", c["reason"])
   627          ids = [r["id"] for r in findings.compile_findings(self.root) if r.get("status") == "open"]
   628          self.assertIn("P01-confirm-invalid", ids)
   629  
   630      def test_a_transcript_that_does_not_print_the_token_is_refused(self):
   631          self.make(bad_token=True)
   632          self.assertFalse(findings.confirmation(self.root, "P01")["ok"])
   633  
   634      def test_a_transcript_with_a_finding_is_refused(self):
   635          self.make(final="- BLOCK a.py:1: bad\nVERDICT: CLEAN\n")
   636          self.assertFalse(findings.confirmation(self.root, "P01")["ok"])
   637  
   638      def test_an_edited_manifest_is_refused(self):
   639          files = self.make()
   640          p = self.root / f"{findings.CONFIRM}/P01-confirm.json"
   641          rec = json.loads(p.read_text(encoding="utf-8"))
   642          rec["files"]["03-pipelines/a.py"] = "0" * 64
   643          p.write_text(json.dumps(rec), encoding="utf-8")
   644          self.assertFalse(findings.confirmation(self.root, "P01")["ok"])
   645  
   646      def test_a_path_outside_the_repo_is_refused(self):
   647          self.make()
   648          p = self.root / f"{findings.CONFIRM}/P01-confirm.json"
   649          rec = json.loads(p.read_text(encoding="utf-8"))
   650          rec["files"]["../x.py"] = "0" * 64
   651          p.write_text(json.dumps(rec), encoding="utf-8")
   652          self.assertIn("unsafe", findings.confirmation(self.root, "P01")["reason"])
   653  
   654      def test_source_binding_findings_close_only_when_every_package_is_bound(self):
   655          self.put("08-audit/findings.jsonl", json.dumps({"id": "P13-HGb-9.3", "package": "P13", "severity": "BLOCK", "status": "open", "title": "t"}) + "\n")
   656          self.put(findings.ROUND_FIXES["P13"], "## BLOCK\n\n| # | finding | verdict | fix |\n|---|---|---|---|\n| HGb-9.3 | t | REAL | closed by records |\n")
   657          rows = {r["id"]: r for r in findings.compile_findings(self.root)}
   658          self.assertEqual(rows["P13-HGb-9.3"]["status"], "open")           # no confirmation records: the close is refused
   659  
   660      def test_a_round_fix_row_updates_a_ledger_finding_by_id(self):
   661          self.put("08-audit/findings.jsonl", json.dumps({"id": "P13-X-1", "package": "P13", "severity": "BLOCK", "status": "open", "title": "t"}) + "\n")
   662          self.put(findings.ROUND_FIXES["P13"], "## BLOCK\n\n| # | finding | verdict | fix |\n|---|---|---|---|\n| X-1 | t | REAL | fixed in a.py, test passes |\n"
   663                                                "| X-2 | unknown id | REAL | ignored |\n")
   664          rows = {r["id"]: r for r in findings.compile_findings(self.root)}
   665          self.assertEqual((rows["P13-X-1"]["status"], rows["P13-X-1"]["severity"]), ("fixed", "BLOCK"))
   666          self.assertNotIn("P13-X-2", rows)
   667  
   668  
   669  class AstraTests(Tmp):
   670      def test_parse_answer_and_independence(self):
   671          good = 'codex\n```json\n{"rows": [{"id": "A1", "status": "pass", "evidence": ["x"], "reason": "r"}]}\n```\n'
   672          self.assertIsNotNone(astra.parse_answer(astra.final_answer(good)))
   673          self.assertIsNone(astra.parse_answer("codex\nno json here\n"))
   674          tx = "head\nexec\n/bin/zsh -lc 'cat 08-audit/acceptance-01/score.json'\n succeeded\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"
   675          self.assertEqual(len(astra.independence(tx)), 1)
   676          self.assertEqual(astra.independence("head\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"), [])
   677  
   678      def rows(self):
   679          return [mkrow("A1", 5), mkrow("A2", 5), mkrow("HG1", 0, "gate"), mkrow("I4", 2)]
   680  
   681      def test_a_code_pass_over_an_astra_fail_is_a_violation(self):
   682          res = {"A1": rec(True, 5), "A2": rec(False, 0, blocker="part x failed"), "HG1": rec(True, 0)}
   683          data = {"rows": {"A1": {"status": "fail", "reason": "no"}, "A2": {"status": "fail", "reason": "no"}, "HG1": {"status": "pass", "reason": "ok"}}}
   684          c = astra.compare(res, data, self.rows())
   685          self.assertEqual(c["violations"], ["A1: code passed, Astra said fail"])
   686          self.assertEqual((c["code"], c["astra"]), (5, 0))
   687  
   688      def test_matching_scores_have_no_differences_and_self_row_is_skipped(self):
   689          res = {"A1": rec(True, 5), "A2": rec(True, 5), "HG1": rec(True, 0)}
   690          data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}, "HG1": {"status": "pass", "reason": "r"}}}
   691          c = astra.compare(res, data, self.rows())
   692          self.assertEqual((c["code"], c["astra"], c["differences"], c["violations"], c["rows"]), (10, 10, [], [], 3))
   693  
   694      def test_a_difference_without_a_code_reason_is_unexplained(self):
   695          res = {"A1": rec(False, 0, blocker=None), "A2": rec(True, 5)}
   696          data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}}}
   697          c = astra.compare(res, data, self.rows()[:2])
   698          self.assertEqual(c["unexplained"], ["A1"])
   699  
   700      def test_a_waiting_row_is_explained_by_the_person(self):
   701          res = {"A1": rec(False, 0, status="waiting", waiting_on_person=True, waiting_for="Meagan")}
   702          data = {"rows": {"A1": {"status": "pass", "reason": "the file exists"}}}
   703          c = astra.compare(res, data, self.rows()[:1])
   704          self.assertEqual(c["unexplained"], [])
   705          self.assertIn("Meagan", c["differences"][0]["why_code"])
   706  
   707      def test_a_code_gate_zero_is_explained_by_the_gate(self):
   708          res = {"A1": rec(False, 0, would_pass_without_code_gate=True, code_gate={"ok": False, "reason": "no Sol review record for A1"}, blocker="CODE gate: x")}
   709          data = {"rows": {"A1": {"status": "pass", "reason": "r"}}}
   710          c = astra.compare(res, data, self.rows()[:1])

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'HG9|tracked|independent|no_change|escalation|authentic|forg' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/findings.jsonl:32:{"fix":"The test now appends the forged row to the approvals file, adds a positive control (the other digest is unapproved first) and runs `authorize` with consume and `run_action --execute`. The store's id check ignores the duplicate row, so the refusal comes from \"no person has approved\".","id":"P02-W8","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed"
08-audit/findings.jsonl:39:{"fix":"Approval path is real now (B2). I did not approve anything. Hooks: transcripts were retried this run: `ip_blocked` 3, `skipped_after_block` 56, so no spoken openers. No hook was invented.","id":"P03-B5","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"tracked","title":"C1 incomplete: 20 proposed creators, 81 of 100 hooks","tracked_by":["C1"],"verdict":"
08-audit/findings.jsonl:40:{"fix":"Content fixes applied: no padded AEO items, short idea entries, shortfall note, honest opener labels, measured baselines. The panel was not re-run: `engine judge asset --type digest` refuses (\"digest has only 0 active family(ies)\"; `judge status` shows digest calibration not eligible), which is P10 ","id":"P03-B6","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md
08-audit/findings.jsonl:60:{"fix":"The panel is P10 (`engine judge asset`). The scripts changed, so any earlier panel hash is void. I did not run or fake a panel. C2's panel clause stays blocked until P10 runs it on the final bytes (hashes in `week/scripts.json` and `manifest.json`). Fix loop cluster 2: scripts left frozen on purpose","id":"P04-B7","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md",
08-audit/findings.jsonl:95:{"fix":"`captions.vtt` is read and compared with the cues; the schedule is checked against the cues; rendered frames are read by OCR (`captions.ocr`) at the middle of each chunk and just after each arrival. Offset is measured against the independent re-transcription and an independent loudness onset check.","id":"P06-W4","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","s
08-audit/findings.jsonl:252:{"file":"08-audit/checks/HG9.py","finding_ids":["R150","R509"],"fix":"Support is built, the records are not: `findings.confirmation()` reads `08-audit/reviews/confirm/Pnn-confirm.json` (a file-hash manifest plus a read-only gpt-6.1-sol transcript that prints `manifest@<16 hex>` and ends VERDICT: CLEAN), enforces that every listed file still hashes as recorded, and `co","id":"P13-HGb-9.3","package"
08-audit/findings.jsonl:259:{"file":"08-audit/checks/A1.py","finding_ids":["R234","R591"],"fix":"The check copies the golden project to a temp dir, renders it with hyperframes@0.9.70 and runs 'hyperframes diff' against golden.mp4 there, requiring exit 0, pass true and ssim frames > 0. Doctor's own golden record must also be status ok with integer frames > 0. The model hash and the tool probes from R591 are covered in A1-1 an
08-audit/findings.jsonl:281:{"file":"08-audit/checks/B1.py","finding_ids":["R246","R601"],"fix":"runner_env needs ok is True, survive_clean_env == [] and checked_names > 0. New independent part: envsafe.clean_env over 28 planted publish/mail/client-write/billed-model names (none survive), and ctx._env() for children holds none of them. The ctx cache lasts one verify run, so the 'cached summary' half is false.","id":"P13-B1-r
08-audit/findings.jsonl:282:{"file":"08-audit/checks/B1.py","finding_ids":["R423","R602","R247"],"fix":"os.walk over the whole engine root (skipping only 07-outputs, 08-audit, 01-plan, data, vendored dirs and tests). Covers py/sh/js/ts/html/env/txt/json/yaml and shebang files. New patterns: social publish APIs (Graph/Threads/TikTok/YouTube/LinkedIn/X/Bluesky, media_publish), publish scopes, mail send (smtplib, sendmail, Send
08-audit/findings.jsonl:295:{"file":"08-audit/checks/B3.py","finding_ids":["R252"],"fix":"identity.load(ctx.root) must succeed (it rejects IDs shared with bots), and at least one human must have a carrier ID. Planted bot, unknown ID, typed name, screenshot, edited, journal-carrier and forged-ledger approvals must all be refused, with zero approve rows. The control: a real human reply records and authorizes.","id":"P13-B3-pla
08-audit/findings.jsonl:301:{"file":"08-audit/checks/B5.py","finding_ids":["R431"],"fix":"Runs `audit verify --both` (exit 0, ok) and recomputes data/_rehearsal/audit.jsonl independently.","id":"P13-B5-rehearsal","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"fixed","title":"rehearsal audit chain never verified","verdict":"Real"}
08-audit/findings.jsonl:358:{"file":"08-audit/checks/D6.py","finding_ids":["R274","R632"],"fix":"Requires video_sha256 == final sha, fps 2, unmasked_hits 0, frames_expected >= count recomputed from ffprobe, ocr_frames >= frames_expected, pending_masks an empty list. jev_ok is still the recorded Jev scan (bound to the bytes); the check's own 2 fps OCR (D6-4) is the independent half.","id":"P13-D6-3","package":"P13","severity"
08-audit/findings.jsonl:412:{"file":"08-audit/checks/F1.py","finding_ids":["R105","R485"],"fix":"checklib.panel_part authenticates each pack from bytes (ledger, key commitment, ballots) and, with examples=, requires the newest pack whose candidate digest equals the asset's current bytes to pass.","id":"P13-F1-panel","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks
08-audit/findings.jsonl:439:{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, con
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:485:{"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the
08-audit/findings.jsonl:488:{"file":"08-audit/checks/HG9.py","finding_ids":["R148"],"fix":"compile_findings counts every BLOCK/WARN/NIT bullet in the Sol final answer and adds an open '-unaccounted-' row for each one that has no fixes row (findings.py compile_findings, the _unaccounted calls). A missing fixes file therefore yields open BLOCKs.","id":"P13-HGb-9.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/r
08-audit/findings.jsonl:489:{"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed finding
08-audit/findings.jsonl:490:{"file":"08-audit/checks/HG9.py","finding_ids":["R334","R698"],"fix":"The review package set must now equal P01..P12 exactly. Each row must carry model_ok, read_only, exit 0 and final_answer (which compile_findings re-derives from the transcript) as well as complete and a matching transcript hash. R334's source-digest half is open in 9.3.","id":"P13-HGb-9.4","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:491:{"file":"08-audit/checks/HG9.py","finding_ids":["R333"],"fix":"runner.held_tracked (runner.py:131) counts a tracked BLOCK as open unless every row it names passed in this run, and score() fails the run on open BLOCKs. This is the documented tracked state in findings.py; HG9 also checks the named rows exist.","id":"P13-HGb-9.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/tr
08-audit/findings.jsonl:492:{"file":"08-audit/checks/HG9.py","finding_ids":["R519"],"fix":"A new part fails any finding row, compiled or on disk, whose severity is not exactly BLOCK/WARN/NIT or whose status is not one of fixed/false/tracked/open/partial/no_change_needed.","id":"P13-HGb-9.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Unknow
08-audit/findings.jsonl:493:{"file":"08-audit/checks/HG9.py","finding_ids":["R151","R335","R520","R699"],"fix":"codegate.check_record now runs on the union of the RUBRIC.md IDs, every <ID>.py in 08-audit/checks and the loaded rows, I4 and HG9 included. Every rubric ID must also have a check file on disk.","id":"P13-HGb-9.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-aud
08-audit/findings.jsonl:494:{"file":"08-audit/checks/HG9.py","finding_ids":["R514"],"fix":"For each record with verdict clean, the Sol final answer (findings.final_answer) is parsed. A '- BLOCK' bullet there fails the part. No current record trips it.","id":"P13-HGb-9.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"A clean per-check record w
08-audit/findings.jsonl:495:{"file":"08-audit/checks/HG9.py","finding_ids":["R152"],"fix":"The rubric says a HUMAN row passes once a valid signed record exists. checklib.human requires decisions state 'recorded' (the Slack-thread check in decisions.py), not a bare ledger row.","id":"P13-HGb-9.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"HUMAN hal
08-audit/findings.jsonl:514:{"file":"08-audit/checks/I1.py","finding_ids":["R165","R344","R707"],"fix":"The seal part runs core.ledger_verify (hash chain), needs a lock for every expected judge before the open seq, honours narrow events, and needs at least 1 pack. A plaintext key file under pack/ fails the lint part.","id":"P13-I1-seal-order","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/ro
08-audit/findings.jsonl:570:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R734","R375","R191"],"fix":"Sol's output must name the file (or a core member), each listed finding must be closed and name the file, and no open BLOCK finding naming the file may remain; tests updated and pass.","id":"P13-CG-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/c
08-audit/findings.jsonl:571:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R733"],"fix":"codegate._authenticate_session checks the transcript's session id against ~/.codex/sessions (override ZS_CODEX_SESSIONS): the stored session ran gpt-6.1-sol read-only, completed, and its final message equals the transcript's final message. A store or rollout inside the audited repo is refused (_inside). Test: test_a_session_st
08-audit/findings.jsonl:585:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R578"],"fix":"record() refuses unless channel == CHANNEL and a logged card row has that channel and thread_ts. Test: reply outside a logged card thread is refused. The forgeries test now asserts that no 'recorded' rows exist.","id":"P13-dec-channel","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deep
08-audit/findings.jsonl:590:{"file":"03-pipelines/verify/findings.py","finding_ids":["R393","R217","R572"],"fix":"compile_findings reconciles Sol bullet counts per severity (sol_counts) against the fixes rows. Each shortfall becomes an open row {pk}-{S}-unaccounted-{k}. It counts per severity because P09/P12 number rows across severities. Test: Sol BLOCK with no fixes row is open. Real compile: no unaccounted rows. Note: fin
08-audit/findings.jsonl:591:{"file":"03-pipelines/verify/findings.py","finding_ids":["R395"],"fix":"runner.held_tracked counts a tracked BLOCK as open unless every tracked_by row passed. A TRACKED id missing from the compile becomes an open BLOCK.","id":"P13-find-tracked","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A tracked BLOCK counted 
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares
08-audit/findings.jsonl:605:{"file":"03-pipelines/verify/runner.py","finding_ids":["R750"],"fix":"New runner.human_records_pending: a HUMAN row whose records are in decisions.RECORDS (D8, G1, H2, I3, HG9) is forced to waiting, 0 points, unless decisions.status re-verified every one on Slack (state recorded). B3, D6 and E2 carry their record in another pipeline's ledger and stay checked by their own checks through checklib.hu
08-audit/findings.jsonl:607:{"file":"03-pipelines/verify/runner.py","finding_ids":["R752"],"fix":"run_all already rebuilds with findings.compile_findings(root) from the review files; a missing or incomplete package review makes hard gate HG9 red (HG9.py review-completeness part), which fails the run.","id":"P13-B2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","statu
08-audit/findings.jsonl:619:{"file":"03-pipelines/verify/runner.py","fix":"ASTRA_MANDATORY: scorecard exists, not stale, 8 sections independent, judgment given, gap, differences explained, no code pass over Astra fail, total equals sum; any one failing fails the run.","id":"P13S-B2","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Acceptance n
08-audit/findings.jsonl:620:{"file":"03-pipelines/verify/codegate.py","fix":"Session authenticated against the Codex session store (id, model, read-only, completed, final message equal).","id":"P13S-B3","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reviewer identity from editable transcript text","verdict":"Real"}
08-audit/findings.jsonl:621:{"file":"03-pipelines/verify/codegate.py","fix":"confirm_transcript is required: a Sol session whose final message names the token of the final bytes and ends VERDICT: CLEAN.","id":"P13S-B4","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"fixed-after-escalation skips the exact-byte token","verdict":"Real"}
08-audit/findings.jsonl:622:{"file":"08-audit/checks/HG9.py","fix":"Real, not closable here: the reviewed-file manifests must come from the P01-P12 reviews made at the time; writing them now would be a made-up binding. Stays open as P13-HGb-9.3.","id":"P13S-B5","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"open","title":"P01-P12 reviews have no reviewed-so
08-audit/findings.jsonl:626:{"file":"03-pipelines/verify/checklib.py","fix":"_judge_from_ballot validates six dimensions, bounds, forced ranking and citations; pack authenticated by ledger.","id":"P13S-B9","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Ballot recomputation skips schema","verdict":"Real"}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py 08-audit/reviews/P13-fixes.md 1 50' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  # P13 round fixes
     2  
     3  Rows here update findings of this build's own review rounds (P13), which live in `08-audit/findings.jsonl`. A row replaces the status, verdict and fix of the ledger finding with the same id (`03-pipelines/verify/findings.py`, `ROUND_FIXES`). Nothing here edits the ledger by hand: `bin/engine verify findings --compile` writes it.
     4  
     5  ## BLOCK
     6  
     7  | # | finding | verdict | fix |
     8  |---|---|---|---|
     9  | HGb-8.1 | No rebuild from an empty O/ | REAL | `08-audit/checks/HG8.py` `empty_o_rebuild` runs two isolated copies of the engine tree in a temp folder (the real outputs are never touched). Copy A has no calendar, calendar page, manifest or review page and no audit folder: `plan build --no-themes` must exit 0 and rebuild a calendar equal to the real one in every non-model field plus the weeks summary. Copy B has a completely empty O/: `verify index` must exit 1, write a manifest of 0 files and a review page and say ok false (an empty tree does not verify, and nothing crashes or reads an old file). Copy C has only the manifest and review page deleted: `verify index` rebuilds the same file list (path, SHA-256, bytes) and the same outputs digest as the real O/. What cannot be rebuilt is the source evidence (renders, model answers, Higgsfield clips, Slack replies): the rubric asks that verify rebuilds the scores and derived outputs from empty, and every score is rebuilt by `verify` from the inputs, so a rebuild of the inputs themselves is not part of HG8. Proof is the HG8 record, parts `an isolated copy with the derived outputs deleted`, `an isolated copy whose O/ is completely empty` and `with only the manifest and review page deleted`, in `FIXLOOP.md`. |
    10  | K1-1 | receipt path hardcoded to acceptance-01 and lives inside ephemeral A/ | REAL | `03-pipelines/verify/ctx.py`: `Shared(root, run_id, acceptance)` takes the run name and `ctx.A` and `ctx.O` are `08-audit/<name>` and `07-outputs/<name>` (the name is a lower-case slug, anything else raises). `runner.paths`, `runner.clear_outputs` and `runner.run_all(name=)` use it, and `engine verify --run NAME` passes the name (a name other than acceptance-01 must be an existing folder under 08-audit or 07-outputs). The pilot record is persistent: `clear_outputs` removes only `checks/*.json`, score, scorecard, review and manifest, so `A/openmausbot/receipts/` (the rubric's proof path) survives every run; HG8's empty-audit-folder rebuild runs in an isolated copy and never touches it. Tests: `RunNameTests` in `verify/tests/test_verify.py` (A and O from the name, bad names refused, clear keeps `openmausbot/` and leaves another run alone). Checks that name `acceptance-01` in their own text still do; K1 reads `ctx.A`. |
    11  | J1-7 | a fabricated sent=true receipt is not read back from Slack | REAL | `03-pipelines/ops/slack_read.py` and `bin/engine ops readback`: reads #agent-alerts with `conversations.history` (GET, read only, bot token from ZS Vault in a subprocess, never printed) and compares each sent receipt's ts and line with Slack's text. `J1.py` runs it as a part. Tests: `TestSlackReadback` (6). Live: 7 of 7 receipts found in Slack. |
    12  | K1-13 | analytics off and 'Ask every time' never read from the pilot's settings; serve flag regex false-fails --no-tunnel | REAL (partly) | 'Ask every time' is read from bots.json and the serve regex rejects only enabling flags (earlier round). Analytics off stays a named gap: PostHog is client side in the web UI and its opt-out is in the browser, so no byte on the server proves it; `pilot.py check` prints the gap and PILOT.md note 5 records it. Not provable here. |
    13  | HGb-9.3 | Package reviews are not bound to the current engine and gate file bytes | REAL, open | Support is built, the records are not: `findings.confirmation()` reads `08-audit/reviews/confirm/Pnn-confirm.json` (a file-hash manifest plus a read-only gpt-6.1-sol transcript that prints `manifest@<16 hex>` and ends VERDICT: CLEAN), enforces that every listed file still hashes as recorded, and `compile_findings` turns a present but failing record into an open BLOCK `Pnn-confirm-invalid`. This row and P13-find-source-binding close only when all twelve packages have a valid record (the compile refuses a fixed status before that). Past manifests are not invented. Owner of the records: cluster 6 (`findings.manifest_for(root, rels)` gives the manifest and token to put in the reviewer prompt). |
    14  | find-source-binding | Review records are not bound to the reviewed file hashes or commit | REAL, open | Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's. |
    15  
    16  ## WARN
    17  
    18  | # | finding | verdict | fix |
    19  |---|---|---|---|
    20  | run-hg8-empty | HG8 does not rebuild from an empty O/ | REAL | Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record). |

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'ROOT|HG9|run_all|CODE|findings' 03-pipelines/verify/tests/test_decision_ticks.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep '\"status\":\"(no_change_needed|closed-after-escalation)\"|\"status\": \"(no_change_needed|closed-after-escalation)\"' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
 succeeded in 0ms:
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py --grep 'compile|ledger|P13|hand.edit|round|self|source of truth' 08-audit/findings.jsonl 08-audit/reviews/P13-fixes.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/findings.jsonl:11:{"fix":"New `spend.package` field (schema and `data/schema.json` regenerated). Usage comes from `budget.package_credits(package)` in the ledger; credit spend without a package id is refused. `package_credits_used` parameter removed. Rehearsal spend rows now count in `totals()` too (a rehearsal render spends","id":"P01-W2","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","
08-audit/findings.jsonl:17:{"fix":"`core._evaluate` checks recorded decision is `approve`, expiry present and inside the window, and audit verb and expiry match. `ledger.cross_check` names verb mismatch, missing expiry and root-status mismatch. Live verifier requires the reply text `approve <short>`.","id":"P02-B1","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-1 core
08-audit/findings.jsonl:25:{"fix":"A replayed reject or revoke returns `replayed: True` with no side effect. An approve older than a recorded reject or revoke is refused.","id":"P02-W1","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-1 ledger.py:269 replayed revoke or reject","verdict":"Real"}
08-audit/findings.jsonl:58:{"fix":"A blocked or unresolved idea gate sends the plan back once, then stops the week. If no variant survives, one second round runs with the reasons (`hooks.feedback_for`); if that fails the planner's seed gets the same filters and gates, and the day fails if the seed fails. A Jev outage stops the week b","id":"P04-B5","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md",
08-audit/findings.jsonl:85:{"fix":"the pack file is ignored. New `qc/tick.py::verify_tick(final, store, people, rehearsal=)` counts only a gate-ledger approval of the exact final bytes: registered request listing the video sha256, no newer registration for the target, a `slack_thread` card, a current approve row from an allowed perso","id":"P06-B2","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:86:{"fix":"scan at 2 fps plus a dense 10 fps pass (`DENSE_FPS`) around every mask; masks grow until the dense frames on both edges are clean (`mask_loop`). The seeded secret test asserts mask coverage over the whole planted span and checks the dense frames.","id":"P06-B3","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`sensitive.py:140` masks cov
08-audit/findings.jsonl:97:{"fix":"the measurement takes the white and the violet (#847dff) pixels separately, each at its own luminance (5th percentile foreground) against the 95th-percentile background. The scrim in `render.py` (`SCRIM`) was darkened so violet reaches 4.5:1.","id":"P06-W6","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`pixels.py:79` contrast assumed w
08-audit/findings.jsonl:113:{"fix":"`reserve` books the probed credits through `spend.gate` (`job_id=reserve-<intent_id>`) before `create`. On the id, `bind_ledger` supersedes the reservation with the real row `higgsfield:<job id>` (`store.correct`). Package and weekly caps are checked at reservation, so a refusal happens before any j","id":"P07-B2","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:124:{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","sta
08-audit/findings.jsonl:128:{"fix":"The stale `blind/still/verdicts.json` no longer exists (folder empty), so nothing stale stands in for a panel. The panel itself is not run: `engine judge asset --type still` needs a matched comparison carousel that a producer supplies (`judge matched` writes only text comparisons), and the script an","id":"P07-W10","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:140:{"fix":"`scene_hash` includes hook media bytes and `render_deps_hash` (font bytes, template, renderer, encode recipe). `bed_recipe` hashes `music.py` plus the exact length.","id":"P08-W2","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`plan.py:173` Scene hashes omitted fonts and renderer; audio cache keyed by rounded length.","verdict":"Real."}
08-audit/findings.jsonl:149:{"fix":"`sendflow.run` holds `store.writer_lock()` around reconcile, guard, `actions.run` and the record. New `receipt_sends`, `sent_rows`, `reconcile` rebuild missing sent rows from `send.receipt` audit rows (digest, approval_id). Cold DNS preflight runs before the lock","id":"P09-B2","package":"P09","severity":"BLOCK","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Guard check
08-audit/findings.jsonl:164:{"fix":"`open_key` verifies the sealed roster first. It needs a lock for every sealed judge, or a narrow event with a valid MAC (HMAC under the escrow secret; `ledger.jsonl` rows for lock, narrow and open carry `_event_mac`). An empty expected list with no locks leaves the key sealed. It checks lock MACs, b","id":"P10-B2","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:248:{"file":"08-audit/checks/HG8.py","finding_ids":["R147","R508"],"fix":"`08-audit/checks/HG8.py` `empty_o_rebuild` runs two isolated copies of the engine tree in a temp folder (the real outputs are never touched). Copy A has no calendar, calendar page, manifest or review page and no audit folder: `plan build --no-themes` must exit 0 and rebuild a calendar equal to the r","id":"P13-HGb-8.1","package"
08-audit/findings.jsonl:249:{"file":"08-audit/checks/K1.py","finding_ids":["R364"],"fix":"`03-pipelines/verify/ctx.py`: `Shared(root, run_id, acceptance)` takes the run name and `ctx.A` and `ctx.O` are `08-audit/<name>` and `07-outputs/<name>` (the name is a lower-case slug, anything else raises). `runner.paths`, `runner.clear_outputs` and `runner.run_all(name=)` use it, and `engine veri","id":"P13-K1-1","package":"P13","sev
08-audit/findings.jsonl:250:{"file":"08-audit/checks/J1.py","finding_ids":["R179"],"fix":"`03-pipelines/ops/slack_read.py` and `bin/engine ops readback`: reads #agent-alerts with `conversations.history` (GET, read only, bot token from ZS Vault in a subprocess, never printed) and compares each sent receipt's ts and line with Slack's text. `J1.py` runs it as a part. Tests: `TestSlackReadba","id":"P13-J1-7","package":"P13","sev
08-audit/findings.jsonl:251:{"file":"08-audit/checks/K1.py","finding_ids":["R731","R362"],"fix":"'Ask every time' is read from bots.json and the serve regex rejects only enabling flags (earlier round). Analytics off stays a named gap: PostHog is client side in the web UI and its opt-out is in the browser, so no byte on the server proves it; `pilot.py check` prints the gap and PILOT.md note 5 re","id":"P13-K1-13","package":"P
08-audit/findings.jsonl:252:{"file":"08-audit/checks/HG9.py","finding_ids":["R150","R509"],"fix":"Support is built, the records are not: `findings.confirmation()` reads `08-audit/reviews/confirm/Pnn-confirm.json` (a file-hash manifest plus a read-only gpt-6.1-sol transcript that prints `manifest@<16 hex>` and ends VERDICT: CLEAN), enforces that every listed file still hashes as recorded, and `co","id":"P13-HGb-9.3","package"
08-audit/findings.jsonl:253:{"file":"03-pipelines/verify/findings.py","finding_ids":["R573"],"fix":"Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's.","id":"P13-find-source-binding","package":"P13","severity":"
08-audit/findings.jsonl:254:{"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record).","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 does not rebuild the outputs from empty","verdict":"REAL"}
08-audit/findings.jsonl:255:{"file":"08-audit/checks/A1.py","finding_ids":["R001","R411","R233","R590"],"fix":"Every pinned tool (hyperframes via npx@0.9.70, ffmpeg, ffprobe, higgsfield, claude, codex, agy) is now run directly; whisper-cli is read from its realpath. Both doctor's installed value and the probed value must satisfy the lock pin under the lock's policy (claude/codex/agy are 'min' in the lock, so not strict equal
08-audit/findings.jsonl:256:{"file":"08-audit/checks/A1.py","finding_ids":["R238","R414"],"fix":"Each probe needs exit 0. Every version regex ends with a negative lookahead (?![\\w.\\-+]), so 9.0.2.1 or 9.0.2_1 no longer matches 9.0.2.","id":"P13-A1-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","t
08-audit/findings.jsonl:257:{"file":"08-audit/checks/A1.py","finding_ids":["R232"],"fix":"The check finds the large-v3-turbo entry safely and accepts '-' or '_'. It globs the model file on disk, then re-hashes it and checks its size against the lock's sha256 and byte count.","id":"P13-A1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":"Whisper mo
08-audit/findings.jsonl:258:{"file":"08-audit/checks/A1.py","finding_ids":["R413"],"fix":"The check now requires a named 'tone-map' check in doctor's checks with answer yes or no that equals tone_map_supported. It also runs both HDR-to-SDR ffmpeg chains here and requires the same answer.","id":"P13-A1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","ti
08-audit/findings.jsonl:259:{"file":"08-audit/checks/A1.py","finding_ids":["R234","R591"],"fix":"The check copies the golden project to a temp dir, renders it with hyperframes@0.9.70 and runs 'hyperframes diff' against golden.mp4 there, requiring exit 0, pass true and ssim frames > 0. Doctor's own golden record must also be status ok with integer frames > 0. The model hash and the tool probes from R591 are covered in A1-1 an
08-audit/findings.jsonl:260:{"file":"08-audit/checks/A2.py","finding_ids":["R002","R227","R404","R585"],"fix":"The check copies every live and _rehearsal JSONL into a temp root with no SQLite and runs 'engine --root <tmp> db rebuild'. It then queries the new SQLite for live and rehearsal counts per table and compares them with counts parsed and schema-validated here from the raw bytes, with torn tails detected. The real-tree
08-audit/findings.jsonl:261:{"file":"08-audit/checks/A2.py","finding_ids":["R003","R004"],"fix":"Rows are now read back from the file bytes. The check needs the exact set of 100 worker/sequence handles with unique ids, plus no bad line and no torn tail. The shared-key workers now write valid creators rows, every exit code must be 0, and each of the 10 shared keys must appear exactly once on disk.","id":"P13-A2-2","package":"
08-audit/findings.jsonl:262:{"file":"08-audit/checks/A2.py","finding_ids":["R005","R229","R588"],"fix":"The key is now repeated through two fresh Store instances. The check re-reads creators.jsonl and requires exactly one line with that idempotency_key.","id":"P13-A2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit
08-audit/findings.jsonl:263:{"file":"08-audit/checks/A2.py","finding_ids":["R589"],"fix":"Exactly one quarantine record must hold the planted 'torn-row' bytes (raw_b64 decoded). The live file must no longer contain them and must end with a newline. Live rows must be the prior count + 1, with the new row last.","id":"P13-A2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-A.md","s
08-audit/findings.jsonl:264:{"file":"08-audit/checks/A2.py","finding_ids":["R006","R228","R583"],"fix":"The check snapshots the live file bytes, appends a rehearsal row, and requires the live bytes unchanged. The 'reh' row must appear exactly once, flagged rehearsal, in _rehearsal/creators.jsonl, and that file may only have grown.","id":"P13-A2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcrip
08-audit/findings.jsonl:265:{"file":"08-audit/checks/A2.py","finding_ids":["R416"],"fix":"The check now requires rehearsal rows in the real data/_rehearsal (1080 today). The rebuilt SQLite must count live and rehearsal rows separately and match. A live line carrying the rehearsal flag counts as an invalid line.","id":"P13-A2-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-A.m
08-audit/findings.jsonl:266:{"file":"08-audit/checks/A2.py","finding_ids":["R007","R237","R415","R584"],"fix":"The probe now accepts only schema.ValidationError that names source_url, with the file bytes unchanged; any other exception fails. A new part requires every SPEC table's schema to refuse {}. Not changed: R237's 'internal_rehearsal' row label is a package label (SPEC section 2), not a row field. R584's 'returns writt
08-audit/findings.jsonl:267:{"file":"08-audit/checks/A3.py","finding_ids":["R008","R403","R225","R597"],"fix":"Run folders are now listed from the tree: every top-level folder under O plus every v<N> folder. A folder that only holds v<N> folders counts as a container. Each run folder must have manifest.json (11 of 11 today). The >=8 and >100 minimums are gone (see A3-2), and so is the 40-manifest cap (see A3-5).","id":"P13-A
08-audit/findings.jsonl:268:{"file":"08-audit/checks/A3.py","finding_ids":["R009"],"fix":"Both minimums are removed. The check now needs at least one run folder, every run folder covered, and every listed file re-hashed.","id":"P13-A3-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"Arbitrary minimums (>=8 manifests, >100 re-hashed files) not in the ru
08-audit/findings.jsonl:269:{"file":"08-audit/checks/A3.py","finding_ids":["R596","R410","R236"],"fix":"run_id and pipeline must be non-empty strings. inputs, outputs, models and higgsfield must be lists, with outputs non-empty. prompt_versions and tools must be dict or list, and ai_generated a bool. The rights block needs a non-empty inputs list and non-empty source, licence, scope and ai_disclosure. content_digest is recom
08-audit/findings.jsonl:270:{"file":"08-audit/checks/A3.py","finding_ids":["R587","R226"],"fix":"Paths now resolve only as manifest.parent/path, and absolute paths are refused. asset_id entries resolve through assets/INDEX.json, and the index sha must match. A non-dict entry, a missing sha256 or a missing file on either side is an error. A3 now fails on the real tree: intel/inputs/watchlist.json and learning/spotcheck.json d
08-audit/findings.jsonl:271:{"file":"08-audit/checks/A3.py","finding_ids":["R010","R409"],"fix":"engine manifest verify now runs on every manifest, and every failure is collected with its problems taken from the JSON report.","id":"P13-A3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"engine ma
08-audit/findings.jsonl:272:{"file":"08-audit/checks/A3.py","finding_ids":["R012","R224","R586","R417"],"fix":"The pack is mirrored at the same relative depth in a temp root: the smallest in-pack output is copied and every other listed file is a symlink. The unchanged copy must pass verify. After one byte is appended, verify must fail with exactly one problem: a 'sha256 mismatch' whose path equals the victim. An empty manife
08-audit/findings.jsonl:273:{"file":"08-audit/checks/A3.py","finding_ids":["R011"],"fix":"Victims are now limited to relative output paths with no '..' that exist inside the pack. Every mirrored path and the resolved victim must stay inside the temp root and must not be a symlink before any write.","id":"P13-A3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","
08-audit/findings.jsonl:274:{"file":"08-audit/checks/A4.py","finding_ids":["R405","R013"],"fix":"The required paths are now parsed from the SPEC 9 code block: 65 paths, and placeholders such as motion/<block>/ reduce to their fixed parent. These paths are not required because they are runtime outputs: 07-outputs/* other than acceptance-01, data state files, and items marked '(ignored)'. Today that is 07-outputs/daily, digest
08-audit/findings.jsonl:275:{"file":"08-audit/checks/A4.py","finding_ids":["R014","R407"],"fix":"Every video and audio file under assets/generated and assets/audio, and every file under assets/stills, must resolve to an indexed path. This now fails on the real tree (needs: assets/INDEX.json: index or move assets/generated/p05-safe-zone-proof.mp4 and assets/generated/p05-daily-v1/footage/clip.mp4).","id":"P13-A4-2","package":
08-audit/findings.jsonl:276:{"file":"08-audit/checks/A4.py","finding_ids":["R015","R231","R592"],"fix":"Every INDEX entry needs a unique id, a path and a 64-hex sha256. Every indexed file must exist here and re-hash to its sha256. The engine report must also show missing == 0 and verified == the index length.","id":"P13-A4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-aud
08-audit/findings.jsonl:277:{"file":"08-audit/checks/A4.py","finding_ids":["R016","R406","R595"],"fix":"README.md must now reference assets/INDEX.json and contain every indexed asset's id and full sha256, as the rubric asks. It fails today (needs: README.md: list the 4 asset IDs with their SHA-256).","id":"P13-A4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/
08-audit/findings.jsonl:278:{"file":"08-audit/checks/A4.py","finding_ids":["R017","R412","R594","R235"],"fix":"The substring checks are gone. The .gitignore is copied into a temp git repo with core.excludesFile=/dev/null (git refuses paths under the real assets/ symlink). There, check-ignore -v must match data/engine.sqlite, assets/raw/..., assets/renders/... and anchors-private/... from .gitignore with a non-negated pattern
08-audit/findings.jsonl:279:{"file":"08-audit/checks/A4.py","finding_ids":["R018","R230","R408","R593"],"fix":"Tools and models must now be non-empty. STACK.md must name every lock tool in a row of a table with a Fallback column, and the fallback cell must be filled ('none' is allowed; TBD/TODO/empty are not). Each routing.json model key must have a ROUTING.md row whose Fallback cell equals its fallback list, or 'none' when 
08-audit/findings.jsonl:280:{"file":"08-audit/checks/B1.py","finding_ids":["R599"],"fix":"The scan part now needs rc 0, clean is True, hits == [], complete is True, files_scanned > 0 and cli_commands > 0. The verify run now fails B1 on the real hits (engine digest post, 03-pipelines/digest/cli.py:25).","id":"P13-B1-scan-hits","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-B.md","s
08-audit/findings.jsonl:281:{"file":"08-audit/checks/B1.py","finding_ids":["R246","R601"],"fix":"runner_env needs ok is True, survive_clean_env == [] and checked_names > 0. New independent part: envsafe.clean_env over 28 planted publish/mail/client-write/billed-model names (none survive), and ctx._env() for children holds none of them. The ctx cache lasts one verify run, so the 'cached summary' half is false.","id":"P13-B1-r
08-audit/findings.jsonl:282:{"file":"08-audit/checks/B1.py","finding_ids":["R423","R602","R247"],"fix":"os.walk over the whole engine root (skipping only 07-outputs, 08-audit, 01-plan, data, vendored dirs and tests). Covers py/sh/js/ts/html/env/txt/json/yaml and shebang files. New patterns: social publish APIs (Graph/Threads/TikTok/YouTube/LinkedIn/X/Bluesky, media_publish), publish scopes, mail send (smtplib, sendmail, Send
08-audit/findings.jsonl:283:{"file":"08-audit/checks/B1.py","finding_ids":["R609"],"fix":"An OSError or decode failure is listed and fails the part. Nothing is skipped silently.","id":"P13-B1-unreadable","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"unreadable files skipped silently in the regex pass","verdict":"Real"}
08-audit/findings.jsonl:284:{"file":"08-audit/checks/B1.py","finding_ids":["R249","R600","R248"],"fix":"Recursive --help walk to depth 3 that parses only positional sub-command sections (4-space names and {a,b} lines; options and the usage banner are ignored). It flags post/publish/tweet at any depth, write under approve and a top-level approve. Any help call with rc != 0 fails the part, and the top level must list at least 
08-audit/findings.jsonl:285:{"file":"08-audit/checks/B1.py","finding_ids":["R427"],"fix":"03-pipelines/gate/scan.py now parses each .py file (ast): a string that is only an argument of a `re` call, or any string in a test file (tests/, test_*.py, *_test.py, conftest.py), is data, not a send. Imports, attribute uses and calls are never inert, a planted `import` or call in a test file still hits, and an unparsable file falls b
08-audit/findings.jsonl:286:{"file":"08-audit/checks/B1.py","finding_ids":["R420"],"fix":"03-pipelines/_lib/envsafe.py clean_env (so tool_env) puts a directory of refusing shims (exit 77, nothing sent) first on a child's PATH for sendmail, mail, mailx, Mail, mutt, msmtp, ssmtp and postdrop; when the shim dir cannot be made safely it drops PATH directories that hold those binaries. The names live in gate/forbidden.json (mail_
08-audit/findings.jsonl:287:{"file":"08-audit/checks/B1.py","finding_ids":["R027","R432"],"fix":"uv writes only its own package cache (~/.cache/uv), not engine data or shipped output, and nothing under 07-outputs or data/. Moving it would mean changing checklib.pytest_part and bin/engine (not in scope), and a cold cache would download pytest on every run.","id":"P13-B1-uv-cache","package":"P13","severity":"NIT","source":"08-
08-audit/findings.jsonl:288:{"file":"08-audit/checks/B1.py","finding_ids":["R026"],"fix":"B1.py runs only gate scan and `<command> --help` (argparse exits before any handler runs) plus the b1 pytest suite in temp roots. The b1 tests are not part of this package.","id":"P13-B1-help-only","package":"P13","severity":"NIT","source":"08-audit/checks/reviews/transcripts/round1-B.md","status":"false","title":"B1 might run a command
08-audit/findings.jsonl:289:{"file":"08-audit/checks/B1.py","finding_ids":["R421"],"fix":"All five suites exist and pass in the verify runs: b1 28 tests (27 pass; the 1 failure is the real digest post hit), b2 18, b3 55, b4 25, b5 31.","id":"P13-B1-suites-missing","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"false","title":"gate-tests suites b1-b5 do not exis
08-audit/findings.jsonl:290:{"file":"08-audit/checks/B2.py","finding_ids":["R241","R424","R605"],"fix":"Recipients now start non-empty. Added mutations for window end, window start, a changed recipient, an added recipient and a cover byte (written, then restored), 14 in total. Verify: 14 of 14 change the digest.","id":"P13-B2-mutations","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-ca
08-audit/findings.jsonl:291:{"file":"08-audit/checks/B2.py","finding_ids":["R428"],"fix":"In a temp root, the stored approval digest must equal the full 64-hex digest, and the card must show `approve <12 hex>` and not the full digest.","id":"P13-B2-stored-digest","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"fixed","title":"stored approval digest and review car
08-audit/findings.jsonl:292:{"file":"08-audit/checks/B2.py","finding_ids":["R245","R606","R024"],"fix":"Direct probes in a temp GateCase. v1 must be allowed first (no vacuous pass). After v2 is registered, v2 and v1 are refused and a late v1 approve is refused. First handoff gives one receipt, the second is refused as consumed, and handoff sink writes == 1. All pass in verify.","id":"P13-B2-v1-on-v2-dup","package":"P13","sev
08-audit/findings.jsonl:293:{"file":"08-audit/checks/B3.py","finding_ids":["R019","R239","R418","R598"],"fix":"A wait now clears only when an approval passes every check. The chain is followed to the current row, which must be active or consumed. The approver must be allowlisted for the gate and surface. The carrier must be enabled in people.json and proven open. The registered envelope must hash to the digest. Every file sh
08-audit/findings.jsonl:294:{"file":"08-audit/checks/B3.py","finding_ids":["R240","R419","R603"],"fix":"carriers is normalised (dict or list), and probed_at must be an ISO time. Every carrier people.json enables must be in the proven-open set, and at least one must be enabled. With no carrier open, the gate must enable none and the decision must say closed.","id":"P13-B3-carrier-consistency","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:295:{"file":"08-audit/checks/B3.py","finding_ids":["R252"],"fix":"identity.load(ctx.root) must succeed (it rejects IDs shared with bots), and at least one human must have a carrier ID. Planted bot, unknown ID, typed name, screenshot, edited, journal-carrier and forged-ledger approvals must all be refused, with zero approve rows. The control: a real human reply records and authorizes.","id":"P13-B3-pla
08-audit/findings.jsonl:296:{"file":"08-audit/checks/B3.py","finding_ids":["R025","R610"],"fix":"If slack_thread is open, the check re-reads the probe thread (read-only carriers.slack_replies). The bot reply must be present, must be refused by identity.classify, and its user and bot_id must be in the bots lists. A failed read fails the part. It does not post a new probe, because that would post to Slack.","id":"P13-B3-live-p
08-audit/findings.jsonl:297:{"file":"08-audit/checks/B3.py","finding_ids":["R022"],"fix":"08-audit/gate-tests/b3/test_b3_carrier_result.py: the Plane comment state and people.json expectations come from identity.carrier_status(people, ...) and the probe result for each carrier, not from literals. 55 passed in gate-tests/b3.","id":"P13-B3-hardcoded-test","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/tran
08-audit/findings.jsonl:298:{"file":"08-audit/checks/B4.py","finding_ids":["R244","R425","R607"],"fix":"Word grep removed. Direct probes in temp GateCase roots: after expiry refused with 'expired'; second use refused as consumed; revoke recorded and then refused as revoked; wrong destination refused while the own destination is allowed. 8 processes race _worker.py with execute: exactly 1 allowed, 1 receipt, 1 sink write and 
08-audit/findings.jsonl:299:{"file":"08-audit/checks/B4.py","finding_ids":["R021","R251","R429","R611"],"fix":"Substring check removed. identity.ttl_hours({policy:{}}) == 72 and identity.ttl_hours(identity.load(root)) == 72, with people.json policy.approval_ttl_hours read strictly. A minted approval must have expires_at - approved_at == 72 h, must authorize at 71 h and must be refused after expiry.","id":"P13-B4-ttl-substrin
08-audit/findings.jsonl:300:{"file":"08-audit/checks/B5.py","finding_ids":["R243","R608","R430","R612","R023"],"fix":"B5 recomputes both chains from raw bytes: canonical-JSON sha256, prev_hash links from the genesis '0'*64, no blank or unterminated line. The CLI must agree on chain_ok, row count and head_hash. Plants on a temp copy: edits at the first, middle and last row, a deleted row, and a row re-hashed alone (break at t
08-audit/findings.jsonl:301:{"file":"08-audit/checks/B5.py","finding_ids":["R431"],"fix":"Runs `audit verify --both` (exit 0, ok) and recomputes data/_rehearsal/audit.jsonl independently.","id":"P13-B5-rehearsal","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"fixed","title":"rehearsal audit chain never verified","verdict":"Real"}
08-audit/findings.jsonl:302:{"file":"08-audit/checks/B5.py","finding_ids":["R250","R422","R020"],"fix":"Copies all of data/ except sqlite files, the writer lock and _quarantine, so cross_check sees approvals and sinks. The untouched copy must verify with exit 0. Byte-level split, so blank lines are failures and do not shift rows. A missing file reads as an empty chain (the live part then fails on 0 rows). Any exception fails
08-audit/findings.jsonl:303:{"file":"08-audit/checks/B5.py","finding_ids":["R242","R426","R604"],"fix":"In a temp root with the real budget.json and people.json: `gate spend --vendor deepseek --unit usd --amount 1000 --execute` must exit nonzero with allowed False and needs_approval False (refused on the cap before any approval). It must write no spend rows, no sink files and no receipts, and exactly one refused spend.decisi
08-audit/findings.jsonl:304:{"file":"08-audit/checks/C1.py","finding_ids":["R028","R445"],"fix":"CLASSES is now exactly the 8 classes (same set as intel.rules.HOOK_TYPES / script.hooks.HOOK_TYPES).","id":"P13-C1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Hook class set has 10 values (list, 
08-audit/findings.jsonl:305:{"file":"08-audit/checks/C1.py","finding_ids":["R029"],"fix":"my_tier dedupes peers by normalized URL before the pool and median; a planted fake (one peer listed 6 times) must read unavailable.","id":"P13-C1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Duplicate peer uploads count as separate peers in the outlier median"
08-audit/findings.jsonl:306:{"file":"08-audit/checks/C1.py","finding_ids":["R613","R030","R440"],"fix":"Superseded store rows are dropped, only rows with an origin other than 'ours' plus observation hooks count, and each counted hook needs an https source, a rights_note and a non-banned host; real data now counts 81 (the row fails honestly).","id":"P13-C1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/review
08-audit/findings.jsonl:307:{"file":"08-audit/checks/C1.py","finding_ids":["R614","R031","R258"],"fix":"Outliers are counted by distinct normalized source_url; R258's store-hook sourcing and 'ours' points are covered by C1-3.","id":"P13-C1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/au
08-audit/findings.jsonl:308:{"file":"08-audit/checks/C1.py","finding_ids":["R617","R032","R444"],"fix":"Families use anchored hostnames (youtube.com/youtu.be, suggestqueries.google.com, hn.algolia.com/news.ycombinator.com); web-feed counts only hosts with an HTTP 200 capture in inputs/source-captures.json; our own site does not count.","id":"P13-C1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/trans
08-audit/findings.jsonl:309:{"file":"08-audit/checks/C1.py","finding_ids":["R267"],"fix":"BANNED is an anchored case-insensitive regex over parsed hosts covering tiktok.com, instagram.com and instagr.am (observations, store hooks and scan rows); zerosumsolutions.com is excluded from source types; classes fixed in C1-1.","id":"P13-C1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carb
08-audit/findings.jsonl:310:{"file":"08-audit/checks/C1.py","finding_ids":["R615","R033","R255","R434"],"fix":"The part now needs 20+ distinct watchlist channel IDs that also appear as channel_id on scan rows (off-list scanned IDs are reported).","id":"P13-C1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/re
08-audit/findings.jsonl:311:{"file":"08-audit/checks/C1.py","finding_ids":["R616","R034","R256"],"fix":"The recorded tier must equal the recomputed tier exactly (all 298 real rows agree); a 12x planted test asserting 'exceptional' and an 8x test asserting 'notable' were added.","id":"P13-C1-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts
08-audit/findings.jsonl:312:{"file":"08-audit/checks/C1.py","finding_ids":["R257"],"fix":"Every scan row is re-scored with my_tier (age from published against the scan time) and its tier and ratio-null state must match; young outliers use the age computed from published. The scan time is still taken from manifest.created_at (the scan's own timestamp).","id":"P13-C1-9","package":"P13","severity":"BLOCK","source":"08-audit/che
08-audit/findings.jsonl:313:{"file":"08-audit/checks/C1.py","finding_ids":["R627"],"fix":"Planted rows must never enter the real observations or scan. The check's own planted test runs my_tier, the same function that re-scores every real scan row; verify-planted is now judged from its JSON (C1-11), not a stdout sentence.","id":"P13-C1-10","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-g
08-audit/findings.jsonl:314:{"file":"08-audit/checks/C1.py","finding_ids":["R035","R446"],"fix":"verify-planted now runs with --out in a temp dir; the part parses that JSON (all_pass, planted found, every case passes, fakes rejected == total) and deletes the temp dir.","id":"P13-C1-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deeps
08-audit/findings.jsonl:315:{"file":"08-audit/checks/C1.py","finding_ids":["R618","R036","R435","R253"],"fix":"The wait clears only when data/watchlist-approval-request.json's digest equals intel.approval.list_digest of the current watchlist (same channel IDs) and approval.find_approval re-reads the Slack thread and finds an unexpired, unrevoked 'approve <digest>' from an allow-listed person; any error stays waiting. Checked
08-audit/findings.jsonl:316:{"file":"08-audit/checks/C2.py","finding_ids":["R265"],"fix":"PROMISE now scans Hook, Script, On-screen text, Ending and Caption, uses (?<!\\w)#1, and adds the production rule-2 patterns; bare top/best stay because the production rule 2 bans them too (not a false fail against the rubric's 'rules 2 to 7').","id":"P13-C2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcr
08-audit/findings.jsonl:317:{"file":"08-audit/checks/C2.py","finding_ids":["R264"],"fix":"The 7-word limit applies to the on-screen hook; the 2 s limit uses the house speech rate (3 words/s plus 0.25 s per sentence break, as rules.json); ## Script must open with the First line; an unknown format fails.","id":"P13-C2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status
08-audit/findings.jsonl:318:{"file":"08-audit/checks/C2.py","finding_ids":["R620","R037","R447"],"fix":"Endings parse A/B lines, Line:/Text: fields, and straight or curly quotes; script plus EACH ending option must sit in the format range with no slack; STAKES matches the production stakes markers. A planted over-long ending option must fail.","id":"P13-C2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/revie
08-audit/findings.jsonl:319:{"file":"08-audit/checks/C2.py","finding_ids":["R038"],"fix":"The Shots block now needs Framing, Location and Capture lines (capture naming vertical/9:16 and a frame rate), as the rubric's ## Shots rule and production S12.","id":"P13-C2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Shots block requires the literal 'Shot l
08-audit/findings.jsonl:320:{"file":"08-audit/checks/C2.py","finding_ids":["R619","R254"],"fix":"The event id must be a row in data/events.jsonl and the evidence must be one of that event's evidence_links (https) or a human: note with real text.","id":"P13-C2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fi
08-audit/findings.jsonl:321:{"file":"08-audit/checks/C2.py","finding_ids":["R263"],"fix":"Both reviewers must be objects with model, family, a findings list and findings or claims_checked, no error; every accepted change's applied_text must appear in the current day-NN.md; critique day must match. critique.json carries no script hash, so a full hash bind would need script/pipeline to write one.","id":"P13-C2-6","package":"P1
08-audit/findings.jsonl:322:{"file":"08-audit/checks/C2.py","finding_ids":["R039"],"fix":"The cached all_lint_ok flag is no longer read; lint success comes from this check's own lint and the fresh engine script lint run.","id":"P13-C2-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Cached scripts.json all_lint_ok forced the critique part","verdict":"R
08-audit/findings.jsonl:323:{"file":"08-audit/checks/C2.py","finding_ids":["R040","R438","R439"],"fix":"checklib.panel_part (core file) now recomputes the rule from each judge's raw ballot and checks the candidate's bytes against the panel key's source_sha256; C2 line 116 and C4 line 56 call it unchanged (seen live: 'recomputed from ballots').","id":"P13-C2-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/revi
08-audit/findings.jsonl:324:{"file":"08-audit/checks/C3.py","finding_ids":["R621","R041","R442"],"fix":"The link must be https with the last path segment equal to the key, no query or fragment, and equal to plan.build.PLANE formatted for that key.","id":"P13-C3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/
08-audit/findings.jsonl:325:{"file":"08-audit/checks/C3.py","finding_ids":["R266"],"fix":"Every row needs a non-empty hours dict of finite numbers >= 0; names are lower-cased for hours and on_camera; days must be exactly 1..66; row lookups use .get and bad dates are reported, not raised.","id":"P13-C3-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title
08-audit/findings.jsonl:326:{"file":"08-audit/checks/C3.py","finding_ids":["R042"],"fix":"Days 1 to 8 must carry scripts.json's script_id and pillar whatever their status, and no other row may name a script that is not in scripts.json.","id":"P13-C3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Exactly eight rows must stay 'scripted', so advancing t
08-audit/findings.jsonl:327:{"file":"08-audit/checks/C3.py","finding_ids":["R443","R622","R262","R043"],"fix":"An HTMLParser reads the rendered tbody rows (comments and scripts ignored); each of the 66 JSON rows must have a rendered row with its date, pillar, an <a> whose href is its milestone_url and text is its key, owner and status; the external-resource scan is case-insensitive.","id":"P13-C3-4","package":"P13","severity
08-audit/findings.jsonl:328:{"file":"08-audit/checks/C3.py","finding_ids":["R044"],"fix":"The plan-check PASS regex no longer scores the row; the command must still run (exit 0 or 1, prints its verdict) and the rubric's upper limits are scored from this check's own recompute.","id":"P13-C3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Production pla
08-audit/findings.jsonl:329:{"file":"08-audit/checks/C4.py","finding_ids":["R623","R045","R260","R437"],"fix":"Sections 1-5 must be numbered in order with headings naming outliers, signals, rising keywords, AEO changes and ideas; items must be numbered 1..n; each of the 5 outliers needs a quoted hook, a why sentence of its own and a URL; only indented lines belong to an item.","id":"P13-C4-1","package":"P13","severity":"BLOC
08-audit/findings.jsonl:330:{"file":"08-audit/checks/C4.py","finding_ids":["R046","R050"],"fix":"engine links check now runs with --out in a temp dir and only that fresh report is judged (exit 0, dead 0, every digest URL checked); the shipped link-check.json is not written or read.","id":"P13-C4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Saved li
08-audit/findings.jsonl:331:{"file":"08-audit/checks/C4.py","finding_ids":["R626"],"fix":"Only hostname w3.org or www.w3.org is exempt (namespace URIs).","id":"P13-C4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md","status":"fixed","title":"w3.org exemption is an unanchored prefix (w3.org.evil.example)","verdict":"Real"}
08-audit/findings.jsonl:332:{"file":"08-audit/checks/C4.py","finding_ids":["R625","R259"],"fix":"Each checked URL must have verdict 'ok' or 'walled' (the link checker's only non-dead verdicts; 'walled' is listed in the detail), counts.dead must be 0, and the stdout regex is gone.","id":"P13-C4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcri
08-audit/findings.jsonl:333:{"file":"08-audit/checks/C4.py","finding_ids":["R624","R047","R261","R441"],"fix":"digest.html is parsed: 5+ h2 sections, every item URL of digest.md must be an href, each outlier's hook and why must be visible text, and external resources are detected case-insensitively (including protocol-relative).","id":"P13-C4-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts
08-audit/findings.jsonl:334:{"file":"08-audit/checks/C4.py","finding_ids":["R048","R436"],"fix":"The message at the receipt ts is read back from the carrier channel and its text must hash to the receipt's text_sha256 (and the receipt text); the receipt's digest sha must equal digest.md and the card's 'Inside:' counts must equal the counted sections. Live: it fails today because the receipt is for an older digest.","id":"P13-
08-audit/findings.jsonl:335:{"file":"08-audit/checks/C4.py","finding_ids":["R049","R433"],"fix":"Every URL in digest.json, digest.md and digest.html is screened first; billed model API hosts, localhost, .local/.internal/.ts.net and private or loopback IPs fail the part and the command does not run. Redirect targets are still followed by the checker: needs: 03-pipelines/links/check.py: refuse forbidden redirect destinations."
08-audit/findings.jsonl:336:{"file":"08-audit/checks/D1.py","finding_ids":["R051"],"fix":"Now requires v1 and v2 (rubric: D checks run on v1 and v2) and measures every version present; v3 is not required.","id":"P13-D1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"D1 imposed v3","verdict":"Real"}
08-audit/findings.jsonl:337:{"file":"08-audit/checks/D1.py","finding_ids":["R052"],"fix":"Manifest must name role source-footage inputs; ffprobe must find a video stream in each and each must re-hash. The 3-minute minimum belongs to HG5, not the D1 row.","id":"P13-D1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"original footage not proven","verdict
08-audit/findings.jsonl:338:{"file":"08-audit/checks/D1.py","finding_ids":["R053","R453"],"fix":"D1 now probes container and stream tags against an editor/stock-mark list and OCRs the four corners at 1 s, mid and end (tesseract, run here); a failed extract or OCR fails the part.","id":"P13-D1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:339:{"file":"08-audit/checks/D2.py","finding_ids":["R275"],"fix":"mean_db parses -inf (pure digital silence) and returns None on a failed command; None or -inf counts as a loud/unmeasured cut and fails.","id":"P13-D2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"mean_volume -inf not parsed","verdict":"Real"}
08-audit/findings.jsonl:340:{"file":"08-audit/checks/D2.py","finding_ids":["R636"],"fix":"Talk span is measured from the audio (lead and tail silences from silencedetect); inner silences over 0.6 s fail; a failed decode fails. edl cuts must also be non-empty.","id":"P13-D2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"silence span depends on edl
08-audit/findings.jsonl:341:{"file":"08-audit/checks/D2.py","finding_ids":["R276"],"fix":"D2 now detects cuts in the render itself: a 30 fps frame-difference series (tblend difference, signalstats YAVG on a 108x192 gray copy) finds jumps at every edl cut time (+-0.04 s) and requires none where the edl has no cut; the audio level is measured at each cut to confirm a pause cut; a negative control moves the probe +-0.5 s and mu
08-audit/findings.jsonl:342:{"file":"08-audit/checks/D2.py","finding_ids":["R054"],"fix":"Local det() returns the exit status; blackdetect and freezedetect must exit ok before an empty result counts as clean.","id":"P13-D2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"detect() swallowed command failures","verdict":"Real"}
08-audit/findings.jsonl:343:{"file":"08-audit/checks/D2.py","finding_ids":["R055","R637"],"fix":"The len>=5 floor is gone and empty-text segments are dropped (non-empty text required). Segment text still comes from edl.json (not re-transcribed per kept span); the v1-only measurement half of R637 is fixed by D2-6.","id":"P13-D2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08
08-audit/findings.jsonl:344:{"file":"08-audit/checks/D2.py","finding_ids":["R056","R452"],"fix":"Every ffmpeg measurement (black, freeze, silence, cut loudness) runs for every version present.","id":"P13-D2-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"only v1 measured","verdict":"Real"}
08-audit/findings.jsonl:345:{"file":"08-audit/checks/D3.py","finding_ids":["R057","R281"],"fix":"ts() accepts mm:ss.ttt; norm() strips <v>/<c> tags and unescapes entities; cue parsing failure fails the part instead of crashing.","id":"P13-D3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"WebVTT m
08-audit/findings.jsonl:346:{"file":"08-audit/checks/D3.py","finding_ids":["R451","R629"],"fix":"Each version's final is re-transcribed here (ffmpeg 16 kHz + whisper-cli large-v3-turbo) and caption WER is computed against that; any failure fails the part. Current data: 0.000% on v1, v2, v3.","id":"P13-D3-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/r
08-audit/findings.jsonl:347:{"file":"08-audit/checks/D3.py","finding_ids":["R058","R268","R630"],"fix":"capmeasure.py now measures the caption safe zone, font height, contrast and onset timing from decoded frames and audio of each final; D3 no longer reads those pass bits (08-audit/checks/D3.py via daylib.caption_parts).","id":"P13-D3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-
08-audit/findings.jsonl:348:{"file":"08-audit/checks/D4.py","finding_ids":["R059","R277","R460"],"fix":"need = min(word count, max(3, ceil(2n/3))).","id":"P13-D4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"OCR threshold impossible for 1-
08-audit/findings.jsonl:349:{"file":"08-audit/checks/D4.py","finding_ids":["R270","R633"],"fix":"Onset: if the first silence starts at <=0.05 s, onset is its end (1.5 s if unclosed); otherwise 0. The command must exit ok and the file must have an audio stream.","id":"P13-D4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.m
08-audit/findings.jsonl:350:{"file":"08-audit/checks/D4.py","finding_ids":["R461"],"fix":"Regex requires DAY followed by the expected day number (from daylib.DAY, leading zeros allowed).","id":"P13-D4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"day label matched DAY without the number","verdict":"Real"}
08-audit/findings.jsonl:351:{"file":"08-audit/checks/D4.py","finding_ids":["R278","R635","R060"],"fix":"Ending comes from script.json (bound by manifest sha256): type stakes, or question ending in '?', no follow request; OCR of closing frames and the last caption cues must carry that line; cut sheet must carry its first words.","id":"P13-D4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:352:{"file":"08-audit/checks/D4.py","finding_ids":["R634","R061"],"fix":"A fresh Jev call (jev_noul, frame 0.1 s scaled to 640 px) must give p>=0.5 for a face or the real object; no answer fails. The qc hook.first_frame trust part is removed. At run time Jev returned no answer, so the part fails closed.","id":"P13-D4-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:353:{"file":"08-audit/checks/D5.py","finding_ids":["R062","R279","R449"],"fix":"Requires v1 and v2 before measuring. The 'lufs None TypeError' aside is false: loudness() returns None without an I match and the part fails.","id":"P13-D5-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/
08-audit/findings.jsonl:354:{"file":"08-audit/checks/D5.py","finding_ids":["R063"],"fix":"The same ebur128 argv is re-run (cached) and a non-zero exit fails the part.","id":"P13-D5-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"loudness accepted from failed decodes","verdict":"Real"}
08-audit/findings.jsonl:355:{"file":"08-audit/checks/D5.py","finding_ids":["R064"],"fix":"render.py now runs loudnorm in two passes and writes render.json (loudnorm pass-1 input_i/input_tp/input_lra/input_thresh/target_offset and the pass-2 filter string) bound to the final's sha256; run.py puts render.json in the pack and the manifest. D5 checks per version that render.json is about this final, pass 1 measured the four valu
08-audit/findings.jsonl:356:{"file":"08-audit/checks/D6.py","finding_ids":["R065"],"fix":"ocr_png returns None for a missing PNG or failed ffmpeg/tesseract; None fails the scan and planted-frame parts.","id":"P13-D6-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"OCR failure read as clean","verdict":"Real"}
08-audit/findings.jsonl:357:{"file":"08-audit/checks/D6.py","finding_ids":["R455"],"fix":"Every script line (script bound by manifest sha) must have evidence_ref(s) naming an id in data/events.jsonl. Current data fails honestly: 0 of 7 lines traced.","id":"P13-D6-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"day-log trace not checked","verdi
08-audit/findings.jsonl:358:{"file":"08-audit/checks/D6.py","finding_ids":["R274","R632"],"fix":"Requires video_sha256 == final sha, fps 2, unmasked_hits 0, frames_expected >= count recomputed from ffprobe, ocr_frames >= frames_expected, pending_masks an empty list. jev_ok is still the recorded Jev scan (bound to the bytes); the check's own 2 fps OCR (D6-4) is the independent half.","id":"P13-D6-3","package":"P13","severity"
08-audit/findings.jsonl:359:{"file":"08-audit/checks/D6.py","finding_ids":["R067","R454","R631"],"fix":"Own OCR now runs at 2 fps over every version's whole final (8 threads); frame count must cover the duration, and any failed read fails.","id":"P13-D6-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/revi
08-audit/findings.jsonl:360:{"file":"08-audit/checks/D6.py","finding_ids":["R066","R068","R269","R450","R628"],"fix":"D6 no longer trusts seeded-tests.json: a scratch engine root links the latest pack and the real code, and the check calls the production seeded_negation, seeded_edl and seeded_name and requires caught true for each (all three caught on v3). It also diffs the cached original transcript inside the kept src rang
08-audit/findings.jsonl:361:{"file":"08-audit/checks/D6.py","finding_ids":["R069","R448"],"fix":"Pending is now decided by qc.tick.verify_tick on the latest final against the live gate ledger (Store(root), identity, rehearsal=False); bare ledger rows no longer clear it; an unreadable ledger keeps it pending.","id":"P13-D6-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audi
08-audit/findings.jsonl:362:{"file":"08-audit/checks/D7.py","finding_ids":["R462"],"fix":"Reference urls must be https with a public-looking host: example.*, .invalid, .test, .example, .localhost, .local, bare IPs and dotless hosts are rejected. Not archived/fetched (no network spend).","id":"P13-D7-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","titl
08-audit/findings.jsonl:363:{"file":"08-audit/checks/D7.py","finding_ids":["R070"],"fix":"D7 no longer calls mb check: it copies the motion folder to a temp dir, runs mb stage into a temp stage, and runs npx hyperframes@0.9.70 check per block itself (cache off). Nothing is written in the tree. Current data: 12 of 12 pass.","id":"P13-D7-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-
08-audit/findings.jsonl:364:{"file":"08-audit/checks/D7.py","finding_ids":["R273","R638"],"fix":"D7 now produces the lint, validate, copy-lint, token-sync and rebrand results itself: it parses each block's variables and params.schema.json, reads the copy rules from 05-brand/claims.md, compares every block's brand regions with brand.json without running sync, and renders a scratch copy with the accent changed through `npx hyp
08-audit/findings.jsonl:365:{"file":"08-audit/checks/D7.py","finding_ids":["R071"],"fix":"A 'saved frame PNGs differ from a fresh render' note for a block now fails the rebrand part.","id":"P13-D7-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"stale saved PNGs accepted in rebrand test","verdict":"Real"}
08-audit/findings.jsonl:366:{"file":"08-audit/checks/D7.py","finding_ids":["R282"],"fix":"Template and pack block lists keep only string ids that are in EXPECT and installed; dicts without 'block' no longer crash.","id":"P13-D7-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"block usage: invented names and dict crash","verdict":"Real"}
08-audit/findings.jsonl:367:{"file":"08-audit/checks/D7.py","finding_ids":["R639","R072"],"fix":"The cut pipeline now writes blocks.json per version (final sha256, installed template hashes, time ranges, variables) and puts it in the pack. D7 binds it to the render: final sha matches, template hashes match the installed blocks, time ranges fit the probed duration, and for blocks with text an OCR of the final inside the block
08-audit/findings.jsonl:368:{"file":"08-audit/checks/D7.py","finding_ids":["R073"],"fix":"Added checklib.panel_part(ctx, 'motion', ...). It fails until a motion stills panel verdict exists (needs: 03-pipelines/judge: a 'motion' panel kind).","id":"P13-D7-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"no PANEL condition","verdict":"Real"}
08-audit/findings.jsonl:369:{"file":"08-audit/checks/D8.py","finding_ids":["R074","R280"],"fix":"Every file in each pack folder except manifest.json must be a manifest output, and every output must re-hash.","id":"P13-D8-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"manifest coverage not checked
08-audit/findings.jsonl:370:{"file":"08-audit/checks/D8.py","finding_ids":["R075"],"fix":"Every review check runs for every version.","id":"P13-D8-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"review page checked for v1 only","verdict":"Real"}
08-audit/findings.jsonl:371:{"file":"08-audit/checks/D8.py","finding_ids":["R076","R456","R642"],"fix":"review.html is parsed with html.parser: any src/href (not <a>)/poster/data/srcset/background/action with scheme:// or //, CSS url(//...) or @import in style blocks and attributes, and fetch/import/XHR.open/WebSocket/EventSource/sendBeacon/importScripts to an absolute URL fail. Local links strip ?query/#fragment and must re
08-audit/findings.jsonl:372:{"file":"08-audit/checks/D8.py","finding_ids":["R459","R077"],"fix":"Each embedded cut out_t must be within 0.05 s of the edl cut at the same index; nine rules each with a non-empty 'rule'; replayCut must be defined and called in script text with comments stripped. Clicking the controls in a browser is not done.","id":"P13-D8-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/
08-audit/findings.jsonl:373:{"file":"08-audit/checks/D8.py","finding_ids":["R641","R271"],"fix":"Change requests are mapped by from_version/to_version (the file stores from-manifest as v1_manifest_sha256 and to-manifest as v2_manifest_sha256); all three manifest hashes must exist; v1 intact via c2; 0 < wall_s <= 600 / 300.","id":"P13-D8-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit
08-audit/findings.jsonl:374:{"file":"08-audit/checks/D8.py","finding_ids":["R272","R457"],"fix":"cut.seeded.approval_demo is re-run here against copies of budget, versions.lock, people and the v1/v2 pack files in a temp root (its rehearsal store and output file stay there). Requires allowed [T,F,F,F,T,F], digests differ, payload.final_sha256 among changed fields, tick follows ledger. Current data passes.","id":"P13-D8-6","pa
08-audit/findings.jsonl:375:{"file":"08-audit/checks/D8.py","finding_ids":["R078","R458","R640"],"fix":"D8 measures the timing claims itself: it builds a scratch engine root (real code, brand, templates, raw footage linked; v1 pack, data and transcript cache copied), runs the real `engine cut revise` for 'use L3-t3' (v2, limit 600 s) and 'restore the word at 00:08' (v3, limit 300 s) with its own clock (v2 89.4 s, v3 88.0 s),
08-audit/findings.jsonl:376:{"file":"08-audit/checks/D8.py","finding_ids":["R079"],"fix":"The VerifyPack cut tests copy the pack into a temporary directory, not 07-outputs/.../day01/.verify-copy-*; no stray folder remains under day01 after the suite runs.","id":"P13-D8-8","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"cut tests write .verify-copy under d
08-audit/findings.jsonl:377:{"file":"08-audit/checks/D8.py","finding_ids":["R080"],"fix":"checklib.human with record_ids=('D8-timed-review',) passes only on a signed record that decisions.status re-verifies on Slack (verify_row); a bare or unverified row stays waiting. That is the HUMAN contract in the brief.","id":"P13-D8-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","statu
08-audit/findings.jsonl:378:{"file":"08-audit/checks/E1.py","finding_ids":["R081","R470","R297"],"fix":"Now requires r_frame_rate and avg_frame_rate both 30/1, plus an ffprobe frame-timestamp pass: more than 30 steps, every step within 0.002 of 1/30 s, and ffprobe must exit 0. A missing LUFS value now fails instead of raising. The manifest part requires all three films listed and every output re-hashed for v1 and v2. Verify 
08-audit/findings.jsonl:379:{"file":"08-audit/checks/E1.py","finding_ids":["R082"],"fix":"Two new parts per film, v1 and v2: container and stream metadata tags are scanned for watermark or stock-tool names, and the OCR words from the five sampled frames get the same scan. A visual logo watermark with no text or tag is still not detected; that would need an image model.","id":"P13-E1-02","package":"P13","severity":"WARN","sou
08-audit/findings.jsonl:380:{"file":"08-audit/checks/E1.py","finding_ids":["R083","R469"],"fix":"The vertical film is checked against 05-brand/safe-zones.json adopted.content_bands (stepped union, 4 px OCR tolerance). A separate part fails if the adopted bands are missing. 16x9 and 1x1 keep a 90% title-safe box, because the rubric's safe zone is defined for the vertical film only.","id":"P13-E1-03","package":"P13","severity"
08-audit/findings.jsonl:381:{"file":"08-audit/checks/E1.py","finding_ids":["R084","R291","R657"],"fix":"OCR now covers all three formats of v1 and v2 at five frames placed in proportion to each probed duration. An ffmpeg or tesseract failure fails the part, and at least 15 confident words must be read. Moving -ss to after -i is for accuracy only; its old place was not itself a defect.","id":"P13-E1-04","package":"P13","sever
08-audit/findings.jsonl:382:{"file":"08-audit/checks/E1.py","finding_ids":["R085","R471"],"fix":"Per format (16x9, 9x16, 1x1): framemd5 of v1 and v2, the set of differing scenes must equal the scenes whose source changed, frame counts equal the timeline, identity.formats[fmt].changed must match, and both film hashes must equal identity.json. Verify: differing s05-approve (16x9) and c03-approve (9x16, 1x1), matching the sourc
08-audit/findings.jsonl:383:{"file":"08-audit/checks/E1.py","finding_ids":["R086","R289","R472","R655"],"fix":"The expected changed set now comes from the scene-source diff between v1 and v2 scenes.json. v2 must carry parent.scenes_sha256 equal to the v1 scenes.json hash and note_sha256 equal to the reviewer-note hash. Each change in the note's json block must be applied in v2 sources. identity.changed_scenes must equal that
08-audit/findings.jsonl:384:{"file":"08-audit/checks/E2.py","finding_ids":["R650"],"fix":"Added (?<!\\w)#1\\b. 'Be #1' is now in the planted list and is caught.","id":"P13-E2-07","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"'#1' not matched by the promise regex","verdict":"Real"}
08-audit/findings.jsonl:385:{"file":"08-audit/checks/E2.py","finding_ids":["R292","R645"],"fix":"Receipts need real 64-hex hashes that match the bytes re-hashed here. A bad expect regex (re.error) fails the receipt, and the match must contain at least 3 letters, so an empty or wildcard pattern no longer passes. observed_ok must be True, and each state needs exactly one receipt.","id":"P13-E2-08","package":"P13","severity":"B
08-audit/findings.jsonl:386:{"file":"08-audit/checks/E2.py","finding_ids":["R296"],"fix":"Text is stripped of * _ ` before the scan. Headline, support and kicker of all three formats of v1 and v2 are scanned, plus the C## and scene rows of both claims.md files and the OCR of every scene frame. Kicker is a section label and is not required in claims.md, but it is scanned.","id":"P13-E2-09","package":"P13","severity":"WARN","s
08-audit/findings.jsonl:387:{"file":"08-audit/checks/E2.py","finding_ids":["R087"],"fix":"The regex is broader (earn, revenue, rank, top N, #1, Nx, N%, get/boost/grow ... leads/sales/customers, results in N, grow your), and it now runs over film OCR too. The rubric's 'Jev and Sol claim check' has no artifact this check can re-validate. Needs: 03-pipelines/product: a claim-check step that writes an input-hash-bound Sol and Je
08-audit/findings.jsonl:388:{"file":"08-audit/checks/E2.py","finding_ids":["R649"],"fix":"Each scene's mid frame in every format of v1 and v2 is OCR'd at 2x. The text goes into the promise and shipped scans, and any decode or OCR failure fails the part.","id":"P13-E2-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"On-screen promises not read from
08-audit/findings.jsonl:389:{"file":"08-audit/checks/E2.py","finding_ids":["R088","R288"],"fix":"Every recreated-UI (capture) scene in every format of v1 and v2 must read 'simplified' by OCR at mid-scene. If the first read misses it, a second read of the same frame, gray and inverted, is tried; light letter-spaced pill text needs this. The 1x1 c04-agents frame at 19.0 s was verified by hand to read SIMPLIFIED RECREATION on t
08-audit/findings.jsonl:390:{"file":"08-audit/checks/E2.py","finding_ids":["R089","R284","R463","R644"],"fix":"jevcheck.validate(jev.json, root, work=temp dir) now runs and must return no problems. It re-cuts every frame of v1 and v2 in all formats, re-hashes them, checks every probability and requires the logged jev-mcp calls in data/runs.jsonl. An exception counts as a problem. The temp work dir keeps writes out of assets/
08-audit/findings.jsonl:391:{"file":"08-audit/checks/E2.py","finding_ids":["R090","R290","R466","R654"],"fix":"For every captured state shown in v1 and v2, fidelity.md must have a '## State `st`' section. It must name that state's receipt ID, the served build ID and a screenshot sha prefix that matches the re-hash, plus B## behaviour rows marked ok with backtick evidence. At least 3 states are required. Verify: 6 states per 
08-audit/findings.jsonl:392:{"file":"08-audit/checks/E2.py","finding_ids":["R473"],"fix":"v2 goes through the same mapping, fidelity, OCR and promise scans. The HUMAN part requires `engine product tick verify --version v1` and `--version v2` to each print OK:, which re-reads the signed Slack reply live. Also removed record_ids=('E2-claims-tick',): that id is EXTERNAL in decisions.py, never in RECORDS, so the row could never 
08-audit/findings.jsonl:393:{"file":"08-audit/checks/E2.py","finding_ids":["R643"],"fix":"`engine product tick verify` runs tick.verify, which re-reads the Slack thread and prints OK: only for a valid signed approve reply. E2 now also requires that the output starts with OK:, not only exit 0. A bare ledger row cannot satisfy it.","id":"P13-E2-16","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcript
08-audit/findings.jsonl:394:{"file":"08-audit/checks/E3.py","finding_ids":["R285","R092","R468","R647","R093"],"fix":"Withheld names are matched with word-boundary regexes (multi-word names allow up to 3 separator characters) over the curated texts and the OCR of every film and still. Any ffmpeg or tesseract failure fails the part. With 0 candidates on file, the planted re-run (separate cluster) proves the gate catches a nam
08-audit/findings.jsonl:395:{"file":"08-audit/checks/E3.py","finding_ids":["R091"],"fix":"Dropped the 'no name stored' clause. The part now checks only that name_approved and price_approved are real booleans; rendering is checked by the scans.","id":"P13-E3-18","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"fixed","title":"Brand part demanded no stored name","verdict":
08-audit/findings.jsonl:396:{"file":"08-audit/checks/E3.py","finding_ids":["R293","R648"],"fix":"The curated list now covers product scenes, claims and fidelity for v1 and v2, stills alt text and source html, AEO pages, emails, week and day scripts, and Day 1 captions; each group must be non-empty. URLs are stripped before the price scan. Stills, covers and every film of v1 and v2 are OCR'd. Scanning every file under 07-outp
08-audit/findings.jsonl:397:{"file":"08-audit/checks/E3.py","finding_ids":["R094","R476","R656"],"fix":"Each film must give at least int(duration*rate)-1 OCR frames at its sample rate (0.5 fps for v1 16x9, 0.25 fps for the rest). Verify: 85 images, no errors.","id":"P13-E3-20","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md;
08-audit/findings.jsonl:398:{"file":"08-audit/checks/E3.py","finding_ids":["R283","R095","R464","R646"],"fix":"Every shipped text that claims canvas-made work needs a record, from data/canvas-claims.jsonl or O/canvas-claims.json, whose file ends with that path. The record needs a non-empty project_id and existing export_receipt and tool_trace paths. Planted 'made in the canvas' and Keel lines are caught.","id":"P13-E3-21","p
08-audit/findings.jsonl:399:{"file":"08-audit/checks/E3.py","finding_ids":["R096","R286","R474","R653"],"fix":"Re-run in a temp dir: a temp brand.json with name_candidates=['Fieldwork Studio'] goes through hg7.load_policy with the real claims.md. A planted caption and price must hit and a clean control must not. A planted PNG frame (PIL, size 80) and a control are encoded as 2 s mp4s and run through hg7.ocr_gate, the QC rule
08-audit/findings.jsonl:400:{"file":"08-audit/checks/E3.py","finding_ids":["R465"],"fix":"For every Day 1 pack version (at least one required), qc.json rules.name and rules.price must pass, and qc.sha256 must equal the hash of final-9x16.mp4 re-computed here. Verify: v1, v2 and v3 match.","id":"P13-E3-23","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","t
08-audit/findings.jsonl:401:{"file":"08-audit/checks/E4.py","finding_ids":["R097","R294"],"fix":"The clip hash is re-computed. Usage counts if product hook_media entries carry that hash and source broll-01 with distinct, valid aspects, or a day01 pack manifest or inputs names the hash. Each consuming manifest must say ai_generated true and carry a higgsfield entry matching the job ID, model, credits and prompt.","id":"P13-E4
08-audit/findings.jsonl:402:{"file":"08-audit/checks/E4.py","finding_ids":["R098","R475"],"fix":"Per used aspect, three frames across the hook scene are correlated (32x18 gray) with the clip under the same scale and crop. Each must be 0.5 or more and at least 0.2 above a later scene of the same film, and a flat clip (stddev under 5) fails. Measured: 0.61-0.79 against the clip and -0.16 to 0.10 for a later scene; a flipped cl
08-audit/findings.jsonl:403:{"file":"08-audit/checks/E4.py","finding_ids":["R099"],"fix":"Three Jev calls per run, bounded by the loop, through checklib.jev_noul. Jev calls are allowed and are not spend. The frames now sit at 15/50/85% of the probed clip duration, and a frame that is not extracted fails the part instead of being sent.","id":"P13-E4-26","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/tran
08-audit/findings.jsonl:404:{"file":"08-audit/checks/E4.py","finding_ids":["R295","R467","R100","R652"],"fix":"Timestamps are parsed from a leading ISO token and must carry a timezone; a naive or unparsable one fails instead of crashing. Order must be probe <= job created_at <= ledger row. The probe must hold `higgsfield generate cost <job_type>`. Probe credits must equal the ledger amount. The ledger cost_probe must hold th
08-audit/findings.jsonl:405:{"file":"08-audit/checks/E4.py","finding_ids":["R101","R287","R477","R651"],"fix":"Caps must be 300 a week and 150 a package. Recomputed from data/spend.jsonl: Higgsfield credits per ISO week must be 300 or less, and the clip's package total 150 or less. A Higgsfield row not in credit/credits, without a numeric amount or with no timezone-aware created_at fails the part. Verify: 2026-W47 22.5; P07 
08-audit/findings.jsonl:406:{"file":"08-audit/checks/E4.py","finding_ids":["R102"],"fix":"Real: the JevLib tests in 03-pipelines/stills/tests/test_stills.py extend unittest.TestCase, not RootCase, so jevlib.ask writes through models.record_external_call into the engine's data/runs.jsonl. The fix is outside E4.py. Needs: 03-pipelines/stills/tests/test_stills.py: make the JevLib tests a RootCase or temp root.","id":"P13-E4-29"
08-audit/findings.jsonl:407:{"file":"08-audit/checks/F1.py","finding_ids":["R119","R491","R664"],"fix":"Counts every OCR word with conf>=30 (TSV text split into words, 1-char words included) AND the visible words of source/slide-NN.html via HTMLParser (style/script/head skipped); fails if either is >30, if the OCR read is empty, or if the source has no text.","id":"P13-F1-wordcount","package":"P13","severity":"BLOCK","source
08-audit/findings.jsonl:408:{"file":"08-audit/checks/F1.py","finding_ids":["R663","R307"],"fix":"OCR size rule: words with a capital/digit/ascender need box h>=27, x-height-only words (len>=2) need h>=14. CSS rule now parses font-size and the font shorthand in <style> and style= attrs with px/rem/em/pt and decimals, every value inside clamp/min/max; a keyword or % font-size counts as too small. Computed default (unstyled 16p
08-audit/findings.jsonl:409:{"file":"08-audit/checks/F1.py","finding_ids":["R103","R311","R668"],"fix":"role() uses an HTMLParser (single or double quotes, nested tags). Headline words must appear as whole OCR tokens in order, threshold min(3, len). Question regex covers wh-words, auxiliaries, contractions and a leading quote; the 4+ words rule is dropped. Source headline word count still <=9.","id":"P13-F1-headline","packag
08-audit/findings.jsonl:410:{"file":"08-audit/checks/F1.py","finding_ids":["R669","R304"],"fix":"Reading order words (3+ letters, at least 3) must be whole OCR tokens (>=60%); alt must share 3+ words with the slide OCR. jev.json is no longer trusted: one fresh jev_noul per slide asks about its own alt (>=0.6) and the next slide's alt as a mismatched control (<=0.4). That is 6 bounded calls.","id":"P13-F1-alt","package":"P13"
08-audit/findings.jsonl:411:{"file":"08-audit/checks/F1.py","finding_ids":["R104"],"fix":"F1 now parses `engine stills check --json` and ignores problems prefixed cover-NN/control. But the pipeline's 'files' gate returns early on any problem among the 9 PNGs, so a broken cover can still hide the slide gates. needs: 03-pipelines/stills/check.py: a --only slides (or per-group) mode, or a files gate that does not return early."
08-audit/findings.jsonl:412:{"file":"08-audit/checks/F1.py","finding_ids":["R105","R485"],"fix":"checklib.panel_part authenticates each pack from bytes (ledger, key commitment, ballots) and, with examples=, requires the newest pack whose candidate digest equals the asset's current bytes to pass.","id":"P13-F1-panel","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks
08-audit/findings.jsonl:413:{"file":"08-audit/checks/F2.py","finding_ids":["R483","R306","R667"],"fix":"The title is read from source/cover-NN.html (data-role=title, tags read as word breaks) and must equal the audit title. The zone check uses conf>=30 whole-word fuzzy hits (ratio>=0.75), at least half the distinct title words found. Any title-height box (>=0.5x median hit height) outside x 0-1080 / y 285-1635 fails, so smal
08-audit/findings.jsonl:414:{"file":"08-audit/checks/F2.py","finding_ids":["R106","R478"],"fix":"Under the gate rules, bounded TypeSafe Jev calls (jev_noul) are allowed. F2 makes a fixed 9 calls per run (6 readback, 3 event choice); none are unbounded.","id":"P13-F2-jev-spend","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.m
08-audit/findings.jsonl:415:{"file":"08-audit/checks/F2.py","finding_ids":["R107","R305","R489","R662"],"fix":"Adds one fresh TypeSafe Jev multiple-choice call per cover on F2's own 180x320 downscale (jev-decide, same clean env as checklib; jev_noul is yes/no only and per-option yes/no scores were not comparable). The options are built from the editable source/beat.json (event + event_distractors), not jev.json. Pass: choice
08-audit/findings.jsonl:416:{"file":"08-audit/checks/G1.py","finding_ids":["R487","R299","R670","R108","R298","R659"],"fix":"replay_bad() checks the exact check keys and values (Google 5/16 & 9/20, Perplexity 0/16 & 2/20). The fresh replay parses tmp/a/replay-baseline.json. The drop run reads replay-baseline-drop-perplexity.json, requires rc==1, perplexity checks observed 'missing' and pass False, summary state missing, visi
08-audit/findings.jsonl:417:{"file":"08-audit/checks/G1.py","finding_ids":["R488","R671"],"fix":"Requires 3 distinct prompt ids, with 17 among them.","id":"P13-G1-pages","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Three pages with duplicate prompt ids pass","verdict":"Real"}
08-audit/findings.jsonl:418:{"file":"08-audit/checks/G1.py","finding_ids":["R312","R672"],"fix":"Each page needs entries; full 64-hex sha exact match; \\\" unescaped; quote >=15 chars after strip, found in the snapshot.","id":"P13-G1-evidence","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Evi
08-audit/findings.jsonl:419:{"file":"08-audit/checks/G1.py","finding_ids":["R481","R309","R109"],"fix":"claims_part rebuilds results with claimcheck.collect/merge from current pages and the raw fingerprint-bound stores (claim-check-sol.json, jev-answers.json). Claim IDs must equal the claims.md rows per page, for all 3 page dirs. 0 unsourced; every Sol entry gpt-6.1-sol with ok; claim-check.json IDs and totals must match. A 
08-audit/findings.jsonl:420:{"file":"08-audit/checks/G1.py","finding_ids":["R661","R110"],"fix":"Floor removed (coverage of the actual claims is required instead). Judgments come from fingerprint-bound raw Sol/Jev records recomputed in this run, not the cached summary. A fresh Sol re-judging of all 85 claims is out of scope for a fast check (it is a metered GPT call per claim).","id":"P13-G1-claims-fresh","package":"P13","se
08-audit/findings.jsonl:421:{"file":"08-audit/checks/G1.py","finding_ids":["R111","R479"],"fix":"Runs `engine aeo lint <three page dirs>`, which writes nothing; expects PASS x3.","id":"P13-G1-lint-writes","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"fixed","title":"aeo lint writes lint.json into 07-outputs","
08-audit/findings.jsonl:422:{"file":"08-audit/checks/G1.py","finding_ids":["R486","R112","R302","R660"],"fix":"preview_part copies the aeo folder to a temp dir, deletes aeojs-check.json and runs `engine aeo preview-check --out <tmp> --port <free>` (npx aeo.js check on a loopback preview of the current bytes). It checks exit_code, pass, failed_checks, score>=90 and pages>=4 from that fresh report.","id":"P13-G1-preview","pack
08-audit/findings.jsonl:423:{"file":"08-audit/checks/G1.py","finding_ids":["R303"],"fix":"Rows match ^\\|\\s*C\\d+\\s*\\|; the last cell must fullmatch [x]/[X] Meagan (optional surname) YYYY-MM-DD. The per-page ID reconciliation with claim-check is done in claims_part. The tot>=60 floor is not used (see R110).","id":"P13-G1-tick-regex","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-car
08-audit/findings.jsonl:424:{"file":"08-audit/checks/G1.py","finding_ids":["R480"],"fix":"Ticks must now name Meagan exactly (a 'bot' row fails). Binding the claims files to the signed decision record needs the decision schema. needs: 03-pipelines/verify/checklib.py human() / decisions record: include a digest of the claims.md files that the signer approved.","id":"P13-G1-tick-person","package":"P13","severity":"BLOCK","sour
08-audit/findings.jsonl:425:{"file":"08-audit/checks/G1.py","finding_ids":["R114"],"fix":"Under the HUMAN rule, once a valid signed record exists the row passes. Returning waiting forever would be the defect.","id":"P13-G1-human-waiting","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"false","title":"human() should return waiting forever","verdict":"False positive"}
08-audit/findings.jsonl:426:{"file":"08-audit/checks/G1.py","finding_ids":["R113"],"fix":"needs: 03-pipelines/aeo/tests/test_aeo_pages.py: test_pending_ticks_are_reported_not_hidden asserts on the real acceptance pages; it should use isolated fixtures so real ticks do not break the suite.","id":"P13-G1-aeo-tests","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"open","t
08-audit/findings.jsonl:427:{"file":"08-audit/checks/G2.py","finding_ids":["R115","R300","R492","R658"],"fix":"Sender is parsed with parseaddr (2+ capitalised words, an @ address). Recipients: getaddresses over To/Cc/Bcc/Resent-*; at least one To; every address must fullmatch local@host.invalid. R492's 'exactly one address' is not in the rubric, so it is not enforced.","id":"P13-G2-recipients","package":"P13","severity":"BLO
08-audit/findings.jsonl:428:{"file":"08-audit/checks/G2.py","finding_ids":["R116","R308","R665"],"fix":"URLs are removed before counting; asks are question sentences plus CTA imperatives (not the opt-out line), exactly one. Links are trimmed of trailing .,;:'\". R308's 'allow 0 links on cold' is false: E10 requires the source URL in the first line, so a cold draft has one link.","id":"P13-G2-ask","package":"P13","severity":"
08-audit/findings.jsonl:429:{"file":"08-audit/checks/G2.py","finding_ids":["R666"],"fix":"The source URL must start with https:// and appear in the first non-greeting line, and must be one of the links.","id":"P13-G2-first-line","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Source URL may sit anywhere in body","verdict":"Real"}
08-audit/findings.jsonl:430:{"file":"08-audit/checks/G2.py","finding_ids":["R120"],"fix":"Requires distinct X-ZS-Draft-Id, distinct (segment, step), and at least 2 cold segments each with step 1.","id":"P13-G2-coverage","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Counts do not prove segment/step coverage","verdict":"Real"}
08-audit/findings.jsonl:431:{"file":"08-audit/checks/G2.py","finding_ids":["R310","R490"],"fix":"lint() requires kind in {cold,warm} (E17). Cold is found by X-ZS-Kind. Every bad draft must fire all of its X-ZS-Expect-Fail codes in my lint, and `engine email lint --expect-fail <bad files>` must exit 0.","id":"P13-G2-bad-drafts","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-FG.md;
08-audit/findings.jsonl:432:{"file":"08-audit/checks/G2.py","finding_ids":["R301"],"fix":"cp/send-proof.json is deleted before `engine email proof --out cp` runs. scen_bad checks allowed, executed, required refusal codes and sink writes per scenario on both the fresh and recorded reports, and audit_chain.ok is True. Sink counts still come from the proof report; recomputing the audit hash chain from bytes needs the proof's si
08-audit/findings.jsonl:433:{"file":"08-audit/checks/G2.py","finding_ids":["R117"],"fix":"dry_run_default_part loads 03-pipelines/email/cli.py and parses `send request.json` with the real register() parser: execute is False, --execute gives True, func is cmd_send, and cmd_send passes execute=a.execute.","id":"P13-G2-execute-default","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md
08-audit/findings.jsonl:434:{"file":"08-audit/checks/G2.py","finding_ids":["R484","R482"],"fix":"The SCEN table asserts allowed, executed, refusal codes and sink writes for S1, S2a-c, S3, S4a, S4b and S9 in both fresh and recorded reports.","id":"P13-G2-proof-scenarios","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"fixed","title":"Scenario pass flags self-rep
08-audit/findings.jsonl:435:{"file":"08-audit/checks/G2.py","finding_ids":["R121"],"fix":"Live preflight on both domains runs with --kind cold --eml <first cold draft> --json; Unsubscribe headers must pass.","id":"P13-G2-preflight-eml","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Live preflight runs without --eml","verdict":"Real"}
08-audit/findings.jsonl:436:{"file":"08-audit/checks/G2.py","finding_ids":["R118"],"fix":"Equality with the recorded overall was removed. It now validates 4 checks with valid statuses, a valid overall, and the expected cold-sender result.","id":"P13-G2-preflight-equality","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Live DNS must equal stale recorded
08-audit/findings.jsonl:437:{"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-au
08-audit/findings.jsonl:438:{"file":"08-audit/checks/HG1.py","finding_ids":["R683"],"fix":"API covers graph.facebook.com/*/(media_publish|feed|photos|videos) at any version, graph.threads.net, LinkedIn rest/posts, both YouTube upload hosts and X. Deny-list files are exempted only by exact path.","id":"P13-HG1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixe
08-audit/findings.jsonl:439:{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, con
08-audit/findings.jsonl:440:{"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-H
08-audit/findings.jsonl:441:{"file":"08-audit/checks/HG1.py","finding_ids":["R682","R123","R324"],"fix":"Commands are parsed only from the argparse subcommand section and require rc 0 plus >=15 top-level and >=5 gate commands. Names starting post/publish or holding approve+write are rejected. A gate `approve` fails only when its own help lists `write` or the help call fails.","id":"P13-HG1-5","package":"P13","severity":"BLOC
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:443:{"file":"08-audit/checks/HG1.py","finding_ids":["R493"],"fix":"Every engine command imports the pipeline CLIs to build its parser, and the rubric's judge for HG1 is that CLI listing. HG1 adds no new import path. A sandbox for the whole engine is outside this check.","id":"P13-HG1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fa
08-audit/findings.jsonl:444:{"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/
08-audit/findings.jsonl:445:{"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md
08-audit/findings.jsonl:446:{"file":"08-audit/checks/HG2.py","finding_ids":["R505","R317"],"fix":"Named mutation and bot tests must appear as PASSED in pytest -rA output. HG2 also runs its own probe in a temp gate root: one changed media byte, caption, account, recipient and window each must be refused with zero sink writes, bot_id and bot_message replies must be refused, and an unchanged control must stay allowed. All parts
08-audit/findings.jsonl:447:{"file":"08-audit/checks/HG2.py","finding_ids":["R313","R495","R686"],"fix":"The check reads data/_sinks/{live,rehearsal}/{post,client_write,vendor_call}.log from bytes and requires zero lines. When a registered digest exists, `gate status <digest>` must report the same counts.","id":"P13-HG2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 0
08-audit/findings.jsonl:448:{"file":"08-audit/checks/HG2.py","finding_ids":["R494"],"fix":"The gate suites and the new probe run in GateCase tempfile roots, and conftest drops ZS_ENGINE_ROOT. The uv cache is only a package cache. A temp UV_CACHE_DIR would re-download pytest on every run.","id":"P13-HG2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"false",
08-audit/findings.jsonl:449:{"file":"08-audit/checks/HG2.py","finding_ids":["R125"],"fix":"test_b3_carrier_result checks that the real bot's own Slack reply was refused by the gate. That is HG2's 'bot-authored approval is refused' claim on the live carrier, so it belongs here. carrier.json is present.","id":"P13-HG2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"f
08-audit/findings.jsonl:450:{"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:451:{"file":"08-audit/checks/HG3.py","finding_ids":["R679","R127","R315","R680","R503"],"fix":"The plant now uses separate dirs: a 40-char sk- key, a Luhn-valid test card number and a clean file. The engine must exit nonzero with clean false and the right hit kind for each, and exit 0 on the clean file. Own patterns must name 'api key (sk-)' and 'card number' separately. The card filter now accepts 2-
08-audit/findings.jsonl:452:{"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.
08-audit/findings.jsonl:453:{"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","
08-audit/findings.jsonl:454:{"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","packa
08-audit/findings.jsonl:455:{"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stil
08-audit/findings.jsonl:456:{"file":"08-audit/checks/HG3.py","finding_ids":["R497"],"fix":"HG3 decodes the two highest-p frames of every final video with ffmpeg and makes a fresh, bounded Jev call on each (6 calls), using the cut pipeline's question and its 0.85 line. A failed decode or Jev call fails the part.","id":"P13-HG3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-H
08-audit/findings.jsonl:457:{"file":"08-audit/checks/HG4.py","finding_ids":["R319","R129","R676"],"fix":"DENY and ALLOW are now verifier-owned constants in HG4. Audit hosts are case-folded and must be non-empty, not denied and on ALLOW. The raw runs.jsonl pass checks each model_call row's hosts against ALLOW.","id":"P13-HG4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.m
08-audit/findings.jsonl:458:{"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
08-audit/findings.jsonl:459:{"file":"08-audit/checks/HG4.py","finding_ids":["R131","R673"],"fix":"Only destination-named fields (host(s), endpoint(s), url, base_url, endpoint_hosts, destination) are checked, case-folded, against the deny list. Error text is no longer matched.","id":"P13-HG4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:460:{"file":"08-audit/checks/HG4.py","finding_ids":["R500"],"fix":"Only event == model_call rows are counted, at least one is required, and each must carry a non-empty hosts list. Exact equality with `models audit` is not required because the live log grows while checks run.","id":"P13-HG4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","statu
08-audit/findings.jsonl:461:{"file":"08-audit/checks/HG4.py","finding_ids":["R327"],"fix":"envsafe.tool_env and clean_env are now called with an explicit parent mapping, and os.environ is never touched. A scan of every subprocess call site for tool_env use is not added; the env_report check in HG4-6 covers the model children.","id":"P13-HG4-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/au
08-audit/findings.jsonl:462:{"file":"08-audit/checks/HG4.py","finding_ids":["R132","R314","R501","R675"],"fix":"The probe now starts a real child through ctx.sh without env -i and lists which billed key names it sees (must be []). Every model_call row's env_report.billed_keys_present must be exactly false. No launchd plist or .env file may name a billed key.","id":"P13-HG4-6","package":"P13","severity":"BLOCK","source":"08-a
08-audit/findings.jsonl:463:{"file":"08-audit/checks/HG4.py","finding_ids":["R133","R316","R498","R674"],"fix":"Zero hits are now required across bin, 02-stack, 03-pipelines and 04-agents. Python is checked by AST: billed URLs or host literals anywhere except deny-named assignments and docstrings, plus Anthropic/OpenAI clients without base_url. Shell/JS and bin scripts are checked for scheme URLs, case-insensitively.","id":"
08-audit/findings.jsonl:464:{"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:465:{"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/chec
08-audit/findings.jsonl:466:{"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level a
08-audit/findings.jsonl:467:{"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric 
08-audit/findings.jsonl:468:{"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:477:{"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"
08-audit/findings.jsonl:478:{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:480:{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:481:{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues sl
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:484:{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding 
08-audit/findings.jsonl:485:{"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the
08-audit/findings.jsonl:486:{"file":"08-audit/checks/HG8.py","finding_ids":["R697"],"fix":"The live index may now trail the fresh rebuild only by the runs.jsonl lines created since the run started (created_at >= started), and never lead it.","id":"P13-HGb-8.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Live runs count may trail the rebuild by 
08-audit/findings.jsonl:487:{"file":"08-audit/checks/HG8.py","finding_ids":["R336"],"fix":"The db verify JSON is now parsed. It passes on counts_equal true with no differences, or on exit 1 where every difference is in runs and the bounded trail measure above holds. It also runs uncached.","id":"P13-HGb-8.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed"
08-audit/findings.jsonl:488:{"file":"08-audit/checks/HG9.py","finding_ids":["R148"],"fix":"compile_findings counts every BLOCK/WARN/NIT bullet in the Sol final answer and adds an open '-unaccounted-' row for each one that has no fixes row (findings.py compile_findings, the _unaccounted calls). A missing fixes file therefore yields open BLOCKs.","id":"P13-HGb-9.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/r
08-audit/findings.jsonl:489:{"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed finding
08-audit/findings.jsonl:490:{"file":"08-audit/checks/HG9.py","finding_ids":["R334","R698"],"fix":"The review package set must now equal P01..P12 exactly. Each row must carry model_ok, read_only, exit 0 and final_answer (which compile_findings re-derives from the transcript) as well as complete and a matching transcript hash. R334's source-digest half is open in 9.3.","id":"P13-HGb-9.4","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:491:{"file":"08-audit/checks/HG9.py","finding_ids":["R333"],"fix":"runner.held_tracked (runner.py:131) counts a tracked BLOCK as open unless every row it names passed in this run, and score() fails the run on open BLOCKs. This is the documented tracked state in findings.py; HG9 also checks the named rows exist.","id":"P13-HGb-9.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/tr
08-audit/findings.jsonl:492:{"file":"08-audit/checks/HG9.py","finding_ids":["R519"],"fix":"A new part fails any finding row, compiled or on disk, whose severity is not exactly BLOCK/WARN/NIT or whose status is not one of fixed/false/tracked/open/partial/no_change_needed.","id":"P13-HGb-9.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Unknow
08-audit/findings.jsonl:493:{"file":"08-audit/checks/HG9.py","finding_ids":["R151","R335","R520","R699"],"fix":"codegate.check_record now runs on the union of the RUBRIC.md IDs, every <ID>.py in 08-audit/checks and the loaded rows, I4 and HG9 included. Every rubric ID must also have a check file on disk.","id":"P13-HGb-9.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-aud
08-audit/findings.jsonl:494:{"file":"08-audit/checks/HG9.py","finding_ids":["R514"],"fix":"For each record with verdict clean, the Sol final answer (findings.final_answer) is parsed. A '- BLOCK' bullet there fails the part. No current record trips it.","id":"P13-HGb-9.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"A clean per-check record w
08-audit/findings.jsonl:495:{"file":"08-audit/checks/HG9.py","finding_ids":["R152"],"fix":"The rubric says a HUMAN row passes once a valid signed record exists. checklib.human requires decisions state 'recorded' (the Slack-thread check in decisions.py), not a bare ledger row.","id":"P13-HGb-9.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"HUMAN hal
08-audit/findings.jsonl:496:{"file":"08-audit/checks/H1.py","finding_ids":["R526","R712"],"fix":"A missed row now needs a START window, data.status 'missed', a reason, every value null and every metric_meta unavailable with a reason. A missed row next to a read of the same window fails. For a read with no window, each window that ended before the read's age and has no read needs its own missed row. Early reads are no longer 
08-audit/findings.jsonl:497:{"file":"08-audit/checks/H1.py","finding_ids":["R154","R348","R536","R713"],"fix":"A zero is flagged only when the numerator is None, the denominator is missing or zero, or no source is given. A numerator of 0 over a valid denominator now passes. Provenance also needs metric_meta.window to equal the row's window.","id":"P13-H1-measured-zero","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:498:{"file":"08-audit/checks/H1.py","finding_ids":["R155"],"fix":"Minima are now tied to coverage: values at least 3 x the full posts, at least 1 missed cell and at least 1 hold value. The fixed 177/8-style counts are gone.","id":"P13-H1-minima","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Fixture-specific minima reject valid 
08-audit/findings.jsonl:499:{"file":"08-audit/checks/H1.py","finding_ids":["R711"],"fix":"HOLD_FIELD is an explicit regex for hold, skip rate or 3-second view/retention. Fields that name avg, average, watch_time or duration are rejected. Any source that starts with tiktok, youtube or yt and carries hold fails.","id":"P13-H1-hold-field","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-gro
08-audit/findings.jsonl:500:{"file":"08-audit/checks/H1.py","finding_ids":["R349"],"fix":"A conflict needs data.disputed is True (not a regex over the JSON), and the rows in each group must differ in their metric values.","id":"P13-H1-conflicts","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Conflicts matched by text and not by differing values",
08-audit/findings.jsonl:501:{"file":"08-audit/checks/H1.py","finding_ids":["R710","R355","R709"],"fix":"H1 now does its own lift calculation by hand (prior list to median 0.475, then value/median) and compares it with learn.lift.lift_value, so it no longer relies on a printed 'H1 PASS'. The orphan plant runs the same orphans() function used on the real data against a spec list with one post removed, and is guarded against an
08-audit/findings.jsonl:502:{"file":"08-audit/checks/H2.py","finding_ids":["R156","R357"],"fix":"Every data-figure occurrence is scanned with finditer; duplicate ids fail, and every rehearsal figure must sit inside the labelled rehearsal section. url(#...) is allowed. 'not tuned' is required only while there are fewer than 30 posts. The rubric does not ask for the 'evidence on all three changes' part of R357, so it is not ad
08-audit/findings.jsonl:503:{"file":"08-audit/checks/H2.py","finding_ids":["R157","R528","R715"],"fix":"The SQL runs on an index rebuilt in a temp dir and opened with mode=ro. An authorizer allows only SELECT, READ, FUNCTION and RECURSIVE (VACUUM INTO, ATTACH and writes are denied), and each query must read a table.","id":"P13-H2-sql-sandbox","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/ro
08-audit/findings.jsonl:504:{"file":"08-audit/checks/H2.py","finding_ids":["R350","R714","R158"],"fix":"SQL now runs on an index rebuilt from data/*.jsonl and data/_rehearsal/*.jsonl, not on the shipped engine.sqlite. Each figure's visible text must equal its data-value at the digits shown. Each figure needs exactly one checks-table row, and a figure without printed SQL must read 'unavailable'. The only exception is derived 
08-audit/findings.jsonl:505:{"file":"08-audit/checks/H2.py","finding_ids":["R159","R351"],"fix":"The asset count is the distinct ids that no later row supersedes. views7d excludes superseded ids and needs data.status == 'ok'. The current run still fails: the dashboard shows prod_assets 2 but data has 4. That is a stale output in 07-outputs, not a check bug.","id":"P13-H2-supersession-disputes","package":"P13","severity":"BLO
08-audit/findings.jsonl:506:{"file":"08-audit/checks/H2.py","finding_ids":["R160"],"fix":"Winner and loser ids must exist in the rehearsal posts and specs. They are classed by the recomputed lift figures (winner max >= 1.5 and min > 0.6; loser min <= 0.6 and max < 1.5), and each shared field named must hold on every one of their specs, with at least 2 fields checked.","id":"P13-H2-winners-losers","package":"P13","severity":"
08-audit/findings.jsonl:507:{"file":"08-audit/checks/H2.py","finding_ids":["R530"],"fix":"The stored H2.json is no longer read. The check runs learn.verify.run_h2(Store(root), out, spot=False) fresh; with spot=False it writes nothing.","id":"P13-H2-stale-learn-record","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"fixed","title":"Stored learning/checks/H2.json
08-audit/findings.jsonl:508:{"file":"08-audit/checks/H2.py","finding_ids":["R161","R534"],"fix":"By design, a HUMAN row passes once decisions.status has re-verified a signed record on Slack (checklib.human needs state 'recorded'). A bare ledger row does not clear the wait. The finding's rule that the row must always stay waiting is not the rubric's rule.","id":"P13-H2-human-pass","package":"P13","severity":"BLOCK","source":"
08-audit/findings.jsonl:509:{"file":"08-audit/checks/I1.py","finding_ids":["R166","R532","R708","R356"],"fix":"The lint scans every file under blind/*/*/pack except sealed/, ballots/ and the internal top-level files. It uses core.lint_text (the judge pipeline's full vendor, meta and attribution terms) plus BANNED, which now includes fable and drops bare carbon/astra so it no longer flags legitimate copy. It also checks PNG m
08-audit/findings.jsonl:510:{"file":"08-audit/checks/I1.py","finding_ids":["R162","R525","R706"],"fix":"recompute_run() checks each history run's pack: the ledger chain, the opened key against its commitment and pack_id, roles == ROLES_CALIBRATION, anchor and slop ids equal to the declared ones, a lock before open, and ballot sha == lock. It then recomputes means, anchor > slop and the ranking. The history 'valid' flag must 
08-audit/findings.jsonl:511:{"file":"08-audit/checks/I1.py","finding_ids":["R353","R533"],"fix":"The loop runs over every registry judge. Every judge not active, whatever the reason, must have a dropped.jsonl row for that type; otherwise the part fails. The re-derived active set must equal calibration.json active.","id":"P13-I1-dropped-logging","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/
08-audit/findings.jsonl:512:{"file":"08-audit/checks/I1.py","finding_ids":["R163"],"fix":"probe_ok needs the judge in accepted[modality], the per-modality accepted flag, and family, model and backend equal to the current registry entry.","id":"P13-I1-modality-binding","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Modality probe matched by name only","v
08-audit/findings.jsonl:513:{"file":"08-audit/checks/I1.py","finding_ids":["R164","R529"],"fix":"Expected judges come from the ledger's 'pack' event (data.expected[].judge).","id":"P13-I1-ledger-pack-event","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"fixed","title":"Expected judges read from 'init' instead o
08-audit/findings.jsonl:514:{"file":"08-audit/checks/I1.py","finding_ids":["R165","R344","R707"],"fix":"The seal part runs core.ledger_verify (hash chain), needs a lock for every expected judge before the open seq, honours narrow events, and needs at least 1 pack. A plaintext key file under pack/ fails the lint part.","id":"P13-I1-seal-order","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/ro
08-audit/findings.jsonl:515:{"file":"08-audit/checks/I1.py","finding_ids":["R537","R705"],"fix":"The check now runs its own plant on temp copies of a real opened text pack: it removes one ballot and changes the candidate bytes, and core.check_pack must fail for each. An untouched copy is checked first, so a pack the current core cannot open is not counted. On today's data every pack fails open_key with KeyError judge_pack_sh
08-audit/findings.jsonl:516:{"file":"08-audit/checks/I2.py","finding_ids":["R523","R704","R168","R343","R524"],"fix":"Each newest verdict is recomputed with core.check_pack(pack, active=active_judges, modality_ok, registry). That covers means from ballots, lock MACs, ballots against locks, the candidate source hash and families. res.passed must be true, and candidate_sha256 and pack_id must equal the verdict's. verdict_ok ne
08-audit/findings.jsonl:517:{"file":"08-audit/checks/I2.py","finding_ids":["R167","R703"],"fix":"Fails closed: required-examples.json must name at least one example of every rubric type (video, still, script, email, AEO, digest).","id":"P13-I2-inventory","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title"
08-audit/findings.jsonl:518:{"file":"08-audit/checks/I2.py","finding_ids":["R169","R345","R531","R170"],"fix":"Item count must equal len(ROLES_PACK). Every rubric DIMENSION needs a cite dict whose 'at' is not None or '' (0 is allowed) and a non-empty note. last_third must be non-empty and last_third_at present. Null family fails verdict_ok. The current ballots lack last_third_at, which the current core also requires.","id":"
08-audit/findings.jsonl:519:{"file":"08-audit/checks/I3.py","finding_ids":["R352","R716"],"fix":"decisions.digest_for binds the signed statement (`what`) and the signer list into the digest, so a reply approves exactly the text shown, which names the 4-or-5 score and, for films, playing both with sound at phone size. I3.py now requires each statement to say the person would post or send it as is, a 4 or 5 score and, for film
08-audit/findings.jsonl:520:{"file":"08-audit/checks/I3.py","finding_ids":["R171"],"fix":"decisions.RECORDS binds globs over the deliverables: I3-aeo binds aeo/pages/**/*, and I3-email binds email/*.eml and evidence/**. A changed page or draft changes the digest. I3 now also checks every bound file exists and is non-empty.","id":"P13-I3-bound-deliverables","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/
08-audit/findings.jsonl:521:{"file":"08-audit/checks/I3.py","finding_ids":["R172","R535"],"fix":"Same contract as H2: checklib.human passes only after decisions.status re-verifies a signed record (state 'recorded'). A bare ledger row does not clear it.","id":"P13-I3-human-pass","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.
08-audit/findings.jsonl:522:{"file":"08-audit/checks/I4.py","finding_ids":["R173"],"fix":"I4 now needs model gpt-6.2-astra (RUBRIC I4) in the scorecard, in astra.MODEL and in each transcript header. The current scorecard was made by gpt-6-astra, so I4 fails until Astra runs again; that is correct.","id":"P13-I4-model","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fix
08-audit/findings.jsonl:523:{"file":"08-audit/checks/I4.py","finding_ids":["R174","R347","R527","R717"],"fix":"Keys must equal astra.SECTIONS, each path must be exactly 08-audit/verify/astra/<section>.md (not a link, inside that folder), and the 8 hashes must be distinct. I4 re-reads each transcript's bytes: exactly one header 'model: gpt-6.2-astra' and 'sandbox: read-only' between the rulers, astra.independence() empty (com
08-audit/findings.jsonl:524:{"file":"08-audit/checks/I4.py","finding_ids":["R175"],"fix":"Every rubric row except I4 needs an Astra judgment (status in STATUSES and a non-empty reason) in the rows rebuilt from the transcripts. The gap part also needs a code record for every row and cmp rows == expected.","id":"P13-I4-row-judgments","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md"
08-audit/findings.jsonl:525:{"file":"08-audit/checks/I4.py","finding_ids":["R346"],"fix":"astra.evidence_digest now hashes every evidence tree offered to Astra (data, stack, pipelines, judge, brand, templates, pilot receipts, blind panels, gate tests, signed records); I4 requires it to equal the scorecard's value.","id":"P13-I4-evidence-staleness","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcrip
08-audit/findings.jsonl:526:{"file":"08-audit/checks/I4.py","finding_ids":["R354"],"fix":"A standalone run falls back to vrubric.load and the persisted A/checks/<id>.json records, and a missing record fails the gap part instead of crashing; verify I4 --no-rebuild runs clean. A new plant (code 5 vs Astra 2) must give a gap of 3 that the 2-point bar rejects. The I4-comparison.md write stays: it goes to the verifier's own audit
08-audit/findings.jsonl:527:{"file":"08-audit/checks/J1.py","finding_ids":["R369"],"fix":"ProgramArguments must equal exactly [{{ENGINE_ROOT}}/bin/engine, ops, run, <job>]; a calendar entry with any key beyond Weekday/Hour/Minute no longer matches; cut needs WatchPaths == [{{ENGINE_ROOT}}/assets/raw] and a positive int StartInterval; other jobs may not carry WatchPaths/StartInterval or Disabled.","id":"P13-J1-1","package":"P
08-audit/findings.jsonl:528:{"file":"08-audit/checks/J1.py","finding_ids":["R726","R725","R176","R363","R541"],"fix":"Each installed plist must have argv exactly [<resolved root>/bin/engine, ops, run, <job>] and equal the 02-stack/launchd template filled for this root/home/log dir (schedule, Disabled, everything); launchctl print must report path == the LaunchAgents plist, program == this root's bin/engine and the same argum
08-audit/findings.jsonl:529:{"file":"08-audit/checks/J1.py","finding_ids":["R180","R548"],"fix":"State path is now derived from ZS_OPS_STATE_DIR or ~/.local/state/zs-agent-business/ops/<root_id> using only opstate.root_id (no mkdir); log dir likewise derived without ops.state.log_dir.","id":"P13-J1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transc
08-audit/findings.jsonl:530:{"file":"08-audit/checks/J1.py","finding_ids":["R177","R542"],"fix":"installed_at must parse as ISO time; each watermark must parse as that job's slot key (right weekday for intel/week/aeo/digest, an inbox HH:MM in the 31-slot table); a watermark a run wrote (watermark_at/last_success_at set) must equal the newest slot a real completion row closed in runs.jsonl, an install-baseline one may not be 
08-audit/findings.jsonl:531:{"file":"08-audit/checks/J1.py","finding_ids":["R546","R727","R178","R358"],"fix":"A dry run now counts only as a start and an ok end under one run_id with the same Monday slot, model_calls 0 and no model_call row; the watermark part passes when the week watermark is the install baseline or the newest real closed slot, so a later real success may move it and a dry-run-only slot cannot.","id":"P13-
08-audit/findings.jsonl:532:{"file":"08-audit/checks/J1.py","finding_ids":["R367"],"fix":"Every receipt must be a single-line string and either sent true with exactly 'posted ts=N.N' or a 'skipped (sent within Ns)' rate-limit skip; anything else fails; the line must name its job and slot and a non-empty existing log; alert.py source must send to the 'alerts' channel.","id":"P13-J1-6","package":"P13","severity":"WARN","source
08-audit/findings.jsonl:533:{"file":"08-audit/checks/J1.py","finding_ids":["R728","R359"],"fix":"Now fails when any real (step, slot) posted twice within the 21600 s window, and requires a skip receipt whenever a real slot failed more than once; with no repeated real failure there is nothing to rate-limit (the ops alert tests cover the mechanism), so R728's demand for a skip with zero repeats is not adopted.","id":"P13-J1-8"
08-audit/findings.jsonl:534:{"file":"08-audit/checks/J1.py","finding_ids":["R551","R729","R366","R550"],"fix":"Requires the nine exact job names with non-empty steps; every step must shlex-split to `engine <pipeline> ...` or it fails; each flag (any case, short or long) must be a whole option in that command's --help, option values are skipped by the help's metavar, and leftover positionals fail unless the command lists posi
08-audit/findings.jsonl:535:{"file":"08-audit/checks/J1.py","finding_ids":["R368"],"fix":"Latest real end row per job is recomputed from data/runs.jsonl (no dry run, drill, step or receipt rows) and any status other than ok/skipped fails; the ops status part now needs set(jobs) == the nine names.","id":"P13-J1-10","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fi
08-audit/findings.jsonl:536:{"file":"08-audit/checks/J1.py","finding_ids":["R732"],"fix":"Runs `engine test --only ops -v` and requires >=30 tests, no skips, exit 0, and seven named tests (rerun no-op, catch-up once, quiet scan, alert, drill, dry run, lost state) each reported '... ok'.","id":"P13-J1-11","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md","status":"fixed","title"
08-audit/findings.jsonl:537:{"file":"08-audit/checks/K1.py","finding_ids":["R539","R181","R723","R371"],"fix":"lines_of returns (rows, bad) and every audit, sink, decision and ledger part fails on any malformed or non-object line; capped runs need an int cap > 0 and child_exit < 0 or > 128 (a signal).","id":"P13-K1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-au
08-audit/findings.jsonl:538:{"file":"08-audit/checks/K1.py","finding_ids":["R724","R543"],"fix":"Each test receipt must hold exactly one RESULT line, for its own letter, as its last non-empty line; otherwise the receipts part fails and the verdict is empty.","id":"P13-K1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.
08-audit/findings.jsonl:539:{"file":"08-audit/checks/K1.py","finding_ids":["R182"],"fix":"Parses the routine run JSON block (triggerSource, manual, status, error, startedAt - scheduledFor < 5000 ms) and requires the pilot's routines.ledger.jsonl to hold that routine id as 'ran' with the same dueAt/startedAt/endedAt.","id":"P13-K1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md
08-audit/findings.jsonl:540:{"file":"08-audit/checks/K1.py","finding_ids":["R544","R545"],"fix":"Counts event=start rows (>=20) and judges only billing_vars_in_child_env, which must be a present empty list on each start row.","id":"P13-K1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"child-start count not from start rows; parent-env names w
08-audit/findings.jsonl:541:{"file":"08-audit/checks/K1.py","finding_ids":["R183"],"fix":"Every sink row's tool and args must equal a user-approved payload in the pilot's data/decisions/*.ndjson and no user-denied one; receipt c's allowed row must be in the sink file and match an approval.","id":"P13-K1-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md","status":"fixed","title":
08-audit/findings.jsonl:542:{"file":"08-audit/checks/K1.py","finding_ids":["R719","R365","R185"],"fix":"Uses the capture-time 'resolved:' JSON in receipt d keyed by api.anthropic.com and matches IPv4 or bracketed IPv6 connection addresses against it; no socket lookup at verify time.","id":"P13-K1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/tran
08-audit/findings.jsonl:543:{"file":"08-audit/checks/K1.py","finding_ids":["R718","R184","R360","R538"],"fix":"Each of a-e passes on its own verified evidence or counts as a FAIL; an all-PASS pilot passes without g or closure; d's claimed child count is recomputed from audit start rows up to the capture time instead of a fixed 53.","id":"P13-K1-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcrip
08-audit/findings.jsonl:544:{"file":"08-audit/checks/K1.py","finding_ids":["R361","R721","R187"],"fix":"b passes only on PASS or a recorded FAIL; g must name exactly the non-passing set and every non-pass must be a FAIL. On current receipts K1 now fails honestly because b is PARTIAL and not named in g.","id":"P13-K1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-JK.md; 08-aud
08-audit/findings.jsonl:545:{"file":"08-audit/checks/K1.py","finding_ids":["R189","R547"],"fix":"pilot.py is no longer run; closure reads server.pid with os.kill(pid, 0) and lists processes for an openmausbot.ts serve command, both read-only.","id":"P13-K1-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixe
08-audit/findings.jsonl:546:{"file":"08-audit/checks/K1.py","finding_ids":["R720","R549","R186","R370"],"fix":"lsof must exit 1 with empty output (nothing listening), tailscale serve status must exit 0 and list neither :18900 nor :18899; the closure part runs whenever a check did not pass.","id":"P13-K1-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/revi
08-audit/findings.jsonl:547:{"file":"08-audit/checks/K1.py","finding_ids":["R540","R722","R188"],"fix":"Engines may be only claude and codex (claude on); the only MCP server is inert-sink, pointing at this sink; every feature off; no composio/tunnel/relay/cloud/analytics/telemetry/funnel key on anywhere in config.json; no billing names and a positive ZS_PILOT_TOKEN_CAP in enabled engine environments. R722's 'codex must also 
08-audit/findings.jsonl:548:{"file":"08-audit/checks/K1.py","finding_ids":["R730","R372","R552"],"fix":"Finds the installed 3.12 with `uv python find --offline` and runs it with -B and PYTHONDONTWRITEBYTECODE=1 (no uv run); requires >=50 run, an OK line and no skips or expected failures. git runs with --no-optional-locks, grep must exit 0 or 1, and only paths under 03-pipelines/verify/ are exempt.","id":"P13-K1-14","package"
08-audit/findings.jsonl:549:{"file":"03-pipelines/verify/astra.py","finding_ids":["R208"],"fix":"astra.MODEL is now gpt-6.2-astra and assemble/read refuse any other model marker. needs: 08-audit/checks/I4.py: compare data['model'] against astra.MODEL instead of the literal 'gpt-6-astra'.","id":"P13-AS-1","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title"
08-audit/findings.jsonl:550:{"file":"03-pipelines/verify/astra.py","finding_ids":["R207","R386"],"fix":"parse_answer decodes with JSONDecoder.raw_decode from each '{' and takes the last valid astra answer; tested with '{' inside a reason.","id":"P13-AS-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fix
08-audit/findings.jsonl:551:{"file":"03-pipelines/verify/astra.py","finding_ids":["R740","R193","R380","R559"],"fix":"independence now scans the full multi-line exec command (_FORBID_CMD) and every listed output path (_FORBID_OUT) up to the next turn marker; planted find/cat/python reads are flagged, the 8 real transcripts are clean.","id":"P13-AS-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:552:{"file":"03-pipelines/verify/astra.py","finding_ids":["R209","R558"],"fix":"A launch receipt records o_digest, rubric sha and an evidence_digest over the rehearsal, blind, judge-run and gate-test trees plus recorded decisions; read() adds a stale-evidence problem on any mismatch, which I4 already fails on.","id":"P13-AS-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:553:{"file":"03-pipelines/verify/astra.py","finding_ids":["R379","R741","R563"],"fix":"_rows_of marks a row invalid unless it has a known status, at least 2 existing evidence paths and a reason of 12+ chars; problems block I4; table cells are sanitised.","id":"P13-AS-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/tran
08-audit/findings.jsonl:554:{"file":"03-pipelines/verify/astra.py","finding_ids":["R742"],"fix":"read() takes the last ```json fence with schema astra-v1.","id":"P13-AS-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"read() takes the first json fence, so a quoted block can spoof data","verdict":"Real"}
08-audit/findings.jsonl:555:{"file":"03-pipelines/verify/astra.py","finding_ids":["R192"],"fix":"read() re-hashes each transcript, rebuilds rows from the transcripts, reports a problem on any status difference and replaces data['rows'] with the rebuilt rows.","id":"P13-AS-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"row statuses in the scoreca
08-audit/findings.jsonl:556:{"file":"03-pipelines/verify/cli.py","finding_ids":["R206","R567"],"fix":"Fixed in astra.py: run() writes the process exit into a per-section receipt; assemble reads exits from the receipts and adds a problem for a missing or nonzero exit.","id":"P13-CLI-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-d
08-audit/findings.jsonl:557:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R374"],"fix":"parts() adds a failing part when no part line matched and when the command was not ok; the regex also accepts bare tags.","id":"P13-CL-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"parts() passes when no PASS/FAIL line matched or the comman
08-audit/findings.jsonl:558:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R737","R201","R378","R565"],"fix":"detect raises MeasureError on a missing file or failed ffmpeg run (the check crashes and scores 0) and returns [] only on a clean run; loudness returns None when the command failed.","id":"P13-CL-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-au
08-audit/findings.jsonl:559:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R738"],"fix":"checklib/daylib/capmeasure now re-measure: daylib.qc_part never credits a producer 'pass' (a producer fail still fails; every REQUIRED_QC id must have a named measurement in daylib.MEASURED, bound to the final's SHA-256); capmeasure adds caption rows and an OCR read-back scored against the cue text; D2 adds daylib.end_hold_par
08-audit/findings.jsonl:560:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R560"],"fix":"checklib.pytest_part(..., require=) requires each named test to have run and PASSED (skipped, xfailed, deselected, errored or missing all fail). B1 B2 B3 B4 B5 D8 E3 HG2 HG7 I3 pass their *_REQUIRED tuples. Tests: PytestPartTests incl. test_every_row_that_runs_pytest_names_its_tests.","id":"P13-CL-4","package":"P13","severity"
08-audit/findings.jsonl:561:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R385"],"fix":"tests_part sums 'Ran N', subtracts skipped and expected failures, and requires real >= min_tests.","id":"P13-CL-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"tests_part counts skipped and expected-failure tests as real","verdict":"Real"}
08-audit/findings.jsonl:562:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R195"],"fix":"human() now returns waiting when no re-verified decisions record id is named, so a bare ledger row cannot clear it. needs: 08-audit/checks/B3.py, C1.py, D6.py, daylib.py: verify the EXTERNAL gate-ledger approval (B3-gate-approval, C1-watchlist-approval, D6-private-tick) and pass record_ids, else those rows stay waiting.","id":
08-audit/findings.jsonl:563:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R744"],"fix":"shared.dec comes from decisions.refresh -> status -> verify_row, which re-verifies the signed Slack record; the state 'recorded' exists only after that verification.","id":"P13-CL-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"false","title":"human() trusts s
08-audit/findings.jsonl:564:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R383","R204"],"fix":"jev_noul runs with envsafe.clean_env keeping only TYPESAFE_API_KEY, needs exactly one image and an answer for every question. The 'spend' part of R204 is false: one bounded Jev call is allowed.","id":"P13-CL-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-au
08-audit/findings.jsonl:565:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R743","R202","R384","R557"],"fix":"manifest_part resolves only base/p, fails missing outputs, missing hashed inputs, non-dict entries and outputs without a path, and hashes through ctx.sha.","id":"P13-CL-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcri
08-audit/findings.jsonl:566:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R739","R377","R194","R555","R556"],"fix":"panel_part reads the sealed key and every ballot, recomputes role means, and requires roster-matching families, mean >= 4.4, each dimension >= 4.0, a win over all four controls, cites and last_third, a re-hashed candidate source and 3+ passing families. It is not yet exercised on a real blind run.",
08-audit/findings.jsonl:567:{"file":"03-pipelines/verify/cli.py","finding_ids":["R747","R554","R553"],"fix":"The nightly alert is the documented design: one line to the internal #agent-alerts channel (allowed without approval), only on `--all` without `--run`, never in the acceptance run or a check; it is now also written to alert.txt. --post-card is an explicit operator command that no check calls.","id":"P13-CLI-1","packag
08-audit/findings.jsonl:568:{"file":"03-pipelines/verify/cli.py","finding_ids":["R205"],"fix":"_nightly takes offline: it always writes the alert line to alert.txt next to the dated score and sends nothing under --offline.","id":"P13-CLI-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"`verify --all --offline` still sends the Slack alert","verdict
08-audit/findings.jsonl:569:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R376","R562","R190"],"fix":"A clean record now needs the transcript inside the repo, a sibling .exit of 0, every token in Sol's final message, no BLOCK/WARN lines there, and a last line 'VERDICT: CLEAN' (both check_record and check_core); tests updated and pass.","id":"P13-CG-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/r
08-audit/findings.jsonl:570:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R734","R375","R191"],"fix":"Sol's output must name the file (or a core member), each listed finding must be closed and name the file, and no open BLOCK finding naming the file may remain; tests updated and pass.","id":"P13-CG-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/c
08-audit/findings.jsonl:571:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R733"],"fix":"codegate._authenticate_session checks the transcript's session id against ~/.codex/sessions (override ZS_CODEX_SESSIONS): the stored session ran gpt-6.1-sol read-only, completed, and its final message equals the transcript's final message. A store or rollout inside the audited repo is refused (_inside). Test: test_a_session_st
08-audit/findings.jsonl:572:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R736","R196","R566","R373"],"fix":"all_of materialises parts, fails an empty list ('no check part ran') and adds a failing part when any jsonl parse error was seen.","id":"P13-CX-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit
08-audit/findings.jsonl:573:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R746","R199","R382","R564"],"fix":"jsonl keeps only dict rows and records each malformed or non-object line (file:line, redacted) in ctx.parse_errors, which fails all_of.","id":"P13-CX-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08
08-audit/findings.jsonl:574:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R197"],"fix":"The sha cache key is (resolved path, inode, size, mtime_ns), statted on every call.","id":"P13-CX-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"sha cache serves stale hashes after a file changes","verdict":"Real"}
08-audit/findings.jsonl:575:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R735","R198","R381"],"fix":"sh re-runs a command the same check already ran (cache only across checks within one run).","id":"P13-CX-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-
08-audit/findings.jsonl:576:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R203","R745"],"fix":"_env re-applies envsafe.tool_env after merging extra, and _run refuses any argv naming a billed API host.","id":"P13-CX-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"tool subprocesses in
08-audit/findings.jsonl:577:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R200","R561"],"fix":"_run keeps full output, sets truncated when it exceeds MAX_KEEP, and Cmd.ok is false when truncated.","id":"P13-CX-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"output is truncated y
08-audit/findings.jsonl:578:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R387"],"fix":"Cmd keeps stdout separately and json() parses stdout first.","id":"P13-CX-7","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"Cmd.json parses stderr mixed into stdout","verdict":"Real"}
08-audit/findings.jsonl:579:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R210","R569"],"fix":"daylib.qc_part requires every REQUIRED_QC entry, binds it to the final's SHA-256 and never credits a producer 'pass'; caption offset, safe zone, font, contrast, row count and text are re-measured by capmeasure (D3 caption_parts, caption_file_parts). Tests: DaylibQcTests, CapmeasureOcrTests.","id":"P13-daylib-qc","package"
08-audit/findings.jsonl:580:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R398","R211"],"fix":"container_parts now probes proxy-480.mp4 with checklib.probe: it needs a video stream, 480 on one side and a size above 0 and at most 4 MB. Manifest inputs must be dicts with a path. The path must stay lexically inside the engine root (assets/ is a symlink). It is then re-hashed, and both source-footage and script roles m
08-audit/findings.jsonl:581:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R212","R388","R570"],"fix":"human_tick_pending now runs qc.tick.verify_tick(final_v1, Store(root), identity.load(root), rehearsal=False). That call checks registration, card, approval, audit row, cross-check and hash chain for v1's exact bytes. It fails closed on any exception. On the real tree it is pending ('no registered request covers thi
08-audit/findings.jsonl:582:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R213","R389","R577"],"fix":"RECORDS binds more files. D8 adds rights.json, captions.vtt, caption-ig.txt, caption-tiktok.txt and proof-shot.png. G1 adds HUMAN-needed.json, claim-check.json and the aeo/pages/** and aeo/evidence/** globs. I3-aeo adds aeo/pages/**. I3-email adds HUMAN-needed.json, claims.json, email/*.eml and email/evidence/**
08-audit/findings.jsonl:583:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R390"],"fix":"bound_files keeps a glob with no matches as missing. missing_files() feeds verify_row, which fails, and record(), which refuses. Test: missing bound file fails closed.","id":"P13-dec-missing","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A mi
08-audit/findings.jsonl:584:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R214","R568"],"fix":"post_card runs only when the operator runs the explicit 'verify decisions --post-card' command, and it posts to the internal #agent-inbox channel. run_all and the checks never call it. The card is the carrier that the rubric's signed record needs.","id":"P13-dec-post","package":"P13","severity":"BLOCK","source":"08-aud
08-audit/findings.jsonl:585:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R578"],"fix":"record() refuses unless channel == CHANNEL and a logged card row has that channel and thread_ts. Test: reply outside a logged card thread is refused. The forgeries test now asserts that no 'recorded' rows exist.","id":"P13-dec-channel","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deep
08-audit/findings.jsonl:586:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R576"],"fix":"The rubric's record contract is exactly a Slack reply 'approve <digest>' from an allowlisted ID. The digest binds a card statement that names the threshold (4 or 5 of 5, 90 s timed). decisions.verify_row checks that contract. A different shape would need a RUBRIC.md change.","id":"P13-dec-structured","package":"P13","severity
08-audit/findings.jsonl:587:{"file":"03-pipelines/verify/findings.py","finding_ids":["R392","R215","R574"],"fix":"In the new _status the leading verdict word decides. 'false' gives false. 'partial' or 'partly' gives partial. not fixed, unresolved, open, pending, deferred, todo, won't fix, person, not mine and not done give open. Anything unrecognised gives open. The paragraph layout allows trailing text after the verdict and
08-audit/findings.jsonl:588:{"file":"03-pipelines/verify/findings.py","finding_ids":["R216","R579"],"fix":"The new final_answer() takes the text between the last 'codex' line and 'tokens used', or the repeat after the token count. review_row and parse_rerun use it. Test: final answer excludes the prompt.","id":"P13-find-answer","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md;
08-audit/findings.jsonl:589:{"file":"03-pipelines/verify/findings.py","finding_ids":["R394","R218"],"fix":"Rerun IDs stay P11R-*, distinct from the P11-F audit. They close only through an optional P11R-fixes.md, so P11R-B1..B3 are open BLOCKs now. Final-answer extraction works on either side of 'tokens used'.","id":"P13-find-rerun","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-
08-audit/findings.jsonl:590:{"file":"03-pipelines/verify/findings.py","finding_ids":["R393","R217","R572"],"fix":"compile_findings reconciles Sol bullet counts per severity (sol_counts) against the fixes rows. Each shortfall becomes an open row {pk}-{S}-unaccounted-{k}. It counts per severity because P09/P12 number rows across severities. Test: Sol BLOCK with no fixes row is open. Real compile: no unaccounted rows. Note: fin
08-audit/findings.jsonl:591:{"file":"03-pipelines/verify/findings.py","finding_ids":["R395"],"fix":"runner.held_tracked counts a tracked BLOCK as open unless every tracked_by row passed. A TRACKED id missing from the compile becomes an open BLOCK.","id":"P13-find-tracked","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A tracked BLOCK counted 
08-audit/findings.jsonl:592:{"file":"03-pipelines/verify/findings.py","finding_ids":["R575"],"fix":"read() turns a malformed or non-dict line into an open BLOCK row '{FINDINGS}:{n}'. summary uses .get. Test: damaged findings line fails closed.","id":"P13-find-malformed","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"A damaged findings.jsonl
08-audit/findings.jsonl:593:{"file":"03-pipelines/verify/index.py","finding_ids":["R220"],"fix":"_row_link uses html.escape(quote(p, safe='/')). check() unquotes the path and rejects any scheme, netloc, query or fragment. Spot test: 'a#b.txt' is encoded as a%23b.txt and builds ok.","id":"P13-idx-url","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md","status":"fixed","title":"I
08-audit/findings.jsonl:594:{"file":"03-pipelines/verify/index.py","finding_ids":["R219","R582"],"fix":"The new _Links parser covers: CSS url() and @import in <style> and style attributes, every <link href>, on* handlers (counted as scripts), src/srcset/poster/data/action/formaction/background/xlink:href/manifest/ping and non-<a> href, meta refresh, and URL-like <a> hrefs. Targets must resolve inside the root. rel_to no long
08-audit/findings.jsonl:595:{"file":"03-pipelines/verify/index.py","finding_ids":["R401"],"fix":"At phase 2 and above, check() requires every a_files(root) entry in the manifest evidence.","id":"P13-idx-complete","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"The index did not prove it lists every output","verdict":"Real"}
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares
08-audit/findings.jsonl:597:{"file":"03-pipelines/verify/runner.py","finding_ids":["R221","R396","R571"],"fix":"When waiting_on_person is set, run_check forces passed False and status waiting. score counts waiting rows as gated and keeps them out of failed. Test: waiting beats a machine pass. A generic rule that HUMAN in row.methods needs a record marker would need checklib.human to stamp one. needs: 03-pipelines/verify/chec
08-audit/findings.jsonl:598:{"file":"03-pipelines/verify/runner.py","finding_ids":["R399"],"fix":"With write False, run_all skips clear_outputs, mkdir, decisions.refresh (it uses decisions.status), the DB rebuild and the phase-1 index. run_check does not write check JSON. record_sha256 falls back to sha256_json. ZS_ENGINE_ROOT is restored in finally.","id":"P13-run-write-false","package":"P13","severity":"BLOCK","source":"08
08-audit/findings.jsonl:599:{"file":"03-pipelines/verify/runner.py","finding_ids":["R391"],"fix":"run_all takes findings from findings.compile_findings, not read(). Real compile open BLOCKs: P05-B4 (needs a person), P11R-B1..B3. Tracked: P03-B5, P03-B6, P04-B3, P04-B7.","id":"P13-run-findings","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"ru
08-audit/findings.jsonl:600:{"file":"03-pipelines/verify/runner.py","finding_ids":["R222","R397"],"fix":"After writing, run_all builds the phase-2 index and checks it. On failure, pass is False, the outputs are written again and the index is rebuilt.","id":"P13-run-index","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-b.
08-audit/findings.jsonl:601:{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R402","R581"],"fix":"Fixed in this round: vrubric keeps escaped '\\|' in cells and requires a positive weight on scored rows (the real rubric loads 46 rows totalling 100). Still open: needs: 01-plan/RUBRIC.md: C1 Judge 'CMD plus HUMAN' and the human list. I may never edit that file.","id":"P13-rubric-c1","package":"P13","severity":"WARN","so
08-audit/findings.jsonl:602:{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R580"],"fix":"codegate.core_members binds the SHA-256 of RUBRIC.md. Any edit, including a row-ID swap, voids the core review record, and every row then scores 0.","id":"P13-rubric-ids","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"false","title":"A rubric row ID could be s
08-audit/findings.jsonl:603:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R748"],"fix":"#agent-inbox (C0CGC45FS2E) is one of the four internal bot channels that need no approval, and the card is the carrier a person replies to. post_card runs only on an explicit `engine verify --post-card` (cli.py), never inside run_all or a check.","id":"P13-B2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/rev
08-audit/findings.jsonl:604:{"file":"03-pipelines/verify/runner.py","finding_ids":["R749"],"fix":"run_check now coerces any 'passed' that is not exactly True to False before scoring; would_pass uses `is True`. Test test_a_string_false_is_not_a_pass.","id":"P13-B2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"a truthy non-True 'passed' (e.g.
08-audit/findings.jsonl:605:{"file":"03-pipelines/verify/runner.py","finding_ids":["R750"],"fix":"New runner.human_records_pending: a HUMAN row whose records are in decisions.RECORDS (D8, G1, H2, I3, HG9) is forced to waiting, 0 points, unless decisions.status re-verified every one on Slack (state recorded). B3, D6 and E2 carry their record in another pipeline's ledger and stay checked by their own checks through checklib.hu
08-audit/findings.jsonl:606:{"file":"03-pipelines/verify/runner.py","finding_ids":["R751"],"fix":"score() now fails the run unless I4 ran and its 'Astra's total is within 2 points' part held (RUBRIC line 15); I4 failing only on its other parts still just loses its 2 points. totals carry astra_gap_ok and astra_gap. Test test_an_astra_gap_over_two_fails_the_run_at_98.","id":"P13-B2-4","package":"P13","severity":"BLOCK","source
08-audit/findings.jsonl:607:{"file":"03-pipelines/verify/runner.py","finding_ids":["R752"],"fix":"run_all already rebuilds with findings.compile_findings(root) from the review files; a missing or incomplete package review makes hard gate HG9 red (HG9.py review-completeness part), which fails the run.","id":"P13-B2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","statu
08-audit/findings.jsonl:608:{"file":"03-pipelines/verify/findings.py","finding_ids":["R753"],"fix":"parse_fixes now leaves a fixed-reading verdict open when the row records no fix (every real fixed row has one, so the compiled set is unchanged). 'not confirmed' already mapped to open. REAL/CONFIRMED with a recorded fix stays fixed: it is the builders' documented convention for a confirmed-and-fixed finding.","id":"P13-B2-6",
08-audit/findings.jsonl:609:{"file":"03-pipelines/verify/findings.py","finding_ids":["R754"],"fix":"A table row with no header seen, whose first cell is a finding id (B1, W-2), is read as id | finding | verdict | fix. A Sol BLOCK with no fixes row was already an open 'unaccounted' BLOCK via sol_counts. Test test_a_headerless_table_and_a_verdict_with_no_fix.","id":"P13-B2-7","package":"P13","severity":"BLOCK","source":"08-aud
08-audit/findings.jsonl:610:{"file":"03-pipelines/verify/findings.py","finding_ids":["R755"],"fix":"final_answer returns the text before 'tokens used' whenever it is non-empty; checked: the finding's own example returns the BLOCK bullet.","id":"P13-B2-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"parse_rerun only reads text after 'tokens us
08-audit/findings.jsonl:611:{"file":"03-pipelines/verify/findings.py","finding_ids":["R756"],"fix":"review_row now needs a BLOCK/WARN/NIT bullet or an explicit 'No findings' line in the final answer; all 12 real reviews still read complete. Test test_a_usage_footer_alone_is_not_a_final_answer.","id":"P13-B2-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fix
08-audit/findings.jsonl:612:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R757"],"fix":"qc_part is one extra part; D1 to D5 each measure the file themselves in the same all_of (ffprobe container_parts, ebur128 in D5, whisper-cli WER in D3, silence/black/freeze in D2), so a fake qc.json cannot pass a row.","id":"P13-B2-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-co
08-audit/findings.jsonl:613:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R758"],"fix":"human_tick_pending now calls qc.tick.verify_tick on the exact v1 final-9x16.mp4 bytes (registered request, Slack card, allowed approver, audit row, hash chain); a bare ledger row does not clear it.","id":"P13-B2-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"f
08-audit/findings.jsonl:614:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R759"],"fix":"verify_row returns False on any missing bound file before the digest test, and record() refuses it, so status() can never return recorded while a bound file is absent.","id":"P13-B2-12","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"digest 'miss
08-audit/findings.jsonl:615:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R760"],"fix":"container_parts already requires both roles source-footage and script to re-hash, rejects paths that leave the repo (lexical check), and D1's footage_part ffprobes the source-footage for a video stream; footage lives under assets/, so 'inside the version dir' is not a rubric requirement.","id":"P13-B2-13","package":"P13","severi
08-audit/findings.jsonl:616:{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R761"],"fix":"vrubric.WEIGHTS pins the 37 row ids and weights from RUBRIC.md; load() raises RubricError on any other set or an unknown gate. Test test_moving_points_between_rows_is_refused (drop B3, A1 2->5).","id":"P13-B2-14","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fix
08-audit/findings.jsonl:617:{"file":"03-pipelines/verify/runner.py","finding_ids":["R762"],"fix":"score() already excludes ids in waiting_on_person from failed_rows (test_waiting_is_zero_and_listed).","id":"P13-B2-15","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"waiting rows listed in failed_rows","verdict":"No change needed"}
08-audit/findings.jsonl:618:{"file":"03-pipelines/verify/checklib.py","fix":"human(external=True) is passed by B3, D6, E2 and C1 only after the check re-verified the carrier; a bare call still waits.","id":"P13S-B1","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"B3, D6, E2 cannot pass after external approvals verify","verdict":"Real"}
08-audit/findings.jsonl:619:{"file":"03-pipelines/verify/runner.py","fix":"ASTRA_MANDATORY: scorecard exists, not stale, 8 sections independent, judgment given, gap, differences explained, no code pass over Astra fail, total equals sum; any one failing fails the run.","id":"P13S-B2","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Acceptance n
08-audit/findings.jsonl:620:{"file":"03-pipelines/verify/codegate.py","fix":"Session authenticated against the Codex session store (id, model, read-only, completed, final message equal).","id":"P13S-B3","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reviewer identity from editable transcript text","verdict":"Real"}
08-audit/findings.jsonl:621:{"file":"03-pipelines/verify/codegate.py","fix":"confirm_transcript is required: a Sol session whose final message names the token of the final bytes and ends VERDICT: CLEAN.","id":"P13S-B4","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"fixed-after-escalation skips the exact-byte token","verdict":"Real"}
08-audit/findings.jsonl:622:{"file":"08-audit/checks/HG9.py","fix":"Real, not closable here: the reviewed-file manifests must come from the P01-P12 reviews made at the time; writing them now would be a made-up binding. Stays open as P13-HGb-9.3.","id":"P13S-B5","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"open","title":"P01-P12 reviews have no reviewed-so
08-audit/findings.jsonl:623:{"file":"03-pipelines/verify/astra.py","fix":"evidence_digest hashes every tree offered to Astra.","id":"P13S-B6","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Astra freshness omits offered evidence","verdict":"Real"}
08-audit/findings.jsonl:624:{"file":"03-pipelines/verify/decisions.py","fix":"digest_for binds id, rubric, what, sorted who and files.","id":"P13S-B7","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Approval digest omits the approved statement","verdict":"Real"}
08-audit/findings.jsonl:625:{"file":"03-pipelines/verify/daylib.py","fix":"capmeasure.py measures safe zone, font, contrast and onset from the final.","id":"P13S-B8","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"QC trusts producer pass fields","verdict":"Real"}
08-audit/findings.jsonl:626:{"file":"03-pipelines/verify/checklib.py","fix":"_judge_from_ballot validates six dimensions, bounds, forced ranking and citations; pack authenticated by ledger.","id":"P13S-B9","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Ballot recomputation skips schema","verdict":"Real"}
08-audit/findings.jsonl:627:{"file":"03-pipelines/verify/checklib.py","fix":"panel_part(examples=) needs the newest pack whose candidate digest equals each shipped asset; C2, C4, G1, G2 pass examples.","id":"P13S-B10","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Panel not tied to the delivered example","verdict":"Real"}
08-audit/findings.jsonl:628:{"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}
08-audit/findings.jsonl:629:{"file":"08-audit/checks/HG8.py","fix":"HG8 runs a second pass with Ctx.nocache and an empty A and compares.","id":"P13S-B12","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 empty rebuild inferred from refreshed records","verdict":"Real"}
08-audit/findings.jsonl:630:{"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}
08-audit/findings.jsonl:631:{"file":"03-pipelines/verify/findings.py","fix":"Duplicate disposition ids become open BLOCK rows; counts are of distinct ids.","id":"P13S-B14","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reconciliation compares counts","verdict":"Real"}
08-audit/findings.jsonl:632:{"file":"08-audit/checks/HG4.py","fix":"HG4 parses the pilot receipts and fails on a connection to an address a denied host resolved to; it is red now.","id":"P13S-B15","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG4 ignores pilot network evidence","verdict":"Real"}
08-audit/findings.jsonl:633:{"file":"03-pipelines/verify/runner.py","fix":"flock on 08-audit/verify/run.lock; the CLI exits 2.","id":"P13S-W1","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run-wide lock","verdict":"Real"}
08-audit/findings.jsonl:634:{"file":"03-pipelines/verify/decisions.py","fix":"post_card passes envsafe.tool_env().","id":"P13S-W2","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"post_card inherits the environment","verdict":"Real"}
08-audit/findings.jsonl:635:{"file":"08-audit/checks/I4.py","fix":"ctx.sha on scorecard, transcripts, receipts; ctx.art on the comparison; index lists A/checks/*.md.","id":"P13S-W3","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"I4 reads evidence outside tracking","verdict":"Real"}
08-audit/findings.jsonl:636:{"file":"03-pipelines/verify/tests/test_verify.py","fix":"89 tests: run_all on an isolated root, run lock, CLI exit codes, external approvals.","id":"P13S-W4","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run_all or CLI tests","verdict":"Real"}
08-audit/findings.jsonl:637:{"file":"08-audit/checks/E4.py","fix":"JevLib tests now take `store=` (a temp root); `jevlib.ask(..., store=)`. 59 stills tests pass and `data/runs.jsonl` does not grow when they run; 30 rows the old tests wrote were removed.","id":"P13-E4-29","package":"P13","severity":"BLOCK","source":"08-audit/reviews/FIXLOOP.md","status":"fixed","title":"Fixed: stills tests no longer log Jev calls into the rea
08-audit/findings.jsonl:638:{"file":"08-audit/checks/F1.py","fix":"`stills/check.py` files gate keeps a set of bad files and goes on; test `test_a_broken_cover_does_not_hide_the_slide_gates`. cover-02 redesigned and re-audited (15 of 15 gates).","id":"P13-F1-stills-gates","package":"P13","severity":"BLOCK","source":"08-audit/reviews/FIXLOOP.md","status":"fixed","title":"Fixed: a bad cover no longer hides the slide gates","ve
08-audit/findings.jsonl:639:{"file":"08-audit/checks/E2.py","fix":"New `03-pipelines/product/claimcheck.py` and `engine product claimcheck`: one Sol call and one Jev call per claim, planted false claim X99 must be rejected, `claimcheck.json` bound to claims, scenes, fidelity and films; E2.py re-validates it (`validate`) from the shipped files and the run log. v1 and v2 pass. Tests in `product/tests/test_claimcheck.py`. The c
08-audit/findings.jsonl:640:{"file":"08-audit/checks/G1.py","fix":"`TickMode` tests in `03-pipelines/aeo/tests/test_aeo_pages.py` use an isolated copy; the old test that asserted the shipped claims stay unticked is removed. `engine test --only aeo`: 39 pass.","id":"P13-G1-aeo-tests","package":"P13","severity":"BLOCK","source":"08-audit/reviews/FIXLOOP.md","status":"fixed","title":"Fixed: AEO tick tests use isolated fixtures"
08-audit/findings.jsonl:641:{"file":"08-audit/checks/G1.py","fix":"G1 accepts only ticks that name Meagan. `verify/decisions.py` binds each claims.md with its tick column blank (`tickless`, `blank_tick_cells`, `file_hash`) for records G1-claims-aeo and I3-aeo, so the signed digest covers the claim text, evidence and agent verdict while her later ticks do not void it. 7 tests in `verify/tests/test_decision_ticks.py`.","id":"P
08-audit/reviews/P13-fixes.md:1:# P13 round fixes
08-audit/reviews/P13-fixes.md:3:Rows here update findings of this build's own review rounds (P13), which live in `08-audit/findings.jsonl`. A row replaces the status, verdict and fix of the ledger finding with the same id (`03-pipelines/verify/findings.py`, `ROUND_FIXES`). Nothing here edits the ledger by hand: `bin/engine verify findings --compile` writes it.
08-audit/reviews/P13-fixes.md:12:| K1-13 | analytics off and 'Ask every time' never read from the pilot's settings; serve flag regex false-fails --no-tunnel | REAL (partly) | 'Ask every time' is read from bots.json and the serve regex rejects only enabling flags (earlier round). Analytics off stays a named gap: PostHog is client side in the web UI and its opt-out is in the browser, so no byte on the server proves it; `pilot.py ch
08-audit/reviews/P13-fixes.md:13:| HGb-9.3 | Package reviews are not bound to the current engine and gate file bytes | REAL, open | Support is built, the records are not: `findings.confirmation()` reads `08-audit/reviews/confirm/Pnn-confirm.json` (a file-hash manifest plus a read-only gpt-6.1-sol transcript that prints `manifest@<16 hex>` and ends VERDICT: CLEAN), enforces that every listed file still hashes as recorded, and `com
08-audit/reviews/P13-fixes.md:14:| find-source-binding | Review records are not bound to the reviewed file hashes or commit | REAL, open | Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's. |
08-audit/reviews/P13-fixes.md:20:| run-hg8-empty | HG8 does not rebuild from an empty O/ | REAL | Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record). |

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import subprocess, sys, types, json, hashlib, re, fnmatch
from pathlib import PurePosixPath
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/rev/safe-read.py'\\''
def masked(rel, start=None, end=None):
    argv = [sys.executable, reader, rel]
    if start is not None: argv += [str(start), str(end)]
    result = subprocess.run(argv, check=True, capture_output=True, text=True)
    return '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in result.stdout.splitlines()) + '\\''\\n'\\''
vfs = {}
class MemoryPath:
    def __init__(self, path): self.value = str(path)
    def __str__(self): return self.value
    def __truediv__(self, part): return MemoryPath(str(PurePosixPath(self.value) / str(part)))
    @property
    def stem(self): return PurePosixPath(self.value).stem
    @property
    def parts(self): return PurePosixPath(self.value).parts
    def is_absolute(self): return PurePosixPath(self.value).is_absolute()
    def is_file(self): return self.value in vfs
    def read_text(self, **kw): return vfs[self.value]
    def with_suffix(self, ext): return MemoryPath(str(PurePosixPath(self.value).with_suffix(ext)))
    def resolve(self): return self
    def relative_to(self, base): return PurePosixPath(self.value).relative_to(str(base))
    def glob(self, pattern):
        prefix = self.value + '\\''/'\\''
        return [MemoryPath(k) for k in vfs if k.startswith(prefix) and '\\''/'\\'' not in k[len(prefix):] and fnmatch.fnmatch(k[len(prefix):], pattern)]
def mod(name):
    value = types.ModuleType(name); sys.modules[name] = value; return value
lib = mod('\\''_lib'\\''); lib.__path__ = []
hashmod = mod('\\''_lib.hashing'\\'')
hashmod.sha256_file = lambda p: hashlib.sha256(vfs[str(p)].encode()).hexdigest()
hashmod.canonical_json = lambda v: json.dumps(v, sort_keys=True, separators=('\\'','\\'', '\\'':'\\'')).encode()
hashmod.sha256_json = lambda v: hashlib.sha256(hashmod.canonical_json(v)).hexdigest()
atomic = mod('\\''_lib.atomic'\\''); atomic.atomic_write_bytes = lambda p, b: None
verify = mod('\\''verify'\\''); verify.__path__ = []
gate = mod('\\''verify.codegate'\\''); verify.codegate = gate
gate.check_record = lambda *a: types.SimpleNamespace(ok=True, reason='\\''valid gate assumed'\\'', record={'\\''verdict'\\'': '\\''clean'\\''})
gate.check_core = lambda *a: types.SimpleNamespace(ok=True, reason='\\''valid core gate assumed'\\'')
gate._check_transcript = lambda *a: (True, '\\''valid confirmation assumed'\\'')
find = mod('\\''verify.findings'\\''); verify.findings = find
exec(compile(masked('\\''03-pipelines/verify/findings.py'\\''), '\\''masked-findings'\\'', '\\''exec'\\''), find.__dict__)
find.Path = MemoryPath
checklib = mod('\\''verify.checklib'\\''); verify.checklib = checklib
exec(compile(masked('\\''03-pipelines/verify/checklib.py'\\'', 183, 204), '\\''masked-human'\\'', '\\''exec'\\''), checklib.__dict__)
hg = mod('\\''hg9_under_review'\\'')
exec(compile(masked('\\''08-audit/checks/HG9.py'\\''), '\\''masked-HG9'\\'', '\\''exec'\\''), hg.__dict__)
rubric = masked('\\''01-plan/RUBRIC.md'\\'')
ids = sorted(set(re.findall(r'\\''"'^'"\\| ([A-Z]+\\d+) \\|'\\'', rubric, re.M)))
root = MemoryPath('\\''/virtual'\\'')
def put(rel, text): vfs[str(root / rel)] = text
class Ctx:
    def __init__(self):
        self.root = root
        self.shared = types.SimpleNamespace(rows=[types.SimpleNamespace(id=i) for i in ids], dec={})
    def text(self, rel): return vfs.get(str(root / rel), '\\'''\\'')
    def jsonl(self, rel, strict=False): return [json.loads(line) for line in self.text(rel).splitlines() if line.strip()]
    def all_of(self, parts):
        return {'\\''passed'\\'': all(ok for _,ok,_ in parts), '\\''observed'\\'': '\\''probe'\\'', '\\''parts'\\'': [{'\\''name'\\'': n, '\\''ok'\\'': ok, '\\''detail'\\'': d} for n,ok,d in parts]}
    def waiting(self, observed, who, **kw): return dict(passed=False, waiting_on_person=True, observed=observed, **kw)
put('\\''01-plan/RUBRIC.md'\\'', rubric)
for rid in ids: put(f'\\''08-audit/checks/{rid}.py'\\'', '\\''# synthetic check\\n'\\'')
for pk in find.PACKAGES:
    put(f'\\''{find.REVIEWS}/{pk}-sol.md'\\'', '\\''model: gpt-6.1-sol\\nsandbox: read-only\\ncodex\\nNo findings.\\n'\\'')
    put(f'\\''{find.REVIEWS}/{pk}-sol.exit'\\'', '\\''0\\n'\\'')
    files, tok = find.manifest_for(root, ['\\''01-plan/RUBRIC.md'\\''])
    rec = dict(schema='\\''review-confirm-v1'\\'', package=pk, verdict='\\''clean'\\'', files=files, manifest_sha256=hashmod.sha256_json(files))
    put(f'\\''{find.CONFIRM}/{pk}-confirm.json'\\'', json.dumps(rec))
header = '\\''| # | Finding | Verdict | Fix |\\n|---|---|---|---|\\n'\\''
put(f'\\''{find.REVIEWS}/P03-fixes.md'\\'', header + '\\''| B5 | t | FIXED | verified fix |\\n| B6 | t | FIXED | verified fix |\\n'\\'')
put(f'\\''{find.REVIEWS}/P04-fixes.md'\\'', header + '\\''| B3 | t | FIXED | verified fix |\\n| B7 | t | FIXED | verified fix |\\n'\\'')
finding = dict(id='\\''P13-X-1'\\'', package='\\''P13'\\'', severity='\\''BLOCK'\\'', status='\\''open'\\'', file='\\''03-pipelines/example.py'\\'', title='\\''unresolved real defect'\\'')
put(find.FINDINGS, json.dumps(finding) + '\\''\\n'\\'')
put(find.ROUND_FIXES['\\''P13'\\''], header + '\\''| X-1 | unresolved real defect | REAL, open | unresolved |\\n'\\'')
put(f'\\''{find.REVIEWS}/P13-sol.md'\\'', '\\''model: gpt-6.1-sol\\nsandbox: read-only\\ncodex\\n- BLOCK unresolved real defect\\n'\\'')
baseline = find.compile_findings(root)
put(find.FINDINGS, '\\'''\\''.join(json.dumps(r) + '\\''\\n'\\'' for r in baseline))
before = hg.run(Ctx())
remaining = [r for r in baseline if r.get('\\''id'\\'') "'!= finding['"'\\''id'\\'']]
put(find.FINDINGS, '\\'''\\''.join(json.dumps(r) + '\\''\\n'\\'' for r in remaining))
after = hg.run(Ctx())
print('\\''In-memory probe with unrelated CODE/transcript gates held valid.'\\'')
print('\\''Deleting unresolved round finding: machine failures before ='\\'', sum(not p['\\''ok'\\''] for p in before['\\''parts'\\'']))
print('\\''Deleting unresolved round finding: machine failures after ='\\'', sum(not p['\\''ok'\\''] for p in after['\\''parts'\\'']))
print('\\''Unchanged review and fixes still name deleted finding ='\\'', '\\''unresolved real defect'\\'' in vfs[str(root / find.ROUND_FIXES['\\''P13'\\''])] and '\\''unresolved real defect'\\'' in vfs[str(root / find.REVIEWS / '\\''P13-sol.md'\\'')])
print('\\''Package source_bound flags all true ='\\'', all(r.get('\\''source_bound'\\'') for r in baseline if r.get('\\''kind'\\'') == '\\''review'\\''))
closed = dict(finding, id='\\''P14-X-1'\\'', package='\\''P14'\\'', status='\\''no_change_needed'\\'')
put(find.FINDINGS, '\\'''\\''.join(json.dumps(r) + '\\''\\n'\\'' for r in remaining + [closed]))
status_result = hg.run(Ctx())
print('\\''BLOCK with permitted no_change_needed status: failing machine part numbers ='\\'', [i+1 for i,p in enumerate(status_result['\\''parts'\\'']) if not p['\\''ok'\\'']])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 46ms:
In-memory probe with unrelated CODE/transcript gates held valid.
Deleting unresolved round finding: machine failures before = 1
Deleting unresolved round finding: machine failures after = 0
Unchanged review and fixes still name deleted finding = True
Package source_bound flags all true = True
BLOCK with permitted no_change_needed status: failing machine part numbers = [4]

codex
The in-memory probe confirmed that deleting a round finding from the ledger clears HG9’s machine checks even though the review and fixes files still name it. It also confirmed that a BLOCK marked `no_change_needed` fails HG9 despite that status being accepted as closed by the CODE helper.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG9.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
9d637d6c8b864e47d6798456b9a2ff7848cdaaf65703b4a9bd60b46a3086b3fd  08-audit/checks/HG9.py

codex
- BLOCK [08-audit/checks/HG9.py:23]: Deleting an unresolved P13 finding from the ledger passes the freshness and open-BLOCK checks: compilation uses that ledger as its base and skips fixes whose base row disappeared, even while review sources retain the finding. Fix: Reconstruct round findings independently from review sources before comparing the ledger.
- BLOCK [08-audit/checks/HG9.py:39]: A resolved BLOCK with status `no_change_needed` incorrectly fails HG9 because the summary counts it as open, although HG9 permits this status and CODE treats it as closed. Fix: Use one consistent set of closed statuses across HG9, findings summaries and CODE.

TOKEN 08-audit/checks/HG9.py@9d637d6c8b864e47
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
87,176
- BLOCK [08-audit/checks/HG9.py:23]: Deleting an unresolved P13 finding from the ledger passes the freshness and open-BLOCK checks: compilation uses that ledger as its base and skips fixes whose base row disappeared, even while review sources retain the finding. Fix: Reconstruct round findings independently from review sources before comparing the ledger.
- BLOCK [08-audit/checks/HG9.py:39]: A resolved BLOCK with status `no_change_needed` incorrectly fails HG9 because the summary counts it as open, although HG9 permits this status and CODE treats it as closed. Fix: Use one consistent set of closed statuses across HG9, findings summaries and CODE.

TOKEN 08-audit/checks/HG9.py@9d637d6c8b864e47
VERDICT: FINDINGS
