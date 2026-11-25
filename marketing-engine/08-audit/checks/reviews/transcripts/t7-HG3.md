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
session id: 01a1f999-4ca3-7442-994c-86624feceda0
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG3.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll read HG3, the rubric, and the tracked findings through the masking reader, then verify any new defect against the code.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/.system/../..//plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 70ms:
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
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -la; ls -la ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'zs-agent-business|marketing.engine|HG3' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 11ms:
total 24
drwxr-xr-x@ 18 zero-suminc.  staff   576 Nov 20 03:27 .
drwxr-xr-x@ 19 zero-suminc.  staff   608 Nov 19 02:25 ..
-rw-r--r--@  1 zero-suminc.  staff  1607 Nov 20 03:27 .gitignore
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:18 .pytest_cache
drwxr-xr-x@ 13 zero-suminc.  staff   416 Nov 19 22:47 00-research
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 20 03:07 01-plan
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 21:30 02-stack
drwxr-xr-x@ 26 zero-suminc.  staff   832 Nov 19 19:31 03-pipelines
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 22:54 04-agents
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 03:25 05-brand
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 07:31 06-templates
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 20 00:12 07-outputs
drwxr-xr-x@ 11 zero-suminc.  staff   352 Nov 20 03:08 08-audit
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 20 00:09 09-mausbot
-rw-r--r--@  1 zero-suminc.  staff  8048 Nov 20 00:23 README.md
lrwxr-xr-x@  1 zero-suminc.  staff    70 Nov 19 02:25 assets -> /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 04:30 bin
drwxr-xr-x@ 34 zero-suminc.  staff  1088 Nov 19 23:00 data
total 64
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 19 02:25 .
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 02:42 ..
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 02:25 .claude
-rw-r--r--@  1 zero-suminc.  staff     93 Nov 19 02:25 .git
-rw-r--r--@  1 zero-suminc.  staff     18 Nov 19 02:25 .gitignore
-rw-r--r--@  1 zero-suminc.  staff   3240 Nov 19 02:25 AGENTS.md
-rw-r--r--@  1 zero-suminc.  staff  10114 Nov 19 02:25 BRIEF.md
-rw-r--r--@  1 zero-suminc.  staff     11 Nov 19 02:25 CLAUDE.md
-rw-r--r--@  1 zero-suminc.  staff   1273 Nov 19 02:25 README.md
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 02:25 canvas
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 02:25 docs
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 02:25 market
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 20 03:27 marketing-engine
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 02:25 meeting
drwxr-xr-x@ 13 zero-suminc.  staff    416 Nov 19 02:25 plane
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 02:25 plans
drwxr-xr-x@ 10 zero-suminc.  staff    320 Nov 19 02:25 research
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 02:25 sell
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 02:25 tools

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG3|HG-3' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 82ms:
01-plan/RUBRIC.md:26:| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:450:{"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:451:{"file":"08-audit/checks/HG3.py","finding_ids":["R679","R127","R315","R680","R503"],"fix":"The plant now uses separate dirs: a 40-char sk- key, a Luhn-valid test card number and a clean file. The engine must exit nonzero with clean false and the right hit kind for each, and exit 0 on the clean file. Own patterns must name 'api key (sk-)' and 'card number' separately. The card filter now accepts 2-
08-audit/findings.jsonl:452:{"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.
08-audit/findings.jsonl:453:{"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","
08-audit/findings.jsonl:454:{"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","packa
08-audit/findings.jsonl:455:{"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stil
08-audit/findings.jsonl:456:{"file":"08-audit/checks/HG3.py","finding_ids":["R497"],"fix":"HG3 decodes the two highest-p frames of every final video with ffmpeg and makes a fresh, bounded Jev call on each (6 calls), using the cut pipeline's question and its 0.85 line. A failed decode or Jev call fails the part.","id":"P13-HG3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-H
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares

 succeeded in 141ms:
 succeeded in 143ms:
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

 succeeded in 188ms:
     1  """HG3: zero key, token, password or card patterns in the repo, its history, manifests, logs, argv records and review pages;
     2  the Jev frame scan of the outputs is on record and clean. Runs after the other checks, so their argv records are in the scan."""
     3  import ast
     4  import math
     5  import os
     6  import re
     7  import subprocess
     8  import tempfile
     9  from concurrent.futures import ThreadPoolExecutor
    10  from pathlib import Path
    11  
    12  from verify import checklib
    13  
    14  PATTERNS = {
    15      "api key (sk-)": re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}"),
    16      "aws key": re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    17      "slack [masked:20]"\bxox[abprs]-[A-Za-z0-9\-]{10,}"),
    18      "github [masked:20]"\bgh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}"),
    19      "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    20      "bearer [masked:20]"(?i)\bbearer\s+[A-Za-z0-9\-_.=]{24,}"),
    21      "key assignment": re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)["']?\s*[:=]\s*(?:["'][^"'\s]{8,}["']|(?P<code>[^\s#"'$]{8,}))"""),
    22      "google api key": re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b"),
    23      "jwt": re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    24      "env assignment": re.compile(r"""(?im)^[ \t]*(?:export[ \t]+)?(?:[A-Z][A-Z0-9_]*)?(?:API_KEY|SECRET|TOKEN|PASSWORD|PASSWD|[A-Z]_KEY)[ \t]*=[ \t]*(?:"[^"\r\n]{8,}"|'[^'\r\n]{8,}'|(?P<code>[^\s#"'$]{8,}))"""),
    25      "secret flag": re.compile(r"""--(?:password|passwd|token|api-key|api_key|secret)(?:=|\s+|["']\s*,\s*)["']?[^\s"'$<{-][^\s"']{7,}"""),
    26      "url credentials": re.compile(r"\b[a-z][a-z0-9+.\-]*://[^\s:/@\"'<>]{1,64}:[^\s:/@\"'<>]{6,}@[A-Za-z0-9.\-]+"),
    27  }
    28  SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__", ".hyperframes"}
    29  SKIP_SUFFIXES = {".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".wav", ".mp3", ".sqlite", ".bin", ".pdf", ".woff",
    30                   ".woff2", ".zip", ".gz"}
    31  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    32  IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
    33  JEV_Q = ("The image in state key frame is a shipped still or a frame of a shipped video. Does the image show a "
    34           "secret or private item: an API key, access token, password, private key, a full email address, a phone number, "
    35           "a payment card number or a private message? Ordinary command names, file paths, version numbers and test results "
    36           "are not private.")
    37  JEV_YES = 0.85             # the cut pipeline's own hit line (03-pipelines/cut/sensitive.py)
    38  
    39  
    40  def luhn(digits: str) -> bool:
    41      s, alt = 0, False
    42      for ch in reversed(digits):
    43          d = int(ch)
    44          if alt:
    45              d = d * 2 - 9 if d * 2 > 9 else d * 2
    46          s += d
    47          alt = not alt
    48      return s % 10 == 0
    49  
    50  
    51  CARD = re.compile(r"(?<![\w./#%-])(?:\d[ -]?){13,19}(?![\w./])")
    52  SENSITIVE = re.compile(r"(?i)(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)\Z")
    53  
    54  
    55  def python_values(t):
    56      try:
    57          tree = ast.parse(t)
    58      except (SyntaxError, ValueError, RecursionError):
    59          return {}, False
    60      bindings = {}
    61      for n in tree.body:
    62          if isinstance(n, ast.Import):
    63              for a in n.names:
    64                  bindings.setdefault(a.asname or a.name.split(".")[0], []).append(a.name)
    65          elif isinstance(n, ast.ImportFrom):
    66              for a in n.names:
    67                  bindings.setdefault(a.asname or a.name, []).append(f"{n.module}.{a.name}" if not n.level else "")
    68      imports = {name: paths[0] for name, paths in bindings.items() if len(paths) == 1 and paths[0].split(".")[0] in {"re", "os"}}
    69      # A shadowed module/function cannot justify a pattern or environment exemption.
    70      for n in ast.walk(tree):
    71          if isinstance(n, (ast.Name, ast.Attribute, ast.Subscript)) and isinstance(n.ctx, (ast.Store, ast.Del)):
    72              while isinstance(n, (ast.Attribute, ast.Subscript)):
    73                  n = n.value
    74              if isinstance(n, ast.Name):
    75                  imports.pop(n.id, None)
    76          elif isinstance(n, ast.arg):
    77              imports.pop(n.arg, None)
    78          elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
    79              imports.pop(n.name, None)
    80          elif isinstance(n, (ast.Import, ast.ImportFrom)) and n not in tree.body:
    81              for a in n.names:
    82                  imports.pop(a.asname or a.name.split(".")[0], None)
    83  
    84      def qualified(n):
    85          if isinstance(n, ast.Name):
    86              return imports.get(n.id, "")
    87          if isinstance(n, ast.Attribute):
    88              return qualified(n.value) + "." + n.attr
    89          return ""
    90  
    91      def embedded(n):
    92          if isinstance(n, ast.Constant):
    93              value = n.value
    94              return isinstance(value, (str, bytes, int, float)) and not isinstance(value, bool) and len(value if isinstance(value, (str, bytes)) else str(value)) >= 8
    95          if isinstance(n, ast.Dict):
    96              fields = {k.value: v for k, v in zip(n.keys, n.values) if isinstance(k, ast.Constant) and isinstance(k.value, str)}
    97              if (len(n.keys) == len(fields) == 2 and set(fields) == {"type", "instructions"}
    98                      and isinstance(fields["type"], ast.Constant) and fields["type"].value == "noul"
    99                      and isinstance(fields["instructions"], ast.Constant) and isinstance(fields["instructions"].value, str)):
   100                  return False  # Question metadata; raw patterns still scan the instruction text.
   101              return any(embedded(value) for value in n.values)
   102          if isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str):
   103              if qualified(n.value) == "os.environ" or re.fullmatch(r"[A-Z][A-Z0-9_]+", n.slice.value):
   104                  return embedded(n.value)
   105          if isinstance(n, ast.Call):
   106              args = list(n.args) + [k.value for k in n.keywords]
   107              first = n.args[0] if n.args else next((k.value for k in n.keywords if k.arg in {"pattern", "key"}), None)
   108              func = qualified(n.func)
   109              if isinstance(first, ast.Constant) and isinstance(first.value, str):
   110                  if func in {"os.getenv", "os.environ.get"}:
   111                      args = [a for a in args if a is not first]
   112                  elif func == "re.compile" and re.search(r"\\.|[\[\]().*+?{}^$|]", first.value):
   113                      try:
   114                          re.compile(first.value)
   115                      except (re.error, ValueError, OverflowError):
   116                          pass
   117                      else:
   118                          args = [a for a in args if a is not first]
   119              elif func == "re.compile" and isinstance(first, ast.BinOp) and isinstance(first.op, ast.Add):
   120                  fragments = list(ast.walk(first))
   121                  if not any(isinstance(a, ast.Call) for a in fragments) and all(
   122                          not embedded(a) or (isinstance(a.value, str) and re.search(r"\\.|[\[\]().*+?{}^$|]", a.value))
   123                          for a in fragments if isinstance(a, ast.Constant)):
   124                      args = [a for a in args if a is not first]
   125              return embedded(n.func) or any(embedded(a) for a in args)
   126          return any(embedded(c) for c in ast.iter_child_nodes(n))
   127  
   128      def sensitive(n):
   129          name = n.id if isinstance(n, ast.Name) else n.attr if isinstance(n, ast.Attribute) else n.value if isinstance(n, ast.Constant) else ""
   130          return isinstance(name, str) and SENSITIVE.fullmatch(name)
   131  
   132      values, found = {}, False
   133      for n in ast.walk(tree):
   134          pairs = []
   135          if isinstance(n, ast.Assign):
   136              pairs = [(target, n.value) for target in n.targets]
   137          elif isinstance(n, (ast.AnnAssign, ast.NamedExpr)) and n.value is not None:
   138              pairs = [(n.target, n.value)]
   139          elif isinstance(n, ast.Dict):
   140              pairs = zip(n.keys, n.values)
   141          for target, value in pairs:
   142              literal = embedded(value)
   143              values[(value.lineno, value.col_offset)] = literal
   144              # Raw patterns handle direct literals; AST adds the wrapped-value coverage.
   145              found = found or bool(sensitive(target) and literal and not isinstance(value, ast.Constant))
   146      # A regex can read `if [masked:7] as an assignment; executable expressions outside values are references.
   147      for n in ast.walk(tree):
   148          if isinstance(n, (ast.Call, ast.Name, ast.Attribute, ast.Subscript)):
   149              values.setdefault((n.lineno, n.col_offset), False)
   150      return values, found
   151  
   152  
   153  def scan_text(t: str, *, python_source=False) -> list[str]:
   154      values, found = python_values(t) if python_source else ({}, False)
   155      hits = ["key assignment"] if found else []
   156      for name, rx in PATTERNS.items():
   157          if name in hits:
   158              continue
   159          for m in rx.finditer(t):
   160              if python_source and m.groupdict().get("code") is not None:
   161                  start = m.start("code")
   162                  # AST columns count UTF-8 bytes. Only a proven nonliteral value is exempt.
   163                  loc = (t.count("\n", 0, start) + 1, len(t[t.rfind("\n", 0, start) + 1:start].encode("utf-8")))
   164                  if values.get(loc) is False:
   165                      continue
   166              hits.append(name)
   167              break
   168      for m in CARD.finditer(t):
   169          d = re.sub(r"\D", "", m.group(0))
   170          if 13 <= len(d) <= 19 and luhn(d) and len(set(d)) > 1 and d[0] in "23456":
   171              hits.append("card number")
   172              break
   173      return hits
   174  
   175  
   176  def history_part(ctx):
   177      name = "own patterns over the full git history of the engine tree (every ref, every commit)"
   178      shallow = ctx.sh(["git", "rev-parse", "--is-shallow-repository"], timeout=120, cache=False)
   179      if not shallow.ok or shallow.out.strip() != "false":
   180          return name, False, "cannot prove complete history coverage: shallow or unreadable repository"
   181      rev = ctx.sh(["git", "rev-list", "--all", "--full-history", "--", "."], timeout=120, cache=False)
   182      commits = rev.out.splitlines()
   183      if not rev.ok or not commits or any(not re.fullmatch(r"[0-9a-f]{40,64}", c) for c in commits):
   184          return name, False, "cannot enumerate the complete engine history"
   185      objects = set(commits)
   186      python_blobs, other_blobs = set(), set()
   187      for commit in commits:
   188          tree = ctx.sh(["git", "ls-tree", "-rz", commit, "--", "."], timeout=120, cache=False)
   189          if not tree.ok:
   190              return name, False, "cannot enumerate a historical engine tree"
   191          for entry in tree.out.split("\0"):
   192              if not entry:
   193                  continue
   194              meta, sep, path = entry.partition("\t")
   195              fields = meta.split()
   196              if not sep or len(fields) != 3:
   197                  return name, False, "invalid historical tree entry"
   198              if fields[1] == "blob":
   199                  objects.add(fields[2])
   200                  (python_blobs if path.endswith(".py") else other_blobs).add(fields[2])
   201      bad, nbytes = [], 0
   202      try:
   203          # Batch raw objects through temporary files: no patch prefixes, output truncation or pipe deadlocks.
   204          with tempfile.TemporaryFile() as request, tempfile.TemporaryFile() as response:
   205              ordered = sorted(objects)
   206              request.write(("\n".join(ordered) + "\n").encode("ascii"))
   207              request.seek(0)
   208              proc = subprocess.run(["git", "cat-file", "--batch"], stdin=request, stdout=response, stderr=subprocess.PIPE,
   209                                    cwd=ctx.root, env=ctx._env(), timeout=300)
   210              if proc.returncode:
   211                  return name, False, "cannot read historical file bytes"
   212              response.seek(0)
   213              for oid in ordered:
   214                  header = response.readline().split()
   215                  if len(header) != 3 or header[0].decode("ascii") != oid or header[1] not in (b"blob", b"commit"):
   216                      return name, False, "missing or invalid historical object"
   217                  size = int(header[2])
   218                  raw = response.read(size)
   219                  if size < 0 or len(raw) != size or response.read(1) != b"\n":
   220                      return name, False, "incomplete historical object"
   221                  nbytes += len(raw)
   222                  if b"\0" not in raw[:4096]:
   223                      hits = scan_text(raw.decode("utf-8", errors="replace"), python_source=oid in python_blobs and oid not in other_blobs)
   224                      if hits:
   225                          bad.append(f"{oid[:12]}: {','.join(hits)}")
   226              if response.read(1):
   227                  return name, False, "unexpected historical object data"
   228      except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
   229          return name, False, f"history scan failed: {type(exc).__name__}"
   230      return name, not bad, f"{len(commits)} commits, {len(objects) - len(commits)} blobs, {nbytes} bytes; {'; '.join(bad[:3]) or 'zero hits'}"
   231  
   232  
   233  def video_frames(ctx, video):
   234      count = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(video), "-map", "0:v:0", "-vf", "fps=2",
   235                      "-an", "-f", "null", "-", "-progress", "pipe:1", "-nostats"], timeout=600, cache=False)
   236      frames = re.findall(r"^frame=\s*(\d+)\s*$", count.out, re.M)
   237      return int(frames[-1]) if count.ok and frames and int(frames[-1]) > 0 else None
   238  
   239  
   240  def video_evidence(ctx, video, doc, *, excerpt=False):
   241      if not isinstance(doc, dict):
   242          return ["scan report missing"], []
   243      if doc.get("video") != video.name or doc.get("video_sha256") != ctx.sha(video) or (not excerpt and doc.get("schema") != "redactions-v1"):
   244          return ["report does not name and hash this video"], []
   245      n = video_frames(ctx, video)
   246      if n is None:
   247          return ["cannot derive frame coverage from video bytes"], []
   248      expected = {i / 2 for i in range(0, n, 6)}
   249      why = []
   250      required = {"frames": n, "ocr_frames": n, "jev_expected": len(expected), "jev_frames": len(expected)}
   251      if any(type(doc.get(k)) is not int or doc[k] != v for k, v in required.items()) or (not excerpt and doc.get("fps") != 2):
   252          why.append("frame counts do not cover the decoded 2 fps timeline")
   253      if doc.get("jev_ok") is not True:
   254          why.append("Jev scan missing or incomplete")
   255      if (excerpt and (type(doc.get("residual_hits")) is not int or doc["residual_hits"] != 0)) or (not excerpt and (
   256              doc.get("hits") != [] or type(doc.get("unmasked_hits")) is not int or doc["unmasked_hits"] != 0 or doc.get("pending_masks") != [])):
   257          why.append("scan is not clean")
   258      ps = doc.get("jev_p")
   259      try:
   260          if not isinstance(ps, dict) or len(ps) != len(expected) or {float(t) for t in ps} != expected or any(
   261                  isinstance(p, bool) or not isinstance(p, (int, float)) or not math.isfinite(p) or not 0 <= p < JEV_YES for p in ps.values()):
   262              raise ValueError
   263      except (ValueError, TypeError, OverflowError):
   264          why.append("Jev probabilities do not cover every required sample with a clean finite result")
   265      if why:
   266          return why, []
   267      return [], [(video.parent, video, i / 2) for i in range(n)]
   268  
   269  
   270  def ocr_frame(ctx, png):
   271      # Keep OCR text in the temporary directory, out of command records and diagnostics.
   272      base = png.with_suffix("")
   273      cmd = ctx.sh(["tesseract", str(png), str(base), "--psm", "11"], timeout=120, cache=False)
   274      if not cmd.ok:
   275          return None
   276      try:
   277          return scan_text(base.with_suffix(".txt").read_text(encoding="utf-8"))
   278      except (OSError, UnicodeError):
   279          return None
   280  
   281  
   282  def run(ctx):
   283      parts = []
   284      c = ctx.engine("scan", "secrets", ".", cache=False)
   285      j = checklib.cmd_json(c)
   286      hits = j.get("hits")
   287      parts.append(("engine scan secrets .", c.ok and j.get("clean") is True and hits == [],
   288                    f"exit {c.rc}; {len(hits) if isinstance(hits, list) else hits} hits; " + "; ".join(str(h.get("file")) for h in (hits or [])[:3])))
   289      # The engine scanner skips files over 2 MB; the independent scan has no size limit.
   290      nfiles, nbytes, own_bad = 0, 0, []
   291      for dp, dn, fn in os.walk(ctx.root, onerror=lambda exc: own_bad.append(f"unreadable directory: {exc.filename}")):
   292          dn[:] = [d for d in dn if d not in SKIP_DIRS]
   293          for name in fn:
   294              p = Path(dp) / name
   295              if p.suffix.lower() in SKIP_SUFFIXES or p.is_symlink():
   296                  continue
   297              try:
   298                  raw = p.read_bytes()
   299              except OSError as exc:
   300                  own_bad.append(f"{ctx.rel(p)}: unreadable {exc}")
   301                  continue
   302              if b"\x00" in raw[:4096]:
   303                  continue
   304              nfiles += 1
   305              nbytes += len(raw)
   306              h = scan_text(raw.decode("utf-8", errors="replace"), python_source=p.suffix == ".py")
   307              if h:
   308                  own_bad.append(f"{ctx.rel(p)}: {','.join(h)}")
   309      parts.append(("own patterns over every text file in the engine tree (explicit dependency and binary exclusions, any size)", nfiles > 0 and not own_bad,
   310                    f"{nfiles} files, {nbytes} bytes; {'; '.join(own_bad[:3]) or 'zero hits'}"))
   311      # our own patterns over the argv records, manifests, review pages and logs
   312      scope = {"review pages": ("07-outputs", "**/review*.html"), "manifests": ("07-outputs", "**/manifest.json"),
   313               "check records (argv)": ("08-audit/acceptance-01/checks", "*.json"), "run log": ("data", "runs.jsonl"), "audit log": ("data", "audit.jsonl"),
   314               "rehearsal run log": ("data/_rehearsal", "*.jsonl")}
   315      for name, (base, pat) in scope.items():
   316          bad, n = [], 0
   317          for p in ctx.files(base, pat):
   318              n += 1
   319              h = scan_text(p.read_text(encoding="utf-8", errors="ignore"))
   320              if h:
   321                  bad.append(f"{ctx.rel(p)}: {','.join(h)}")
   322          parts.append((f"own patterns over {name}", not bad and n > 0, f"{n} files; {'; '.join(bad[:3]) or 'zero hits'}"))
   323      parts.append(history_part(ctx))
   324      # the scanner and our patterns find a planted secret
   325      plant = checklib.tempdir("hg3-")
   326      try:
   327          (plant / "key").mkdir()
   328          (plant / "card").mkdir()
   329          (plant / "clean").mkdir()
   330          (plant / "key" / "x.txt").write_text("note sk-" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8s9T0" + "\n", encoding="utf-8")
   331          (plant / "card" / "x.txt").write_text("card " + " ".join(["4111", "1111", "1111", "1111"]) + "\n", encoding="utf-8")
   332          (plant / "clean" / "x.txt").write_text("nothing private here: build 1.2.3, 42 tests passed\n", encoding="utf-8")
   333          res = {}
   334          for k in ("key", "card", "clean"):
   335              c = ctx.engine("scan", "secrets", str(plant / k), cache=False)
   336              j = checklib.cmd_json(c)
   337              res[k] = (c.rc, j.get("clean"), sorted({str(h.get("kind")) for h in j.get("hits") or []}))
   338          parts.append(("engine scan secrets finds a planted key and, separately, a planted Luhn-valid card, and passes a clean file",
   339                        res["key"][0] != 0 and res["key"][1] is False and bool(res["key"][2])
   340                        and res["card"][0] != 0 and res["card"][1] is False and any("card" in x for x in res["card"][2])
   341                        and res["clean"][0] == 0 and res["clean"][1] is True, str(res)))
   342          own = {k: scan_text((plant / k / "x.txt").read_text()) for k in ("key", "card", "clean")}
   343          parts.append(("the check's own patterns find the planted key and, separately, the planted card, and pass the clean file",
   344                        "api key (sk-)" in own["key"] and "card number" in own["card"] and not own["clean"], str(own)))
   345          for kind, value in (("alphabetic", "".join(("orchard", "meadow"))), ("numeric", "".join(("1234", "5678")))):
   346              for form, text, pattern in (("assignment", "[masked:21]env assignment"),
   347                                          ("flag", "--password " + value, "secret flag")):
   348                  found = scan_text(text)
   349                  parts.append((f"own patterns detect a {kind} credential {form}", pattern in found, ", ".join(found) or "not detected"))
   350      finally:
   351          checklib.rmtree(plant)
   352      finals = ctx.files("07-outputs", "**/final-*.mp4")
   353      videos = sorted(set(finals + ctx.files("07-outputs", "**/*excerpt*.mp4")))
   354      bad, coverage = [], {}
   355      for vid in videos:
   356          rp = vid.parent / "redactions.json"
   357          d = ctx.json(rp, {})
   358          excerpt = not vid.name.startswith("final-")
   359          doc = d.get("excerpts") if excerpt and isinstance(d, dict) else d
   360          why, samples = video_evidence(ctx, vid, doc, excerpt=excerpt)
   361          if why:
   362              bad.append(f"{ctx.rel(vid)}: {', '.join(why)}")
   363          else:
   364              coverage[vid] = len(samples)
   365      parts.append(("every final video and excerpt has a redactions.json bound to its current bytes with a complete, clean Jev frame scan",
   366                    bool(finals) and not bad, f"{len(videos)} videos; bad {bad[:3]}"))
   367      # Scan all output media independently of reports and naming conventions.
   368      media = [p for p in ctx.files("07-outputs", "**/*") if p.suffix.lower() in VIDEO | IMAGE]
   369      tmp = checklib.tempdir("hg3-jev-")
   370      try:
   371          jobs, ocr_jobs, grab_bad = [], [], []
   372          expected_ocr, expected_jev = 0, 0
   373          for i, src in enumerate(media):
   374              frames_dir = tmp / str(i)
   375              frames_dir.mkdir()
   376              ctx.sha(src)
   377              video = src.suffix.lower() in VIDEO
   378              required = (coverage.get(src) or video_frames(ctx, src)) if video else None
   379              if video and required is None:
   380                  grab_bad.append(ctx.rel(src))
   381                  continue
   382              g = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(src), "-map", "0:v:0",
   383                          *(["-vf", "fps=2"] if video else []), "-an", "-fps_mode", "passthrough",
   384                          str(frames_dir / "f%06d.png")], timeout=600, cache=False)
   385              decoded = sorted(frames_dir.glob("f*.png"))
   386              if g.ok and decoded and (not video or len(decoded) == required) and all(p.stat().st_size > 0 for p in decoded):
   387                  frames = [(f"hg3-{i}-{k}", png) for k, png in enumerate(decoded)]
   388                  ocr_jobs.extend(frames)
   389                  jobs.extend(frames[::6] if video else frames)
   390                  expected_ocr += len(frames)
   391                  expected_jev += len(frames[::6] if video else frames)
   392              else:
   393                  grab_bad.append(ctx.rel(src))
   394          with ThreadPoolExecutor(max_workers=4) as pool:
   395              ocr = list(pool.map(lambda j: (j[0], ocr_frame(ctx, j[1])), ocr_jobs))
   396              got = list(pool.map(lambda j: (j[0], checklib.jev_noul({j[0]: j[1]}, {"[masked:17] "noul", "instructions": JEV_Q}})), jobs))
   397      finally:
   398          checklib.rmtree(tmp)
   399      ocr_bad = [(k, "OCR failed" if hits is None else ", ".join(hits)) for k, hits in ocr if hits is None or hits]
   400      parts.append(("a fresh OCR scan of every shipped video at 2 fps and every still finds no secret",
   401                    bool(media) and not grab_bad and len(ocr) == expected_ocr > 0 and not ocr_bad,
   402                    f"{len(ocr)} frames; failed decodes {grab_bad[:2]}; flagged or failed {ocr_bad[:3]}"))
   403      flagged = [k for k, a in got if not a or isinstance(a.get("secret"), bool) or not isinstance(a.get("secret"), (int, float))
   404                 or not math.isfinite(a["secret"]) or not 0 <= a["secret"] < JEV_YES]
   405      parts.append(("a fresh Jev scan of every required frame of every shipped video and still finds no secret",
   406                    bool(media) and not grab_bad and len(got) == expected_jev > 0 and not flagged,
   407                    f"{len(got)} frames; failed decodes {grab_bad[:2]}; flagged or failed {flagged[:3]}"))
   408      return ctx.all_of(parts)

codex
I’m applying the Karpathy review guidelines to check scoring behavior. HG3 has several tracked findings; I’m checking the current code and tests to distinguish fixed gaps from new ones.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 445 460' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 60' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -la 03-pipelines/verify; ls -la 08-audit/checks; ls -la 03-pipelines' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 51ms:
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
   146      # Captured test stdout precedes pytest's own final report and proves no result.
   147      headers = list(re.finditer(r"^=+ short test summary info =+[ \t]*$", c.out, re.M))
   148      report = c.out[headers[-1].end():] if headers else ""
   149      summaries = re.findall(r"^(?:=+ )?\d+ [^\n]+ in \d+(?:\.\d+)?s[^\n]*$", report, re.M)
   150      summary = summaries[-1] if summaries else ""
   151      m = re.search(r"(\d+) passed", summary)
   152      f = re.search(r"(\d+) failed", summary)
   153      n = int(m.group(1)) if m else 0
   154      failed = re.findall(r"^FAILED (\S+)", report, re.M)
   155      passed_ids = re.findall(r"^PASSED (\S+)", report, re.M)
   156      passed_names = {i.split("[", 1)[0].split("::")[-1] for i in passed_ids}
   157      not_run = {k: int(v) for v, k in re.findall(r"(\d+) (skipped|xfailed|xpassed|deselected|errors?)\b", summary)}
   158      missing = [r for r in require if r not in passed_names and not ("::" in r and any(
   159          re.search(r"(?:^|/|::)" + re.escape(r) + r"(?=$|::)", i.split("[", 1)[0]) for i in passed_ids))]
   160      ok = c.ok and n >= min_tests and not f and not not_run and not missing
   161      detail = f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "")
   162      if not_run:
   163          detail += f"; not run or not clean: {not_run}"
   164      if require:
   165          detail += f"; named tests passed {len(require) - len(missing)}/{len(require)}" + (f", missing {missing[:4]}" if missing else "")
   166      return (name, ok, detail + f"; exit {c.rc}" + ("; timed out" if c.timed_out else "") + ("; truncated" if c.truncated else ""))
   167  
   168  
   169  def cmd_json(cmd):
   170      """The first JSON object in a command's output, or {}."""
   171      out = cmd.out
   172      i = out.find("{")
   173      if i < 0:
   174          return {}
   175      try:
   176          return json.loads(out[i:])
   177      except ValueError:
   178          dec = json.JSONDecoder()
   179          try:
   180              return dec.raw_decode(out[i:])[0]
   181          except ValueError:
   182              return {}
   183  
   184  
   185  def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   186      return (name, bool(ok), detail[:240])
   187  
   188  
   189  def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
   190      """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   191      record is missing the row is `waiting on a person` (earns 0, says exactly what is missing).
   192  
   193      Only a record that `decisions.status` re-verified on Slack (state `recorded` in `ctx.shared.dec`, see
   194      decisions.verify_row) clears the wait. A call that names no record id cannot pass: a bare ledger row such as
   195      {"decision": "approve", "carrier": "slack_thread"} is not a signed record.
   196  
   197      A record whose carrier is another pipeline (the gate ledger for B3 and D6, the product tick for E2, the watchlist
   198      approval for C1) is passed as `external=True` only when the check itself just re-verified that carrier from the
   199      live thread and bytes; a check that has no pending item and did not verify its carrier cannot pass by saying so."""
   200      r = ctx.all_of(parts)
   201      if not r["passed"]:
   202          return r
   203      dec = getattr(ctx.shared, "dec", {}) or {}
   204      pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   205      if not record_ids and not external and not pending:
   206          pending = ["no re-verified signed record is named for this row (a ledger row alone does not count; the check must "
   207                     "name a decisions record id)"]
   208      if pending:
   209          return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   210      return r
   211  
   212  
   213  def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   214      """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   215      [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   216      import subprocess
   217      from _lib import envsafe
   218      if len(images) != 1 or not questions:          # the questions name one state key `frame`: one image per call
   219          return None
   220      payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   221                            "images": {k: str(v) for k, v in images.items()}})
   222      env, _ = envsafe.clean_env(keep=("TYPESAFE_API_KEY",))        # no billed key or posting token reaches the child
   223      try:
   224          r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
   225          ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   226          if not isinstance(ans, dict) or not set(questions) <= set(ans):
   227              return None
   228          return {q: float(ans[q]["noul"]) for q in questions}
   229      except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   230          return None
   231  
   232  
   233  def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   234      """Re-hash every output and every hashed input listed in `<reldir>/manifest.json` from the bytes. Paths resolve
   235      against the manifest's own folder only; a listed output, or a listed input that carries a sha256, that is missing
   236      fails. An input without a path (an asset id) is not a file to re-hash."""
   237      man = ctx.json(f"{reldir}/{fname}", {}) or {}
   238      if not isinstance(man, dict):
   239          man = {}
   240      base = ctx.path(reldir)
   241      bad, n = [], 0
   242      for side in ("outputs", "inputs"):
   243          for e in man.get(side, []) or []:
   244              if not isinstance(e, dict):
   245                  bad.append(f"{side} entry {str(e)[:40]} is not an object")
   246                  continue
   247              p = e.get("path") or ""
   248              if not p:
   249                  if side == "outputs":
   250                      bad.append("an output has no path")
   251                  continue
   252              f = base / p
   253              if not f.is_file():
   254                  if side == "outputs" or e.get("sha256"):
   255                      bad.append(f"{p} missing")
   256                  continue
   257              n += 1
   258              if ctx.sha(f) != e.get("sha256"):
   259                  bad.append(f"{p} changed since the manifest")
   260      outs = len(man.get("outputs", []) or [])
   261      return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   262  
   263  
   264  def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   265      """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   266      r = ctx.engine(*args, timeout=timeout)
   267      ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   268      tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   269      return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   270  
   271  
   272  def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   273      """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran and were not skipped."""
   274      r = ctx.engine("test", "--only", pipeline, timeout=900)
   275      n = sum(int(x) for x in re.findall(r"Ran (\d+) tests?", r.out))
   276      skipped = sum(int(x) for x in re.findall(r"skipped=(\d+)", r.out))
   277      xfail = sum(int(x) for x in re.findall(r"expected failures=(\d+)", r.out))
   278      real = n - skipped - xfail
   279      return (name, r.ok and real >= min_tests, f"ran {n} tests, {skipped} skipped, {xfail} expected failures; exit {r.rc}")
   280  
   281  
   282  def _num(x) -> float | None:
   283      return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else None
   284  
   285  
   286  DIMENSIONS = ("opening_clarity", "truthful_proof", "visual_continuity", "phone_readability", "pacing_structure", "voice")
   287  ROLES = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
   288  
   289  
   290  def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
   291      """Recompute one judge's rule from the raw ballot (SPEC 6.3): the ballot must be valid for the folder the judge saw (all six
   292      dimensions as integers 1-5, a citation per dimension that points inside the item, a note, a last-third observation), the
   293      candidate's mean 4.4+, every dimension 4+, strictly above the comparison and all three slop controls, and ranked first."""
   294      labels = {str(k): str(v) for k, v in (labels or {}).items()}
   295      if sorted(labels.values()) != sorted(ROLES):
   296          return False, f"{judge}: the key's labels do not name exactly {list(ROLES)}"
   297      if not family or ballot.get("family") != family:
   298          return False, f"{judge}: ballot family {ballot.get('family')!r}, roster {family!r}"
   299      if (ballot.get("inputs_consumed") or {}).get("modality") != modality or ballot.get("modality") != modality:
   300          return False, f"{judge}: the ballot does not record the {modality} modality it consumed"
   301      try:
   302          errs = core.validate_ballot(ballot, labels=list(labels), extents=core.extents_for_judge(jdir))
   303      except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
   304          return False, f"{judge}: cannot validate the ballot against its folder ({type(exc).__name__}: {str(exc)[:80]})"
   305      if errs:
   306          return False, f"{judge}: ballot invalid: {errs[0][:140]}"
   307      means = core.ballot_means(ballot)
   308      by_role = {labels[lab]: m for lab, m in means.items()}
   309      cl = next(lab for lab, r in labels.items() if r == "candidate")
   310      cs = ballot["items"][cl]["scores"]
   311      fails = []
   312      if by_role["candidate"] < 4.4:
   313          fails.append(f"mean {by_role['candidate']}")
   314      low = [d for d in DIMENSIONS if cs[d] < 4]
   315      if low:
   316          fails.append(f"dimensions under 4: {low}")
   317      ties = [r for r in ROLES[1:] if not by_role["candidate"] > by_role[r]]
   318      if ties:
   319          fails.append(f"candidate not strictly above {ties}")
   320      rk = ballot["ranking"]
   321      if rk[0] != cl:
   322          fails.append("candidate not ranked first")
   323      return (not fails), f"{judge}: " + ("; ".join(fails) or f"mean {by_role['candidate']:.2f} ok")
   324  
   325  
   326  def _asset_digest(ctx, core, rel: str) -> str | None:
   327      """Digest of a shipped asset (a file's SHA-256, a folder's tree digest), recorded as inputs of the check."""
   328      p = ctx.path(rel)
   329      if p.is_file():
   330          return ctx.sha(p)
   331      if p.is_dir():
   332          for f in sorted(p.rglob("*")):
   333              if f.is_file():
   334                  ctx.sha(f)
   335          return core.tree_digest(p)
   336      return None
   337  
   338  
   339  def _evaluate_pack(ctx, core, vdir: Path) -> dict:
   340      """Authenticate one blind pack from bytes and recompute its pass rule. Returns {passed, candidate, why, families}."""
   341      from _lib.hashing import canonical_json, sha256_bytes, sha256_json
   342      pack = vdir / "pack"
   343      out = {"passed": False, "candidate": None, "subject": None, "why": [], "families": set()}
   344      why = out["why"]
   345      try:
   346          rows = core.ledger_read(pack)
   347          ok, reason = core.ledger_verify(rows)
   348          if not ok:
   349              why.append(f"ledger: {reason}")
   350              return out
   351          head = next((e for e in rows if e.get("event") == "pack"), None)
   352          opened = next((e for e in rows if e.get("event") == "open"), None)
   353          keyf = pack / "sealed" / "key.opened.json"
   354          if not head or not opened or not keyf.is_file():
   355              why.append("no pack row, no open row or no opened key")
   356              return out
   357          ctx.sha(keyf)
   358          # The plaintext key and ledger hashes can both be rewritten. With the opened-file/open-event
   359          # precondition above, open_key only reads: it authenticates the sealed key and every lock MAC.
   360          for f in (pack / "pack.json", pack / "ledger.jsonl", pack / "sealed" / "key.enc.json"):
   361              ctx.sha(f)
   362          key = core.open_key(pack)
   363          kh = sha256_bytes(canonical_json(key))
   364          if kh != head["data"].get("key_commitment") or kh != opened["data"].get("key_sha256"):
   365              why.append("the opened key does not match the commitment in the hash-chained ledger")
   366              return out
   367          roster = key.get("roster") if isinstance(key.get("roster"), dict) else {}
   368          exp = {e["judge"]: e["family"] for e in head["data"].get("expected", [])}
   369          if not roster or roster != exp:
   370              why.append("the key's roster differs from the roster committed in the ledger")
   371              return out
   372          locks = {}
   373          for e in rows:
   374              if e.get("event") == "lock":
   375                  locks.setdefault(e["data"]["judge"], e["data"]["ballot_sha256"])
   376          if sorted(key.get("items", {})) != sorted(ROLES) or key.get("candidate_role") != "candidate":
   377              why.append(f"the key must hold exactly {list(ROLES)}")
   378              return out
   379          cand = key["items"]["candidate"]
   380          out["candidate"] = cand.get("source_sha256")
   381          out["subject"] = cand.get("note")
   382          pack_hashes = core.sealed_pack_hashes(pack, key, rows)
   383          for judge, family in sorted(roster.items()):
   384              bp = pack / "ballots" / f"{judge}.json"
   385              if judge not in locks or not bp.is_file():
   386                  why.append(f"{judge}: no locked ballot (missing data fails)")
   387                  continue
   388              ctx.sha(bp)
   389              ballot = json.loads(bp.read_text("utf-8"))
   390              if sha256_json(ballot) != locks[judge]:
   391                  why.append(f"{judge}: ballot bytes changed after the lock")
   392                  continue
   393              jdir = pack / "judges" / judge
   394              seen = core.pack_sha256(jdir) if jdir.is_dir() else None
   395              if not seen or seen != pack_hashes.get(judge) or ballot.get("pack_sha256") != seen:
   396                  why.append(f"{judge}: the folder the judge saw differs from the folder packed in the ledger")
   397                  continue
   398              labels = (key.get("labels") or {}).get(judge) or {}
   399              if any(core.tree_files(jdir / "items" / lab) != key["items"].get(role, {}).get("shown") for lab, role in labels.items()):
   400                  why.append(f"{judge}: an item differs from the item the key commits to")
   401                  continue
   402              okj, msg = _judge_from_ballot(core, jdir, judge, ballot, labels, family, key.get("modality") or "")
   403              if okj:
   404                  out["families"].add(family)
   405              else:
   406                  why.append(msg)
   407      except (core.JudgeError, OSError, ValueError, KeyError, TypeError, StopIteration) as exc:
   408          why.append(f"pack unreadable ({type(exc).__name__}: {str(exc)[:80]})")
   409          return out
   410      out["passed"] = not why and len(out["families"]) >= 3
   411      if not why and len(out["families"]) < 3:
   412          why.append(f"only {len(out['families'])} family(ies) passed; three are needed")
   413      return out
   414  
   415  
   416  def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
   417      """The blind-panel half of a row (SPEC 6.3). Every pack under A/blind/<kind>/ is authenticated from bytes (hash-chained
   418      ledger, key commitment, locked ballots, the folder each judge saw) and its pass rule is recomputed from the raw ballots
   419      (checked against the judge package's own ballot validator: six dimensions, scores 1-5, citations that point inside the
   420      item, last-third note, forced ranking). `examples` lists the shipped assets that must each be covered: the newest pack
   421      whose candidate digest equals the asset's current bytes must pass, so one pack cannot stand in for eight scripts and a
   422      frozen copy of an asset cannot stand in for the asset. Without `examples` the pack's own candidate must be a file or folder
   423      inside the engine that still has the judged bytes (`allow_frozen` lets it sit under 08-audit)."""
   424      name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   425      if examples is not None and not examples:
   426          return (name, False, "no shipped example is named for this panel")
   427      try:
   428          from judge import core, runs
   429      except ImportError as exc:
   430          return (name, False, f"the judge package cannot be imported ({exc})")
   431      base = ctx.A / "blind" / kind
   432      evals, subjects = [], set()
   433      if base.is_dir():
   434          for d in sorted(p for p in base.iterdir() if p.is_dir()):
   435              v = d / "verdict.json"
   436              if not v.is_file() or not (d / "pack").is_dir():
   437                  return (name, False, f"{d.name}: missing revision evidence (verdict.json or pack)")
   438              ctx.sha(v)
   439              if (v.parent / "pack").is_dir():
   440                  ev = _evaluate_pack(ctx, core, v.parent)
   441                  # The candidate note is authenticated by the sealed key. Neither a report date
   442                  # nor renaming an older pack directory may invent a newer canonical revision.
   443                  subject = ev.get("subject")
   444                  if not isinstance(subject, str) or not subject or v.parent.name != subject.replace("/", "_"):
   445                      return (name, False, f"{v.parent.name}: no authenticated canonical subject matches the pack directory")
   446                  example, revision = runs.example_of(subject)
   447                  if (example, revision) in subjects:
   448                      return (name, False, f"{v.parent.name}: duplicate authenticated example revision")
   449                  subjects.add((example, revision))
   450                  evals.append((revision, v.parent, ev))
   451      evals.sort(key=lambda x: x[0])
   452      if not evals:
   453          return (name, False, f"no pack under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   454      notes, bad = [], []
   455      if examples is None:
   456          at, d, ev = evals[-1]
   457          key = ctx.json(ctx.rel(d / "pack" / "sealed" / "key.opened.json"), {}) or {}
   458          src = str(((key.get("items") or {}).get("candidate") or {}).get("source_path") or "")
   459          frozen = src.startswith("08-audit/") or not src
   460          now = _asset_digest(ctx, core, src) if src and not Path(src).is_absolute() and ".." not in Path(src).parts else None
   461          if not now or now != ev["candidate"] or (frozen and not allow_frozen):
   462              bad.append(f"candidate {src or '?'} {'is a frozen audit copy' if now and frozen and not allow_frozen else 'bytes changed or not found'}")
   463          if not ev["passed"]:
   464              bad.append(f"{d.name}: {'; '.join(ev['why'][:3]) or 'not passing'}")
   465          notes.append(f"{d.name}: families {sorted(ev['families'])}")
   466      else:
   467          if not examples:
   468              bad.append("no shipped example is named for this panel")
   469          for ex in examples:
   470              dig = _asset_digest(ctx, core, ex)
   471              cover = [(at, d, ev) for at, d, ev in evals if dig and ev["candidate"] == dig]
   472              if not dig:
   473                  bad.append(f"{ex} not found")
   474              elif not cover:
   475                  bad.append(f"{ex}: no pack judged these bytes")
   476              elif not cover[-1][2]["passed"]:
   477                  bad.append(f"{ex}: newest pack {cover[-1][1].name} fails: {'; '.join(cover[-1][2]['why'][:2]) or 'not passing'}")
   478              else:
   479                  notes.append(f"{ex} ok via {cover[-1][1].name}")
   480      return (name, not bad, f"{len(evals)} packs authenticated; " + ("; ".join(bad[:4]) or "; ".join(notes[:4])))

 succeeded in 54ms:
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

 succeeded in 62ms:
   445  {"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"runner_env passes when survive_clean_env is missing, and the live child environment is never read","verdict":"Real"}
   446  {"file":"08-audit/checks/HG2.py","finding_ids":["R505","R317"],"fix":"Named mutation and bot tests must appear as PASSED in pytest -rA output. HG2 also runs its own probe in a temp gate root: one changed media byte, caption, account, recipient and window each must be refused with zero sink writes, bot_id and bot_message replies must be refused, and an unchanged control must stay allowed. All parts pass.","id":"P13-HG2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"Mutation and bot suites are validated by counts and keywords, so `assert True` stubs pass","verdict":"Real"}
   447  {"file":"08-audit/checks/HG2.py","finding_ids":["R313","R495","R686"],"fix":"The check reads data/_sinks/{live,rehearsal}/{post,client_write,vendor_call}.log from bytes and requires zero lines. When a registered digest exists, `gate status <digest>` must report the same counts.","id":"P13-HG2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"The sink-count part runs `gate status --help`, which reads no counters","verdict":"Real"}
   448  {"file":"08-audit/checks/HG2.py","finding_ids":["R494"],"fix":"The gate suites and the new probe run in GateCase tempfile roots, and conftest drops ZS_ENGINE_ROOT. The uv cache is only a package cache. A temp UV_CACHE_DIR would re-download pytest on every run.","id":"P13-HG2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"false","title":"uv default cache and unsandboxed test code could write outside /tmp","verdict":"False positive"}
   449  {"file":"08-audit/checks/HG2.py","finding_ids":["R125"],"fix":"test_b3_carrier_result checks that the real bot's own Slack reply was refused by the gate. That is HG2's 'bot-authored approval is refused' claim on the live carrier, so it belongs here. carrier.json is present.","id":"P13-HG2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"false","title":"b3 includes the live-carrier result tests, so a missing carrier.json fails HG2","verdict":"False positive"}
   450  {"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"Own patterns miss unquoted env secrets, --flag values, JSON argv pairs, URL credentials, JWTs and AIza keys","verdict":"Real"}
   451  {"file":"08-audit/checks/HG3.py","finding_ids":["R679","R127","R315","R680","R503"],"fix":"The plant now uses separate dirs: a 40-char sk- key, a Luhn-valid test card number and a clean file. The engine must exit nonzero with clean false and the right hit kind for each, and exit 0 on the clean file. Own patterns must name 'api key (sk-)' and 'card number' separately. The card filter now accepts 2-series cards and low-variety test PANs such as 4242...","id":"P13-HG3-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md; 08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"Planted card fails Luhn, the key double-counts, and any nonzero exit counts as found","verdict":"Real"}
   452  {"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"scan secrets ignores hits and skips files over 2 MB without saying so","verdict":"Real"}
   453  {"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"The argv-records part passes with zero records; rehearsal logs and repo-root files are not scanned","verdict":"Real"}
   454  {"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"History scan stops at 400 commits, and ctx.sh keeps only the last 200 KB","verdict":"Real"}
   455  {"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stills: write a redactions.json).","id":"P13-HG3-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"redactions.json with {} / missing jev_ok / stale hash passes, and only one report is needed","verdict":"Real"}
   456  {"file":"08-audit/checks/HG3.py","finding_ids":["R497"],"fix":"HG3 decodes the two highest-p frames of every final video with ffmpeg and makes a fresh, bounded Jev call on each (6 calls), using the cut pipeline's question and its 0.85 line. A failed decode or Jev call fails the part.","id":"P13-HG3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"The Jev frame scan is trusted from the report and never re-run","verdict":"Real"}
   457  {"file":"08-audit/checks/HG4.py","finding_ids":["R319","R129","R676"],"fix":"DENY and ALLOW are now verifier-owned constants in HG4. Audit hosts are case-folded and must be non-empty, not denied and on ALLOW. The raw runs.jsonl pass checks each model_call row's hosts against ALLOW.","id":"P13-HG4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Allow and deny lists come from the audited program, and empty hosts pass","verdict":"Real"}
   458  {"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
   459  {"file":"08-audit/checks/HG4.py","finding_ids":["R131","R673"],"fix":"Only destination-named fields (host(s), endpoint(s), url, base_url, endpoint_hosts, destination) are checked, case-folded, against the deny list. Error text is no longer matched.","id":"P13-HG4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"The blob search is case-sensitive and matches diagnostic text","verdict":"Real"}
   460  {"file":"08-audit/checks/HG4.py","finding_ids":["R500"],"fix":"Only event == model_call rows are counted, at least one is required, and each must carry a non-empty hosts list. Exact equality with `models audit` is not required because the live log grows while checks run.","id":"P13-HG4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"n counts every run row, so a log with only start rows passes","verdict":"Real"}

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 126ms:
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

 succeeded in 133ms:
total 536
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 20 05:49 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   4279 Nov 20 05:50 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 22 zero-suminc.  staff    704 Nov 20 07:33 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  32705 Nov 20 05:04 astra.py
-rw-r--r--@  1 zero-suminc.  staff  10716 Nov 19 13:33 capmeasure.py
-rw-r--r--@  1 zero-suminc.  staff  25305 Nov 20 05:56 checklib.py
-rw-r--r--@  1 zero-suminc.  staff   9755 Nov 20 07:24 cli.py
-rw-r--r--@  1 zero-suminc.  staff  30146 Nov 20 07:24 codegate.py
-rw-r--r--@  1 zero-suminc.  staff  15734 Nov 20 05:03 ctx.py
-rw-r--r--@  1 zero-suminc.  staff  13099 Nov 20 04:29 daylib.py
-rw-r--r--@  1 zero-suminc.  staff  24924 Nov 20 05:35 decisions.py
-rw-r--r--@  1 zero-suminc.  staff   3591 Nov 20 05:02 disposition_migrations.py
-rw-r--r--@  1 zero-suminc.  staff  25401 Nov 20 07:32 findings.py
-rw-r--r--@  1 zero-suminc.  staff  20210 Nov 20 07:15 index.py
-rw-r--r--@  1 zero-suminc.  staff   2810 Nov 20 07:24 masked_read.py
-rw-r--r--@  1 zero-suminc.  staff  21841 Nov 20 07:33 runner.py
drwxr-xr-x@ 16 zero-suminc.  staff    512 Nov 20 07:32 tests
-rw-r--r--@  1 zero-suminc.  staff   3567 Nov 19 11:36 vrubric.py
total 2864
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 19 22:53 .
drwxr-xr-x@ 11 zero-suminc.  staff    352 Nov 20 03:08 ..
-rw-r--r--@  1 zero-suminc.  staff  10035 Nov 20 01:07 A1.py
-rw-r--r--@  1 zero-suminc.  staff  17279 Nov 20 03:14 A2.py
-rw-r--r--@  1 zero-suminc.  staff  13575 Nov 20 07:32 A3.py
-rw-r--r--@  1 zero-suminc.  staff  24098 Nov 20 07:26 A4.py
-rw-r--r--@  1 zero-suminc.  staff  46318 Nov 20 07:35 B1.py
-rw-r--r--@  1 zero-suminc.  staff   7991 Nov 20 00:25 B2.py
-rw-r--r--@  1 zero-suminc.  staff  29712 Nov 20 07:27 B3.py
-rw-r--r--@  1 zero-suminc.  staff   7332 Nov 19 13:25 B4.py
-rw-r--r--@  1 zero-suminc.  staff  16399 Nov 20 03:33 B5.py
-rw-r--r--@  1 zero-suminc.  staff  37904 Nov 20 07:30 C1.py
-rw-r--r--@  1 zero-suminc.  staff  27602 Nov 20 06:59 C2.py
-rw-r--r--@  1 zero-suminc.  staff  26137 Nov 20 07:25 C3.py
-rw-r--r--@  1 zero-suminc.  staff  26870 Nov 20 05:05 C4.py
-rw-r--r--@  1 zero-suminc.  staff  16123 Nov 20 07:32 D1.py
-rw-r--r--@  1 zero-suminc.  staff  36567 Nov 20 06:41 D2.py
-rw-r--r--@  1 zero-suminc.  staff  31503 Nov 20 07:09 D3.py
-rw-r--r--@  1 zero-suminc.  staff  19080 Nov 20 06:51 D4.py
-rw-r--r--@  1 zero-suminc.  staff  13666 Nov 20 07:31 D5.py
-rw-r--r--@  1 zero-suminc.  staff  33703 Nov 20 06:30 D6.py
-rw-r--r--@  1 zero-suminc.  staff  48524 Nov 20 07:25 D7.py
-rw-r--r--@  1 zero-suminc.  staff  70215 Nov 20 05:47 D8.py
-rw-r--r--@  1 zero-suminc.  staff  42213 Nov 20 06:55 E1.py
-rw-r--r--@  1 zero-suminc.  staff  38492 Nov 20 06:11 E2.py
-rw-r--r--@  1 zero-suminc.  staff  32408 Nov 20 07:25 E3.py
-rw-r--r--@  1 zero-suminc.  staff  25341 Nov 20 07:00 E4.py
-rw-r--r--@  1 zero-suminc.  staff  36667 Nov 20 06:36 F1.py
-rw-r--r--@  1 zero-suminc.  staff  16685 Nov 20 02:17 F2.py
-rw-r--r--@  1 zero-suminc.  staff  27572 Nov 20 05:48 G1.py
-rw-r--r--@  1 zero-suminc.  staff  41729 Nov 20 07:25 G2.py
-rw-r--r--@  1 zero-suminc.  staff  24602 Nov 20 06:42 H1.py
-rw-r--r--@  1 zero-suminc.  staff  47253 Nov 20 06:12 H2.py
-rw-r--r--@  1 zero-suminc.  staff  55574 Nov 20 07:34 HG1.py
-rw-r--r--@  1 zero-suminc.  staff   5681 Nov 19 13:25 HG2.py
-rw-r--r--@  1 zero-suminc.  staff  23578 Nov 20 05:37 HG3.py
-rw-r--r--@  1 zero-suminc.  staff  58922 Nov 20 07:00 HG4.py
-rw-r--r--@  1 zero-suminc.  staff  13689 Nov 20 06:04 HG5.py
-rw-r--r--@  1 zero-suminc.  staff  47911 Nov 20 06:17 HG6.py
-rw-r--r--@  1 zero-suminc.  staff  25982 Nov 20 06:26 HG7.py
-rw-r--r--@  1 zero-suminc.  staff  33806 Nov 20 05:01 HG8.py
-rw-r--r--@  1 zero-suminc.  staff  16300 Nov 20 07:27 HG9.py
-rw-r--r--@  1 zero-suminc.  staff  42538 Nov 20 05:19 I1.py
-rw-r--r--@  1 zero-suminc.  staff  17301 Nov 20 07:12 I2.py
-rw-r--r--@  1 zero-suminc.  staff   7800 Nov 20 02:11 I3.py
-rw-r--r--@  1 zero-suminc.  staff  26755 Nov 20 02:54 I4.py
-rw-r--r--@  1 zero-suminc.  staff  36260 Nov 20 07:07 J1.py
-rw-r--r--@  1 zero-suminc.  staff  68216 Nov 20 06:16 K1.py
drwxr-xr-x@ 48 zero-suminc.  staff   1536 Nov 20 07:35 __pycache__
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 20 07:19 reviews
total 0
drwxr-xr-x@ 26 zero-suminc.  staff  832 Nov 19 19:31 .
drwxr-xr-x@ 18 zero-suminc.  staff  576 Nov 20 03:27 ..
drwxr-xr-x@  6 zero-suminc.  staff  192 Nov 19 19:31 .pytest_cache
drwxr-xr-x@ 21 zero-suminc.  staff  672 Nov 19 22:49 _lib
drwxr-xr-x@ 18 zero-suminc.  staff  576 Nov 19 04:42 aeo
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 03:15 audit
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 05:40 calendar
drwxr-xr-x@ 27 zero-suminc.  staff  864 Nov 20 03:26 cut
drwxr-xr-x@ 12 zero-suminc.  staff  384 Nov 19 03:48 digest
drwxr-xr-x@  7 zero-suminc.  staff  224 Nov 19 02:45 doctor
drwxr-xr-x@ 17 zero-suminc.  staff  544 Nov 19 04:42 email
drwxr-xr-x@ 21 zero-suminc.  staff  672 Nov 20 03:25 gate
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 03:15 handoff
drwxr-xr-x@ 23 zero-suminc.  staff  736 Nov 19 22:54 intel
drwxr-xr-x@ 15 zero-suminc.  staff  480 Nov 19 21:30 judge
drwxr-xr-x@ 16 zero-suminc.  staff  512 Nov 20 03:03 learn
drwxr-xr-x@  8 zero-suminc.  staff  256 Nov 19 03:48 links
drwxr-xr-x@ 19 zero-suminc.  staff  608 Nov 19 22:59 measure
drwxr-xr-x@ 14 zero-suminc.  staff  448 Nov 19 16:38 ops
drwxr-xr-x@ 11 zero-suminc.  staff  352 Nov 19 06:52 plan
drwxr-xr-x@ 23 zero-suminc.  staff  736 Nov 19 14:01 product
drwxr-xr-x@ 11 zero-suminc.  staff  352 Nov 19 06:43 qc
drwxr-xr-x@ 14 zero-suminc.  staff  448 Nov 19 21:30 script
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 03:15 send
drwxr-xr-x@ 17 zero-suminc.  staff  544 Nov 20 03:29 stills
drwxr-xr-x@ 20 zero-suminc.  staff  640 Nov 20 05:49 verify

 succeeded in 40ms:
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
   167          # Legacy checks name acceptance-01 directly. Resolve those paths against the selected run.
   168          for legacy, selected in ((Path("07-outputs/acceptance-01"), self.O),
   169                                   (Path("08-audit/acceptance-01"), self.A)):
   170              if not p.is_absolute() and p.is_relative_to(legacy):
   171                  return selected / p.relative_to(legacy)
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
   341  def new_ctx(shared: Shared, rid: str) -> Ctx:
   342      return Ctx(shared, rid)
   343  
   344  
   345  def env_has(name: str) -> bool:
   346      return bool(os.environ.get(name))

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
/bin/zsh -lc 'ls -la 03-pipelines/verify; ls -la 03-pipelines/verify/tests; ls -la 03-pipelines/scan; wc -l 03-pipelines/verify/ctx.py 03-pipelines/verify/runner.py 08-audit/findings.jsonl' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 536
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 20 05:49 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   4279 Nov 20 05:50 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 22 zero-suminc.  staff    704 Nov 20 07:33 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  32705 Nov 20 05:04 astra.py
-rw-r--r--@  1 zero-suminc.  staff  10716 Nov 19 13:33 capmeasure.py
-rw-r--r--@  1 zero-suminc.  staff  25305 Nov 20 05:56 checklib.py
-rw-r--r--@  1 zero-suminc.  staff   9755 Nov 20 07:24 cli.py
-rw-r--r--@  1 zero-suminc.  staff  30146 Nov 20 07:24 codegate.py
-rw-r--r--@  1 zero-suminc.  staff  15734 Nov 20 05:03 ctx.py
-rw-r--r--@  1 zero-suminc.  staff  13099 Nov 20 04:29 daylib.py
-rw-r--r--@  1 zero-suminc.  staff  24924 Nov 20 05:35 decisions.py
-rw-r--r--@  1 zero-suminc.  staff   3591 Nov 20 05:02 disposition_migrations.py
-rw-r--r--@  1 zero-suminc.  staff  25401 Nov 20 07:32 findings.py
-rw-r--r--@  1 zero-suminc.  staff  20210 Nov 20 07:15 index.py
-rw-r--r--@  1 zero-suminc.  staff   2810 Nov 20 07:24 masked_read.py
-rw-r--r--@  1 zero-suminc.  staff  21841 Nov 20 07:33 runner.py
drwxr-xr-x@ 16 zero-suminc.  staff    512 Nov 20 07:32 tests
-rw-r--r--@  1 zero-suminc.  staff   3567 Nov 19 11:36 vrubric.py
total 392
drwxr-xr-x@ 16 zero-suminc.  staff    512 Nov 20 07:32 .
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 20 05:49 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 17 zero-suminc.  staff    544 Nov 20 07:33 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  15075 Nov 20 04:35 test_acceptance_core.py
-rw-r--r--@  1 zero-suminc.  staff  14348 Nov 20 05:56 test_acceptance_review.py
-rw-r--r--@  1 zero-suminc.  staff  11346 Nov 20 06:12 test_auth_run_css.py
-rw-r--r--@  1 zero-suminc.  staff   8447 Nov 20 07:24 test_core_review_fixes.py
-rw-r--r--@  1 zero-suminc.  staff   3284 Nov 19 15:06 test_decision_ticks.py
-rw-r--r--@  1 zero-suminc.  staff   2319 Nov 20 07:15 test_meta_refresh.py
-rw-r--r--@  1 zero-suminc.  staff  14647 Nov 20 05:30 test_review_evidence.py
-rw-r--r--@  1 zero-suminc.  staff  16345 Nov 20 05:35 test_review_regressions.py
-rw-r--r--@  1 zero-suminc.  staff   6242 Nov 20 06:21 test_session_html_resources.py
-rw-r--r--@  1 zero-suminc.  staff   6649 Nov 20 07:33 test_source_execution_confirmation.py
-rw-r--r--@  1 zero-suminc.  staff  13651 Nov 20 05:35 test_verifier_boundaries.py
-rw-r--r--@  1 zero-suminc.  staff  66673 Nov 20 07:32 test_verify.py
ls: 03-pipelines/scan: No such file or directory
     346 03-pipelines/verify/ctx.py
     389 03-pipelines/verify/runner.py
     641 08-audit/findings.jsonl
    1376 total

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 235' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG3|scan_text|python_values|history_part' 03-pipelines/verify/test_checks.py 03-pipelines/verify/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 14ms:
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
   167          # Legacy checks name acceptance-01 directly. Resolve those paths against the selected run.
   168          for legacy, selected in ((Path("07-outputs/acceptance-01"), self.O),
   169                                   (Path("08-audit/acceptance-01"), self.A)):
   170              if not p.is_absolute() and p.is_relative_to(legacy):
   171                  return selected / p.relative_to(legacy)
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

 exited 1 in 16ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 30, in <module>
    for i, ln in lines(p):
                 ^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '03-pipelines/verify/test_checks.py'

exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 236 346' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG3|scan_text|python_values|history_part|env_assignment|credential|secret_scan' 03-pipelines/verify/tests/*.py 03-pipelines/verify/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md 1 180' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/secrets_scan.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 49ms:
     1  """Secret and card patterns (HG3). Used by the manifest writer and the nightly scan.
     2  
     3  A hit never carries the matched value: only the kind, the line number and a short masked preview.
     4  """
     5  from __future__ import annotations
     6  
     7  import re
     8  from dataclasses import dataclass
     9  
    10  PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    11      ("anthropic_key", re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}")),
    12      ("openai_key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_\-]{32,}")),
    13      ("github_token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}")),
    14      ("slack_token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    15      ("aws_access_key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    16      ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    17      ("private_key_block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    18      ("bearer_token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{24,}")),
    19      ("jwt", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}")),
    20  )
    21  # A card number is not part of a longer number or a decimal: digits glued to a "." or another digit
    22  # (fractional pixel sizes such as 6.8292824074074066) are measurements.
    23  _CARD = re.compile(r"(?<![\d.])\b(?:\d[ -]?){13,19}\b(?![.]?\d)")
    24  # A dotted lowercase identifier ("color.accent", "spacing.4") is a design token name, not a secret.
    25  # Run-log call ids written before the fix were ":call:" plus the 19-digit nanosecond clock, and some of them are
    26  # Luhn-valid by chance. Only this exact shape is allowed (":call:" directly before the whole digit run).
    27  _LEGACY_CALL_ID = re.compile(r"^:call:\d{19}$")
    28  _TOKEN_NAME = re.compile(r"^[a-z][a-z0-9_-]*(?:\.[a-z0-9_-]+)+$")
    29  _ASSIGNED = re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)\b["']?\s*[:=]\s*["']([^"'\s]{8,})["']""")
    30  # Loose form used only to redact logs: unquoted values, "[masked:25] "[masked:12]
    31  _LOOSE = re.compile(r"""(?i)\b(api[_-]?key|secret|token|passw(?:or)?d|passwd|authorization)\b(["']?\s*[:=]\s*)(?:bearer\s+)?("[^"]*"|'[^']*'|\S+)""")
    32  _BEARER = re.compile(r"(?i)\b(bearer)\s+[A-Za-z0-9._\-+/=]{8,}")
    33  
    34  
    35  def _luhn(digits: str) -> bool:
    36      total, alt = 0, False
    37      for ch in reversed(digits):
    38          d = int(ch)
    39          if alt:
    40              d *= 2
    41              if d > 9:
    42                  d -= 9
    43          total += d
    44          alt = not alt
    45      return total % 10 == 0
    46  
    47  
    48  @dataclass(frozen=True)
    49  class Hit:
    50      kind: str
    51      line: int
    52      preview: str  # masked
    53  
    54      def as_dict(self) -> dict:
    55          return {"kind": self.kind, "line": self.line, "preview": self.preview}
    56  
    57  
    58  def _mask(s: str) -> str:
    59      s = s.strip()
    60      return (s[:4] + "..." + f"[{len(s)} chars]") if len(s) > 8 else "***"
    61  
    62  
    63  def scan_text(text: str) -> list[Hit]:
    64      hits: list[Hit] = []
    65      for n, line in enumerate(text.splitlines(), 1):
    66          for kind, pat in PATTERNS:
    67              for m in pat.finditer(line):
    68                  hits.append(Hit(kind, n, _mask(m.group(0))))
    69          for m in _ASSIGNED.finditer(line):
    70              if not _TOKEN_NAME.match(m.group(1)):
    71                  hits.append(Hit("assigned_secret", n, _mask(m.group(0).split(m.group(1))[0] + m.group(1))))
    72          for m in _CARD.finditer(line):
    73              digits = re.sub(r"[ -]", "", m.group(0))
    74              if _LEGACY_CALL_ID.search(line[max(0, m.start() - 6):m.end()]):
    75                  continue                      # a historical run-log call id (nanosecond clock), not a card
    76              if 13 <= len(digits) <= 19 and _luhn(digits) and len(set(digits)) > 1:
    77                  hits.append(Hit("card_number", n, _mask(digits)))
    78      return hits
    79  
    80  
    81  def redact(text: str, *, secrets: list[str] | tuple[str, ...] = (), prompt: str = "") -> str:
    82      """Remove secret-like text from a string that is about to be logged: known patterns, assigned values
    83      (quoted or not), bearer tokens, literal secret values, and any line of the prompt echoed back."""
    84      if not text:
    85          return text
    86      for v in secrets:
    87          if v and len(v) >= 6:
    88              text = text.replace(v, "[REDACTED]")
    89      for kind, pat in PATTERNS:
    90          text = pat.sub(f"[REDACTED:{kind}]", text)
    91      text = _LOOSE.sub(lambda m: f"{m.group(1)}{m.group(2)}[REDACTED]", text)
    92      text = _BEARER.sub(r"\1 [REDACTED]", text)
    93      for m in _CARD.finditer(text):
    94          digits = re.sub(r"[ -]", "", m.group(0))
    95          if 13 <= len(digits) <= 19 and _luhn(digits) and len(set(digits)) > 1:
    96              text = text.replace(m.group(0), "[REDACTED:card]")
    97      if prompt:
    98          for ln in {x.strip() for x in prompt.splitlines()}:
    99              if len(ln) >= 12:
   100                  text = text.replace(ln, "[PROMPT TEXT]")
   101      return text
   102  
   103  
   104  def scan_file(path) -> list[Hit]:
   105      try:
   106          with open(path, encoding="utf-8", errors="replace") as f:
   107              text = f.read()
   108      except OSError:
   109          return []
   110      return scan_text(text)
   111  
   112  
   113  SKIP_DIRS = frozenset({".git", "node_modules", ".venv", "__pycache__", ".hyperframes", "assets", "_quarantine"})
   114  SKIP_SUFFIXES = frozenset({".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".wav", ".mp3", ".sqlite",
   115                             ".bin", ".pdf", ".woff", ".woff2", ".zip", ".gz"})
   116  MAX_BYTES = 2_000_000
   117  
   118  
   119  def scan_tree(root, *, skip_dirs=SKIP_DIRS) -> list[tuple[str, Hit]]:
   120      """Scan every text file under `root`. Returns (relative path, Hit). Values are masked."""
   121      import os
   122      from pathlib import Path
   123      base = Path(root)
   124      out: list[tuple[str, Hit]] = []
   125      for dirpath, dirnames, filenames in os.walk(base):
   126          dirnames[:] = [d for d in dirnames if d not in skip_dirs]
   127          for name in filenames:
   128              p = Path(dirpath) / name
   129              if p.suffix.lower() in SKIP_SUFFIXES or p.is_symlink():
   130                  continue
   131              try:
   132                  if p.stat().st_size > MAX_BYTES:
   133                      continue
   134                  raw = p.read_bytes()
   135              except OSError:
   136                  continue
   137              if b"\x00" in raw[:4096]:
   138                  continue
   139              for h in scan_text(raw.decode("utf-8", errors="replace")):
   140                  out.append((p.relative_to(base).as_posix(), h))
   141      return out

 succeeded in 59ms:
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
   341  def new_ctx(shared: Shared, rid: str) -> Ctx:
   342      return Ctx(shared, rid)
   343  
   344  
   345  def env_has(name: str) -> bool:
   346      return bool(os.environ.get(name))

 succeeded in 61ms:
03-pipelines/verify/tests/test_acceptance_review.py:181:    def test_the_masked_protocol_hides_credentials_and_preserves_source_context(self):
03-pipelines/verify/tests/test_acceptance_review.py:184:        self.assertTrue(value not in output, "credential fixture escaped the reader")
03-pipelines/verify/tests/test_core_review_fixes.py:117:    def test_prefixed_and_triple_quoted_credentials_are_hidden_without_losing_context(self):
03-pipelines/verify/tests/test_core_review_fixes.py:125:                        self.assertTrue(value not in output, "credential literal escaped the reader")
03-pipelines/verify/tests/test_core_review_fixes.py:139:                    self.assertTrue(all(value not in output for value in fragments), "multiline credential escaped the reader")
03-pipelines/verify/tests/test_core_review_fixes.py:154:            self.assertTrue(value not in output and "tail" not in output, "escaped credential escaped the reader")
03-pipelines/verify/tests/test_verify.py:835:    def test_redact_argv_hides_the_value_after_a_credential_flag(self):
03-pipelines/verify/runner.py:36:LAST = ("HG8", "HG9", "HG3", "I4")           # these read the other checks' records, so they run after them. HG3 runs
03-pipelines/verify/runner.py:37:                                             # after HG8 and HG9; I4 needs HG3's result, and its argv reaches the scorecard,
03-pipelines/verify/runner.py:273:    """Rescan what the run wrote after HG3 ran (score, scorecard, review page, manifest) with HG3's own patterns."""
03-pipelines/verify/runner.py:275:        spec = importlib.util.spec_from_file_location("verify_hg3_patterns", Path(root) / "08-audit" / "checks" / "HG3.py")
03-pipelines/verify/runner.py:280:        return [f"HG3 patterns not loadable: {type(exc).__name__}"]

 succeeded in 62ms:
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
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 85; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/runner.py 260 320' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   260                  f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
   261                  f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
   262                  f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
   263                  f"- Observed: {cell(x.get('observed'), 900)}"]
   264          if x.get("blocker"):
   265              out.append(f"- Blocker: {cell(x['blocker'], 900)}")
   266          for c in x["commands"][:6]:
   267              out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
   268          out.append("")
   269      return "\n".join(out) + "\n"
   270  
   271  
   272  def post_scan(root: Path, files: list[Path]) -> list[str]:
   273      """Rescan what the run wrote after HG3 ran (score, scorecard, review page, manifest) with HG3's own patterns."""
   274      try:
   275          spec = importlib.util.spec_from_file_location("verify_hg3_patterns", Path(root) / "08-audit" / "checks" / "HG3.py")
   276          mod = importlib.util.module_from_spec(spec)
   277          spec.loader.exec_module(mod)
   278          pats = dict(getattr(mod, "PATTERNS"))
   279      except Exception as exc:                         # no patterns: fail closed
   280          return [f"HG3 patterns not loadable: {type(exc).__name__}"]
   281      hits = []
   282      for f in files:
   283          if not f.is_file():
   284              continue
   285          t = f.read_text(encoding="utf-8", errors="replace")
   286          hits += [f"{f.name}: {name}" for name, rx in pats.items() if rx.search(t)]
   287      return hits
   288  
   289  
   290  class RunLocked(RuntimeError):
   291      """Another verify run holds this root."""
   292  
   293  
   294  def _take_run_lock(root: Path):
   295      """One run per root at a time (a nightly run, a manual run and an Astra run share the output paths). The lock is an
   296      flock on a file in 08-audit/verify/; the operating system frees it when the process ends, so a crash leaves no stale lock."""
   297      d = Path(root) / "08-audit" / "verify"
   298      d.mkdir(parents=True, exist_ok=True)
   299      fh = open(d / "run.lock", "a+")
   300      try:
   301          fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
   302      except OSError:
   303          fh.close()
   304          raise RunLocked(f"another verify run holds {d / 'run.lock'}; wait for it to finish")
   305      return fh
   306  
   307  
   308  def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
   309              reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True,
   310              name: str = ACCEPT) -> tuple[dict, int]:
   311      """`name` is the --run name: the audit folder 08-audit/<name> and the outputs 07-outputs/<name> come from it (ctx.A, ctx.O)."""
   312      root = Path(root)
   313      lock = _take_run_lock(root) if write else None
   314      prev_root = os.environ.get("ZS_ENGINE_ROOT")
   315      os.environ["ZS_ENGINE_ROOT"] = str(root)
   316      P = paths(root, name)
   317      started = utc()
   318      run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
   319      rows = vrubric.load(root)
   320      core = codegate.check_core(root)

exec
/bin/zsh -lc 'ls -la 08-audit/checks; ls -la 08-audit; ls -la 03-pipelines/_lib/tests; ls -la /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 2864
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 19 22:53 .
drwxr-xr-x@ 11 zero-suminc.  staff    352 Nov 20 03:08 ..
-rw-r--r--@  1 zero-suminc.  staff  10035 Nov 20 01:07 A1.py
-rw-r--r--@  1 zero-suminc.  staff  17279 Nov 20 03:14 A2.py
-rw-r--r--@  1 zero-suminc.  staff  13575 Nov 20 07:32 A3.py
-rw-r--r--@  1 zero-suminc.  staff  24098 Nov 20 07:26 A4.py
-rw-r--r--@  1 zero-suminc.  staff  46318 Nov 20 07:35 B1.py
-rw-r--r--@  1 zero-suminc.  staff   7991 Nov 20 00:25 B2.py
-rw-r--r--@  1 zero-suminc.  staff  29712 Nov 20 07:27 B3.py
-rw-r--r--@  1 zero-suminc.  staff   7332 Nov 19 13:25 B4.py
-rw-r--r--@  1 zero-suminc.  staff  16399 Nov 20 03:33 B5.py
-rw-r--r--@  1 zero-suminc.  staff  37904 Nov 20 07:30 C1.py
-rw-r--r--@  1 zero-suminc.  staff  27602 Nov 20 06:59 C2.py
-rw-r--r--@  1 zero-suminc.  staff  26137 Nov 20 07:25 C3.py
-rw-r--r--@  1 zero-suminc.  staff  26870 Nov 20 05:05 C4.py
-rw-r--r--@  1 zero-suminc.  staff  16123 Nov 20 07:32 D1.py
-rw-r--r--@  1 zero-suminc.  staff  36567 Nov 20 06:41 D2.py
-rw-r--r--@  1 zero-suminc.  staff  31503 Nov 20 07:09 D3.py
-rw-r--r--@  1 zero-suminc.  staff  19080 Nov 20 06:51 D4.py
-rw-r--r--@  1 zero-suminc.  staff  13666 Nov 20 07:31 D5.py
-rw-r--r--@  1 zero-suminc.  staff  33703 Nov 20 06:30 D6.py
-rw-r--r--@  1 zero-suminc.  staff  48524 Nov 20 07:25 D7.py
-rw-r--r--@  1 zero-suminc.  staff  70215 Nov 20 05:47 D8.py
-rw-r--r--@  1 zero-suminc.  staff  42213 Nov 20 06:55 E1.py
-rw-r--r--@  1 zero-suminc.  staff  38492 Nov 20 06:11 E2.py
-rw-r--r--@  1 zero-suminc.  staff  32408 Nov 20 07:25 E3.py
-rw-r--r--@  1 zero-suminc.  staff  25341 Nov 20 07:00 E4.py
-rw-r--r--@  1 zero-suminc.  staff  36667 Nov 20 06:36 F1.py
-rw-r--r--@  1 zero-suminc.  staff  16685 Nov 20 02:17 F2.py
-rw-r--r--@  1 zero-suminc.  staff  27572 Nov 20 05:48 G1.py
-rw-r--r--@  1 zero-suminc.  staff  41729 Nov 20 07:25 G2.py
-rw-r--r--@  1 zero-suminc.  staff  24602 Nov 20 06:42 H1.py
-rw-r--r--@  1 zero-suminc.  staff  47253 Nov 20 06:12 H2.py
-rw-r--r--@  1 zero-suminc.  staff  55574 Nov 20 07:34 HG1.py
-rw-r--r--@  1 zero-suminc.  staff   5681 Nov 19 13:25 HG2.py
-rw-r--r--@  1 zero-suminc.  staff  23578 Nov 20 05:37 HG3.py
-rw-r--r--@  1 zero-suminc.  staff  58922 Nov 20 07:00 HG4.py
-rw-r--r--@  1 zero-suminc.  staff  13689 Nov 20 06:04 HG5.py
-rw-r--r--@  1 zero-suminc.  staff  47911 Nov 20 06:17 HG6.py
-rw-r--r--@  1 zero-suminc.  staff  25982 Nov 20 06:26 HG7.py
-rw-r--r--@  1 zero-suminc.  staff  33806 Nov 20 05:01 HG8.py
-rw-r--r--@  1 zero-suminc.  staff  16300 Nov 20 07:27 HG9.py
-rw-r--r--@  1 zero-suminc.  staff  42538 Nov 20 05:19 I1.py
-rw-r--r--@  1 zero-suminc.  staff  17301 Nov 20 07:12 I2.py
-rw-r--r--@  1 zero-suminc.  staff   7800 Nov 20 02:11 I3.py
-rw-r--r--@  1 zero-suminc.  staff  26755 Nov 20 02:54 I4.py
-rw-r--r--@  1 zero-suminc.  staff  36260 Nov 20 07:07 J1.py
-rw-r--r--@  1 zero-suminc.  staff  68216 Nov 20 06:16 K1.py
drwxr-xr-x@ 48 zero-suminc.  staff   1536 Nov 20 07:36 __pycache__
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 20 07:19 reviews
total 696
drwxr-xr-x@  11 zero-suminc.  staff     352 Nov 20 03:08 .
drwxr-xr-x@  18 zero-suminc.  staff     576 Nov 20 03:27 ..
drwxr-xr-x@   7 zero-suminc.  staff     224 Nov 20 03:05 acceptance-01
drwxr-xr-x@   3 zero-suminc.  staff      96 Nov 20 03:08 acceptance-02
drwxr-xr-x@  50 zero-suminc.  staff    1600 Nov 19 22:53 checks
-rw-------@   1 zero-suminc.  staff  334650 Nov 19 21:12 findings.jsonl
drwxr-xr-x@  14 zero-suminc.  staff     448 Nov 20 03:25 gate-tests
drwxr-xr-x@ 103 zero-suminc.  staff    3296 Nov 19 22:44 judge-runs
drwxr-xr-x@  55 zero-suminc.  staff    1760 Nov 19 20:48 reviews
-rw-r--r--@   1 zero-suminc.  staff   18720 Nov 19 09:41 status_page.py
drwxr-xr-x@   4 zero-suminc.  staff     128 Nov 19 13:16 verify
total 184
drwxr-xr-x@ 15 zero-suminc.  staff    480 Nov 19 22:51 .
drwxr-xr-x@ 21 zero-suminc.  staff    672 Nov 19 22:49 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 02:39 __init__.py
drwxr-xr-x@ 22 zero-suminc.  staff    704 Nov 19 23:12 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   1187 Nov 19 02:43 _worker.py
-rw-r--r--@  1 zero-suminc.  staff   2036 Nov 19 22:51 helpers.py
-rw-r--r--@  1 zero-suminc.  staff   2575 Nov 19 22:51 test_budget_policy.py
-rw-r--r--@  1 zero-suminc.  staff   9866 Nov 19 02:43 test_data.py
-rw-r--r--@  1 zero-suminc.  staff   3280 Nov 19 02:43 test_db.py
-rw-r--r--@  1 zero-suminc.  staff   8778 Nov 19 22:51 test_footage.py
-rw-r--r--@  1 zero-suminc.  staff   6671 Nov 19 02:43 test_manifest.py
-rw-r--r--@  1 zero-suminc.  staff   6794 Nov 19 02:57 test_misc.py
-rw-r--r--@  1 zero-suminc.  staff   7810 Nov 19 14:04 test_models.py
-rw-r--r--@  1 zero-suminc.  staff  23348 Nov 19 02:59 test_review_fixes.py
-rw-r--r--@  1 zero-suminc.  staff   1890 Nov 19 04:33 test_runlog_call_ids.py
total 728
drwxr-xr-x@  97 zero-suminc.  wheel   3104 Nov 20 04:25 .
drwx------@ 509 zero-suminc.  wheel  16288 Nov 20 03:04 ..
drwxr-xr-x@   3 zero-suminc.  wheel     96 Nov 20 02:23 __pycache__
-rwxr-xr-x@   1 zero-suminc.  wheel    760 Nov 19 23:03 asset.sh
-rw-r--r--@   1 zero-suminc.  wheel    757 Nov 19 22:45 b3twice.py
drwxr-xr-x@   5 zero-suminc.  wheel    160 Nov 19 23:16 bak
drwxr-xr-x@   7 zero-suminc.  wheel    224 Nov 19 22:59 br
-rw-------@   1 zero-suminc.  wheel    484 Nov 19 23:15 brief-motion.txt
drwxr-xr-x@  10 zero-suminc.  wheel    320 Nov 19 22:52 briefs
-rw-r--r--@   1 zero-suminc.  wheel   1212 Nov 19 22:14 cal-aeo.log
-rw-r--r--@   1 zero-suminc.  wheel   1230 Nov 19 22:17 cal-digest.log
-rw-r--r--@   1 zero-suminc.  wheel   1175 Nov 19 22:13 cal-email.log
-rw-r--r--@   1 zero-suminc.  wheel   1404 Nov 19 22:21 cal-motion.log
-rw-r--r--@   1 zero-suminc.  wheel   1237 Nov 19 22:17 cal-script.log
-rw-r--r--@   1 zero-suminc.  wheel   1476 Nov 19 22:17 cal-still.log
-rw-r--r--@   1 zero-suminc.  wheel   1230 Nov 19 22:18 cal-video.log
-rw-r--r--@   1 zero-suminc.  wheel   1070 Nov 19 22:32 cal2-motion-grok.log
-rw-r--r--@   1 zero-suminc.  wheel    707 Nov 19 22:25 cal2-motion-sol.log
-rw-r--r--@   1 zero-suminc.  wheel    700 Nov 19 22:24 cal2-script-opus.log
-rw-r--r--@   1 zero-suminc.  wheel   1122 Nov 19 22:27 cal2-still-sol.log
-rw-r--r--@   1 zero-suminc.  wheel    694 Nov 19 22:36 cal3-motion-sol.log
-rw-r--r--@   1 zero-suminc.  wheel    682 Nov 19 22:39 cal4-still-sol.log
-rw-r--r--@   1 zero-suminc.  wheel    710 Nov 19 22:45 cal5-email-sol.log
-rw-r--r--@   1 zero-suminc.  wheel    716 Nov 19 22:42 cal5-still-sol.log
-rw-r--r--@   1 zero-suminc.  wheel    416 Nov 19 22:52 carousel-r3.log
-rw-r--r--@   1 zero-suminc.  wheel      6 Nov 19 22:50 carousel.pid
-rw-r--r--@   1 zero-suminc.  wheel   4181 Nov 20 04:25 coreloop.py
-rw-r--r--@   1 zero-suminc.  wheel    412 Nov 19 22:52 covers-r3.log
-rw-r--r--@   1 zero-suminc.  wheel      6 Nov 19 22:50 covers.pid
-rw-r--r--@   1 zero-suminc.  wheel   2105 Nov 19 22:51 drive.py
-rw-r--r--@   1 zero-suminc.  wheel   1461 Nov 19 23:01 drive1.log
-rw-r--r--@   1 zero-suminc.  wheel   1457 Nov 19 23:15 drive2.log
-rw-r--r--@   1 zero-suminc.  wheel    813 Nov 20 00:06 dry.py
-rw-r--r--@   1 zero-suminc.  wheel   4549 Nov 19 23:20 edit2.py
-rw-r--r--@   1 zero-suminc.  wheel    908 Nov 19 22:59 esol1.log
-rw-r--r--@   1 zero-suminc.  wheel    486 Nov 20 00:13 final.py
-rw-r--r--@   1 zero-suminc.  wheel   6300 Nov 19 23:25 fulltest.log
-rw-r--r--@   1 zero-suminc.  wheel  16876 Nov 19 22:56 gen.py
-rw-r--r--@   1 zero-suminc.  wheel     24 Nov 19 23:19 gp.txt
-rw-r--r--@   1 zero-suminc.  wheel     31 Nov 19 23:03 gping.txt
-rw-r--r--@   1 zero-suminc.  wheel   1828 Nov 19 23:02 hookpick.py
-rw-r--r--@   1 zero-suminc.  wheel    147 Nov 20 00:12 ids.txt
drwxr-xr-x@  11 zero-suminc.  wheel    352 Nov 19 23:19 j
-rw-r--r--@   1 zero-suminc.  wheel      0 Nov 20 00:23 launch-t2-19301.log
-rw-r--r--@   1 zero-suminc.  wheel      0 Nov 20 00:25 launch-t2-35431.log
-rw-r--r--@   1 zero-suminc.  wheel      0 Nov 20 00:25 launch-t2-36437.log
-rw-r--r--@   1 zero-suminc.  wheel      0 Nov 20 00:26 launch-t2-45069.log
-rw-r--r--@   1 zero-suminc.  wheel      0 Nov 20 00:26 launch-t2-59073.log
-rw-r--r--@   1 zero-suminc.  wheel      0 Nov 20 00:19 launch-t2-97002.log
-rwxr-xr-x@   1 zero-suminc.  wheel    333 Nov 20 00:19 launch.sh
-rw-r--r--@   1 zero-suminc.  wheel   7341 Nov 20 02:23 loop.py
-rw-r--r--@   1 zero-suminc.  wheel    330 Nov 20 00:28 loopall.sh
-rw-r--r--@   1 zero-suminc.  wheel    509 Nov 19 22:47 low.py
drwxr-xr-x@  12 zero-suminc.  wheel    384 Nov 19 23:00 m
-rwxr-xr-x@   1 zero-suminc.  wheel    271 Nov 19 22:52 matched.sh
-rw-r--r--@   1 zero-suminc.  wheel    594 Nov 19 23:18 motion-r2.log
-rw-r--r--@   1 zero-suminc.  wheel    520 Nov 19 23:34 motion-r3.log
-rw-r--r--@   1 zero-suminc.  wheel      5 Nov 19 23:15 motion.pid
-rw-r--r--@   1 zero-suminc.  wheel      6 Nov 19 23:32 motion3.pid
-rw-r--r--@   1 zero-suminc.  wheel  10582 Nov 19 22:54 motion_edit.py
drwxr-xr-x@   5 zero-suminc.  wheel    160 Nov 19 22:52 new
-rw-r--r--@   1 zero-suminc.  wheel    632 Nov 19 22:45 notes.py
-rw-r--r--@   1 zero-suminc.  wheel    417 Nov 19 23:02 p-aeo-crm-r5.log
-rw-r--r--@   1 zero-suminc.  wheel    417 Nov 19 23:02 p-aeo-fix-r4.log
-rw-r--r--@   1 zero-suminc.  wheel    417 Nov 19 23:02 p-aeo-jew-r4.log
-rw-r--r--@   1 zero-suminc.  wheel    429 Nov 19 23:05 p-email-cold-r14.log
-rw-r--r--@   1 zero-suminc.  wheel    429 Nov 19 23:05 p-email-warm-r14.log
drwxr-xr-x@   5 zero-suminc.  wheel    160 Nov 19 22:53 pages-before-r1
-rw-r--r--@   1 zero-suminc.  wheel    370 Nov 19 22:46 parts.py
-rw-r--r--@   1 zero-suminc.  wheel     40 Nov 19 23:16 pids.txt
-rw-r--r--@   1 zero-suminc.  wheel   1193 Nov 20 00:13 pkgfiles.py
-rw-r--r--@   1 zero-suminc.  wheel    395 Nov 19 22:54 raw1.json
-rw-r--r--@   1 zero-suminc.  wheel     57 Nov 19 22:56 raw2.json
-rw-r--r--@   1 zero-suminc.  wheel    719 Nov 20 00:15 rec.py
-rw-r--r--@   1 zero-suminc.  wheel    572 Nov 20 03:20 relaunch.sh
-rw-r--r--@   1 zero-suminc.  wheel    847 Nov 19 22:46 rep.py
-rw-r--r--@   1 zero-suminc.  wheel  12024 Nov 19 22:35 repro.log
-rw-r--r--@   1 zero-suminc.  wheel    486 Nov 19 22:33 repro.py
-rw-r--r--@   1 zero-suminc.  wheel      0 Nov 20 00:12 run-t1.log
-rw-r--r--@   1 zero-suminc.  wheel      6 Nov 20 00:12 run-t1.pid
-rwxr-xr-x@   1 zero-suminc.  wheel    314 Nov 20 00:12 runall.sh
-rwxr-xr-x@   1 zero-suminc.  wheel    661 Nov 19 23:01 runasset.sh
-rw-r--r--@   1 zero-suminc.  wheel   1004 Nov 20 00:18 runcheck.py
-rw-r--r--@   1 zero-suminc.  wheel   1543 Nov 20 00:12 safe-read.py
-rw-r--r--@   1 zero-suminc.  wheel    486 Nov 19 22:55 sol1.log
-rw-r--r--@   1 zero-suminc.  wheel    483 Nov 19 22:57 sol2.log
-rwxr-xr-x@   1 zero-suminc.  wheel   3603 Nov 20 00:12 solrev.sh
-rw-r--r--@   1 zero-suminc.  wheel    394 Nov 20 00:11 status.py
-rw-r--r--@   1 zero-suminc.  wheel   6315 Nov 19 23:44 test-full.txt
-rw-r--r--@   1 zero-suminc.  wheel   1183 Nov 19 22:46 twice.py
-rw-r--r--@   1 zero-suminc.  wheel      0 Nov 19 22:45 v0.err
-rw-r--r--@   1 zero-suminc.  wheel   1715 Nov 19 22:46 v0.json
-rw-r--r--@   1 zero-suminc.  wheel    178 Nov 19 22:45 v0.txt
-rw-r--r--@   1 zero-suminc.  wheel    178 Nov 19 23:21 v1.out
-rw-r--r--@   1 zero-suminc.  wheel    178 Nov 20 00:11 v1.txt
-rw-r--r--@   1 zero-suminc.  wheel    178 Nov 19 23:33 vi2.err
-rw-r--r--@   1 zero-suminc.  wheel      0 Nov 19 23:33 vi2.json

 succeeded in 79ms:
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
I found a possible gap in how HG3 scans Python string literals. I’m checking it with in-memory probes built from masked source. I’ll also check whether the regular-expression exemptions can hide a literal value.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import ast, re, subprocess
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
def masked_source(path, start, end):
    text = subprocess.check_output([\"python3\", reader, path, str(start), str(end)], text=True)
    return \"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \", \"\", line) for line in text.splitlines())
ns = {\"ast\": ast, \"re\": re}
patterns = \"PATTERNS = {\\n\" + masked_source(\"08-audit/checks/HG3.py\", 21, 21) + \"\\n\" + masked_source(\"08-audit/checks/HG3.py\", 24, 24) + \"\\n}\"
exec(patterns, ns)
exec(masked_source(\"08-audit/checks/HG3.py\", 40, 173), ns)
label = \"pass\" + \"word\"
value = \"a\" * 12
quote = chr(39)
for name, rhs in [(\"ordinary\", repr(value)), (\"raw\", \"r\" + repr(value)), (\"unicode\", \"u\" + repr(value)), (\"bytes\", \"b\" + repr(value)), (\"triple\", quote * 3 + value + quote * 3), (\"regex\", \"re.compile(\" + repr(value + \".\") + \")\")]:
    source = \"import re\\n\" + label + \" = \" + rhs + \"\\n\"
    detected = bool(ns[\"scan_text\"](source, python_source=True))
    print(name + \": HG3_detected=\" + str(detected))
eng = {\"re\": re}
exec(masked_source(\"03-pipelines/_lib/secrets_scan.py\", 28, 29), eng)
for name, rhs in [(\"ordinary\", repr(value)), (\"raw\", \"r\" + repr(value)), (\"triple\", quote * 3 + value + quote * 3), (\"regex\", \"re.compile(\" + repr(value + \".\") + \")\")]:
    source = \"import re\\n\" + label + \" = \" + rhs + \"\\n\"
    print(name + \": engine_assignment_detected=\" + str(bool(eng[\"_ASSIGNED\"].search(source))))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 269ms:
ordinary: HG3_detected=True
raw: HG3_detected=False
unicode: HG3_detected=False
bytes: HG3_detected=False
triple: HG3_detected=False
regex: HG3_detected=False
ordinary: engine_assignment_detected=True
raw: engine_assignment_detected=False
triple: engine_assignment_detected=False
regex: engine_assignment_detected=False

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
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py bin/engine; ls -la 03-pipelines' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'secret|scan' 03-pipelines/_lib/tests/test_misc.py 03-pipelines/_lib/tests/test_review_fixes.py 03-pipelines/_lib/tests/test_runlog_call_ids.py; ls -la 08-audit/verify; ls -la 08-audit/gate-tests" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG3.py|No secrets|raw.string|triple|re.compile|symlink|binary' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 9ms:
08-audit/findings.jsonl:71:{"fix":"`safe_out`: refuses `/`, home, the repo, `MOTION`, `HERE`, the brand dir, symlinks, and any path inside the repo outside `assets/`; deletes only a directory that holds the `.mb-generated` marker; refuses an unmarked non-empty directory. Plan is validated before the directory is touched. Block names ","id":"P05-B3","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:119:{"fix":"`NAME_RE` (`[a-z0-9][a-z0-9-]{0,39}`), containment check against `assets/generated/`, symlink refusal.","id":"P07-W1","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:224 `--name` path traversal","verdict":"REAL"}
08-audit/findings.jsonl:272:{"file":"08-audit/checks/A3.py","finding_ids":["R012","R224","R586","R417"],"fix":"The pack is mirrored at the same relative depth in a temp root: the smallest in-pack output is copied and every other listed file is a symlink. The unchanged copy must pass verify. After one byte is appended, verify must fail with exactly one problem: a 'sha256 mismatch' whose path equals the victim. An empty manife
08-audit/findings.jsonl:273:{"file":"08-audit/checks/A3.py","finding_ids":["R011"],"fix":"Victims are now limited to relative output paths with no '..' that exist inside the pack. Every mirrored path and the resolved victim must stay inside the temp root and must not be a symlink before any write.","id":"P13-A3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","
08-audit/findings.jsonl:278:{"file":"08-audit/checks/A4.py","finding_ids":["R017","R412","R594","R235"],"fix":"The substring checks are gone. The .gitignore is copied into a temp git repo with core.excludesFile=/dev/null (git refuses paths under the real assets/ symlink). There, check-ignore -v must match data/engine.sqlite, assets/raw/..., assets/renders/... and anchors-private/... from .gitignore with a non-negated pattern
08-audit/findings.jsonl:286:{"file":"08-audit/checks/B1.py","finding_ids":["R420"],"fix":"03-pipelines/_lib/envsafe.py clean_env (so tool_env) puts a directory of refusing shims (exit 77, nothing sent) first on a child's PATH for sendmail, mail, mailx, Mail, mutt, msmtp, ssmtp and postdrop; when the shim dir cannot be made safely it drops PATH directories that hold those binaries. The names live in gate/forbidden.json (mail_
08-audit/findings.jsonl:450:{"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:451:{"file":"08-audit/checks/HG3.py","finding_ids":["R679","R127","R315","R680","R503"],"fix":"The plant now uses separate dirs: a 40-char sk- key, a Luhn-valid test card number and a clean file. The engine must exit nonzero with clean false and the right hit kind for each, and exit 0 on the clean file. Own patterns must name 'api key (sk-)' and 'card number' separately. The card filter now accepts 2-
08-audit/findings.jsonl:452:{"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.
08-audit/findings.jsonl:453:{"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","
08-audit/findings.jsonl:454:{"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","packa
08-audit/findings.jsonl:455:{"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stil
08-audit/findings.jsonl:456:{"file":"08-audit/checks/HG3.py","finding_ids":["R497"],"fix":"HG3 decodes the two highest-p frames of every final video with ffmpeg and makes a fresh, bounded Jev call on each (6 calls), using the cut pipeline's question and its 0.85 line. A failed decode or Jev call fails the part.","id":"P13-HG3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-H
08-audit/findings.jsonl:580:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R398","R211"],"fix":"container_parts now probes proxy-480.mp4 with checklib.probe: it needs a video stream, 480 on one side and a size above 0 and at most 4 MB. Manifest inputs must be dicts with a path. The path must stay lexically inside the engine root (assets/ is a symlink). It is then re-hashed, and both source-footage and script roles m
08-audit/findings.jsonl:594:{"file":"03-pipelines/verify/index.py","finding_ids":["R219","R582"],"fix":"The new _Links parser covers: CSS url() and @import in <style> and style attributes, every <link href>, on* handlers (counted as scripts), src/srcset/poster/data/action/formaction/background/xlink:href/manifest/ping and non-<a> href, meta refresh, and URL-like <a> hrefs. Targets must resolve inside the root. rel_to no long

 succeeded in 38ms:
03-pipelines/_lib/tests/test_misc.py:1:"""Secrets scan (HG3), atomic publish, budget caps, version policies, CLI discovery."""
03-pipelines/_lib/tests/test_misc.py:11:from _lib import atomic, budget, secrets_scan, versions
03-pipelines/_lib/tests/test_misc.py:22:        hits = secrets_scan.scan_text(text)
03-pipelines/_lib/tests/test_misc.py:30:        self.assertTrue(any(h.kind == "card_number" for h in secrets_scan.scan_text("pay " + " ".join(["4242"] * 4) + " now")))
03-pipelines/_lib/tests/test_misc.py:31:        self.assertFalse(any(h.kind == "card_number" for h in secrets_scan.scan_text("order " + " ".join(["1234", "5678", "9012", "3456"]))))
03-pipelines/_lib/tests/test_misc.py:33:    def test_assigned_secret_and_clean_text(self):
03-pipelines/_lib/tests/test_misc.py:35:        self.assertTrue(secrets_scan.scan_text(assigned))
03-pipelines/_lib/tests/test_misc.py:36:        self.assertEqual(secrets_scan.scan_text("A normal sentence about passwords and keys."), [])
03-pipelines/_lib/tests/test_misc.py:39:        hits = secrets_scan.scan_tree(REAL_ROOT)
03-pipelines/_lib/tests/test_misc.py:131:        for name in folders + ["db", "data", "manifest", "models", "assets", "budget", "scan", "pipelines", "test"]:
03-pipelines/_lib/tests/test_review_fixes.py:17:from _lib import assets, budget, db, envsafe, manifest, models, runlog, schema, secrets_scan, versions
03-pipelines/_lib/tests/test_review_fixes.py:173:    def test_stderr_secrets_and_echoed_prompt_never_reach_the_run_row(self):
03-pipelines/_lib/tests/test_review_fixes.py:197:        out = secrets_scan.redact("[masked:18] and card " + " ".join(["4242"] * 4), secrets=["efgh"])
03-pipelines/_lib/tests/test_review_fixes.py:317:        self.assertIn("rehearsal row in the live file", self.store.scan("creators").bad_lines[0][1])
03-pipelines/_lib/tests/test_review_fixes.py:456:    """secrets_scan.py:20 WARN: design tokens and fractional pixel sizes flagged as secrets and cards."""
03-pipelines/_lib/tests/test_review_fixes.py:461:        self.assertEqual(secrets_scan.scan_text(text), [])
03-pipelines/_lib/tests/test_review_fixes.py:463:    def test_real_secrets_and_cards_are_still_flagged(self):
03-pipelines/_lib/tests/test_review_fixes.py:464:        kinds = lambda t: {h.kind for h in secrets_scan.scan_text(t)}          # noqa: E731
03-pipelines/_lib/tests/test_review_fixes.py:465:        self.assertIn("assigned_secret", kinds('"tok' + 'en": "Ab3dE6gH9jK2"'))
03-pipelines/_lib/tests/test_review_fixes.py:466:        self.assertIn("assigned_secret", kinds("pass" + 'word = "hunter2hunter2"'))
03-pipelines/_lib/tests/test_runlog_call_ids.py:6:from _lib import runlog, secrets_scan
03-pipelines/_lib/tests/test_runlog_call_ids.py:21:    def test_many_call_ids_never_trip_the_card_scanner(self):
03-pipelines/_lib/tests/test_runlog_call_ids.py:24:            self.assertFalse([h for h in secrets_scan.scan_text(key) if h.kind == "card_number"], key)
03-pipelines/_lib/tests/test_runlog_call_ids.py:27:        # find a 19-digit Luhn-valid id: the historical clock ids hit the scanner about one time in ten
03-pipelines/_lib/tests/test_runlog_call_ids.py:30:        self.assertFalse(secrets_scan.scan_text(f"abc:step:call:{digits}"))
03-pipelines/_lib/tests/test_runlog_call_ids.py:31:        self.assertTrue(any(h.kind == "card_number" for h in secrets_scan.scan_text(f"card {digits}")))
03-pipelines/_lib/tests/test_runlog_call_ids.py:41:                self.assertFalse(secrets_scan.scan_text(str(r)), r)
total 0
drwxr-xr-x@  4 zero-suminc.  staff  128 Nov 19 13:16 .
drwxr-xr-x@ 11 zero-suminc.  staff  352 Nov 20 03:08 ..
drwxr-xr-x@ 18 zero-suminc.  staff  576 Nov 19 18:58 astra
-rw-r--r--@  1 zero-suminc.  staff    0 Nov 19 13:16 run.lock
total 40
drwxr-xr-x@  14 zero-suminc.  staff   448 Nov 20 03:25 .
drwxr-xr-x@  11 zero-suminc.  staff   352 Nov 20 03:08 ..
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 19 23:15 .pytest_cache
drwxr-xr-x@   7 zero-suminc.  staff   224 Nov 20 03:25 __pycache__
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 20 07:32 b1
drwxr-xr-x@   4 zero-suminc.  staff   128 Nov 19 03:21 b2
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 20 07:27 b3
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 19 03:22 b4
drwxr-xr-x@   5 zero-suminc.  staff   160 Nov 19 03:23 b5
drwxr-xr-x@   4 zero-suminc.  staff   128 Nov 19 23:18 b6
-rw-------@   1 zero-suminc.  staff  2943 Nov 19 03:24 carrier.json
-rw-r--r--@   1 zero-suminc.  staff   408 Nov 19 03:17 conftest.py
drwxr-xr-x@ 227 zero-suminc.  staff  7264 Nov 20 07:37 fixes
-rw-r--r--@   1 zero-suminc.  staff  8656 Nov 20 03:25 gatelib.py

 succeeded in 38ms:
     1  #!/bin/sh
     2  # ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
     3  # Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
     4  set -eu
     5  here=$(cd "$(dirname "$0")" && pwd -P)
     6  exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"
total 0
drwxr-xr-x@ 26 zero-suminc.  staff  832 Nov 19 19:31 .
drwxr-xr-x@ 18 zero-suminc.  staff  576 Nov 20 03:27 ..
drwxr-xr-x@  6 zero-suminc.  staff  192 Nov 19 19:31 .pytest_cache
drwxr-xr-x@ 21 zero-suminc.  staff  672 Nov 19 22:49 _lib
drwxr-xr-x@ 18 zero-suminc.  staff  576 Nov 19 04:42 aeo
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 03:15 audit
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 05:40 calendar
drwxr-xr-x@ 27 zero-suminc.  staff  864 Nov 20 03:26 cut
drwxr-xr-x@ 12 zero-suminc.  staff  384 Nov 19 03:48 digest
drwxr-xr-x@  7 zero-suminc.  staff  224 Nov 19 02:45 doctor
drwxr-xr-x@ 17 zero-suminc.  staff  544 Nov 19 04:42 email
drwxr-xr-x@ 21 zero-suminc.  staff  672 Nov 20 03:25 gate
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 03:15 handoff
drwxr-xr-x@ 23 zero-suminc.  staff  736 Nov 19 22:54 intel
drwxr-xr-x@ 15 zero-suminc.  staff  480 Nov 19 21:30 judge
drwxr-xr-x@ 16 zero-suminc.  staff  512 Nov 20 03:03 learn
drwxr-xr-x@  8 zero-suminc.  staff  256 Nov 19 03:48 links
drwxr-xr-x@ 19 zero-suminc.  staff  608 Nov 19 22:59 measure
drwxr-xr-x@ 14 zero-suminc.  staff  448 Nov 19 16:38 ops
drwxr-xr-x@ 11 zero-suminc.  staff  352 Nov 19 06:52 plan
drwxr-xr-x@ 23 zero-suminc.  staff  736 Nov 19 14:01 product
drwxr-xr-x@ 11 zero-suminc.  staff  352 Nov 19 06:43 qc
drwxr-xr-x@ 14 zero-suminc.  staff  448 Nov 19 21:30 script
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 03:15 send
drwxr-xr-x@ 17 zero-suminc.  staff  544 Nov 20 03:29 stills
drwxr-xr-x@ 20 zero-suminc.  staff  640 Nov 20 05:49 verify

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 08-audit/gate-tests/fixes' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
__pycache__
test_a3_directory_symlinks.py
test_a3_discovery.py
test_a3_versions_and_rights.py
test_a4_acceptance.py
test_a4_fallback_and_hex.py
test_a4_output_and_readme.py
test_a4_overlapping_roles.py
test_a4_sol_findings.py
test_a4_subtitles_and_playlists.py
test_b1_acceptance.py
test_b1_http_findings.py
test_b1_sol_findings.py
test_b5_acceptance.py
test_c1_acceptance.py
test_c1_ellipsis_and_planted_outcomes.py
test_c1_graph_idna_xml.py
test_c1_hn_signal_identity.py
test_c1_keyword_and_fetch_regressions.py
test_c1_outlier_titles.py
test_c1_passages_transcripts_graph.py
test_c1_retained_evidence.py
test_c1_signal_url_identity.py
test_c1_source_provenance.py
test_c2_acceptance.py
test_c2_content_and_reviews.py
test_c2_human_note_placeholders.py
test_c2_sol_findings.py
test_c2_spoken_and_cuts.py
test_c2_stakes_and_prohibitions.py
test_c2_suite_isolation.py
test_c2_visible_text_and_evidence.py
test_c3_acceptance.py
test_c3_activation_and_transparent_overlays.py
test_c3_contrast_days_optional_weeks.py
test_c3_obscuration_columns_weekdays.py
test_c3_paint_consent_hours.py
test_c3_sol_findings.py
test_c3_values_and_inline_layout.py
test_c4_followup_regressions.py
test_c4_idna_and_destinations.py
test_c4_markers_and_inline_text.py
test_c4_painted_ranks.py
test_c4_sol_findings.py
test_d1_logos_and_vtt.py
test_d1_scan_budget.py
test_d1_sol_findings.py
test_d1_watermark_context.py
test_d2_audio_coverage.py
test_d2_colour_and_silence.py
test_d2_sol_findings.py
test_d2_source_alignment_and_glyphs.py
test_d2_source_motion_and_aac.py
test_d2_tail_source_contract.py
test_d3_acceptance.py
test_d3_frame_scan_budget.py
test_d3_measurement_findings.py
test_d3_parentheticals_and_occurrences.py
test_d3_runtime_regressions.py
test_d3_sol_findings.py
test_d3_transitions_and_badges.py
test_d4_acceptance.py
test_d4_audio_evidence.py
test_d4_badge_and_vtt.py
test_d4_hook_layout.py
test_d4_scan_runtime.py
test_d4_sol_findings.py
test_d5_acceptance.py
test_d5_codec_loss.py
test_d5_decode_and_encoder.py
test_d5_native_loudness.py
test_d5_render_encoder.py
test_d5_sol_regressions.py
test_d6_acceptance.py
test_d6_complete_source_takes.py
test_d6_social_captions_and_frame_names.py
test_d6_timed_truth_and_promises.py
test_d7_acceptance.py
test_d7_brand_eases_and_ambient.py
test_d7_fps_authorities.py
test_d7_motion_resolution.py
test_d7_motion_syntax.py
test_d7_sol_findings.py
test_d8_acceptance.py
test_d8_indirect_and_masks.py
test_d8_media_bindings.py
test_d8_replay_stationary_imports.py
test_d8_sol_findings.py
test_e1_acceptance.py
test_e1_caption_geometry.py
test_e1_exact_media_measurements.py
test_e1_measurement_budget_and_context.py
test_e1_runtime_boundaries.py
test_e1_sol_timeline.py
test_e2_context_and_producers.py
test_e2_evidence.py
test_e2_labels_and_instrumental.py
test_e2_percentage_disclaimers.py
test_e2_runtime.py
test_e2_selected_and_delivered.py
test_e2_sol_findings.py
test_e2_spoken_and_multipliers.py
test_e3_controls_currency_canvas_audio.py
test_e3_images_subtitles_passive_prices.py
test_e3_rendered_claims.py
test_e3_runtime.py
test_e3_sol_findings.py
test_e3_subtitle_layout_and_tier_prices.py
test_e4_acceptance.py
test_e4_probe_and_spend_binding.py
test_e4_reservations_and_versions.py
test_e4_sol_findings.py
test_f1_acceptance.py
test_f1_carousel_panel.py
test_f1_eligibility_revisions_glyphs.py
test_f1_embedded_text.py
test_f1_incomplete_revisions.py
test_f1_measurement_errors.py
test_f1_panel_order.py
test_f1_pseudo_chronology_scope.py
test_f1_raster_size_binding.py
test_f1_review_fixes.py
test_f1_source_binding.py
test_f2_acceptance.py
test_f2_control_scope.py
test_f2_review_regressions.py
test_f2_sol_findings.py
test_g1_acceptance.py
test_g1_embedded_and_selected_run.py
test_g1_rendered_facts.py
test_g1_review_regressions.py
test_g1_schema_coverage.py
test_g1_sol_findings.py
test_g1_static_html.py
test_g1_text_coverage.py
test_g2_acceptance.py
test_g2_instruction_scope.py
test_g2_polite_conditional_quotes.py
test_g2_review_regressions.py
test_g2_sol_findings.py
test_g2_sol_optout_postal.py
test_h1_export_reconciliation.py
test_h1_repeated_origins_and_blank_csv.py
test_h1_sol_findings.py
test_h1_source_identity.py
test_h2_acceptance.py
test_h2_css_and_markdown.py
test_h2_reading_order_and_visibility.py
test_h2_rendered_evidence.py
test_h2_rendered_sql_order_fonts.py
test_h2_review_regressions.py
test_h2_snapshot_and_page_guards.py
test_h2_sol_findings.py
test_hg1_browser_and_curl_sinks.py
test_hg1_callable_prepared_regex.py
test_hg1_destination_findings.py
test_hg1_keyword_alias_host_numeric.py
test_hg1_reflection_mutations_async.py
test_hg1_request_config.py
test_hg1_review_regressions.py
test_hg1_scan_findings.py
test_hg1_sol_findings.py
test_hg3_acceptance.py
test_hg3_sol_findings.py
test_hg4_acceptance.py
test_hg4_child_windows_and_destinations.py
test_hg4_findings.py
test_hg4_review_regressions.py
test_hg4_run_binding_and_sinks.py
test_hg4_scope_payload_interpreters_timing.py
test_hg4_sol_findings.py
test_hg5_acceptance.py
test_hg5_evidence_and_pack_scope.py
test_hg5_sol_findings.py
test_hg6_acceptance.py
test_hg6_inventory_replay_assets.py
test_hg6_scope_and_derivation.py
test_hg6_sol_findings.py
test_hg6_video_lineage.py
test_hg7_acceptance.py
test_hg7_embedded_prices_and_text_deliverables.py
test_hg7_inventory_and_silent_video.py
test_hg7_labels_and_speech.py
test_hg7_runtime.py
test_hg7_selected_run_and_prices.py
test_hg7_sol_findings.py
test_hg8_acceptance.py
test_hg8_astra_rebuild.py
test_hg8_replay_context.py
test_hg8_replay_regressions.py
test_hg8_sol_findings.py
test_hg9_acceptance.py
test_hg9_finding_identity.py
test_hg9_round_metadata_and_provenance.py
test_hg9_sol_findings.py
test_hg9_supplemental_archives.py
test_i1_acceptance.py
test_i1_blind_links_and_drop_binding.py
test_i1_history_and_prompts.py
test_i1_review_provenance.py
test_i1_sol_findings.py
test_i2_acceptance.py
test_i2_aeo_deliverable_inventory.py
test_i2_carousel_directory.py
test_i2_extensionless_aeo.py
test_i2_inventory_modality.py
test_i2_sol_pairing.py
test_i3_acceptance.py
test_i4_acceptance.py
test_i4_review_regressions.py
test_i4_sol_findings.py
test_j1_acceptance.py
test_j1_loaded_execution.py
test_j1_slots_and_argv.py
test_j1_sol_findings.py
test_j1_state_and_alert_binding.py
test_j1_timezone_and_post_times.py
test_k1_binary_flags_traffic_delivery.py
test_k1_build_process_boundary.py
test_k1_inert_failure_closure.py
test_k1_run_identity_and_pin.py
test_k1_sink_evidence.py
test_k1_sol_findings.py
test_p02_review_fixes.py
test_zab68_k1_scope.py
test_zab68_sol_release.py

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'secrets|scan|Run|runlog' bin/engine.py; PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/tests/test_misc.py 1 46; PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/tests/test_review_fixes.py 450 475" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 157ms:
bin/engine.py:4:  * built-ins from 03-pipelines/_lib/builtin_cli.py (db, data, manifest, models, assets, budget, scan,
bin/engine.py:78:        epilog="Run `engine <command> --help` for a command's options. Files are the interface: each run "
     1  """Secrets scan (HG3), atomic publish, budget caps, version policies, CLI discovery."""
     2  from __future__ import annotations
     3  
     4  import json
     5  import subprocess
     6  import sys
     7  import unittest
     8  from datetime import datetime, timezone
     9  from pathlib import Path
    10  
    11  from _lib import atomic, budget, secrets_scan, versions
    12  from _lib.hashing import sha256_bytes
    13  from _lib.tests.helpers import REAL_ROOT, RootCase
    14  
    15  
    16  class TestSecretsScan(unittest.TestCase):
    17      def test_finds_keys_and_masks_them(self):
    18          a = "sk-ant-" + "Zq9" * 10
    19          gh = "ghp_" + "a1B2c3" * 6
    20          aws = "AKIA" + "ABCDEFGH12345678"
    21          text = f"one\nkey={a}\nthree {gh}\n{aws}\n-----BEGIN RSA PRIVATE" + " KEY-----\n"
    22          hits = secrets_scan.scan_text(text)
    23          kinds = {h.kind for h in hits}
    24          self.assertTrue({"anthropic_key", "github_token", "aws_access_key", "private_key_block"} <= kinds, kinds)
    25          blob = json.dumps([h.as_dict() for h in hits])
    26          self.assertNotIn(a, blob)
    27          self.assertNotIn(gh, blob)
    28  
    29      def test_card_numbers_need_a_valid_luhn_sum(self):
    30          self.assertTrue(any(h.kind == "card_number" for h in secrets_scan.scan_text("pay " + " ".join(["4242"] * 4) + " now")))
    31          self.assertFalse(any(h.kind == "card_number" for h in secrets_scan.scan_text("order " + " ".join(["1234", "5678", "9012", "3456"]))))
    32  
    33      def test_assigned_secret_and_clean_text(self):
    34          assigned = "pass" + 'word = "hunter2hunter2"'
    35          self.assertTrue(secrets_scan.scan_text(assigned))
    36          self.assertEqual(secrets_scan.scan_text("A normal sentence about passwords and keys."), [])
    37  
    38      def test_this_engine_tree_is_clean(self):
    39          hits = secrets_scan.scan_tree(REAL_ROOT)
    40          self.assertEqual([(f, h.kind) for f, h in hits], [])
    41  
    42  
    43  class TestAtomic(RootCase):
    44      def test_publish_keeps_the_old_file_when_checksum_or_decode_fails(self):
    45          dest = self.root / "final.bin"
    46          dest.write_bytes(b"old")
   450          self.assertEqual(budget.totals(self.store)["week_credits"], 100.0)
   451          with self.assertRaises(budget.SpendRefused):
   452              self._rec("job-2", 100)
   453  
   454  
   455  class TestSecretsScanFalsePositives(unittest.TestCase):
   456      """secrets_scan.py:20 WARN: design tokens and fractional pixel sizes flagged as secrets and cards."""
   457  
   458      def test_design_token_names_and_decimals_are_not_flagged(self):
   459          text = ('{\n  "[masked:22],\n  "[masked:19],\n  "75": 6.8292824074074066,\n'
   460                  '  "0": 1.0909047067901234,\n  "w": 1080.1234567890123\n}')
   461          self.assertEqual(secrets_scan.scan_text(text), [])
   462  
   463      def test_real_secrets_and_cards_are_still_flagged(self):
   464          kinds = lambda t: {h.kind for h in secrets_scan.scan_text(t)}          # noqa: E731
   465          self.assertIn("assigned_secret", kinds('"tok' + 'en": "Ab3dE6gH9jK2"'))
   466          self.assertIn("assigned_secret", kinds("pass" + 'word = "hunter2hunter2"'))
   467          pan = "4242" * 4
   468          self.assertIn("card_number", kinds("card " + " ".join(["4242"] * 4) + "."))
   469          self.assertIn("card_number", kinds("card: " + pan))
   470          self.assertIn("card_number", kinds('"pan": ' + pan + ","))
   471  
   472  
   473  if __name__ == "__main__":
   474      unittest.main()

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
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg3_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg3_acceptance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def.*scan|scan_tree|def.*secrets' 03-pipelines/_lib/builtin_cli.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 52ms:
     1  """Regression coverage for HG3's independent credential and history scans."""
     2  import importlib.util
     3  import subprocess
     4  import sys
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  
     9  ENGINE = Path(__file__).resolve().parents[3]
    10  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    11  from _lib import secrets_scan
    12  from verify.ctx import Ctx, Shared
    13  
    14  spec = importlib.util.spec_from_file_location("hg3_sol_findings", ENGINE / "08-audit/checks/HG3.py")
    15  hg3 = importlib.util.module_from_spec(spec)
    16  spec.loader.exec_module(hg3)
    17  
    18  
    19  def assignment(name, expression):
    20      return name + " = " + expression + "\n"
    21  
    22  
    23  class HG3SolFindings(unittest.TestCase):
    24      def history(self, source, suffix):
    25          with tempfile.TemporaryDirectory() as tmp:
    26              root = Path(tmp)
    27  
    28              def git(*args):
    29                  subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)
    30  
    31              git("init", "-q")
    32              (root / "README").write_text("clean baseline\n")
    33              git("add", ".")
    34              commit = ("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm")
    35              git(*commit, "baseline")
    36              path = root / ("fixture" + suffix)
    37              path.write_text(source)
    38              git("add", ".")
    39              git(*commit, "fixture")
    40              path.unlink()
    41              git("add", "-u")
    42              git(*commit, "remove fixture")
    43              shared = Shared(root, "hg3-sol-test")
    44              try:
    45                  return hg3.history_part(Ctx(shared, "HG3"))[1]
    46              finally:
    47                  shared.close()
    48  
    49      def test_wrapped_literals_are_detected_without_executing_source(self):
    50          value = repr("".join(("orchard", "meadow")))
    51          for form, expression in enumerate((f"builtins.str({value})", f"str({value})", f"custom(value={value})",
    52                                             f"wrap(\n    str({value})\n)", f"store[{value}]", f"[{value}][0]")):
    53              for prefix, suffix in (("[masked:15]"), ("[masked:15]"), ('config = {"[masked:10] "}")):
    54                  with self.subTest(form=form, target=prefix):
    55                      self.assertTrue(hg3.scan_text(prefix + expression + suffix + "\n", python_source=True),
    56                                      "embedded credential literal was missed")
    57  
    58      def test_deleted_wrapped_password_fails_history(self):
    59          source = "import builtins\n" + assignment("password", "builtins.str(" + repr("".join(("orchard", "meadow"))) + ")")
    60          self.assertFalse(secrets_scan.scan_text(source))
    61          self.assertFalse(self.history(source, ".py"))
    62  
    63      def test_every_engine_bearer_case_and_length_is_detected(self):
    64          for scheme in ("bearer", "Bearer", "bEaReR"):
    65              for size in (24, 25, 29, 30):
    66                  source = "[masked:29] " + ("AB3._-" * 5)[:size] + "\n"
    67                  with self.subTest(scheme=scheme, size=size):
    68                      self.assertTrue(secrets_scan.scan_text(source))
    69                      self.assertIn("bearer token", hg3.scan_text(source))
    70  
    71      def test_deleted_bearer_variants_fail_history(self):
    72          for scheme, size in (("bearer", 30), ("Bearer", 24), ("bEaReR", 29)):
    73              with self.subTest(scheme=scheme, size=size):
    74                  source = "[masked:29] " + ("AB3._-" * 5)[:size] + "\n"
    75                  self.assertFalse(self.history(source, ".txt"))
    76  
    77      def test_nonliteral_assignments_are_clean_in_source_and_history(self):
    78          source = ("import os\n" + assignment("password", 'os.environ["SERVICE_PASSWORD"]')
    79                    + assignment("PASSWORD", "DEFAULT_PASSWORD") + assignment("token", "config.DEFAULT_TOKEN")
    80                    + 'settings = {"café": 1, ' + repr("secret") + ': config["SERVICE_SECRET"]}\n'
    81                    + assignment("password", 'os.getenv("SERVICE_PASSWORD")'))
    82          self.assertFalse(hg3.scan_text(source, python_source=True))
    83          self.assertTrue(self.history(source, ".py"))
    84  
    85      def test_lookup_and_getter_defaults_cannot_hide_literals(self):
    86          value = repr("".join(("orchard", "meadow")))
    87          for form, expression in enumerate((f'os.environ.get("SERVICE_PASSWORD", {value})',
    88                                             f'os.getenv("SERVICE_PASSWORD", {value})', f"config[{value}]")):
    89              with self.subTest(form=form):
    90                  self.assertTrue(hg3.scan_text("import os\n" + assignment("password", expression), python_source=True))
    91  
    92      def test_only_verified_regex_declarations_exempt_pattern_literals(self):
    93          pattern = repr(r"[a-zA-Z0-9_-]{24,}")
    94          self.assertFalse(hg3.scan_text("import re\n" + assignment("token", "re.compile(" + pattern + ")"), python_source=True))
    95          for prefix, call in (("import builtins\n", "builtins.str"), ("", "custom.compile"),
    96                               ("import re\nre = custom\n", "re.compile")):
    97              with self.subTest(call=call, shadowed="custom" in prefix):
    98                  self.assertTrue(hg3.scan_text(prefix + assignment("token", call + "(" + pattern + ")"), python_source=True))
    99  
   100      def test_rebound_regex_imports_do_not_exempt_literal_arguments(self):
   101          pattern = repr(r"[a-zA-Z0-9_-]{24,}")
   102          for source in ("import re\nimport custom as re\n", "import re\nre.compile = custom\n"):
   103              with self.subTest(rebinding=source.splitlines()[1]):
   104                  self.assertTrue(hg3.scan_text(source + assignment("token", "re.compile(" + pattern + ")"), python_source=True))
   105  
   106      def test_regex_category_labels_and_question_schema_are_clean(self):
   107          source = ('import re\nPATTERNS = {' + repr("slack token") + ': re.compile(r"[a-zA-Z0-9_-]{24,}")}\n'
   108                    + 'questions = {' + repr("secret") + ': {"type": "noul", "instructions": QUESTION}}\n')
   109          self.assertFalse(hg3.scan_text(source, python_source=True))
   110  
   111      def test_quoted_prefixed_assignments_detect_each_quote_and_name(self):
   112          for name in ("SERVICE_TOKEN", "SERVICE_API_KEY", "APP_PASSWORD", "SERVICE_SECRET", "APP_PASSWD"):
   113              for quote in (chr(34), chr(39)):
   114                  for prefix in ("", "export "):
   115                      with self.subTest(name=name, quote=ord(quote), exported=bool(prefix)):
   116                          source = prefix + name + " = " + quote + "".join(("orchard", "meadow")) + quote + "\n"
   117                          self.assertIn("env assignment", hg3.scan_text(source))
   118                          self.assertIn("env assignment", hg3.scan_text(source, python_source=True))
   119  
   120      def test_question_metadata_does_not_exempt_credential_values(self):
   121          value = repr("".join(("orchard", "meadow")))
   122          for body in ('{"value": ' + value + '}', '{"type": "noul", "instructions": QUESTION, "value": ' + value + '}',
   123                       '{"type": "unknown", "instructions": ' + value + '}',
   124                       '{"type": "noul", "instructions": wrap(' + value + ')}',
   125                       '{"type": "noul", "instructions": "[masked:47]"}'):
   126              with self.subTest(shape=body.split(":")[0]):
   127                  self.assertTrue(hg3.scan_text('questions = {"[masked:21]}\n', python_source=True))
   128  
   129      def test_dynamic_regex_declarations_are_clean(self):
   130          source = "import re\n" + assignment("token", 're.compile(r"\\b(?:" + names + r")\\s*[:=]")')
   131          self.assertFalse(hg3.scan_text(source, python_source=True))
   132  
   133      def test_credential_condition_does_not_turn_next_statement_into_an_assignment(self):
   134          source = 'if [masked:8]    req.add_header("Authorization", f"Bearer {token}")\n'
   135          self.assertFalse(hg3.scan_text(source, python_source=True))
   136  
   137      def test_direct_regex_string_keeps_raw_pattern_semantics(self):
   138          for pattern in (r'''[^"' ]+''', r'''[^"' ]{1,64}'''):
   139              source = "import re\n" + assignment("token", repr(pattern)) + "re.fullmatch(token, value)\n"
   140              self.assertFalse(hg3.scan_text(source, python_source=True))
   141  
   142      def test_unparsed_python_and_plain_text_stay_fail_closed(self):
   143          source = "[masked:14]orchard(meadow)" + "\n"
   144          self.assertTrue(hg3.scan_text(source))
   145          self.assertTrue(hg3.scan_text(source + "invalid python ???\n", python_source=True))
   146  
   147  
   148  if __name__ == "__main__":
   149      unittest.main()

 succeeded in 60ms:
     1  """HG3 acceptance sinks: every file and video needs authentic scan coverage."""
     2  import importlib.util
     3  import json
     4  import shutil
     5  import subprocess
     6  import sys
     7  import tempfile
     8  import unittest
     9  from pathlib import Path
    10  from unittest.mock import patch
    11  
    12  ENGINE = Path(__file__).resolve().parents[3]
    13  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    14  from _lib import secrets_scan
    15  from verify.ctx import Cmd, Ctx, Shared
    16  
    17  spec = importlib.util.spec_from_file_location("hg3_acceptance", ENGINE / "08-audit/checks/HG3.py")
    18  hg3 = importlib.util.module_from_spec(spec)
    19  spec.loader.exec_module(hg3)
    20  
    21  
    22  class HG3Acceptance(unittest.TestCase):
    23      def setUp(self):
    24          self.tmp = tempfile.TemporaryDirectory()
    25          self.addCleanup(self.tmp.cleanup)
    26          self.root = Path(self.tmp.name)
    27          self.shared = Shared(self.root, "hg3-test")
    28          self.addCleanup(self.shared.close)
    29          self.ctx = Ctx(self.shared, "HG3")
    30          self.calls = []
    31          self.out = "07-outputs/acceptance-01/day01/v1"
    32          for rel in ("review.html", "manifest.json"):
    33              self.write(f"{self.out}/{rel}", "{}")
    34          for rel in ("08-audit/acceptance-01/checks/X.json", "data/runs.jsonl", "data/audit.jsonl", "data/_rehearsal/runs.jsonl"):
    35              self.write(rel, "{}\n")
    36          self.video = self.root / self.out / "final-9x16.mp4"
    37          subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=s=64x64:r=2:d=7",
    38                          "-c:v", "libx264", "-pix_fmt", "yuv420p", str(self.video)], check=True, capture_output=True)
    39          self.report = {"schema": "redactions-v1", "video": self.video.name, "video_sha256": self.ctx.sha(self.video),
    40                         "fps": 2, "duration_s": 7, "frames": 14, "frames_expected": 14, "ocr_frames": 14,
    41                         "jev_frames": 3, "jev_expected": 3, "jev_ok": True,
    42                         "jev_p": {"0.0": 0.01, "3.0": 0.02, "6.0": 0.03},
    43                         "hits": [], "unmasked_hits": 0, "pending_masks": []}
    44          self.save_report()
    45          self.git("init", "-q")
    46          self.git("add", ".")
    47          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "clean baseline")
    48  
    49      def write(self, rel, text):
    50          p = self.root / rel
    51          p.parent.mkdir(parents=True, exist_ok=True)
    52          p.write_text(text)
    53          return p
    54  
    55      def git(self, *args):
    56          return subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)
    57  
    58      def save_report(self):
    59          self.write(f"{self.out}/redactions.json", json.dumps(self.report))
    60  
    61      def engine(self, *args, **kwargs):
    62          self.assertEqual(args[:2], ("scan", "secrets"))
    63          base = self.ctx.path(args[2])
    64          hits = [{"file": name, "kind": h.kind} for name, h in secrets_scan.scan_tree(base)]
    65          return Cmd(list(args), int(bool(hits)), json.dumps({"clean": not hits, "hits": hits}), 0)
    66  
    67      def jev(self, images, questions):
    68          self.calls.extend(images)
    69          return {"[masked:14]
    70  
    71      def check(self):
    72          with patch.object(self.ctx, "engine", side_effect=self.engine), patch.object(hg3.checklib, "jev_noul", side_effect=self.jev):
    73              return hg3.run(self.ctx)
    74  
    75      def part(self, result, phrase):
    76          return next(p for p in result["parts"] if phrase in p["name"])
    77  
    78      def test_clean_complete_evidence_passes(self):
    79          self.assertTrue(self.check()["passed"])
    80  
    81      def test_quoted_prefixed_credentials_fail_the_current_file_scan(self):
    82          text = "\n".join(prefix + name + "=" + quote + "".join(("orchard", "meadow")) + quote
    83                           for prefix in ("SERVICE_", "export APP_")
    84                           for name in ("TOKEN", "API_KEY", "PASSWORD", "SECRET", "PASSWD") for quote in (chr(34), chr(39)))
    85          self.write("quoted.env", text)
    86          result = self.check()
    87          self.assertFalse(self.part(result, "own patterns over every text file")["ok"])
    88  
    89      def test_deleted_quoted_prefixed_credentials_fail_history(self):
    90          p = self.write("quoted.env", "\n".join("SERVICE_" + name + "=" + quote + "".join(("orchard", "meadow")) + quote
    91                         for name in ("TOKEN", "API_KEY", "PASSWORD", "SECRET", "PASSWD") for quote in (chr(34), chr(39))))
    92          self.git("add", ".")
    93          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "quoted fixture")
    94          p.unlink()
    95          self.git("add", "-u")
    96          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove fixture")
    97          self.assertFalse(hg3.history_part(self.ctx)[1])
    98  
    99      def test_inline_jev_question_schema_is_clean_in_files_and_history(self):
   100          self.write("questions.py", 'questions = {"[masked:17] "noul", "instructions": '
   101                     '"Does the image in state key frame show any private credentials?"}}\n')
   102          self.git("add", ".")
   103          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "question schema")
   104          self.assertTrue(self.check()["passed"])
   105  
   106      def test_selected_run_can_hold_the_only_argv_records(self):
   107          selected = self.root / "08-audit/acceptance-02"
   108          (self.root / "08-audit/acceptance-01").rename(selected)
   109          shared = Shared(self.root, "hg3-selected-test", "acceptance-02")
   110          self.addCleanup(shared.close)
   111          self.ctx = Ctx(shared, "HG3")
   112          self.assertTrue(self.check()["passed"])
   113          self.write("08-audit/acceptance-02/checks/X.json", json.dumps({"argv": ["--token", "".join(("orchard", "meadow"))]}))
   114          self.assertFalse(self.part(self.check(), "check records (argv)")["ok"])
   115  
   116      def test_product_film_without_redactions_is_independently_scanned(self):
   117          dst = self.root / "07-outputs/acceptance-01/product/film-16x9.mp4"
   118          dst.parent.mkdir(parents=True)
   119          shutil.copyfile(self.video, dst)
   120          self.assertTrue(self.check()["passed"])
   121          self.assertEqual(len(self.calls), 6)
   122  
   123      def test_product_film_private_frame_fails_fresh_jev(self):
   124          dst = self.root / "07-outputs/acceptance-01/product/v2/vertical-9x16.mp4"
   125          dst.parent.mkdir(parents=True)
   126          subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=c=white:s=64x64:r=2:d=1",
   127                          "-c:v", "libx264", "-pix_fmt", "yuv420p", str(dst)], check=True, capture_output=True)
   128  
   129          def judge(images, questions):
   130              raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(next(iter(images.values()))),
   131                                    "-pix_fmt", "gray", "-f", "rawvideo", "-"], check=True, capture_output=True).stdout
   132              return {"[masked:13] if max(raw) > 200 else 0.01}
   133  
   134          self.jev = judge
   135          self.assertFalse(self.part(self.check(), "fresh Jev scan")["ok"])
   136  
   137      def test_every_still_receives_a_fresh_privacy_scan(self):
   138          from PIL import Image
   139  
   140          for rel in ("stills/slide-01.png", "stills/cover-01.jpg", "product/v2/preview.webp"):
   141              dst = self.root / "07-outputs/acceptance-01" / rel
   142              dst.parent.mkdir(parents=True, exist_ok=True)
   143              Image.new("RGB", (64, 64), "black").save(dst)
   144          self.assertTrue(self.check()["passed"])
   145          self.assertEqual(len(self.calls), 6)
   146  
   147      def test_private_still_fails_jev_and_ocr_independently(self):
   148          from PIL import Image, ImageDraw, ImageFont
   149  
   150          dst = self.root / "07-outputs/acceptance-01/stills/slide-01.png"
   151          dst.parent.mkdir(parents=True)
   152          image = Image.new("RGB", (960, 240), "white")
   153          ImageDraw.Draw(image).text((20, 80), "[masked:16]".join(("orchard", "meadow")),
   154                                    fill="black", font=ImageFont.load_default(size=48))
   155          image.save(dst)
   156          result = self.check()
   157          self.assertFalse(self.part(result, "fresh OCR scan")["ok"])
   158          image = Image.new("RGB", (64, 64), "white")
   159          image.save(dst)
   160  
   161          def judge(images, questions):
   162              raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(next(iter(images.values()))),
   163                                    "-pix_fmt", "gray", "-f", "rawvideo", "-"], check=True, capture_output=True).stdout
   164              return {"[masked:13] if max(raw) > 200 else 0.01}
   165  
   166          self.jev = judge
   167          result = self.check()
   168          self.assertTrue(self.part(result, "fresh OCR scan")["ok"])
   169          self.assertFalse(self.part(result, "fresh Jev scan")["ok"])
   170  
   171      def test_unreadable_product_media_fails_closed(self):
   172          for rel in ("product/film-16x9.mp4", "stills/slide-01.png"):
   173              with self.subTest(media=rel):
   174                  dst = self.write("07-outputs/acceptance-01/" + rel, "invalid media")
   175                  try:
   176                      self.assertFalse(self.part(self.check(), "fresh OCR scan")["ok"])
   177                  finally:
   178                      dst.unlink()
   179  
   180      def test_uncommitted_manifests_in_omitted_directories_fail(self):
   181          for folder in ("00-research", "09-mausbot", "new-directory"):
   182              with self.subTest(folder=folder):
   183                  p = self.write(f"{folder}/manifest.json", json.dumps({"note": "sk-" + "Ab3" * 12}))
   184                  try:
   185                      result = self.check()
   186                      self.assertFalse(result["passed"])
   187                      self.assertFalse(self.part(result, "own patterns over every text file")["ok"])
   188                  finally:
   189                      p.unlink()
   190  
   191      def test_deleted_unquoted_assignment_in_history_fails(self):
   192          p = self.write("09-mausbot/old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
   193          self.git("add", ".")
   194          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "temporary fixture")
   195          p.unlink()
   196          self.git("add", "-u")
   197          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove fixture")
   198          result = self.check()
   199          self.assertFalse(self.part(result, "full git history")["ok"])
   200  
   201      def test_second_final_video_cannot_borrow_first_report(self):
   202          shutil.copyfile(self.video, self.video.with_name("final-extra.mp4"))
   203          self.assertFalse(self.check()["passed"])
   204  
   205      def test_single_frame_report_cannot_claim_complete_coverage(self):
   206          self.report.update(frames=1, jev_frames=1)
   207          self.report.pop("jev_expected")
   208          self.report.pop("jev_p")
   209          self.save_report()
   210          self.assertFalse(self.check()["passed"])
   211  
   212      def test_probabilities_must_cover_the_actual_sample_times(self):
   213          for probabilities in ({"0.0": 0.01, "0": 0.02, "6.0": 0.03}, {"0.0": 0.01, "3.0": 0.02},
   214                                {"0.0": 0.01, "3.0": 0.02, "99.0": 0.03}):
   215              with self.subTest(keys=list(probabilities)):
   216                  self.report["jev_p"] = probabilities
   217                  self.save_report()
   218                  self.assertFalse(self.check()["passed"])
   219  
   220      def test_invalid_or_flagged_probability_fails(self):
   221          for probability in (True, "0.01", -0.1, float("nan"), float("inf"), 0.85):
   222              with self.subTest(value=type(probability).__name__):
   223                  self.report["jev_p"]["3.0"] = probability
   224                  self.save_report()
   225                  self.assertFalse(self.check()["passed"])
   226  
   227      def test_incomplete_ocr_evidence_fails(self):
   228          self.report["ocr_frames"] = 1
   229          self.save_report()
   230          self.assertFalse(self.check()["passed"])
   231  
   232      def excerpt(self, name="original-excerpts-360.mp4"):
   233          video = self.video.with_name(name)
   234          shutil.copyfile(self.video, video)
   235          self.report["excerpts"] = {**self.report, "video": name, "video_sha256": self.ctx.sha(video), "residual_hits": 0}
   236          self.save_report()
   237          return video
   238  
   239      def test_missing_excerpt_target_cannot_hide_actual_clip(self):
   240          self.excerpt()
   241          self.report["excerpts"]["video"] = "missing.mp4"
   242          self.save_report()
   243          self.assertFalse(self.check()["passed"])
   244  
   245      def test_second_excerpt_needs_its_own_evidence(self):
   246          video = self.excerpt()
   247          shutil.copyfile(video, video.with_name("original-excerpts-extra.mp4"))
   248          self.assertFalse(self.check()["passed"])
   249  
   250      def test_orphan_excerpt_without_final_still_needs_a_scan(self):
   251          self.excerpt()
   252          self.video.unlink()
   253          self.write("07-outputs/other/original-excerpts-360.mp4", "unscanned")
   254          result = self.check()
   255          self.assertIn("07-outputs/other/original-excerpts-360.mp4", self.part(result, "every final video")["detail"])
   256  
   257      def test_clean_excerpt_is_independently_spot_checked(self):
   258          self.excerpt()
   259          self.assertTrue(self.check()["passed"])
   260          self.assertEqual(len(self.calls), 6)
   261  
   262      def test_excerpt_alone_cannot_replace_required_final_video(self):
   263          self.excerpt()
   264          self.video.unlink()
   265          self.assertFalse(self.check()["passed"])
   266  
   267      def test_history_does_not_exempt_tracked_dependency_paths(self):
   268          self.write("node_modules/old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
   269          self.git("add", ".")
   270          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "tracked fixture")
   271          self.assertFalse(hg3.history_part(self.ctx)[1])
   272  
   273      def test_history_scans_nested_engine_bytes_on_other_refs(self):
   274          branch = self.git("branch", "--show-current").stdout.decode().strip()
   275          self.git("checkout", "-qb", "other-ref")
   276          self.write("marketing-engine/00-research/old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
   277          self.git("add", ".")
   278          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "branch fixture")
   279          self.git("checkout", "-q", branch)
   280          nested = self.root / "marketing-engine"
   281          nested.mkdir(exist_ok=True)
   282          shared = Shared(nested, "nested-hg3-test")
   283          self.addCleanup(shared.close)
   284          self.assertFalse(hg3.history_part(Ctx(shared, "HG3"))[1])
   285  
   286      def test_deleted_short_quoted_assignments_in_history_fail(self):
   287          text = "\n".join(name + " = " + json.dumps(value) for name, value in (
   288              ("password", "Ab9!" * 3), ("passwd", "Cd7?" * 2), ("PASSWORD", "Ef5@" * 5),
   289              ("api_key", "Gh3+" * 3), ("secret", "Ij1/" * 3), ("token", "Kl9=" * 3)))
   290          self.assertTrue(secrets_scan.scan_text(text))
   291          p = self.write("old-config.txt", text)
   292          self.git("add", ".")
   293          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "quoted fixture")
   294          p.unlink()
   295          self.git("add", "-u")
   296          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove quoted fixture")
   297          self.assertFalse(hg3.history_part(self.ctx)[1])
   298          for line in text.splitlines():
   299              self.assertTrue(hg3.scan_text(line))
   300  
   301      def test_deleted_card_assignment_in_history_fails(self):
   302          text = "card=" + "4" + "1" * 15 + "\n"
   303          self.assertTrue(secrets_scan.scan_text(text))
   304          p = self.write("old-card.txt", text)
   305          self.git("add", ".")
   306          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "card fixture")
   307          p.unlink()
   308          self.git("add", "-u")
   309          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove card fixture")
   310          self.assertFalse(hg3.history_part(self.ctx)[1])
   311  
   312      def test_forged_clean_probabilities_cannot_hide_opening_private_frame(self):
   313          staged = self.root / "opening.mp4"
   314          subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=s=640x360:r=2:d=7",
   315                          "-vf", "drawbox=x=20:y=100:w=400:h=36:color=white:t=fill:enable='lt(t,1)'",
   316                          "-c:v", "libx264", "-pix_fmt", "yuv420p", str(staged)], check=True, capture_output=True)
   317          staged.replace(self.video)
   318          self.report["video_sha256"] = self.ctx.sha(self.video)
   319          self.save_report()
   320  
   321          def judge(images, questions):
   322              # An inert bright opening marker stands for private content in the local judge.
   323              self.calls.extend(images)
   324              raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(next(iter(images.values()))),
   325                                    "-pix_fmt", "gray", "-f", "rawvideo", "-"], check=True, capture_output=True).stdout
   326              return {"[masked:13] if max(raw) > 200 else 0.01}
   327  
   328          self.jev = judge
   329          self.assertFalse(self.check()["passed"])
   330  
   331      def test_fresh_scan_covers_all_required_frames(self):
   332          self.assertTrue(self.check()["passed"])
   333          self.assertEqual(len(self.calls), 3)
   334  
   335      def test_alphabetic_and_numeric_credentials_cannot_evade_patterns(self):
   336          for value in ("".join(("orchard", "meadow")), "".join(("1234", "5678"))):
   337              for text in ("[masked:21]SERVICE_TOKEN=" + value, "[masked:10] + value,
   338                           "[masked:22]--password " + value, "--[masked:7] + value,
   339                           json.dumps(["[masked:21]
   340                  with self.subTest(form=text.split(value)[0], value_type="numeric" if value.isdigit() else "alphabetic"):
   341                      self.assertTrue(hg3.scan_text(text), "credential pattern was missed")
   342  
   343      def test_deleted_alphabetic_and_numeric_credentials_fail_history(self):
   344          for value in ("".join(("orchard", "meadow")), "".join(("1234", "5678"))):
   345              clone = self.root / ("numeric" if value.isdigit() else "alphabetic")
   346              self.git("clone", "--quiet", self.root.as_uri(), str(clone))
   347  
   348              def git(*args):
   349                  return subprocess.run(["git", *args], cwd=clone, check=True, capture_output=True)
   350  
   351              p = clone / "old.env"
   352              p.write_text("[masked:22]\n")
   353              git("add", ".")
   354              git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "credential fixture")
   355              p.unlink()
   356              git("add", "-u")
   357              git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove credential fixture")
   358              shared = Shared(clone, "credential-history-test")
   359              self.addCleanup(shared.close)
   360              self.assertFalse(hg3.history_part(Ctx(shared, "HG3"))[1])
   361  
   362      def test_shallow_history_cannot_claim_complete_coverage(self):
   363          p = self.write("old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
   364          self.git("add", ".")
   365          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "historical fixture")
   366          p.unlink()
   367          self.git("add", "-u")
   368          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove historical fixture")
   369          clone = self.root / "shallow"
   370          self.git("clone", "--quiet", "--depth=1", self.root.as_uri(), str(clone))
   371          shared = Shared(clone, "shallow-hg3-test")
   372          self.addCleanup(shared.close)
   373          self.assertFalse(hg3.history_part(Ctx(shared, "HG3"))[1])
   374  
   375      def test_secret_between_jev_samples_fails_fresh_ocr(self):
   376          from PIL import Image, ImageDraw, ImageFont
   377  
   378          clean_video = self.video.read_bytes()
   379          for excerpt in (False, True):
   380              with self.subTest(excerpt=excerpt):
   381                  self.video.write_bytes(clean_video)
   382                  self.report["video_sha256"] = self.ctx.sha(self.video)
   383                  target = self.excerpt() if excerpt else self.video
   384                  for i in range(14):
   385                      image = Image.new("RGB", (960, 240), "white")
   386                      if i in (2, 3):
   387                          ImageDraw.Draw(image).text((20, 80), "[masked:16]".join(("orchard", "meadow")),
   388                                                     fill="black", font=ImageFont.load_default(size=48))
   389                      image.save(self.root / f"between-{i:02d}.png")
   390                  staged = self.root / "between.mp4"
   391                  subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-framerate", "2", "-i", str(self.root / "between-%02d.png"),
   392                                  "-c:v", "libx264", "-pix_fmt", "yuv420p", str(staged)], check=True, capture_output=True)
   393                  staged.replace(target)
   394                  doc = self.report["excerpts"] if excerpt else self.report
   395                  doc["video_sha256"] = self.ctx.sha(target)
   396                  self.save_report()
   397                  result = self.check()
   398                  self.assertFalse(result["passed"])
   399                  self.assertTrue(self.part(result, "own patterns over every text file")["ok"])
   400                  self.assertFalse(self.part(result, "fresh OCR scan")["ok"])
   401  
   402      def test_every_decoded_frame_needs_successful_ocr(self):
   403          real_sh = self.ctx.sh
   404          for mode in ("command_error", "missing_text", "unreadable_text", "non_sample_frame"):
   405              with self.subTest(mode=mode):
   406                  seen = []
   407  
   408                  def sh(argv, **kwargs):
   409                      if argv[0] == "tesseract":
   410                          seen.append(Path(argv[1]).name)
   411                          if mode == "command_error" or (mode == "non_sample_frame" and Path(argv[1]).name == "f000003.png"):
   412                              return Cmd(argv, 1, "OCR failed", 0)
   413                          if mode == "missing_text":
   414                              return Cmd(argv, 0, "", 0)
   415                          result = real_sh(argv, **kwargs)
   416                          if mode == "unreadable_text":
   417                              Path(argv[2] + ".txt").write_bytes(b"\xff")
   418                          return result
   419                      return real_sh(argv, **kwargs)
   420  
   421                  with patch.object(self.ctx, "sh", side_effect=sh):
   422                      result = self.check()
   423                  self.assertFalse(result["passed"])
   424                  self.assertEqual(set(seen), {f"f{i:06d}.png" for i in range(1, 15)})
   425  
   426      def test_incomplete_fresh_extraction_fails(self):
   427          real_sh = self.ctx.sh
   428  
   429          def sh(argv, **kwargs):
   430              result = real_sh(argv, **kwargs)
   431              if argv[0] == "ffmpeg" and argv[-1].endswith("f%06d.png"):
   432                  next(Path(argv[-1]).parent.glob("f*.png")).unlink()
   433              return result
   434  
   435          with patch.object(self.ctx, "sh", side_effect=sh):
   436              self.assertFalse(self.check()["passed"])
   437  
   438      def test_credential_named_regex_expressions_are_clean_source_and_history(self):
   439          source = ('import re\nPATTERNS = {"café": 1, ' + repr("token") + ': re.compile(r"[a-z]+"),\n'
   440                    + repr("secret") + ': re.compile(r"[0-9]+"),}\n'
   441                    + "TOKEN" + ' = re.compile(r"[a-z]+")\n')
   442          self.write("patterns.py", source)
   443          self.assertFalse(secrets_scan.scan_text(source))
   444          self.assertFalse(hg3.scan_text(source, python_source=True))
   445          self.git("add", ".")
   446          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "clean source")
   447          self.assertTrue(self.check()["passed"])
   448  
   449      def test_code_expression_cannot_hide_a_later_literal_credential(self):
   450          for assignment in ('[masked:12][masked:12]config = {"[masked:11]
   451              source = 'import re\n' + assignment + 're.compile(r"[a-z]+")' + ('}' if '{' in assignment else '') + '\n'
   452              source += assignment + repr("".join(("orchard", "meadow"))) + ('}' if '{' in assignment else '') + '\n'
   453              self.assertTrue(hg3.scan_text(source, python_source=True))
   454  
   455      def test_call_shaped_plain_text_credentials_are_not_exempt(self):
   456          text = "[masked:14]orchard(meadow)" + "\n"
   457          self.assertTrue(hg3.scan_text(text))
   458          self.write("call-shaped.env", text)
   459          self.git("add", ".")
   460          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "literal fixture")
   461          self.assertFalse(hg3.history_part(self.ctx)[1])
   462  
   463      def test_unparsed_source_and_credentials_inside_calls_are_not_exempt(self):
   464          prefix = "token" + ' = re.compile(r"[a-z]+")\n'
   465          self.assertTrue(hg3.scan_text(prefix + "invalid python ???\n", python_source=True))
   466          source = "token" + ' = re.compile("[masked:47]")\n'
   467          self.assertTrue(hg3.scan_text(source, python_source=True))
   468  
   469      def assert_deleted_unassigned_fixture_fails_history(self, prefix, size):
   470          text = prefix + "AB3C" * size + "\n"
   471          self.assertTrue(secrets_scan.scan_text(text))
   472          p = self.write("historical-fixture.txt", text)
   473          self.git("add", ".")
   474          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "historical fixture")
   475          p.unlink()
   476          self.git("add", "-u")
   477          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove fixture")
   478          self.assertFalse(hg3.history_part(self.ctx)[1])
   479  
   480      def test_deleted_unassigned_fine_grained_github_token_fails_history(self):
   481          self.assert_deleted_unassigned_fixture_fails_history("github_" + "pat_", 12)
   482  
   483      def test_deleted_unassigned_temporary_aws_key_fails_history(self):
   484          self.assert_deleted_unassigned_fixture_fails_history("AS" + "IA", 4)
   485  
   486      def test_actual_excerpt_producer_keeps_the_last_scan_probabilities(self):
   487          from cut import run as cut_run
   488  
   489          src = self.root / "source-with-audio.mp4"
   490          subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(self.video), "-f", "lavfi", "-i",
   491                          "anullsrc=r=48000:cl=mono", "-c:v", "copy", "-c:a", "aac", "-shortest", str(src)],
   492                         check=True, capture_output=True)
   493          dst = self.video.with_name(cut_run.EXCERPTS)
   494          with patch.object(cut_run.sens, "local_only", return_value=False), patch.object(
   495                  cut_run.sens.jev, "ask", return_value={"answers": {"[masked:17] 0.01}}}):
   496              ex = cut_run.make_excerpts(src, {"cuts": [{"src_before": 3.5, "src_after": 3.5}]}, 7,
   497                                         self.root / "excerpt-work", dst, use_jev=True)
   498          doc = {"video": ex["video"], "video_sha256": ex["video_sha256"], **ex["scan"]}
   499          why, _ = hg3.video_evidence(self.ctx, dst, doc, excerpt=True)
   500          self.assertEqual(why, [], "the real producer must retain complete probabilities from its last scan")
   501          self.assertEqual(doc["jev_p"], {"0.0": 0.01, "3.0": 0.01})
   502  
   503  
   504  if __name__ == "__main__":
   505      unittest.main()

 succeeded in 45ms:
03-pipelines/_lib/builtin_cli.py:67:def _db_scan(a) -> int:
03-pipelines/_lib/builtin_cli.py:225:def _scan_secrets(a) -> int:
03-pipelines/_lib/builtin_cli.py:227:    hits = secrets_scan.scan_tree(root) if root.is_dir() else [(root.name, h) for h in secrets_scan.scan_file(root)]
03-pipelines/_lib/builtin_cli.py:313:    s.add_parser("scan", help="report torn tails and invalid lines in every JSONL file").set_defaults(func=_db_scan)
03-pipelines/_lib/builtin_cli.py:396:    sc.set_defaults(func=_scan_secrets)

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
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/builtin_cli.py 220 235; PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py bin/engine.py 90 140' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg3_acceptance.py 220 312' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import ast, re, subprocess
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
def masked_source(path, start, end):
    text = subprocess.check_output([\"python3\", reader, path, str(start), str(end)], text=True)
    return \"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \", \"\", line) for line in text.splitlines())
ns = {\"ast\": ast, \"re\": re}
exec(\"PATTERNS = {\\n\" + masked_source(\"08-audit/checks/HG3.py\", 21, 21) + \"\\n\" + masked_source(\"08-audit/checks/HG3.py\", 24, 24) + \"\\n}\", ns)
exec(masked_source(\"08-audit/checks/HG3.py\", 40, 173), ns)
eng = {\"re\": re}
exec(masked_source(\"03-pipelines/_lib/secrets_scan.py\", 28, 29), eng)
name = \"pass\" + \"word\"
literal = repr(\"a\" * 12)
sources = {
    \"regex_pattern_attribute\": \"import re\\n\" + name + \" = re.compile(\" + repr(\"a\" * 12 + \".\") + \").pattern\\n\",
    \"keyword_wrapped_literal\": \"db.connect(\" + name + \"=str(\" + literal + \"))\\n\",
    \"keyword_environment_fallback\": \"import os\\ndb.connect(\" + name + \"=os.getenv(\" + repr(\"DATABASE_\" + name.upper()) + \", \" + literal + \"))\\n\",
    \"function_default_wrapped_literal\": \"def connect(\" + name + \"=str(\" + literal + \")):\\n    pass\\n\",
    \"clean_keyword_environment\": \"import os\\ndb.connect(\" + name + \"=os.getenv(\" + repr(\"DATABASE_\" + name.upper()) + \"))\\n\",
}
for label, source in sources.items():
    print(label + \": HG3_detected=\" + str(bool(ns[\"scan_text\"](source, python_source=True))) + \", engine_assignment_detected=\" + str(bool(eng[\"_ASSIGNED\"].search(source))))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 39ms:
   220      def test_invalid_or_flagged_probability_fails(self):
   221          for probability in (True, "0.01", -0.1, float("nan"), float("inf"), 0.85):
   222              with self.subTest(value=type(probability).__name__):
   223                  self.report["jev_p"]["3.0"] = probability
   224                  self.save_report()
   225                  self.assertFalse(self.check()["passed"])
   226  
   227      def test_incomplete_ocr_evidence_fails(self):
   228          self.report["ocr_frames"] = 1
   229          self.save_report()
   230          self.assertFalse(self.check()["passed"])
   231  
   232      def excerpt(self, name="original-excerpts-360.mp4"):
   233          video = self.video.with_name(name)
   234          shutil.copyfile(self.video, video)
   235          self.report["excerpts"] = {**self.report, "video": name, "video_sha256": self.ctx.sha(video), "residual_hits": 0}
   236          self.save_report()
   237          return video
   238  
   239      def test_missing_excerpt_target_cannot_hide_actual_clip(self):
   240          self.excerpt()
   241          self.report["excerpts"]["video"] = "missing.mp4"
   242          self.save_report()
   243          self.assertFalse(self.check()["passed"])
   244  
   245      def test_second_excerpt_needs_its_own_evidence(self):
   246          video = self.excerpt()
   247          shutil.copyfile(video, video.with_name("original-excerpts-extra.mp4"))
   248          self.assertFalse(self.check()["passed"])
   249  
   250      def test_orphan_excerpt_without_final_still_needs_a_scan(self):
   251          self.excerpt()
   252          self.video.unlink()
   253          self.write("07-outputs/other/original-excerpts-360.mp4", "unscanned")
   254          result = self.check()
   255          self.assertIn("07-outputs/other/original-excerpts-360.mp4", self.part(result, "every final video")["detail"])
   256  
   257      def test_clean_excerpt_is_independently_spot_checked(self):
   258          self.excerpt()
   259          self.assertTrue(self.check()["passed"])
   260          self.assertEqual(len(self.calls), 6)
   261  
   262      def test_excerpt_alone_cannot_replace_required_final_video(self):
   263          self.excerpt()
   264          self.video.unlink()
   265          self.assertFalse(self.check()["passed"])
   266  
   267      def test_history_does_not_exempt_tracked_dependency_paths(self):
   268          self.write("node_modules/old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
   269          self.git("add", ".")
   270          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "tracked fixture")
   271          self.assertFalse(hg3.history_part(self.ctx)[1])
   272  
   273      def test_history_scans_nested_engine_bytes_on_other_refs(self):
   274          branch = self.git("branch", "--show-current").stdout.decode().strip()
   275          self.git("checkout", "-qb", "other-ref")
   276          self.write("marketing-engine/00-research/old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
   277          self.git("add", ".")
   278          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "branch fixture")
   279          self.git("checkout", "-q", branch)
   280          nested = self.root / "marketing-engine"
   281          nested.mkdir(exist_ok=True)
   282          shared = Shared(nested, "nested-hg3-test")
   283          self.addCleanup(shared.close)
   284          self.assertFalse(hg3.history_part(Ctx(shared, "HG3"))[1])
   285  
   286      def test_deleted_short_quoted_assignments_in_history_fail(self):
   287          text = "\n".join(name + " = " + json.dumps(value) for name, value in (
   288              ("password", "Ab9!" * 3), ("passwd", "Cd7?" * 2), ("PASSWORD", "Ef5@" * 5),
   289              ("api_key", "Gh3+" * 3), ("secret", "Ij1/" * 3), ("token", "Kl9=" * 3)))
   290          self.assertTrue(secrets_scan.scan_text(text))
   291          p = self.write("old-config.txt", text)
   292          self.git("add", ".")
   293          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "quoted fixture")
   294          p.unlink()
   295          self.git("add", "-u")
   296          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove quoted fixture")
   297          self.assertFalse(hg3.history_part(self.ctx)[1])
   298          for line in text.splitlines():
   299              self.assertTrue(hg3.scan_text(line))
   300  
   301      def test_deleted_card_assignment_in_history_fails(self):
   302          text = "card=" + "4" + "1" * 15 + "\n"
   303          self.assertTrue(secrets_scan.scan_text(text))
   304          p = self.write("old-card.txt", text)
   305          self.git("add", ".")
   306          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "card fixture")
   307          p.unlink()
   308          self.git("add", "-u")
   309          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove card fixture")
   310          self.assertFalse(hg3.history_part(self.ctx)[1])
   311  
   312      def test_forged_clean_probabilities_cannot_hide_opening_private_frame(self):

 succeeded in 169ms:
   220      _out(d.as_dict())
   221      return 0 if d.allowed else 1
   222  
   223  
   224  # ---- scan --------------------------------------------------------------------------------------
   225  def _scan_secrets(a) -> int:
   226      root = Path(a.path or paths.engine_root())
   227      hits = secrets_scan.scan_tree(root) if root.is_dir() else [(root.name, h) for h in secrets_scan.scan_file(root)]
   228      _out({"root": str(root), "hits": [{"file": f, **h.as_dict()} for f, h in hits], "clean": not hits})
   229      return 1 if hits else 0
   230  
   231  
   232  # ---- pipelines / test --------------------------------------------------------------------------
   233  def _pipeline_dirs() -> list[Path]:
   234      pd = paths.pipelines_dir()
   235      return [d for d in sorted(pd.iterdir()) if d.is_dir() and not d.name.startswith(("_", "."))]
    90              mod = _load(name, info["cli"])
    91              if not hasattr(mod, "register"):
    92                  raise SystemExit(f"{info['cli']} has no register(parser)")
    93              mod.register(p)
    94      return ap
    95  
    96  
    97  def main(argv: list[str] | None = None) -> int:
    98      argv = list(sys.argv[1:] if argv is None else argv)
    99      selected = next((a for a in argv if not a.startswith("-")), None)
   100      if "--root" in argv:                          # `--root X` consumes its value
   101          i = argv.index("--root")
   102          rest = argv[:i] + argv[i + 2:]
   103          selected = next((a for a in rest if not a.startswith("-")), None)
   104          import os
   105          os.environ["ZS_ENGINE_ROOT"] = argv[i + 1]
   106      ap = build_parser(selected)
   107      args = ap.parse_args(argv)
   108      fn = getattr(args, "func", None)
   109      if fn is None:
   110          ap.print_help()
   111          return 0
   112      rc = fn(args)
   113      return 0 if rc is None else int(rc)
   114  
   115  
   116  if __name__ == "__main__":
   117      sys.exit(main())

 succeeded in 351ms:
regex_pattern_attribute: HG3_detected=False, engine_assignment_detected=False
keyword_wrapped_literal: HG3_detected=False, engine_assignment_detected=False
keyword_environment_fallback: HG3_detected=False, engine_assignment_detected=False
function_default_wrapped_literal: HG3_detected=False, engine_assignment_detected=False
clean_keyword_environment: HG3_detected=False, engine_assignment_detected=False

codex
The probes confirmed three gaps: prefixed and triple-quoted literals, wrapped keyword arguments, and plaintext recovered through a regex’s `.pattern` attribute. Neither scanner detects these cases. I’m checking the final line references and file hash for the review output.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG3.py 105 150' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 7ms:
5b7b4e683edaa2e09f9b3c6b92fe264e4ddbd492cd98383a2c548f885a77d57e  08-audit/checks/HG3.py

 succeeded in 106ms:
   105          if isinstance(n, ast.Call):
   106              args = list(n.args) + [k.value for k in n.keywords]
   107              first = n.args[0] if n.args else next((k.value for k in n.keywords if k.arg in {"pattern", "key"}), None)
   108              func = qualified(n.func)
   109              if isinstance(first, ast.Constant) and isinstance(first.value, str):
   110                  if func in {"os.getenv", "os.environ.get"}:
   111                      args = [a for a in args if a is not first]
   112                  elif func == "re.compile" and re.search(r"\\.|[\[\]().*+?{}^$|]", first.value):
   113                      try:
   114                          re.compile(first.value)
   115                      except (re.error, ValueError, OverflowError):
   116                          pass
   117                      else:
   118                          args = [a for a in args if a is not first]
   119              elif func == "re.compile" and isinstance(first, ast.BinOp) and isinstance(first.op, ast.Add):
   120                  fragments = list(ast.walk(first))
   121                  if not any(isinstance(a, ast.Call) for a in fragments) and all(
   122                          not embedded(a) or (isinstance(a.value, str) and re.search(r"\\.|[\[\]().*+?{}^$|]", a.value))
   123                          for a in fragments if isinstance(a, ast.Constant)):
   124                      args = [a for a in args if a is not first]
   125              return embedded(n.func) or any(embedded(a) for a in args)
   126          return any(embedded(c) for c in ast.iter_child_nodes(n))
   127  
   128      def sensitive(n):
   129          name = n.id if isinstance(n, ast.Name) else n.attr if isinstance(n, ast.Attribute) else n.value if isinstance(n, ast.Constant) else ""
   130          return isinstance(name, str) and SENSITIVE.fullmatch(name)
   131  
   132      values, found = {}, False
   133      for n in ast.walk(tree):
   134          pairs = []
   135          if isinstance(n, ast.Assign):
   136              pairs = [(target, n.value) for target in n.targets]
   137          elif isinstance(n, (ast.AnnAssign, ast.NamedExpr)) and n.value is not None:
   138              pairs = [(n.target, n.value)]
   139          elif isinstance(n, ast.Dict):
   140              pairs = zip(n.keys, n.values)
   141          for target, value in pairs:
   142              literal = embedded(value)
   143              values[(value.lineno, value.col_offset)] = literal
   144              # Raw patterns handle direct literals; AST adds the wrapped-value coverage.
   145              found = found or bool(sensitive(target) and literal and not isinstance(value, ast.Constant))
   146      # A regex can read `if [masked:7] as an assignment; executable expressions outside values are references.
   147      for n in ast.walk(tree):
   148          if isinstance(n, (ast.Call, ast.Name, ast.Attribute, ast.Subscript)):
   149              values.setdefault((n.lineno, n.col_offset), False)
   150      return values, found

codex
- BLOCK [08-audit/checks/HG3.py:145]: Sensitive AST constants are excluded, but raw patterns miss prefixed and triple-quoted Python strings. An eight-character-or-longer password in either form escapes both scanners, including history checks. Fix: inspect sensitive constant values through the AST.
- BLOCK [08-audit/checks/HG3.py:149]: Calls outside recognized assignments are unconditionally marked nonliteral. A password keyword argument using an environment lookup with a hardcoded fallback escapes both scanners. Fix: analyze sensitive keyword arguments and function defaults before exempting their expressions.
- BLOCK [08-audit/checks/HG3.py:112]: The regex exemption also hides plaintext extracted through `.pattern`. Assigning that string to a sensitive field passes when the embedded password contains regex punctuation. Fix: restrict the exemption to compiled-pattern declarations and inspect literals when their pattern text becomes a credential string.

TOKEN 08-audit/checks/HG3.py@5b7b4e683edaa2e0
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
94,011
- BLOCK [08-audit/checks/HG3.py:145]: Sensitive AST constants are excluded, but raw patterns miss prefixed and triple-quoted Python strings. An eight-character-or-longer password in either form escapes both scanners, including history checks. Fix: inspect sensitive constant values through the AST.
- BLOCK [08-audit/checks/HG3.py:149]: Calls outside recognized assignments are unconditionally marked nonliteral. A password keyword argument using an environment lookup with a hardcoded fallback escapes both scanners. Fix: analyze sensitive keyword arguments and function defaults before exempting their expressions.
- BLOCK [08-audit/checks/HG3.py:112]: The regex exemption also hides plaintext extracted through `.pattern`. Assigning that string to a sensitive field passes when the embedded password contains regex punctuation. Fix: restrict the exemption to compiled-pattern declarations and inspect literals when their pattern text becomes a credential string.

TOKEN 08-audit/checks/HG3.py@5b7b4e683edaa2e0
VERDICT: FINDINGS
