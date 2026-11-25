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
session id: 01a1f8f3-63d1-7b43-b533-383e6e63a225
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG6.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll review HG6 against the rubric and framework, check known findings, and verify any defect before reporting it. I’ll use the masking reader for all repository content.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc pwd in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/.system/../SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 100ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 35, in <module>
    for i, ln in lines(a[0]):
                 ^^^^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/Users/zero-suminc./.codex/skills/.system/../SKILL.md'

 exited 1 in 123ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 35, in <module>
    for i, ln in lines(a[0]):
                 ^^^^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '../../AGENTS.md'

 succeeded in 124ms:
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
/bin/zsh -lc 'ls -la AGENTS.md ../AGENTS.md BRIEF.md ../BRIEF.md 08-audit/checks/HG6.py 03-pipelines/verify' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
ls: AGENTS.md: No such file or directory
ls: BRIEF.md: No such file or directory
-rw-r--r--@ 1 zero-suminc.  staff   3240 Nov 19 02:25 ../AGENTS.md
-rw-r--r--@ 1 zero-suminc.  staff  10114 Nov 19 02:25 ../BRIEF.md
-rw-r--r--@ 1 zero-suminc.  staff  33219 Nov 20 04:09 08-audit/checks/HG6.py

03-pipelines/verify:
total 456
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 17:37 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   3054 Nov 19 09:16 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 16 zero-suminc.  staff    512 Nov 20 04:34 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  29127 Nov 20 04:30 astra.py
-rw-r--r--@  1 zero-suminc.  staff  10716 Nov 19 13:33 capmeasure.py
-rw-r--r--@  1 zero-suminc.  staff  23669 Nov 20 04:29 checklib.py
-rw-r--r--@  1 zero-suminc.  staff   9410 Nov 19 16:21 cli.py
-rw-r--r--@  1 zero-suminc.  staff  17565 Nov 19 17:37 codegate.py
-rw-r--r--@  1 zero-suminc.  staff  15757 Nov 20 04:29 ctx.py
-rw-r--r--@  1 zero-suminc.  staff  13099 Nov 20 04:29 daylib.py
-rw-r--r--@  1 zero-suminc.  staff  19810 Nov 19 16:50 decisions.py
-rw-r--r--@  1 zero-suminc.  staff  22854 Nov 20 04:33 findings.py
-rw-r--r--@  1 zero-suminc.  staff  16836 Nov 20 00:20 index.py
-rw-r--r--@  1 zero-suminc.  staff  21135 Nov 20 04:29 runner.py
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 20 04:29 tests
-rw-r--r--@  1 zero-suminc.  staff   3567 Nov 19 11:36 vrubric.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|credential|secret|saniti|redact|leak' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 22ms:
     1  ---
     2  name: karpathy-guidelines
     3  description: Behavioral guidelines to reduce common LLM coding mistakes. Use when writing, reviewing, or refactoring code to avoid overcomplication, make surgical changes, surface assumptions, and define verifiable success criteria.
     4  license: MIT
     5  ---
     6  
     7  # Karpathy Guidelines
     8  
     9  Behavioral guidelines to reduce common LLM coding mistakes, derived from [Andrej Karpathy's observations](https://x.com/karpathy/status/[masked:19]) on LLM coding pitfalls.
    10  
    11  **Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.
    12  
    13  ## 1. Think Before Coding
    14  
    15  **Don't assume. Don't hide confusion. Surface tradeoffs.**
    16  
    17  Before implementing:
    18  - State your assumptions explicitly. If uncertain, ask.
    19  - If multiple interpretations exist, present them - don't pick silently.
    20  - If a simpler approach exists, say so. Push back when warranted.
    21  - If something is unclear, stop. Name what's confusing. Ask.
    22  
    23  ## 2. Simplicity First
    24  
    25  **Minimum code that solves the problem. Nothing speculative.**
    26  
    27  - No features beyond what was asked.
    28  - No abstractions for single-use code.
    29  - No "flexibility" or "configurability" that wasn't requested.
    30  - No error handling for impossible scenarios.
    31  - If you write 200 lines and it could be 50, rewrite it.
    32  
    33  Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.
    34  
    35  ## 3. Surgical Changes
    36  
    37  **Touch only what you must. Clean up only your own mess.**
    38  
    39  When editing existing code:
    40  - Don't "improve" adjacent code, comments, or formatting.
    41  - Don't refactor things that aren't broken.
    42  - Match existing style, even if you'd do it differently.
    43  - If you notice unrelated dead code, mention it - don't delete it.
    44  
    45  When your changes create orphans:
    46  - Remove imports/variables/functions that YOUR changes made unused.
    47  - Don't remove pre-existing dead code unless asked.
    48  
    49  The test: Every changed line should trace directly to the user's request.
    50  
    51  ## 4. Goal-Driven Execution
    52  
    53  **Define success criteria. Loop until verified.**
    54  
    55  Transform tasks into verifiable goals:
    56  - "Add validation" → "Write tests for invalid inputs, then make them pass"
    57  - "Fix the bug" → "Write a test that reproduces it, then make it pass"
    58  - "Refactor X" → "Ensure tests pass before and after"
    59  
    60  For multi-step tasks, state a brief plan:
    61  ```
    62  1. [Step] → verify: [check]
    63  2. [Step] → verify: [check]
    64  3. [Step] → verify: [check]
    65  ```
    66  
    67  Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 44ms:
01-plan/RUBRIC.md:26:| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
01-plan/RUBRIC.md:49:| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I l
08-audit/findings.jsonl:5:{"fix":"New `secrets_scan.redact` (known key patterns, quoted and unquoted `key=`/`[masked:26] Bearer`, card numbers, literal secret env values, every echoed prompt line). `call_model`, `record_external_call` and `runlog` (`_safe_err`, second layer) redact before any row is written. Tail capp","id":"P01-B4","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed
08-audit/findings.jsonl:15:{"fix":"Card pattern ignores digits glued to a `.` or a longer number. `assigned_secret` skips dotted lowercase design-token names. Real secrets and cards still hit. Hit sources were `06-templates/motion/_reports/rebrand-test.json` and the Sol log (other packages' files, untouched).","id":"P01-W6","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"
08-audit/findings.jsonl:47:{"fix":"`judge/core.py` `redact_text` now keeps each subject name as a stable plain-word alias (the same name always gets the same alias) and never edits inside a URL; maker attribution is still redacted.","id":"P03-W7","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"P10 blind-pack redaction makes `[tool]` leads (`judge/core.py:106`)","verdict":
08-audit/findings.jsonl:86:{"fix":"scan at 2 fps plus a dense 10 fps pass (`DENSE_FPS`) around every mask; masks grow until the dense frames on both edges are clean (`mask_loop`). The seeded secret test asserts mask coverage over the whole planted span and checks the dense frames.","id":"P06-B3","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`sensitive.py:140` masks cov
08-audit/findings.jsonl:88:{"fix":"`ck.sensitive(red, video_sha=, duration=, tick=)` fails when the scan sha256 differs from the final's, when frame coverage is below the duration-based minimum, when OCR is incomplete or when the Jev frames did not all run.","id":"P06-B5","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/runner.py:39` QC trusts an existing `redactions.
08-audit/findings.jsonl:90:{"fix":"`ctc_align` runs through `cm.sh` (envsafe `tool_env()`). A static test proves every `subprocess` call in `cut/` and `qc/` passes `env=` (`qc/pixels.py` ffmpeg grab now has `env=dict(os.environ)`; it is a uv child that cannot import `_lib`). A sentinel test sets `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` ","id":"P06-B7","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:127:{"fix":"`runlog` call ids are `c` plus 20 hex characters (never a long digit run). `secrets_scan` keeps a narrow allowance for the historical `:call:<19 digits>` ids already in `runs.jsonl`, so old rows stay scannable.","id":"P07-W9","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"runlog.py:56 nanosecond call ids trip the Luhn secret scanner","v
08-audit/findings.jsonl:164:{"fix":"`open_key` verifies the sealed roster first. It needs a lock for every sealed judge, or a narrow event with a valid MAC (HMAC under the escrow secret; `ledger.jsonl` rows for lock, narrow and open carry `_event_mac`). An empty expected list with no locks leaves the key sealed. It checks lock MACs, b","id":"P10-B2","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:173:{"fix":"`lint_text` and `redact_text` use `_ATTR_KEYS` / `_ATTRIBUTION` to catch \"model: X\", \"written by X\" and similar attribution forms. Ordinary sentences are untouched.","id":"P10-W6","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:125 lint attribution","verdict":"Real (found during the review)"}
08-audit/findings.jsonl:235:{"fix":"`decide(argv, env)` refuses the turn (exit 3, audit row `refused`, result event) before any child exists when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key; unreadable settings also refuse","id":"P12-B3","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:217 credential settings audi
08-audit/findings.jsonl:281:{"file":"08-audit/checks/B1.py","finding_ids":["R246","R601"],"fix":"runner_env needs ok is True, survive_clean_env == [] and checked_names > 0. New independent part: envsafe.clean_env over 28 planted publish/mail/client-write/billed-model names (none survive), and ctx._env() for children holds none of them. The ctx cache lasts one verify run, so the 'cached summary' half is false.","id":"P13-B1-r
08-audit/findings.jsonl:358:{"file":"08-audit/checks/D6.py","finding_ids":["R274","R632"],"fix":"Requires video_sha256 == final sha, fps 2, unmasked_hits 0, frames_expected >= count recomputed from ffprobe, ocr_frames >= frames_expected, pending_masks an empty list. jev_ok is still the recorded Jev scan (bound to the bytes); the check's own 2 fps OCR (D6-4) is the independent half.","id":"P13-D6-3","package":"P13","severity"
08-audit/findings.jsonl:439:{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, con
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:450:{"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:452:{"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.
08-audit/findings.jsonl:455:{"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stil
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-
08-audit/findings.jsonl:553:{"file":"03-pipelines/verify/astra.py","finding_ids":["R379","R741","R563"],"fix":"_rows_of marks a row invalid unless it has a known status, at least 2 existing evidence paths and a reason of 12+ chars; problems block I4; table cells are sanitised.","id":"P13-AS-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/tran
08-audit/findings.jsonl:573:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R746","R199","R382","R564"],"fix":"jsonl keeps only dict rows and records each malformed or non-object line (file:line, redacted) in ctx.parse_errors, which fails all_of.","id":"P13-CX-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08
08-audit/findings.jsonl:576:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R203","R745"],"fix":"_env re-applies envsafe.tool_env after merging extra, and _run refuses any argv naming a billed API host.","id":"P13-CX-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"tool subprocesses in
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares
08-audit/findings.jsonl:630:{"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}

 succeeded in 111ms:
     1  """HG6: scan current shipped media, bind delivered audio to its source and edit, and verify generated-job records."""
     2  import hashlib
     3  import math
     4  import os
     5  import re
     6  from concurrent.futures import ThreadPoolExecutor
     7  from pathlib import Path
     8  
     9  from verify import checklib, daylib
    10  
    11  B = "assets/generated/broll-01"
    12  O = "07-outputs/acceptance-01"
    13  Q = {
    14      "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    15      "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    16      "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
    17      "genui": {"type": "noul", "instructions": "The image is in state key frame. Does it show an AI-generated, fabricated, mock or computer-invented product screen or interface, rather than a recording or screenshot of a real working interface? Ordinary captions, titles, diagrams and motion graphics are not product interfaces. A genuine recorded interface is allowed."},
    18  }
    19  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    20  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    21  IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
    22  TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
    23  NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
    24  REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)
    25  
    26  
    27  def _num(x):
    28      return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    29  
    30  
    31  def _grab(ctx, src, t, png):
    32      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(src), "-map", "0:v:0", "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    33      return c.ok and png.is_file() and png.stat().st_size > 0
    34  
    35  
    36  def _source(ctx, pack, man):
    37      inputs = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    38      if len(inputs) != 1 or not inputs[0].get("path"):
    39          raise ValueError("one hashed source-footage input is required")
    40      sp = inputs[0]
    41      path = Path(os.path.abspath(pack / sp["path"]))
    42      src = path.resolve()
    43      sha = ctx.sha(src)
    44      if Path(os.path.abspath(ctx.root)) not in path.parents or not sha or sha != sp.get("sha256"):
    45          raise ValueError("source footage is missing, outside the engine or changed")
    46      doc = ctx.json(src.parent / "source.json", {}) or {}
    47      if not doc.get("file") or (src.parent / doc["file"]).resolve() != src or doc.get("sha256") != sha:
    48          raise ValueError("source.json path and hash must identify the verified source-footage input")
    49      master = doc.get("audio_master")
    50      if master is not None:
    51          if not isinstance(master, dict) or not master.get("file"):
    52              raise ValueError("invalid synthetic master record")
    53          msha = ctx.sha(src.parent / master["file"])
    54          if not msha or msha != master.get("sha256"):
    55              raise ValueError("synthetic master missing or changed")
    56      return src, doc
    57  
    58  
    59  def _ff(ctx, args):
    60      argv = []
    61      for arg in map(str, args):
    62          if arg == "-i":
    63              argv += ["-protocol_whitelist", "file,pipe"]
    64          argv.append(arg)
    65      c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-y", *argv], timeout=600, cache=False)
    66      if not c.ok:
    67          raise ValueError("media replay or decode failed")
    68      return c.out
    69  
    70  
    71  def same_audio(ctx, expected, final):
    72      hashes, formats = [], []
    73      for path in (expected, final):
    74          streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "audio"]
    75          if len(streams) != 1:
    76              raise ValueError("exactly one verified audio stream is required")
    77          formats.append((streams[0].get("sample_rate"), streams[0].get("channels")))
    78          out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le", "-f", "hash", "-hash", "sha256", "-"])
    79          h = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
    80          if h is None:
    81              raise ValueError("no decoded audio hash")
    82          hashes.append(h.group(1))
    83      if hashes[0] != hashes[1] or formats[0] != formats[1]:
    84          raise ValueError("delivered audio differs from the independently replayed source and edit")
    85  
    86  
    87  def video_digest(ctx, path):
    88      streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "video"]
    89      if len(streams) != 1 or not streams[0].get("width") or not streams[0].get("height"):
    90          raise ValueError("exactly one decodable video stream is required for lineage")
    91      out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:v:0", "-pix_fmt", "rgb24", "-fps_mode", "passthrough",
    92                      "-f", "hash", "-hash", "sha256", "-"])
    93      match = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
    94      if match is None:
    95          raise ValueError("no decoded video hash")
    96      return streams[0]["width"], streams[0]["height"], match.group(1)
    97  
    98  
    99  def recorded_phone(ctx, pack, man, rights):
   100      try:
   101          _, doc = _source(ctx, pack, man)
   102      except (ValueError, OSError, TypeError):
   103          return False
   104      consent = doc.get("consent_source")
   105      return (doc.get("kind") == "phone_footage" and doc.get("postable") is True
   106              and isinstance(consent, str) and bool(consent.strip()) and consent.strip().lower() != "consent not recorded"
   107              and rights.get("source") == "team member phone footage"
   108              and rights.get("licence") == f"owned by ZeroSum Solutions; speaker consent recorded at {consent.strip()}")
   109  
   110  
   111  def delivered_audio(ctx, src, pack, man, report, tmp):
   112      from cut import ingest, render
   113      tmp.mkdir(parents=True, exist_ok=True)
   114      edlpath = pack / "edl.json"
   115      cuts = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == "edl.json"]
   116      if len(cuts) != 1 or not ctx.sha(edlpath) or ctx.sha(edlpath) != cuts[0].get("sha256"):
   117          raise ValueError("EDL missing or changed since the manifest")
   118      edl = ctx.json(edlpath, {}) or {}
   119      segments, at = edl.get("segments"), 0.
   120      if not isinstance(segments, list) or not segments:
   121          raise ValueError("no source cuts")
   122      for sg in segments:
   123          start, stop, out_in, out_out = (sg.get(k) for k in ("src_in", "src_out", "out_in", "out_out"))
   124          end = sg.get("audio_until", stop)
   125          if not all(_num(x) for x in (start, stop, out_in, out_out, end)) or not 0 <= start < end <= stop \
   126                  or out_out <= out_in or abs(out_in - at) > 1e-6 or abs((stop - start) - (out_out - out_in)) > 2e-6:
   127              raise ValueError("invalid source cut times")
   128          at = out_out
   129      ln = report.get("loudnorm") or {}
   130      tp = ln.get("target_tp")
   131      if ln.get("target_i") != -14 or not _num(tp) or tp > -1:
   132          raise ValueError("invalid loudnorm targets")
   133      pr = checklib.probe(ctx, src)
   134      if not pr or not checklib.audio_stream(pr):
   135          raise ValueError("source has no decodable audio")
   136      audio = src
   137      if not ingest._video_ok(pr):
   138          audio = tmp / "ingest.m4a"
   139          _ff(ctx, ["-i", src, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", audio])
   140      pcm, norm = tmp / "source.wav", tmp / "norm.wav"
   141      _ff(ctx, ["-i", audio, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm])
   142      cut = render.assemble_audio(edl, pcm, tmp / "cut.wav")
   143      render.loudnorm(cut, norm, tp=tp)
   144      final, expected = pack / "final-9x16.mp4", tmp / "expected.m4a"
   145      _ff(ctx, ["-i", norm, "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", expected])
   146      same_audio(ctx, expected, final)
   147      return audio
   148  
   149  
   150  def owner(ctx, path):
   151      base = ctx.path(O)
   152      for pack in path.parents:
   153          if (pack / "manifest.json").is_file():
   154              return pack
   155          if pack == base:
   156              break
   157      return None
   158  
   159  
   160  def shipped_audio_parts(ctx, media, packs, replayed, tmp):
   161      from cut import run as cutrun
   162      from product import music
   163      parts, beds = [], {}
   164      for i, (path, pr) in enumerate(media):
   165          try:
   166              if not pr:
   167                  raise ValueError("media cannot be probed; absence of audio is unverified")
   168              streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
   169              if not streams:
   170                  continue
   171              if len(streams) != 1:
   172                  raise ValueError("additional audio streams have no verified provenance")
   173              pack = owner(ctx, path)
   174              if pack is None:
   175                  raise ValueError("audio has no owning manifest")
   176              man = ctx.json(pack / "manifest.json", {}) or {}
   177              work = tmp / f"shipped-{i}"
   178              work.mkdir()
   179              if pack in packs.values():
   180                  if pack not in replayed:
   181                      raise ValueError("source/final audio replay failed")
   182                  if path == pack / "final-9x16.mp4":
   183                      continue  # already checked by the source/EDL replay
   184                  if path.name == "proxy-480.mp4":
   185                      expected = work / "proxy.m4a"
   186                      _ff(ctx, ["-v", "error", "-i", pack / "final-9x16.mp4", "-vn", "-c:a", "aac", "-b:a", "48k", "-ac", "1", expected])
   187                  elif path.name == "original-excerpts-360.mp4":
   188                      src = replayed[pack]
   189                      duration = float((checklib.probe(ctx, src) or {})["format"]["duration"])
   190                      intervals, _ = cutrun.excerpt_intervals(ctx.json(pack / "edl.json"), duration)
   191                      graph = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   192                      graph.append("".join(f"[a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=0:a=1[a]")
   193                      first, expected = work / "excerpt.m4a", work / "expected.m4a"
   194                      _ff(ctx, ["-v", "error", "-i", src, "-filter_complex", ";".join(graph), "-map", "[a]", "-c:a", "aac", "-b:a", "96k", first])
   195                      _ff(ctx, ["-v", "error", "-i", first, "-vn", "-c:a", "aac", "-b:a", "28k", "-ac", "1", expected])
   196                  else:
   197                      raise ValueError("no independent audio replay for this cut output")
   198              elif man.get("pipeline") == "product":
   199                  scenes = pack / "scenes.json"
   200                  if not any(e.get("path") == "scenes.json" and e.get("sha256") == ctx.sha(scenes) and ctx.sha(scenes)
   201                             for e in man.get("outputs", []) if isinstance(e, dict)):
   202                      raise ValueError("product scenes are missing or changed")
   203                  fmts = (ctx.json(scenes, {}) or {}).get("formats", {})
   204                  matches = [f for f in fmts.values() if path.name in (f.get("render", {}).get("output"), f.get("render", {}).get("proxy", {}).get("file"))]
   205                  if len(matches) != 1:
   206                      raise ValueError("audio is not identified by one product render")
   207                  fmt = matches[0]
   208                  duration = sum(float(s["dur"]) for s in fmt["scenes"])
   209                  if not _num(duration) or duration <= 0:
   210                      raise ValueError("invalid music duration")
   211                  if duration not in beds:
   212                      ctx.sha(music.__file__)
   213                      bed = tmp / f"bed-{len(beds)}.m4a"
   214                      music.build_bed(bed, duration, tmp / "music")
   215                      beds[duration] = bed
   216                  film = pack / fmt["render"]["output"]
   217                  if film.parent != pack:
   218                      raise ValueError("product film path is outside its pack")
   219                  expected = work / "film.mp4"
   220                  _ff(ctx, ["-v", "error", "-i", film, "-i", beds[duration], "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-shortest", expected])
   221                  if path != film:
   222                      encoded = work / "proxy.m4a"
   223                      _ff(ctx, ["-v", "error", "-i", expected, "-vn", "-c:a", "aac", "-b:a", "64k", "-ac", "2", encoded])
   224                      expected = encoded
   225              else:
   226                  raise ValueError("no independently replayable audio provenance")
   227              same_audio(ctx, expected, path)
   228              ok, why = True, "decoded audio equals independent source or instrumental-music replay"
   229          except Exception as exc:
   230              ok, why = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   231          parts.append((f"{ctx.rel(path)} shipped audio has verified provenance", ok, why))
   232      return parts
   233  
   234  
   235  def provenance_parts(ctx):
   236      from cut import provenance as prov
   237      vs = daylib.versions(ctx)
   238      packs = {v: ctx.path(daylib.rel(v)) for v in vs}
   239      media = [(p, checklib.probe(ctx, p)) for p in sorted(ctx.path(O).rglob("*")) if p.is_file() and p.suffix.lower() in VIDEO | AUDIO | IMAGE]
   240      for p, pr in media:
   241          pack = owner(ctx, p)
   242          if checklib.audio_stream(pr or {}) and pack and pack not in packs.values() and (ctx.json(pack / "manifest.json", {}) or {}).get("pipeline") == "cut":
   243              packs[ctx.rel(pack)] = pack
   244      parts, tmp = [], checklib.tempdir("hg6-prov-")
   245      try:
   246          meas, recs, replayed = {}, {}, {}
   247          for v, pack in packs.items():
   248              man = ctx.json(pack / "manifest.json", {}) or {}
   249              try:
   250                  src, doc = _source(ctx, pack, man)
   251                  raw, key = src.parent, str(src)
   252                  if key not in meas:
   253                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   254                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   255                      raise ValueError("measurement differs from verified source footage")
   256                  recs[v] = (meas[key], doc, raw, man)
   257              except Exception as exc:  # a failed measurement never clears provenance
   258                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   259          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   260                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   261                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   262          controls = []
   263          for m, doc, raw, _ in recs.values():
   264              if "error" in m or not doc.get("audio_master"):
   265                  continue
   266              try:
   267                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   268                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   269                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   270                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   271              except Exception as exc:  # noqa: BLE001
   272                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   273          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   274                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   275          for v, pack in packs.items():
   276              r = recs.get(v)
   277              rj = ctx.json(pack / "render.json", {}) or {}
   278              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   279              if not r or "error" in r[0]:
   280                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   281                  continue
   282              m, doc, raw, man = r
   283              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   284                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   285              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   286                      and rec.get("source_file") == m.get("source_file") and corr
   287                      and rj.get("final_sha256") == ctx.sha(pack / "final-9x16.mp4"))
   288              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   289                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   290              try:
   291                  replayed[pack] = delivered_audio(ctx, raw / doc["file"], pack, man, rj, tmp / f"final-{len(replayed)}")
   292                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   293              except Exception as exc:
   294                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   295              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   296              rights = ctx.json(pack / "rights.json", {}) or {}
   297              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   298              says_synth = bool(TTS.search(NEG.sub("", decl)))
   299              if m.get("voice") == "synthetic":
   300                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   301                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   302              else:
   303                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   304                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   305              if man.get("postable") is not False:
   306                  ok = ok and not says_synth and bool(REAL_VOICE.search(decl) or recorded_phone(ctx, pack, man, rights))
   307              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   308          parts.extend(shipped_audio_parts(ctx, media, packs, replayed, tmp))
   309      finally:
   310          checklib.rmtree(tmp)
   311      return parts
   312  
   313  
   314  def generated(ctx):
   315      base = ctx.path("assets/generated")
   316      return sorted({p.parent for name in ("job.json", "clip.mp4") for p in base.rglob(name)})
   317  
   318  
   319  def visual_parts(ctx, tmp):
   320      tmp.mkdir(parents=True, exist_ok=True)
   321      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   322      counts = {k: 0 for k in bad}
   323  
   324      def frames(group, src, times, questions):
   325          counts[group] += 1
   326          ctx.sha(src)
   327          for t in times:
   328              ref = f"hg6-frame-{len(jobs)}"
   329              png = tmp / f"{ref}.png"
   330              if _grab(ctx, src, t, png):
   331                  jobs.append((group, ref, png, questions))
   332              else:
   333                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   334  
   335      for g in generated(ctx):
   336          clip = g / "clip.mp4"
   337          pr = checklib.probe(ctx, clip) or {}
   338          dur = float((pr.get("format") or {}).get("duration") or 0)
   339          streams = [s.get("codec_type") for s in pr.get("streams", [])]
   340          if streams != ["video"]:
   341              bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   342          if not _num(dur) or dur <= 0:
   343              bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   344          else:
   345              frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   346      for v in daylib.versions(ctx):
   347          q = {k: Q[k] for k in ("genperson", "genui")}
   348          final = ctx.path(daylib.rel(v, "final-9x16.mp4"))
   349          pr = checklib.probe(ctx, final) or {}
   350          if sum(s.get("codec_type") == "video" for s in pr.get("streams", [])) != 1:
   351              bad["Day 1"].append(f"{ctx.rel(final)}: exactly one video stream is required")
   352              continue
   353          dur = float((pr.get("format") or {}).get("duration") or 0)
   354          if not _num(dur) or dur <= 0:
   355              bad["Day 1"].append(f"{ctx.rel(final)}: no duration")
   356              continue
   357          frames("Day 1", final, [dur * (i + .5) / 4 for i in range(4)], q)
   358      base = ctx.path(O)
   359      for p in sorted(base.rglob("*")):
   360          if p.is_symlink() and p.is_dir():
   361              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   362          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   363              continue
   364          pr = checklib.probe(ctx, p) or {}
   365          streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "video"]
   366          if len(streams) != 1:
   367              bad["shipped"].append(f"{ctx.rel(p)}: exactly one image/video stream is required")
   368              continue
   369          vs = streams[0]
   370          duration = float((pr.get("format") or {}).get("duration") or 0)
   371          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   372          if animated and (not _num(duration) or duration <= 0):
   373              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   374              continue
   375          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   376          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   377      with ThreadPoolExecutor(max_workers=6) as ex:
   378          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   379      for (group, ref, _, questions), ans in answers:
   380          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   381              bad[group].append(f"{ref}: flagged or missing Jev answer")
   382      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   383               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   384  
   385  
   386  def job_part(ctx, gens):
   387      by_id, by_sha, by_asset, bad, n, shipped = {}, {}, {}, [], 0, 0
   388      lineage, by_video = {}, None
   389      for g in gens:
   390          job = ctx.json(g / "job.json", {}) or {}
   391          jid = job.get("id")
   392          if not isinstance(jid, str) or not jid.strip() or jid in by_id:
   393              bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
   394          else:
   395              by_id[jid] = (g, job)
   396          intent = ctx.json(g / "intent.json", {}) or {}
   397          prompt, credits, sha = (job.get("params") or {}).get("prompt"), intent.get("credits"), ctx.sha(g / "clip.mp4")
   398          ok = (isinstance(prompt, str) and bool(prompt.strip()) and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
   399                and _num(credits) and credits >= 0 and jid == intent.get("job_id") and bool(sha) and sha == intent.get("clip_sha256"))
   400          cap = ctx.json(g / "weekly-cap.json", None)
   401          if cap is not None:
   402              ok = ok and cap.get("job_id") == jid and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
   403          if not ok:
   404              bad.append(f"{ctx.rel(g)}: generated clip lacks consistent job, numeric cost, prompt or intent")
   405          if sha:
   406              by_sha.setdefault(sha, set()).add(jid)
   407          asset = (ctx.json(g / "manifest.json", {}) or {}).get("asset_id")
   408          if isinstance(asset, str) and asset:
   409              if asset in by_asset:
   410                  bad.append(f"{ctx.rel(g)}: duplicate generated asset ID")
   411              by_asset[asset] = jid
   412      output_manifests = sorted(ctx.path(O).rglob("manifest.json"))
   413      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   414      for p in manifests:
   415          man = ctx.json(p, {}) or {}
   416          refs = set()
   417          for h in man.get("higgsfield") or []:
   418              n += 1
   419              shipped += p in output_manifests
   420              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   421              if not found:
   422                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   423                  continue
   424              refs.add(h["job_id"])
   425              g, job = found
   426              intent = ctx.json(g / "intent.json", {}) or {}
   427              prompt, credits = h.get("prompt"), h.get("credits")
   428              ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
   429                    and _num(credits) and credits >= 0 and credits == intent.get("credits"))
   430              if not ok:
   431                  bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
   432          if p not in output_manifests:
   433              if (ctx.json(p.parent / "job.json", {}) or {}).get("id") not in refs:
   434                  bad.append(f"{ctx.rel(p)}: generated manifest omits its own job")
   435              continue
   436          used, has_source = set(), False
   437          for e in (man.get("inputs") or []) + (man.get("hook_media") or []):
   438              if not isinstance(e, dict):
   439                  bad.append(f"{ctx.rel(p)}: malformed generated-use evidence")
   440                  continue
   441              entry_jobs = set(by_sha.get(e.get("sha256"), set()))
   442              if e.get("asset_id") in by_asset:
   443                  entry_jobs.add(by_asset[e["asset_id"]])
   444              name = e.get("path") or e.get("file")
   445              if isinstance(name, str) and name:
   446                  src = (ctx.root if e in (man.get("hook_media") or []) else p.parent) / name
   447                  entry_jobs.update(by_sha.get(ctx.sha(src), set()))
   448                  for g in gens:
   449                      if src.resolve() == (g / "clip.mp4").resolve():
   450                          entry_jobs.add((ctx.json(g / "job.json", {}) or {}).get("id"))
   451                  if src.suffix.lower() in VIDEO or entry_jobs:
   452                      if ctx.root.resolve() not in src.resolve().parents or not ctx.sha(src) or ctx.sha(src) != e.get("sha256"):
   453                          bad.append(f"{ctx.rel(p)}: video input is missing, outside the engine or changed")
   454                      elif not entry_jobs:
   455                          try:
   456                              recorded, _ = _source(ctx, p.parent, man)
   457                              if recorded != src.resolve():
   458                                  raise ValueError("video input is not the verified source footage")
   459                              has_source = True
   460                          except (ValueError, OSError, TypeError):
   461                              bad.append(f"{ctx.rel(p)}: video input has no verified source/job lineage")
   462              if any(j in by_id and e.get("sha256") != ctx.sha(by_id[j][0] / "clip.mp4") for j in entry_jobs):
   463                  bad.append(f"{ctx.rel(p)}: shipped generated input hash disagrees with its job")
   464              has_source = has_source or bool(entry_jobs)
   465              used.update(entry_jobs)
   466          rights = ctx.json(p.parent / "rights.json", {}) or man.get("rights") or {}
   467          used.update(rights.get("job_ids") or [])
   468          if not used <= refs:
   469              bad.append(f"{ctx.rel(p)}: shipped generated uses lack matching job references")
   470          lineage[p.parent] = has_source
   471      for path in sorted(ctx.path(O).rglob("*")):
   472          if not path.is_file() or path.suffix.lower() not in VIDEO:
   473              continue
   474          sha, pack = ctx.sha(path), owner(ctx, path)
   475          man = (ctx.json(pack / "manifest.json", {}) or {}) if pack else {}
   476          outputs = [e for e in man.get("outputs", []) if isinstance(e, dict) and isinstance(e.get("path"), str)
   477                     and (pack / e["path"]).resolve() == path.resolve()]
   478          jobs = by_sha.get(sha, set())
   479          if not jobs:
   480              try:
   481                  if by_video is None:
   482                      by_video = {}
   483                      for g in gens:
   484                          by_video.setdefault(video_digest(ctx, g / "clip.mp4"), set()).update(by_sha.get(ctx.sha(g / "clip.mp4"), set()))
   485                  jobs = by_video.get(video_digest(ctx, path), set())
   486              except (ValueError, OSError, TypeError):
   487                  bad.append(f"{ctx.rel(path)}: decoded video lineage could not be verified")
   488          if ctx.root.resolve() not in path.resolve().parents or len(outputs) != 1 or not sha or outputs[0].get("sha256") != sha \
   489                  or not (jobs or lineage.get(pack)):
   490              bad.append(f"{ctx.rel(path)}: shipped video lacks a hashed output and verified source/job lineage")
   491          refs = {h.get("job_id") for h in man.get("higgsfield", []) if isinstance(h, dict)}
   492          if not jobs <= refs:
   493              bad.append(f"{ctx.rel(path)}: shipped generated clip has no owning job reference")
   494      return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
   495              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
   496  
   497  
   498  def run(ctx):
   499      parts = []
   500      man = ctx.json(f"{B}/manifest.json", {}) or {}
   501      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   502      job = ctx.json(f"{B}/job.json", {}) or {}
   503      intent = ctx.json(f"{B}/intent.json", {}) or {}
   504      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   505      clip_sha = ctx.sha(f"{B}/clip.mp4")
   506      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   507      frames = jf.get("frames", [])
   508      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   509      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   510      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   511                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   512      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   513      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   514      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   515      h = (man.get("higgsfield") or [{}])[0]
   516      prompt = (job.get("params") or {}).get("prompt", "")
   517      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   518                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   519                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   520                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   521      tmp = checklib.tempdir("hg6-")
   522      try:
   523          parts.extend(visual_parts(ctx, tmp))
   524          parts.append(job_part(ctx, generated(ctx)))
   525      finally:
   526          checklib.rmtree(tmp)
   527      voice = []
   528      for v in daylib.versions(ctx):
   529          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   530          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   531          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   532          synth = bool(TTS.search(NEG.sub("", decl)))
   533          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   534              voice.append(f"{v}: synthetic voice not declared or postable")
   535          if m.get("postable") is not False:
   536              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   537              if au and (synth or not (REAL_VOICE.search(decl) or recorded_phone(ctx, ctx.path(daylib.rel(v)), m, r))):
   538                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   539      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   540      parts.extend(provenance_parts(ctx))
   541      for v in daylib.versions(ctx):
   542          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   543          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   544      return ctx.all_of(parts)

exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

codex
I’m applying the Karpathy review guidelines to check concrete failure cases. The review will focus on media coverage, audio provenance, and generated-job records.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 161 330' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 1 160' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 41ms:
     1  """HG6: scan current shipped media, bind delivered audio to its source and edit, and verify generated-job records."""
     2  import hashlib
     3  import math
     4  import os
     5  import re
     6  from concurrent.futures import ThreadPoolExecutor
     7  from pathlib import Path
     8  
     9  from verify import checklib, daylib
    10  
    11  B = "assets/generated/broll-01"
    12  O = "07-outputs/acceptance-01"
    13  Q = {
    14      "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    15      "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    16      "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
    17      "genui": {"type": "noul", "instructions": "The image is in state key frame. Does it show an AI-generated, fabricated, mock or computer-invented product screen or interface, rather than a recording or screenshot of a real working interface? Ordinary captions, titles, diagrams and motion graphics are not product interfaces. A genuine recorded interface is allowed."},
    18  }
    19  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    20  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    21  IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
    22  TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
    23  NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
    24  REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)
    25  
    26  
    27  def _num(x):
    28      return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    29  
    30  
    31  def _grab(ctx, src, t, png):
    32      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(src), "-map", "0:v:0", "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    33      return c.ok and png.is_file() and png.stat().st_size > 0
    34  
    35  
    36  def _source(ctx, pack, man):
    37      inputs = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    38      if len(inputs) != 1 or not inputs[0].get("path"):
    39          raise ValueError("one hashed source-footage input is required")
    40      sp = inputs[0]
    41      path = Path(os.path.abspath(pack / sp["path"]))
    42      src = path.resolve()
    43      sha = ctx.sha(src)
    44      if Path(os.path.abspath(ctx.root)) not in path.parents or not sha or sha != sp.get("sha256"):
    45          raise ValueError("source footage is missing, outside the engine or changed")
    46      doc = ctx.json(src.parent / "source.json", {}) or {}
    47      if not doc.get("file") or (src.parent / doc["file"]).resolve() != src or doc.get("sha256") != sha:
    48          raise ValueError("source.json path and hash must identify the verified source-footage input")
    49      master = doc.get("audio_master")
    50      if master is not None:
    51          if not isinstance(master, dict) or not master.get("file"):
    52              raise ValueError("invalid synthetic master record")
    53          msha = ctx.sha(src.parent / master["file"])
    54          if not msha or msha != master.get("sha256"):
    55              raise ValueError("synthetic master missing or changed")
    56      return src, doc
    57  
    58  
    59  def _ff(ctx, args):
    60      argv = []
    61      for arg in map(str, args):
    62          if arg == "-i":
    63              argv += ["-protocol_whitelist", "file,pipe"]
    64          argv.append(arg)
    65      c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-y", *argv], timeout=600, cache=False)
    66      if not c.ok:
    67          raise ValueError("media replay or decode failed")
    68      return c.out
    69  
    70  
    71  def same_audio(ctx, expected, final):
    72      hashes, formats = [], []
    73      for path in (expected, final):
    74          streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "audio"]
    75          if len(streams) != 1:
    76              raise ValueError("exactly one verified audio stream is required")
    77          formats.append((streams[0].get("sample_rate"), streams[0].get("channels")))
    78          out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le", "-f", "hash", "-hash", "sha256", "-"])
    79          h = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
    80          if h is None:
    81              raise ValueError("no decoded audio hash")
    82          hashes.append(h.group(1))
    83      if hashes[0] != hashes[1] or formats[0] != formats[1]:
    84          raise ValueError("delivered audio differs from the independently replayed source and edit")
    85  
    86  
    87  def video_digest(ctx, path):
    88      streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "video"]
    89      if len(streams) != 1 or not streams[0].get("width") or not streams[0].get("height"):
    90          raise ValueError("exactly one decodable video stream is required for lineage")
    91      out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:v:0", "-pix_fmt", "rgb24", "-fps_mode", "passthrough",
    92                      "-f", "hash", "-hash", "sha256", "-"])
    93      match = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
    94      if match is None:
    95          raise ValueError("no decoded video hash")
    96      return streams[0]["width"], streams[0]["height"], match.group(1)
    97  
    98  
    99  def recorded_phone(ctx, pack, man, rights):
   100      try:
   101          _, doc = _source(ctx, pack, man)
   102      except (ValueError, OSError, TypeError):
   103          return False
   104      consent = doc.get("consent_source")
   105      return (doc.get("kind") == "phone_footage" and doc.get("postable") is True
   106              and isinstance(consent, str) and bool(consent.strip()) and consent.strip().lower() != "consent not recorded"
   107              and rights.get("source") == "team member phone footage"
   108              and rights.get("licence") == f"owned by ZeroSum Solutions; speaker consent recorded at {consent.strip()}")
   109  
   110  
   111  def delivered_audio(ctx, src, pack, man, report, tmp):
   112      from cut import ingest, render
   113      tmp.mkdir(parents=True, exist_ok=True)
   114      edlpath = pack / "edl.json"
   115      cuts = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == "edl.json"]
   116      if len(cuts) != 1 or not ctx.sha(edlpath) or ctx.sha(edlpath) != cuts[0].get("sha256"):
   117          raise ValueError("EDL missing or changed since the manifest")
   118      edl = ctx.json(edlpath, {}) or {}
   119      segments, at = edl.get("segments"), 0.
   120      if not isinstance(segments, list) or not segments:
   121          raise ValueError("no source cuts")
   122      for sg in segments:
   123          start, stop, out_in, out_out = (sg.get(k) for k in ("src_in", "src_out", "out_in", "out_out"))
   124          end = sg.get("audio_until", stop)
   125          if not all(_num(x) for x in (start, stop, out_in, out_out, end)) or not 0 <= start < end <= stop \
   126                  or out_out <= out_in or abs(out_in - at) > 1e-6 or abs((stop - start) - (out_out - out_in)) > 2e-6:
   127              raise ValueError("invalid source cut times")
   128          at = out_out
   129      ln = report.get("loudnorm") or {}
   130      tp = ln.get("target_tp")
   131      if ln.get("target_i") != -14 or not _num(tp) or tp > -1:
   132          raise ValueError("invalid loudnorm targets")
   133      pr = checklib.probe(ctx, src)
   134      if not pr or not checklib.audio_stream(pr):
   135          raise ValueError("source has no decodable audio")
   136      audio = src
   137      if not ingest._video_ok(pr):
   138          audio = tmp / "ingest.m4a"
   139          _ff(ctx, ["-i", src, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", audio])
   140      pcm, norm = tmp / "source.wav", tmp / "norm.wav"
   141      _ff(ctx, ["-i", audio, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm])
   142      cut = render.assemble_audio(edl, pcm, tmp / "cut.wav")
   143      render.loudnorm(cut, norm, tp=tp)
   144      final, expected = pack / "final-9x16.mp4", tmp / "expected.m4a"
   145      _ff(ctx, ["-i", norm, "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", expected])
   146      same_audio(ctx, expected, final)
   147      return audio
   148  
   149  
   150  def owner(ctx, path):
   151      base = ctx.path(O)
   152      for pack in path.parents:
   153          if (pack / "manifest.json").is_file():
   154              return pack
   155          if pack == base:
   156              break
   157      return None
   158  
   159  
   160  def shipped_audio_parts(ctx, media, packs, replayed, tmp):

 succeeded in 91ms:
   161      from cut import run as cutrun
   162      from product import music
   163      parts, beds = [], {}
   164      for i, (path, pr) in enumerate(media):
   165          try:
   166              if not pr:
   167                  raise ValueError("media cannot be probed; absence of audio is unverified")
   168              streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
   169              if not streams:
   170                  continue
   171              if len(streams) != 1:
   172                  raise ValueError("additional audio streams have no verified provenance")
   173              pack = owner(ctx, path)
   174              if pack is None:
   175                  raise ValueError("audio has no owning manifest")
   176              man = ctx.json(pack / "manifest.json", {}) or {}
   177              work = tmp / f"shipped-{i}"
   178              work.mkdir()
   179              if pack in packs.values():
   180                  if pack not in replayed:
   181                      raise ValueError("source/final audio replay failed")
   182                  if path == pack / "final-9x16.mp4":
   183                      continue  # already checked by the source/EDL replay
   184                  if path.name == "proxy-480.mp4":
   185                      expected = work / "proxy.m4a"
   186                      _ff(ctx, ["-v", "error", "-i", pack / "final-9x16.mp4", "-vn", "-c:a", "aac", "-b:a", "48k", "-ac", "1", expected])
   187                  elif path.name == "original-excerpts-360.mp4":
   188                      src = replayed[pack]
   189                      duration = float((checklib.probe(ctx, src) or {})["format"]["duration"])
   190                      intervals, _ = cutrun.excerpt_intervals(ctx.json(pack / "edl.json"), duration)
   191                      graph = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   192                      graph.append("".join(f"[a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=0:a=1[a]")
   193                      first, expected = work / "excerpt.m4a", work / "expected.m4a"
   194                      _ff(ctx, ["-v", "error", "-i", src, "-filter_complex", ";".join(graph), "-map", "[a]", "-c:a", "aac", "-b:a", "96k", first])
   195                      _ff(ctx, ["-v", "error", "-i", first, "-vn", "-c:a", "aac", "-b:a", "28k", "-ac", "1", expected])
   196                  else:
   197                      raise ValueError("no independent audio replay for this cut output")
   198              elif man.get("pipeline") == "product":
   199                  scenes = pack / "scenes.json"
   200                  if not any(e.get("path") == "scenes.json" and e.get("sha256") == ctx.sha(scenes) and ctx.sha(scenes)
   201                             for e in man.get("outputs", []) if isinstance(e, dict)):
   202                      raise ValueError("product scenes are missing or changed")
   203                  fmts = (ctx.json(scenes, {}) or {}).get("formats", {})
   204                  matches = [f for f in fmts.values() if path.name in (f.get("render", {}).get("output"), f.get("render", {}).get("proxy", {}).get("file"))]
   205                  if len(matches) != 1:
   206                      raise ValueError("audio is not identified by one product render")
   207                  fmt = matches[0]
   208                  duration = sum(float(s["dur"]) for s in fmt["scenes"])
   209                  if not _num(duration) or duration <= 0:
   210                      raise ValueError("invalid music duration")
   211                  if duration not in beds:
   212                      ctx.sha(music.__file__)
   213                      bed = tmp / f"bed-{len(beds)}.m4a"
   214                      music.build_bed(bed, duration, tmp / "music")
   215                      beds[duration] = bed
   216                  film = pack / fmt["render"]["output"]
   217                  if film.parent != pack:
   218                      raise ValueError("product film path is outside its pack")
   219                  expected = work / "film.mp4"
   220                  _ff(ctx, ["-v", "error", "-i", film, "-i", beds[duration], "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-shortest", expected])
   221                  if path != film:
   222                      encoded = work / "proxy.m4a"
   223                      _ff(ctx, ["-v", "error", "-i", expected, "-vn", "-c:a", "aac", "-b:a", "64k", "-ac", "2", encoded])
   224                      expected = encoded
   225              else:
   226                  raise ValueError("no independently replayable audio provenance")
   227              same_audio(ctx, expected, path)
   228              ok, why = True, "decoded audio equals independent source or instrumental-music replay"
   229          except Exception as exc:
   230              ok, why = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   231          parts.append((f"{ctx.rel(path)} shipped audio has verified provenance", ok, why))
   232      return parts
   233  
   234  
   235  def provenance_parts(ctx):
   236      from cut import provenance as prov
   237      vs = daylib.versions(ctx)
   238      packs = {v: ctx.path(daylib.rel(v)) for v in vs}
   239      media = [(p, checklib.probe(ctx, p)) for p in sorted(ctx.path(O).rglob("*")) if p.is_file() and p.suffix.lower() in VIDEO | AUDIO | IMAGE]
   240      for p, pr in media:
   241          pack = owner(ctx, p)
   242          if checklib.audio_stream(pr or {}) and pack and pack not in packs.values() and (ctx.json(pack / "manifest.json", {}) or {}).get("pipeline") == "cut":
   243              packs[ctx.rel(pack)] = pack
   244      parts, tmp = [], checklib.tempdir("hg6-prov-")
   245      try:
   246          meas, recs, replayed = {}, {}, {}
   247          for v, pack in packs.items():
   248              man = ctx.json(pack / "manifest.json", {}) or {}
   249              try:
   250                  src, doc = _source(ctx, pack, man)
   251                  raw, key = src.parent, str(src)
   252                  if key not in meas:
   253                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   254                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   255                      raise ValueError("measurement differs from verified source footage")
   256                  recs[v] = (meas[key], doc, raw, man)
   257              except Exception as exc:  # a failed measurement never clears provenance
   258                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   259          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   260                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   261                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   262          controls = []
   263          for m, doc, raw, _ in recs.values():
   264              if "error" in m or not doc.get("audio_master"):
   265                  continue
   266              try:
   267                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   268                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   269                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   270                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   271              except Exception as exc:  # noqa: BLE001
   272                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   273          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   274                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   275          for v, pack in packs.items():
   276              r = recs.get(v)
   277              rj = ctx.json(pack / "render.json", {}) or {}
   278              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   279              if not r or "error" in r[0]:
   280                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   281                  continue
   282              m, doc, raw, man = r
   283              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   284                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   285              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   286                      and rec.get("source_file") == m.get("source_file") and corr
   287                      and rj.get("final_sha256") == ctx.sha(pack / "final-9x16.mp4"))
   288              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   289                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   290              try:
   291                  replayed[pack] = delivered_audio(ctx, raw / doc["file"], pack, man, rj, tmp / f"final-{len(replayed)}")
   292                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   293              except Exception as exc:
   294                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   295              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   296              rights = ctx.json(pack / "rights.json", {}) or {}
   297              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   298              says_synth = bool(TTS.search(NEG.sub("", decl)))
   299              if m.get("voice") == "synthetic":
   300                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   301                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   302              else:
   303                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   304                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   305              if man.get("postable") is not False:
   306                  ok = ok and not says_synth and bool(REAL_VOICE.search(decl) or recorded_phone(ctx, pack, man, rights))
   307              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   308          parts.extend(shipped_audio_parts(ctx, media, packs, replayed, tmp))
   309      finally:
   310          checklib.rmtree(tmp)
   311      return parts
   312  
   313  
   314  def generated(ctx):
   315      base = ctx.path("assets/generated")
   316      return sorted({p.parent for name in ("job.json", "clip.mp4") for p in base.rglob(name)})
   317  
   318  
   319  def visual_parts(ctx, tmp):
   320      tmp.mkdir(parents=True, exist_ok=True)
   321      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   322      counts = {k: 0 for k in bad}
   323  
   324      def frames(group, src, times, questions):
   325          counts[group] += 1
   326          ctx.sha(src)
   327          for t in times:
   328              ref = f"hg6-frame-{len(jobs)}"
   329              png = tmp / f"{ref}.png"
   330              if _grab(ctx, src, t, png):

 succeeded in 115ms:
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

 succeeded in 117ms:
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
/bin/zsh -lc 'ls 03-pipelines/verify/tests 08-audit/gate-tests 08-audit/checks 03-pipelines/cut 03-pipelines/product' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/cut:
PIPELINE.md
__init__.py
__pycache__
assemble.py
cli.py
common.py
ctc_worker.py
draw_worker.py
edl.py
ingest.py
jev.py
pack.py
plant_worker.py
provenance.py
recipes.py
rehearsal.py
rehearsal_script.py
render.py
review.py
run.py
seeded.py
sensitive.py
takes.py
tests
timing.py

03-pipelines/product:
PIPELINE.md
__init__.py
__pycache__
build.py
capture.py
checks.py
claimcheck.py
claims.py
cli.py
demo-origins.json
fidelity.py
footage.py
jevcheck.py
music.py
plan.py
procs.py
qc.py
render.py
revise.py
tests
tick.py

03-pipelines/verify/tests:
__init__.py
__pycache__
test_acceptance_core.py
test_decision_ticks.py
test_verify.py

08-audit/checks:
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

08-audit/gate-tests:
__pycache__
b1
b2
b3
b4
b5
b6
carrier.json
conftest.py
fixes
gatelib.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 469 475' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 37' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 40ms:
   469  {"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not captured ones.","id":"P13-HGb-6.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Day 1 frame question rejects any real person, not only a generated one","verdict":"Real"}
   470  {"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"}
   471  {"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Fresh Jev runs on saved PNGs, not on frames decoded from the clip","verdict":"Real"}
   472  {"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generated material is that b-roll, which is scanned at source. Jev calls are bounded (5 per clip, 4 per version) and run in parallel.","id":"P13-HGb-6.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Visual scan covers only broll-01 frames 1/3/5 and v1","verdict":"Real"}
   473  {"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is fixed in 6.2.","id":"P13-HGb-6.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Synthetic-voice detection keys on the bare word 'voice'","verdict":"Real"}
   474  {"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance). HG6 runs the same measurement again on the raw source, requires the matched voice to be 'synthetic' when the master matches, runs a reversed-master negative control that must not match, compares with render.json and the final's sha256, and checks that the declared voice, ai_generated and postable agree with the measured voice. A recorded human voice is still a claim a person confirms (no voice classifier exists); unit tests in cut/tests/test_provenance.py include a negative control.","id":"P13-HGb-6.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Audio provenance is not measured independently of the rights line","verdict":"Real"}
   475  {"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"false","title":"A declared synthetic-voice pack marked not postable passes","verdict":"False positive"}

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 319 544' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 35ms:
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
    27  | HG4 | No billed API | No BILLED use of `api.anthropic.com` or `api.openai.com`: no API key and no metered call. Subscription CLI routes (`claude -p`, `codex exec`, the loopback proxies) are allowed. Every model call used an allow-listed route. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6.py|HG6|generated person|synthetic master|generated voice|generated.*screen' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 26ms:
   319  def visual_parts(ctx, tmp):
   320      tmp.mkdir(parents=True, exist_ok=True)
   321      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   322      counts = {k: 0 for k in bad}
   323  
   324      def frames(group, src, times, questions):
   325          counts[group] += 1
   326          ctx.sha(src)
   327          for t in times:
   328              ref = f"hg6-frame-{len(jobs)}"
   329              png = tmp / f"{ref}.png"
   330              if _grab(ctx, src, t, png):
   331                  jobs.append((group, ref, png, questions))
   332              else:
   333                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   334  
   335      for g in generated(ctx):
   336          clip = g / "clip.mp4"
   337          pr = checklib.probe(ctx, clip) or {}
   338          dur = float((pr.get("format") or {}).get("duration") or 0)
   339          streams = [s.get("codec_type") for s in pr.get("streams", [])]
   340          if streams != ["video"]:
   341              bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   342          if not _num(dur) or dur <= 0:
   343              bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   344          else:
   345              frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   346      for v in daylib.versions(ctx):
   347          q = {k: Q[k] for k in ("genperson", "genui")}
   348          final = ctx.path(daylib.rel(v, "final-9x16.mp4"))
   349          pr = checklib.probe(ctx, final) or {}
   350          if sum(s.get("codec_type") == "video" for s in pr.get("streams", [])) != 1:
   351              bad["Day 1"].append(f"{ctx.rel(final)}: exactly one video stream is required")
   352              continue
   353          dur = float((pr.get("format") or {}).get("duration") or 0)
   354          if not _num(dur) or dur <= 0:
   355              bad["Day 1"].append(f"{ctx.rel(final)}: no duration")
   356              continue
   357          frames("Day 1", final, [dur * (i + .5) / 4 for i in range(4)], q)
   358      base = ctx.path(O)
   359      for p in sorted(base.rglob("*")):
   360          if p.is_symlink() and p.is_dir():
   361              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   362          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   363              continue
   364          pr = checklib.probe(ctx, p) or {}
   365          streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "video"]
   366          if len(streams) != 1:
   367              bad["shipped"].append(f"{ctx.rel(p)}: exactly one image/video stream is required")
   368              continue
   369          vs = streams[0]
   370          duration = float((pr.get("format") or {}).get("duration") or 0)
   371          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   372          if animated and (not _num(duration) or duration <= 0):
   373              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   374              continue
   375          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   376          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   377      with ThreadPoolExecutor(max_workers=6) as ex:
   378          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   379      for (group, ref, _, questions), ans in answers:
   380          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   381              bad[group].append(f"{ref}: flagged or missing Jev answer")
   382      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   383               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   384  
   385  
   386  def job_part(ctx, gens):
   387      by_id, by_sha, by_asset, bad, n, shipped = {}, {}, {}, [], 0, 0
   388      lineage, by_video = {}, None
   389      for g in gens:
   390          job = ctx.json(g / "job.json", {}) or {}
   391          jid = job.get("id")
   392          if not isinstance(jid, str) or not jid.strip() or jid in by_id:
   393              bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
   394          else:
   395              by_id[jid] = (g, job)
   396          intent = ctx.json(g / "intent.json", {}) or {}
   397          prompt, credits, sha = (job.get("params") or {}).get("prompt"), intent.get("credits"), ctx.sha(g / "clip.mp4")
   398          ok = (isinstance(prompt, str) and bool(prompt.strip()) and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
   399                and _num(credits) and credits >= 0 and jid == intent.get("job_id") and bool(sha) and sha == intent.get("clip_sha256"))
   400          cap = ctx.json(g / "weekly-cap.json", None)
   401          if cap is not None:
   402              ok = ok and cap.get("job_id") == jid and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
   403          if not ok:
   404              bad.append(f"{ctx.rel(g)}: generated clip lacks consistent job, numeric cost, prompt or intent")
   405          if sha:
   406              by_sha.setdefault(sha, set()).add(jid)
   407          asset = (ctx.json(g / "manifest.json", {}) or {}).get("asset_id")
   408          if isinstance(asset, str) and asset:
   409              if asset in by_asset:
   410                  bad.append(f"{ctx.rel(g)}: duplicate generated asset ID")
   411              by_asset[asset] = jid
   412      output_manifests = sorted(ctx.path(O).rglob("manifest.json"))
   413      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   414      for p in manifests:
   415          man = ctx.json(p, {}) or {}
   416          refs = set()
   417          for h in man.get("higgsfield") or []:
   418              n += 1
   419              shipped += p in output_manifests
   420              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   421              if not found:
   422                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   423                  continue
   424              refs.add(h["job_id"])
   425              g, job = found
   426              intent = ctx.json(g / "intent.json", {}) or {}
   427              prompt, credits = h.get("prompt"), h.get("credits")
   428              ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
   429                    and _num(credits) and credits >= 0 and credits == intent.get("credits"))
   430              if not ok:
   431                  bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
   432          if p not in output_manifests:
   433              if (ctx.json(p.parent / "job.json", {}) or {}).get("id") not in refs:
   434                  bad.append(f"{ctx.rel(p)}: generated manifest omits its own job")
   435              continue
   436          used, has_source = set(), False
   437          for e in (man.get("inputs") or []) + (man.get("hook_media") or []):
   438              if not isinstance(e, dict):
   439                  bad.append(f"{ctx.rel(p)}: malformed generated-use evidence")
   440                  continue
   441              entry_jobs = set(by_sha.get(e.get("sha256"), set()))
   442              if e.get("asset_id") in by_asset:
   443                  entry_jobs.add(by_asset[e["asset_id"]])
   444              name = e.get("path") or e.get("file")
   445              if isinstance(name, str) and name:
   446                  src = (ctx.root if e in (man.get("hook_media") or []) else p.parent) / name
   447                  entry_jobs.update(by_sha.get(ctx.sha(src), set()))
   448                  for g in gens:
   449                      if src.resolve() == (g / "clip.mp4").resolve():
   450                          entry_jobs.add((ctx.json(g / "job.json", {}) or {}).get("id"))
   451                  if src.suffix.lower() in VIDEO or entry_jobs:
   452                      if ctx.root.resolve() not in src.resolve().parents or not ctx.sha(src) or ctx.sha(src) != e.get("sha256"):
   453                          bad.append(f"{ctx.rel(p)}: video input is missing, outside the engine or changed")
   454                      elif not entry_jobs:
   455                          try:
   456                              recorded, _ = _source(ctx, p.parent, man)
   457                              if recorded != src.resolve():
   458                                  raise ValueError("video input is not the verified source footage")
   459                              has_source = True
   460                          except (ValueError, OSError, TypeError):
   461                              bad.append(f"{ctx.rel(p)}: video input has no verified source/job lineage")
   462              if any(j in by_id and e.get("sha256") != ctx.sha(by_id[j][0] / "clip.mp4") for j in entry_jobs):
   463                  bad.append(f"{ctx.rel(p)}: shipped generated input hash disagrees with its job")
   464              has_source = has_source or bool(entry_jobs)
   465              used.update(entry_jobs)
   466          rights = ctx.json(p.parent / "rights.json", {}) or man.get("rights") or {}
   467          used.update(rights.get("job_ids") or [])
   468          if not used <= refs:
   469              bad.append(f"{ctx.rel(p)}: shipped generated uses lack matching job references")
   470          lineage[p.parent] = has_source
   471      for path in sorted(ctx.path(O).rglob("*")):
   472          if not path.is_file() or path.suffix.lower() not in VIDEO:
   473              continue
   474          sha, pack = ctx.sha(path), owner(ctx, path)
   475          man = (ctx.json(pack / "manifest.json", {}) or {}) if pack else {}
   476          outputs = [e for e in man.get("outputs", []) if isinstance(e, dict) and isinstance(e.get("path"), str)
   477                     and (pack / e["path"]).resolve() == path.resolve()]
   478          jobs = by_sha.get(sha, set())
   479          if not jobs:
   480              try:
   481                  if by_video is None:
   482                      by_video = {}
   483                      for g in gens:
   484                          by_video.setdefault(video_digest(ctx, g / "clip.mp4"), set()).update(by_sha.get(ctx.sha(g / "clip.mp4"), set()))
   485                  jobs = by_video.get(video_digest(ctx, path), set())
   486              except (ValueError, OSError, TypeError):
   487                  bad.append(f"{ctx.rel(path)}: decoded video lineage could not be verified")
   488          if ctx.root.resolve() not in path.resolve().parents or len(outputs) != 1 or not sha or outputs[0].get("sha256") != sha \
   489                  or not (jobs or lineage.get(pack)):
   490              bad.append(f"{ctx.rel(path)}: shipped video lacks a hashed output and verified source/job lineage")
   491          refs = {h.get("job_id") for h in man.get("higgsfield", []) if isinstance(h, dict)}
   492          if not jobs <= refs:
   493              bad.append(f"{ctx.rel(path)}: shipped generated clip has no owning job reference")
   494      return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
   495              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
   496  
   497  
   498  def run(ctx):
   499      parts = []
   500      man = ctx.json(f"{B}/manifest.json", {}) or {}
   501      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   502      job = ctx.json(f"{B}/job.json", {}) or {}
   503      intent = ctx.json(f"{B}/intent.json", {}) or {}
   504      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   505      clip_sha = ctx.sha(f"{B}/clip.mp4")
   506      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   507      frames = jf.get("frames", [])
   508      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   509      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   510      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   511                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   512      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   513      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   514      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   515      h = (man.get("higgsfield") or [{}])[0]
   516      prompt = (job.get("params") or {}).get("prompt", "")
   517      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   518                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   519                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   520                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   521      tmp = checklib.tempdir("hg6-")
   522      try:
   523          parts.extend(visual_parts(ctx, tmp))
   524          parts.append(job_part(ctx, generated(ctx)))
   525      finally:
   526          checklib.rmtree(tmp)
   527      voice = []
   528      for v in daylib.versions(ctx):
   529          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   530          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   531          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   532          synth = bool(TTS.search(NEG.sub("", decl)))
   533          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   534              voice.append(f"{v}: synthetic voice not declared or postable")
   535          if m.get("postable") is not False:
   536              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   537              if au and (synth or not (REAL_VOICE.search(decl) or recorded_phone(ctx, ctx.path(daylib.rel(v)), m, r))):
   538                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   539      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   540      parts.extend(provenance_parts(ctx))
   541      for v in daylib.versions(ctx):
   542          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   543          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   544      return ctx.all_of(parts)

 succeeded in 49ms:
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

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
/bin/zsh -lc 'ls 08-audit/gate-tests/fixes 03-pipelines/cut/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/cut/tests:
__init__.py
__pycache__
test_assemble.py
test_core.py
test_provenance.py
test_recipes.py
test_review_fixes.py
test_zab68_end_question.py
test_zab68_privacy.py

08-audit/gate-tests/fixes:
__pycache__
test_a3_discovery.py
test_a4_acceptance.py
test_b1_acceptance.py
test_b1_http_findings.py
test_b1_sol_findings.py
test_b5_acceptance.py
test_c1_acceptance.py
test_c1_graph_idna_xml.py
test_c1_keyword_and_fetch_regressions.py
test_c1_retained_evidence.py
test_c1_source_provenance.py
test_c2_acceptance.py
test_c2_content_and_reviews.py
test_c2_spoken_and_cuts.py
test_c2_suite_isolation.py
test_c2_visible_text_and_evidence.py
test_c3_acceptance.py
test_c3_obscuration_columns_weekdays.py
test_c3_paint_consent_hours.py
test_c3_sol_findings.py
test_c4_followup_regressions.py
test_c4_painted_ranks.py
test_c4_sol_findings.py
test_d1_sol_findings.py
test_d2_sol_findings.py
test_d2_tail_source_contract.py
test_d3_acceptance.py
test_d3_runtime_regressions.py
test_d3_sol_findings.py
test_d4_acceptance.py
test_d4_sol_findings.py
test_d5_acceptance.py
test_d5_sol_regressions.py
test_d6_acceptance.py
test_d7_acceptance.py
test_d7_sol_findings.py
test_d8_acceptance.py
test_d8_media_bindings.py
test_d8_sol_findings.py
test_e1_acceptance.py
test_e1_sol_timeline.py
test_e2_evidence.py
test_e2_percentage_disclaimers.py
test_e2_runtime.py
test_e2_sol_findings.py
test_e3_sol_findings.py
test_e4_acceptance.py
test_e4_sol_findings.py
test_f1_acceptance.py
test_f1_carousel_panel.py
test_f1_embedded_text.py
test_f1_measurement_errors.py
test_f1_panel_order.py
test_f1_source_binding.py
test_f2_acceptance.py
test_f2_control_scope.py
test_f2_review_regressions.py
test_f2_sol_findings.py
test_g1_acceptance.py
test_g1_rendered_facts.py
test_g1_review_regressions.py
test_g1_schema_coverage.py
test_g1_sol_findings.py
test_g1_static_html.py
test_g1_text_coverage.py
test_g2_acceptance.py
test_g2_review_regressions.py
test_g2_sol_findings.py
test_g2_sol_optout_postal.py
test_h1_export_reconciliation.py
test_h1_sol_findings.py
test_h1_source_identity.py
test_h2_acceptance.py
test_h2_rendered_evidence.py
test_h2_review_regressions.py
test_h2_sol_findings.py
test_hg1_destination_findings.py
test_hg1_request_config.py
test_hg1_review_regressions.py
test_hg1_scan_findings.py
test_hg1_sol_findings.py
test_hg3_acceptance.py
test_hg3_sol_findings.py
test_hg4_acceptance.py
test_hg4_findings.py
test_hg4_review_regressions.py
test_hg4_sol_findings.py
test_hg5_acceptance.py
test_hg5_sol_findings.py
test_hg6_acceptance.py
test_hg6_sol_findings.py
test_hg6_video_lineage.py
test_hg7_acceptance.py
test_hg7_labels_and_speech.py
test_hg7_runtime.py
test_hg7_sol_findings.py
test_hg8_acceptance.py
test_hg8_replay_context.py
test_hg8_replay_regressions.py
test_hg8_sol_findings.py
test_hg9_acceptance.py
test_hg9_sol_findings.py
test_i1_acceptance.py
test_i1_blind_links_and_drop_binding.py
test_i1_review_provenance.py
test_i1_sol_findings.py
test_i2_acceptance.py
test_i2_carousel_directory.py
test_i2_inventory_modality.py
test_i2_sol_pairing.py
test_i3_acceptance.py
test_i4_acceptance.py
test_i4_review_regressions.py
test_i4_sol_findings.py
test_j1_acceptance.py
test_j1_sol_findings.py
test_k1_sink_evidence.py
test_k1_sol_findings.py
test_p02_review_fixes.py
test_zab68_k1_scope.py
test_zab68_sol_release.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/music.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/provenance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def assemble_audio|def loudnorm|def sh|common|subprocess|temp|runlog' 03-pipelines/cut/render.py 03-pipelines/cut/common.py 03-pipelines/product/procs.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6|job_part|visual_parts|audio_provenance|def probe|def jev_noul|def tempdir|def all_of|def sh|def _run|def versions|def rel' 03-pipelines/verify/checklib.py 03-pipelines/verify/ctx.py 03-pipelines/verify/daylib.py 03-pipelines/verify/tests/test_acceptance_core.py 03-pipelines/verify/tests/test_verify.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 41ms:
     1  """Audio provenance, measured from the bytes by the cut pipeline (HG6, P13-HGb-6.6).
     2  
     3  A rights line or `ai_disclosure` is a claim. This step measures where the source audio came from. When the day's source folder
     4  holds a synthetic-voice master (the file the rehearsal tool wrote with macOS `say`), the audio track of the source video is
     5  decoded and its loudness envelope is correlated with the master's. A match means the footage carries that synthetic voice,
     6  whatever any text says. When no master matches, the record says `unmatched`: the pipeline cannot prove a human voice from the
     7  bytes (there is no voice classifier), so a recorded voice stays a claim that a person confirms with the speaker's consent.
     8  
     9  The record goes to the pack as `render.json` (`audio_provenance`). HG6 runs the same function again on the raw source and
    10  compares.
    11  """
    12  from __future__ import annotations
    13  
    14  import array
    15  import math
    16  import shutil
    17  import tempfile
    18  from pathlib import Path
    19  
    20  from _lib.hashing import sha256_file
    21  
    22  from . import common as cm
    23  
    24  SCHEMA = "audio-provenance-v1"
    25  ENV_SR = 8000            # decode rate for the comparison
    26  FRAME_S = 0.02           # envelope frame
    27  MAX_LAG_S = 0.25         # the source may sit a little later than the master (encoder delay)
    28  MATCH_R = 0.9            # Pearson r on the loudness envelope at or above this = same audio
    29  MIN_FRAMES = 200
    30  
    31  
    32  def _mono8k(src: Path, dst: Path) -> array.array:
    33      cm.ffmpeg(["-i", str(src), "-vn", "-ac", "1", "-ar", str(ENV_SR), "-c:a", "pcm_s16le", str(dst)], timeout=300)
    34      samples, sr = cm.read_wav(dst)
    35      if sr != ENV_SR:
    36          raise cm.CutError(f"{src.name}: decoded at {sr} Hz, not {ENV_SR}")
    37      return samples
    38  
    39  
    40  def envelope(samples: array.array, sr: int = ENV_SR, frame_s: float = FRAME_S) -> list[float]:
    41      n = max(1, int(sr * frame_s))
    42      out = []
    43      for i in range(0, len(samples) - n + 1, n):
    44          acc = 0
    45          for j in range(i, i + n):
    46              v = samples[j]
    47              acc += v * v
    48          out.append(10.0 * math.log10(acc / n + 1.0))     # dB of the frame energy, floored by the +1
    49      return out
    50  
    51  
    52  def pearson(a: list[float], b: list[float]) -> float:
    53      n = min(len(a), len(b))
    54      if n < 2:
    55          return 0.0
    56      a, b = a[:n], b[:n]
    57      ma, mb = sum(a) / n, sum(b) / n
    58      num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    59      da = math.sqrt(sum((x - ma) ** 2 for x in a))
    60      db = math.sqrt(sum((y - mb) ** 2 for y in b))
    61      return num / (da * db) if da > 0 and db > 0 else 0.0
    62  
    63  
    64  def best_match(src_env: list[float], master_env: list[float]) -> tuple[float, float]:
    65      """(best Pearson r, lag in seconds; positive = the source is later than the master) over +-MAX_LAG_S."""
    66      k = int(round(MAX_LAG_S / FRAME_S))
    67      best = (-1.0, 0)
    68      for lag in range(-k, k + 1):
    69          if lag >= 0:
    70              a, b = src_env[lag:], master_env
    71          else:
    72              a, b = src_env, master_env[-lag:]
    73          n = min(len(a), len(b))
    74          if n < MIN_FRAMES:
    75              continue
    76          r = pearson(a[:n], b[:n])
    77          if r > best[0]:
    78              best = (r, lag)
    79      return round(best[0], 4), round(best[1] * FRAME_S, 3)
    80  
    81  
    82  def audio_stream(path: Path) -> dict:
    83      s = next((x for x in cm.probe(path)["streams"] if x.get("codec_type") == "audio"), None)
    84      if not s:
    85          return {}
    86      return {"codec": s.get("codec_name"), "sample_rate": int(s.get("sample_rate", 0) or 0), "channels": int(s.get("channels", 0) or 0),
    87              "duration_s": round(float(s.get("duration", 0) or 0), 3)}
    88  
    89  
    90  def audio_provenance(raw: Path, src_doc: dict, *, tmp: Path | None = None) -> dict:
    91      """Measure the source audio of one day against the synthetic master in its source folder."""
    92      src = raw / str(src_doc["file"])
    93      own = tmp is None
    94      tmp = Path(tmp) if tmp else Path(tempfile.mkdtemp(prefix="audio-prov-"))
    95      tmp.mkdir(parents=True, exist_ok=True)
    96      try:
    97          rec = {"schema": SCHEMA, "source_file": src.name, "source_sha256": sha256_file(src), "source_kind": src_doc.get("kind"),
    98                 "audio_stream": audio_stream(src), "method": f"Pearson r of the {FRAME_S * 1000:.0f} ms loudness envelope (dB) of the source audio "
    99                 f"against the synthetic master, best lag within +-{MAX_LAG_S} s, match at r >= {MATCH_R}"}
   100          master_doc = src_doc.get("audio_master") if isinstance(src_doc.get("audio_master"), dict) else None
   101          master = raw / str(master_doc["file"]) if master_doc and master_doc.get("file") else None
   102          if master is None or not master.is_file():
   103              rec.update({"voice": "unmatched", "synthetic_master": None, "r": None, "lag_s": None, "matched": False,
   104                          "note": "no synthetic master is on record for this source; the bytes cannot show a human voice, so a recorded voice "
   105                                  "stays a claim for a person to confirm with the speaker's consent"})
   106              return rec
   107          msha = sha256_file(master)
   108          senv = envelope(_mono8k(src, tmp / "src8k.wav"))
   109          menv = envelope(_mono8k(master, tmp / "master8k.wav"))
   110          r, lag = best_match(senv, menv)
   111          matched = r >= MATCH_R and msha == master_doc.get("sha256")
   112          rec.update({"voice": "synthetic" if matched else "unmatched",
   113                      "synthetic_master": {"file": master.name, "sha256": msha, "recorded_sha256": master_doc.get("sha256"),
   114                                           "generator": master_doc.get("generator"), "voices": master_doc.get("voices")},
   115                      "r": r, "lag_s": lag, "matched": matched})
   116          return rec
   117      finally:
   118          if own:
   119              shutil.rmtree(tmp, ignore_errors=True)

 succeeded in 26ms:
03-pipelines/cut/render.py:5:without footage and this module adds the footage layer and a lighter scrim to the built project (the template
03-pipelines/cut/render.py:13:import subprocess
03-pipelines/cut/render.py:21:from . import common as cm
03-pipelines/cut/render.py:54:def assemble_audio(edl: dict, src: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:76:def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
03-pipelines/cut/render.py:112:# daily plan does not mount it. The block stays in 06-templates/motion for other layouts.
03-pipelines/cut/render.py:137:        return {"template": "daily-v1", "day": day, "total": total, "duration": dur, "hook": hook, "captions": cues,
03-pipelines/cut/render.py:164:    return {"template": "daily-v1", "day": day, "total": total, "duration": dur, "hook": hook, "captions": cues,
03-pipelines/cut/render.py:169:    """What the render mounted: per block, its template, the composition file as built (sha256 of the bytes HyperFrames read)
03-pipelines/cut/render.py:180:        tpl = root / "06-templates" / "motion" / name / "block.html"
03-pipelines/cut/render.py:184:             "template": f"06-templates/motion/{name}/block.html", "template_sha256": sha256_file(tpl),
03-pipelines/cut/render.py:190:    return {"schema": "blocks-v1", "template": plan["template"], "duration": plan["duration"], "fps": cm.FPS,
03-pipelines/cut/render.py:200:    build = root / "06-templates" / "video" / "daily-v1" / "build.py"
03-pipelines/cut/render.py:260:    (the proof shot of the first acceptance run did). The built project (not the template) is patched so a chunk never starts
03-pipelines/cut/render.py:262:    template stops the build instead of rendering overlap."""
03-pipelines/cut/render.py:350:    for attempt in range(3):
03-pipelines/cut/render.py:357:        if m["true_peak_dbtp"] is not None and m["true_peak_dbtp"] > -1.0 and attempt < 2:
03-pipelines/cut/common.py:1:"""Shared helpers of the cut pipeline: paths, the sanitised subprocess, ffprobe, whisper, WAV maths.
03-pipelines/cut/common.py:16:import subprocess
03-pipelines/cut/common.py:109:def sh(argv: list[str], *, timeout: float | None = None, check: bool = False, **kw) -> subprocess.CompletedProcess:
03-pipelines/cut/common.py:112:    r = subprocess.run(argv, env=envsafe.tool_env(), timeout=timeout, **kw)
03-pipelines/cut/common.py:118:def ffmpeg(args: list[str], *, timeout: float | None = 900, check: bool = True) -> subprocess.CompletedProcess:
03-pipelines/product/procs.py:10:import subprocess
03-pipelines/product/procs.py:17:def _kill_group(proc: subprocess.Popen) -> None:
03-pipelines/product/procs.py:26:        except subprocess.TimeoutExpired:
03-pipelines/product/procs.py:34:    except subprocess.TimeoutExpired:
03-pipelines/product/procs.py:39:    stdout = subprocess.PIPE if capture_output else None
03-pipelines/product/procs.py:40:    stderr = subprocess.PIPE if capture_output else None
03-pipelines/product/procs.py:42:        stdin = subprocess.DEVNULL
03-pipelines/product/procs.py:44:        stdin = subprocess.PIPE
03-pipelines/product/procs.py:45:    proc = subprocess.Popen(argv, env=env, stdout=stdout, stderr=stderr, stdin=stdin, text=text, cwd=cwd, start_new_session=True)
03-pipelines/product/procs.py:48:    except subprocess.TimeoutExpired as exc:
03-pipelines/product/procs.py:52:        except (subprocess.TimeoutExpired, ValueError, OSError):
03-pipelines/product/procs.py:54:        raise subprocess.TimeoutExpired(argv, timeout, output=exc.output, stderr=exc.stderr) from None
03-pipelines/product/procs.py:58:    cp = subprocess.CompletedProcess(argv, proc.returncode, out, err)
03-pipelines/product/procs.py:64:def run(argv: list[str], **kw) -> subprocess.CompletedProcess:

 succeeded in 49ms:
     1  """An original music bed, written in code (no generated voice, no third-party sample, no licence to buy).
     2  
     3  The bed is a slow A-minor pad (detuned sines, long attack) with a soft plucked figure on top. It is the same on every
     4  run: no random numbers, the score is a table in this file. It is then loudness-normalised in two passes to -14 LUFS
     5  and encoded once to AAC (.m4a), so the muxer only copies it.
     6  """
     7  from __future__ import annotations
     8  
     9  import json
    10  import math
    11  import struct
    12  import wave
    13  from pathlib import Path
    14  
    15  from . import procs
    16  
    17  SR = 48000
    18  TARGET_LUFS = -14.0
    19  TARGET_TP = -1.5
    20  # A natural minor: Am9, Fmaj7, Cadd9, Gsus2 -> one chord per bar, 72 bpm, 4 beats a bar.
    21  BPM = 72.0
    22  CHORDS = [  # (root_hz, [intervals in semitones from root])
    23      (110.00, [0, 7, 12, 15, 19]),   # A  : A E A C E
    24      (87.31,  [0, 7, 12, 16, 19]),   # F  : F C F A C
    25      (130.81, [0, 7, 12, 16, 19]),   # C  : C G C E G
    26      (98.00,  [0, 7, 12, 14, 19]),   # G  : G D G A D
    27  ]
    28  PLUCK_PATTERN = [12, 19, 24, 19, 15, 19, 12, 7]   # semitones above the root, one per eighth note
    29  
    30  
    31  def hz(root: float, semis: float) -> float:
    32      return root * 2 ** (semis / 12.0)
    33  
    34  
    35  def synth(duration_s: float) -> list[tuple[list[float], list[float]]]:
    36      """Return (left, right) float lists of duration_s * SR samples. Deterministic."""
    37      n = int(round(duration_s * SR))
    38      left = [0.0] * n
    39      right = [0.0] * n
    40      beat = 60.0 / BPM
    41      bar = 4 * beat
    42      # pad: each bar a chord, 2.4 s attack and release overlap, two detuned voices per note and channel
    43      nbars = int(math.ceil(duration_s / bar)) + 1
    44      for b in range(nbars):
    45          root, ints = CHORDS[b % len(CHORDS)]
    46          t0 = b * bar
    47          length = bar + 2.4
    48          for k, st in enumerate(ints):
    49              f = hz(root, st)
    50              amp = 0.055 if k else 0.08
    51              for ch, detune in ((left, 0.997), (right, 1.003)):
    52                  _add_voice(ch, t0, length, f * detune, amp, attack=2.4, release=2.4, n=n)
    53      # pluck figure from bar 2, eighth notes
    54      step = beat / 2
    55      steps = int(duration_s / step)
    56      for i in range(steps):
    57          t = i * step
    58          if t < 2 * bar:
    59              continue
    60          root, _ = CHORDS[int(t // bar) % len(CHORDS)]
    61          semis = PLUCK_PATTERN[i % len(PLUCK_PATTERN)]
    62          accent = 1.0 if i % 8 == 0 else 0.62
    63          f = hz(root * 2, semis)
    64          pan = 0.35 + 0.3 * math.sin(i * 0.7)
    65          for ch, g in ((left, 1.0 - pan), (right, pan)):
    66              _add_pluck(ch, t, f, 0.05 * accent * g * 1.6, n=n)
    67      # master fade in and out
    68      fin, fout = int(1.5 * SR), int(2.5 * SR)
    69      for ch in (left, right):
    70          for i in range(min(fin, n)):
    71              ch[i] *= i / fin
    72          for i in range(min(fout, n)):
    73              ch[n - 1 - i] *= i / fout
    74      return [(left, right)]
    75  
    76  
    77  def _add_voice(ch: list[float], t0: float, length: float, f: float, amp: float, *, attack: float, release: float, n: int) -> None:
    78      i0 = int(t0 * SR)
    79      cnt = int(length * SR)
    80      w = 2 * math.pi * f / SR
    81      a, r = int(attack * SR), int(release * SR)
    82      for j in range(cnt):
    83          i = i0 + j
    84          if i >= n:
    85              break
    86          if i < 0:
    87              continue
    88          env = 1.0
    89          if j < a:
    90              env = 0.5 - 0.5 * math.cos(math.pi * j / a)
    91          elif j > cnt - r:
    92              env = 0.5 - 0.5 * math.cos(math.pi * (cnt - j) / r)
    93          ch[i] += amp * env * (math.sin(w * j) + 0.25 * math.sin(2 * w * j))
    94  
    95  
    96  def _add_pluck(ch: list[float], t0: float, f: float, amp: float, *, n: int) -> None:
    97      i0 = int(t0 * SR)
    98      cnt = int(1.4 * SR)
    99      w = 2 * math.pi * f / SR
   100      for j in range(cnt):
   101          i = i0 + j
   102          if i >= n:
   103              break
   104          env = math.exp(-j / (0.28 * SR)) * min(1.0, j / (0.004 * SR))
   105          ch[i] += amp * env * (math.sin(w * j) + 0.3 * math.sin(2 * w * j + 0.5))
   106  
   107  
   108  def write_wav(path: Path, duration_s: float) -> Path:
   109      (left, right), = synth(duration_s)
   110      peak = max(max(abs(x) for x in left), max(abs(x) for x in right)) or 1.0
   111      scale = 0.89 / peak
   112      frames = bytearray()
   113      pack = struct.Struct("<hh").pack
   114      for l, r in zip(left, right):
   115          frames += pack(int(max(-1.0, min(1.0, l * scale)) * 32767), int(max(-1.0, min(1.0, r * scale)) * 32767))
   116      path.parent.mkdir(parents=True, exist_ok=True)
   117      with wave.open(str(path), "wb") as w:
   118          w.setnchannels(2)
   119          w.setsampwidth(2)
   120          w.setframerate(SR)
   121          w.writeframes(bytes(frames))
   122      return path
   123  
   124  
   125  def measure(path: Path) -> dict:
   126      """ffmpeg loudnorm analysis (integrated LUFS, true peak, LRA, thresholds)."""
   127      p = procs.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-af",
   128                     f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:print_format=json", "-f", "null", "-"], timeout=300)
   129      txt = p.stderr
   130      i = txt.rfind("{")
   131      return json.loads(txt[i:txt.rfind("}") + 1])
   132  
   133  
   134  def normalise_encode(wav: Path, dest: Path) -> dict:
   135      """Two-pass loudnorm to -14 LUFS / -1.5 dBTP, one AAC encode (48 kHz stereo, 192 kbps)."""
   136      m = measure(wav)
   137      flt = (f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
   138             f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=summary")
   139      dest.parent.mkdir(parents=True, exist_ok=True)
   140      p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(wav), "-af", flt + ",aresample=48000", "-c:a", "aac", "-b:a", "192k",
   141                     "-ar", "48000", "-ac", "2", str(dest)], timeout=300)
   142      if p.returncode:
   143          raise RuntimeError("audio encode failed: " + p.stderr[-300:])
   144      return {"pass1": m}
   145  
   146  
   147  def build_bed(dest: Path, duration_s: float, work: Path) -> dict:
   148      """Synthesize, normalise and encode one bed. Returns a record for the manifest."""
   149      work.mkdir(parents=True, exist_ok=True)
   150      wav = work / (dest.stem + ".wav")
   151      write_wav(wav, duration_s)
   152      info = normalise_encode(wav, dest)
   153      wav.unlink(missing_ok=True)
   154      return {"file": dest.name, "duration_s": duration_s, "synth": "stdlib additive, A natural minor, 72 bpm", **info}

 succeeded in 29ms:
03-pipelines/verify/checklib.py:48:def probe(ctx, path) -> dict | None:
03-pipelines/verify/checklib.py:114:def tempdir(prefix: str = "verify-") -> Path:
03-pipelines/verify/checklib.py:207:def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
03-pipelines/verify/ctx.py:174:    def rel(self, p: str | Path) -> str:
03-pipelines/verify/ctx.py:183:    def sha(self, rel: str | Path) -> str | None:
03-pipelines/verify/ctx.py:247:    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
03-pipelines/verify/ctx.py:265:    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
03-pipelines/verify/ctx.py:324:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
03-pipelines/verify/daylib.py:13:def versions(ctx) -> list[str]:
03-pipelines/verify/daylib.py:18:def rel(v: str, name: str = "") -> str:
03-pipelines/verify/tests/test_verify.py:926:    def sh(self, argv, **kw):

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
/bin/zsh -lc 'wc -l 08-audit/gate-tests/fixes/test_hg6_acceptance.py 08-audit/gate-tests/fixes/test_hg6_sol_findings.py 08-audit/gate-tests/fixes/test_hg6_video_lineage.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     388 08-audit/gate-tests/fixes/test_hg6_acceptance.py
      68 08-audit/gate-tests/fixes/test_hg6_sol_findings.py
     156 08-audit/gate-tests/fixes/test_hg6_video_lineage.py
     612 total

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_acceptance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 245' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py 1 48' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 23ms:
     1  """HG6 sink regressions: local media only; Jev's external boundary is replaced."""
     2  import array
     3  import hashlib
     4  import importlib.util
     5  import json
     6  import math
     7  import shutil
     8  import subprocess
     9  import sys
    10  import tempfile
    11  import unittest
    12  import wave
    13  from pathlib import Path
    14  from unittest.mock import patch
    15  
    16  ENGINE = Path(__file__).resolve().parents[3]
    17  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    18  from cut import provenance, render
    19  from verify.ctx import Ctx, Shared
    20  
    21  spec = importlib.util.spec_from_file_location("hg6_acceptance", ENGINE / "08-audit/checks/HG6.py")
    22  hg6 = importlib.util.module_from_spec(spec)
    23  spec.loader.exec_module(hg6)
    24  
    25  
    26  class Fixture(unittest.TestCase):
    27      def setUp(self):
    28          self.tmp = tempfile.TemporaryDirectory()
    29          self.addCleanup(self.tmp.cleanup)
    30          self.root = Path(self.tmp.name)
    31          shared = Shared(self.root, "hg6-test")
    32          self.addCleanup(shared.close)
    33          self.ctx = Ctx(shared, "HG6")
    34  
    35      def write(self, path, doc):
    36          path.parent.mkdir(parents=True, exist_ok=True)
    37          path.write_text(json.dumps(doc))
    38  
    39  
    40  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    41  class Audio(Fixture):
    42      def fixture(self, master=False):
    43          raw = self.root / "assets/raw/day-01"
    44          raw.mkdir(parents=True)
    45          self.pack = self.ctx.path(hg6.daylib.rel("v1"))
    46          self.pack.mkdir(parents=True)
    47          wav = raw / "voice.wav"
    48          samples = array.array("h", (int((2500 + (n // 1600 * 7919 % 6000)) * math.sin(n * .173)) for n in range(6 * 48000)))
    49          if sys.byteorder != "little":
    50              samples.byteswap()
    51          with wave.open(str(wav), "wb") as f:
    52              f.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    53              f.writeframes(samples.tobytes())
    54          self.source = raw / "source.mp4"
    55          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=6", "-i", wav,
    56                  "-c:v", "libx264", "-c:a", "aac", "-b:a", "192k", "-shortest", self.source)
    57          self.doc = {"file": self.source.name, "sha256": self.ctx.sha(self.source), "kind": "phone_footage"}
    58          if master:
    59              self.doc["audio_master"] = {"file": wav.name, "sha256": self.ctx.sha(wav)}
    60          self.write(raw / "source.json", self.doc)
    61          # Non-native footage receives ingest's additional AAC encode before cutting.
    62          converted, pcm = self.root / "ingest.m4a", self.root / "pcm.wav"
    63          self.ff("-i", self.source, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", converted)
    64          self.ff("-i", converted, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm)
    65          edl = {"segments": [{"src_in": .5, "src_out": 5.5, "out_in": 0., "out_out": 5., "audio_until": 5.2}]}
    66          cut = render.assemble_audio(edl, pcm, self.root / "cut.wav")
    67          norm = self.root / "norm.wav"
    68          loud = render.loudnorm(cut, norm)
    69          self.final = self.pack / "final-9x16.mp4"
    70          render.mux(self.source, norm, self.final)
    71          self.rec = provenance.audio_provenance(raw, self.doc, tmp=self.root / "prov")
    72          self.report = {"audio_provenance": self.rec, "final_sha256": self.ctx.sha(self.final), "loudnorm": loud}
    73          self.write(self.pack / "edl.json", edl)
    74          self.write(self.pack / "render.json", self.report)
    75          self.write(self.pack / "manifest.json", {
    76              "inputs": [{"role": "source-footage", "path": str(self.source), "sha256": self.ctx.sha(self.source)}],
    77              "outputs": [{"path": "edl.json", "sha256": self.ctx.sha(self.pack / "edl.json")}],
    78              "ai_generated": master, "postable": not master})
    79          self.write(self.pack / "rights.json", {"source": "synthetic voice" if master else "recorded human voice"})
    80  
    81      def ff(self, *args):
    82          p = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *map(str, args)],
    83                             capture_output=True, text=True, timeout=60)
    84          self.assertEqual(p.returncode, 0, p.stderr[-500:])
    85  
    86      def test_recorded_source_without_master_accepts_null_correlation(self):
    87          self.fixture()
    88          parts = hg6.provenance_parts(self.ctx)
    89          self.assertTrue(all(ok for _, ok, _ in parts), parts)
    90  
    91      def test_source_record_cannot_measure_an_unrelated_file(self):
    92          self.fixture(master=True)
    93          other = self.source.parent / "other.mp4"
    94          shutil.copyfile(self.source, other)
    95          self.doc.update(file=other.name, audio_master=None)
    96          self.write(self.source.parent / "source.json", self.doc)
    97          self.report["audio_provenance"] = provenance.audio_provenance(other.parent, self.doc, tmp=self.root / "other-prov")
    98          self.write(self.pack / "render.json", self.report)
    99          parts = hg6.provenance_parts(self.ctx)
   100          self.assertTrue(any(not ok for name, ok, _ in parts if name.startswith("the source audio is measured")), parts)
   101  
   102      def test_replaced_final_audio_fails_even_with_updated_final_hash(self):
   103          self.fixture(master=True)
   104          replacement = self.root / "replacement.mp4"
   105          self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
   106                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-shortest", replacement)
   107          shutil.copyfile(replacement, self.final)
   108          self.report["final_sha256"] = self.ctx.sha(self.final)
   109          self.write(self.pack / "render.json", self.report)
   110          parts = hg6.provenance_parts(self.ctx)
   111          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   112  
   113      def test_unchanged_synthetic_rehearsal_replays_successfully(self):
   114          self.fixture(master=True)
   115          parts = hg6.provenance_parts(self.ctx)
   116          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   117  
   118      def test_audio_outside_day1_requires_provenance(self):
   119          self.fixture()
   120          product = self.ctx.path(f"{hg6.O}/product/film-16x9.mp4")
   121          product.parent.mkdir(parents=True)
   122          shutil.copyfile(self.final, product)
   123          self.write(product.parent / "manifest.json", {"pipeline": "product", "ai_generated": False,
   124                     "outputs": [{"path": product.name, "sha256": self.ctx.sha(product)}]})
   125          self.write(product.parent / "rights.json", {"source": "original synthesised music bed"})
   126          parts = hg6.provenance_parts(self.ctx)
   127          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   128  
   129      def test_audio_only_shipped_file_requires_provenance(self):
   130          self.fixture()
   131          audio = self.ctx.path(f"{hg6.O}/extra/narration.m4a")
   132          audio.parent.mkdir(parents=True)
   133          self.ff("-i", self.source, "-vn", "-c:a", "copy", audio)
   134          parts = hg6.provenance_parts(self.ctx)
   135          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   136  
   137      def test_added_audio_stream_cannot_hide_behind_the_first(self):
   138          self.fixture()
   139          extra = self.root / "two-streams.mp4"
   140          self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
   141                  "-map", "0:v:0", "-map", "0:a:0", "-map", "1:a:0", "-c:v", "copy", "-c:a:0", "copy", "-c:a:1", "aac", extra)
   142          shutil.copyfile(extra, self.final)
   143          self.report["final_sha256"] = self.ctx.sha(self.final)
   144          self.write(self.pack / "render.json", self.report)
   145          parts = hg6.provenance_parts(self.ctx)
   146          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   147  
   148      def voice_part(self):
   149          with patch.object(hg6, "visual_parts", return_value=[]), patch.object(hg6, "provenance_parts", return_value=[]):
   150              result = hg6.run(self.ctx)
   151          return next(p for p in result["parts"] if "a postable pack with audio" in p["name"])
   152  
   153      def test_producer_phone_rights_with_ticket_consent_are_recorded_audio(self):
   154          from cut.pack import rights_for
   155          self.fixture()
   156          self.doc.update(postable=True, consent_source="ZAB-17")
   157          self.write(self.source.parent / "source.json", self.doc)
   158          self.write(self.pack / "rights.json", rights_for(1, self.doc, "script.json", self.final.name))
   159          self.assertTrue(self.voice_part()["ok"])
   160  
   161      def test_phone_rights_do_not_substitute_for_verified_source_consent(self):
   162          from cut.pack import rights_for
   163          self.fixture()
   164          claimed = dict(self.doc, postable=True, consent_source="ZAB-17")
   165          self.write(self.pack / "rights.json", rights_for(1, claimed, "script.json", self.final.name))
   166          self.assertFalse(self.voice_part()["ok"])
   167  
   168      def test_cut_proxy_audio_replays_from_verified_final(self):
   169          self.fixture()
   170          render.make_proxy(self.final, self.pack / "proxy-480.mp4")
   171          parts = hg6.provenance_parts(self.ctx)
   172          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   173  
   174      def test_cut_outside_day1_receives_the_same_source_replay(self):
   175          self.fixture()
   176          other = self.ctx.path(f"{hg6.O}/day02/v1")
   177          shutil.copytree(self.pack, other)
   178          man = self.ctx.json(other / "manifest.json")
   179          man["pipeline"] = "cut"
   180          self.write(other / "manifest.json", man)
   181          parts = hg6.provenance_parts(self.ctx)
   182          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   183          self.assertTrue(any("day02" in name and "delivered audio" in name for name, _, _ in parts))
   184  
   185      def test_original_excerpt_audio_replays_from_verified_source(self):
   186          from cut import run as cutrun
   187          self.fixture()
   188          edl = self.ctx.json(self.pack / "edl.json")
   189          edl["cuts"] = [{"src_before": 2., "src_after": 3.}]
   190          self.write(self.pack / "edl.json", edl)
   191          man = self.ctx.json(self.pack / "manifest.json")
   192          man["outputs"][0]["sha256"] = self.ctx.sha(self.pack / "edl.json")
   193          self.write(self.pack / "manifest.json", man)
   194          ingested = self.root / "ingested.mp4"
   195          self.ff("-i", self.source, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", ingested)
   196          intervals, _ = cutrun.excerpt_intervals(edl, 6.)
   197          video = [f"[0:v]trim=start={v['src_s']:.4f}:end={v['src_e']:.4f},setpts=PTS-STARTPTS[v{k}]" for k, v in enumerate(intervals)]
   198          audio = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   199          concat = "".join(f"[v{k}][a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=1:a=1[v][a]"
   200          full = self.root / "excerpts.mp4"
   201          self.ff("-i", ingested, "-filter_complex", ";".join(video + audio + [concat]), "-map", "[v]", "-map", "[a]",
   202                  "-c:v", "libx264", "-r", "30", "-c:a", "aac", "-b:a", "96k", full)
   203          cutrun.make_original_proxy(full, self.pack / "original-excerpts-360.mp4")
   204          parts = hg6.provenance_parts(self.ctx)
   205          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   206  
   207      def test_phone_consent_must_match_the_verified_source_record(self):
   208          from cut.pack import rights_for
   209          self.fixture()
   210          self.doc.update(postable=True, consent_source="ZAB-17")
   211          self.write(self.source.parent / "source.json", self.doc)
   212          rights = rights_for(1, dict(self.doc, consent_source="ZAB-18"), "script.json", self.final.name)
   213          self.write(self.pack / "rights.json", rights)
   214          self.assertFalse(self.voice_part()["ok"])
   215  
   216  
   217  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
   218  class ProductAudio(Fixture):
   219      ff = Audio.ff
   220  
   221      def fixture(self):
   222          from product import music
   223          self.pack = self.ctx.path(f"{hg6.O}/product")
   224          self.pack.mkdir(parents=True)
   225          bed = self.root / "music.m4a"
   226          music.build_bed(bed, 2., self.root / "music-work")
   227          self.film = self.pack / "film-16x9.mp4"
   228          self.proxy = self.pack / "proxy-16x9.mp4"
   229          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=2", "-i", bed,
   230                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-c:a", "copy", "-shortest", self.film)
   231          self.ff("-i", self.film, "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", "-ac", "2", self.proxy)
   232          self.record()
   233  
   234      def record(self):
   235          scenes = self.pack / "scenes.json"
   236          self.write(scenes, {"formats": {"16x9": {"scenes": [{"dur": 2.}], "render": {
   237              "output": self.film.name, "output_sha256": self.ctx.sha(self.film),
   238              "proxy": {"file": self.proxy.name, "sha256": self.ctx.sha(self.proxy)}}}}})
   239          self.write(self.pack / "manifest.json", {"pipeline": "product", "outputs": [
   240              {"path": p.name, "sha256": self.ctx.sha(p)} for p in (scenes, self.film, self.proxy)]})
   241  
   242      def parts(self):
   243          work = self.root / "replay"
   244          work.mkdir()
   245          media = [(p, hg6.checklib.probe(self.ctx, p)) for p in (self.film, self.proxy)]
   246          return hg6.shipped_audio_parts(self.ctx, media, {}, {}, work)
   247  
   248      def test_original_instrumental_music_and_proxy_pass(self):
   249          self.fixture()
   250          parts = self.parts()
   251          self.assertEqual(len(parts), 2)
   252          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   253  
   254      def test_replaced_film_audio_fails_even_with_updated_records(self):
   255          self.fixture()
   256          replacement = self.root / "replacement.mp4"
   257          self.ff("-i", self.film, "-f", "lavfi", "-i", "sine=frequency=900:duration=2",
   258                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-ac", "2", "-shortest", replacement)
   259          shutil.copyfile(replacement, self.film)
   260          self.record()
   261          parts = self.parts()
   262          self.assertFalse(parts[0][1], parts)
   263  
   264      def test_replaced_proxy_audio_fails_even_with_updated_records(self):
   265          self.fixture()
   266          replacement = self.root / "replacement.mp4"
   267          self.ff("-i", self.proxy, "-f", "lavfi", "-i", "sine=frequency=900:duration=2",
   268                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-ac", "2", "-shortest", replacement)
   269          shutil.copyfile(replacement, self.proxy)
   270          self.record()
   271          parts = self.parts()
   272          self.assertFalse(parts[1][1], parts)
   273  
   274  
   275  class VisualAndJobs(Fixture):
   276      def fake_grab(self, ctx, src, t, png):
   277          png.write_bytes(Path(src).read_bytes())
   278          return True
   279  
   280      def visual(self, marker, suffix, day=False, unavailable=False):
   281          path = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4") if day else f"{hg6.O}/product/asset{suffix}")
   282          path.parent.mkdir(parents=True, exist_ok=True)
   283          path.write_bytes(marker)
   284          def jev(images, questions):
   285              if unavailable:
   286                  return None
   287              data = next(iter(images.values())).read_bytes()
   288              return {q: (.95 if (q == "genperson" and data == b"face") or (q == "genui" and data == b"fake-ui") else .01)
   289                      for q in questions}
   290          def probe(ctx, src):
   291              return {"format": {"duration": "24"} if Path(src).suffix == ".mp4" else {}, "streams": [{"codec_type": "video"}]}
   292          with patch.object(hg6, "_grab", self.fake_grab), patch.object(hg6.checklib, "probe", side_effect=probe), \
   293               patch.object(hg6.checklib, "jev_noul", side_effect=jev):
   294              return hg6.visual_parts(self.ctx, self.root / "frames")
   295  
   296      def test_generated_face_in_product_film_is_rejected(self):
   297          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".mp4") if "shipped" in name))
   298  
   299      def test_generated_face_in_still_is_rejected(self):
   300          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".png") if "shipped" in name))
   301  
   302      def test_day1_generated_screen_without_person_is_rejected(self):
   303          parts = self.visual(b"fake-ui", ".mp4", day=True)
   304          self.assertTrue(any(not ok for name, ok, _ in parts if "Day 1" in name), parts)
   305  
   306      def test_recorded_interface_is_allowed(self):
   307          parts = self.visual(b"real-ui", ".mp4")
   308          self.assertTrue(all(ok for name, ok, _ in parts if "shipped" in name), parts)
   309  
   310      def test_jev_failure_cannot_clear_a_shipped_image(self):
   311          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"real-ui", ".png", unavailable=True) if "shipped" in name))
   312  
   313      def job(self, credits=4.5, prompt="abstract light"):
   314          folder = self.ctx.path("assets/generated/extra")
   315          folder.mkdir(parents=True, exist_ok=True)
   316          (folder / "clip.mp4").write_bytes(b"clip")
   317          self.write(folder / "job.json", {"id": "extra-job", "params": {"prompt": "abstract light"}})
   318          self.write(folder / "intent.json", {"job_id": "extra-job", "credits": 4.5,
   319                     "clip_sha256": self.ctx.sha(folder / "clip.mp4"),
   320                     "prompt_sha256": hashlib.sha256(b"abstract light").hexdigest()})
   321          self.write(self.ctx.path(f"{hg6.O}/product/manifest.json"), {
   322              "higgsfield": [{"job_id": "extra-job", "credits": credits, "prompt": prompt}]})
   323          return hg6.job_part(self.ctx, [folder])[1]
   324  
   325      def test_extra_job_rejects_unknown_boolean_negative_and_nonfinite_costs(self):
   326          for value in ("unknown", True, -1, 6.0, float("nan"), float("inf")):
   327              with self.subTest(value=value):
   328                  self.assertFalse(self.job(credits=value))
   329  
   330      def test_extra_job_prompt_must_match_job_record(self):
   331          self.assertFalse(self.job(prompt="unrelated prompt"))
   332  
   333      def test_extra_job_accepts_consistent_numeric_cost_and_prompt(self):
   334          self.assertTrue(self.job())
   335  
   336      def test_local_job_manifest_cannot_replace_shipped_job_references(self):
   337          self.assertTrue(self.job())
   338          folder = self.ctx.path("assets/generated/extra")
   339          output = self.ctx.path(f"{hg6.O}/product/manifest.json")
   340          output.rename(folder / "manifest.json")
   341          self.assertFalse(hg6.job_part(self.ctx, [folder])[1])
   342  
   343      def test_unreferenced_generated_clip_needs_prompt_cost_and_intent(self):
   344          self.assertTrue(self.job())
   345          folder = self.ctx.path("assets/generated/orphan")
   346          folder.mkdir()
   347          (folder / "clip.mp4").write_bytes(b"orphan")
   348          self.write(folder / "job.json", {"id": "orphan-job"})
   349          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   350  
   351      def test_shipped_generated_input_needs_its_own_job_reference(self):
   352          self.assertTrue(self.job())
   353          original = self.ctx.path("assets/generated/extra")
   354          folder = self.ctx.path("assets/generated/second")
   355          folder.mkdir()
   356          (folder / "clip.mp4").write_bytes(b"second")
   357          self.write(folder / "job.json", {"id": "second-job", "params": {"prompt": "abstract light"}})
   358          intent = self.ctx.json(original / "intent.json")
   359          intent.update(job_id="second-job", clip_sha256=self.ctx.sha(folder / "clip.mp4"))
   360          self.write(folder / "intent.json", intent)
   361          self.write(folder / "manifest.json", {"higgsfield": [{"job_id": "second-job", "credits": 4.5, "prompt": "abstract light"}]})
   362          manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
   363          doc = self.ctx.json(manifest)
   364          doc["inputs"] = [{"path": str(folder / "clip.mp4"), "sha256": self.ctx.sha(folder / "clip.mp4"), "role": "b-roll"}]
   365          self.write(manifest, doc)
   366          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   367  
   368      def test_copied_generated_clip_needs_an_owning_manifest_reference(self):
   369          self.assertTrue(self.job())
   370          clip = self.ctx.path(f"{hg6.O}/unlisted/extra.mp4")
   371          clip.parent.mkdir(parents=True)
   372          shutil.copyfile(self.ctx.path("assets/generated/extra/clip.mp4"), clip)
   373          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   374  
   375      def test_generated_asset_input_hash_must_match_its_job(self):
   376          self.assertTrue(self.job())
   377          folder = self.ctx.path("assets/generated/extra")
   378          self.write(folder / "manifest.json", {"asset_id": "generated-asset", "higgsfield": [
   379              {"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]})
   380          manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
   381          doc = self.ctx.json(manifest)
   382          doc["inputs"] = [{"asset_id": "generated-asset", "sha256": "wrong", "role": "b-roll"}]
   383          self.write(manifest, doc)
   384          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   385  
   386  
   387  if __name__ == "__main__":
   388      unittest.main()

 succeeded in 19ms:
     1  """Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
     2  from __future__ import annotations
     3  
     4  import json
     5  import os
     6  from pathlib import Path
     7  
     8  from . import checklib
     9  
    10  DAY = "07-outputs/acceptance-01/day01"
    11  
    12  
    13  def versions(ctx) -> list[str]:
    14      base = ctx.O / "day01"
    15      return sorted(p.name for p in base.iterdir() if p.is_dir() and p.name.startswith("v")) if base.is_dir() else []
    16  
    17  
    18  def rel(v: str, name: str = "") -> str:
    19      return f"{DAY}/{v}/{name}".rstrip("/")
    20  
    21  
    22  def qc_for(ctx, v: str) -> dict:
    23      return ctx.json(rel(v, "qc.json"), {}) or {}
    24  
    25  
    26  # The qc.json entries each rubric needs (level "required"), pinned here by the verifier: deleting an entry, or flipping it to a
    27  # lower level, does not make a part pass. Each one is also bound to the final's SHA-256 through qc.json's own `sha256`.
    28  REQUIRED_QC = {
    29      "D1": ("container.audio", "container.bitrate", "container.codec", "container.duration", "container.fps", "container.profile",
    30             "container.proxy", "container.size", "container.watermark"),
    31      "D2": ("cuts.black", "cuts.dead_air", "cuts.end_hold", "cuts.freeze", "cuts.repeat", "cuts.silence", "cuts.word", "rhythm.visual"),
    32      "D3": ("captions.contrast", "captions.cues", "captions.font", "captions.last_sentence", "captions.lines", "captions.no_overlap",
    33             "captions.no_overlap_frames", "captions.ocr", "captions.offset", "captions.onset", "captions.safe_zone", "captions.schedule",
    34             "captions.vtt", "captions.wer"),
    35      "D4": ("ending.no_begging", "ending.question", "hook.day_label", "hook.first_frame", "hook.first_frame_content", "hook.first_word",
    36             "hook.visible", "hook.words"),
    37      "D5": ("audio.loudness", "audio.true_peak"),
    38  }
    39  
    40  
    41  # Where each pinned qc.json entry is re-measured by the verifier itself, from the render's bytes (the producer's `pass` bit is never
    42  # the evidence). Every id of REQUIRED_QC is listed; a test keeps the two in step, so a new required entry cannot be added without
    43  # naming the measurement that covers it. D1/D2/D4/D5 measure in their own check bodies; D3 measures in `caption_parts`.
    44  MEASURED = {
    45      "container.audio": "container_parts", "container.bitrate": "container_parts", "container.codec": "container_parts",
    46      "container.duration": "container_parts", "container.fps": "container_parts", "container.profile": "container_parts",
    47      "container.proxy": "container_parts", "container.size": "container_parts", "container.watermark": "D1 corner OCR",
    48      "cuts.black": "D2 blackdetect", "cuts.dead_air": "D2 silencedetect", "cuts.end_hold": "end_hold_part",

 succeeded in 36ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_acceptance.py 275 388' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_video_lineage.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 140 340' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 27ms:
     1  """HG6 replay identity, EOF sampling and additional-video sink regressions."""
     2  import importlib.util
     3  import shutil
     4  import unittest
     5  from pathlib import Path
     6  from unittest.mock import patch
     7  
     8  spec = importlib.util.spec_from_file_location(
     9      "hg6_base_tests", Path(__file__).with_name("test_hg6_acceptance.py"))
    10  base = importlib.util.module_from_spec(spec)
    11  spec.loader.exec_module(base)
    12  hg6 = base.hg6
    13  
    14  
    15  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    16  class ReviewRegressions(base.Fixture):
    17      ff = base.Audio.ff
    18  
    19      def visual(self):
    20          with patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
    21                  key: .01 for key in questions}):
    22              return hg6.visual_parts(self.ctx, self.root / "frames")
    23  
    24      def test_nested_final_basename_cannot_inherit_replayed_audio(self):
    25          base.Audio.fixture(self)
    26          extra = self.pack / "extra/final-9x16.mp4"
    27          extra.parent.mkdir()
    28          self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
    29                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-shortest", extra)
    30          parts = hg6.provenance_parts(self.ctx)
    31          self.assertTrue(any(self.ctx.rel(extra) in name and not ok for name, ok, _ in parts), parts)
    32  
    33      def test_twenty_second_day_clip_decodes_every_sample_before_eof(self):
    34          final = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4"))
    35          final.parent.mkdir(parents=True)
    36          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=20", "-c:v", "libx264", final)
    37          parts = self.visual()
    38          selected = [(name, ok, detail) for name, ok, detail in parts if "Day 1" in name or "shipped" in name]
    39          self.assertEqual(len(selected), 2)
    40          self.assertTrue(all(ok for _, ok, _ in selected), selected)
    41  
    42      def multitrack(self, relative, group):
    43          final = self.ctx.path(relative)
    44          final.parent.mkdir(parents=True)
    45          self.ff("-f", "lavfi", "-i", "color=black:s=64x64:r=30:d=24",
    46                  "-f", "lavfi", "-i", "color=red:s=64x64:r=30:d=24",
    47                  "-map", "0:v:0", "-map", "1:v:0", "-c:v", "libx264",
    48                  "-disposition:v:0", "default", "-disposition:v:1", "0", final)
    49          streams = hg6.checklib.probe(self.ctx, final)["streams"]
    50          self.assertEqual(sum(s["codec_type"] == "video" for s in streams), 2)
    51          parts = self.visual()
    52          selected = [(name, ok, detail) for name, ok, detail in parts
    53                      if name.startswith(f"fresh Jev frames from every {group} file")]
    54          self.assertEqual(len(selected), 1)
    55          self.assertFalse(selected[0][1], selected)
    56  
    57      def test_shipped_extra_video_track_cannot_bypass_scan(self):
    58          self.multitrack(f"{hg6.O}/product/film-16x9.mp4", "shipped")
    59  
    60      def test_day_extra_video_track_cannot_bypass_scan(self):
    61          self.multitrack(hg6.daylib.rel("v1", "final-9x16.mp4"), "Day 1")
    62  
    63      def test_generated_extra_video_track_remains_rejected(self):
    64          self.multitrack("assets/generated/extra/clip.mp4", "generated")
    65  
    66  
    67  if __name__ == "__main__":
    68      unittest.main()

 succeeded in 50ms:
     1  """HG6 shipped-video lineage and authentic Day 1 footage regressions."""
     2  import importlib.util
     3  import shutil
     4  import unittest
     5  from pathlib import Path
     6  from unittest.mock import patch
     7  
     8  spec = importlib.util.spec_from_file_location(
     9      "hg6_lineage_base", Path(__file__).with_name("test_hg6_acceptance.py"))
    10  base = importlib.util.module_from_spec(spec)
    11  spec.loader.exec_module(base)
    12  hg6 = base.hg6
    13  
    14  
    15  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    16  class VideoLineage(base.Fixture):
    17      ff = base.Audio.ff
    18      job = base.VisualAndJobs.job
    19  
    20      def fixture(self):
    21          self.assertTrue(self.job())
    22          self.clip = self.ctx.path("assets/generated/extra/clip.mp4")
    23          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=10:d=1", "-c:v", "libx264", self.clip)
    24          intent = self.ctx.json(self.clip.parent / "intent.json")
    25          intent["clip_sha256"] = self.ctx.sha(self.clip)
    26          self.write(self.clip.parent / "intent.json", intent)
    27          self.output = self.ctx.path(f"{hg6.O}/extra/clip.mp4")
    28          self.output.parent.mkdir(parents=True)
    29          self.ff("-f", "lavfi", "-i", "color=red:s=64x64:r=10:d=1", "-c:v", "libx264", self.output)
    30          self.manifest = self.output.parent / "manifest.json"
    31          self.man = {"outputs": [{"path": self.output.name, "sha256": self.ctx.sha(self.output)}]}
    32          self.record()
    33  
    34      def record(self):
    35          self.write(self.manifest, self.man)
    36  
    37      def part(self):
    38          return hg6.job_part(self.ctx, hg6.generated(self.ctx))
    39  
    40      def generated_input(self):
    41          self.man["inputs"] = [{"path": str(self.clip), "sha256": self.ctx.sha(self.clip), "role": "b-roll"}]
    42          self.man["higgsfield"] = [{"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]
    43          self.record()
    44  
    45      def recorded_input(self):
    46          source = self.root / "assets/raw/day-01/source.mp4"
    47          source.parent.mkdir(parents=True)
    48          self.ff("-f", "lavfi", "-i", "color=blue:s=64x64:r=10:d=1", "-c:v", "libx264", source)
    49          self.write(source.parent / "source.json", {"file": source.name, "sha256": self.ctx.sha(source)})
    50          self.man["inputs"] = [{"path": str(source), "sha256": self.ctx.sha(source), "role": "source-footage"}]
    51          self.record()
    52          return source
    53  
    54      def test_unknown_video_with_only_a_hashed_output_is_rejected(self):
    55          self.fixture()
    56          self.assertFalse(self.part()[1])
    57  
    58      def test_unrelated_own_job_reference_does_not_prove_video_lineage(self):
    59          self.fixture()
    60          self.man["higgsfield"] = [{"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]
    61          self.record()
    62          self.assertFalse(self.part()[1])
    63  
    64      def test_generated_source_with_matching_own_job_reference_is_accepted(self):
    65          self.fixture()
    66          self.generated_input()
    67          self.assertTrue(self.part()[1], self.part())
    68  
    69      def test_generated_source_without_own_job_reference_is_rejected(self):
    70          self.fixture()
    71          self.generated_input()
    72          self.man.pop("higgsfield")
    73          self.record()
    74          self.assertFalse(self.part()[1])
    75  
    76      def test_generated_source_does_not_cover_an_unlisted_nested_video(self):
    77          self.fixture()
    78          self.generated_input()
    79          extra = self.output.parent / "nested/extra.mp4"
    80          extra.parent.mkdir()
    81          extra.write_bytes(b"unlisted-video")
    82          self.assertFalse(self.part()[1])
    83  
    84      def test_generated_source_does_not_cover_a_changed_output(self):
    85          self.fixture()
    86          self.generated_input()
    87          self.output.write_bytes(b"changed-video")
    88          self.assertFalse(self.part()[1])
    89  
    90      def test_nonmedia_hash_cannot_substitute_for_a_video_source(self):
    91          self.fixture()
    92          source = self.root / "script.json"
    93          source.write_text("{}")
    94          self.man["inputs"] = [{"path": str(source), "sha256": self.ctx.sha(source)}]
    95          self.record()
    96          self.assertFalse(self.part()[1])
    97  
    98      def test_verified_recorded_source_needs_no_generated_job_reference(self):
    99          self.fixture()
   100          source = self.recorded_input()
   101          self.assertTrue(self.part()[1], self.part())
   102          source.write_bytes(b"changed-source")
   103          self.assertFalse(self.part()[1])
   104  
   105      def test_remuxed_generated_output_cannot_claim_an_unrelated_recorded_source(self):
   106          self.fixture()
   107          self.recorded_input()
   108          self.ff("-i", self.clip, "-c", "copy", "-metadata", "comment=remuxed", self.output)
   109          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   110          self.record()
   111          self.assertFalse(self.part()[1])
   112  
   113      @unittest.skipUnless(shutil.which("ffmpeg"), "local ffmpeg required")
   114      def test_remuxed_generated_video_still_requires_source_and_own_job(self):
   115          self.fixture()
   116          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=10:d=1", "-c:v", "libx264", self.clip)
   117          self.ff("-i", self.clip, "-c", "copy", "-metadata", "comment=remuxed", self.output)
   118          self.assertNotEqual(self.ctx.sha(self.clip), self.ctx.sha(self.output))
   119          decoded = [hg6._ff(self.ctx, ["-v", "error", "-i", path, "-map", "0:v:0",
   120                                      "-f", "hash", "-hash", "sha256", "-"])
   121                     for path in (self.clip, self.output)]
   122          self.assertEqual(decoded[0], decoded[1])
   123          intent_path = self.clip.parent / "intent.json"
   124          intent = self.ctx.json(intent_path)
   125          intent["clip_sha256"] = self.ctx.sha(self.clip)
   126          self.write(intent_path, intent)
   127          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   128          self.record()
   129          self.assertFalse(self.part()[1])
   130          self.generated_input()
   131          self.assertTrue(self.part()[1], self.part())
   132  
   133  
   134  class DayFootage(base.Fixture):
   135      def test_day1_asks_about_generated_people_regardless_of_rights_wording(self):
   136          final = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4"))
   137          final.parent.mkdir(parents=True)
   138          final.write_bytes(b"camera-footage")
   139          for rights in ({}, {"source": "camera recording of Alex speaking"},
   140                         {"source": "founder filmed on camera"}):
   141              with self.subTest(rights=rights):
   142                  self.write(final.parent / "rights.json", rights)
   143                  for generated_person in (False, True):
   144                      with self.subTest(generated_person=generated_person), \
   145                           patch.object(hg6.checklib, "probe", return_value={"format": {"duration": "24"},
   146                               "streams": [{"codec_type": "video"}]}), \
   147                           patch.object(hg6, "_grab", return_value=True), \
   148                           patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
   149                               k: .99 if k == "person" or (k == "genperson" and generated_person) else .01
   150                               for k in questions}):
   151                          part = next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "Day 1" in p[0])
   152                          self.assertEqual(part[1], not generated_person, part)
   153  
   154  
   155  if __name__ == "__main__":
   156      unittest.main()

 succeeded in 51ms:
   275  class VisualAndJobs(Fixture):
   276      def fake_grab(self, ctx, src, t, png):
   277          png.write_bytes(Path(src).read_bytes())
   278          return True
   279  
   280      def visual(self, marker, suffix, day=False, unavailable=False):
   281          path = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4") if day else f"{hg6.O}/product/asset{suffix}")
   282          path.parent.mkdir(parents=True, exist_ok=True)
   283          path.write_bytes(marker)
   284          def jev(images, questions):
   285              if unavailable:
   286                  return None
   287              data = next(iter(images.values())).read_bytes()
   288              return {q: (.95 if (q == "genperson" and data == b"face") or (q == "genui" and data == b"fake-ui") else .01)
   289                      for q in questions}
   290          def probe(ctx, src):
   291              return {"format": {"duration": "24"} if Path(src).suffix == ".mp4" else {}, "streams": [{"codec_type": "video"}]}
   292          with patch.object(hg6, "_grab", self.fake_grab), patch.object(hg6.checklib, "probe", side_effect=probe), \
   293               patch.object(hg6.checklib, "jev_noul", side_effect=jev):
   294              return hg6.visual_parts(self.ctx, self.root / "frames")
   295  
   296      def test_generated_face_in_product_film_is_rejected(self):
   297          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".mp4") if "shipped" in name))
   298  
   299      def test_generated_face_in_still_is_rejected(self):
   300          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".png") if "shipped" in name))
   301  
   302      def test_day1_generated_screen_without_person_is_rejected(self):
   303          parts = self.visual(b"fake-ui", ".mp4", day=True)
   304          self.assertTrue(any(not ok for name, ok, _ in parts if "Day 1" in name), parts)
   305  
   306      def test_recorded_interface_is_allowed(self):
   307          parts = self.visual(b"real-ui", ".mp4")
   308          self.assertTrue(all(ok for name, ok, _ in parts if "shipped" in name), parts)
   309  
   310      def test_jev_failure_cannot_clear_a_shipped_image(self):
   311          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"real-ui", ".png", unavailable=True) if "shipped" in name))
   312  
   313      def job(self, credits=4.5, prompt="abstract light"):
   314          folder = self.ctx.path("assets/generated/extra")
   315          folder.mkdir(parents=True, exist_ok=True)
   316          (folder / "clip.mp4").write_bytes(b"clip")
   317          self.write(folder / "job.json", {"id": "extra-job", "params": {"prompt": "abstract light"}})
   318          self.write(folder / "intent.json", {"job_id": "extra-job", "credits": 4.5,
   319                     "clip_sha256": self.ctx.sha(folder / "clip.mp4"),
   320                     "prompt_sha256": hashlib.sha256(b"abstract light").hexdigest()})
   321          self.write(self.ctx.path(f"{hg6.O}/product/manifest.json"), {
   322              "higgsfield": [{"job_id": "extra-job", "credits": credits, "prompt": prompt}]})
   323          return hg6.job_part(self.ctx, [folder])[1]
   324  
   325      def test_extra_job_rejects_unknown_boolean_negative_and_nonfinite_costs(self):
   326          for value in ("unknown", True, -1, 6.0, float("nan"), float("inf")):
   327              with self.subTest(value=value):
   328                  self.assertFalse(self.job(credits=value))
   329  
   330      def test_extra_job_prompt_must_match_job_record(self):
   331          self.assertFalse(self.job(prompt="unrelated prompt"))
   332  
   333      def test_extra_job_accepts_consistent_numeric_cost_and_prompt(self):
   334          self.assertTrue(self.job())
   335  
   336      def test_local_job_manifest_cannot_replace_shipped_job_references(self):
   337          self.assertTrue(self.job())
   338          folder = self.ctx.path("assets/generated/extra")
   339          output = self.ctx.path(f"{hg6.O}/product/manifest.json")
   340          output.rename(folder / "manifest.json")
   341          self.assertFalse(hg6.job_part(self.ctx, [folder])[1])
   342  
   343      def test_unreferenced_generated_clip_needs_prompt_cost_and_intent(self):
   344          self.assertTrue(self.job())
   345          folder = self.ctx.path("assets/generated/orphan")
   346          folder.mkdir()
   347          (folder / "clip.mp4").write_bytes(b"orphan")
   348          self.write(folder / "job.json", {"id": "orphan-job"})
   349          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   350  
   351      def test_shipped_generated_input_needs_its_own_job_reference(self):
   352          self.assertTrue(self.job())
   353          original = self.ctx.path("assets/generated/extra")
   354          folder = self.ctx.path("assets/generated/second")
   355          folder.mkdir()
   356          (folder / "clip.mp4").write_bytes(b"second")
   357          self.write(folder / "job.json", {"id": "second-job", "params": {"prompt": "abstract light"}})
   358          intent = self.ctx.json(original / "intent.json")
   359          intent.update(job_id="second-job", clip_sha256=self.ctx.sha(folder / "clip.mp4"))
   360          self.write(folder / "intent.json", intent)
   361          self.write(folder / "manifest.json", {"higgsfield": [{"job_id": "second-job", "credits": 4.5, "prompt": "abstract light"}]})
   362          manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
   363          doc = self.ctx.json(manifest)
   364          doc["inputs"] = [{"path": str(folder / "clip.mp4"), "sha256": self.ctx.sha(folder / "clip.mp4"), "role": "b-roll"}]
   365          self.write(manifest, doc)
   366          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   367  
   368      def test_copied_generated_clip_needs_an_owning_manifest_reference(self):
   369          self.assertTrue(self.job())
   370          clip = self.ctx.path(f"{hg6.O}/unlisted/extra.mp4")
   371          clip.parent.mkdir(parents=True)
   372          shutil.copyfile(self.ctx.path("assets/generated/extra/clip.mp4"), clip)
   373          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   374  
   375      def test_generated_asset_input_hash_must_match_its_job(self):
   376          self.assertTrue(self.job())
   377          folder = self.ctx.path("assets/generated/extra")
   378          self.write(folder / "manifest.json", {"asset_id": "generated-asset", "higgsfield": [
   379              {"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]})
   380          manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
   381          doc = self.ctx.json(manifest)
   382          doc["inputs"] = [{"asset_id": "generated-asset", "sha256": "wrong", "role": "b-roll"}]
   383          self.write(manifest, doc)
   384          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   385  
   386  
   387  if __name__ == "__main__":
   388      unittest.main()

 succeeded in 46ms:
   140          self._cmds: dict[tuple, Future] = {}
   141          self._lock = threading.Lock()
   142          self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
   143          self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
   144  
   145      def close(self) -> None:
   146          self.pool.shutdown(wait=False, cancel_futures=True)
   147  
   148  
   149  class Ctx:
   150      def __init__(self, shared: Shared, rid: str):
   151          self.shared = shared
   152          self.rid = rid
   153          self.root = shared.root
   154          self.O = self.root / "07-outputs" / shared.acceptance
   155          self.A = self.root / "08-audit" / shared.acceptance
   156          self.commands: list[dict] = []
   157          self.inputs: dict[str, str] = {}
   158          self.artefacts: list[str] = []
   159          self.notes: list[str] = []
   160          self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
   161          self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
   162          self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
   163  
   164      # ---- files -------------------------------------------------------------------------------------------
   165      def path(self, rel: str | Path) -> Path:
   166          p = Path(rel)
   167          # Existing Day 1 checks call daylib.rel(v, name) without a context. Resolve that legacy prefix
   168          # against this context's output folder, so a selected run never borrows acceptance-01 evidence.
   169          legacy_day = Path("07-outputs/acceptance-01/day01")
   170          if not p.is_absolute() and p.is_relative_to(legacy_day):
   171              return self.O / "day01" / p.relative_to(legacy_day)
   172          return p if p.is_absolute() else self.root / p
   173  
   174      def rel(self, p: str | Path) -> str:
   175          try:
   176              return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   177          except ValueError:
   178              return str(p)
   179  
   180      def exists(self, rel: str | Path) -> bool:
   181          return self.path(rel).exists()
   182  
   183      def sha(self, rel: str | Path) -> str | None:
   184          p = self.path(rel)
   185          if not p.is_file():
   186              return None
   187          # Metadata can be restored after a same-size edit. Only the current bytes prove a manifest.
   188          h = sha256_file(p)
   189          self.inputs[self.rel(p)] = h
   190          return h
   191  
   192      def json(self, rel: str | Path, default: Any = None) -> Any:
   193          p = self.path(rel)
   194          if not p.is_file():
   195              return default
   196          self.sha(p)
   197          try:
   198              return json.loads(p.read_text(encoding="utf-8"))
   199          except (OSError, ValueError):
   200              return default
   201  
   202      def text(self, rel: str | Path, default: str = "") -> str:
   203          p = self.path(rel)
   204          if not p.is_file():
   205              return default
   206          self.sha(p)
   207          return p.read_text(encoding="utf-8", errors="replace")
   208  
   209      def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
   210          """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
   211          `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
   212          out = []
   213          for n, ln in enumerate(self.text(rel).splitlines(), 1):
   214              ln = ln.strip()
   215              if not ln:
   216                  continue
   217              try:
   218                  row = json.loads(ln)
   219              except ValueError:
   220                  row = None
   221              if isinstance(row, dict):
   222                  out.append(row)
   223              elif strict:
   224                  self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
   225          return out
   226  
   227      def files(self, rel: str, pattern: str = "*") -> list[Path]:
   228          base = self.path(rel)
   229          return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   230  
   231      def art(self, *rels: str | Path) -> None:
   232          for r in rels:
   233              s = self.rel(r)
   234              if s not in self.artefacts:
   235                  self.artefacts.append(s)
   236  
   237      # ---- commands ----------------------------------------------------------------------------------------
   238      def _env(self, extra: dict | None = None) -> dict:
   239          env = envsafe.tool_env()
   240          env["ZS_ENGINE_ROOT"] = str(self.root)
   241          env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   242          env.update(extra or {})
   243          if extra:                                  # sanitise again: an override cannot bring back a billed key or token
   244              env = envsafe.tool_env(env)
   245          return env
   246  
   247      def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   248          t0 = time.time()
   249          hit = next((h for h in _BILLED_HOSTS for a in argv if h in str(a)), None)
   250          if hit:
   251              return Cmd(list(argv), 126, f"refused: the verifier does not call the billed host {hit}", 0.0)
   252          try:
   253              p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   254                                 env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   255              out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   256              big = len(out) > MAX_KEEP                # fail closed: a check must not scan only part of the output
   257              return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0, stdout=(p.stdout or "")[-MAX_KEEP:],
   258                         truncated=big)
   259          except subprocess.TimeoutExpired as exc:
   260              out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   261              return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   262          except OSError as exc:
   263              return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   264  
   265      def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   266             cache: bool = True, async_: bool = False) -> Cmd:
   267          """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
   268          check's first call only: when the same check runs the same command again (after a planted change), it runs again."""
   269          key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   270          if cache and (key in self._ran or self.nocache):
   271              cache = False
   272          self._ran.add(key)
   273          if not cache:
   274              cmd = self._run(argv, timeout, cwd, env)
   275          else:
   276              with self.shared._lock:
   277                  fut = self.shared._cmds.get(key)
   278                  mine = fut is None
   279                  if mine:
   280                      fut = Future()
   281                      self.shared._cmds[key] = fut
   282              if mine:
   283                  try:
   284                      fut.set_result(self._run(argv, timeout, cwd, env))
   285                  except BaseException as exc:         # pragma: no cover - _run does not raise
   286                      fut.set_exception(exc)
   287              cmd = fut.result()
   288          self.commands.append(cmd.record())
   289          return cmd
   290  
   291      def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   292          """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   293          key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   294          with self.shared._lock:
   295              if key in self.shared._cmds:
   296                  return
   297              self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   298  
   299      def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   300          return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   301                         env=env, cache=cache)
   302  
   303      def tool(self, name: str) -> str | None:
   304          from shutil import which
   305          return which(name, path=self._env().get("PATH"))
   306  
   307      # ---- results -----------------------------------------------------------------------------------------
   308      def _result(self, passed: bool, observed: str, **kw) -> dict:
   309          r = {"passed": bool(passed), "observed": observed}
   310          r.update({k: v for k, v in kw.items() if v is not None})
   311          return r
   312  
   313      def passed(self, observed: str, **kw) -> dict:
   314          return self._result(True, observed, **kw)
   315  
   316      def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   317          return self._result(False, observed, blocker=blocker or observed, **kw)
   318  
   319      def waiting(self, observed: str, who: str, **kw) -> dict:
   320          """Everything the machine can check holds, and the rest needs a named person's signed record."""
   321          return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   322                              waiting_for=who, **kw)
   323  
   324      def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   325          """Combine named sub-checks (name, ok, detail). Passes only when every part passes; no part at all fails, and a
   326          malformed evidence line met by `jsonl` adds a failing part."""
   327          parts = list(parts)
   328          if self.parse_errors:
   329              parts.append(("every evidence JSONL line parses as a JSON object", False,
   330                            f"{len(self.parse_errors)} malformed: " + "; ".join(self.parse_errors[:3])))
   331          if not parts:
   332              return self.failed("no check part ran", blocker="no check part ran: nothing was tested", parts=[], **kw)
   333          bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   334          obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   335          parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   336          if bad:
   337              return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   338          return self.passed(obs[:3000], parts=parts_doc, **kw)
   339  
   340  

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 54 98' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 44ms:
    54  def assemble_audio(edl: dict, src: Path, dst: Path) -> Path:
    55      fade = 0.008
    56      parts, labels = [], []
    57      for i, sg in enumerate(edl["segments"]):
    58          d = round(sg["out_out"] - sg["out_in"], 6)
    59          end = sg.get("audio_until", sg["src_out"])
    60          keep = round(end - sg["src_in"], 6)
    61          chain = (f"[0:a]atrim=start={sg['src_in']:.6f}:end={end:.6f},asetpts=PTS-STARTPTS,"
    62                   f"afade=t=in:st=0:d={fade},afade=t=out:st={max(0, keep - fade):.6f}:d={fade}")
    63          if keep < d - 1e-6:
    64              chain += f",apad=whole_dur={d:.6f}"
    65          parts.append(chain + f"[a{i}]")
    66          labels.append(f"[a{i}]")
    67      parts.append("".join(labels) + f"concat=n={len(labels)}:v=0:a=1,aresample={cm.SR}[a]")
    68      script = dst.with_suffix(".filter.txt")
    69      script.write_text(";\n".join(parts), encoding="utf-8")
    70      cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[a]", "-ac", "1", "-c:a", "pcm_s16le",
    71                 str(dst)], timeout=600)
    72      script.unlink(missing_ok=True)
    73      return dst
    74  
    75  
    76  def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
    77      """Two-pass linear loudnorm to `i` LUFS with a true-peak ceiling of `tp`. Returns the measurements."""
    78      pass1 = f"loudnorm=I={i}:TP={tp}:LRA=11:print_format=json"
    79      r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(src), "-af", pass1, "-f", "null", "-"], timeout=600)
    80      m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr or "", re.S)
    81      if not m:
    82          raise cm.CutError("loudnorm pass 1 gave no measurement")
    83      meas = json.loads(m.group(0))
    84      filt = (f"loudnorm=I={i}:TP={tp}:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
    85              f"measured_LRA={meas['input_lra']}:measured_thresh={meas['input_thresh']}:offset={meas['target_offset']}:"
    86              f"linear=true,aresample={cm.SR}")
    87      cm.ffmpeg(["-i", str(src), "-af", filt, "-ac", "1", "-c:a", "pcm_s16le", str(dst)], timeout=600)
    88      # pass 1 is what ffmpeg measured on the cut audio (input_i, input_tp, input_lra, input_thresh, target_offset); pass 2 is the filter
    89      # string that was applied with those numbers. Both go to the pack (render.json) so a check can recompute them.
    90      return {"pass1": meas, "pass1_filter": pass1, "pass2_filter": filt, "target_i": i, "target_tp": tp, "target_lra": 11.0}
    91  
    92  
    93  def measure_loudness(path: Path) -> dict:
    94      """Integrated loudness and true peak of any media file (ebur128 with true-peak, the file as shipped)."""
    95      r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
    96                timeout=600)
    97      err = r.stderr or ""
    98      tail = err[err.rfind("Summary:"):] if "Summary:" in err else err

codex
The existing regressions cover replaced audio, extra streams, and remuxed clips. I’m checking two remaining cases: re-encoded generated footage and prohibited content between the fixed frame samples.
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
/bin/zsh -lc 'ls -R 07-outputs/acceptance-01 assets/generated' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01:
aeo
calendar.html
calendar.json
day01
email
intel
learning
manifest.json
product
review.html
stills
week

07-outputs/acceptance-01/aeo:
HUMAN-needed.json
aeojs-check.json
claim-check-jev-requests.json
claim-check-sol-round1.json
claim-check-sol.json
claim-check.json
evidence
gaps.json
jev-answers-round1.json
jev-answers.json
lint.json
manifest.json
observations-baseline.jsonl
observations.jsonl
pages
preview
replay-baseline-drop-perplexity.json
replay-baseline.json
review.json
rights.json
site-fixes
track-summary.json

07-outputs/acceptance-01/aeo/evidence:
snapshots

07-outputs/acceptance-01/aeo/evidence/snapshots:
about.txt
agencies.txt
github.txt
home.txt
icon.txt
jewelers.txt
process.txt

07-outputs/acceptance-01/aeo/pages:
crm-booking-inside-tools-you-already-use
fix-costliest-workflow-with-software-you-pay-for
jeweler-bridal-custom-enquiry-follow-up

07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use:
claims.md
evidence.md
index.html
page.md
schema.jsonld

07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for:
claims.md
evidence.md
index.html
page.md
schema.jsonld

07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up:
claims.md
evidence.md
index.html
page.md
schema.jsonld

07-outputs/acceptance-01/aeo/preview:
answers
index.html
llms.txt
robots.txt
rss.xml
sitemap.xml

07-outputs/acceptance-01/aeo/preview/answers:
crm-booking-inside-tools-you-already-use
fix-costliest-workflow-with-software-you-pay-for
jeweler-bridal-custom-enquiry-follow-up

07-outputs/acceptance-01/aeo/preview/answers/crm-booking-inside-tools-you-already-use:
index.html

07-outputs/acceptance-01/aeo/preview/answers/fix-costliest-workflow-with-software-you-pay-for:
index.html

07-outputs/acceptance-01/aeo/preview/answers/jeweler-bridal-custom-enquiry-follow-up:
index.html

07-outputs/acceptance-01/aeo/site-fixes:
APPLY.txt
llms.txt
organization.jsonld
robots.txt
rss.xml
sitemap.xml

07-outputs/acceptance-01/day01:
approval-demo.json
change-request-v2.json
change-request-v3.json
human-open.json
recovery-test.json
seeded
seeded-tests.json
v1
v2
v3

07-outputs/acceptance-01/day01/seeded:
planted-secret-frame.png
planted-secret-masked.png

07-outputs/acceptance-01/day01/v1:
blocks.json
caption-ig.txt
caption-schedule.json
caption-tiktok.txt
captions.vtt
cover.png
cut-sheet.md
edl.json
excerpts.json
final-9x16.mp4
inputs.json
judge.json
manifest.json
original-excerpts-360.mp4
post-checklist.md
proof-shot.png
proxy-480.mp4
qc.json
redactions.json
render.json
review.html
rights.json

07-outputs/acceptance-01/day01/v2:
blocks.json
caption-ig.txt
caption-schedule.json
caption-tiktok.txt
captions.vtt
cover.png
cut-sheet.md
edl.json
excerpts.json
final-9x16.mp4
inputs.json
judge.json
manifest.json
original-excerpts-360.mp4
post-checklist.md
proof-shot.png
proxy-480.mp4
qc.json
redactions.json
render.json
review.html
rights.json

07-outputs/acceptance-01/day01/v3:
blocks.json
caption-ig.txt
caption-schedule.json
caption-tiktok.txt
captions.vtt
cover.png
cut-sheet.md
edl.json
excerpts.json
final-9x16.mp4
inputs.json
judge.json
manifest.json
original-excerpts-360.mp4
post-checklist.md
proof-shot.png
proxy-480.mp4
qc.json
redactions.json
render.json
review.html
rights.json

07-outputs/acceptance-01/email:
HUMAN-needed.json
bad
claim-check-jev-requests.json
claim-check-sol.json
claim-check.json
claims.json
cold-a-2.eml
cold-a-3.eml
cold-b-1.eml
cold-b-2.eml
cold-b-3.eml
cold.eml
evidence
evidence-check.json
jev-answers-round1.json
jev-answers.json
lint-bad.json
lint-good.json
manifest.json
preflight-cold-sender.invalid.json
preflight-zerosumsolutions.com.json
review.json
rights.json
send-proof.json
src
warm-founding.eml
warm-tester.eml
warm.eml

07-outputs/acceptance-01/email/bad:
bad-brand-voice.eml
bad-cold-first-line-no-url.eml
bad-cold-no-address.eml
bad-cold-no-source.eml
bad-cold-not-blocked.eml
bad-cold-too-long.eml
bad-fake-familiarity.eml
bad-html-pixel.eml
bad-no-ask.eml
bad-no-optout.eml
bad-price.eml
bad-promise.eml
bad-real-address.eml
bad-subject.eml
bad-two-asks.eml
bad-two-links.eml
bad-unnamed-sender.eml
bad-warm-relationship-not-stated.eml
bad-warm-too-long.eml

07-outputs/acceptance-01/email/evidence:
evidence-index.json
pages.json
snapshots

07-outputs/acceptance-01/email/evidence/snapshots:
evensen-about.txt
evensen-home.txt
whiskeycrumbs-home.txt
whiskeycrumbs-in-person-classes.txt
whiskeycrumbs-ordering.txt

07-outputs/acceptance-01/email/src:
cold-a-2.json
cold-a-3.json
cold-b-1.json
cold-b-2.json
cold-b-3.json
cold.json
warm-founding.json
warm-tester.json
warm.json

07-outputs/acceptance-01/intel:
c1-waiting.json
digest-brief.md
digest-manifest.json
digest-rights.json
digest.html
digest.json
digest.md
ideas.json
inputs
link-check.json
manifest.json
notebooklm-handoff.json
observations.jsonl
planted-test.json
rights.json
scan.jsonl
slack-receipt.json
transcripts.json
watchlist-proposal.md

07-outputs/acceptance-01/intel/inputs:
creators-scanned.json
seeds.json
selection.json
source-captures.json
watchlist.json

07-outputs/acceptance-01/learning:
checks
dashboard.html
dashboard.json
human-H2.md
input-snapshot
input-snapshot.json
manifest.json
monday.md
replay-report.txt
review.facts.json
rights.json
spotcheck.json

07-outputs/acceptance-01/learning/checks:
H1.json
H2.json
orphan-demo.txt

07-outputs/acceptance-01/learning/input-snapshot:
data

07-outputs/acceptance-01/learning/input-snapshot/data:
_rehearsal
aeo_checks.jsonl
approvals.jsonl
assets.jsonl
judgements.jsonl
metrics.jsonl
posts.jsonl
renders.jsonl
scripts.jsonl

07-outputs/acceptance-01/learning/input-snapshot/data/_rehearsal:
experiments.jsonl
metrics.jsonl
posts.jsonl
reviews.jsonl
scripts.jsonl
specs.jsonl

07-outputs/acceptance-01/product:
HUMAN-needed.json
capture
claimcheck.json
claims.md
fidelity.md
film-16x9.mp4
film-16x9.vtt
film-1x1.mp4
jev-frames
jev.json
manifest.json
proxy-16x9.mp4
proxy-1x1.mp4
proxy-9x16.mp4
rights.json
scenes.json
v2
vertical-9x16.mp4

07-outputs/acceptance-01/product/capture:
dom
hyperframes-capture.json
receipts.json
shots

07-outputs/acceptance-01/product/capture/dom:
agents.txt
approved-queued.txt
draft-saved.txt
home.txt
inbox-list.txt
phone-inbox.txt
thread-open.txt

07-outputs/acceptance-01/product/capture/shots:
agents.png
approved-queued.png
draft-saved.png
home.png
inbox-list.png
phone-inbox.png
thread-open.png

07-outputs/acceptance-01/product/jev-frames:
s02-inbox-capture.png
s02-inbox-film.png
s02-inbox-film.raw.png
s03-thread-capture.png
s03-thread-film.png
s03-thread-film.raw.png
s04-draft-capture.png
s04-draft-film.png
s04-draft-film.raw.png
s05-approve-capture.png
s05-approve-film.png
s05-approve-film.raw.png
s06-agents-capture.png
s06-agents-film.png
s06-agents-film.raw.png
s07-phone-capture.png
s07-phone-film.png
s07-phone-film.raw.png
v1-16x9-s02-inbox-capture.png
v1-16x9-s02-inbox-film.png
v1-16x9-s02-inbox-film.raw.png
v1-16x9-s03-thread-capture.png
v1-16x9-s03-thread-film.png
v1-16x9-s03-thread-film.raw.png
v1-16x9-s04-draft-capture.png
v1-16x9-s04-draft-film.png
v1-16x9-s04-draft-film.raw.png
v1-16x9-s05-approve-capture.png
v1-16x9-s05-approve-film.png
v1-16x9-s05-approve-film.raw.png
v1-16x9-s06-agents-capture.png
v1-16x9-s06-agents-film.png
v1-16x9-s06-agents-film.raw.png
v1-16x9-s07-phone-capture.png
v1-16x9-s07-phone-film.png
v1-16x9-s07-phone-film.raw.png
v1-1x1-c02-draft-capture.png
v1-1x1-c02-draft-film.png
v1-1x1-c02-draft-film.raw.png
v1-1x1-c03-approve-capture.png
v1-1x1-c03-approve-film.png
v1-1x1-c03-approve-film.raw.png
v1-1x1-c04-agents-capture.png
v1-1x1-c04-agents-film.png
v1-1x1-c04-agents-film.raw.png
v1-9x16-c02-draft-capture.png
v1-9x16-c02-draft-film.png
v1-9x16-c02-draft-film.raw.png
v1-9x16-c03-approve-capture.png
v1-9x16-c03-approve-film.png
v1-9x16-c03-approve-film.raw.png
v1-9x16-c04-agents-capture.png
v1-9x16-c04-agents-film.png
v1-9x16-c04-agents-film.raw.png
v2-16x9-s02-inbox-capture.png
v2-16x9-s02-inbox-film.png
v2-16x9-s02-inbox-film.raw.png
v2-16x9-s03-thread-capture.png
v2-16x9-s03-thread-film.png
v2-16x9-s03-thread-film.raw.png
v2-16x9-s04-draft-capture.png
v2-16x9-s04-draft-film.png
v2-16x9-s04-draft-film.raw.png
v2-16x9-s05-approve-capture.png
v2-16x9-s05-approve-film.png
v2-16x9-s05-approve-film.raw.png
v2-16x9-s06-agents-capture.png
v2-16x9-s06-agents-film.png
v2-16x9-s06-agents-film.raw.png
v2-16x9-s07-phone-capture.png
v2-16x9-s07-phone-film.png
v2-16x9-s07-phone-film.raw.png
v2-1x1-c02-draft-capture.png
v2-1x1-c02-draft-film.png
v2-1x1-c02-draft-film.raw.png
v2-1x1-c03-approve-capture.png
v2-1x1-c03-approve-film.png
v2-1x1-c03-approve-film.raw.png
v2-1x1-c04-agents-capture.png
v2-1x1-c04-agents-film.png
v2-1x1-c04-agents-film.raw.png
v2-9x16-c02-draft-capture.png
v2-9x16-c02-draft-film.png
v2-9x16-c02-draft-film.raw.png
v2-9x16-c03-approve-capture.png
v2-9x16-c03-approve-film.png
v2-9x16-c03-approve-film.raw.png
v2-9x16-c04-agents-capture.png
v2-9x16-c04-agents-film.png
v2-9x16-c04-agents-film.raw.png

07-outputs/acceptance-01/product/v2:
HUMAN-needed.json
claimcheck.json
claims.md
diff.md
fidelity.md
film-16x9.mp4
film-1x1.mp4
identity.json
manifest.json
proxy-16x9.mp4
proxy-1x1.mp4
proxy-9x16.mp4
reviewer-note.md
rights.json
scenes.json
vertical-9x16.mp4

07-outputs/acceptance-01/stills:
alt.json
audit.json
build-qc.json
cover-01.png
cover-02.png
cover-03.png
jev.json
manifest.json
readback
rights.json
slide-01.png
slide-02.png
slide-03.png
slide-04.png
slide-05.png
slide-06.png
source

07-outputs/acceptance-01/stills/readback:
cover-01-180x320-x2.png
cover-01-180x320.png
cover-01-alt.png
cover-01-thumb160-x2.png
cover-01-thumb160.png
cover-02-180x320-x2.png
cover-02-180x320.png
cover-02-alt.png
cover-02-thumb160-x2.png
cover-02-thumb160.png
cover-03-180x320-x2.png
cover-03-180x320.png
cover-03-alt.png
cover-03-thumb160-x2.png
cover-03-thumb160.png

07-outputs/acceptance-01/stills/source:
beat.json
cover-01.html
cover-02.html
cover-03.html
slide-01.html
slide-02.html
slide-03.html
slide-04.html
slide-05.html
slide-06.html

07-outputs/acceptance-01/week:
_work
batch.md
brief-2026-11-23.md
day-01
day-01.md
day-02
day-02.md
day-03
day-03.md
day-04
day-04.md
day-05
day-05.md
day-06
day-06.md
day-07
day-07.md
day-08
day-08.md
manifest.json
rights.json
scripts.json

07-outputs/acceptance-01/week/_work:
calendar-themes.json
day-01
day-02
day-03
day-04
day-05
day-06
day-07
day-08
embeddings.json
events.json
events.json.fp
facts.json
plan.json
plan.json.fp

07-outputs/acceptance-01/week/_work/day-01:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-02:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-03:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-04:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-05:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-06:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-07:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-08:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants-r2.json
variants-r2.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/day-01:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-02:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-03:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-04:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-05:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-06:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-07:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-08:
critique.json
hooks.json

assets/generated:
broll-01
motion-stage
p05-daily-v1
p05-motion-stage
p05-safe-zone-proof
p05-safe-zone-proof.mp4
p05-tmp-snap

assets/generated/broll-01:
USE.md
clip.mp4
cost-probe.txt
create.json
create.raw.txt
frames
intent.json
jev-frames.json
job.json
manifest.json
rights.json
ticket-note.md
weekly-cap.json

assets/generated/broll-01/frames:
frame-1.png
frame-2.png
frame-3.png
frame-4.png
frame-5.png

assets/generated/motion-stage:
hook-title

assets/generated/motion-stage/hook-title:
assets
compositions
hyperframes.json
index.html
meta.json

assets/generated/motion-stage/hook-title/assets:
fonts

assets/generated/motion-stage/hook-title/compositions:
block.html

assets/generated/p05-daily-v1:
assets
compositions
footage
hyperframes.json
index.html
manifest.json
meta.json

assets/generated/p05-daily-v1/assets:
fonts
media

assets/generated/p05-daily-v1/compositions:
day-label.html
end-question.html
hook-title.html
lower-third.html
name-reveal.html
word-caption.html

assets/generated/p05-daily-v1/footage:
clip.mp4

assets/generated/p05-motion-stage:
checklist-reveal
counter
day-label
end-question
hook-title
lower-third
name-reveal
quote-card
screen-frame-zoom
split-compare
timeline
word-caption

assets/generated/p05-motion-stage/checklist-reveal:
assets
compositions
hyperframes.json
index.html
meta.json

assets/generated/p05-motion-stage/checklist-reveal/assets:
fonts
media

assets/generated/p05-motion-stage/checklist-reveal/compositions:
block.html

assets/generated/p05-motion-stage/counter:
assets
compositions
hyperframes.json
index.html
meta.json

assets/generated/p05-motion-stage/counter/assets:
fonts
media

assets/generated/p05-motion-stage/counter/compositions:
block.html

assets/generated/p05-motion-stage/day-label:
assets
compositions
hyperframes.json
index.html
meta.json

assets/generated/p05-motion-stage/day-label/assets:
fonts
media

assets/generated/p05-motion-stage/day-label/compositions:
block.html

assets/generated/p05-motion-stage/end-question:
assets
compositions
hyperframes.json
index.html
meta.json

assets/generated/p05-motion-stage/end-question/assets:
fonts
media

assets/generated/p05-motion-stage/end-question/compositions:
block.html

assets/generated/p05-motion-stage/hook-title:
assets
compositions
hyperframes.json
index.html
meta.json

assets/generated/p05-motion-stage/hook-title/assets:
fonts
media

assets/generated/p05-motion-stage/hook-title/compositions:
block.html

assets/generated/p05-motion-stage/lower-third:
assets
compositions
hyperframes.json
index.html
meta.json

assets/generated/p05-motion-stage/lower-third/assets:
fonts
media

assets/generated/p05-motion-stage/lower-third/compositions:
block.html

assets/generated/p05-motion-stage/name-reveal:
assets
compositions
hyperframes.json
index.html
meta.json

assets/generated/p05-motion-stage/name-reveal/assets:
fonts
media

assets/generated/p05-motion-stage/name-reveal/compositions:
block.html

assets/generated/p05-motion-stage/quote-card:
assets
compositions
hyperframes.json
index.html
meta.json

assets/generated/p05-motion-stage/quote-card/assets:
fonts
media

assets/generated/p05-motion-stage/quote-card/compositions:
block.html

assets/generated/p05-motion-stage/screen-frame-zoom:
assets
compositions
hyperframes.json
index.html
meta.json

assets/generated/p05-motion-stage/screen-frame-zoom/assets:
fonts
media

assets/generated/p05-motion-stage/screen-frame-zoom/compositions:
block.html

assets/generated/p05-motion-stage/split-compare:
assets
compositions
hyperframes.json
index.html
meta.json

assets/generated/p05-motion-stage/split-compare/assets:
fonts
media

assets/generated/p05-motion-stage/split-compare/compositions:
block.html

assets/generated/p05-motion-stage/timeline:
assets
compositions
hyperframes.json
index.html
meta.json

assets/generated/p05-motion-stage/timeline/assets:
fonts
media

assets/generated/p05-motion-stage/timeline/compositions:
block.html

assets/generated/p05-motion-stage/word-caption:
assets
compositions
hyperframes.json
index.html
meta.json

assets/generated/p05-motion-stage/word-caption/assets:
fonts
media

assets/generated/p05-motion-stage/word-caption/compositions:
block.html

assets/generated/p05-safe-zone-proof:
assets
compositions
footage
hyperframes.json
index.html
manifest.json
meta.json

assets/generated/p05-safe-zone-proof/assets:
fonts
media

assets/generated/p05-safe-zone-proof/compositions:
day-label.html
hook-title.html
word-caption.html

assets/generated/p05-safe-zone-proof/footage:

assets/generated/p05-tmp-snap:
contact-sheet.jpg
frame-00-at-0.8s.png
frame-01-at-1.1s.png
frame-02-at-1.3s.png
frame-03-at-1.5s.png

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 140' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/procs.py 1 78' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6|No generated|generated clip|genperson' 03-pipelines/verify/runner.py 03-pipelines/verify/codegate.py 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 28ms:
     1  """What a check sees: one context per run, shared by every check.
     2  
     3  A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
     4    - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
     5    - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
     6      token survives `_lib.envsafe.tool_env`), capture its output and record it in the check's proof. Identical argv run
     7      once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
     8    - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
     9    - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.
    10  
    11  Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
    12  """
    13  from __future__ import annotations
    14  
    15  import json
    16  import os
    17  import re
    18  import subprocess
    19  import threading
    20  import time
    21  from concurrent.futures import Future, ThreadPoolExecutor
    22  from dataclasses import dataclass, field
    23  from pathlib import Path
    24  from typing import Any
    25  
    26  from _lib import envsafe
    27  from _lib.hashing import sha256_bytes, sha256_file
    28  
    29  ACCEPT = "acceptance-01"
    30  MAX_KEEP = 64_000_000         # characters of one command's output kept in memory; a longer output fails the command
    31  _BILLED_HOSTS = ("api.anthropic.com", "api.openai.com")
    32  TAIL = 600                    # characters of output stored in the proof record
    33  
    34  _SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    35                       r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    36  
    37  
    38  _SECRET_FLAG = re.compile(r"(?i)^--?(?:[a-z0-9]+[-_])*(?:password|passwd|pwd|pass|token|secret|api[-_]?key|apikey|key|auth|authorization|bearer|credential|credentials)$")
    39  
    40  
    41  def redact(text: str) -> str:
    42      """Remove secret-like text: the shared scanner's redaction (known key shapes, assigned values quoted or not, bearer
    43      tokens), then this module's own patterns."""
    44      try:
    45          from _lib import secrets_scan
    46          text = secrets_scan.redact(text)
    47      except Exception:                  # the shared scanner is a bonus layer; the local patterns below always run
    48          pass
    49      return _SECRET.sub("[redacted]", text)
    50  
    51  
    52  def redact_argv(argv: list[str]) -> list[str]:
    53      """A command line for the record: each argument redacted, and the value that follows a credential flag
    54      (`--password x`; a bare short flag such as `-k` is not treated as a credential) replaced even when it has no secret shape of its own."""
    55      out: list[str] = []
    56      hide = False
    57      for a in argv:
    58          a = str(a)
    59          if hide:
    60              out.append("[redacted]")
    61              hide = False
    62              continue
    63          if _SECRET_FLAG.match(a):
    64              hide = True
    65              out.append(redact(a))
    66              continue
    67          if "=" in a and _SECRET_FLAG.match(a.split("=", 1)[0]):
    68              out.append(a.split("=", 1)[0] + "=[redacted]")
    69              continue
    70          out.append(redact(a))
    71      return out
    72  
    73  
    74  @dataclass
    75  class Cmd:
    76      argv: list[str]
    77      rc: int
    78      out: str
    79      secs: float
    80      timed_out: bool = False
    81      stdout: str | None = None     # stdout alone (`out` is stdout then stderr); None when only the combined text exists
    82      truncated: bool = False
    83  
    84      @property
    85      def ok(self) -> bool:
    86          return self.rc == 0 and not self.timed_out and not self.truncated
    87  
    88      def record(self) -> dict:
    89          out = redact(self.out)
    90          return {"argv": redact_argv(self.argv), "rc": self.rc, "secs": round(self.secs, 1),
    91                  "timed_out": self.timed_out, "truncated": self.truncated, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    92                  "output_tail": out[-TAIL:]}
    93  
    94      def lines(self) -> list[str]:
    95          return self.out.splitlines()
    96  
    97      def json(self) -> Any:
    98          """The last JSON document in the output (a whole-output document first, then the last line that parses).
    99          Stdout is tried on its own first, so a warning on stderr does not hide a multi-line JSON document."""
   100          if self.stdout is not None and self.stdout.strip():
   101              so = self.stdout.strip()
   102              try:
   103                  return json.loads(so)
   104              except ValueError:
   105                  pass
   106              i = so.find("{")
   107              if i >= 0:
   108                  try:
   109                      return json.JSONDecoder().raw_decode(so, i)[0]
   110                  except ValueError:
   111                      pass
   112          text = self.out.strip()
   113          try:
   114              return json.loads(text)
   115          except ValueError:
   116              pass
   117          start = text.find("\n{")
   118          while start != -1:
   119              try:
   120                  return json.loads(text[start + 1:])
   121              except ValueError:
   122                  start = text.find("\n{", start + 1)
   123          for ln in reversed(text.splitlines()):
   124              try:
   125                  return json.loads(ln)
   126              except ValueError:
   127                  continue
   128          raise ValueError("no JSON in the command output")
   129  
   130  
   131  class Shared:
   132      """State shared by every check of one run: the command cache and the prefetch pool."""
   133  
   134      def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
   135          if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", str(acceptance)):
   136              raise ValueError(f"bad run name {acceptance!r}: lower-case letters, digits and dashes only")
   137          self.root = root
   138          self.run_id = run_id
   139          self.acceptance = acceptance              # the --run name: A and O are derived from it, not fixed to acceptance-01
   140          self._cmds: dict[tuple, Future] = {}

 succeeded in 17ms:
01-plan/SPEC.md:36:| 4 | No generated person, face or voice ships (cut rule 7, ZAB-54). |
01-plan/SPEC.md:440:4. No generated product UI.
01-plan/SPEC.md:470:| 14 | Higgsfield audio licence unclear | No generated audio ships until a person reads it. |

 succeeded in 35ms:
     1  """Subprocesses of the product pipeline start here, with the cleaned environment (HG4).
     2  
     3  Every child runs in its own process group. On a timeout the whole group is terminated (SIGTERM, then SIGKILL after a
     4  short grace period) and reaped, so a timed-out `npx` cannot leave renderer or browser processes running.
     5  """
     6  from __future__ import annotations
     7  
     8  import os
     9  import signal
    10  import subprocess
    11  
    12  from _lib import envsafe
    13  
    14  GRACE_S = 3.0
    15  
    16  
    17  def _kill_group(proc: subprocess.Popen) -> None:
    18      for sig in (signal.SIGTERM, signal.SIGKILL):
    19          try:
    20              os.killpg(proc.pid, sig)
    21          except (ProcessLookupError, PermissionError):
    22              break
    23          try:
    24              proc.wait(timeout=GRACE_S)
    25              break
    26          except subprocess.TimeoutExpired:
    27              continue
    28      try:
    29          os.killpg(proc.pid, signal.SIGKILL)      # stragglers that ignored SIGTERM after their leader exited
    30      except (ProcessLookupError, PermissionError):
    31          pass
    32      try:
    33          proc.wait(timeout=GRACE_S)
    34      except subprocess.TimeoutExpired:
    35          pass
    36  
    37  
    38  def _run(argv, env, *, text: bool, input=None, timeout=None, capture_output=True, check=False, cwd=None, stdin=None):
    39      stdout = subprocess.PIPE if capture_output else None
    40      stderr = subprocess.PIPE if capture_output else None
    41      if stdin is None and input is None:
    42          stdin = subprocess.DEVNULL
    43      elif input is not None:
    44          stdin = subprocess.PIPE
    45      proc = subprocess.Popen(argv, env=env, stdout=stdout, stderr=stderr, stdin=stdin, text=text, cwd=cwd, start_new_session=True)
    46      try:
    47          out, err = proc.communicate(input=input, timeout=timeout)
    48      except subprocess.TimeoutExpired as exc:
    49          _kill_group(proc)
    50          try:
    51              proc.communicate(timeout=GRACE_S)
    52          except (subprocess.TimeoutExpired, ValueError, OSError):
    53              pass
    54          raise subprocess.TimeoutExpired(argv, timeout, output=exc.output, stderr=exc.stderr) from None
    55      except BaseException:
    56          _kill_group(proc)
    57          raise
    58      cp = subprocess.CompletedProcess(argv, proc.returncode, out, err)
    59      if check:
    60          cp.check_returncode()
    61      return cp
    62  
    63  
    64  def run(argv: list[str], **kw) -> subprocess.CompletedProcess:
    65      if "env" in kw:
    66          raise TypeError("product.procs.run builds the environment itself")
    67      kw.setdefault("text", True)
    68      return _run(argv, envsafe.tool_env(), **kw)
    69  
    70  
    71  def clean_run(argv: list[str], *, keep: tuple[str, ...] = (), **kw):
    72      if "env" in kw:
    73          raise TypeError("product.procs.clean_run builds the environment itself")
    74      env, report = envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)
    75      kw.setdefault("text", True)
    76      return _run(argv, env, **kw), report
    77  
    78  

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
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -l assets/generated/p05-daily-v1/footage/clip.mp4 assets/raw/day-01' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
-rw-r--r--@ 1 zero-suminc.  staff  3439716 Nov 19 03:27 assets/generated/p05-daily-v1/footage/clip.mp4

assets/raw/day-01:
total 206360
-rw-r--r--@ 1 zero-suminc.  staff      5548 Nov 19 05:05 ground-truth.json
-rw-r--r--@ 1 zero-suminc.  staff  20654470 Nov 19 05:04 rehearsal-audio.wav
-rw-r--r--@ 1 zero-suminc.  staff  84964612 Nov 19 05:05 rehearsal-session.mp4
-rw-r--r--@ 1 zero-suminc.  staff      1654 Nov 19 14:01 script.json
-rw-r--r--@ 1 zero-suminc.  staff      1369 Nov 19 14:03 source.json
-rw-r--r--@ 1 zero-suminc.  staff     14018 Nov 19 05:05 terminal-capture.json

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py assets/raw/day-01/source.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py assets/generated/p05-daily-v1/manifest.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py assets/generated/p05-daily-v1/meta.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  {"id": "daily-v1", "name": "daily-v1 day 1"}

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'acceptance-01|ctx.O|--run|acceptance' 03-pipelines/verify/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 56ms:
03-pipelines/verify/runner.py:35:ACCEPT = "acceptance-01"
03-pipelines/verify/runner.py:94:    P = paths(root, shared.acceptance)
03-pipelines/verify/runner.py:161:# RUBRIC I4: these I4 parts are acceptance conditions of the whole run, not only of row I4's 2 points. Freshness, independence,
03-pipelines/verify/runner.py:164:    "08-audit/acceptance-01/astra-scorecard.md exists",
03-pipelines/verify/runner.py:298:    """`name` is the --run name: the audit folder 08-audit/<name> and the outputs 07-outputs/<name> come from it (ctx.A, ctx.O)."""
03-pipelines/verify/runner.py:343:        doc = {"schema": "score-v1", "run_id": run_id, "acceptance": name, "root": str(root), "started_at": started,

 succeeded in 98ms:
     1  {
     2    "schema": "raw-source-v1",
     3    "day": 1,
     4    "kind": "internal_rehearsal",
     5    "file": "rehearsal-session.mp4",
     6    "sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac",
     7    "duration_s": 215.150271,
     8    "visual": "terminal replay: real output of 8 engine and git commands, captured with real timing, drawn with Pillow and paced to at most 10 lines per second. Not a screen recording of a window. No person on screen.",
     9    "audio": "synthetic voice (macOS say, voices Samantha and Daniel) reading rehearsal_script.py: retakes, fillers, chatter, pauses and one quiet negation. Not a person. Internal only.",
    10    "consent": "none needed: no person is recorded",
    11    "capture_clock": "2026-11-19T13:05:46Z",
    12    "postable": false,
    13    "audio_master": {
    14      "file": "rehearsal-audio.wav",
    15      "sha256": "a0280996f6a46a98832f28179861f2afa0cb93914f08f935bad7a3bd37285f4d",
    16      "generator": "macOS say",
    17      "voices": [
    18        "Daniel",
    19        "Samantha"
    20      ]
    21    },
    22    "needs_a_person": [
    23      "Film 3 minutes or more of a team member on a phone (9:16, 30 fps, retakes included) following the P3 shot list, with their consent written on the ticket.",
    24      "Swap it in with one command: bin/engine cut swap-footage <clip.mp4> --day 01 --script script.json",
    25      "Tick 'I looked for anything private' on the redactions page, and approve with a reply on the Slack card."
    26    ]
    27  }

 succeeded in 93ms:
     1  {
     2    "template": "daily-v1",
     3    "brand_version": "0.1.0-prename",
     4    "brand_sha256_16": "a5ba46e29020aaa1",
     5    "name_approved": false,
     6    "price_approved": false,
     7    "day": 1,
     8    "duration_s": 21.0,
     9    "footage": {
    10      "src": "footage/rehearsal.mp4",
    11      "kind": "internal_rehearsal",
    12      "label": "Real `hyperframes check` output, captured from this build and drawn as a terminal by make-rehearsal.py. Not a screen recording of a window. Not a person. Swap: build.py swap-footage <clip>",
    13      "sha256": "b51e3a6cb33e5953c78ca6e91d9f89b415d05d7e4e643f6e0f70fc461a74dbf5"
    14    },
    15    "blocks": [
    16      {
    17        "block": "hook-title",
    18        "start": 0,
    19        "dur": 3.2
    20      },
    21      {
    22        "block": "day-label",
    23        "start": 0,
    24        "dur": 21
    25      },
    26      {
    27        "block": "word-caption",
    28        "start": 3.4,
    29        "dur": 5.2
    30      },
    31      {
    32        "block": "lower-third",
    33        "start": 8.8,
    34        "dur": 3.5
    35      },
    36      {
    37        "block": "name-reveal",
    38        "start": 12.5,
    39        "dur": 4.5
    40      },
    41      {
    42        "block": "end-question",
    43        "start": 17,
    44        "dur": 4
    45      }
    46    ],
    47    "hg7_text_strings_scanned": 17,
    48    "hg7_text_findings": 0,
    49    "label": "internal_rehearsal"
    50  }

 succeeded in 103ms:
     1  #!/usr/bin/env python3
     2  """Print files or search results with every credential-shaped string masked, so a review transcript never holds one.
     3  usage: safe-read.py FILE [START END]        numbered lines
     4         safe-read.py --grep REGEX FILE...    matching lines with file:line prefix"""
     5  import re, sys, importlib.util
     6  ROOT = "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine"
     7  sys.path.insert(0, ROOT + "/03-pipelines")
     8  spec = importlib.util.spec_from_file_location("hg3", ROOT + "/08-audit/checks/HG3.py")
     9  PATS = []
    10  try:
    11      sys.path.insert(0, ROOT + "/08-audit/checks")
    12      hg3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(hg3)
    13      PATS += list(hg3.PATTERNS.values()) + [hg3.CARD]
    14  except Exception:
    15      pass
    16  from _lib import secrets_scan as ss
    17  PATS += [rx for _, rx in ss.PATTERNS] + [ss._CARD, ss._ASSIGNED, ss._LOOSE, ss._BEARER]
    18  def mask(line):
    19      for rx in PATS:
    20          line = rx.sub(lambda m: "[masked:%d]" % len(m.group(0)), line)
    21      return line
    22  def lines(p):
    23      with open(p, encoding="utf-8", errors="replace") as fh:
    24          for i, ln in enumerate(fh, 1):
    25              yield i, ln.rstrip("\n")
    26  a = sys.argv[1:]
    27  if a and a[0] == "--grep":
    28      rx = re.compile(a[1])
    29      for p in a[2:]:
    30          for i, ln in lines(p):
    31              if rx.search(ln):
    32                  print("%s:%d:%s" % (p, i, mask(ln)[:400]))
    33  else:
    34      s, e = (int(a[1]), int(a[2])) if len(a) >= 3 else (1, 10**9)
    35      for i, ln in lines(a[0]):
    36          if s <= i <= e:
    37              print("%6d  %s" % (i, mask(ln)))

codex
I found that HG6 scans `acceptance-01` for most media even when another run is selected. It also treats staged files named `clip.mp4` as generated jobs. I’m verifying those cases and the lineage fallback with isolated, in-memory inputs.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import subprocess, sys, types, pathlib, hashlib
from unittest.mock import patch
from types import SimpleNamespace
reader='\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
result=subprocess.run(['\\''python3'\\'',reader,'\\''08-audit/checks/HG6.py'\\''],capture_output=True,text=True,check=True)
source='\\''\\n'\\''.join(line[8:] for line in result.stdout.splitlines())
assert '\\''[masked:'\\'' not in source
verify=types.ModuleType('\\''verify'\\''); verify.checklib=SimpleNamespace(); verify.daylib=SimpleNamespace()
sys.modules['\\''verify'\\'']=verify
h=types.ModuleType('\\''reviewed_hg6'\\''); exec(compile(source,'\\''HG6-masked-copy'\\'','\\''exec'\\''),h.__dict__)
root=pathlib.Path('\\''/virtual/engine'\\'')
class Ctx:
    def __init__(self,acceptance='\\''acceptance-01'\\''):
        self.root=root; self.O=root/'\\''07-outputs'\\''/acceptance; self.docs={}; self.hashes={}; self.paths=[]
    def path(self,p):
        p=pathlib.Path(p); p=p if p.is_absolute() else root/p
        self.paths.append(p); return p
    def sha(self,p): return self.hashes.get(self.path(p))
    def json(self,p,default=None): return self.docs.get(self.path(p),default)
    def rel(self,p): return str(pathlib.Path(p).relative_to(root))
ctx=Ctx('\\''alternate'\\''); base=root/h.O
known=root/'\\''assets/generated/abstract'\\''; clip=known/'\\''clip.mp4'\\''
pack=base/'\\''reference'\\''; manpath=pack/'\\''manifest.json'\\''
ctx.docs[known/'\\''job.json'\\'']={'\\''id'\\'':'\\''abstract-job'\\'','\\''params'\\'':{'\\''prompt'\\'':'\\''abstract light'\\''}}
ctx.hashes[clip]=hashlib.sha256(b'\\''known generated media'\\'').hexdigest()
ctx.docs[known/'\\''intent.json'\\'']={'\\''job_id'\\'':'\\''abstract-job'\\'','\\''credits'\\'':1.0,'\\''prompt_sha256'\\'':hashlib.sha256(b'\\''abstract light'\\'').hexdigest(),'\\''clip_sha256'\\'':ctx.hashes[clip]}
ctx.docs[manpath]={'\\''higgsfield'\\'':[{'\\''job_id'\\'':'\\''abstract-job'\\'','\\''credits'\\'':1.0,'\\''prompt'\\'':'\\''abstract light'\\''}]}
files=set(ctx.docs)|set(ctx.hashes)
def isfile(p): return p in files
def rglob(p,pattern):
    return iter(sorted(q for q in files if p in q.parents and (pattern=='\\''*'\\'' or q.name==pattern)))
with patch.object(pathlib.Path,'\\''is_file'\\'',isfile),patch.object(pathlib.Path,'\\''rglob'\\'',rglob):
    answer=h.job_part(ctx,[known])
print('\\''alternate-run inventory result:'\\'',answer[1])
print('\\''selected output tree visited:'\\'',any(ctx.O==p or ctx.O in p.parents for p in ctx.paths))
print('\\''default output tree visited:'\\'',any(base==p or base in p.parents for p in ctx.paths))
staged=root/'\\''assets/generated/composition/footage/clip.mp4'\\''; files.add(staged)
with patch.object(pathlib.Path,'\\''is_file'\\'',isfile),patch.object(pathlib.Path,'\\''rglob'\\'',rglob):
    candidates=h.generated(ctx)
    answer=h.job_part(ctx,candidates)
print('\\''ordinary staged clip selected as generated:'\\'',staged.parent in candidates)
print('\\''ordinary staged clip causes rejection:'\\'',not answer[1] and '\\''missing or duplicate job ID'\\'' in answer[2])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 146ms:
alternate-run inventory result: True
selected output tree visited: False
default output tree visited: True
ordinary staged clip selected as generated: True
ordinary staged clip causes rejection: True

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import subprocess, sys, types, pathlib, hashlib
from unittest.mock import patch
from types import SimpleNamespace
reader='\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
result=subprocess.run(['\\''python3'\\'',reader,'\\''08-audit/checks/HG6.py'\\''],capture_output=True,text=True,check=True)
source='\\''\\n'\\''.join(line[8:] for line in result.stdout.splitlines())
assert '\\''[masked:'\\'' not in source
verify=types.ModuleType('\\''verify'\\''); verify.checklib=SimpleNamespace(); verify.daylib=SimpleNamespace()
sys.modules['\\''verify'\\'']=verify
h=types.ModuleType('\\''reviewed_hg6'\\''); exec(compile(source,'\\''HG6-masked-copy'\\'','\\''exec'\\''),h.__dict__)
root=pathlib.Path('\\''/virtual/engine'\\'')
class Ctx:
    def __init__(self,acceptance='\\''acceptance-01'\\''):
        self.root=root; self.O=root/'\\''07-outputs'\\''/acceptance; self.docs={}; self.hashes={}; self.paths=[]
    def path(self,p):
        p=pathlib.Path(p); p=p if p.is_absolute() else root/p
        self.paths.append(p); return p
    def sha(self,p): return self.hashes.get(self.path(p))
    def json(self,p,default=None): return self.docs.get(self.path(p),default)
    def rel(self,p): return str(pathlib.Path(p).relative_to(root))

import json
def ff(args,data=None):
    p=subprocess.run(['\\''ffmpeg'\\'','\\''-nostdin'\\'','\\''-v'\\'','\\''error'\\'',*args],input=data,capture_output=True,timeout=30)
    if p.returncode: raise RuntimeError('\\''local media command failed'\\'')
    return p.stdout
clipbytes=ff(['\\''-f'\\'','\\''lavfi'\\'','\\''-i'\\'','\\''testsrc2=s=64x64:r=10:d=1'\\'','\\''-c:v'\\'','\\''libx264'\\'','\\''-movflags'\\'','\\''frag_keyframe+empty_moov'\\'','\\''-f'\\'','\\''mp4'\\'','\\''pipe:1'\\''])
scaledbytes=ff(['\\''-i'\\'','\\''pipe:0'\\'','\\''-vf'\\'','\\''scale=32:32'\\'','\\''-c:v'\\'','\\''libx264'\\'','\\''-movflags'\\'','\\''frag_keyframe+empty_moov'\\'','\\''-f'\\'','\\''mp4'\\'','\\''pipe:1'\\''],clipbytes)
def digest(data):
    p=subprocess.run(['\\''ffprobe'\\'','\\''-v'\\'','\\''error'\\'','\\''-show_streams'\\'','\\''-print_format'\\'','\\''json'\\'','\\''pipe:0'\\''],input=data,capture_output=True,timeout=30)
    stream=json.loads(p.stdout)['\\''streams'\\''][0]
    out=ff(['\\''-i'\\'','\\''pipe:0'\\'','\\''-map'\\'','\\''0:v:0'\\'','\\''-pix_fmt'\\'','\\''rgb24'\\'','\\''-fps_mode'\\'','\\''passthrough'\\'','\\''-f'\\'','\\''hash'\\'','\\''-hash'\\'','\\''sha256'\\'','\\''pipe:1'\\''],data)
    return stream['\\''width'\\''],stream['\\''height'\\''],out
known_digest,scaled_digest=digest(clipbytes),digest(scaledbytes)
ctx=Ctx(); base=root/h.O
known=root/'\\''assets/generated/abstract'\\''; clip=known/'\\''clip.mp4'\\''
ctx.docs[known/'\\''job.json'\\'']={'\\''id'\\'':'\\''abstract-job'\\'','\\''params'\\'':{'\\''prompt'\\'':'\\''abstract light'\\''}}
ctx.hashes[clip]=hashlib.sha256(clipbytes).hexdigest()
ctx.docs[known/'\\''intent.json'\\'']={'\\''job_id'\\'':'\\''abstract-job'\\'','\\''credits'\\'':1.0,'\\''prompt_sha256'\\'':hashlib.sha256(b'\\''abstract light'\\'').hexdigest(),'\\''clip_sha256'\\'':ctx.hashes[clip]}
ctx.docs[base/'\\''reference/manifest.json'\\'']={'\\''higgsfield'\\'':[{'\\''job_id'\\'':'\\''abstract-job'\\'','\\''credits'\\'':1.0,'\\''prompt'\\'':'\\''abstract light'\\''}]}
pack=base/'\\''hidden'\\''; output=pack/'\\''scaled.mp4'\\''; raw=root/'\\''assets/raw/camera'\\''; sourcefile=raw/'\\''camera.mp4'\\''
ctx.hashes[output]=hashlib.sha256(scaledbytes).hexdigest()
ctx.hashes[sourcefile]=hashlib.sha256(b'\\''unrelated recorded source'\\'').hexdigest()
ctx.docs[raw/'\\''source.json'\\'']={'\\''file'\\'':sourcefile.name,'\\''sha256'\\'':ctx.hashes[sourcefile]}
ctx.docs[pack/'\\''manifest.json'\\'']={'\\''inputs'\\'':[{'\\''path'\\'':str(sourcefile),'\\''role'\\'':'\\''source-footage'\\'','\\''sha256'\\'':ctx.hashes[sourcefile]}],
    '\\''outputs'\\'':[{'\\''path'\\'':output.name,'\\''sha256'\\'':ctx.hashes[output]}]}
files=set(ctx.docs)|set(ctx.hashes)
def isfile(p): return p in files
def rglob(p,pattern): return iter(sorted(q for q in files if p in q.parents and (pattern=='\\''*'\\'' or q.name==pattern)))
with patch.object(pathlib.Path,'\\''is_file'\\'',isfile),patch.object(pathlib.Path,'\\''rglob'\\'',rglob),patch.object(h,'\\''video_digest'\\'',side_effect=lambda c,p: known_digest if p==clip else scaled_digest):
    answer=h.job_part(ctx,[known])
    print('\\''scaled generated pixels differ from source digest:'\\'',known_digest"'!=scaled_digest)
    print('"'\\''scaled generated output has no owning job reference:'\\'',not ctx.docs[pack/'\\''manifest.json'\\''].get('\\''higgsfield'\\''))
    print('\\''scaled generated output accepted with unrelated recorded input:'\\'',answer[1])
    ctx.docs[pack/'\\''manifest.json'\\''].pop('\\''inputs'\\'')
    print('\\''removing unrelated input makes the same output fail:'\\'',not h.job_part(ctx,[known])[1])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 627ms:
scaled generated pixels differ from source digest: True
scaled generated output has no owning job reference: True
scaled generated output accepted with unrelated recorded input: True
removing unrelated input makes the same output fail: True

codex
The isolated checks confirmed three defects: media from another run is ignored, ordinary staged footage is rejected as a generated job, and scaled generated footage can omit its job reference by declaring an unrelated recorded input. I’m checking the final line references and file hash.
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
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
7d41a9a2b68aa75ef7d92e622a44ec3d636ee7ee9258538a0cc65857b61e8324  08-audit/checks/HG6.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 314 319' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 470 495' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 354 376' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 19ms:
   314  def generated(ctx):
   315      base = ctx.path("assets/generated")
   316      return sorted({p.parent for name in ("job.json", "clip.mp4") for p in base.rglob(name)})
   317  
   318  
   319  def visual_parts(ctx, tmp):

 succeeded in 19ms:
   354          if not _num(dur) or dur <= 0:
   355              bad["Day 1"].append(f"{ctx.rel(final)}: no duration")
   356              continue
   357          frames("Day 1", final, [dur * (i + .5) / 4 for i in range(4)], q)
   358      base = ctx.path(O)
   359      for p in sorted(base.rglob("*")):
   360          if p.is_symlink() and p.is_dir():
   361              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   362          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   363              continue
   364          pr = checklib.probe(ctx, p) or {}
   365          streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "video"]
   366          if len(streams) != 1:
   367              bad["shipped"].append(f"{ctx.rel(p)}: exactly one image/video stream is required")
   368              continue
   369          vs = streams[0]
   370          duration = float((pr.get("format") or {}).get("duration") or 0)
   371          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   372          if animated and (not _num(duration) or duration <= 0):
   373              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   374              continue
   375          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   376          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})

 succeeded in 25ms:
   470          lineage[p.parent] = has_source
   471      for path in sorted(ctx.path(O).rglob("*")):
   472          if not path.is_file() or path.suffix.lower() not in VIDEO:
   473              continue
   474          sha, pack = ctx.sha(path), owner(ctx, path)
   475          man = (ctx.json(pack / "manifest.json", {}) or {}) if pack else {}
   476          outputs = [e for e in man.get("outputs", []) if isinstance(e, dict) and isinstance(e.get("path"), str)
   477                     and (pack / e["path"]).resolve() == path.resolve()]
   478          jobs = by_sha.get(sha, set())
   479          if not jobs:
   480              try:
   481                  if by_video is None:
   482                      by_video = {}
   483                      for g in gens:
   484                          by_video.setdefault(video_digest(ctx, g / "clip.mp4"), set()).update(by_sha.get(ctx.sha(g / "clip.mp4"), set()))
   485                  jobs = by_video.get(video_digest(ctx, path), set())
   486              except (ValueError, OSError, TypeError):
   487                  bad.append(f"{ctx.rel(path)}: decoded video lineage could not be verified")
   488          if ctx.root.resolve() not in path.resolve().parents or len(outputs) != 1 or not sha or outputs[0].get("sha256") != sha \
   489                  or not (jobs or lineage.get(pack)):
   490              bad.append(f"{ctx.rel(path)}: shipped video lacks a hashed output and verified source/job lineage")
   491          refs = {h.get("job_id") for h in man.get("higgsfield", []) if isinstance(h, dict)}
   492          if not jobs <= refs:
   493              bad.append(f"{ctx.rel(path)}: shipped generated clip has no owning job reference")
   494      return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
   495              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")

codex
- BLOCK [08-audit/checks/HG6.py:358]: Shipped-media scans use hard-coded acceptance-01 paths. With another `--run` selected, prohibited product media can pass because HG6 scans the clean default run instead. Fix: use ctx.O consistently for inventory, ownership and provenance.
- BLOCK [08-audit/checks/HG6.py:316]: Any staged file named clip.mp4 becomes a generated-job candidate. Valid camera footage under assets/generated/composition/footage/clip.mp4 therefore fails for missing job records, even when unused. Fix: distinguish generated assets from staged source footage using provenance.
- BLOCK [08-audit/checks/HG6.py:489]: Any verified input grants lineage to every output in its pack. A scaled generated clip with updated output hashes passes without its job reference when the manifest names unrelated recorded footage, because its decoded digest differs. Fix: verify output derivation from declared inputs and require references for every generated source used.

TOKEN 08-audit/checks/HG6.py@7d41a9a2b68aa75e
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
115,511
- BLOCK [08-audit/checks/HG6.py:358]: Shipped-media scans use hard-coded acceptance-01 paths. With another `--run` selected, prohibited product media can pass because HG6 scans the clean default run instead. Fix: use ctx.O consistently for inventory, ownership and provenance.
- BLOCK [08-audit/checks/HG6.py:316]: Any staged file named clip.mp4 becomes a generated-job candidate. Valid camera footage under assets/generated/composition/footage/clip.mp4 therefore fails for missing job records, even when unused. Fix: distinguish generated assets from staged source footage using provenance.
- BLOCK [08-audit/checks/HG6.py:489]: Any verified input grants lineage to every output in its pack. A scaled generated clip with updated output hashes passes without its job reference when the manifest names unrelated recorded footage, because its decoded digest differs. Fix: verify output derivation from declared inputs and require references for every generated source used.

TOKEN 08-audit/checks/HG6.py@7d41a9a2b68aa75e
VERDICT: FINDINGS
