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
session id: 01a1f8df-86dc-7841-8695-dc54bca1d44f
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG7.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll read HG7, the rubric, and the supporting code through the masking reader, then check any potential defects against the findings log.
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
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -la ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 198ms:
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
/bin/zsh -lc 'ls -la' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 120ms:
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

 succeeded in 102ms:
     1  """HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
     2  Own scan of every pack's text (caption cue text joined), own OCR of every frame of every shipped render, own whisper transcript of every shipped
     3  audio track, own planted-name frame (drawn here, must be caught), a planted cut run here through the production QC OCR gate and rule 6 (must
     4  fail; the clean cut must pass), each pack's qc.json bound to the final's bytes, and the motion-block and QC tests."""
     5  import json
     6  import re
     7  import shutil
     8  import sys
     9  from concurrent.futures import ThreadPoolExecutor
    10  from hashlib import file_digest
    11  from html import unescape
    12  from time import monotonic
    13  from types import ModuleType, SimpleNamespace
    14  
    15  from verify import checklib, daylib
    16  from verify.ctx import Cmd
    17  
    18  
    19  # Name, price and withheld-name rule tests that must each run and pass.
    20  QC_NAME_REQUIRED = ("test_network_import_and_posting_host_are_found", "test_real_code_is_clean", "test_begging_in_any_part_fails",
    21                      "test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay", "test_each_doctored_property_fails_its_own_check",
    22                      "test_a_forged_approval_row_with_no_audit_record_is_not_ticked", "test_changed_bytes_after_approval_are_not_ticked")
    23  
    24  TESS = "/opt/homebrew/bin/tesseract"
    25  # Currency amounts, billing-context rates and standalone price labels; throughput is not a price.
    26  _WORD = r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
    27  _AMOUNT = rf"(?:\d[\d,.]*|{_WORD}(?:[\s-]+(?:and[\s-]+)?{_WORD})*(?:\s+point(?:\s+{_WORD})+)?)"
    28  _CURRENCY = r"(?:usd|dollars?|eur|euros?|gbp|pounds?|cents?|cad|aud)"
    29  _PERIOD = r"(?:mo|months?|yr|years?|seats?|users?|weeks?|days?|hours?)"
    30  _RATE = rf"{_AMOUNT}(?:\s*/\s*{_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_PERIOD}|monthly|yearly|annually|weekly|daily|hourly))\b"
    31  _BILLING = r"(?:costs?|prices?|pricing|charges?|fees?|rates?|pay|paid|paying|billed|billing|plans?|subscriptions?|rent|lease)"
    32  _OFFER = r"(?:it(?:['’]s|\s+is)|(?:get|start|subscribe|join|sign\s+up)(?:\s+(?:started|access|today|now))?\s+(?:for|at)|(?:available|yours)\s+(?:for|at))"
    33  PRICE = re.compile(rf"[$€£]\s*(?:\d|{_AMOUNT}\b)|\b{_CURRENCY}\s*{_AMOUNT}\b|\b{_AMOUNT}\s*{_CURRENCY}\b|"
    34                     rf"\b(?:{_BILLING}|{_OFFER})(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only|you|us|now))*\s*[:=]?\s*{_RATE}|"
    35                     rf"\b{_RATE}\s+{_BILLING}\b|^[ \t(]*(?:(?:only|just|from|starting at)\s+)?{_RATE}[ \t)]*[.!]?[ \t]*$", re.I | re.M)
    36  _TIME = r"(?:\d{2,}:)?[0-5]\d:[0-5]\d\.\d{3}"
    37  _TIMING = re.compile(rf"{_TIME}[ \t]+-->[ \t]+{_TIME}(?:[ \t]+.*)?")
    38  FONT = "/System/Library/Fonts/Helvetica.ttc"
    39  FAKE = "Fieldwork Studio"                      # made up for the planted test; never a candidate name
    40  O = "07-outputs/acceptance-01"
    41  
    42  
    43  class BoundedCtx:
    44      """Share one command budget, below the driver's 1200 s limit; exhaustion is missing evidence."""
    45      def __init__(self, ctx, seconds=1000):
    46          self.ctx, self.until = ctx, monotonic() + seconds
    47  
    48      def __getattr__(self, name):
    49          return getattr(self.ctx, name)
    50  
    51      def sh(self, argv, **kw):
    52          remaining = self.until - monotonic()
    53          if remaining <= 0:
    54              c = Cmd(list(argv), 124, "HG7 time budget exhausted: evidence incomplete", 0, timed_out=True)
    55              self.ctx.commands.append(c.record())
    56              return c
    57          kw["timeout"] = min(kw.get("timeout", 300), remaining)
    58          return self.ctx.sh(argv, **kw)
    59  
    60  
    61  def ocr_images(ctx, imgs, cache):
    62      """Reuse only byte-identical images, retaining evidence for every frame and every failure."""
    63      keys, todo = [], {}
    64      for label, path in imgs:
    65          with path.open("rb") as f:
    66              key = file_digest(f, "sha256").digest()
    67          keys.append((label, key))
    68          if key not in cache:
    69              todo.setdefault(key, path)
    70  
    71      def ocr(item):
    72          key, path = item
    73          c = ctx.sh([TESS, str(path), "-", "--psm", "11"], timeout=60, cache=False)
    74          return key, (c.ok, c.out if c.ok else "")
    75      with ThreadPoolExecutor(max_workers=8) as ex:
    76          cache.update(ex.map(ocr, todo.items()))
    77      return [(label, *cache[key]) for label, key in keys]
    78  
    79  
    80  def bounded_gate(ctx, production):
    81      # Private production module: bound its ffmpeg/OCR calls without changing shared imports or gate logic.
    82      gate = ModuleType("hg7_planted")
    83      gate.__file__ = production.__file__
    84      exec(compile(ctx.text(production.__file__), production.__file__, "exec"), vars(gate))
    85  
    86      def sh(argv, **kw):
    87          c = ctx.sh(argv, timeout=60, cache=False)
    88          if not c.ok:
    89              raise RuntimeError("planted QC subprocess failed or exhausted HG7's budget")
    90          return SimpleNamespace(returncode=c.rc, stdout=c.stdout if c.stdout is not None else c.out, stderr=c.out)
    91      gate.subprocess = SimpleNamespace(run=sh)
    92      return gate
    93  
    94  
    95  def norm(s):
    96      return re.sub(r"[^a-z0-9]+", "", s.lower())
    97  
    98  
    99  def vtt_text(t):
   100      """Join displayed cue payloads, excluding identifiers, settings and metadata blocks."""
   101      blocks = re.split(r"\n[ \t]*\n", t.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n"))
   102      if not re.match(r"WEBVTT(?:[ \t]|$)", blocks[0].split("\n", 1)[0]):
   103          raise ValueError("missing WebVTT header")
   104      keep = []
   105      for block in blocks[1:]:
   106          lines = block.splitlines()
   107          if not lines or re.match(r"(?:NOTE(?:[ \t]|$)|STYLE$|REGION$)", lines[0]):
   108              continue
   109          timing = 0 if "-->" in lines[0] else 1
   110          if timing >= len(lines) or not _TIMING.fullmatch(lines[timing]):
   111              raise ValueError("invalid WebVTT cue timing")
   112          keep.extend(unescape(re.sub(r"<[^>]+>", "", ln)).strip() for ln in lines[timing + 1:])
   113      return " ".join(keep)
   114  
   115  
   116  def name_in(t, names):
   117      low = t.lower()
   118      for n in names:
   119          pattern = re.escape(n.lower().strip())
   120          if len(norm(n)) >= 4:
   121              pattern += "|" + r"[^a-z0-9]*".join(norm(n))
   122          if re.search(rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])", low):
   123              return True
   124      return False
   125  
   126  
   127  def video_frames(ctx, video, directory):
   128      """Decode without temporal sampling and verify the frame count independently."""
   129      p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries", "stream=nb_read_frames",
   130                  "-of", "json", str(video)], timeout=180, cache=False)
   131      streams = (checklib.cmd_json(p).get("streams") or []) if p.ok else []
   132      expected = str(streams[0].get("nb_read_frames", "")) if streams else ""
   133      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(video), "-map", "0:v:0",
   134                  "-vf", "scale='min(2160,iw*2)':-2,format=gray", "-fps_mode", "passthrough", str(directory / "f%08d.png")], timeout=180, cache=False)
   135      frames = sorted(directory.glob("f*.png"))
   136      return frames, c.ok and expected.isdigit() and int(expected) > 0 and len(frames) == int(expected)
   137  
   138  
   139  def run(ctx):
   140      ctx = BoundedCtx(ctx)
   141      parts = []
   142      b = ctx.json("05-brand/brand.json", {}) or {}
   143      name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
   144      raw = [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])]
   145      names = [n for n in raw if isinstance(n, str) and len(norm(n)) >= 2]
   146      unusable = [n for n in raw if n is not None and not (isinstance(n, str) and len(norm(n)) >= 2)]
   147      parts.append(("brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show",
   148                    isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)) and not unusable,
   149                    f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names; unusable {unusable[:2]}"))
   150      # own text scan of what a viewer reads: captions (cue text joined, so a name split over cues is caught), post text, cut sheet, the hook
   151      texts = {}
   152      for v in daylib.versions(ctx):
   153          for n in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
   154              texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
   155          texts[f"{v}/captions.vtt"] = vtt_text(ctx.text(daylib.rel(v, "captions.vtt")))
   156          inp = ctx.json(daylib.rel(v, "inputs.json"), {}) or {}
   157          texts[f"{v}/hook"] = str(inp.get("hook") or "")
   158      name_hits = [k for k, t in texts.items() if not name_ok and name_in(t, names)]
   159      price_hits = [k for k, t in texts.items() if not price_ok and PRICE.search(t)]
   160      parts.append(("no withheld name and no price in any pack's captions, post text, cut sheet or hook", bool(texts) and not name_hits and not price_hits, f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}"))
   161      tmp = checklib.tempdir("hg7-")
   162      try:
   163          # Own OCR of every decoded frame; failed or incomplete decode and failed OCR fail the part.
   164          vids = sorted(p for p in ctx.path(O).rglob("*.mp4") if not p.name.startswith(("proxy-", "original-excerpts")) and "seeded" not in p.parts)
   165          stills = sorted(list(ctx.path(f"{O}/stills").glob("*.png")) + list(ctx.path(daylib.DAY).glob("v*/cover.png")))
   166          dec_bad, cache = [], {}
   167          got = ocr_images(ctx, [(ctx.rel(p), p) for p in stills], cache)
   168          for k, vp in enumerate(vids):
   169              ctx.sha(vp)
   170              d = tmp / f"v{k}"
   171              d.mkdir()
   172              fr, complete = video_frames(ctx, vp, d)
   173              if not complete:
   174                  dec_bad.append(ctx.rel(vp))
   175              got += ocr_images(ctx, [(f"{ctx.rel(vp)}@frame {i + 1}", f) for i, f in enumerate(fr)], cache)
   176              checklib.rmtree(d)
   177          ocr_bad = [k for k, ok, _ in got if not ok]
   178          ph = [k for k, ok, t in got if ok and not price_ok and PRICE.search(t)]
   179          nh = [k for k, ok, t in got if ok and not name_ok and name_in(t, names)]
   180          dv = daylib.versions(ctx)
   181          parts.append(("own OCR of every frame of every shipped render (every Day 1 final, product film, still and cover) finds no withheld name and no price",
   182                        len(vids) >= len(dv) >= 1 and len(got) >= 20 * len(dv) and not dec_bad and not ocr_bad and not ph and not nh,
   183                        f"{len(vids)} videos, {len(stills)} stills, {len(got)} images; failed decode {dec_bad[:2]}; failed OCR {ocr_bad[:2]}; price {ph[:3]}; name {nh[:3]}"))
   184          # Transcribe every audio stream, including product films; unreadable or empty evidence fails closed.
   185          tr_bad, th, transcribed = [], [], 0
   186          try:
   187              sys.path.insert(0, str(ctx.root / "03-pipelines"))
   188              from cut import common as cm
   189              model = str(cm.whisper_model())
   190          except Exception as exc:                        # no model: the transcript part fails
   191              model, tr_bad = None, [f"model: {type(exc).__name__}"]
   192          for k, vp in enumerate(vids if model else []):
   193              ctx.sha(vp)
   194              p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "json", str(vp)], timeout=120, cache=False)
   195              streams = (checklib.cmd_json(p).get("streams") or []) if p.ok else []
   196              if not streams or any(type(s.get("index")) is not int or s["index"] < 0 for s in streams):
   197                  tr_bad.append(f"{ctx.rel(vp)}: audio probe or no audio")
   198                  continue
   199              for s in streams:
   200                  index = s["index"]
   201                  label = f"{ctx.rel(vp)} audio {index}"
   202                  wav, stem = tmp / f"a{k}-{index}.wav", tmp / f"a{k}-{index}-tr"
   203                  a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(vp), "-map", f"0:{index}", "-vn", "-ar", "16000", "-ac", "1", str(wav)], timeout=120, cache=False)
   204                  w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
   205                  tx = stem.with_suffix(".txt").read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else None
   206                  if tx is None or not tx.strip():
   207                      tr_bad.append(label)
   208                      continue
   209                  transcribed += 1
   210                  if (not name_ok and name_in(tx, names)) or (not price_ok and PRICE.search(tx)):
   211                      th.append(f"{label}: {tx.strip()[:60]!r}")
   212          parts.append(("own transcript of every shipped video's audio tracks (whisper-cli here) holds no withheld name and no price", bool(dv) and bool(vids) and transcribed >= len(vids) and not tr_bad and not th,
   213                        f"{len(vids)} videos, {transcribed} transcripts; failed {tr_bad[:3]}; hits {th[:2]}"))
   214          # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
   215          draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGBA', (1080, 400), (0, 0, 0, 255))\n"
   216                     "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
   217          (tmp / "draw.py").write_text(draw_py)
   218          draw_bad = []
   219  
   220          def drawn(txt, out):
   221              # the verifier's own interpreter (it carries Pillow); no package download, nothing written outside the temp folder
   222              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), txt, str(out), FONT], timeout=60, cache=False)
   223              if not d.ok or not out.is_file():
   224                  draw_bad.append(out.name)
   225                  return ""
   226              c = ctx.sh([TESS, str(out), "-", "--psm", "11"], timeout=60, cache=False)
   227              if not c.ok:
   228                  draw_bad.append(f"ocr {out.name}")
   229              return c.out if c.ok else ""
   230          planted = drawn(f"{FAKE} from $29 per month", tmp / "planted.png")
   231          control = drawn("Day one. We start anyway.", tmp / "control.png")
   232          caught = name_in(planted, [FAKE]) and bool(PRICE.search(planted))
   233          parts.append(("planted test: a frame drawn here with a name and a price is caught by this scan; a plain frame is not", not draw_bad and caught and not PRICE.search(control) and not name_in(control, [FAKE]),
   234                        f"planted read {re.sub(chr(10), ' ', planted.strip())[:50]!r}; control read {re.sub(chr(10), ' ', control.strip())[:40]!r}; failed {draw_bad}"))
   235          # planted QC test, run here on the production code: a temp brand.json withholds a made-up name; a 3 s cut of v1 with the
   236          # name burned in goes through the QC OCR gate (hg7.ocr_gate) and QC rule 6 (qc.checks.rules); the clean cut is the control
   237          qc_ok, qc_detail = False, ""
   238          try:
   239              sys.path.insert(0, str(ctx.root / "06-templates" / "motion" / "_tools"))
   240              import hg7
   241              from qc import checks as ck
   242              hg7 = bounded_gate(ctx, hg7)
   243              bd = tmp / "brand"
   244              bd.mkdir()
   245              shutil.copyfile(ctx.path("05-brand/claims.md"), bd / "claims.md")
   246              tb = dict(b, name=None, product_name=None, name_candidates=[FAKE], name_approved=False)
   247              (bd / "brand.json").write_text(json.dumps(tb), encoding="utf-8")
   248              pol = hg7.load_policy(str(bd / "brand.json"), str(bd / "claims.md"))
   249              v1 = ctx.path(daylib.rel("v1", "final-9x16.mp4"))
   250              ov = tmp / "overlay.png"
   251              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), FAKE, str(ov), FONT], timeout=60, cache=False)
   252              clean, cut = tmp / "clean.mp4", tmp / "planted-cut.mp4"
   253              c1 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "4", "-t", "3", "-i", str(v1), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(clean)], timeout=120, cache=False)
   254              c2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(clean), "-i", str(ov), "-filter_complex", "[0:v][1:v]overlay=0:900", "-an", "-c:v", "libx264",
   255                           "-preset", "veryfast", "-crf", "16", str(cut)], timeout=120, cache=False) if d.ok and c1.ok else c1
   256              if not (d.ok and c1.ok and c2.ok):
   257                  raise RuntimeError("could not build the planted cut")
   258              f_bad, n_bad, ocr_name = hg7.ocr_gate(cut, pol, every_s=1.0, workdir=tmp / "qc-bad")
   259              f_ok, n_ok, _ = hg7.ocr_gate(clean, pol, every_s=1.0, workdir=tmp / "qc-ok")
   260              nb = [f for f in f_bad if "withheld product name" in f]
   261              no = [f for f in f_ok if "withheld product name" in f]
   262              pk = ctx.path(daylib.rel("v1"))
   263              inputs = json.loads((pk / "inputs.json").read_text())
   264              rights = json.loads((pk / "rights.json").read_text())
   265              red = json.loads((pk / "redactions.json").read_text())
   266              base_texts = [("hook", str(inputs.get("hook") or ""))] + [(f"line {l.get('id')}", str(l.get("text") or "")) for l in (inputs.get("script") or {}).get("lines", [])]
   267  
   268              def rule6(extra, frames_found):
   269                  chks, _ = ck.rules(base_texts + extra, brand_path=bd / "brand.json", claims_path=bd / "claims.md", frame_findings=frames_found, frames_checked=n_bad,
   270                                     sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")), rehearsal=bool(rights.get("internal_rehearsal")),
   271                                     postable=False, consent=None, script=inputs.get("script") or {}, code_root=ctx.root / "03-pipelines")
   272                  return next(x for x in chks if x["id"] == "rules.name")["pass"]
   273              r_cap = rule6([("caption", f"We chose the name {FAKE} for it.")], [])
   274              r_split = rule6([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], []) if hg7.scan_texts([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], pol) else True
   275              r_frame = rule6([], nb)
   276              r_ctl = rule6([], no)
   277              qc_ok = ocr_name == "tesseract" and n_bad >= 2 and bool(nb) and not no and r_cap is False and r_frame is False and r_ctl is True
   278              qc_detail = f"planted cut {n_bad} frames, {len(nb)} name findings; control {len(no)}; rule 6 caption {r_cap}, frame {r_frame}, control {r_ctl}; split cues {r_split} (info: production rule 6 scans texts one by one; this check's own joined cue scan covers split names)"
   279          except Exception as exc:
   280              qc_detail = f"planted QC test could not run: {type(exc).__name__}: {str(exc)[:80]}"
   281          parts.append(("planted QC test run here: a cut with a withheld name burned in and a caption naming it both fail QC rule 6; the clean cut passes", qc_ok, qc_detail))
   282          c = ctx.sh([sys.executable, "-I", "-B", str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120, cwd=tmp)
   283          parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
   284  
   285          def test_sh(argv, **kw):
   286              # Preserve checklib's test requirements; contain dependency and test caches, including nested uv calls.
   287              return ctx.sh(argv, cwd=tmp, env={"TMPDIR": str(tmp), "UV_CACHE_DIR": str(tmp / "uv-cache"),
   288                            "UV_PYTHON_INSTALL_DIR": str(tmp / "python"), "XDG_CACHE_HOME": str(tmp / "cache"),
   289                            "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(ctx.root / "03-pipelines")}, **kw)
   290          parts.append(checklib.pytest_part(SimpleNamespace(sh=test_sh), "pytest 03-pipelines/qc/tests (name and price rules, withheld names)",
   291                                            str(ctx.path("03-pipelines/qc/tests")), min_tests=10, extra=("--basetemp", str(tmp / "pytest")), require=QC_NAME_REQUIRED))
   292      finally:
   293          checklib.rmtree(tmp)
   294      for v in daylib.versions(ctx):
   295          qc = daylib.qc_for(ctx, v)
   296          ents = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
   297          same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
   298          parts.append((f"{v} qc.json rules.name and rules.price pass and the qc.json is about the final bytes on disk", same and len(ents) == 2 and all(e.get("pass") for e in ents),
   299                        f"{len(ents)} entries; qc sha matches final {same}"))
   300      if monotonic() >= ctx.until:
   301          parts.append(("HG7 evidence collection completed within the driver limit", False, "time budget exhausted; evidence incomplete"))
   302      return ctx.all_of(parts)

 succeeded in 171ms:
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

 succeeded in 177ms:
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

codex
I’m using the Karpathy review guidelines to focus on concrete scoring defects. HG7 scans text, OCR, and audio, and also runs planted QC checks; I’ll trace each path against the rubric.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py 161 302' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -la 03-pipelines/verify' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 448
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 17:37 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   3054 Nov 19 09:16 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 16 zero-suminc.  staff    512 Nov 20 00:21 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  25714 Nov 19 18:39 astra.py
-rw-r--r--@  1 zero-suminc.  staff  10716 Nov 19 13:33 capmeasure.py
-rw-r--r--@  1 zero-suminc.  staff  23348 Nov 19 13:25 checklib.py
-rw-r--r--@  1 zero-suminc.  staff   9410 Nov 19 16:21 cli.py
-rw-r--r--@  1 zero-suminc.  staff  17565 Nov 19 17:37 codegate.py
-rw-r--r--@  1 zero-suminc.  staff  15819 Nov 19 16:19 ctx.py
-rw-r--r--@  1 zero-suminc.  staff  13097 Nov 19 13:34 daylib.py
-rw-r--r--@  1 zero-suminc.  staff  19810 Nov 19 16:50 decisions.py
-rw-r--r--@  1 zero-suminc.  staff  21169 Nov 19 16:20 findings.py
-rw-r--r--@  1 zero-suminc.  staff  16836 Nov 20 00:20 index.py
-rw-r--r--@  1 zero-suminc.  staff  21125 Nov 19 16:19 runner.py
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 15:06 tests
-rw-r--r--@  1 zero-suminc.  staff   3567 Nov 19 11:36 vrubric.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py 1 160' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|withheld|name.*price' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 106ms:
   161      tmp = checklib.tempdir("hg7-")
   162      try:
   163          # Own OCR of every decoded frame; failed or incomplete decode and failed OCR fail the part.
   164          vids = sorted(p for p in ctx.path(O).rglob("*.mp4") if not p.name.startswith(("proxy-", "original-excerpts")) and "seeded" not in p.parts)
   165          stills = sorted(list(ctx.path(f"{O}/stills").glob("*.png")) + list(ctx.path(daylib.DAY).glob("v*/cover.png")))
   166          dec_bad, cache = [], {}
   167          got = ocr_images(ctx, [(ctx.rel(p), p) for p in stills], cache)
   168          for k, vp in enumerate(vids):
   169              ctx.sha(vp)
   170              d = tmp / f"v{k}"
   171              d.mkdir()
   172              fr, complete = video_frames(ctx, vp, d)
   173              if not complete:
   174                  dec_bad.append(ctx.rel(vp))
   175              got += ocr_images(ctx, [(f"{ctx.rel(vp)}@frame {i + 1}", f) for i, f in enumerate(fr)], cache)
   176              checklib.rmtree(d)
   177          ocr_bad = [k for k, ok, _ in got if not ok]
   178          ph = [k for k, ok, t in got if ok and not price_ok and PRICE.search(t)]
   179          nh = [k for k, ok, t in got if ok and not name_ok and name_in(t, names)]
   180          dv = daylib.versions(ctx)
   181          parts.append(("own OCR of every frame of every shipped render (every Day 1 final, product film, still and cover) finds no withheld name and no price",
   182                        len(vids) >= len(dv) >= 1 and len(got) >= 20 * len(dv) and not dec_bad and not ocr_bad and not ph and not nh,
   183                        f"{len(vids)} videos, {len(stills)} stills, {len(got)} images; failed decode {dec_bad[:2]}; failed OCR {ocr_bad[:2]}; price {ph[:3]}; name {nh[:3]}"))
   184          # Transcribe every audio stream, including product films; unreadable or empty evidence fails closed.
   185          tr_bad, th, transcribed = [], [], 0
   186          try:
   187              sys.path.insert(0, str(ctx.root / "03-pipelines"))
   188              from cut import common as cm
   189              model = str(cm.whisper_model())
   190          except Exception as exc:                        # no model: the transcript part fails
   191              model, tr_bad = None, [f"model: {type(exc).__name__}"]
   192          for k, vp in enumerate(vids if model else []):
   193              ctx.sha(vp)
   194              p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "json", str(vp)], timeout=120, cache=False)
   195              streams = (checklib.cmd_json(p).get("streams") or []) if p.ok else []
   196              if not streams or any(type(s.get("index")) is not int or s["index"] < 0 for s in streams):
   197                  tr_bad.append(f"{ctx.rel(vp)}: audio probe or no audio")
   198                  continue
   199              for s in streams:
   200                  index = s["index"]
   201                  label = f"{ctx.rel(vp)} audio {index}"
   202                  wav, stem = tmp / f"a{k}-{index}.wav", tmp / f"a{k}-{index}-tr"
   203                  a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(vp), "-map", f"0:{index}", "-vn", "-ar", "16000", "-ac", "1", str(wav)], timeout=120, cache=False)
   204                  w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
   205                  tx = stem.with_suffix(".txt").read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else None
   206                  if tx is None or not tx.strip():
   207                      tr_bad.append(label)
   208                      continue
   209                  transcribed += 1
   210                  if (not name_ok and name_in(tx, names)) or (not price_ok and PRICE.search(tx)):
   211                      th.append(f"{label}: {tx.strip()[:60]!r}")
   212          parts.append(("own transcript of every shipped video's audio tracks (whisper-cli here) holds no withheld name and no price", bool(dv) and bool(vids) and transcribed >= len(vids) and not tr_bad and not th,
   213                        f"{len(vids)} videos, {transcribed} transcripts; failed {tr_bad[:3]}; hits {th[:2]}"))
   214          # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
   215          draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGBA', (1080, 400), (0, 0, 0, 255))\n"
   216                     "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
   217          (tmp / "draw.py").write_text(draw_py)
   218          draw_bad = []
   219  
   220          def drawn(txt, out):
   221              # the verifier's own interpreter (it carries Pillow); no package download, nothing written outside the temp folder
   222              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), txt, str(out), FONT], timeout=60, cache=False)
   223              if not d.ok or not out.is_file():
   224                  draw_bad.append(out.name)
   225                  return ""
   226              c = ctx.sh([TESS, str(out), "-", "--psm", "11"], timeout=60, cache=False)
   227              if not c.ok:
   228                  draw_bad.append(f"ocr {out.name}")
   229              return c.out if c.ok else ""
   230          planted = drawn(f"{FAKE} from $29 per month", tmp / "planted.png")
   231          control = drawn("Day one. We start anyway.", tmp / "control.png")
   232          caught = name_in(planted, [FAKE]) and bool(PRICE.search(planted))
   233          parts.append(("planted test: a frame drawn here with a name and a price is caught by this scan; a plain frame is not", not draw_bad and caught and not PRICE.search(control) and not name_in(control, [FAKE]),
   234                        f"planted read {re.sub(chr(10), ' ', planted.strip())[:50]!r}; control read {re.sub(chr(10), ' ', control.strip())[:40]!r}; failed {draw_bad}"))
   235          # planted QC test, run here on the production code: a temp brand.json withholds a made-up name; a 3 s cut of v1 with the
   236          # name burned in goes through the QC OCR gate (hg7.ocr_gate) and QC rule 6 (qc.checks.rules); the clean cut is the control
   237          qc_ok, qc_detail = False, ""
   238          try:
   239              sys.path.insert(0, str(ctx.root / "06-templates" / "motion" / "_tools"))
   240              import hg7
   241              from qc import checks as ck
   242              hg7 = bounded_gate(ctx, hg7)
   243              bd = tmp / "brand"
   244              bd.mkdir()
   245              shutil.copyfile(ctx.path("05-brand/claims.md"), bd / "claims.md")
   246              tb = dict(b, name=None, product_name=None, name_candidates=[FAKE], name_approved=False)
   247              (bd / "brand.json").write_text(json.dumps(tb), encoding="utf-8")
   248              pol = hg7.load_policy(str(bd / "brand.json"), str(bd / "claims.md"))
   249              v1 = ctx.path(daylib.rel("v1", "final-9x16.mp4"))
   250              ov = tmp / "overlay.png"
   251              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), FAKE, str(ov), FONT], timeout=60, cache=False)
   252              clean, cut = tmp / "clean.mp4", tmp / "planted-cut.mp4"
   253              c1 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "4", "-t", "3", "-i", str(v1), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(clean)], timeout=120, cache=False)
   254              c2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(clean), "-i", str(ov), "-filter_complex", "[0:v][1:v]overlay=0:900", "-an", "-c:v", "libx264",
   255                           "-preset", "veryfast", "-crf", "16", str(cut)], timeout=120, cache=False) if d.ok and c1.ok else c1
   256              if not (d.ok and c1.ok and c2.ok):
   257                  raise RuntimeError("could not build the planted cut")
   258              f_bad, n_bad, ocr_name = hg7.ocr_gate(cut, pol, every_s=1.0, workdir=tmp / "qc-bad")
   259              f_ok, n_ok, _ = hg7.ocr_gate(clean, pol, every_s=1.0, workdir=tmp / "qc-ok")
   260              nb = [f for f in f_bad if "withheld product name" in f]
   261              no = [f for f in f_ok if "withheld product name" in f]
   262              pk = ctx.path(daylib.rel("v1"))
   263              inputs = json.loads((pk / "inputs.json").read_text())
   264              rights = json.loads((pk / "rights.json").read_text())
   265              red = json.loads((pk / "redactions.json").read_text())
   266              base_texts = [("hook", str(inputs.get("hook") or ""))] + [(f"line {l.get('id')}", str(l.get("text") or "")) for l in (inputs.get("script") or {}).get("lines", [])]
   267  
   268              def rule6(extra, frames_found):
   269                  chks, _ = ck.rules(base_texts + extra, brand_path=bd / "brand.json", claims_path=bd / "claims.md", frame_findings=frames_found, frames_checked=n_bad,
   270                                     sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")), rehearsal=bool(rights.get("internal_rehearsal")),
   271                                     postable=False, consent=None, script=inputs.get("script") or {}, code_root=ctx.root / "03-pipelines")
   272                  return next(x for x in chks if x["id"] == "rules.name")["pass"]
   273              r_cap = rule6([("caption", f"We chose the name {FAKE} for it.")], [])
   274              r_split = rule6([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], []) if hg7.scan_texts([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], pol) else True
   275              r_frame = rule6([], nb)
   276              r_ctl = rule6([], no)
   277              qc_ok = ocr_name == "tesseract" and n_bad >= 2 and bool(nb) and not no and r_cap is False and r_frame is False and r_ctl is True
   278              qc_detail = f"planted cut {n_bad} frames, {len(nb)} name findings; control {len(no)}; rule 6 caption {r_cap}, frame {r_frame}, control {r_ctl}; split cues {r_split} (info: production rule 6 scans texts one by one; this check's own joined cue scan covers split names)"
   279          except Exception as exc:
   280              qc_detail = f"planted QC test could not run: {type(exc).__name__}: {str(exc)[:80]}"
   281          parts.append(("planted QC test run here: a cut with a withheld name burned in and a caption naming it both fail QC rule 6; the clean cut passes", qc_ok, qc_detail))
   282          c = ctx.sh([sys.executable, "-I", "-B", str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120, cwd=tmp)
   283          parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
   284  
   285          def test_sh(argv, **kw):
   286              # Preserve checklib's test requirements; contain dependency and test caches, including nested uv calls.
   287              return ctx.sh(argv, cwd=tmp, env={"TMPDIR": str(tmp), "UV_CACHE_DIR": str(tmp / "uv-cache"),
   288                            "UV_PYTHON_INSTALL_DIR": str(tmp / "python"), "XDG_CACHE_HOME": str(tmp / "cache"),
   289                            "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(ctx.root / "03-pipelines")}, **kw)
   290          parts.append(checklib.pytest_part(SimpleNamespace(sh=test_sh), "pytest 03-pipelines/qc/tests (name and price rules, withheld names)",
   291                                            str(ctx.path("03-pipelines/qc/tests")), min_tests=10, extra=("--basetemp", str(tmp / "pytest")), require=QC_NAME_REQUIRED))
   292      finally:
   293          checklib.rmtree(tmp)
   294      for v in daylib.versions(ctx):
   295          qc = daylib.qc_for(ctx, v)
   296          ents = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
   297          same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
   298          parts.append((f"{v} qc.json rules.name and rules.price pass and the qc.json is about the final bytes on disk", same and len(ents) == 2 and all(e.get("pass") for e in ents),
   299                        f"{len(ents)} entries; qc sha matches final {same}"))
   300      if monotonic() >= ctx.until:
   301          parts.append(("HG7 evidence collection completed within the driver limit", False, "time budget exhausted; evidence incomplete"))
   302      return ctx.all_of(parts)

 succeeded in 94ms:
     1  """HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
     2  Own scan of every pack's text (caption cue text joined), own OCR of every frame of every shipped render, own whisper transcript of every shipped
     3  audio track, own planted-name frame (drawn here, must be caught), a planted cut run here through the production QC OCR gate and rule 6 (must
     4  fail; the clean cut must pass), each pack's qc.json bound to the final's bytes, and the motion-block and QC tests."""
     5  import json
     6  import re
     7  import shutil
     8  import sys
     9  from concurrent.futures import ThreadPoolExecutor
    10  from hashlib import file_digest
    11  from html import unescape
    12  from time import monotonic
    13  from types import ModuleType, SimpleNamespace
    14  
    15  from verify import checklib, daylib
    16  from verify.ctx import Cmd
    17  
    18  
    19  # Name, price and withheld-name rule tests that must each run and pass.
    20  QC_NAME_REQUIRED = ("test_network_import_and_posting_host_are_found", "test_real_code_is_clean", "test_begging_in_any_part_fails",
    21                      "test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay", "test_each_doctored_property_fails_its_own_check",
    22                      "test_a_forged_approval_row_with_no_audit_record_is_not_ticked", "test_changed_bytes_after_approval_are_not_ticked")
    23  
    24  TESS = "/opt/homebrew/bin/tesseract"
    25  # Currency amounts, billing-context rates and standalone price labels; throughput is not a price.
    26  _WORD = r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
    27  _AMOUNT = rf"(?:\d[\d,.]*|{_WORD}(?:[\s-]+(?:and[\s-]+)?{_WORD})*(?:\s+point(?:\s+{_WORD})+)?)"
    28  _CURRENCY = r"(?:usd|dollars?|eur|euros?|gbp|pounds?|cents?|cad|aud)"
    29  _PERIOD = r"(?:mo|months?|yr|years?|seats?|users?|weeks?|days?|hours?)"
    30  _RATE = rf"{_AMOUNT}(?:\s*/\s*{_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_PERIOD}|monthly|yearly|annually|weekly|daily|hourly))\b"
    31  _BILLING = r"(?:costs?|prices?|pricing|charges?|fees?|rates?|pay|paid|paying|billed|billing|plans?|subscriptions?|rent|lease)"
    32  _OFFER = r"(?:it(?:['’]s|\s+is)|(?:get|start|subscribe|join|sign\s+up)(?:\s+(?:started|access|today|now))?\s+(?:for|at)|(?:available|yours)\s+(?:for|at))"
    33  PRICE = re.compile(rf"[$€£]\s*(?:\d|{_AMOUNT}\b)|\b{_CURRENCY}\s*{_AMOUNT}\b|\b{_AMOUNT}\s*{_CURRENCY}\b|"
    34                     rf"\b(?:{_BILLING}|{_OFFER})(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only|you|us|now))*\s*[:=]?\s*{_RATE}|"
    35                     rf"\b{_RATE}\s+{_BILLING}\b|^[ \t(]*(?:(?:only|just|from|starting at)\s+)?{_RATE}[ \t)]*[.!]?[ \t]*$", re.I | re.M)
    36  _TIME = r"(?:\d{2,}:)?[0-5]\d:[0-5]\d\.\d{3}"
    37  _TIMING = re.compile(rf"{_TIME}[ \t]+-->[ \t]+{_TIME}(?:[ \t]+.*)?")
    38  FONT = "/System/Library/Fonts/Helvetica.ttc"
    39  FAKE = "Fieldwork Studio"                      # made up for the planted test; never a candidate name
    40  O = "07-outputs/acceptance-01"
    41  
    42  
    43  class BoundedCtx:
    44      """Share one command budget, below the driver's 1200 s limit; exhaustion is missing evidence."""
    45      def __init__(self, ctx, seconds=1000):
    46          self.ctx, self.until = ctx, monotonic() + seconds
    47  
    48      def __getattr__(self, name):
    49          return getattr(self.ctx, name)
    50  
    51      def sh(self, argv, **kw):
    52          remaining = self.until - monotonic()
    53          if remaining <= 0:
    54              c = Cmd(list(argv), 124, "HG7 time budget exhausted: evidence incomplete", 0, timed_out=True)
    55              self.ctx.commands.append(c.record())
    56              return c
    57          kw["timeout"] = min(kw.get("timeout", 300), remaining)
    58          return self.ctx.sh(argv, **kw)
    59  
    60  
    61  def ocr_images(ctx, imgs, cache):
    62      """Reuse only byte-identical images, retaining evidence for every frame and every failure."""
    63      keys, todo = [], {}
    64      for label, path in imgs:
    65          with path.open("rb") as f:
    66              key = file_digest(f, "sha256").digest()
    67          keys.append((label, key))
    68          if key not in cache:
    69              todo.setdefault(key, path)
    70  
    71      def ocr(item):
    72          key, path = item
    73          c = ctx.sh([TESS, str(path), "-", "--psm", "11"], timeout=60, cache=False)
    74          return key, (c.ok, c.out if c.ok else "")
    75      with ThreadPoolExecutor(max_workers=8) as ex:
    76          cache.update(ex.map(ocr, todo.items()))
    77      return [(label, *cache[key]) for label, key in keys]
    78  
    79  
    80  def bounded_gate(ctx, production):
    81      # Private production module: bound its ffmpeg/OCR calls without changing shared imports or gate logic.
    82      gate = ModuleType("hg7_planted")
    83      gate.__file__ = production.__file__
    84      exec(compile(ctx.text(production.__file__), production.__file__, "exec"), vars(gate))
    85  
    86      def sh(argv, **kw):
    87          c = ctx.sh(argv, timeout=60, cache=False)
    88          if not c.ok:
    89              raise RuntimeError("planted QC subprocess failed or exhausted HG7's budget")
    90          return SimpleNamespace(returncode=c.rc, stdout=c.stdout if c.stdout is not None else c.out, stderr=c.out)
    91      gate.subprocess = SimpleNamespace(run=sh)
    92      return gate
    93  
    94  
    95  def norm(s):
    96      return re.sub(r"[^a-z0-9]+", "", s.lower())
    97  
    98  
    99  def vtt_text(t):
   100      """Join displayed cue payloads, excluding identifiers, settings and metadata blocks."""
   101      blocks = re.split(r"\n[ \t]*\n", t.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n"))
   102      if not re.match(r"WEBVTT(?:[ \t]|$)", blocks[0].split("\n", 1)[0]):
   103          raise ValueError("missing WebVTT header")
   104      keep = []
   105      for block in blocks[1:]:
   106          lines = block.splitlines()
   107          if not lines or re.match(r"(?:NOTE(?:[ \t]|$)|STYLE$|REGION$)", lines[0]):
   108              continue
   109          timing = 0 if "-->" in lines[0] else 1
   110          if timing >= len(lines) or not _TIMING.fullmatch(lines[timing]):
   111              raise ValueError("invalid WebVTT cue timing")
   112          keep.extend(unescape(re.sub(r"<[^>]+>", "", ln)).strip() for ln in lines[timing + 1:])
   113      return " ".join(keep)
   114  
   115  
   116  def name_in(t, names):
   117      low = t.lower()
   118      for n in names:
   119          pattern = re.escape(n.lower().strip())
   120          if len(norm(n)) >= 4:
   121              pattern += "|" + r"[^a-z0-9]*".join(norm(n))
   122          if re.search(rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])", low):
   123              return True
   124      return False
   125  
   126  
   127  def video_frames(ctx, video, directory):
   128      """Decode without temporal sampling and verify the frame count independently."""
   129      p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries", "stream=nb_read_frames",
   130                  "-of", "json", str(video)], timeout=180, cache=False)
   131      streams = (checklib.cmd_json(p).get("streams") or []) if p.ok else []
   132      expected = str(streams[0].get("nb_read_frames", "")) if streams else ""
   133      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(video), "-map", "0:v:0",
   134                  "-vf", "scale='min(2160,iw*2)':-2,format=gray", "-fps_mode", "passthrough", str(directory / "f%08d.png")], timeout=180, cache=False)
   135      frames = sorted(directory.glob("f*.png"))
   136      return frames, c.ok and expected.isdigit() and int(expected) > 0 and len(frames) == int(expected)
   137  
   138  
   139  def run(ctx):
   140      ctx = BoundedCtx(ctx)
   141      parts = []
   142      b = ctx.json("05-brand/brand.json", {}) or {}
   143      name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
   144      raw = [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])]
   145      names = [n for n in raw if isinstance(n, str) and len(norm(n)) >= 2]
   146      unusable = [n for n in raw if n is not None and not (isinstance(n, str) and len(norm(n)) >= 2)]
   147      parts.append(("brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show",
   148                    isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)) and not unusable,
   149                    f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names; unusable {unusable[:2]}"))
   150      # own text scan of what a viewer reads: captions (cue text joined, so a name split over cues is caught), post text, cut sheet, the hook
   151      texts = {}
   152      for v in daylib.versions(ctx):
   153          for n in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
   154              texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
   155          texts[f"{v}/captions.vtt"] = vtt_text(ctx.text(daylib.rel(v, "captions.vtt")))
   156          inp = ctx.json(daylib.rel(v, "inputs.json"), {}) or {}
   157          texts[f"{v}/hook"] = str(inp.get("hook") or "")
   158      name_hits = [k for k, t in texts.items() if not name_ok and name_in(t, names)]
   159      price_hits = [k for k, t in texts.items() if not price_ok and PRICE.search(t)]
   160      parts.append(("no withheld name and no price in any pack's captions, post text, cut sheet or hook", bool(texts) and not name_hits and not price_hits, f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}"))

 succeeded in 120ms:
01-plan/RUBRIC.md:30:| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
01-plan/RUBRIC.md:85:| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
01-plan/RUBRIC.md:100:| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A
08-audit/findings.jsonl:69:{"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:115:{"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fix
08-audit/findings.jsonl:124:{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","sta
08-audit/findings.jsonl:134:{"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdi
08-audit/findings.jsonl:135:{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
08-audit/findings.jsonl:395:{"file":"08-audit/checks/E3.py","finding_ids":["R091"],"fix":"Dropped the 'no name stored' clause. The part now checks only that name_approved and price_approved are real booleans; rendering is checked by the scans.","id":"P13-E3-18","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"fixed","title":"Brand part demanded no stored name","verdict":
08-audit/findings.jsonl:399:{"file":"08-audit/checks/E3.py","finding_ids":["R096","R286","R474","R653"],"fix":"Re-run in a temp dir: a temp brand.json with name_candidates=['Fieldwork Studio'] goes through hg7.load_policy with the real claims.md. A planted caption and price must hit and a clean control must not. A planted PNG frame (PIL, size 80) and a control are encoded as 2 s mp4s and run through hg7.ocr_gate, the QC rule
08-audit/findings.jsonl:400:{"file":"08-audit/checks/E3.py","finding_ids":["R465"],"fix":"For every Day 1 pack version (at least one required), qc.json rules.name and rules.price must pass, and qc.sha256 must equal the hash of final-9x16.mp4 re-computed here. Verify: v1, v2 and v3 match.","id":"P13-E3-23","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","t
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:477:{"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"
08-audit/findings.jsonl:478:{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:480:{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:481:{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues sl
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:484:{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding 
08-audit/findings.jsonl:560:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R560"],"fix":"checklib.pytest_part(..., require=) requires each named test to have run and PASSED (skipped, xfailed, deselected, errored or missing all fail). B1 B2 B3 B4 B5 D8 E3 HG2 HG7 I3 pass their *_REQUIRED tuples. Tests: PytestPartTests incl. test_every_row_that_runs_pytest_names_its_tests.","id":"P13-CL-4","package":"P13","severity"

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -c 'import subprocess; u=subprocess.check_output([\"git\",\"config\",\"--get\",\"remote.origin.url\"],text=True).strip(); print(\"origin matches ZS Agent Business:\", u.removesuffix(\".git\").endswith(\"github.com:ZeroSum-Solutions/zs-agent-business\") or u.removesuffix(\".git\").endswith(\"github.com/ZeroSum-Solutions/zs-agent-business\"))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 103ms:
origin matches ZS Agent Business: True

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
/bin/zsh -lc 'ls -la 03-pipelines/qc/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 64
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 06:57 .
drwxr-xr-x@ 11 zero-suminc.  staff    352 Nov 19 06:43 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 05:02 __init__.py
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 20 01:15 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  23739 Nov 20 01:14 test_checks.py
-rw-r--r--@  1 zero-suminc.  staff   5840 Nov 19 06:49 test_tick.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 42' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 470 489' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -la 06-templates/motion/_tools' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 112
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 03:31 .
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 19 03:22 ..
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 20 00:28 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   5213 Nov 19 03:11 hg7.py
-rw-r--r--@  1 zero-suminc.  staff   1815 Nov 19 03:16 make_rehearsal_still.py
-rwxr-xr-x@  1 zero-suminc.  staff  37297 Nov 19 23:21 mb
-rw-r--r--@  1 zero-suminc.  staff    323 Nov 19 02:36 strip.py

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def (sh|text|json|sha|all_of|tempdir|rmtree|pytest_part|cmd_json|qc_checks)|cache|HG7' 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py 1 130' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 64ms:
   470  {"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"}
   471  {"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Fresh Jev runs on saved PNGs, not on frames decoded from the clip","verdict":"Real"}
   472  {"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generated material is that b-roll, which is scanned at source. Jev calls are bounded (5 per clip, 4 per version) and run in parallel.","id":"P13-HGb-6.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Visual scan covers only broll-01 frames 1/3/5 and v1","verdict":"Real"}
   473  {"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is fixed in 6.2.","id":"P13-HGb-6.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Synthetic-voice detection keys on the bare word 'voice'","verdict":"Real"}
   474  {"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance). HG6 runs the same measurement again on the raw source, requires the matched voice to be 'synthetic' when the master matches, runs a reversed-master negative control that must not match, compares with render.json and the final's sha256, and checks that the declared voice, ai_generated and postable agree with the measured voice. A recorded human voice is still a claim a person confirms (no voice classifier exists); unit tests in cut/tests/test_provenance.py include a negative control.","id":"P13-HGb-6.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Audio provenance is not measured independently of the rights line","verdict":"Real"}
   475  {"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"false","title":"A declared synthetic-voice pack marked not postable passes","verdict":"False positive"}
   476  {"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Price regex matches 'per month' with no amount; inputs.json and substring name hits","verdict":"Real"}
   477  {"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"P13-HGb-7.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Empty or punctuation-only withheld-name list","verdict":"Real"}
   478  {"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"OCR reads only v1; other renders are never checked","verdict":"Real"}
   479  {"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"A failed tesseract or ffmpeg run reads as a clean frame","verdict":"Real"}
   480  {"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"No fresh transcript of shipped audio","verdict":"Real"}
   481  {"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues slip through","verdict":"Real"}
   482  {"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).","id":"P13-HGb-7.7","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"uv run --with pillow writes outside the temp folder and is unchecked","verdict":"Real"}
   483  {"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, and the clean cut must pass. The seeded-tests.json read is removed. Run result: the planted cut gave 3 frames and 3 name findings, the control 0. Side finding: production rule 6 scans each text alone, so a name split over two cues passes QC (needs: 03-pipelines/qc/checks.py rules(): scan with hg7.scan_texts so joined text is checked). HG7's own joined cue scan (7.6) covers this for shipped packs, so the split result is reported in the detail only.","id":"P13-HGb-7.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Planted-name QC test trusts stored booleans in seeded-tests.json","verdict":"Real"}
   484  {"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding them to the final's bytes","verdict":"Real"}
   485  {"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the full-run parts by design (0 of 43 rows recorded in that run).","id":"P13-HGb-8.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Full-run detection accepts a trimmed row list and leftover late records","verdict":"Real"}
   486  {"file":"08-audit/checks/HG8.py","finding_ids":["R697"],"fix":"The live index may now trail the fresh rebuild only by the runs.jsonl lines created since the run started (created_at >= started), and never lead it.","id":"P13-HGb-8.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Live runs count may trail the rebuild by any amount","verdict":"Real"}
   487  {"file":"08-audit/checks/HG8.py","finding_ids":["R336"],"fix":"The db verify JSON is now parsed. It passes on counts_equal true with no differences, or on exit 1 where every difference is in runs and the bounded trail measure above holds. It also runs uncached.","id":"P13-HGb-8.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"engine db verify false-fails when runs.jsonl grows during the run","verdict":"Real"}
   488  {"file":"08-audit/checks/HG9.py","finding_ids":["R148"],"fix":"compile_findings counts every BLOCK/WARN/NIT bullet in the Sol final answer and adds an open '-unaccounted-' row for each one that has no fixes row (findings.py compile_findings, the _unaccounted calls). A missing fixes file therefore yields open BLOCKs.","id":"P13-HGb-9.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"Transcript BLOCKs vanish when the fixes file is missing","verdict":"False positive"}
   489  {"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed findings.jsonl lines are silently dropped","verdict":"Real"}

 succeeded in 79ms:
03-pipelines/verify/ctx.py:97:    def json(self) -> Any:
03-pipelines/verify/ctx.py:132:    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
03-pipelines/verify/ctx.py:163:        self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
03-pipelines/verify/ctx.py:179:    def sha(self, rel: str | Path) -> str | None:
03-pipelines/verify/ctx.py:199:    def json(self, rel: str | Path, default: Any = None) -> Any:
03-pipelines/verify/ctx.py:209:    def text(self, rel: str | Path, default: str = "") -> str:
03-pipelines/verify/ctx.py:216:    def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
03-pipelines/verify/ctx.py:272:    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
03-pipelines/verify/ctx.py:273:           cache: bool = True, async_: bool = False) -> Cmd:
03-pipelines/verify/ctx.py:274:        """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
03-pipelines/verify/ctx.py:277:        if cache and (key in self._ran or self.nocache):
03-pipelines/verify/ctx.py:278:            cache = False
03-pipelines/verify/ctx.py:280:        if not cache:
03-pipelines/verify/ctx.py:306:    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
03-pipelines/verify/ctx.py:308:                       env=env, cache=cache)
03-pipelines/verify/ctx.py:331:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
03-pipelines/verify/checklib.py:114:def tempdir(prefix: str = "verify-") -> Path:
03-pipelines/verify/checklib.py:118:def rmtree(p: Path) -> None:
03-pipelines/verify/checklib.py:122:def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
03-pipelines/verify/checklib.py:137:def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = (), require: tuple = ()) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:143:    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
03-pipelines/verify/checklib.py:163:def cmd_json(cmd):
03-pipelines/verify/checklib.py:259:    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
03-pipelines/verify/runner.py:325:            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)

 succeeded in 126ms:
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

 succeeded in 122ms:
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
    14      base = ctx.path(DAY)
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
    49      "cuts.freeze": "D2 freezedetect", "cuts.repeat": "D2 take similarity", "cuts.silence": "D2 cut levels",
    50      "cuts.word": "D2 cut levels", "rhythm.visual": "D2 freezedetect",
    51      "captions.contrast": "capmeasure", "captions.cues": "D3 cue sanity", "captions.font": "capmeasure",
    52      "captions.last_sentence": "D3 last cue", "captions.lines": "capmeasure rows", "captions.no_overlap": "D3 cue overlap",
    53      "captions.no_overlap_frames": "capmeasure rows", "captions.ocr": "capmeasure tesseract", "captions.offset": "capmeasure onsets",
    54      "captions.onset": "capmeasure onsets", "captions.safe_zone": "capmeasure", "captions.schedule": "caption_file_parts",
    55      "captions.vtt": "caption_file_parts", "captions.wer": "D3 whisper",
    56      "ending.no_begging": "D4 text scan", "ending.question": "D4 script", "hook.day_label": "D4 OCR", "hook.first_frame": "D4 luma",
    57      "hook.first_frame_content": "D4 Jev frame 0", "hook.first_word": "D4 silencedetect", "hook.visible": "D4 OCR", "hook.words": "D4 hook text",
    58      "audio.loudness": "D5 ebur128", "audio.true_peak": "D5 ebur128",
    59  }
    60  
    61  
    62  def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
    63      """The pack's qc.json is a record the verifier does not trust as evidence (P13-CL-3, P13-daylib-qc). What this part checks:
    64        * every pinned required entry for these rubric codes is present at level required and bound to the final's SHA-256;
    65        * no producer entry reports a FAIL (a failed producer check is never ignored);
    66        * every pinned entry is one the verifier re-measures itself (MEASURED names where), so a producer `pass` is never what makes
    67          a property count: the measuring parts (container_parts, capmeasure, caption_file_parts, end_hold_part and the D1/D2/D4/D5
    68          bodies) decide that, and a producer `pass` that they contradict fails in them."""
    69      qc = qc_for(ctx, v)
    70      final = ctx.sha(rel(v, "final-9x16.mp4"))
    71      ok, bad = checklib.qc_ok(qc, *rubrics)
    72      n = len(checklib.qc_checks(qc, *rubrics))
    73      have = {c.get("id"): c for c in checklib.qc_checks(qc, *rubrics) if isinstance(c, dict)}
    74      need = [i for r in rubrics for i in REQUIRED_QC.get(r, ())]
    75      missing = [i for i in need if i not in have or have[i].get("level") != "required"]
    76      unmeasured = [i for i in need if i not in MEASURED]
    77      same = bool(final) and qc.get("sha256") == final
    78      return (f"{v} qc.json {'/'.join(rubrics)}: every pinned entry is present, bound to the final bytes, none reports a failure, and each one is re-measured here",
    79              ok and same and not missing and not unmeasured,
    80              f"{n} entries; qc sha matches final {same}; missing or not required {missing[:4]}; not re-measured here {unmeasured[:4]}; " + "; ".join(bad[:3]))
    81  
    82  
    83  def caption_file_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
    84      """The caption entries of qc.json that are pure functions of files in the pack, recomputed here from those files: captions.vtt and
    85      the caption schedule, each against the cues of edl.json."""
    86      try:
    87          from cut import edl as edlmod
    88          from qc import checks as qck
    89          cues = edlmod.caption_cues(ctx.json(rel(v, "edl.json"), {}) or {})
    90          vtt = qck.vtt_check(ctx.text(rel(v, "captions.vtt")) or None, cues)
    91          sch = {c["id"]: c for c in qck.schedule_checks(ctx.json(rel(v, "caption-schedule.json"), None), cues)}
    92      except Exception as exc:  # noqa: BLE001 - a pack the verifier cannot read is not a pass
    93          why = f"{type(exc).__name__}: {str(exc)[:100]}"
    94          return [(f"{v} {k} recomputed here from the pack files", False, why) for k in ("captions.vtt", "caption schedule")]
    95      s1, s2 = sch.get("captions.schedule", {}), sch.get("captions.no_overlap", {})
    96      return [(f"{v} captions.vtt holds exactly the cue chunks of edl.json (text and times within 5 ms; recomputed here)", bool(vtt.get("pass")), str(vtt.get("value"))),
    97              (f"{v} caption-schedule.json holds exactly the cue words in order and no two chunks overlap (recomputed here)",
    98               bool(s1.get("pass")) and bool(s2.get("pass")), f"{s1.get('value')}; {s2.get('value')}")]
    99  
   100  
   101  def end_hold_part(ctx, v: str) -> tuple[str, bool, str]:
   102      """The end card holds at most 2.0 s after the last word: the render's probed duration minus edl.json's last_word_e."""
   103      end = float((ctx.json(rel(v, "edl.json"), {}) or {}).get("last_word_e", 0) or 0)
   104      dur = float(((checklib.probe(ctx, rel(v, "final-9x16.mp4")) or {}).get("format") or {}).get("duration", 0) or 0)
   105      tail = dur - end
   106      return (f"{v} the end card holds at most 2.0 s after the last word (probed duration minus edl last_word_e)", dur > 0 and end > 0 and 0 <= tail <= 2.0,
   107              f"duration {dur:.2f} s, last word ends {end:.2f} s, hold {tail:.2f} s")
   108  
   109  
   110  def caption_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
   111      """RUBRIC D3 caption safe zone, font size, contrast and timing, measured here from the video and audio bytes
   112      (verify/capmeasure.py), not read from qc.json."""
   113      from . import capmeasure
   114      m = capmeasure.measure(ctx, v, rel(v, "final-9x16.mp4"), rel(v, "captions.vtt"))
   115      if not m.get("ok"):
   116          why = str(m.get("why"))
   117          return [(f"{v} {k} measured from the render here", False, why) for k in ("caption safe zone", "caption font size", "caption contrast", "caption rows", "caption OCR", "caption timing")]
   118      n = m["frames"]
   119      return [
   120          (f"{v} caption box inside the caption band in every one of {n} sampled frames (measured here from the pixels), with a caption in each",
   121           m["safe_zone"], f"outside {m['outside'][:2]}; no caption {m['no_caption_frames'][:3]}"),
   122          (f"{v} tallest one-line caption is 56 px or more at 1080 wide (measured here)", m["font"], f"{m['tallest_one_line']} px"),
   123          (f"{v} caption text contrast 4.5:1 or better against the 95th-percentile background in every sampled frame (measured here)", m["contrast"], f"worst {m['worst_contrast']}:1"),
   124          (f"{v} no sampled frame shows more than two caption rows (second-line and stale-chunk check, measured here)", m["rows_ok"], f"max rows {m['max_rows']}"),
   125          (f"{v} the caption on screen reads back as the cue's own text in {int(capmeasure.OCR_SHARE * 100)}% of sampled frames, with no other chunk's text (tesseract run here)",
   126           m["ocr"], f"{m['ocr_ok_share']} read back at {capmeasure.OCR_READ}; stray {[(r['t'], r['got']) for r in m['ocr_stray']]}"),
   127          (f"{v} captions start within 200 ms (95th percentile) and 80 ms (median) of the first voiced audio after a pause (measured here on a 10 ms loudness curve)",
   128           m["timing"], f"{m['onsets']} onsets; median {m['onset_median']}; p95 {m['onset_p95']}"),
   129      ]
   130  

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
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -R 07-outputs/acceptance-01' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 06-templates/motion/_tools/hg7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 125' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 105 173' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 170 215' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 265 350' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7.py|HG7|PRICE|music|silent' 08-audit/findings.jsonl 03-pipelines/verify/tests/test_measures.py 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 299ms:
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

 succeeded in 350ms:
     1  """HG7 text gate, shared by `mb` and daily-v1 `build.py`.
     2  
     3  One rule: every string that can reach the screen (hook, captions, block variables, labels) goes through
     4  `scan_texts` before a project is written, and the rendered frames go through `ocr_gate` before a cut is
     5  accepted. While `name_approved` is false the withheld names (`name`, `product_name`, `name_candidates`)
     6  may not appear anywhere. While `price_approved` is false no price may appear anywhere. Banned phrases
     7  and patterns from `05-brand/claims.md` apply always. Pure standard library for the text gate; the OCR gate
     8  calls the `tesseract` binary when it is on PATH and says so when it is not.
     9  """
    10  import json, re, shutil, subprocess, tempfile, unicodedata
    11  from pathlib import Path
    12  
    13  
    14  def norm(s):
    15      s = unicodedata.normalize("NFKC", str(s))
    16      s = re.sub(r"[​-‏⁠﻿­]", "", s)        # zero-width and soft hyphen
    17      return s
    18  
    19  
    20  def squash(s):
    21      return re.sub(r"[^a-z0-9]+", "", norm(s).lower())
    22  
    23  
    24  def load_policy(brand_path, claims_path=None):
    25      brand = json.loads(Path(brand_path).read_text())
    26      claims_path = Path(claims_path) if claims_path else Path(brand_path).parent / "claims.md"
    27      spec = json.loads(re.search(r"```json\n(.*?)```", claims_path.read_text(), re.S).group(1))
    28      names = [brand.get("name"), brand.get("product_name")] + list(brand.get("name_candidates") or [])
    29      names = [n.strip() for n in names if isinstance(n, str) and n.strip()]
    30      return {
    31          "name_gate": brand.get("name_approved") is not True,
    32          "price_gate": brand.get("price_approved") is not True,
    33          "names": names,
    34          "phrases": spec["banned_phrases"],
    35          "patterns": spec["banned_patterns"],
    36          "price_patterns": spec.get("price_patterns", []),
    37      }
    38  
    39  
    40  def scan_text(text, policy, where="text"):
    41      """Return a list of finding strings for one piece of on-screen text."""
    42      t = norm(text)
    43      low = t.lower()
    44      out = []
    45      if policy["name_gate"]:
    46          sq = squash(t)
    47          for n in policy["names"]:
    48              word = re.search(rf"(?<![a-z0-9]){re.escape(norm(n).lower())}(?![a-z0-9])", low)
    49              sq_hit = len(squash(n)) >= 4 and squash(n) in sq
    50              if word or sq_hit:
    51                  out.append(f"{where}: shows the withheld product name (name_approved is false): {text!r}")
    52                  break
    53      for ph in policy["phrases"]:
    54          if re.search(rf"(?<![a-z0-9]){re.escape(ph)}(?![a-z0-9])", low):
    55              out.append(f"{where}: banned phrase {ph!r}: {text!r}")
    56      for pat in policy["patterns"]:
    57          if re.search(pat, t, re.I):
    58              out.append(f"{where}: banned pattern {pat}: {text!r}")
    59      if policy["price_gate"]:
    60          for pat in policy["price_patterns"]:
    61              if re.search(pat, t, re.I):
    62                  out.append(f"{where}: shows a price (price_approved is false): {text!r}")
    63                  break
    64      return out
    65  
    66  
    67  def walk_strings(obj, path=""):
    68      if isinstance(obj, str):
    69          yield path or "value", obj
    70          # a JSON string (the caption block takes cues as one) may hide more text
    71          s = obj.strip()
    72          if s[:1] in "[{":
    73              try:
    74                  yield from walk_strings(json.loads(s), path)
    75              except ValueError:
    76                  pass
    77      elif isinstance(obj, dict):
    78          for k, v in obj.items():
    79              yield from walk_strings(v, f"{path}.{k}" if path else str(k))
    80      elif isinstance(obj, (list, tuple)):
    81          for i, v in enumerate(obj):
    82              yield from walk_strings(v, f"{path}[{i}]")
    83  
    84  
    85  def scan_texts(pairs, policy):
    86      """pairs: iterable of (where, text). Also scans the whole run of text joined, so a name split over cues is caught."""
    87      pairs = list(pairs)
    88      out = []
    89      for where, text in pairs:
    90          out += scan_text(text, policy, where)
    91      joined = " ".join(t for _, t in pairs)
    92      for kind in ("withheld product name", "shows a price"):
    93          if not any(kind in f for f in out):
    94              out += [f for f in scan_text(joined, policy, "all on-screen text joined") if kind in f]
    95      return out
    96  
    97  
    98  def ocr_available():
    99      return shutil.which("tesseract") is not None
   100  
   101  
   102  def ocr_image(path):
   103      r = subprocess.run(["tesseract", str(path), "-", "--psm", "11"], capture_output=True, text=True)
   104      return r.stdout
   105  
   106  
   107  def ocr_gate(video, policy, every_s=1.0, workdir=None, ocr=None):
   108      """Sample the rendered video, OCR each frame, scan the text. Returns (findings, frames_checked, ocr_name)."""
   109      ocr = ocr or (ocr_image if ocr_available() else None)
   110      if ocr is None:
   111          return ["ocr unavailable: install tesseract; rendered-frame QC did not run"], 0, "none"
   112      tmp = Path(workdir or tempfile.mkdtemp(prefix="hg7-ocr-"))
   113      tmp.mkdir(parents=True, exist_ok=True)
   114      r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf", f"fps=1/{every_s:g}", str(tmp / "f%04d.png")], capture_output=True, text=True)
   115      if r.returncode:
   116          return [f"ocr: ffmpeg failed: {r.stderr[-200:]}"], 0, "none"
   117      frames = sorted(tmp.glob("f*.png"))
   118      out = []
   119      for i, f in enumerate(frames):
   120          txt = ocr(f)
   121          out += scan_text(txt, policy, f"frame at {i * every_s:g}s")
   122      return out, len(frames), "tesseract" if ocr is ocr_image else "custom"

 succeeded in 347ms:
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

 succeeded in 382ms:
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

 succeeded in 400ms:
   265                         truncated=big)
   266          except subprocess.TimeoutExpired as exc:
   267              out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   268              return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   269          except OSError as exc:
   270              return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   271  
   272      def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   273             cache: bool = True, async_: bool = False) -> Cmd:
   274          """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
   275          check's first call only: when the same check runs the same command again (after a planted change), it runs again."""
   276          key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   277          if cache and (key in self._ran or self.nocache):
   278              cache = False
   279          self._ran.add(key)
   280          if not cache:
   281              cmd = self._run(argv, timeout, cwd, env)
   282          else:
   283              with self.shared._lock:
   284                  fut = self.shared._cmds.get(key)
   285                  mine = fut is None
   286                  if mine:
   287                      fut = Future()
   288                      self.shared._cmds[key] = fut
   289              if mine:
   290                  try:
   291                      fut.set_result(self._run(argv, timeout, cwd, env))
   292                  except BaseException as exc:         # pragma: no cover - _run does not raise
   293                      fut.set_exception(exc)
   294              cmd = fut.result()
   295          self.commands.append(cmd.record())
   296          return cmd
   297  
   298      def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   299          """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   300          key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   301          with self.shared._lock:
   302              if key in self.shared._cmds:
   303                  return
   304              self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   305  
   306      def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   307          return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   308                         env=env, cache=cache)
   309  
   310      def tool(self, name: str) -> str | None:
   311          from shutil import which
   312          return which(name, path=self._env().get("PATH"))
   313  
   314      # ---- results -----------------------------------------------------------------------------------------
   315      def _result(self, passed: bool, observed: str, **kw) -> dict:
   316          r = {"passed": bool(passed), "observed": observed}
   317          r.update({k: v for k, v in kw.items() if v is not None})
   318          return r
   319  
   320      def passed(self, observed: str, **kw) -> dict:
   321          return self._result(True, observed, **kw)
   322  
   323      def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   324          return self._result(False, observed, blocker=blocker or observed, **kw)
   325  
   326      def waiting(self, observed: str, who: str, **kw) -> dict:
   327          """Everything the machine can check holds, and the rest needs a named person's signed record."""
   328          return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   329                              waiting_for=who, **kw)
   330  
   331      def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   332          """Combine named sub-checks (name, ok, detail). Passes only when every part passes; no part at all fails, and a
   333          malformed evidence line met by `jsonl` adds a failing part."""
   334          parts = list(parts)
   335          if self.parse_errors:
   336              parts.append(("every evidence JSONL line parses as a JSON object", False,
   337                            f"{len(self.parse_errors)} malformed: " + "; ".join(self.parse_errors[:3])))
   338          if not parts:
   339              return self.failed("no check part ran", blocker="no check part ran: nothing was tested", parts=[], **kw)
   340          bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   341          obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   342          parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   343          if bad:
   344              return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   345          return self.passed(obs[:3000], parts=parts_doc, **kw)
   346  
   347  
   348  def new_ctx(shared: Shared, rid: str) -> Ctx:
   349      return Ctx(shared, rid)
   350  

 exited 1 in 506ms:
08-audit/findings.jsonl:69:{"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:81:{"fix":"`--proof` is a modifier: it selects `plan.proof.json` and its own out dir and mp4 for `build`, `check`, `render` and `snap`; bare `--proof` renders. It is refused with `swap-footage` and `qc`.","id":"P05-W9","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"`--proof` silently does nothing with check, render and snap","verdict":"REAL"}
08-audit/findings.jsonl:115:{"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fix
08-audit/findings.jsonl:124:{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","sta
08-audit/findings.jsonl:134:{"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdi
08-audit/findings.jsonl:135:{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
08-audit/findings.jsonl:140:{"fix":"`scene_hash` includes hook media bytes and `render_deps_hash` (font bytes, template, renderer, encode recipe). `bed_recipe` hashes `music.py` plus the exact length.","id":"P08-W2","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`plan.py:173` Scene hashes omitted fonts and renderer; audio cache keyed by rounded length.","verdict":"Real."}
08-audit/findings.jsonl:221:{"fix":"key now holds a hash of `monday.md` (without its \"computed at\" time) and of the experiment wording; a changed proposal supersedes the undecided one; a decided week is never proposed over","id":"P11-F9","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Reviews row keyed by week only: a changed Monday review was silently dropped, and a sta
08-audit/findings.jsonl:283:{"file":"08-audit/checks/B1.py","finding_ids":["R609"],"fix":"An OSError or decode failure is listed and fails the part. Nothing is skipped silently.","id":"P13-B1-unreadable","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"unreadable files skipped silently in the regex pass","verdict":"Real"}
08-audit/findings.jsonl:458:{"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:477:{"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"
08-audit/findings.jsonl:478:{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:480:{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:481:{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues sl
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:484:{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding 
08-audit/findings.jsonl:489:{"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed finding
08-audit/findings.jsonl:537:{"file":"08-audit/checks/K1.py","finding_ids":["R539","R181","R723","R371"],"fix":"lines_of returns (rows, bad) and every audit, sink, decision and ledger part fails on any malformed or non-object line; capped runs need an int cap > 0 and child_exit < 0 or > 128 (a signal).","id":"P13-K1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-au
08-audit/findings.jsonl:560:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R560"],"fix":"checklib.pytest_part(..., require=) requires each named test to have run and PASSED (skipped, xfailed, deselected, errored or missing all fail). B1 B2 B3 B4 B5 D8 E3 HG2 HG7 I3 pass their *_REQUIRED tuples. Tests: PytestPartTests incl. test_every_row_that_runs_pytest_names_its_tests.","id":"P13-CL-4","package":"P13","severity"
08-audit/findings.jsonl:573:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R746","R199","R382","R564"],"fix":"jsonl keeps only dict rows and records each malformed or non-object line (file:line, redacted) in ctx.parse_errors, which fails all_of.","id":"P13-CX-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08
08-audit/findings.jsonl:583:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R390"],"fix":"bound_files keeps a glob with no matches as missing. missing_files() feeds verify_row, which fails, and record(), which refuses. Test: missing bound file fails closed.","id":"P13-dec-missing","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A mi
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 30, in <module>
    for i, ln in lines(p):
                 ^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '03-pipelines/verify/tests/test_measures.py'

codex
I’m checking three potential scoring defects: price phrases the regex may miss, clean videos with no speech, and whether the required QC tests exercise name and price rules. I’ll verify each before reporting it.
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
/bin/zsh -lc 'ls -la 03-pipelines/verify/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 136
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 15:06 .
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 17:37 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 23:12 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   3284 Nov 19 15:06 test_decision_ticks.py
-rw-r--r--@  1 zero-suminc.  staff  64722 Nov 19 18:39 test_verify.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 06-templates/motion/_tools/hg7.py 24 140' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def rules|rules.name|rules.price|scan_text|hg7|PRICE' 03-pipelines/qc/checks.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '"'^def test_|name|price|hg7'"' 03-pipelines/qc/tests/test_checks.py 03-pipelines/qc/tests/test_tick.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'music|audio|narrat|price|HG7' 01-plan/SPEC.md 07-outputs/acceptance-01/product/scenes.json 07-outputs/acceptance-01/product/rights.json 05-brand/brand.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 44ms:
03-pipelines/qc/checks.py:654:def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
03-pipelines/qc/checks.py:661:    import hg7
03-pipelines/qc/checks.py:662:    pol = hg7.load_policy(str(brand_path), str(claims_path))
03-pipelines/qc/checks.py:665:        found += hg7.scan_text(t, pol, where)
03-pipelines/qc/checks.py:676:           chk("rules.price", "D6", "rule 3: no price shown", not price_hits and not ocr_missing, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
03-pipelines/qc/checks.py:677:           chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits and not ocr_missing, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]

 succeeded in 241ms:
    24  def load_policy(brand_path, claims_path=None):
    25      brand = json.loads(Path(brand_path).read_text())
    26      claims_path = Path(claims_path) if claims_path else Path(brand_path).parent / "claims.md"
    27      spec = json.loads(re.search(r"```json\n(.*?)```", claims_path.read_text(), re.S).group(1))
    28      names = [brand.get("name"), brand.get("product_name")] + list(brand.get("name_candidates") or [])
    29      names = [n.strip() for n in names if isinstance(n, str) and n.strip()]
    30      return {
    31          "name_gate": brand.get("name_approved") is not True,
    32          "price_gate": brand.get("price_approved") is not True,
    33          "names": names,
    34          "phrases": spec["banned_phrases"],
    35          "patterns": spec["banned_patterns"],
    36          "price_patterns": spec.get("price_patterns", []),
    37      }
    38  
    39  
    40  def scan_text(text, policy, where="text"):
    41      """Return a list of finding strings for one piece of on-screen text."""
    42      t = norm(text)
    43      low = t.lower()
    44      out = []
    45      if policy["name_gate"]:
    46          sq = squash(t)
    47          for n in policy["names"]:
    48              word = re.search(rf"(?<![a-z0-9]){re.escape(norm(n).lower())}(?![a-z0-9])", low)
    49              sq_hit = len(squash(n)) >= 4 and squash(n) in sq
    50              if word or sq_hit:
    51                  out.append(f"{where}: shows the withheld product name (name_approved is false): {text!r}")
    52                  break
    53      for ph in policy["phrases"]:
    54          if re.search(rf"(?<![a-z0-9]){re.escape(ph)}(?![a-z0-9])", low):
    55              out.append(f"{where}: banned phrase {ph!r}: {text!r}")
    56      for pat in policy["patterns"]:
    57          if re.search(pat, t, re.I):
    58              out.append(f"{where}: banned pattern {pat}: {text!r}")
    59      if policy["price_gate"]:
    60          for pat in policy["price_patterns"]:
    61              if re.search(pat, t, re.I):
    62                  out.append(f"{where}: shows a price (price_approved is false): {text!r}")
    63                  break
    64      return out
    65  
    66  
    67  def walk_strings(obj, path=""):
    68      if isinstance(obj, str):
    69          yield path or "value", obj
    70          # a JSON string (the caption block takes cues as one) may hide more text
    71          s = obj.strip()
    72          if s[:1] in "[{":
    73              try:
    74                  yield from walk_strings(json.loads(s), path)
    75              except ValueError:
    76                  pass
    77      elif isinstance(obj, dict):
    78          for k, v in obj.items():
    79              yield from walk_strings(v, f"{path}.{k}" if path else str(k))
    80      elif isinstance(obj, (list, tuple)):
    81          for i, v in enumerate(obj):
    82              yield from walk_strings(v, f"{path}[{i}]")
    83  
    84  
    85  def scan_texts(pairs, policy):
    86      """pairs: iterable of (where, text). Also scans the whole run of text joined, so a name split over cues is caught."""
    87      pairs = list(pairs)
    88      out = []
    89      for where, text in pairs:
    90          out += scan_text(text, policy, where)
    91      joined = " ".join(t for _, t in pairs)
    92      for kind in ("withheld product name", "shows a price"):
    93          if not any(kind in f for f in out):
    94              out += [f for f in scan_text(joined, policy, "all on-screen text joined") if kind in f]
    95      return out
    96  
    97  
    98  def ocr_available():
    99      return shutil.which("tesseract") is not None
   100  
   101  
   102  def ocr_image(path):
   103      r = subprocess.run(["tesseract", str(path), "-", "--psm", "11"], capture_output=True, text=True)
   104      return r.stdout
   105  
   106  
   107  def ocr_gate(video, policy, every_s=1.0, workdir=None, ocr=None):
   108      """Sample the rendered video, OCR each frame, scan the text. Returns (findings, frames_checked, ocr_name)."""
   109      ocr = ocr or (ocr_image if ocr_available() else None)
   110      if ocr is None:
   111          return ["ocr unavailable: install tesseract; rendered-frame QC did not run"], 0, "none"
   112      tmp = Path(workdir or tempfile.mkdtemp(prefix="hg7-ocr-"))
   113      tmp.mkdir(parents=True, exist_ok=True)
   114      r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf", f"fps=1/{every_s:g}", str(tmp / "f%04d.png")], capture_output=True, text=True)
   115      if r.returncode:
   116          return [f"ocr: ffmpeg failed: {r.stderr[-200:]}"], 0, "none"
   117      frames = sorted(tmp.glob("f*.png"))
   118      out = []
   119      for i, f in enumerate(frames):
   120          txt = ocr(f)
   121          out += scan_text(txt, policy, f"frame at {i * every_s:g}s")
   122      return out, len(frames), "tesseract" if ocr is ocr_image else "custom"

 succeeded in 234ms:
01-plan/SPEC.md:62:| Higgsfield cost numbers | Seedance 2.0 = 22.5 credits per 5 s | `inventory.md`: Seedance 2.5 = 35 credits (720p, audio) | Both are true for different models. `higgsfield generate cost` runs before every job and its output goes in the ledger. Defaults: Seedance 2.0 for draft b-roll. No credit cap (removed in the grill, ZAB-20, 2026-11-17): Higgsfield runs only when Devin asks, and the spend gate 
01-plan/SPEC.md:119:- No revenue, ranking or result promise. No "guaranteed to appear in ChatGPT". No price on screen until a person approves it. No product name until ZAB-51 sets it (`name_approved` flag).
01-plan/SPEC.md:171:| **GPT-6.2 Astra** (xhigh) | Co-planner. Independent audit of evidence files at the gates and at acceptance-01 (criterion I4). Launch-narrative review. | On request only. |
01-plan/SPEC.md:184:| **Higgsfield** | Seedance 2.0 draft b-roll. Kling 3.0 Turbo drafts. `gpt_image_2_6` textures. `nano_banana_2_1` reference edits. `seed_audio` effects only after a person reads the licence. | Only when Devin asks (his SPEND approval). No credit cap. |
01-plan/SPEC.md:222:1. Ingest: copy originals once, `ffprobe`, SHA-256, rotation, audio channels, speaker consent, capture clock. Originals are immutable.
01-plan/SPEC.md:238:QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown,
01-plan/SPEC.md:250:**P8 `email`.** Warm drafts per segment from the offer brief and the say/do-not-say list; 150 words or fewer. Cold drafts for two segments, three steps each, 120 words or fewer, each with `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. Lint: plain text, one ask, one link at most, from a named person, opt-out line, postal address on cold, first line built from public evidence with a source URL, no fake 
01-plan/SPEC.md:294:| NAME / PRICE | Product name and prices on screen | People via ZAB-51 and a price decision | Flags in `brand.json`, changed only in a commit citing the decision |
01-plan/SPEC.md:301:3. **Digest binding.** The approval stores the full digest of canonical UTF-8 JSON: action, payload, sorted file SHA-256s, surface, account, audience and validity window. Humans see the first 12 hex characters. Any change to media, caption, crop, account, AI or music label, URL, recipient or window mints a new digest and expires outstanding decisions.
01-plan/SPEC.md:383:| Decisions ZAB-51 (name), ZAB-54, ZAB-55, ZAB-101, price on screen | The team | Their own dates |
01-plan/SPEC.md:384:| Read the Higgsfield licence for music and sound in business posts | Devin or Alex | Before any generated audio ships |
01-plan/SPEC.md:470:| 14 | Higgsfield audio licence unclear | No generated audio ships until a person reads it. |
01-plan/SPEC.md:494:$ME/assets/        raw/, generated/, renders/, stills/, audio/, INDEX.json
07-outputs/acceptance-01/product/scenes.json:8:    "price_approved": false
07-outputs/acceptance-01/product/scenes.json:13:        "audio": {
07-outputs/acceptance-01/product/scenes.json:129:          "support": "Invented business, real captures. The name and the price are not shown yet."
07-outputs/acceptance-01/product/scenes.json:217:        "audio": {
07-outputs/acceptance-01/product/scenes.json:289:          "support": "Invented business. Name and price not shown yet."
07-outputs/acceptance-01/product/scenes.json:347:        "audio": {
07-outputs/acceptance-01/product/scenes.json:419:          "support": "Invented business. Name and price not shown yet."
07-outputs/acceptance-01/product/rights.json:2:  "ai_disclosure": "b-roll: one AI-generated clip (Seedance 2.0 via Higgsfield, abstract, no person, no UI). Copy and layout written by Claude; the music is code-generated. The product screens are recreations of real captures, labelled simplified on screen.",
07-outputs/acceptance-01/product/rights.json:8:    "assets/audio/product-bed-*.m4a (original, code-synthesised in 03-pipelines/product/music.py)",
07-outputs/acceptance-01/product/rights.json:15:  "licence": "Own work; fonts SIL OFL 1.1; b-roll under the Higgsfield account terms (a person confirms commercial use before any public post); music is original code",
07-outputs/acceptance-01/product/rights.json:17:  "source": "Own layout built from screen captures of the pilot build (invented business), one generated b-roll clip, and an original synthesised music bed"
05-brand/brand.json:5:  "price_approved": false,
05-brand/brand.json:9:  "name_gate": "ZAB-51 (product name). While name_approved is false every block that could show the name shows the neutral withheld state, and the cut pipeline refuses any frame that contains one. Same for price_approved: no price ever renders on screen. Names under discussion go in name_candidates; they are withheld exactly like name and product_name until name_approved is true.",

 succeeded in 255ms:
03-pipelines/qc/tests/test_checks.py:103:if __name__ == "__main__":
03-pipelines/qc/tests/test_checks.py:114:    v = {"codec_type": "video", "codec_name": "h264", "pix_fmt": "yuv420p", "profile": "High", "width": 1080, "height": 1920,
03-pipelines/qc/tests/test_checks.py:116:    a = {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000", "channels": 2}
03-pipelines/qc/tests/test_checks.py:399:        # a pack file named tick.json in the scan record changes nothing
03-pipelines/qc/tests/test_checks.py:403:if __name__ == "__main__":
03-pipelines/qc/tests/test_checks.py:421:        self.assertTrue(re.match(runner._FRAME_HIT, "frame at 22s: shows a price (price_approved is false): '$5'"))
03-pipelines/qc/tests/test_checks.py:422:        self.assertIsNone(re.match(runner._FRAME_HIT, "frame at 22s: shows the withheld product name (name_approved is false): 'x'"))
03-pipelines/qc/tests/test_checks.py:424:        kept, dropped = runner.confirm_banned_frames(Path("/nonexistent.mp4"), ["hook: banned phrase 'best'", "frame at 3s: price '$5'"], None, self.Hg7("zz"), Path(tempfile.mkdtemp()))
03-pipelines/qc/tests/test_checks.py:427:    def test_a_price_hit_needs_a_second_read_and_a_real_price_stands(self):
03-pipelines/qc/tests/test_checks.py:428:        """P13-D8-7: '€ 0' read from a dim cursor glyph failed one render of three identical edits. A price on screen reads again; noise does not."""
03-pipelines/qc/tests/test_checks.py:438:                return [f"{where}: shows a price (price_approved is false): {t[:6]!r}"] if self.text in t else []
03-pipelines/qc/tests/test_checks.py:448:            f = ["frame at 0s: shows a price (price_approved is false): 'x'"]
03-pipelines/qc/tests/test_tick.py:23:            "destination": "instagram:rehearsal-account", "payload": {"final_sha256": video.name},
03-pipelines/qc/tests/test_tick.py:31:        base = Path(self.t.name)
03-pipelines/qc/tests/test_tick.py:101:    def test_a_file_named_tick_json_beside_the_video_changes_nothing(self):
03-pipelines/qc/tests/test_tick.py:134:if __name__ == "__main__":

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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_checks.py 1 220' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_tick.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/SPEC.md 240 248' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/checks.py 654 687' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 239ms:
     1  """QC logic on synthetic data: edit distance, percentile, cue alignment, the quiet-word check (a lost negation must fail),
     2  onset check, summary."""
     3  from __future__ import annotations
     4  
     5  import unittest
     6  
     7  from qc import checks as ck
     8  
     9  HOP = 0.01
    10  
    11  
    12  def curve(spans, total, loud=-20.0, quiet=-80.0):
    13      lv = [quiet] * int(total / HOP)
    14      for a, b, db in spans:
    15          for i in range(int(a / HOP), int(b / HOP)):
    16              lv[i] = db
    17      return lv
    18  
    19  
    20  def cue(w, s, e):
    21      return {"w": w, "s": s, "e": e}
    22  
    23  
    24  class MathTests(unittest.TestCase):
    25      def test_edit_distance(self):
    26          self.assertEqual(ck.edit_distance(list("kitten"), list("sitting")), 3)
    27          self.assertEqual(ck.edit_distance([], ["a"]), 1)
    28          self.assertEqual(ck.edit_distance(["a", "b"], ["a", "b"]), 0)
    29  
    30      def test_percentile(self):
    31          self.assertEqual(ck.percentile([1, 2, 3, 4, 5], 0.5), 3)
    32          self.assertAlmostEqual(ck.percentile([0, 10], 0.95), 9.5)
    33          self.assertEqual(ck.percentile([], 0.5), 0.0)
    34  
    35      def test_align_cues_pairs_words_through_a_miss(self):
    36          cues = [cue("We", 0, .2), cue("do", .2, .4), cue("not", .4, .6), cue("know", .6, .9)]
    37          hyp = [{"w": "we", "s": 0.0, "e": .2}, {"w": "do", "s": .2, "e": .4}, {"w": "know", "s": .6, "e": .9}]
    38          pairs = ck.align_cues(cues, hyp)
    39          self.assertIsNone(pairs[2][1])
    40          self.assertEqual(pairs[3][1]["w"], "know")
    41  
    42  
    43  class QuietWordTests(unittest.TestCase):
    44      cues = [cue("We", 1.0, 1.2), cue("do", 1.2, 1.4), cue("not", 1.4, 1.6), cue("know", 1.6, 1.9)]
    45      hyp_all = [{"w": "we", "s": 1.0, "e": 1.2}, {"w": "do", "s": 1.2, "e": 1.4}, {"w": "not", "s": 1.4, "e": 1.6}, {"w": "know", "s": 1.6, "e": 1.9}]
    46  
    47      def test_all_heard_passes(self):
    48          lv = curve([(1.0, 1.9, -20.0)], 3.0)
    49          q = ck.quiet_words(self.cues, self.hyp_all, lv)
    50          self.assertEqual((q["lost"], q["misheard"], q["lost_negations"]), ([], [], []))
    51  
    52      def test_lost_negation_is_caught(self):
    53          # the audio under "not" is 40 dB down: the cutter's gate removed it; the captions still say not
    54          lv = curve([(1.0, 1.4, -20.0), (1.4, 1.6, -64.0), (1.6, 1.9, -20.0)], 3.0)
    55          hyp = [h for h in self.hyp_all if h["w"] != "not"]
    56          checks, q = ck.truth(self.cues, hyp, lv)
    57          self.assertEqual([x["word"] for x in q["lost_negations"]], ["not"])
    58          neg = next(c for c in checks if c["id"] == "truth.negation")
    59          self.assertFalse(neg["pass"])
    60  
    61      def test_transcript_miss_with_sound_present_is_misheard_not_lost(self):
    62          lv = curve([(1.0, 1.9, -20.0)], 3.0)
    63          hyp = [h for h in self.hyp_all if h["w"] != "know"]
    64          q = ck.quiet_words(self.cues, hyp, lv)
    65          self.assertEqual([x["word"] for x in q["misheard"]], ["know"])
    66          self.assertEqual(q["lost"], [])
    67  
    68      def test_lost_content_word_needs_a_decision(self):
    69          cues = [cue("We", 1.0, 1.2), cue("build", 1.2, 1.6)]
    70          lv = curve([(1.0, 1.2, -20.0), (1.2, 1.6, -70.0)], 3.0)
    71          hyp = [{"w": "we", "s": 1.0, "e": 1.2}]
    72          q = ck.quiet_words(cues, hyp, lv)
    73          self.assertEqual(len(q["unresolved"]), 1)
    74          q2 = ck.quiet_words(cues, hyp, lv, decisions=[{"word": "build", "s": 1.2, "decision": "drop the caption"}])
    75          self.assertEqual(q2["unresolved"], [])
    76  
    77  
    78  class OnsetTests(unittest.TestCase):
    79      def test_onset_after_pause_matches_cue_start(self):
    80          lv = curve([(1.0, 1.5, -20.0), (2.0, 2.5, -20.0)], 3.0)
    81          cues = [cue("a", 1.0, 1.5), cue("b", 2.0, 2.5)]
    82          d = ck.onset_check(cues, lv)
    83          self.assertTrue(d)
    84          self.assertLess(max(d), 0.03)
    85  
    86      def test_late_caption_shows_up(self):
    87          lv = curve([(1.0, 1.5, -20.0), (2.0, 2.5, -20.0)], 3.0)
    88          cues = [cue("a", 1.0, 1.5), cue("b", 2.25, 2.5)]
    89          self.assertGreater(max(ck.onset_check(cues, lv)), 0.2)
    90  
    91  
    92  class SummaryTests(unittest.TestCase):
    93      def test_summary_counts_levels(self):
    94          cs = [ck.chk("a", "D1", "a", True), ck.chk("b", "D1", "b", False, level="warn"), ck.chk("c", "D6", "c", False, level="human"),
    95                ck.chk("d", "D1", "d", False)]
    96          s = ck.summarize(cs)
    97          self.assertFalse(s["passed"])
    98          self.assertEqual((s["required"], s["required_passed"]), (2, 1))
    99          self.assertEqual(s["warnings"], ["b"])
   100          self.assertEqual(s["needs_person"], ["c"])
   101  
   102  
   103  if __name__ == "__main__":
   104      unittest.main()
   105  
   106  
   107  # ---- review fixes (P06 B1-B8, W1-W18) -------------------------------------------------------
   108  import json
   109  import tempfile
   110  from pathlib import Path
   111  
   112  
   113  def ffprobe_doc(**over):
   114      v = {"codec_type": "video", "codec_name": "h264", "pix_fmt": "yuv420p", "profile": "High", "width": 1080, "height": 1920,
   115           "r_frame_rate": "30/1", "avg_frame_rate": "30/1", "bit_rate": "9500000", "sample_aspect_ratio": "1:1"}
   116      a = {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000", "channels": 2}
   117      v.update(over.pop("video", {}))
   118      a.update(over.pop("audio", {}))
   119      return {"streams": [v, a], "format": {"duration": over.pop("duration", "30.0"), "tags": over.pop("tags", {})}}
   120  
   121  
   122  def by_id(checks):
   123      return {c["id"]: c for c in checks}
   124  
   125  
   126  class ContainerTests(unittest.TestCase):
   127      PROXY = {"streams": [{"codec_type": "video", "width": 480, "height": 854}]}
   128  
   129      def run_(self, info=None, proxy="ok", size=3_000_000, corners=None):
   130          corners = {"top-left@0.5": ""} if corners is None else corners
   131          px = self.PROXY if proxy == "ok" else None
   132          return by_id(ck.container_checks(info or ffprobe_doc(), px, size if px else None, corners=corners))
   133  
   134      def test_clean_passes_everything(self):
   135          self.assertTrue(all(c["pass"] for c in self.run_().values()))
   136  
   137      def test_each_doctored_property_fails_its_own_check(self):
   138          cases = [("container.size", dict(video={"width": 720})), ("container.codec", dict(video={"pix_fmt": "yuv444p"})),
   139                   ("container.profile", dict(video={"profile": "Main"})), ("container.fps", dict(video={"r_frame_rate": "2997/100"})),
   140                   ("container.audio", dict(audio={"sample_rate": "44100"})), ("container.duration", dict(duration="12.0")),
   141                   ("container.bitrate", dict(video={"bit_rate": "4000000"}))]
   142          for cid, over in cases:
   143              with self.subTest(cid):
   144                  r = self.run_(ffprobe_doc(**over))
   145                  self.assertFalse(r[cid]["pass"], cid)
   146                  self.assertEqual([k for k, c in r.items() if not c["pass"]], [cid])
   147  
   148      def test_missing_proxy_fails_and_oversize_proxy_fails(self):
   149          self.assertFalse(self.run_(proxy=None)["container.proxy"]["pass"])
   150          self.assertFalse(self.run_(size=5_000_000)["container.proxy"]["pass"])
   151  
   152      def test_watermark_text_or_unread_corners_fail(self):
   153          self.assertFalse(self.run_(corners={"bottom-right@8": "Made with CapCut"})["container.watermark"]["pass"])
   154          self.assertFalse(self.run_(ffprobe_doc(tags={"encoder": "InShot 1.2"}))["container.watermark"]["pass"])
   155          self.assertFalse(ck.container_checks(ffprobe_doc(), self.PROXY, 1, corners=None)[-1]["pass"])
   156  
   157      def test_mid_frame_vendor_mark_fails_but_caption_handles_do_not(self):
   158          """P06-W10: a mark away from the corners fails; a caption with a handle or .com in the full frame is not a watermark."""
   159          self.assertFalse(self.run_(corners={"full@6": "Edited in CapCut"})["container.watermark"]["pass"])
   160          self.assertTrue(self.run_(corners={"full@6": "email me @someone or visit example.com", "top-left@6": ""})["container.watermark"]["pass"])
   161  
   162  
   163  class RepeatTests(unittest.TestCase):
   164      def seg(self, take, line, text):
   165          return {"take": take, "line": line, "words": [{"w": w} for w in text.split()]}
   166  
   167      def test_two_takes_of_one_line_fail(self):
   168          sim, multi = ck.repeat_stats([self.seg("L1-t1", "L1", "the quick brown fox"), self.seg("L1-t2", "L1", "jumps over the dog")])
   169          self.assertEqual(multi, {"L1": ["L1-t1", "L1-t2"]})
   170  
   171      def test_near_identical_different_takes_have_high_similarity(self):
   172          sim, _ = ck.repeat_stats([self.seg("L1-t1", "L1", "we shipped the first version today"), self.seg("L2-t1", "L2", "we shipped the first version today")])
   173          self.assertGreater(sim, 0.8)
   174  
   175      def test_distinct_lines_pass(self):
   176          sim, multi = ck.repeat_stats([self.seg("L1-t1", "L1", "the first thing we built"), self.seg("L2-t1", "L2", "nothing posted without a person")])
   177          self.assertLess(sim, 0.8)
   178          self.assertEqual(multi, {})
   179  
   180  
   181  class CaptionHelperTests(unittest.TestCase):
   182      BAND = {"x": [60, 1020], "y": [850, 1500]}
   183  
   184      def test_empty_frame_fails_safe_zone(self):
   185          r = ck.safe_zone_check([{"t": 1, "bbox": [100, 900, 900, 1000]}, {"t": 2, "bbox": None}], self.BAND)
   186          self.assertFalse(r["pass"])
   187          self.assertFalse(ck.safe_zone_check([], self.BAND)["pass"])
   188  
   189      def test_outside_band_fails_inside_passes(self):
   190          self.assertFalse(ck.safe_zone_check([{"t": 1, "bbox": [10, 900, 900, 1000]}], self.BAND)["pass"])
   191          self.assertTrue(ck.safe_zone_check([{"t": 1, "bbox": [100, 900, 900, 1000]}], self.BAND)["pass"])
   192  
   193      def test_contrast_uses_each_frame_and_fails_on_a_missing_read(self):
   194          self.assertTrue(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": 4.6}])["pass"])
   195          self.assertFalse(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": 3.1}])["pass"])
   196          self.assertFalse(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": None}])["pass"])
   197          self.assertFalse(ck.contrast_check([])["pass"])
   198  
   199      def test_font_check(self):
   200          self.assertTrue(ck.font_check(64, [60])["pass"])
   201          self.assertFalse(ck.font_check(48, [60])["pass"])
   202          self.assertFalse(ck.font_check(64, [30])["pass"])
   203  
   204      def test_overlap_frames_fail_on_three_rows_or_double_text(self):
   205          vis = [{"t": 1, "rows": 1, "text_px": 1000}, {"t": 2, "rows": 2, "text_px": 1100}]
   206          self.assertTrue(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 2, "text_px": 1200}])["pass"])
   207          self.assertFalse(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 3, "text_px": 1200}])["pass"])
   208          self.assertFalse(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 2, "text_px": 2400}])["pass"])
   209          self.assertFalse(ck.overlap_frame_check(vis, [])["pass"])
   210  
   211      def test_ocr_phrase_threshold(self):
   212          good = [{"i": k, "want": "a b", "got": "a b", "score": 0.95} for k in range(10)]
   213          self.assertTrue(ck.ocr_phrase_check(good)["pass"])
   214          bad = good[:5] + [{"i": k, "want": "a b", "got": "x", "score": 0.2} for k in range(5)]
   215          self.assertFalse(ck.ocr_phrase_check(bad)["pass"])
   216          self.assertFalse(ck.ocr_phrase_check([])["pass"])
   217  
   218      def test_ocr_text_left_over_from_another_chunk_fails_at_once(self):
   219          """Found in the v1 render: 'simple.' was never faded out and showed behind every later chunk ('thenle.')."""
   220          good = [{"i": k, "want": "Run every check, then", "got": "Run every check, then", "score": 1.0} for k in range(19)]

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_checks.py 221 455' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 187ms:
   654  def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
   655            sensitive: dict, rights: dict, ai_generated: bool, rehearsal: bool, postable: bool, consent: str | None, script: dict,
   656            code_root: Path, ai_person: dict | None = None) -> tuple[list[dict], list[dict]]:
   657      """(checks, the nine rules with status). Each rule rests on a check that can fail: regex over every text the viewer reads or hears,
   658      OCR over rendered frames, a static scan of the pipeline code, a Jev judgment of the first frame. A rule that only a person can judge
   659      on real footage (4, 5, 9) is a level `human` item, never a pass."""
   660      sys.path.insert(0, str(engine_root() / "06-templates" / "motion" / "_tools"))
   661      import hg7
   662      pol = hg7.load_policy(str(brand_path), str(claims_path))
   663      found = []
   664      for where, t in texts:
   665          found += hg7.scan_text(t, pol, where)
   666      price_hits = [f for f in found + frame_findings if "price" in f]
   667      name_hits = [f for f in found + frame_findings if "name" in f]
   668      promise = [f for f in found + frame_findings if "banned" in f]
   669      ocr_missing = any(f.startswith("ocr") for f in frame_findings)
   670      scan = publish_scan(code_root)
   671      lines = script.get("lines", [])
   672      traced = [l["id"] for l in lines if l.get("evidence_ref")]
   673      out = [chk("rules.publish_scan", "D6", "rule 1: no module in cut/ or qc/ imports a network client or names a posting host", not scan["hits"] and scan["files"] > 0,
   674                 f"{scan['files']} files scanned, {len(scan['hits'])} hits", "0", json.dumps(scan["hits"][:4])),
   675             chk("rules.promise", "D6", "rule 2: no promise or banned phrase", not promise and not ocr_missing, f"{len(promise)} hits", "0", json.dumps(promise)[:300]),
   676             chk("rules.price", "D6", "rule 3: no price shown", not price_hits and not ocr_missing, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
   677             chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits and not ocr_missing, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
   678      out.append(chk("rules.other_business", "D6", "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)",
   679                     rehearsal and not name_hits, "rehearsal: no person, no such name in text or frames" if rehearsal else "real footage: a person checks",
   680                     "no such name", level="required" if rehearsal else "human"))
   681      out.append(chk("rules.consent", "D6", "rule 5: no client or tester material without written permission",
   682                     rehearsal or (postable and bool(consent) and consent != "consent not recorded"),
   683                     "rehearsal footage holds no person" if rehearsal else (f"consent: {consent}" if postable else "consent not recorded"),
   684                     "written permission on the ticket", level="required" if rehearsal else "human"))
   685      out.append(chk("rules.staged", "D6", "rule 9: nothing staged, nothing out of order",
   686                     rehearsal and not postable, f"a rehearsal is staged by design and is marked not postable; {len(traced)}/{len(lines)} script lines carry an evidence_ref"
   687                     if rehearsal else f"{len(traced)}/{len(lines)} script lines carry an evidence_ref; a person checks the day log",

 succeeded in 298ms:
   240  Safe zone for 1080x1920 (`05-brand/safe-zones.json`): top 220 px, bottom 420 px, left 60 px, right 140 px. Starting values. F-17 verifies them against real IG and TikTok overlay screenshots from a phone, and the check renders both overlays over a 360x640 preview.
   241  
   242  Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
   243  
   244  **P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
   245  
   246  **P6 `stills`.** Templates in `06-templates/stills/`, designed by Opus from a reference. Carousel 1080x1350, six slides, 30 words or fewer per slide, text 40 px or more, slide 1 has 9 words or fewer, last slide a real question, editable sources, reading order, alt text that describes the actual image. Cover 1080x1920 with the title inside the centre 1080x1350 zone; a person reading a 180x320 downscale and a 160 px centred thumbnail can still read the title and identify the event. Rendered with `hyperframes snapshot` or `agent-browser`.
   247  
   248  **P7 `aeo` (Wednesday 07:00).** Run the 20 prompts (4 branded plus 16 category from `../research/07-aeo-baseline/prompts.json`) on ChatGPT, Claude and Gemini through local proxies and Google AI Mode in a browser, using `../tools/aeo/` (ZAB-109). Reuse `zs_aeo.citation`: owned host and real subdomains count, email-only and look-alike do not. Keep mention, denial, link, position and source surface as separate fields. A missing engine stays missing. The corrected 2026-11-19 baseline must reproduce its own denominators (Google AI Mode category visibility 5/16 and citations 9/20; Perplexity free UI 0/16 and 2/20); the tracker run is a separate observation. Pick gaps, draft a page (question headings, a 40-60 word direct answer under each, evidence file, FAQPage plus Organization JSON-LD with `@id`, `logo`, `sameAs`), Sol and Jev claim check, a person ticks every claim, `engine aeo lint`, `npx aeo.js@latest check` on a local preview. First page: prompt 17 (design studio asking about CRM and booking inside existing tools). Meagan approves publishing (ZAB-69). Site fixes ride along once: `llms.txt`, RSS, `lastmod`, entity disambiguation.

 succeeded in 307ms:
     1  """The privacy tick follows the gate ledger and nothing else (P06 review B2: a file in the pack could tick it)."""
     2  from __future__ import annotations
     3  
     4  import json
     5  import shutil
     6  import tempfile
     7  import unittest
     8  from datetime import datetime, timedelta, timezone
     9  from pathlib import Path
    10  
    11  from _lib.data import Store
    12  from _lib.paths import engine_root
    13  from cut.seeded import CHANNEL, DEVIN
    14  from gate import envelope as E, identity, ledger
    15  from qc.tick import verify_tick
    16  
    17  NOW = datetime.now(timezone.utc)
    18  
    19  
    20  def request(video: Path, ref: str = "cut-day01") -> dict:
    21      iso = lambda d: d.isoformat(timespec="seconds").replace("+00:00", "Z")        # noqa: E731
    22      return {"gate": "post", "target_ref": ref, "surface": "instagram_reel", "account": "rehearsal-account", "audience": "public",
    23              "destination": "instagram:rehearsal-account", "payload": {"final_sha256": video.name},
    24              "files": [{"role": "video", "path": str(video)}],
    25              "window": {"not_before": iso(NOW - timedelta(hours=1)), "not_after": iso(NOW + timedelta(hours=48))}}
    26  
    27  
    28  class TickTests(unittest.TestCase):
    29      def setUp(self):
    30          self.t = tempfile.TemporaryDirectory()
    31          base = Path(self.t.name)
    32          root = engine_root()
    33          tmp = base / "root"
    34          (tmp / "02-stack").mkdir(parents=True)
    35          (tmp / "05-brand").mkdir(parents=True)
    36          for rel in ("02-stack/budget.json", "02-stack/versions.lock.json", "05-brand/people.json"):
    37              shutil.copy(root / rel, tmp / rel)
    38          self.store = Store(tmp)
    39          self.store.ensure_files()
    40          self.people = identity.load(tmp)
    41          self.v1, self.v2 = base / "v1.mp4", base / "v2.mp4"
    42          self.v1.write_bytes(b"first video bytes")
    43          self.v2.write_bytes(b"second video bytes")
    44          self.k = 0
    45  
    46      def tearDown(self):
    47          self.t.cleanup()
    48  
    49      def tick(self, video):
    50          return verify_tick(video, self.store, self.people, rehearsal=True)
    51  
    52      def register(self, video, ref="cut-day01"):
    53          env = E.build(request(video, ref), action="handoff")
    54          ledger.register(self.store, env, rehearsal=True)
    55          return E.digest(env)
    56  
    57      def card(self, d, ts_k=1):
    58          ts = f"{(NOW - timedelta(minutes=30)).timestamp():.0f}.{ts_k:06d}"
    59          ledger.record_card(self.store, d, carrier="slack_thread", channel=CHANNEL, ts=ts, rehearsal=True)
    60          return ts
    61  
    62      def reply(self, d, card_ts, user=DEVIN, text=None):
    63          msg = {"type": "message", "user": user, "text": text or f"approve {E.short(d)}",
    64                 "ts": f"{(NOW - timedelta(minutes=10)).timestamp():.0f}.{self.k + 7:06d}", "thread_ts": card_ts}
    65          self.k += 1
    66          return ledger.record_decision(self.store, self.people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
    67                                        rehearsal=True, now=NOW)
    68  
    69      def test_nothing_registered_is_not_ticked(self):
    70          r = self.tick(self.v1)
    71          self.assertFalse(r["ok"])
    72          self.assertTrue(r["reasons"])
    73  
    74      def test_a_person_approving_the_exact_video_ticks_it(self):
    75          d = self.register(self.v1)
    76          self.assertEqual(self.reply(d, self.card(d))["status"], "recorded")
    77          r = self.tick(self.v1)
    78          self.assertTrue(r["ok"], r["reasons"])
    79          self.assertEqual(r["digest"], d)
    80          self.assertTrue(r["approver"])
    81  
    82      def test_registered_without_a_reply_is_not_ticked(self):
    83          d = self.register(self.v1)
    84          self.card(d)
    85          self.assertFalse(self.tick(self.v1)["ok"])
    86  
    87      def test_approval_of_v1_does_not_tick_v2_and_a_newer_registration_supersedes(self):
    88          d1 = self.register(self.v1)
    89          self.reply(d1, self.card(d1, 1))
    90          self.assertFalse(self.tick(self.v2)["ok"])
    91          self.register(self.v2)
    92          self.assertFalse(self.tick(self.v1)["ok"], "v1 is superseded once v2 is registered for the same target")
    93          self.assertFalse(self.tick(self.v2)["ok"])
    94  
    95      def test_changed_bytes_after_approval_are_not_ticked(self):
    96          d = self.register(self.v1)
    97          self.reply(d, self.card(d))
    98          self.v1.write_bytes(b"first video bytes, edited afterwards")
    99          self.assertFalse(self.tick(self.v1)["ok"])
   100  
   101      def test_a_file_named_tick_json_beside_the_video_changes_nothing(self):
   102          (self.v2.parent / "tick.json").write_text(json.dumps({"schema": "tick-v1", "by": "anyone", "final_sha256": "x"}))
   103          (self.v2.parent / "tick-day01-v2.json").write_text("{}")
   104          self.assertFalse(self.tick(self.v2)["ok"])
   105  
   106      def test_a_reply_from_someone_who_may_not_decide_is_not_ticked(self):
   107          d = self.register(self.v1)
   108          ts = self.card(d)
   109          r = self.reply(d, ts, user="UNOTAPERSON1")
   110          self.assertNotEqual(r["status"], "recorded")
   111          self.assertFalse(self.tick(self.v1)["ok"])
   112  
   113      def test_a_forged_approval_row_with_no_audit_record_is_not_ticked(self):
   114          d1 = self.register(self.v1)
   115          self.reply(d1, self.card(d1))
   116          d2 = self.register(self.v2, ref="cut-day02")
   117          self.card(d2, 2)
   118          real = [a for a in ledger.approval_rows(self.store, True) if a["digest"] == d1][0]
   119          forged = {k: v for k, v in real.items() if k not in ("id", "created_at", "idempotency_key", "supersedes")}
   120          forged["digest"] = d2
   121          try:
   122              self.store.append("approvals", forged, rehearsal=True)
   123          except Exception:                                      # the store itself refused the forgery: also fine
   124              pass
   125          r = self.tick(self.v2)
   126          self.assertFalse(r["ok"], r)
   127  
   128      def test_no_store_never_ticks_and_a_broken_store_does_not_crash(self):
   129          self.assertFalse(verify_tick(self.v1, None, self.people, rehearsal=True)["ok"])
   130          r = verify_tick(self.v1, object(), self.people, rehearsal=True)
   131          self.assertFalse(r["ok"])
   132  
   133  
   134  if __name__ == "__main__":
   135      unittest.main()

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|name_candidates|price|vtt_text|BoundedCtx' 03-pipelines/verify/tests/test_verify.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 320ms:
   221          stale = {"i": 19, "want": "Run every check, then", "got": "Run every check, thenle.", "score": 0.95}
   222          r = ck.ocr_phrase_check(good + [stale])
   223          self.assertFalse(r["pass"], r)
   224          self.assertIn("stray", r["value"])
   225  
   226  
   227  def vtt_of(cues):
   228      from cut import pack as pk
   229      ph = pk.phrases(cues)
   230      ts = lambda t: "00:00:%06.3f" % t                                              # noqa: E731
   231      return "WEBVTT\n\n" + "\n\n".join(f"{ts(p['s'])} --> {ts(p['e'])}\n{p['text']}" for p in ph) + "\n"
   232  
   233  
   234  class VttScheduleTests(unittest.TestCase):
   235      CUES = [cue("We", 0.5, 0.7), cue("built", 0.75, 1.0), cue("this", 1.05, 1.3), cue("today", 1.35, 1.8), cue("really", 2.5, 2.9), cue("fast", 2.95, 3.3)]
   236  
   237      def test_vtt_matches_and_detects_a_changed_word_or_time(self):
   238          text = vtt_of(self.CUES)
   239          self.assertTrue(ck.vtt_check(text, self.CUES)["pass"])
   240          self.assertFalse(ck.vtt_check(text.replace("built", "bought"), self.CUES)["pass"])
   241          self.assertFalse(ck.vtt_check(None, self.CUES)["pass"])
   242          self.assertFalse(ck.vtt_check(text.replace("00:00:00.500", "00:00:00.700"), self.CUES)["pass"])
   243  
   244      def chunks(self, overlap=False):
   245          return {"chunks": [{"i": 0, "text": "We built this today", "first_s": 0.5, "last_e": 1.8, "in_s": 0.44, "late_by": 0.0, "out_s": 2.0, "out_e": 2.2},
   246                             {"i": 1, "text": "really fast", "first_s": 2.5, "last_e": 3.3, "in_s": 2.1 if overlap else 2.44, "late_by": 0.0, "out_s": 3.4, "out_e": 3.6}]}
   247  
   248      def test_schedule_passes_when_clean(self):
   249          r = by_id(ck.schedule_checks(self.chunks(), self.CUES))
   250          self.assertTrue(r["captions.schedule"]["pass"] and r["captions.no_overlap"]["pass"] and r["captions.late"]["pass"])
   251  
   252      def test_overlapping_chunks_fail(self):
   253          self.assertFalse(by_id(ck.schedule_checks(self.chunks(overlap=True), self.CUES))["captions.no_overlap"]["pass"])
   254  
   255      def test_wrong_words_or_no_schedule_fail(self):
   256          s = self.chunks()
   257          s["chunks"][1]["text"] = "really slow"
   258          self.assertFalse(by_id(ck.schedule_checks(s, self.CUES))["captions.schedule"]["pass"])
   259          r = by_id(ck.schedule_checks(None, self.CUES))
   260          self.assertFalse(r["captions.schedule"]["pass"] or r["captions.no_overlap"]["pass"])
   261  
   262      def test_late_chunk_is_a_warning(self):
   263          s = self.chunks()
   264          s["chunks"][1]["late_by"] = 0.4
   265          c = by_id(ck.schedule_checks(s, self.CUES))["captions.late"]
   266          self.assertFalse(c["pass"])
   267          self.assertEqual(c["level"], "warn")
   268  
   269  
   270  class HookEndingTests(unittest.TestCase):
   271      def test_day_label_strict_vs_loose(self):
   272          self.assertEqual(ck.day_label_match("DAY 01", 1), (True, True))
   273          self.assertEqual(ck.day_label_match("DAY 1", 1)[0], False)
   274          self.assertFalse(ck.day_label_match("DAY 02", 1)[0])
   275          self.assertEqual(ck.day_label_match("noise", 1), (False, False))
   276          self.assertFalse(ck.day_label_match("ODAY 01 x", 1)[0])
   277  
   278      def test_begging_in_any_part_fails(self):
   279          self.assertTrue(ck.no_begging_check({"speech": "we built a thing", "question": "what next?"})["pass"])
   280          for phrase in ("please follow us", "subscribe now", "link in bio", "smash that like"):
   281              self.assertFalse(ck.no_begging_check({"speech": "x", "last frame": phrase})["pass"], phrase)
   282  
   283      def test_first_frame_goes_to_a_person_when_jev_is_down(self):
   284          def down(*a, **k):
   285              raise RuntimeError("no jev")
   286          with tempfile.TemporaryDirectory() as t:
   287              vid = Path(t) / "v.mp4"
   288              subprocess_run = __import__("subprocess").run
   289              subprocess_run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=270x480:d=1:r=30", str(vid)], check=True)
   290              r = by_id(ck.first_frame_checks(vid, Path(t), ask=down))
   291          self.assertEqual((r["hook.first_frame"]["level"], r["hook.first_frame"]["pass"]), ("human", False))
   292          self.assertEqual((r["rules.ai_person"]["level"], r["rules.ai_person"]["pass"]), ("human", False))
   293  
   294      def test_local_only_first_frame_never_asks_jev(self):
   295          """MAUSBOT-JOB-01: a --local-only real-footage cut sent its first frame to Jev from QC. A local pack goes to a person."""
   296          def boom(*a, **k):
   297              raise AssertionError("Jev was asked about a local-only frame")
   298          with tempfile.TemporaryDirectory() as t:
   299              vid = Path(t) / "v.mp4"
   300              __import__("subprocess").run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=270x480:d=1:r=30", str(vid)], check=True)
   301              r = by_id(ck.first_frame_checks(vid, Path(t), ask=boom, local=True))
   302              self.assertFalse((Path(t) / "first-frame.png").exists())
   303          for cid in ("hook.first_frame", "rules.ai_person"):
   304              self.assertEqual((r[cid]["level"], r[cid]["pass"]), ("human", False))
   305              self.assertIn("local-only", r[cid]["value"])
   306  
   307      def test_jev_ask_refuses_images_when_local_only(self):
   308          import os
   309          from unittest import mock
   310          from cut import jev
   311          sent = []
   312          with mock.patch.dict(os.environ, {jev.LOCAL_ONLY_ENV: "1"}):
   313              with self.assertRaises(jev.LocalOnlyRefused):
   314                  jev.ask({"x": 1}, {"q": jev.yes_no("q?")}, {"img": Path("/nope.png")}, step="t", runner=sent.append)
   315          self.assertEqual(sent, [])
   316  
   317  
   318  class RemovedWordsTests(unittest.TestCase):
   319      def take(self):
   320          return {"L1-t1": {"words": [{"w": "this", "s": 0.5, "e": 0.8}, {"w": "um", "s": 1.0, "e": 1.2}, {"w": "ready", "s": 1.6, "e": 2.0}]}}
   321  
   322      def edl(self, removed):
   323          return {"picked_takes": {"L1-t1": "L1"}, "words": [{"take": "L1-t1", "src_s": 0.5}, {"take": "L1-t1", "src_s": 1.6}],
   324                  "removed": [{"take": "L1-t1", "words": removed}] if removed is not None else []}
   325  
   326      def test_recorded_filler_is_fine(self):
   327          p, n = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "filler"}]), self.take())
   328          self.assertEqual((p, n), ([], 3))
   329  
   330      def test_unrecorded_word_is_a_problem(self):
   331          p, _ = ck.removed_words_problems(self.edl(None), self.take())
   332          self.assertEqual(len(p), 1)
   333  
   334      def test_negation_or_undecided_content_is_a_problem(self):
   335          t = self.take()
   336          t["L1-t1"]["words"][1]["w"] = "not"
   337          p, _ = ck.removed_words_problems(self.edl([{"w": "not", "s": 1.0, "e": 1.2, "kind": "negation"}]), t)
   338          self.assertIn("negation", p[0]["why"])
   339          p, _ = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "content"}]), self.take())
   340          self.assertIn("decision", p[0]["why"])
   341          p, _ = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "content", "decision": "aside"}]), self.take())
   342          self.assertEqual(p, [])
   343  
   344      def test_missing_take_is_a_problem(self):
   345          p, _ = ck.removed_words_problems(self.edl([]), {})
   346          self.assertEqual(len(p), 1)
   347  
   348  
   349  class PublishScanTests(unittest.TestCase):
   350      def test_real_code_is_clean(self):
   351          r = ck.publish_scan(Path(__file__).resolve().parents[2])
   352          self.assertGreater(r["files"], 10)
   353          self.assertEqual(r["hits"], [])
   354  
   355      def test_network_import_and_posting_host_are_found(self):
   356          with tempfile.TemporaryDirectory() as t:
   357              for sub in ("cut", "qc"):
   358                  (Path(t) / sub).mkdir()
   359              (Path(t) / "cut" / "x.py").write_text("import requests\n")
   360              (Path(t) / "qc" / "y.py").write_text("U = 'https://graph." + "instagram.com/v1'\n")
   361              r = ck.publish_scan(Path(t))
   362          self.assertEqual(len(r["hits"]), 2)
   363  
   364  
   365  class SensitiveCheckTests(unittest.TestCase):
   366      def scan(self, **over):
   367          s = {"unmasked_hits": 0, "masked_hits": 0, "frames": 60, "ocr_frames": 60, "jev_frames": 30, "jev_expected": 30, "jev_ok": True,
   368               "jev_note": "", "video_sha256": "a" * 64, "excerpts": {"residual_hits": 0, "frames": 20, "ocr_frames": 20, "jev_ok": True, "jev_frames": 10, "jev_expected": 10}}
   369          s.update(over)
   370          return s
   371  
   372      def run_(self, s, tick=None):
   373          return by_id(ck.sensitive(s, video_sha="a" * 64, duration=30.0, tick=tick))
   374  
   375      def test_clean_scan_passes_but_the_tick_is_still_human(self):
   376          r = self.run_(self.scan())
   377          self.assertTrue(all(r[k]["pass"] for k in ("sensitive.hits", "sensitive.file", "sensitive.coverage", "sensitive.jev", "sensitive.excerpts")))
   378          self.assertFalse(r["sensitive.human_tick"]["pass"])
   379          self.assertEqual(r["sensitive.human_tick"]["level"], "human")
   380  
   381      def test_scan_of_another_file_fails(self):
   382          self.assertFalse(self.run_(self.scan(video_sha256="b" * 64))["sensitive.file"]["pass"])
   383  
   384      def test_short_or_partial_coverage_fails(self):
   385          self.assertFalse(self.run_(self.scan(frames=20, ocr_frames=20))["sensitive.coverage"]["pass"])
   386          self.assertFalse(self.run_(self.scan(ocr_frames=55))["sensitive.coverage"]["pass"])
   387  
   388      def test_jev_gap_fails(self):
   389          self.assertFalse(self.run_(self.scan(jev_ok=False))["sensitive.jev"]["pass"])
   390          self.assertFalse(self.run_(self.scan(jev_frames=10))["sensitive.jev"]["pass"])
   391  
   392      def test_excerpt_residual_or_missing_record_fails(self):
   393          self.assertFalse(self.run_(self.scan(excerpts={"residual_hits": 1, "frames": 20, "ocr_frames": 20, "jev_ok": True, "jev_frames": 10, "jev_expected": 10}))["sensitive.excerpts"]["pass"])
   394          self.assertFalse(self.run_(self.scan(excerpts=None))["sensitive.excerpts"]["pass"])
   395  
   396      def test_only_a_verified_tick_turns_the_tick_on(self):
   397          self.assertTrue(self.run_(self.scan(), {"ok": True, "approver": "devin", "digest": "d" * 64, "reasons": []})["sensitive.human_tick"]["pass"])
   398          self.assertFalse(self.run_(self.scan(), {"ok": False, "reasons": ["no approval"], "digest": None})["sensitive.human_tick"]["pass"])
   399          # a pack file named tick.json in the scan record changes nothing
   400          self.assertFalse(self.run_(self.scan(human_tick={"by": "me"}))["sensitive.human_tick"]["pass"])
   401  
   402  
   403  if __name__ == "__main__":
   404      unittest.main()
   405  
   406  
   407  class ConfirmBannedFramesTests(unittest.TestCase):
   408      """The 1 fps OCR read of dim terminal text came back as 'results P' for 'result: PASS' and hit the banned word. A second read decides."""
   409  
   410      class Hg7:
   411          def __init__(self, second):
   412              self.second = second
   413  
   414          def scan_text(self, text, pol, where):
   415              return [f"{where}: banned phrase 'results': '{text[:10]}'"] if self.second in text else []
   416  
   417      def test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay(self):
   418          import re
   419          from qc import runner
   420          self.assertTrue(re.match(runner._FRAME_HIT, "frame at 22s: banned phrase 'results': 'x'"))
   421          self.assertTrue(re.match(runner._FRAME_HIT, "frame at 22s: shows a price (price_approved is false): '$5'"))
   422          self.assertIsNone(re.match(runner._FRAME_HIT, "frame at 22s: shows the withheld product name (name_approved is false): 'x'"))
   423          self.assertIsNone(re.match(runner._FRAME_HIT, "hook: banned phrase 'best'"))
   424          kept, dropped = runner.confirm_banned_frames(Path("/nonexistent.mp4"), ["hook: banned phrase 'best'", "frame at 3s: price '$5'"], None, self.Hg7("zz"), Path(tempfile.mkdtemp()))
   425          self.assertEqual((len(kept), dropped), (2, []))
   426  
   427      def test_a_price_hit_needs_a_second_read_and_a_real_price_stands(self):
   428          """P13-D8-7: '€ 0' read from a dim cursor glyph failed one render of three identical edits. A price on screen reads again; noise does not."""
   429          import shutil
   430          import subprocess
   431          from qc import runner
   432  
   433          class PriceHg7:
   434              def __init__(self, text):
   435                  self.text = text
   436  
   437              def scan_text(self, t, pol, where):
   438                  return [f"{where}: shows a price (price_approved is false): {t[:6]!r}"] if self.text in t else []
   439  
   440          tmp = Path(tempfile.mkdtemp())
   441          try:
   442              from cut import seeded
   443              png = seeded._plant_png(tmp / "p.png", "$49 per month", y=900, size=72)
   444              vid = tmp / "v.mp4"
   445              subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", str(png), "-t", "1", "-r", "5", "-pix_fmt", "yuv420p", str(vid)],
   446                             capture_output=True)
   447              self.assertTrue(vid.is_file())
   448              f = ["frame at 0s: shows a price (price_approved is false): 'x'"]
   449              kept, dropped = runner.confirm_banned_frames(vid, f, None, PriceHg7("49"), tmp)
   450              self.assertEqual((kept, dropped), (f, []))
   451              kept, dropped = runner.confirm_banned_frames(vid, f, None, PriceHg7("zzzz"), tmp)
   452              self.assertEqual((kept, dropped), ([], f))
   453          finally:
   454              shutil.rmtree(tmp, ignore_errors=True)

 succeeded in 211ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast, re, subprocess
from html import unescape
reader='\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
masked=subprocess.check_output(['\\''python3'\\'','\\''-B'\\'',reader,'\\''08-audit/checks/HG7.py'\\''],text=True)
source='\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in masked.splitlines())
tree=ast.parse(source)
keep=[]
for node in tree.body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ('\\''_WORD'\\'','\\''_AMOUNT'\\'','\\''_CURRENCY'\\'','\\''_PERIOD'\\'','\\''_RATE'\\'','\\''_BILLING'\\'','\\''_OFFER'\\'','\\''PRICE'\\'','\\''_TIME'\\'','\\''_TIMING'\\'') for t in node.targets): keep.append(node)
    if isinstance(node,ast.FunctionDef) and node.name in ('\\''norm'\\'','\\''name_in'\\'','\\''vtt_text'\\''): keep.append(node)
ns={'\\''re'\\'':re,'\\''unescape'\\'':unescape}
exec(compile(ast.Module(body=keep,type_ignores=[]),'\\''<masked HG7 helpers>'\\'','\\''exec'\\''),ns)
for text in ('\\''Price: 29'\\'', '\\''It costs 29.'\\'', '\\''Starter 29/mo'\\'', '\\''USD 29'\\'', '\\''29 dollars'\\'', '\\''It is 20 per day'\\'', '\\''We finish 20 tasks per day'\\''):
    print(repr(text), '\\''price_detected='\\'', bool(ns['\\''PRICE'\\''].search(text)))
vtt='\\''WEBVTT\\n\\n00:00:00.000 --> 00:00:01.000\\nPrice: 29\\n'\\''
print('\\''caption price detected='\\'',bool(ns['\\''PRICE'\\''].search(ns['\\''vtt_text'\\''](vtt))))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 710ms:
'Price: 29' price_detected= False
'It costs 29.' price_detected= False
'Starter 29/mo' price_detected= False
'USD 29' price_detected= True
'29 dollars' price_detected= True
'It is 20 per day' price_detected= True
'We finish 20 tasks per day' price_detected= False
caption price detected= False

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_checks.py 307 365' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 227 265' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 101ms:
   307      def test_jev_ask_refuses_images_when_local_only(self):
   308          import os
   309          from unittest import mock
   310          from cut import jev
   311          sent = []
   312          with mock.patch.dict(os.environ, {jev.LOCAL_ONLY_ENV: "1"}):
   313              with self.assertRaises(jev.LocalOnlyRefused):
   314                  jev.ask({"x": 1}, {"q": jev.yes_no("q?")}, {"img": Path("/nope.png")}, step="t", runner=sent.append)
   315          self.assertEqual(sent, [])
   316  
   317  
   318  class RemovedWordsTests(unittest.TestCase):
   319      def take(self):
   320          return {"L1-t1": {"words": [{"w": "this", "s": 0.5, "e": 0.8}, {"w": "um", "s": 1.0, "e": 1.2}, {"w": "ready", "s": 1.6, "e": 2.0}]}}
   321  
   322      def edl(self, removed):
   323          return {"picked_takes": {"L1-t1": "L1"}, "words": [{"take": "L1-t1", "src_s": 0.5}, {"take": "L1-t1", "src_s": 1.6}],
   324                  "removed": [{"take": "L1-t1", "words": removed}] if removed is not None else []}
   325  
   326      def test_recorded_filler_is_fine(self):
   327          p, n = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "filler"}]), self.take())
   328          self.assertEqual((p, n), ([], 3))
   329  
   330      def test_unrecorded_word_is_a_problem(self):
   331          p, _ = ck.removed_words_problems(self.edl(None), self.take())
   332          self.assertEqual(len(p), 1)
   333  
   334      def test_negation_or_undecided_content_is_a_problem(self):
   335          t = self.take()
   336          t["L1-t1"]["words"][1]["w"] = "not"
   337          p, _ = ck.removed_words_problems(self.edl([{"w": "not", "s": 1.0, "e": 1.2, "kind": "negation"}]), t)
   338          self.assertIn("negation", p[0]["why"])
   339          p, _ = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "content"}]), self.take())
   340          self.assertIn("decision", p[0]["why"])
   341          p, _ = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "content", "decision": "aside"}]), self.take())
   342          self.assertEqual(p, [])
   343  
   344      def test_missing_take_is_a_problem(self):
   345          p, _ = ck.removed_words_problems(self.edl([]), {})
   346          self.assertEqual(len(p), 1)
   347  
   348  
   349  class PublishScanTests(unittest.TestCase):
   350      def test_real_code_is_clean(self):
   351          r = ck.publish_scan(Path(__file__).resolve().parents[2])
   352          self.assertGreater(r["files"], 10)
   353          self.assertEqual(r["hits"], [])
   354  
   355      def test_network_import_and_posting_host_are_found(self):
   356          with tempfile.TemporaryDirectory() as t:
   357              for sub in ("cut", "qc"):
   358                  (Path(t) / sub).mkdir()
   359              (Path(t) / "cut" / "x.py").write_text("import requests\n")
   360              (Path(t) / "qc" / "y.py").write_text("U = 'https://graph." + "instagram.com/v1'\n")
   361              r = ck.publish_scan(Path(t))
   362          self.assertEqual(len(r["hits"]), 2)
   363  
   364  
   365  class SensitiveCheckTests(unittest.TestCase):

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'lint-copy|def.*lint|write|mkdir' 06-templates/motion/_tools/mb" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def whisper_model|model|download' 03-pipelines/cut/common.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|audio.*empty|music.*transcript|throughput|price.*regex|price.*context' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 323ms:
06-templates/motion/_tools/mb:8:  mb snap          write the five frames (0/25/50/75/100%) next to each block.html
06-templates/motion/_tools/mb:10:  mb lint-copy     fail on banned claims, prices and withheld names in block defaults
06-templates/motion/_tools/mb:16:  mb judgepack     cut five frames across each block's entrance and write the blind-panel sheets (_reports/judge-pack)
06-templates/motion/_tools/mb:106:            p.write_text(t2)
06-templates/motion/_tools/mb:142:    (sd / "compositions").mkdir(parents=True)
06-templates/motion/_tools/mb:144:    (sd / "assets").mkdir()
06-templates/motion/_tools/mb:149:    (sd / "index.html").write_text(host_html(cid, dur, "compositions/block.html", vars_json))
06-templates/motion/_tools/mb:150:    (sd / "hyperframes.json").write_text(json.dumps({"paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}, "media": {"autoProxy": True}}))
06-templates/motion/_tools/mb:151:    (sd / "meta.json").write_text(json.dumps({"id": f"mb-{name}", "name": f"mb-{name}"}))
06-templates/motion/_tools/mb:182:    rep.mkdir(exist_ok=True)
06-templates/motion/_tools/mb:183:    if not a.only:  # a partial run must not overwrite the full report
06-templates/motion/_tools/mb:184:        (rep / "check-all.txt").write_text(f"npx {HF} check <stage>/<block>  (one HyperFrames project per block)\n\n" + "\n".join(out))
06-templates/motion/_tools/mb:213:    dest.mkdir(parents=True, exist_ok=True)
06-templates/motion/_tools/mb:282:def lint_block(name, text, brand):
06-templates/motion/_tools/mb:330:def cmd_lint_motion(a):
06-templates/motion/_tools/mb:352:def cmd_lint_copy(a):
06-templates/motion/_tools/mb:373:        print("\n".join(errs)); print("lint-copy: FAIL"); sys.exit(1)
06-templates/motion/_tools/mb:374:    print(f"lint-copy: PASS ({len(blocks(a.root, a.only))} blocks: no banned claim, no price, hook <= 7 words)")
06-templates/motion/_tools/mb:422:    out.parent.mkdir(exist_ok=True)
06-templates/motion/_tools/mb:508:    ref.mkdir(exist_ok=True)
06-templates/motion/_tools/mb:516:    szp.write_text(json.dumps(sz, indent=2) + "\n")
06-templates/motion/_tools/mb:533:    out.parent.mkdir(exist_ok=True)
06-templates/motion/_tools/mb:568:        (d / "brand.json").write_text(json.dumps(brand_obj, indent=2))
06-templates/motion/_tools/mb:597:    rep.mkdir(exist_ok=True)
06-templates/motion/_tools/mb:598:    if a.only:        # a partial run must not overwrite the full report or its proof sheet
06-templates/motion/_tools/mb:603:    (rep / "rebrand-test.json").write_text(json.dumps({
06-templates/motion/_tools/mb:631:    """Cut five frames across each block's entrance with `hyperframes snapshot` and write the blind-panel contact sheets
06-templates/motion/_tools/mb:639:    out.mkdir(parents=True, exist_ok=True)
06-templates/motion/_tools/mb:671:    (rep / "judge-pack-times.json").write_text(json.dumps(times, indent=1) + "\n")
06-templates/motion/_tools/mb:679:    ap.add_argument("cmd", choices=["sync", "stage", "check", "snap", "lint-motion", "lint-copy", "validate", "overlay", "pack", "rebrand-test", "phone-overlay", "judgepack", "all"])
06-templates/motion/_tools/mb:692:     "lint-copy": cmd_lint_copy, "validate": cmd_validate, "overlay": cmd_overlay, "pack": cmd_pack,

 succeeded in 528ms:
08-audit/findings.jsonl:69:{"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:115:{"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fix
08-audit/findings.jsonl:124:{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","sta
08-audit/findings.jsonl:134:{"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdi
08-audit/findings.jsonl:135:{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
08-audit/findings.jsonl:340:{"file":"08-audit/checks/D2.py","finding_ids":["R636"],"fix":"Talk span is measured from the audio (lead and tail silences from silencedetect); inner silences over 0.6 s fail; a failed decode fails. edl cuts must also be non-empty.","id":"P13-D2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"silence span depends on edl
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:477:{"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"
08-audit/findings.jsonl:478:{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:480:{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:481:{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues sl
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:484:{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding 
08-audit/findings.jsonl:560:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R560"],"fix":"checklib.pytest_part(..., require=) requires each named test to have run and PASSED (skipped, xfailed, deselected, errored or missing all fail). B1 B2 B3 B4 B5 D8 E3 HG2 HG7 I3 pass their *_REQUIRED tuples. Tests: PytestPartTests incl. test_every_row_that_runs_pytest_names_its_tests.","id":"P13-CL-4","package":"P13","severity"

 succeeded in 556ms:
03-pipelines/cut/common.py:74:    """Inside this block the cut sends nothing off this computer (no Jev frame check, no model take choice)."""
03-pipelines/cut/common.py:144:    out["whisper-model"] = "large-v3-turbo"
03-pipelines/cut/common.py:150:def whisper_model() -> Path:
03-pipelines/cut/common.py:156:        raise CutError("whisper large-v3-turbo model file not found (see 02-stack/versions.lock.json)")
03-pipelines/cut/common.py:181:    argv = ["whisper-cli", "-m", str(whisper_model()), "-f", str(wav), "-l", "en", "-ojf", "-of", str(stem),

 succeeded in 646ms:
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
   238      def art(self, *rels: str | Path) -> None:
   239          for r in rels:
   240              s = self.rel(r)
   241              if s not in self.artefacts:
   242                  self.artefacts.append(s)
   243  
   244      # ---- commands ----------------------------------------------------------------------------------------
   245      def _env(self, extra: dict | None = None) -> dict:
   246          env = envsafe.tool_env()
   247          env["ZS_ENGINE_ROOT"] = str(self.root)
   248          env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   249          env.update(extra or {})
   250          if extra:                                  # sanitise again: an override cannot bring back a billed key or token
   251              env = envsafe.tool_env(env)
   252          return env
   253  
   254      def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   255          t0 = time.time()
   256          hit = next((h for h in _BILLED_HOSTS for a in argv if h in str(a)), None)
   257          if hit:
   258              return Cmd(list(argv), 126, f"refused: the verifier does not call the billed host {hit}", 0.0)
   259          try:
   260              p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   261                                 env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   262              out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   263              big = len(out) > MAX_KEEP                # fail closed: a check must not scan only part of the output
   264              return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0, stdout=(p.stdout or "")[-MAX_KEEP:],
   265                         truncated=big)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast, re, subprocess
from html import unescape
from pathlib import Path
from types import SimpleNamespace
reader='\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
masked=subprocess.check_output(['\\''python3'\\'','\\''-B'\\'',reader,'\\''08-audit/checks/HG7.py'\\''],text=True)
source='\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in masked.splitlines())
tree=ast.parse(source)
run=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='\\''run'\\'')
audio=next(n for n in run.body if isinstance(n,ast.Try)).body
snippet=[n for n in audio if 192<=n.lineno<=213]
ns={'\\''vids'\\'':[Path('\\''/tmp/clean-no-speech.mp4'\\'')],'\\''model'\\'':'\\''unused'\\'','\\''tmp'\\'':Path('\\''/tmp'\\''),'\\''dv'\\'':['\\''v1'\\''],
    '\\''name_ok'\\'':False,'\\''price_ok'\\'':False,'\\''names'\\'':[],'\\''tr_bad'\\'':[],'\\''th'\\'':[],'\\''transcribed'\\'':0,'\\''parts'\\'':[],
    '\\''checklib'\\'':SimpleNamespace(cmd_json=lambda c: {'\\''streams'\\'':[]}),
    '\\''ctx'\\'':SimpleNamespace(sha=lambda p: '\\''digest'\\'',rel=str,sh=lambda *a,**k: SimpleNamespace(ok=True))}
exec(compile(ast.Module(body=snippet,type_ignores=[]),'\\''<masked HG7 audio branch>'\\'','\\''exec'\\''),ns)
print('\\''successful probe with no audio stream:'\\'',ns['\\''parts'\\''][0][1], '\\''bad evidence='\\'',ns['\\''tr_bad'\\''])
parse_empty=[n for n in ast.walk(run) if isinstance(n,ast.If) and n.lineno==206][0]
ns2={'\\''tx'\\'':'\\'''\\'','\\''tr_bad'\\'':[],'\\''label'\\'':'\\''clean music-only track'\\''}
wrapped=ast.For(target=ast.Name(id='\\''iteration'\\'',ctx=ast.Store()),iter=ast.List(elts=[ast.Constant(value=0)],ctx=ast.Load()),body=[parse_empty],orelse=[])
exec(compile(ast.fix_missing_locations(ast.Module(body=[wrapped],type_ignores=[])),'\\''<masked HG7 empty transcript branch>'\\'','\\''exec'\\''),ns2)
print('\\''successful empty transcript rejected:'\\'',bool(ns2['\\''tr_bad'\\'']))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 503ms:
successful probe with no audio stream: False bad evidence= ['/tmp/clean-no-speech.mp4: audio probe or no audio']
successful empty transcript rejected: True

codex
The probes confirmed that the price scanner misses `Price: 29` and `Starter 29/mo`. The audio branch also fails a successful probe with no audio, or a successful empty transcript. The spec permits a product film with no speaker, so that can reject a valid film.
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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 06-templates/motion/_tools/mb 340 378' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 07-outputs/acceptance-01/product/scenes.json 1 38' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 05-brand/claims.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/common.py 145 165' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md 1 155' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 32ms:
   145      out["hyperframes"] = HF.split("@")[1]
   146      return out
   147  
   148  
   149  # ---- whisper -------------------------------------------------------------------------------
   150  def whisper_model() -> Path:
   151      from _lib import versions
   152      lock = versions.load_lock()
   153      pat = os.path.expanduser(lock["tools"]["whisper-cli"]["files"][0]["glob"])
   154      hits = sorted(glob.glob(pat))
   155      if not hits:
   156          raise CutError("whisper large-v3-turbo model file not found (see 02-stack/versions.lock.json)")
   157      return Path(hits[0])
   158  
   159  
   160  def lexicon_prompt(root: Path | None = None, limit: int = 700) -> str:
   161      """The whisper initial prompt: lexicon terms, joined, capped. Comment lines are skipped."""
   162      p = (root or engine_root()) / "05-brand" / "lexicon.txt"
   163      terms = [t.strip() for t in p.read_text(encoding="utf-8").splitlines() if t.strip() and not t.startswith("#")]
   164      out = ""
   165      for t in terms:

 succeeded in 232ms:
   340      e, _ = lint_block("_shared/base.js", base_wrapped.replace("/*exit*/", "/*exit*/"), b)
   341      # base.js legitimately holds the exit ease via BRAND token (no literal ease string), so lint literal text
   342      errs += e
   343      for n in blocks(a.root, a.only):
   344          e, _ = lint_block(n, (Path(a.root) / n / "block.html").read_text(), b)
   345          errs += e
   346      if errs:
   347          print("\n".join(errs))
   348          print(f"lint-motion: FAIL ({len(errs)} findings)")
   349          sys.exit(1)
   350      print(f"lint-motion: PASS ({len(blocks(a.root, a.only))} blocks + base.js: no linear tween on UI, no ease-in outside exits, no scale(0), no loops, no bounce, no tween over {b['motion']['max_tween_s']}s unless marked /*long*/, no computed duration or ease)")
   351  
   352  def cmd_lint_copy(a):
   353      claims = (Path(a.brand).parent / "claims.md").read_text()
   354      spec = json.loads(re.search(r"```json\n(.*?)```", claims, re.S).group(1))
   355      errs = []
   356      for n in blocks(a.root, a.only):
   357          t = (Path(a.root) / n / "block.html").read_text()
   358          m = re.search(r"data-composition-variables='(.*?)'", t, re.S)
   359          vars_ = json.loads(m.group(1)) if m else []
   360          for v in vars_:
   361              d = str(v.get("default", ""))
   362              low = d.lower()
   363              for ph in spec["banned_phrases"]:
   364                  if re.search(rf"(?<![a-z]){re.escape(ph)}(?![a-z])", low):
   365                      errs.append(f"{n}: default of '{v['id']}' contains banned phrase '{ph}': {d!r}")
   366              for pat in spec["banned_patterns"] + spec.get("price_patterns", []):
   367                  if re.search(pat, d, re.I):
   368                      errs.append(f"{n}: default of '{v['id']}' matches banned pattern {pat}: {d!r}")
   369              if v["id"] == "hook" or v["id"] == "text" and n == "hook-title":
   370                  if len(d.split()) > 7:
   371                      errs.append(f"{n}: hook default has more than 7 words: {d!r}")
   372      if errs:
   373          print("\n".join(errs)); print("lint-copy: FAIL"); sys.exit(1)
   374      print(f"lint-copy: PASS ({len(blocks(a.root, a.only))} blocks: no banned claim, no price, hook <= 7 words)")
   375  
   376  # ---------- validate ----------
   377  def cmd_validate(a):
   378      errs = []

 succeeded in 243ms:
     1  {
     2    "encode": {
     3      "note": "each scene is one cached constant-bitrate segment; a film is their stream-copy join",
     4      "recipe": "cbr9000k-x264-slow-high-gop30-nalhrd-v1"
     5    },
     6    "flags": {
     7      "name_approved": false,
     8      "price_approved": false
     9    },
    10    "formats": {
    11      "16x9": {
    12        "render": {
    13          "audio": {
    14            "file": "product-bed-65s.m4a",
    15            "sha256": "0e2f4e07b94d813a976d97738d0ba00368258679cc874ce8f59de90691aca1bf"
    16          },
    17          "duration_s": 65.0,
    18          "output": "film-16x9.mp4",
    19          "output_sha256": "29dfb511712df273a7b72f61db20c735df46ba739cf281b0405c17b1ef6b0a11",
    20          "proxy": {
    21            "bytes": 792443,
    22            "file": "proxy-16x9.mp4",
    23            "sha256": "b1a783dedf4d44f271d65d8ec1760c137399c3592fdbfc260b15c9d1d25dc159"
    24          }
    25        },
    26        "role": "film",
    27        "scenes": [
    28          {
    29            "claims": [
    30              "C01"
    31            ],
    32            "dur": 5,
    33            "headline": "A customer asks. A person *decides.*",
    34            "id": "s01-hook",
    35            "kicker": "Product film",
    36            "kind": "hook",
    37            "step": "01 / 08",
    38            "support": "Drawn from real captures of the pilot build."

 succeeded in 199ms:
     1  # Claims
     2  
     3  Version 0.1.0-prename. What we may say, what we may not, and what has to be true before a claim ships. The nine cut rules come from `.claude/skills/cut-build-video/SKILL.md`. The QC gate (P4) and the cut pipeline read the machine-readable list at the bottom.
     4  
     5  ## The nine rules (never bend)
     6  
     7  1. A person reviews and posts. Agents never publish, schedule or upload.
     8  2. No revenue, ranking or result promises, in words or on screen.
     9  3. No prices on screen until the team approves them (`price_approved` in `brand.json`). Saying we disagreed on price is fine.
    10  4. Alex's other business never appears: no name, studio, products, or anything in the background.
    11  5. No client or tester material without their written permission on the ticket.
    12  6. No product name until it is picked (ZAB-51; `name_approved` in `brand.json`).
    13  7. No AI avatars and no AI-generated people (ZAB-54 is open).
    14  8. Blur or cut anything sensitive on screen.
    15  9. Nothing staged, and nothing out of order that changes what happened.
    16  
    17  ## Claims we can make (with the proof each one needs)
    18  
    19  | Claim | Proof required before it ships |
    20  |---|---|
    21  | "Three friends building in public, one video a day" | none beyond the calendar |
    22  | "N agents / N checks / N days" (a real number) | the number is visible in the footage, the repo or a log the reviewer can open |
    23  | "It works / it's live / it's green" | the screen shows it working at that moment in the video |
    24  | "It broke / we got stuck" | true, and shown. Stuck is a fine story |
    25  | "We built X in Y hours" | the commit or log timestamps show it |
    26  | "An agent did X without being asked" | the trace is on screen or in the cut sheet |
    27  
    28  ## Claims we never make
    29  
    30  - Anything about income, customers, growth, ranking, "top", "best", "#1", "guaranteed" or "results".
    31  - "Anyone can start a business in N minutes" or any time-to-result promise.
    32  - Comparisons to named competitors, or statements about another company's product.
    33  - Testimonials or tester quotes without written permission on the ticket.
    34  - That a person is replaced, or that an AI is a person.
    35  - Health, legal, tax or financial advice.
    36  - The product name or any price while its flag in `brand.json` is false.
    37  
    38  ## Withheld state
    39  
    40  When `name_approved` is false the blocks print a neutral `NAME PENDING` marker, never a guess. When `price_approved` is false the counter block refuses currency symbols and the QC gate fails any frame with a price.
    41  
    42  ## Machine-readable (read by `mb lint-copy`, `build.py` and the QC gate)
    43  
    44  `price_patterns` apply while `price_approved` is false and always in block defaults. `banned_phrases` and `banned_patterns` apply always. The withheld names are `name`, `product_name` and `name_candidates` in `brand.json`.
    45  
    46  ```json
    47  {
    48    "banned_phrases": [
    49      "guaranteed",
    50      "make money",
    51      "get rich",
    52      "passive income",
    53      "10x",
    54      "game-changer",
    55      "game changer",
    56      "revolutionize",
    57      "disrupt",
    58      "this changes everything",
    59      "stay tuned",
    60      "like and follow",
    61      "number one",
    62      "#1",
    63      "best in",
    64      "top rated",
    65      "results",
    66      "earn",
    67      "income",
    68      "revenue",
    69      "profit"
    70    ],
    71    "banned_patterns": [
    72      "\\b\\d+\\s?%\\s?(off|more|growth|roi)\\b"
    73    ],
    74    "blocked_while_flag_false": {
    75      "name_approved": [
    76        "{brand.name}",
    77        "{brand.product_name}"
    78      ],
    79      "price_approved": [
    80        "any currency amount"
    81      ]
    82    },
    83    "price_patterns": [
    84      "[$€£¥]\\s?\\d",
    85      "\\d\\s?(usd|dollars|bucks)\\b",
    86      "\\b\\d[\\d,.]*\\s?(per|a|/)\\s?(month|mo|year|yr|seat|user)\\b"
    87    ]
    88  }
    89  ```

 succeeded in 191ms:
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
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 79 94' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 784ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 41ms:
5b0d623ffcd8492f9e958ec338022d80bbbe868f34424a7726ab378abc8e96a0  08-audit/checks/HG7.py

codex
- BLOCK [08-audit/checks/HG7.py:34]: With `price_approved` false, `Price: 29` matches no PRICE alternative, so a product film displaying that price can pass the OCR scan. Fix: detect explicitly labelled amounts without requiring currency or a billing period.
- BLOCK [08-audit/checks/HG7.py:206]: A clean music-only product film fails HG7 when successful transcription produces empty text, although the spec permits films without speech. Fix: distinguish verified absence of speech from transcription failure and allow the former.

TOKEN 08-audit/checks/HG7.py@5b0d623ffcd8492f
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
97,500
- BLOCK [08-audit/checks/HG7.py:34]: With `price_approved` false, `Price: 29` matches no PRICE alternative, so a product film displaying that price can pass the OCR scan. Fix: detect explicitly labelled amounts without requiring currency or a billing period.
- BLOCK [08-audit/checks/HG7.py:206]: A clean music-only product film fails HG7 when successful transcription produces empty text, although the spec permits films without speech. Fix: distinguish verified absence of speech from transcription failure and allow the former.

TOKEN 08-audit/checks/HG7.py@5b0d623ffcd8492f
VERDICT: FINDINGS
