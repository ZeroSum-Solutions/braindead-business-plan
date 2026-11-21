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
session id: 01a1f98c-e95c-73a1-aeb4-b626bac181de
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG9.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll read HG9, its rubric, supporting code and known findings through the masking reader, then test any suspected defects in temporary probes.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'pwd; git config --get remote.origin.url; ls -la; ls -la ..; ls -l /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 157ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git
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
-rw-r--r--@ 1 zero-suminc.  wheel  1543 Nov 20 00:12 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n -i 'zs-agent-business|marketing.engine|HG9' /Users/zero-suminc./.codex/memories/MEMORY.md; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 409ms:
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

codex
I’m using the Karpathy review guidelines to keep each finding tied to a concrete input and a verified scoring error.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG9.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG9|HG.9|HG-9|HG 9' 01-plan/RUBRIC.md 08-audit/findings.jsonl; ls -la 08-audit/checks; ls -la 03-pipelines/verify; ls -la 03-pipelines/tests" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/runner.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/references/codex-tools.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 666ms:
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
     1  """The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.
     2  
     3  `run_all` does this, in this order:
     4    1. Parse 01-plan/RUBRIC.md (100 points, nine hard gates). A parse that does not add up stops the run.
     5    2. Gate CODE: the core (these files and RUBRIC.md) and every check file need a Sol review record for the bytes on
     6       disk. A changed file with no record scores 0 for the rows it decides.
     7    3. Start from empty: delete every output this verifier wrote earlier (A/checks, score.json, scorecard.md, review.html,
     8       manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
     9       a person made, and each is re-read from Slack before it counts.
    10    4. Rebuild the SQLite index from the JSONL tables (HG8), build the review index for O, start the slow commands.
    11    5. Run each check in its own try block. A check that raises scores 0 and says why.
    12    6. Add up. Pass needs 98 or more, every hard gate green and no open BLOCK finding.
    13    7. Write score.json and scorecard.md, then the review index for A, then check that every index link resolves.
    14  """
    15  from __future__ import annotations
    16  
    17  import fcntl
    18  import importlib.util
    19  import json
    20  import os
    21  import secrets
    22  import shutil
    23  import sys
    24  import time
    25  import traceback
    26  from datetime import datetime, timezone
    27  from pathlib import Path
    28  from typing import Callable
    29  
    30  from _lib.atomic import atomic_write_bytes, atomic_write_json
    31  from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    32  
    33  from . import codegate, ctx as ctxmod, decisions, findings, vrubric
    34  
    35  ACCEPT = "acceptance-01"
    36  LAST = ("HG8", "HG9", "HG3", "I4")           # these read the other checks' records, so they run after them. HG3 runs
    37                                               # after HG8 and HG9; I4 needs HG3's result, and its argv reaches the scorecard,
    38                                               # which `post_scan` rescans with the other written pages after the run
    39  SLOW = (("product", "check"),)         # started in the background before the first check
    40  CHECK_TIMEOUT = 1500
    41  
    42  
    43  def utc() -> str:
    44      return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    45  
    46  
    47  def paths(root: Path, name: str = ACCEPT) -> dict[str, Path]:
    48      root = Path(root)
    49      A, O = root / "08-audit" / name, root / "07-outputs" / name
    50      return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
    51              "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
    52              "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
    53  
    54  
    55  def clear_outputs(root: Path, name: str = ACCEPT) -> list[str]:
    56      """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    57      P = paths(root, name)
    58      gone: list[str] = []
    59      if P["checks"].is_dir():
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
    75      if path.stem == "I4" and hasattr(mod, "_snapshot"):
    76          from . import astra
    77          # Keep the check file immutable; creation and authentication use the same strict source policy.
    78          mod._snapshot = astra.authenticate_snapshot
    79      fn = getattr(mod, "run", None)
    80      if not callable(fn):
    81          raise RuntimeError(f"{path.name} has no run(ctx)")
    82      legacy_outputs = getattr(mod, "O", None) == f"07-outputs/{ACCEPT}"
    83  
    84      def run(cx):
    85          with decisions.for_run(cx.shared.acceptance):
    86              if legacy_outputs:
    87                  mod.O = f"07-outputs/{cx.shared.acceptance}"
    88              return fn(cx)
    89  
    90      return run
    91  
    92  
    93  def human_records_pending(shared, row: vrubric.Row) -> list[str]:
    94      """The decisions records this row needs (decisions.RECORDS naming the row) that `decisions.status` did not re-verify
    95      on Slack in this run. A HUMAN row whose carrier is another pipeline's ledger (decisions.EXTERNAL) is checked by its
    96      own check through that pipeline's verifier."""
    97      if "HUMAN" not in row.methods:
    98          return []
    99      dec = getattr(shared, "dec", None) or {}
   100      need = [r["id"] for r in decisions.RECORDS if row.id in r.get("rubric", [])]
   101      return [i for i in need if (dec.get(i) or {}).get("state") != "recorded"]
   102  
   103  
   104  def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
   105      root = shared.root
   106      P = paths(root, shared.acceptance)
   107      src_rel = f"08-audit/checks/{row.id}.py"
   108      src = root / src_rel
   109      cx = ctxmod.Ctx(shared, row.id)
   110      t0 = time.time()
   111      rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
   112                   "requirement": row.text[:600], "proof": row.proof,
   113                   "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
   114                   "check_file": src_rel}
   115      gate = codegate.check_record(root, row.id, src_rel)
   116      rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
   117                          "core_ok": core_ok, "core_reason": core_reason}
   118      try:
   119          if not src.is_file():
   120              res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
   121          else:
   122              res = load_check(src)(cx)
   123              if not isinstance(res, dict) or "passed" not in res:
   124                  res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
   125      except Exception as exc:                         # a crash scores 0 and says where
   126          tb = traceback.format_exc().splitlines()
   127          res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   128      if res.get("passed") is not True:                # only a real True passes: "false", 1 or a list is not a pass
   129          res["passed"] = False
   130      pend = human_records_pending(shared, row)
   131      if pend and res["passed"]:                       # a HUMAN row passes only with every re-verified signed record
   132          res = dict(res, passed=False, waiting_on_person=True, waiting_for=f"signed records not re-verified: {pend}",
   133                     blocker=f"waiting on a person: signed records not re-verified on Slack: {pend}")
   134      waiting = bool(res.get("waiting_on_person"))       # any truthy wait marker waits (fails closed)
   135      if waiting and res.get("passed"):                # waiting on a person always wins over a machine pass
   136          res["passed"] = False
   137      would_pass = res.get("passed") is True
   138      gated = (would_pass or waiting) and not (gate.ok and core_ok)
   139      passed = would_pass and gate.ok and core_ok
   140      status = "pass" if passed else ("waiting" if waiting and gate.ok and core_ok else "fail")
   141      if gated:
   142          res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   143      rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   144      rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   145                  "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   146                  "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   147                  "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   148      if write:
   149          atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   150      return rec
   151  
   152  
   153  def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
   154      sel = [r for r in rows if not only or r.id in only]
   155      first = [r for r in sel if r.id not in LAST]
   156      last = [r for r in sel if r.id in LAST]
   157      last.sort(key=lambda r: LAST.index(r.id))
   158      return first + last
   159  
   160  
   161  def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
   162      """Tracked BLOCKs whose named rubric rows have not all passed in this run: they count as open."""
   163      out = []
   164      for fid, r in findings.current(frows).items():
   165          if r.get("severity") == "BLOCK" and r.get("status") == "tracked":
   166              by = r.get("tracked_by") or []
   167              if not by or not all(recs.get(t, {}).get("passed") for t in by):
   168                  out.append(fid)
   169      return sorted(out)
   170  
   171  
   172  ASTRA_GAP_PART = "Astra's total is within 2 points of the code total"
   173  # RUBRIC I4: these I4 parts are acceptance conditions of the whole run, not only of row I4's 2 points. Freshness, independence,
   174  # completeness, a judgment for every row, the 2-point gap, a reason for each difference and no pass over an Astra fail.
   175  ASTRA_MANDATORY = (
   176      "08-audit/acceptance-01/astra-scorecard.md exists",
   177      "the scorecard is not stale",
   178      "the 8 Astra sections",
   179      "Astra gave a judgment",
   180      ASTRA_GAP_PART,
   181      "every row where the two disagree",
   182      "no criterion Astra marks failed",
   183      "Astra's stated total equals",
   184  )
   185  
   186  
   187  def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
   188      """RUBRIC: Astra freshness, independence, completeness, the 2-point gap and the absence of a code pass over an Astra fail
   189      fail the run, not only row I4. The run passes this only when I4 ran and every mandatory part of it held (I4 can fail on
   190      its planted checks and lose its 2 points alone)."""
   191      if not any(x.id == "I4" for x in rows):         # the pinned rubric always has I4; a test rubric may not
   192          return True, "no I4 row in this rubric"
   193      r = recs.get("I4")
   194      if not r:
   195          return False, "I4 did not run: the Astra total is not compared"
   196      parts = [p for p in (r.get("parts") or []) if isinstance(p, dict)]
   197      bad: list[str] = []
   198      for want in ASTRA_MANDATORY:
   199          part = next((p for p in parts if str(p.get("name", "")).startswith(want)), None)
   200          if part is None:
   201              bad.append(f"missing part {want[:48]!r}")
   202          elif part.get("ok") is not True:
   203              bad.append(f"{want[:48]!r}: {str(part.get('detail', ''))[:120]}")
   204      gap = next((p for p in parts if str(p.get("name", "")).startswith(ASTRA_GAP_PART)), None)
   205      detail = str((gap or {}).get("detail", ""))[:200]
   206      return (not bad), ("; ".join(bad)[:400] if bad else detail)
   207  
   208  
   209  def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
   210      scored = [r for r in rows if r.kind == "row"]
   211      gates = [r for r in rows if r.kind == "gate"]
   212      earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
   213      gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
   214                         "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
   215      red = [g for g, v in gate_doc.items() if not v["green"]]
   216      waiting = [r.id for r in rows if recs.get(r.id, {}).get("status") == "waiting"]
   217      failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"] and r.id not in waiting]
   218      open_block = list(findings_sum["open_block"]) + [i for i in (held or []) if i not in findings_sum["open_block"]]
   219      astra_ok, astra_why = astra_gap(rows, recs)
   220      ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows) and astra_ok
   221      return {"astra_gap_ok": astra_ok, "astra_gap": astra_why, "earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
   222              "gates": gate_doc, "gates_green": len(gates) - len(red), "gates_total": len(gates), "failed_rows": failed,
   223              "waiting_on_person": waiting, "open_block_findings": open_block}
   224  
   225  
   226  def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
   227      t = doc["totals"]
   228      out = [f"# Scorecard: {doc['run_id']}", "",
   229             f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
   230             f"**{t['earned']} of {t['possible']}** (pass mark {t['pass_mark']}). Hard gates green: {t['gates_green']} of {t['gates_total']}. "
   231             f"Open BLOCK findings: {len(t['open_block_findings'])}. Result: **{'PASS' if t['pass'] else 'NOT PASSED'}**.", ""]
   232      if t["waiting_on_person"]:
   233          out.append(f"Waiting on a person (not failed by the machine): {', '.join(t['waiting_on_person'])}.")
   234      if t["failed_rows"]:
   235          out.append(f"Failed rows: {', '.join(t['failed_rows'])}.")
   236      out += ["", "Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.", "",
   237              "| ID | Pts | Got | Status | Judge | Observed | Blocker |", "|---|---|---|---|---|---|---|"]
   238  
   239      def cell(s, n):
   240          s = str(s or "").replace("|", "/").replace("\n", " ")
   241          return s if len(s) <= n else s[: n - 1] + "…"
   242  
   243      for r in rows:
   244          x = recs.get(r.id)
   245          if x is None:
   246              out.append(f"| {r.id} | {r.weight or 'gate'} | 0 | not run | {r.judge} | | |")
   247              continue
   248          out.append(f"| {r.id} | {r.weight or 'gate'} | {x['points'] if r.kind == 'row' else ('green' if x['passed'] else 'red')} | {x['status']} | "
   249                     f"{cell(r.judge, 28)} | {cell(x.get('observed'), 170)} | {cell(x.get('blocker'), 170)} |")
   250      out += ["", "## Row detail", ""]
   251      for r in rows:
   252          x = recs.get(r.id)
   253          if x is None:
   254              continue
   255          cg = x["code_gate"]
   256          out += [f"### {r.id} ({r.weight or 'hard gate'}): {x['status']}", "",
   257                  f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
   258                  f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
   259                  f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
   260                  f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
   261                  f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
   262                  f"- Observed: {cell(x.get('observed'), 900)}"]
   263          if x.get("blocker"):
   264              out.append(f"- Blocker: {cell(x['blocker'], 900)}")
   265          for c in x["commands"][:6]:
   266              out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
   267          out.append("")
   268      return "\n".join(out) + "\n"
   269  
   270  
   271  def post_scan(root: Path, files: list[Path]) -> list[str]:
   272      """Rescan what the run wrote after HG3 ran (score, scorecard, review page, manifest) with HG3's own patterns."""
   273      try:
   274          spec = importlib.util.spec_from_file_location("verify_hg3_patterns", Path(root) / "08-audit" / "checks" / "HG3.py")
   275          mod = importlib.util.module_from_spec(spec)
   276          spec.loader.exec_module(mod)
   277          pats = dict(getattr(mod, "PATTERNS"))
   278      except Exception as exc:                         # no patterns: fail closed
   279          return [f"HG3 patterns not loadable: {type(exc).__name__}"]
   280      hits = []
   281      for f in files:
   282          if not f.is_file():
   283              continue
   284          t = f.read_text(encoding="utf-8", errors="replace")
   285          hits += [f"{f.name}: {name}" for name, rx in pats.items() if rx.search(t)]
   286      return hits
   287  
   288  
   289  class RunLocked(RuntimeError):
   290      """Another verify run holds this root."""
   291  
   292  
   293  def _take_run_lock(root: Path):
   294      """One run per root at a time (a nightly run, a manual run and an Astra run share the output paths). The lock is an
   295      flock on a file in 08-audit/verify/; the operating system frees it when the process ends, so a crash leaves no stale lock."""
   296      d = Path(root) / "08-audit" / "verify"
   297      d.mkdir(parents=True, exist_ok=True)
   298      fh = open(d / "run.lock", "a+")
   299      try:
   300          fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
   301      except OSError:
   302          fh.close()
   303          raise RunLocked(f"another verify run holds {d / 'run.lock'}; wait for it to finish")
   304      return fh
   305  
   306  
   307  def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
   308              reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True,
   309              name: str = ACCEPT) -> tuple[dict, int]:
   310      """`name` is the --run name: the audit folder 08-audit/<name> and the outputs 07-outputs/<name> come from it (ctx.A, ctx.O)."""
   311      root = Path(root)
   312      lock = _take_run_lock(root) if write else None
   313      prev_root = os.environ.get("ZS_ENGINE_ROOT")
   314      os.environ["ZS_ENGINE_ROOT"] = str(root)
   315      P = paths(root, name)
   316      started = utc()
   317      run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
   318      rows = vrubric.load(root)
   319      core = codegate.check_core(root)
   320      shared = ctxmod.Shared(root, run_id, name)
   321      cleared: list[str] = []
   322      try:
   323          if only is None and write:
   324              cleared = clear_outputs(root, name)
   325          if write:
   326              P["checks"].mkdir(parents=True, exist_ok=True)
   327          shared.cleared = cleared                                   # type: ignore[attr-defined]
   328          shared.write = write                                       # type: ignore[attr-defined]  (a check that writes an artefact skips it on a dry run)
   329          shared.started = started                                   # type: ignore[attr-defined]
   330          shared.rows = rows                                         # type: ignore[attr-defined]
   331          shared.core = core                                         # type: ignore[attr-defined]
   332          shared.dec = (decisions.refresh(root, reader=reader, offline=offline, name=name) if write      # type: ignore[attr-defined]
   333                        else decisions.status(root, reader=reader, offline=offline, name=name))
   334          shared.reader = reader                                     # type: ignore[attr-defined]
   335          pre = ctxmod.Ctx(shared, "_pre")
   336          if only is None and rebuild_db and write:
   337              db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
   338              shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
   339          if index and only is None and write:
   340              from . import index as idx
   341              idx.build(root, phase=1, name=name)
   342          for pipe, sub in (SLOW if only is None and write else ()):
   343              pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
   344          recs: dict[str, dict] = {}
   345          shared.results = recs
   346          for row in order(rows, only):
   347              say(f"  {row.id:<4} ...")
   348              rec = run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=started, write=write)
   349              recs[row.id] = rec
   350              say(f"  {row.id:<4} {rec['status']:<7} {rec['points'] if row.kind == 'row' else ''}{'' if row.kind == 'row' else ('green' if rec['passed'] else 'red')}  {str(rec.get('observed'))[:110]}")
   351          frows = findings.compile_findings(root)              # recomputed from the review files, not the file on disk
   352          fsum = findings.summary(frows)
   353          totals = score(rows, recs, fsum, held_tracked(frows, recs))
   354          finished = utc()
   355          doc = {"schema": "score-v1", "run_id": run_id, "acceptance": name, "root": str(root), "started_at": started,
   356                 "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
   357                 "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
   358                 "partial_run": only is not None, "totals": totals, "findings": fsum,
   359                 "decisions": {k: v["state"] for k, v in shared.dec.items()},
   360                 "rows": [{"id": r.id, "weight": r.weight, "kind": r.kind, "judge": r.judge, "status": recs[r.id]["status"],
   361                           "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{name}/checks/{r.id}.json",
   362                           "record_sha256": (sha256_file(P["checks"] / f"{r.id}.json") if write else sha256_json(recs[r.id]))}
   363                          for r in rows if r.id in recs]}
   364          if write and only is None:
   365              def emit() -> None:
   366                  atomic_write_json(P["score"], doc)
   367                  atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
   368              emit()
   369              if index:
   370                  from . import index as idx
   371                  chk = idx.build(root, phase=2, name=name)
   372                  hits = post_scan(root, [P["score"], P["scorecard"], P["review"], P["manifest"]])
   373                  doc["index"], doc["post_scan"] = chk, hits
   374                  if totals["pass"] and (not chk.get("ok") or hits):   # a broken index or a leak in the pages fails the run
   375                      totals["pass"] = False
   376                      totals["after_write"] = (["review index check failed"] if not chk.get("ok") else []) + hits[:5]
   377                      emit()
   378                      doc["index"] = idx.build(root, phase=2, name=name)
   379                  atomic_write_json(P["score"], doc)
   380          return doc, (0 if totals["pass"] else 1)
   381      finally:
   382          shared.close()
   383          if lock is not None:
   384              lock.close()
   385          if prev_root is None:
   386              os.environ.pop("ZS_ENGINE_ROOT", None)
   387          else:
   388              os.environ["ZS_ENGINE_ROOT"] = prev_root
     1  ## Subagent dispatch requires multi-agent support
     2  
     3  Add to your Codex config (`~/.codex/config.toml`):
     4  
     5  ```toml
     6  [features]
     7  multi_agent = true
     8  ```
     9  
    10  This enables the multi-agent tools that skills like
    11  `dispatching-parallel-agents` and `subagent-driven-development` use.
    12  Which tools you get depends on the multi-agent version your model
    13  preset selects (current presets run V2; older ones run V1). Trust your
    14  actual tool list over any table — including this one — when they
    15  disagree.
    16  
    17  - **Spawning:** give children a clean context with
    18    `spawn_agent {fork_turns: "none"}`; the default `"all"` copies your
    19    entire transcript into the child. On Codex 0.145+, role files under
    20    `~/.codex/agents/` attach to isolated forks via `agent_type`.
    21    Full-history forks accept `model` and `reasoning_effort` overrides
    22    (only `agent_type` is refused there) — isolated forks are the SDD
    23    default for context hygiene, not because overrides require them.
    24  - **Fix rounds:** resume the implementer with `followup_task` — it
    25    delivers your message, triggers a turn, and transparently reloads a
    26    child the harness evicted. Never dispatch a fresh implementer on the
    27    theory that a spawned agent cannot be messaged again; on V2 it
    28    always can.
    29  - **Lifecycle:** V2 has no `close_agent`. Finished children are
    30    evicted automatically when slots are needed; leaving them unclosed
    31    costs nothing. Only V1 sessions have `close_agent` — there, close
    32    reviewers when their review returns, and close each implementer
    33    after its task's review passes.
    34  - **Model names:** never copy a model name from a skill, table, or old
    35    session into `spawn_agent` without checking it against your current
    36    spawn allowlist — V2 accepts only V2-capable presets and hard-errors
    37    on the rest.
    38  
    39  ## Waiting on children
    40  
    41  `wait_agent` is an event subscription, not a poll: a long wait wakes
    42  the moment a child produces mailbox activity, with the same latency as
    43  a short one. Short-timeout polling buys nothing and costs a tool call —
    44  and a context rebill — per poll. In measured sessions, roughly
    45  two-thirds of all wait calls were short polls that timed out.
    46  
    47  - While you still have local work, do not wait at all. A completed
    48    child's final answer is pushed into your mailbox and arrives with
    49    your next turn.
    50  - When you are genuinely idle with children outstanding, wait in
    51    bounded stretches: `wait_agent` with `timeout_ms` 300000-600000
    52    (5-10 minutes). After each stretch — wake or timeout — post one
    53    status line, run `list_agents`, and chase any child that finished
    54    without reporting. Never stack polls shorter than five minutes; the
    55    event subscription wakes a bounded stretch just as fast as a short
    56    one.
    57  - Completion mail cannot wake an idle controller (it is delivered
    58    without triggering a turn); covering that idle window is
    59    `wait_agent`'s only job. A stretch that times out with no activity
    60    is your cue to reconcile, not to shorten the next stretch.
    61  
    62  ## Model routing on spawns
    63  
    64  Every `spawn_agent` you issue — including when you are yourself a
    65  spawned child running a fan-out — sets `model` AND `reasoning_effort`
    66  explicitly, per the Model Selection rules of the skill you are
    67  executing. Setting `model` alone is a trap: the child's effort
    68  silently resets to that model's default, not to yours.
    69  
    70  Ask your human partner to add a machine-level backstop to
    71  `~/.codex/config.toml` so any spawn that slips through still routes to
    72  a deliberate tier instead of silently inheriting the session's most
    73  expensive model:
    74  
    75  ```toml
    76  [agents]
    77  default_subagent_model = "<a mid-tier model from your spawn allowlist>"
    78  default_subagent_reasoning_effort = "medium"
    79  ```
    80  
    81  ## Environment Detection
    82  
    83  Skills that create worktrees or finish branches should detect their
    84  environment with read-only git commands before proceeding:
    85  
    86  ```bash
    87  GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
    88  GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
    89  BRANCH=$(git branch --show-current)
    90  ```
    91  
    92  - `GIT_DIR != GIT_COMMON` → already in a linked worktree (skip creation)
    93  - `BRANCH` empty → detached HEAD (cannot branch/push/PR from sandbox)
    94  
    95  See `using-git-worktrees` Step 0 and `finishing-a-development-branch`
    96  Step 1 for how each skill uses these signals.
    97  
    98  ## Codex App Finishing
    99  
   100  When the sandbox blocks branch/push operations (detached HEAD in an
   101  externally managed worktree), the agent commits all work and informs
   102  the user to use the App's native controls:
   103  
   104  - **"Create branch"** — names the branch, then commit/push/PR via App UI
   105  - **"Hand off to local"** — transfers work to the user's local checkout
   106  
   107  The agent can still run tests, stage files, and output suggested branch
   108  names, commit messages, and PR descriptions for the user to copy.

 exited 1 in 949ms:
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
     1  """HG9 (CMD plus HUMAN): independent review done. Recompiles 08-audit/findings.jsonl from the review files and compares it with the file on
     2  disk, checks every package's Sol review is a complete read-only gpt-6.1-sol session with the transcript bytes on record, finds no open BLOCK,
     3  checks that each tracked BLOCK names a rubric row that exists, re-verifies the CODE gate for every check file and the verifier core, and
     4  waits for Devin's record that he has read the findings. This check runs after every other check of the run."""
     5  import json
     6  import re
     7  
     8  from verify import codegate, findings
     9  
    10  CLOSED = frozenset(codegate.CLOSED) | {"closed-after-escalation"}
    11  STATUSES = CLOSED | {"tracked", "open", "partial"}
    12  
    13  
    14  def _provenance(row, ledger, title):
    15      bases = [r for r in ledger if all(r.get(k) == row[k] for k in ("id", "package", "severity"))
    16               and findings._same_finding(str(r.get("title") or ""), row["title"])]
    17      if len(bases) != 1:
    18          return {}
    19      base, out = bases[0], {}
    20      file, loc = base.get("file"), findings._LOCATION.search(title)
    21      if isinstance(file, str) and not file.startswith("/") and ".." not in file.split("/") and loc \
    22              and (file == loc.group(1) or file.endswith("/" + loc.group(1))):
    23          out["file"] = file
    24      ids = base.get("finding_ids")
    25      if isinstance(ids, list) and ids and all(isinstance(i, str) and i.strip() for i in ids) and len(set(ids)) == len(ids):
    26          out["finding_ids"] = ids
    27      if base.get("fingerprint") == findings.finding_fingerprint(row["severity"], title):
    28          out["fingerprint"] = base["fingerprint"]
    29      return out
    30  
    31  
    32  def _supplemental(ctx, p, text):
    33      try:
    34          doc = json.loads(text)
    35          body = doc.get("text", "") if isinstance(doc, dict) else ""
    36          body = body if isinstance(body, str) else ""
    37      except ValueError:
    38          doc, body = None, text
    39      native = re.fullmatch(r"audit-(carbon|grok)-[A-Za-z0-9_-]+", p.stem)
    40      if not native:
    41          return body, False
    42      if native.group(1) == "grok":
    43          usage = doc.get("modelUsage") if isinstance(doc, dict) else None
    44          if not (isinstance(doc, dict) and isinstance(doc.get("text"), str) and doc.get("stopReason") == "end_turn"
    45                  and isinstance(usage, dict) and usage and all(isinstance(k, str) and k.startswith("grok-")
    46                      and isinstance(v, dict) and type(v.get("modelCalls")) is int and v["modelCalls"] > 0
    47                      for k, v in usage.items())):
    48              return body, False
    49      elif doc is not None:
    50          return body, False
    51      # Native archives have no Codex session: bind both their bytes and successful receipt to the committed archive.
    52      for path in (p, p.with_suffix(".exit")):
    53          rel = path.relative_to(ctx.root.resolve()).as_posix()
    54          if codegate._transcript_path(ctx.root, {"transcript": rel}) != path or not path.is_file():
    55              return body, False
    56          current = ctx.text(rel)
    57          saved = ctx.sh(["git", "cat-file", "blob", f"HEAD:./{rel}"], timeout=30)
    58          if not saved.ok or saved.stdout != current or (path != p and current.strip() != "0"):
    59              return body, False
    60      return body, True
    61  
    62  
    63  def _compile(ctx):
    64      root = ctx.root.resolve()
    65      managed = set(findings.PACKAGES) | {f"{pk}R" for pk in findings.RERUNS}
    66      # The core independently compiles packages, but carries other rounds over from the ledger.
    67      rows = [r for r in findings.compile_findings(root) if r.get("package") in managed
    68              and str(r.get("id", "")).startswith(r["package"] + "-")]
    69      sources = {p: p.stem.removesuffix("-sol") for p in (root / findings.REVIEWS).glob("*-sol.md")
    70                 if p.stem.removesuffix("-sol") not in findings.PACKAGES}
    71      reruns = {root / rel for rel in findings.RERUNS.values()}
    72      archives = {p for p in (root / codegate.REVIEWS / "transcripts").glob("*.md") if p not in reruns}
    73      sources.update({p: p.stem for p in archives})
    74      ledger = findings.read(root)
    75      registered = {p for r in ledger for rel in str(r.get("source") or "").split(";")
    76                    if (p := codegate._transcript_path(root, {"transcript": rel.strip()}))}
    77      registered_rounds = {r.get("package") for r in ledger if isinstance(r.get("package"), str)}
    78      confirmations = {}
    79      for rp in (root / codegate.REVIEWS).glob("*.json"):
    80          rec = ctx.json(rp, {})
    81          if not isinstance(rec, dict):
    82              continue
    83          for field in ("transcript", "confirm_transcript"):
    84              p = codegate._transcript_path(root, rec, field)
    85              if p and p.is_file() and p not in reruns and p.stem.removesuffix("-sol") not in findings.PACKAGES:
    86                  registered.add(p)
    87                  sources.setdefault(p, p.stem.removesuffix("-sol"))
    88                  if field == "confirm_transcript" or rec.get("verdict") == "clean":
    89                      members = rec.get("files") if rp.stem == "_core" else {rec.get("path"): rec.get("sha256")}
    90                      valid = isinstance(members, dict) and all(isinstance(k, str) and isinstance(v, str)
    91                              and re.fullmatch(r"[0-9a-f]{64}", v) for k, v in members.items())
    92                      tokens = [codegate.token(k, v) for k, v in members.items()] if valid else []
    93                      confirmations.setdefault(p, []).append((rec, field, tokens))
    94      fixes = {p.stem.removesuffix("-fixes"): p for p in (root / findings.REVIEWS).glob("*-fixes.md")
    95               if p.stem.removesuffix("-fixes") not in managed}
    96      errors, seen = [], set()
    97      bound = all(r.get("source_bound") for r in rows if r.get("kind") == "review")
    98      for p, pk in sorted(sources.items()):
    99          rel = p.relative_to(root).as_posix()
   100          text = ctx.text(rel)
   101          body = findings.final_answer(text)
   102          if p in archives and p.resolve() not in registered and pk not in registered_rounds and pk not in fixes \
   103                  and ctx.text(p.with_suffix(".exit")).strip() != "0":
   104              # Only the trusted session store can establish an unfinished attempt.
   105              ok, why = codegate._authenticate_session(text, root)
   106              if not ok and why == "the stored session never completed with a final message":
   107                  continue
   108          if pk in seen:
   109              errors.append(f"duplicate review round {pk}")
   110          seen.add(pk)
   111          if p.name.endswith("-sol.md") or re.search(r"^model: gpt-6\.1-sol\s*$", text[:4000], re.M):
   112              ok, why = codegate._check_transcript(root, {"transcript": rel, "transcript_sha256": ctx.sha(rel)}, None)
   113              if not ok:
   114                  errors.append(f"{rel}: {why}")
   115          elif "\ncodex\n" in text:
   116              model = re.search(r"^model:\s*(\S+)\s*$", text[:4000], re.M)
   117              ok, why = codegate._authenticate_session(text, root, model_expected=model.group(1) if model else "")
   118              if not ok or ctx.text(p.with_suffix(".exit")).strip() != "0":
   119                  errors.append(f"{rel}: {why}; requires exit 0")
   120          else:
   121              body, ok = _supplemental(ctx, p, text)
   122              if p not in archives or not ok:
   123                  errors.append(f"{rel}: no authenticated review transcript or valid committed native archive")
   124          bullets = list(findings._BULLET.finditer(body))
   125          if not bullets and not findings._NONE.search(body):
   126              fingerprints = re.findall(r"[\w./-]+@[0-9a-f]{16}\b", body)
   127              rec = {"transcript": rel, "transcript_sha256": ctx.sha(rel)}
   128              proofs = confirmations.get(p.resolve(), [(rec, "transcript", fingerprints[:1])])
   129              if not any(tokens and all(codegate._check_transcript(root, rec, token, field)[0] for token in tokens)
   130                         for rec, field, tokens in proofs):
   131                  errors.append(f"{rel}: no review findings or authenticated clean answer")
   132          fp = fixes.get(pk)
   133          dispositions = findings.parse_fixes(ctx.text(fp), pk) if fp else []
   134          by_id, duplicates = {}, set()
   135          for r in dispositions:
   136              if r["id"] in by_id:
   137                  errors.append(f"{pk}: duplicate disposition {r['id']}")
   138                  duplicates.add(r["id"])
   139              by_id[r["id"]] = r
   140          matches = [[rid for rid, r in by_id.items() if r["severity"] == m.group(1)
   141                      and findings._disposition_matches(r, m.group(1), m.group(2))] for m in bullets]
   142          uses = {rid: sum(rid in candidates for candidates in matches) for rid in by_id}
   143          counts, used = {"BLOCK": 0, "WARN": 0, "NIT": 0}, set()
   144          for m, candidates in zip(bullets, matches):
   145              sev = m.group(1)
   146              counts[sev] += 1
   147              fix = by_id[candidates[0]] if len(candidates) == 1 and uses[candidates[0]] == 1 \
   148                  and candidates[0] not in duplicates else None
   149              if candidates and fix is None:
   150                  errors.append(f"{pk}: ambiguous disposition for {sev} finding {counts[sev]}")
   151              rid = fix["id"] if fix else f"{pk}-{sev[0]}{counts[sev]}"
   152              # Unmatched dispositions are retained below; they must not overwrite an open reviewer finding.
   153              while fix is None and rid in by_id:
   154                  rid += "-unaccounted"
   155              row = {"id": rid, "package": pk, "severity": sev, "title": m.group(2)[:240],
   156                     "status": "open", "verdict": "no disposition recorded", "fix": "", "source": rel}
   157              row.update(_provenance(row, ledger, m.group(2)))
   158              if fix:
   159                  used.add(rid)
   160                  row.update({k: fix[k] for k in ("status", "verdict", "fix")})
   161                  closure = fix["verdict"].strip().lower()
   162                  if closure in CLOSED and fix["fix"].strip():
   163                      row["status"] = closure
   164                  row["source"] = fp.relative_to(root).as_posix()
   165                  if findings.ROUND_FIXES.get(pk) == row["source"]:
   166                      row["original_status"] = "open"
   167              rows.append(row)
   168          unmatched = sorted(set(by_id) - used)
   169          if unmatched:
   170              errors.append(f"{pk}: dispositions without matching reviewer findings {unmatched[:3]}")
   171              rows.extend(dict(by_id[rid], source=fp.relative_to(root).as_posix()) for rid in unmatched)
   172      for pk in sorted(set(fixes) - seen):
   173          errors.append(f"{pk}: dispositions have no review transcript")
   174          fp = fixes[pk]
   175          rows.extend(dict(r, source=fp.relative_to(root).as_posix()) for r in findings.parse_fixes(ctx.text(fp), pk))
   176      for row in rows:
   177          if row.get("id") in findings.SOURCE_BINDING and row.get("status") in CLOSED and not bound:
   178              row["status"] = "open"
   179              row["verdict"] = "needs a valid confirmation record for every package"
   180      return rows, errors
   181  
   182  
   183  def _summary(rows):
   184      s = findings.summary(rows)
   185      s["open_block"] = [i for i, r in findings.current(rows).items() if r.get("severity") == "BLOCK"
   186                         and r.get("status") not in CLOSED | {"tracked"}]
   187      return s
   188  
   189  
   190  def run(ctx):
   191      parts = []
   192      sh = ctx.shared
   193      root = ctx.root
   194      disk = findings.read(root)
   195      # every non-empty line of the file on disk is a JSON object (a torn or malformed line fails here, it is not skipped)
   196      raw = [ln for ln in ctx.text(findings.FINDINGS).splitlines() if ln.strip()]
   197      strict = ctx.jsonl(findings.FINDINGS, strict=False)
   198      fresh, round_errors = _compile(ctx)
   199      key = lambda rows: sorted(json.dumps({k: v for k, v in r.items()}, sort_keys=True) for r in rows)
   200      parts.append(("08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses",
   201                    bool(disk) and len(raw) == len(strict) == len(disk) and key(disk) == key(fresh),
   202                    f"{len(raw)} lines, {len(strict)} parse, {len(disk)} rows read, {len(fresh)} compiled"))
   203      parts.append(("every review round is reconstructed from its transcript and dispositions independently of findings.jsonl",
   204                    not round_errors, f"source errors {round_errors[:3]}"))
   205      sev_ok = {"BLOCK", "WARN", "NIT"}
   206      odd = [str(r.get("id")) for r in fresh + disk if r.get("kind") != "review" and
   207             (not isinstance(r.get("id"), str) or not r["id"].strip() or
   208              r.get("severity") not in sev_ok or r.get("status") not in STATUSES)]
   209      parts.append(("every finding row has a nonempty string ID, a known severity (BLOCK, WARN, NIT) and a known status, spelled exactly", not odd, f"invalid {odd[:3]}"))
   210      s = _summary(fresh)
   211      reviews = [r for r in fresh if r.get("kind") == "review"]
   212      bad = []
   213      for r in reviews:
   214          ok, why = codegate._check_transcript(root, r, None)
   215          if not (r.get("complete") and r.get("model_ok") and r.get("read_only") and r.get("exit") == 0 and r.get("final_answer")) \
   216                  or not ok:
   217              bad.append(f"{r.get('package')}: {why}")
   218      pk = sorted(str(r.get("package")) for r in reviews)
   219      parts.append(("P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, transcript hashes as recorded, and authentication against the trusted Codex session store",
   220                    pk == [f"P{i:02d}" for i in range(1, 13)] and not bad, f"{len(reviews)} reviews ({', '.join(pk[:3])}...); incomplete {bad}"))
   221      parts.append(("no BLOCK finding is open or partial in findings.jsonl (read here)", not s["open_block"], f"open BLOCKs {s['open_block']}; fixed {s['by_severity']['BLOCK']['fixed']}, false {s['by_severity']['BLOCK']['false']}, tracked {len(s['tracked_block'])}"))
   222      rub = ctx.text("01-plan/RUBRIC.md")
   223      ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", rub, re.M))
   224      cur = findings.current(fresh)
   225      bad_t = [i for i in s["tracked_block"] if not cur[i].get("tracked_by") or not set(cur[i]["tracked_by"]) <= ids]
   226      parts.append(("every tracked BLOCK names rubric rows that exist in RUBRIC.md (it stays visible; the named row scores 0 until it is done)", not bad_t, f"tracked {s['tracked_block']}; bad {bad_t}"))
   227      # the CODE gate, re-verified here for every check file
   228      # every rubric row and every check file on disk, this one and I4 included
   229      rows = [r for r in getattr(sh, "rows", [])]
   230      on_disk = sorted(p.stem for p in (root / "08-audit" / "checks").glob("*.py") if re.fullmatch(r"[A-Z]+\d+", p.stem))
   231      want = sorted(ids | set(on_disk) | {r.id for r in rows})
   232      miss, blocked = [], []
   233      for rid in want:
   234          v = codegate.check_record(root, rid, f"08-audit/checks/{rid}.py")
   235          if not v.ok:
   236              miss.append(f"{rid}: {v.reason[:50]}")
   237              continue
   238          # a clean record whose reviewer still listed a BLOCK is not clean
   239          rec = v.record or {}
   240          if rec.get("verdict") == "clean":
   241              tp = root / str(rec.get("transcript", ""))
   242              body = findings.final_answer(tp.read_text(encoding="utf-8", errors="replace")) if tp.is_file() else ""
   243              if re.search(r"(?m)^\s*[-*]\s*\**BLOCK\b", body):
   244                  blocked.append(rid)
   245      core = codegate.check_core(root)
   246      parts.append(("every rubric row's check file (HG9 and I4 included) has a valid Sol review record (bytes, transcript, token in the model's own output), no clean record hides a BLOCK, and so has the verifier core",
   247                    len(ids) >= 40 and set(ids) <= set(on_disk) and not miss and not blocked and core.ok,
   248                    f"{len(ids)} rubric rows, {len(on_disk)} check files; without a valid record {len(miss)} {miss[:2]}; clean with a BLOCK {blocked[:3]}; core: {core.reason[:60]}"))
   249      # planted: an open BLOCK must be seen as open
   250      plant = [{"id": "X-B1", "severity": "BLOCK", "status": "open", "package": "X"}, {"id": "X-B2", "severity": "BLOCK", "status": "fixed", "package": "X"}]
   251      ps = _summary(plant)
   252      parts.append(("planted: one open and one fixed BLOCK are told apart by this check's summary", ps["open_block"] == ["X-B1"], str(ps["open_block"])))
   253      return checklib_human(ctx, parts)
   254  
   255  
   256  def checklib_human(ctx, parts):
   257      from verify import checklib
   258      result = checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")
   259      if result.get("passed"):
   260          return ctx.waiting(result["observed"], "Devin: HG9-findings-accepted", parts=result.get("parts"))
   261      return result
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
total 2840
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 19 22:53 .
drwxr-xr-x@ 11 zero-suminc.  staff    352 Nov 20 03:08 ..
-rw-r--r--@  1 zero-suminc.  staff  10035 Nov 20 01:07 A1.py
-rw-r--r--@  1 zero-suminc.  staff  17279 Nov 20 03:14 A2.py
-rw-r--r--@  1 zero-suminc.  staff  13853 Nov 20 06:56 A3.py
-rw-r--r--@  1 zero-suminc.  staff  23560 Nov 20 07:13 A4.py
-rw-r--r--@  1 zero-suminc.  staff  43590 Nov 20 06:48 B1.py
-rw-r--r--@  1 zero-suminc.  staff   7991 Nov 20 00:25 B2.py
-rw-r--r--@  1 zero-suminc.  staff  26153 Nov 20 07:09 B3.py
-rw-r--r--@  1 zero-suminc.  staff   7332 Nov 19 13:25 B4.py
-rw-r--r--@  1 zero-suminc.  staff  16399 Nov 20 03:33 B5.py
-rw-r--r--@  1 zero-suminc.  staff  37254 Nov 20 07:15 C1.py
-rw-r--r--@  1 zero-suminc.  staff  27602 Nov 20 06:59 C2.py
-rw-r--r--@  1 zero-suminc.  staff  25231 Nov 20 06:15 C3.py
-rw-r--r--@  1 zero-suminc.  staff  26870 Nov 20 05:05 C4.py
-rw-r--r--@  1 zero-suminc.  staff  14819 Nov 20 07:04 D1.py
-rw-r--r--@  1 zero-suminc.  staff  36567 Nov 20 06:41 D2.py
-rw-r--r--@  1 zero-suminc.  staff  31503 Nov 20 07:09 D3.py
-rw-r--r--@  1 zero-suminc.  staff  19080 Nov 20 06:51 D4.py
-rw-r--r--@  1 zero-suminc.  staff  13509 Nov 20 05:24 D5.py
-rw-r--r--@  1 zero-suminc.  staff  33703 Nov 20 06:30 D6.py
-rw-r--r--@  1 zero-suminc.  staff  48215 Nov 20 07:22 D7.py
-rw-r--r--@  1 zero-suminc.  staff  70215 Nov 20 05:47 D8.py
-rw-r--r--@  1 zero-suminc.  staff  42213 Nov 20 06:55 E1.py
-rw-r--r--@  1 zero-suminc.  staff  38492 Nov 20 06:11 E2.py
-rw-r--r--@  1 zero-suminc.  staff  31728 Nov 20 07:20 E3.py
-rw-r--r--@  1 zero-suminc.  staff  25341 Nov 20 07:00 E4.py
-rw-r--r--@  1 zero-suminc.  staff  36667 Nov 20 06:36 F1.py
-rw-r--r--@  1 zero-suminc.  staff  16685 Nov 20 02:17 F2.py
-rw-r--r--@  1 zero-suminc.  staff  27572 Nov 20 05:48 G1.py
-rw-r--r--@  1 zero-suminc.  staff  41147 Nov 20 06:59 G2.py
-rw-r--r--@  1 zero-suminc.  staff  24602 Nov 20 06:42 H1.py
-rw-r--r--@  1 zero-suminc.  staff  47253 Nov 20 06:12 H2.py
-rw-r--r--@  1 zero-suminc.  staff  52812 Nov 20 07:15 HG1.py
-rw-r--r--@  1 zero-suminc.  staff   5681 Nov 19 13:25 HG2.py
-rw-r--r--@  1 zero-suminc.  staff  23578 Nov 20 05:37 HG3.py
-rw-r--r--@  1 zero-suminc.  staff  58922 Nov 20 07:00 HG4.py
-rw-r--r--@  1 zero-suminc.  staff  13689 Nov 20 06:04 HG5.py
-rw-r--r--@  1 zero-suminc.  staff  47911 Nov 20 06:17 HG6.py
-rw-r--r--@  1 zero-suminc.  staff  25982 Nov 20 06:26 HG7.py
-rw-r--r--@  1 zero-suminc.  staff  33806 Nov 20 05:01 HG8.py
-rw-r--r--@  1 zero-suminc.  staff  16189 Nov 20 07:05 HG9.py
-rw-r--r--@  1 zero-suminc.  staff  42538 Nov 20 05:19 I1.py
-rw-r--r--@  1 zero-suminc.  staff  17301 Nov 20 07:12 I2.py
-rw-r--r--@  1 zero-suminc.  staff   7800 Nov 20 02:11 I3.py
-rw-r--r--@  1 zero-suminc.  staff  26755 Nov 20 02:54 I4.py
-rw-r--r--@  1 zero-suminc.  staff  36260 Nov 20 07:07 J1.py
-rw-r--r--@  1 zero-suminc.  staff  68216 Nov 20 06:16 K1.py
drwxr-xr-x@ 48 zero-suminc.  staff   1536 Nov 20 07:17 __pycache__
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 20 07:19 reviews
total 536
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 20 05:49 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   4279 Nov 20 05:50 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 22 zero-suminc.  staff    704 Nov 20 07:15 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  32705 Nov 20 05:04 astra.py
-rw-r--r--@  1 zero-suminc.  staff  10716 Nov 19 13:33 capmeasure.py
-rw-r--r--@  1 zero-suminc.  staff  25305 Nov 20 05:56 checklib.py
-rw-r--r--@  1 zero-suminc.  staff   9697 Nov 20 06:13 cli.py
-rw-r--r--@  1 zero-suminc.  staff  29888 Nov 20 06:21 codegate.py
-rw-r--r--@  1 zero-suminc.  staff  15734 Nov 20 05:03 ctx.py
-rw-r--r--@  1 zero-suminc.  staff  13099 Nov 20 04:29 daylib.py
-rw-r--r--@  1 zero-suminc.  staff  24924 Nov 20 05:35 decisions.py
-rw-r--r--@  1 zero-suminc.  staff   3591 Nov 20 05:02 disposition_migrations.py
-rw-r--r--@  1 zero-suminc.  staff  25335 Nov 20 05:55 findings.py
-rw-r--r--@  1 zero-suminc.  staff  20210 Nov 20 07:15 index.py
-rw-r--r--@  1 zero-suminc.  staff   2797 Nov 20 05:55 masked_read.py
-rw-r--r--@  1 zero-suminc.  staff  21693 Nov 20 05:03 runner.py
drwxr-xr-x@ 14 zero-suminc.  staff    448 Nov 20 07:15 tests
-rw-r--r--@  1 zero-suminc.  staff   3567 Nov 19 11:36 vrubric.py
ls: 03-pipelines/tests: No such file or directory

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG9.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 245ms:
     1  """HG9 (CMD plus HUMAN): independent review done. Recompiles 08-audit/findings.jsonl from the review files and compares it with the file on
     2  disk, checks every package's Sol review is a complete read-only gpt-6.1-sol session with the transcript bytes on record, finds no open BLOCK,
     3  checks that each tracked BLOCK names a rubric row that exists, re-verifies the CODE gate for every check file and the verifier core, and
     4  waits for Devin's record that he has read the findings. This check runs after every other check of the run."""
     5  import json
     6  import re
     7  
     8  from verify import codegate, findings
     9  
    10  CLOSED = frozenset(codegate.CLOSED) | {"closed-after-escalation"}
    11  STATUSES = CLOSED | {"tracked", "open", "partial"}
    12  
    13  
    14  def _provenance(row, ledger, title):
    15      bases = [r for r in ledger if all(r.get(k) == row[k] for k in ("id", "package", "severity"))
    16               and findings._same_finding(str(r.get("title") or ""), row["title"])]
    17      if len(bases) != 1:
    18          return {}
    19      base, out = bases[0], {}
    20      file, loc = base.get("file"), findings._LOCATION.search(title)
    21      if isinstance(file, str) and not file.startswith("/") and ".." not in file.split("/") and loc \
    22              and (file == loc.group(1) or file.endswith("/" + loc.group(1))):
    23          out["file"] = file
    24      ids = base.get("finding_ids")
    25      if isinstance(ids, list) and ids and all(isinstance(i, str) and i.strip() for i in ids) and len(set(ids)) == len(ids):
    26          out["finding_ids"] = ids
    27      if base.get("fingerprint") == findings.finding_fingerprint(row["severity"], title):
    28          out["fingerprint"] = base["fingerprint"]
    29      return out
    30  
    31  
    32  def _supplemental(ctx, p, text):
    33      try:
    34          doc = json.loads(text)
    35          body = doc.get("text", "") if isinstance(doc, dict) else ""
    36          body = body if isinstance(body, str) else ""
    37      except ValueError:
    38          doc, body = None, text
    39      native = re.fullmatch(r"audit-(carbon|grok)-[A-Za-z0-9_-]+", p.stem)
    40      if not native:
    41          return body, False
    42      if native.group(1) == "grok":
    43          usage = doc.get("modelUsage") if isinstance(doc, dict) else None
    44          if not (isinstance(doc, dict) and isinstance(doc.get("text"), str) and doc.get("stopReason") == "end_turn"
    45                  and isinstance(usage, dict) and usage and all(isinstance(k, str) and k.startswith("grok-")
    46                      and isinstance(v, dict) and type(v.get("modelCalls")) is int and v["modelCalls"] > 0
    47                      for k, v in usage.items())):
    48              return body, False
    49      elif doc is not None:
    50          return body, False
    51      # Native archives have no Codex session: bind both their bytes and successful receipt to the committed archive.
    52      for path in (p, p.with_suffix(".exit")):
    53          rel = path.relative_to(ctx.root.resolve()).as_posix()
    54          if codegate._transcript_path(ctx.root, {"transcript": rel}) != path or not path.is_file():
    55              return body, False
    56          current = ctx.text(rel)
    57          saved = ctx.sh(["git", "cat-file", "blob", f"HEAD:./{rel}"], timeout=30)
    58          if not saved.ok or saved.stdout != current or (path != p and current.strip() != "0"):
    59              return body, False
    60      return body, True
    61  
    62  
    63  def _compile(ctx):
    64      root = ctx.root.resolve()
    65      managed = set(findings.PACKAGES) | {f"{pk}R" for pk in findings.RERUNS}
    66      # The core independently compiles packages, but carries other rounds over from the ledger.
    67      rows = [r for r in findings.compile_findings(root) if r.get("package") in managed
    68              and str(r.get("id", "")).startswith(r["package"] + "-")]
    69      sources = {p: p.stem.removesuffix("-sol") for p in (root / findings.REVIEWS).glob("*-sol.md")
    70                 if p.stem.removesuffix("-sol") not in findings.PACKAGES}
    71      reruns = {root / rel for rel in findings.RERUNS.values()}
    72      archives = {p for p in (root / codegate.REVIEWS / "transcripts").glob("*.md") if p not in reruns}
    73      sources.update({p: p.stem for p in archives})
    74      ledger = findings.read(root)
    75      registered = {p for r in ledger for rel in str(r.get("source") or "").split(";")
    76                    if (p := codegate._transcript_path(root, {"transcript": rel.strip()}))}
    77      registered_rounds = {r.get("package") for r in ledger if isinstance(r.get("package"), str)}
    78      confirmations = {}
    79      for rp in (root / codegate.REVIEWS).glob("*.json"):
    80          rec = ctx.json(rp, {})
    81          if not isinstance(rec, dict):
    82              continue
    83          for field in ("transcript", "confirm_transcript"):
    84              p = codegate._transcript_path(root, rec, field)
    85              if p and p.is_file() and p not in reruns and p.stem.removesuffix("-sol") not in findings.PACKAGES:
    86                  registered.add(p)
    87                  sources.setdefault(p, p.stem.removesuffix("-sol"))
    88                  if field == "confirm_transcript" or rec.get("verdict") == "clean":
    89                      members = rec.get("files") if rp.stem == "_core" else {rec.get("path"): rec.get("sha256")}
    90                      valid = isinstance(members, dict) and all(isinstance(k, str) and isinstance(v, str)
    91                              and re.fullmatch(r"[0-9a-f]{64}", v) for k, v in members.items())
    92                      tokens = [codegate.token(k, v) for k, v in members.items()] if valid else []
    93                      confirmations.setdefault(p, []).append((rec, field, tokens))
    94      fixes = {p.stem.removesuffix("-fixes"): p for p in (root / findings.REVIEWS).glob("*-fixes.md")
    95               if p.stem.removesuffix("-fixes") not in managed}
    96      errors, seen = [], set()
    97      bound = all(r.get("source_bound") for r in rows if r.get("kind") == "review")
    98      for p, pk in sorted(sources.items()):
    99          rel = p.relative_to(root).as_posix()
   100          text = ctx.text(rel)
   101          body = findings.final_answer(text)
   102          if p in archives and p.resolve() not in registered and pk not in registered_rounds and pk not in fixes \
   103                  and ctx.text(p.with_suffix(".exit")).strip() != "0":
   104              # Only the trusted session store can establish an unfinished attempt.
   105              ok, why = codegate._authenticate_session(text, root)
   106              if not ok and why == "the stored session never completed with a final message":
   107                  continue
   108          if pk in seen:
   109              errors.append(f"duplicate review round {pk}")
   110          seen.add(pk)
   111          if p.name.endswith("-sol.md") or re.search(r"^model: gpt-6\.1-sol\s*$", text[:4000], re.M):
   112              ok, why = codegate._check_transcript(root, {"transcript": rel, "transcript_sha256": ctx.sha(rel)}, None)
   113              if not ok:
   114                  errors.append(f"{rel}: {why}")
   115          elif "\ncodex\n" in text:
   116              model = re.search(r"^model:\s*(\S+)\s*$", text[:4000], re.M)
   117              ok, why = codegate._authenticate_session(text, root, model_expected=model.group(1) if model else "")
   118              if not ok or ctx.text(p.with_suffix(".exit")).strip() != "0":
   119                  errors.append(f"{rel}: {why}; requires exit 0")
   120          else:
   121              body, ok = _supplemental(ctx, p, text)
   122              if p not in archives or not ok:
   123                  errors.append(f"{rel}: no authenticated review transcript or valid committed native archive")
   124          bullets = list(findings._BULLET.finditer(body))
   125          if not bullets and not findings._NONE.search(body):
   126              fingerprints = re.findall(r"[\w./-]+@[0-9a-f]{16}\b", body)
   127              rec = {"transcript": rel, "transcript_sha256": ctx.sha(rel)}
   128              proofs = confirmations.get(p.resolve(), [(rec, "transcript", fingerprints[:1])])
   129              if not any(tokens and all(codegate._check_transcript(root, rec, token, field)[0] for token in tokens)
   130                         for rec, field, tokens in proofs):
   131                  errors.append(f"{rel}: no review findings or authenticated clean answer")
   132          fp = fixes.get(pk)
   133          dispositions = findings.parse_fixes(ctx.text(fp), pk) if fp else []
   134          by_id, duplicates = {}, set()
   135          for r in dispositions:
   136              if r["id"] in by_id:
   137                  errors.append(f"{pk}: duplicate disposition {r['id']}")
   138                  duplicates.add(r["id"])
   139              by_id[r["id"]] = r
   140          matches = [[rid for rid, r in by_id.items() if r["severity"] == m.group(1)
   141                      and findings._disposition_matches(r, m.group(1), m.group(2))] for m in bullets]
   142          uses = {rid: sum(rid in candidates for candidates in matches) for rid in by_id}
   143          counts, used = {"BLOCK": 0, "WARN": 0, "NIT": 0}, set()
   144          for m, candidates in zip(bullets, matches):
   145              sev = m.group(1)
   146              counts[sev] += 1
   147              fix = by_id[candidates[0]] if len(candidates) == 1 and uses[candidates[0]] == 1 \
   148                  and candidates[0] not in duplicates else None
   149              if candidates and fix is None:
   150                  errors.append(f"{pk}: ambiguous disposition for {sev} finding {counts[sev]}")
   151              rid = fix["id"] if fix else f"{pk}-{sev[0]}{counts[sev]}"
   152              # Unmatched dispositions are retained below; they must not overwrite an open reviewer finding.
   153              while fix is None and rid in by_id:
   154                  rid += "-unaccounted"
   155              row = {"id": rid, "package": pk, "severity": sev, "title": m.group(2)[:240],
   156                     "status": "open", "verdict": "no disposition recorded", "fix": "", "source": rel}
   157              row.update(_provenance(row, ledger, m.group(2)))
   158              if fix:
   159                  used.add(rid)
   160                  row.update({k: fix[k] for k in ("status", "verdict", "fix")})
   161                  closure = fix["verdict"].strip().lower()
   162                  if closure in CLOSED and fix["fix"].strip():
   163                      row["status"] = closure
   164                  row["source"] = fp.relative_to(root).as_posix()
   165                  if findings.ROUND_FIXES.get(pk) == row["source"]:
   166                      row["original_status"] = "open"
   167              rows.append(row)
   168          unmatched = sorted(set(by_id) - used)
   169          if unmatched:
   170              errors.append(f"{pk}: dispositions without matching reviewer findings {unmatched[:3]}")
   171              rows.extend(dict(by_id[rid], source=fp.relative_to(root).as_posix()) for rid in unmatched)
   172      for pk in sorted(set(fixes) - seen):
   173          errors.append(f"{pk}: dispositions have no review transcript")
   174          fp = fixes[pk]
   175          rows.extend(dict(r, source=fp.relative_to(root).as_posix()) for r in findings.parse_fixes(ctx.text(fp), pk))
   176      for row in rows:
   177          if row.get("id") in findings.SOURCE_BINDING and row.get("status") in CLOSED and not bound:
   178              row["status"] = "open"
   179              row["verdict"] = "needs a valid confirmation record for every package"
   180      return rows, errors
   181  
   182  
   183  def _summary(rows):
   184      s = findings.summary(rows)
   185      s["open_block"] = [i for i, r in findings.current(rows).items() if r.get("severity") == "BLOCK"
   186                         and r.get("status") not in CLOSED | {"tracked"}]
   187      return s
   188  
   189  
   190  def run(ctx):
   191      parts = []
   192      sh = ctx.shared
   193      root = ctx.root
   194      disk = findings.read(root)
   195      # every non-empty line of the file on disk is a JSON object (a torn or malformed line fails here, it is not skipped)
   196      raw = [ln for ln in ctx.text(findings.FINDINGS).splitlines() if ln.strip()]
   197      strict = ctx.jsonl(findings.FINDINGS, strict=False)
   198      fresh, round_errors = _compile(ctx)
   199      key = lambda rows: sorted(json.dumps({k: v for k, v in r.items()}, sort_keys=True) for r in rows)
   200      parts.append(("08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses",
   201                    bool(disk) and len(raw) == len(strict) == len(disk) and key(disk) == key(fresh),
   202                    f"{len(raw)} lines, {len(strict)} parse, {len(disk)} rows read, {len(fresh)} compiled"))
   203      parts.append(("every review round is reconstructed from its transcript and dispositions independently of findings.jsonl",
   204                    not round_errors, f"source errors {round_errors[:3]}"))
   205      sev_ok = {"BLOCK", "WARN", "NIT"}
   206      odd = [str(r.get("id")) for r in fresh + disk if r.get("kind") != "review" and
   207             (not isinstance(r.get("id"), str) or not r["id"].strip() or
   208              r.get("severity") not in sev_ok or r.get("status") not in STATUSES)]
   209      parts.append(("every finding row has a nonempty string ID, a known severity (BLOCK, WARN, NIT) and a known status, spelled exactly", not odd, f"invalid {odd[:3]}"))
   210      s = _summary(fresh)
   211      reviews = [r for r in fresh if r.get("kind") == "review"]
   212      bad = []
   213      for r in reviews:
   214          ok, why = codegate._check_transcript(root, r, None)
   215          if not (r.get("complete") and r.get("model_ok") and r.get("read_only") and r.get("exit") == 0 and r.get("final_answer")) \
   216                  or not ok:
   217              bad.append(f"{r.get('package')}: {why}")
   218      pk = sorted(str(r.get("package")) for r in reviews)
   219      parts.append(("P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, transcript hashes as recorded, and authentication against the trusted Codex session store",
   220                    pk == [f"P{i:02d}" for i in range(1, 13)] and not bad, f"{len(reviews)} reviews ({', '.join(pk[:3])}...); incomplete {bad}"))
   221      parts.append(("no BLOCK finding is open or partial in findings.jsonl (read here)", not s["open_block"], f"open BLOCKs {s['open_block']}; fixed {s['by_severity']['BLOCK']['fixed']}, false {s['by_severity']['BLOCK']['false']}, tracked {len(s['tracked_block'])}"))
   222      rub = ctx.text("01-plan/RUBRIC.md")
   223      ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", rub, re.M))
   224      cur = findings.current(fresh)
   225      bad_t = [i for i in s["tracked_block"] if not cur[i].get("tracked_by") or not set(cur[i]["tracked_by"]) <= ids]
   226      parts.append(("every tracked BLOCK names rubric rows that exist in RUBRIC.md (it stays visible; the named row scores 0 until it is done)", not bad_t, f"tracked {s['tracked_block']}; bad {bad_t}"))
   227      # the CODE gate, re-verified here for every check file
   228      # every rubric row and every check file on disk, this one and I4 included
   229      rows = [r for r in getattr(sh, "rows", [])]
   230      on_disk = sorted(p.stem for p in (root / "08-audit" / "checks").glob("*.py") if re.fullmatch(r"[A-Z]+\d+", p.stem))
   231      want = sorted(ids | set(on_disk) | {r.id for r in rows})
   232      miss, blocked = [], []
   233      for rid in want:
   234          v = codegate.check_record(root, rid, f"08-audit/checks/{rid}.py")
   235          if not v.ok:
   236              miss.append(f"{rid}: {v.reason[:50]}")
   237              continue
   238          # a clean record whose reviewer still listed a BLOCK is not clean
   239          rec = v.record or {}
   240          if rec.get("verdict") == "clean":
   241              tp = root / str(rec.get("transcript", ""))
   242              body = findings.final_answer(tp.read_text(encoding="utf-8", errors="replace")) if tp.is_file() else ""
   243              if re.search(r"(?m)^\s*[-*]\s*\**BLOCK\b", body):
   244                  blocked.append(rid)
   245      core = codegate.check_core(root)
   246      parts.append(("every rubric row's check file (HG9 and I4 included) has a valid Sol review record (bytes, transcript, token in the model's own output), no clean record hides a BLOCK, and so has the verifier core",
   247                    len(ids) >= 40 and set(ids) <= set(on_disk) and not miss and not blocked and core.ok,
   248                    f"{len(ids)} rubric rows, {len(on_disk)} check files; without a valid record {len(miss)} {miss[:2]}; clean with a BLOCK {blocked[:3]}; core: {core.reason[:60]}"))
   249      # planted: an open BLOCK must be seen as open
   250      plant = [{"id": "X-B1", "severity": "BLOCK", "status": "open", "package": "X"}, {"id": "X-B2", "severity": "BLOCK", "status": "fixed", "package": "X"}]
   251      ps = _summary(plant)
   252      parts.append(("planted: one open and one fixed BLOCK are told apart by this check's summary", ps["open_block"] == ["X-B1"], str(ps["open_block"])))
   253      return checklib_human(ctx, parts)
   254  
   255  
   256  def checklib_human(ctx, parts):
   257      from verify import checklib
   258      result = checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")
   259      if result.get("passed"):
   260          return ctx.waiting(result["observed"], "Devin: HG9-findings-accepted", parts=result.get("parts"))
   261      return result

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/findings.py 1 250' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG9' 01-plan/RUBRIC.md 08-audit/findings.jsonl; ls 03-pipelines/verify; ls 03-pipelines; ls 08-audit; ls 08-audit/reviews" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 242ms:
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
    17  replaces the status, verdict and fix only for the same id, severity and cause (or fingerprint). Duplicate dispositions are refused.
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
    34  from .disposition_migrations import MIGRATED_DISPOSITIONS
    35  
    36  REVIEWS = "08-audit/reviews"
    37  CONFIRM = "08-audit/reviews/confirm"
    38  # review rounds outside P01..P12 whose rows live in the ledger; `<round>-fixes.md` updates them by id
    39  ROUND_FIXES = {"P13": "08-audit/reviews/P13-fixes.md"}
    40  # findings that say "the reviews are not bound to the reviewed bytes"; they close only when every package has a valid confirmation
    41  SOURCE_BINDING = ("P13-HGb-9.3", "P13-find-source-binding", "P13S-B5")
    42  FINDINGS = "08-audit/findings.jsonl"
    43  PACKAGES = [f"P{n:02d}" for n in range(1, 13)]
    44  
    45  # A BLOCK that is fixed as far as the code can go and whose rest is a scored rubric row. Source: the Pnn-fixes.md verdict
    46  # PARTIAL, which names the row. Each entry is checked against the file text by `compile_findings` (the id must exist).
    47  TRACKED: dict[str, list[str]] = {
    48      "P03-B5": ["C1"],      # watchlist approval is a person's reply; hooks need spoken openers
    49      "P03-B6": ["C4"],      # the digest panel is scored by C4 and I2
    50      "P04-B3": ["C2"],      # DeepSeek spend approval: without one the pipeline uses Sonnet
    51      "P04-B7": ["C2", "I2"],  # the script panel is P10's, scored by C2 and I2
    52  }
    53  
    54  _SEV = {"B": "BLOCK", "W": "WARN", "N": "NIT"}
    55  
    56  # P11's first Sol run (08-audit/reviews/P11-sol.md) ended with a transcript only: no findings, no exit file. This package ran
    57  # the same review again; the rerun is the P11 review record and its bullets are findings that stay open until a fix is recorded.
    58  RERUNS = {"P11": "08-audit/checks/reviews/transcripts/P11-sol.md"}
    59  
    60  
    61  def _sev_from(text: str) -> str | None:
    62      m = re.search(r"\b(BLOCK|WARN|NIT)\b", text)
    63      return m.group(1) if m else None
    64  
    65  
    66  _UNRESOLVED = re.compile(r"\b(not|un)\s*-?(fixed|resolved|closed|mine)\b|\bunresolved\b|\bopen\b|\bpending\b|\bdeferred\b|\btodo\b"
    67                           r"|\bwon'?t fix\b|\bperson\b|\bnot (yet )?done\b")
    68  
    69  
    70  def _status(verdict: str) -> str:
    71      """Map a builder's verdict to a state. Only the leading verdict word decides false/real; a qualifier that says the
    72      fix is partial or not done (\"REAL (partly)\", \"CONFIRMED, not fixed\", \"REAL, PERSON\") never reads as fixed."""
    73      v = re.sub(r"\s+", " ", verdict.lower()).strip(" .*_")
    74      head = re.match(r"(false|partial|partly|real|confirmed|fixed)\b", v)
    75      if not head:
    76          return "open"
    77      word = head.group(1)
    78      if word == "false":
    79          return "false"
    80      if word in ("partial", "partly") or re.search(r"\bpart(ial|ly)\b", v):
    81          return "partial"
    82      if _UNRESOLVED.search(v):
    83          return "open"
    84      return "fixed"
    85  
    86  
    87  def _cells(line: str) -> list[str]:
    88      safe = line.strip().replace("\\|", "\x00")      # an escaped pipe (`\|`) is text, not a column break
    89      return [c.replace("\x00", "|").strip() for c in safe.strip("|").split("|")]
    90  
    91  
    92  def parse_fixes(text: str, package: str) -> list[dict]:
    93      """Rows of one Pnn-fixes.md. Handles the three layouts the builders used: a table with a header, a table whose
    94      header is `Finding | Verdict | ...`, and `B1 file:line text. VERDICT.` paragraphs."""
    95      rows: list[dict] = []
    96      lines = text.splitlines()
    97      heading_sev: str | None = None
    98      cols: list[str] | None = None
    99      seq = 0
   100      last_para: dict | None = None
   101      for ln in lines:
   102          if last_para is not None and ln.startswith("Fix:"):
   103              last_para["fix"] = ln[4:].strip()[:300]
   104              last_para = None
   105              continue
   106          h = re.match(r"^#{1,4}\s*(.*)$", ln)
   107          if h:
   108              heading_sev = _sev_from(h.group(1).upper()) or heading_sev
   109              cols = None
   110              continue
   111          if ln.startswith("|"):
   112              cs = _cells(ln)
   113              if all(re.fullmatch(r":?-{2,}:?", c) for c in cs):
   114                  continue
   115              low = [c.lower() for c in cs]
   116              if any(c in ("finding", "#") for c in low[:2]) and "verdict" in low:
   117                  cols = low
   118                  continue
   119              if cols is None and not re.match(r"^[BWN]-?\d+$", cs[0]):
   120                  continue
   121              row = dict(zip(cols or ["#", "finding", "verdict", "fix"], cs))   # headerless: id | finding | verdict | fix
   122              raw_id = cs[0]
   123              title = row.get("finding") or (cs[1] if len(cs) > 1 else "")
   124              if not title and "#" in row:
   125                  title = cs[1]
   126              verdict = row.get("verdict", "")
   127              sev = _sev_from((row.get("sev", "") or "").upper()) or _sev_from(verdict.upper()) or heading_sev
   128              m = re.match(r"^([BWN])-?(\d+)\b", raw_id)
   129              if m:
   130                  sev = _SEV[m.group(1)]
   131                  rid = f"{package}-{m.group(1)}{int(m.group(2))}"
   132              else:
   133                  seq += 1
   134                  rid = f"{package}-{(sev or 'X')[0]}{raw_id}" if raw_id.isdigit() else f"{package}-{raw_id}"
   135              rows.append({"id": rid, "package": package, "severity": sev or "WARN", "title": title,
   136                           "status": _status(verdict), "verdict": verdict[:60], "fix": (row.get("fix") or "")[:300],
   137                           "disposition_sha256": sha256_json(row),
   138                           **({"fingerprint": row["fingerprint"]} if "fingerprint" in row else {})})
   139              continue
   140          m = re.match(r"^([BWN])(\d+)\s+(.+?)\s+((?:CONFIRMED|PARTLY|PARTIAL|FALSE|REAL|FIXED)\b.*?)\.?\s*$", ln)
   141          if m:
   142              last_para = {"id": f"{package}-{m.group(1)}{int(m.group(2))}", "package": package, "severity": _SEV[m.group(1)],
   143                           "title": m.group(3), "status": _status(m.group(4)), "verdict": m.group(4)[:60], "fix": ""}
   144              rows.append(last_para)
   145      # A table with no header row whose rows start with a finding id (`| B1 | text | VERDICT |`) is read as
   146      # id | finding | verdict | fix. A verdict that reads as fixed but records no fix stays open: the fix is the proof.
   147      for r in rows:
   148          if r["status"] == "fixed" and not str(r.get("fix") or "").strip():
   149              r["status"] = "open"
   150      return rows
   151  
   152  
   153  def final_answer(text: str) -> str:
   154      """The model's last answer in a codex transcript: the text after the last `codex` line up to `tokens used`, or, when
   155      that is empty, the text codex prints after the `tokens used` count. Prompt text and tool output are never in it."""
   156      i = text.rfind("\ncodex\n")
   157      if i < 0:
   158          return ""
   159      body = text[i + len("\ncodex\n"):]
   160      j = body.find("\ntokens used")
   161      if j < 0:
   162          return body if not body.startswith("tokens used") else re.sub(r"^tokens used\n[\d,]*\n?", "", body)
   163      before = body[:j] if not body.startswith("tokens used") else ""
   164      if before.strip():
   165          return before
   166      after = body[j + 1:] if not body.startswith("tokens used") else body
   167      return re.sub(r"^tokens used\n[\d,]*\n?", "", after)
   168  
   169  
   170  _NONE = re.compile(r"(?im)^\W*no (blocking )?(findings|issues|problems)( found)?\b")
   171  _BULLET = re.compile(r"(?m)^\s*[-*]\s*\**(BLOCK|WARN|NIT)\b\**\s*(.+)$")
   172  
   173  
   174  def sol_counts(root: Path, package: str) -> dict[str, int]:
   175      """How many BLOCK, WARN and NIT bullets the package's Sol final answer holds (the reviewer's own list)."""
   176      p = Path(root) / REVIEWS / f"{package}-sol.md"
   177      n = {"BLOCK": 0, "WARN": 0, "NIT": 0}
   178      if p.is_file():
   179          for m in _BULLET.finditer(final_answer(p.read_text(encoding="utf-8", errors="replace"))):
   180              n[m.group(1)] += 1
   181      return n
   182  
   183  
   184  _LOCATION = re.compile(r"([\w./-]+\.[\w-]+):(\d+)")
   185  
   186  
   187  def finding_fingerprint(severity: str, title: str) -> str:
   188      """Stable identity from the reviewer's full finding, including locations and cause, without Markdown links."""
   189      plain = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", title)
   190      return sha256_json({"severity": severity, "finding": re.sub(r"\s+", " ", plain).strip()})
   191  
   192  
   193  def _disposition_matches(row: dict, severity: str, title: str) -> bool:
   194      fingerprint = finding_fingerprint(severity, title)
   195      if "fingerprint" in row:
   196          return row["fingerprint"] == fingerprint
   197      migrated = MIGRATED_DISPOSITIONS.get(row["id"])
   198      if migrated is not None:
   199          return migrated == (fingerprint, row.get("disposition_sha256"))
   200      return _same_finding(row["title"], title)
   201  
   202  
   203  def _same_finding(disposition: str, finding: str) -> bool:
   204      """Require the same cause as well as matching primary locations when both are supplied.
   205      Numbering and a shared file:line alone are not finding identity."""
   206      a, b = _LOCATION.search(disposition), _LOCATION.search(finding)
   207      if a and b:
   208          ap, bp = a.group(1), b.group(1)
   209          if a.group(2) != b.group(2) or not (ap == bp or ap.endswith("/" + bp) or bp.endswith("/" + ap)):
   210              return False
   211  
   212      def title(text):
   213          text = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", text)
   214          text = _LOCATION.sub("", text, count=1)
   215          text = re.sub(r"^[BWN]-?\d+\s+", "", text)
   216          return re.sub(r"\s+", " ", text).strip(" .:*`[]").casefold()
   217  
   218      return bool(title(disposition)) and title(disposition) == title(finding)
   219  
   220  
   221  def manifest_for(root: Path, rels: list[str]) -> tuple[dict[str, str], str]:
   222      """The file-hash manifest of `rels` now and its token. The token goes into the reviewer's prompt before the review;
   223      a record is valid only when the reviewer's own answer prints it."""
   224      files = {rel: sha256_file(Path(root) / rel) for rel in sorted(set(rels))}
   225      return files, "manifest@" + sha256_json(files)[:16]
   226  
   227  
   228  def confirmation(root: Path, package: str) -> dict:
   229      """State of the review-confirm record of one package: {present, ok, reason, files}. A missing record is not ok and is
   230      not an error (nothing is bound yet); a present record that fails any test is an error the compile turns into an open BLOCK."""
   231      from . import codegate
   232      root = Path(root)
   233      p = root / CONFIRM / f"{package}-confirm.json"
   234      out = {"present": p.is_file(), "ok": False, "reason": "no confirmation record", "files": 0}
   235      if not p.is_file():
   236          return out
   237      try:
   238          rec = json.loads(p.read_text(encoding="utf-8"))
   239      except (OSError, ValueError):
   240          out["reason"] = "the confirmation record is not valid JSON"
   241          return out
   242      files = rec.get("files") if isinstance(rec, dict) else None
   243      if not isinstance(rec, dict) or rec.get("schema") != "review-confirm-v1" or rec.get("package") != package \
   244              or rec.get("verdict") != "clean" or not isinstance(files, dict) or not files:
   245          out["reason"] = "the record is not a review-confirm-v1 record for this package with a clean verdict and a file manifest"
   246          return out
   247      out["files"] = len(files)
   248      base = root.resolve()
   249      for rel, want in sorted(files.items()):
   250          if not isinstance(rel, str) or not isinstance(want, str) or Path(rel).is_absolute() or ".." in Path(rel).parts:

 succeeded in 317ms:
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
disposition_migrations.py
findings.py
index.py
masked_read.py
runner.py
tests
vrubric.py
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
acceptance-01
acceptance-02
checks
findings.jsonl
gate-tests
judge-runs
reviews
status_page.py
verify
FIXLOOP.md
P01-brief.md
P01-fixes.md
P01-sol.exit
P01-sol.md
P02-brief.md
P02-fixes.md
P02-sol.exit
P02-sol.md
P03-brief.md
P03-fixes.md
P03-sol.exit
P03-sol.md
P04-brief.md
P04-fixes.md
P04-sol.exit
P04-sol.md
P05-brief.md
P05-fixes.md
P05-sol.exit
P05-sol.md
P06-brief.md
P06-fixes.md
P06-sol.exit
P06-sol.md
P07-brief.md
P07-fixes.md
P07-sol.exit
P07-sol.md
P08-brief.md
P08-fixes.md
P08-sol.exit
P08-sol.md
P09-brief.md
P09-fixes.md
P09-sol.exit
P09-sol.md
P10-brief.md
P10-fixes.md
P10-sol.exit
P10-sol.md
P11-brief.md
P11-fixes.md
P11-sol.md
P11R-fixes.md
P12-brief.md
P12-fixes.md
P12-sol.exit
P12-sol.md
P13-brief.md
P13-fixes.md
P13-sol.exit
P13-sol.md

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/findings.py 250 460' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2ms:
   250          if not isinstance(rel, str) or not isinstance(want, str) or Path(rel).is_absolute() or ".." in Path(rel).parts:
   251              out["reason"] = f"unsafe path or hash in the manifest: {str(rel)[:60]}"
   252              return out
   253          f = root / rel
   254          try:
   255              f.resolve().relative_to(base)
   256          except ValueError:
   257              out["reason"] = f"{rel} resolves outside the repo"
   258              return out
   259          if not f.is_file():
   260              out["reason"] = f"{rel} no longer exists"
   261              return out
   262          if sha256_file(f) != want:
   263              out["reason"] = f"{rel} changed after the reviewed bytes were recorded"
   264              return out
   265      if rec.get("manifest_sha256") != sha256_json(files):
   266          out["reason"] = "manifest_sha256 does not match the file list"
   267          return out
   268      ok, why = codegate._check_transcript(root, rec, "manifest@" + sha256_json(files)[:16])
   269      out["ok"], out["reason"] = ok, why
   270      return out
   271  
   272  
   273  def review_row(root: Path, package: str) -> dict:
   274      d = Path(root) / REVIEWS
   275      sol = d / f"{package}-sol.md"
   276      exitf = d / f"{package}-sol.exit"
   277      rel = f"{REVIEWS}/{package}-sol.md"
   278      if package in RERUNS and (Path(root) / RERUNS[package]).is_file():
   279          sol = Path(root) / RERUNS[package]
   280          exitf = sol.with_suffix(".exit")
   281          rel = RERUNS[package]
   282      row = {"kind": "review", "id": f"{package}-sol", "package": package, "transcript": rel,
   283             "transcript_sha256": sha256_file(sol) if sol.is_file() else None, "exit": None, "complete": False}
   284      if exitf.is_file():
   285          txt = exitf.read_text(encoding="utf-8").strip()
   286          m = re.search(r"-?\d+", txt)
   287          row["exit"] = int(m.group()) if m else None
   288      if sol.is_file():
   289          full = sol.read_text(encoding="utf-8", errors="replace")
   290          head = full[:4000]
   291          row["model_ok"] = "model: gpt-6.1-sol" in head
   292          row["read_only"] = "sandbox: read-only" in head
   293          fa = final_answer(full)
   294          # an answer is a BLOCK/WARN/NIT bullet list or an explicit "no findings" line, not just text after the usage footer
   295          row["final_answer"] = bool(_BULLET.search(fa) or _NONE.search(fa))
   296          row["complete"] = bool(row["model_ok"] and row["read_only"] and row["exit"] == 0 and row["final_answer"])
   297      if package in PACKAGES:
   298          c = confirmation(root, package)
   299          row["source_bound"], row["source_reason"] = c["ok"], c["reason"]
   300      return row
   301  
   302  
   303  def parse_rerun(root: Path, package: str) -> list[dict]:
   304      """The bullets of the final answer of a rerun transcript: `- BLOCK [file:line](link): text`. All start open."""
   305      p = Path(root) / RERUNS[package]
   306      if not p.is_file():
   307          return []
   308      body = final_answer(p.read_text(encoding="utf-8", errors="replace"))
   309      rows, n = [], {"BLOCK": 0, "WARN": 0, "NIT": 0}
   310      for m in _BULLET.finditer(body):
   311          sev = m.group(1)
   312          n[sev] += 1
   313          txt = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", m.group(2))
   314          rows.append({"id": f"{package}R-{sev[0]}{n[sev]}", "package": package, "severity": sev, "title": txt,
   315                       "fingerprint": finding_fingerprint(sev, txt),
   316                       "status": "open", "verdict": "rerun finding, no fix recorded", "fix": "", "source": RERUNS[package]})
   317      return rows
   318  
   319  
   320  def _unaccounted(pk: str, sev: str, k: int, why: str) -> dict:
   321      return {"id": f"{pk}-{sev[0]}-unaccounted-{k}", "package": pk, "severity": sev, "title": why, "status": "open",
   322              "verdict": "no disposition recorded", "fix": "", "source": f"{REVIEWS}/{pk}-sol.md"}
   323  
   324  
   325  def compile_findings(root: Path) -> list[dict]:
   326      """Reviewer findings first: every BLOCK, WARN and NIT bullet in a package's Sol final answer must have a row in
   327      Pnn-fixes.md (B1..Bn, W1..Wn in Sol's order); one with no row is an open finding. A rerun's bullets start open and
   328      close only through a `PnnR-fixes.md` written the same way."""
   329      root = Path(root)
   330      out: list[dict] = []
   331      for pk in PACKAGES:
   332          out.append(review_row(root, pk))
   333          if pk in RERUNS:
   334              rr = parse_rerun(root, pk)
   335              out.extend(rr)
   336              rfx = root / REVIEWS / f"{pk}R-fixes.md"
   337              if rfx.is_file():
   338                  fixes = parse_fixes(rfx.read_text(encoding="utf-8"), f"{pk}R")
   339                  for r in fixes:
   340                      candidates = [f for f in rr if f["severity"] == r["severity"] and _disposition_matches(r, f["severity"], f["title"])]
   341                      if len(candidates) == 1 and candidates[0]["id"] == r["id"] and sum(f["id"] == r["id"] for f in fixes) == 1:
   342                          r["fingerprint"] = candidates[0]["fingerprint"]
   343                          r["source"] = f"{REVIEWS}/{pk}R-fixes.md"
   344                          out.append(r)
   345          fx = root / REVIEWS / f"{pk}-fixes.md"
   346          got: list[dict] = []
   347          if fx.is_file():
   348              got = parse_fixes(fx.read_text(encoding="utf-8"), pk)
   349          ids = [r["id"] for r in got]
   350          dup = sorted({i for i in ids if ids.count(i) > 1})
   351          for i in dup:                                # two rows with one id collapse to one in `current()`: reject them
   352              out.append({"id": f"{pk}-duplicate-{i.split('-', 1)[-1]}", "package": pk, "severity": "BLOCK", "status": "open",
   353                          "title": f"{pk}-fixes.md has {ids.count(i)} rows with the id {i}", "verdict": "duplicate disposition id",
   354                          "fix": "", "source": f"{REVIEWS}/{pk}-fixes.md"})
   355          unaccounted = []
   356          if pk not in RERUNS:
   357              sol = root / REVIEWS / f"{pk}-sol.md"
   358              bullets = list(_BULLET.finditer(final_answer(sol.read_text(encoding="utf-8", errors="replace")))) if sol.is_file() else []
   359              matches: dict[int, list[str]] = {}
   360              for r in got:
   361                  if r["id"] in dup:
   362                      continue
   363                  candidates = [i for i, b in enumerate(bullets)
   364                                if b.group(1) == r["severity"] and _disposition_matches(r, b.group(1), b.group(2))]
   365                  if len(candidates) == 1:
   366                      matches.setdefault(candidates[0], []).append(r["id"])
   367                      b = bullets[candidates[0]]
   368                      r["fingerprint"] = finding_fingerprint(b.group(1), b.group(2))
   369              matched = {i for i, ids in matches.items() if len(ids) == 1}
   370              counts = {"BLOCK": 0, "WARN": 0, "NIT": 0}
   371              for i, b in enumerate(bullets):
   372                  sev = b.group(1)
   373                  counts[sev] += 1
   374                  if i not in matched:
   375                      unaccounted.append(_unaccounted(pk, sev, counts[sev], f"No disposition matches Sol's {sev} finding: {b.group(2)[:200]}"))
   376          for r in got:
   377              r["source"] = f"{REVIEWS}/{pk}-fixes.md"
   378              if r["id"] in TRACKED and r["severity"] == "BLOCK" and r["status"] in ("partial", "open"):
   379                  r["status"] = "tracked"
   380                  r["tracked_by"] = TRACKED[r["id"]]
   381              out.append(r)
   382          out.extend(unaccounted)                      # a disposition cannot overwrite a synthetic open finding by reusing its id
   383      old = read(root)
   384      # a bad confirmation record is an open BLOCK; a missing one binds nothing and adds no row (the SOURCE_BINDING findings stay open)
   385      reviews = {r["package"]: r for r in out if r.get("kind") == "review"}
   386      for pk in PACKAGES:
   387          c = confirmation(root, pk)
   388          if c["present"] and not c["ok"]:
   389              out.append({"id": f"{pk}-confirm-invalid", "package": pk, "severity": "BLOCK", "status": "open", "fix": "",
   390                          "title": f"the review confirmation record of {pk} fails: {c['reason']}", "verdict": "invalid confirmation",
   391                          "source": f"{CONFIRM}/{pk}-confirm.json"})
   392      bound_all = all(reviews[pk].get("source_bound") for pk in PACKAGES if pk in reviews) and len(reviews) == len(PACKAGES)
   393      by_old = {}
   394      for r in old:
   395          by_old[r.get("id")] = r                       # the latest ledger row of an id is its base
   396      for pk, rel in ROUND_FIXES.items():
   397          fx = root / rel
   398          fixes = parse_fixes(fx.read_text(encoding="utf-8"), pk) if fx.is_file() else []
   399          by_id: dict[str, list[dict]] = {}
   400          for r in fixes:
   401              by_id.setdefault(r["id"], []).append(r)
   402          managed = set(by_id) | {rid for rid, base in by_old.items() if base.get("source") == rel}
   403          for rid in sorted(managed):
   404              base = by_old.get(rid)
   405              if base is None:
   406                  continue                              # a round-fix row only updates a finding the ledger already holds
   407              row = dict(base)
   408              # Retain the pre-disposition state across compiles. Old compiled rows without this
   409              # field cannot authenticate a previous close after its disposition is removed.
   410              original = base.get("original_status", "open" if base.get("source") == rel else base.get("status", "open"))
   411              row.update({"original_status": original, "source": rel, "status": original,
   412                          "verdict": "no current round disposition", "fix": ""})
   413              candidates = by_id.get(rid, [])
   414              if candidates:
   415                  r = candidates[0]
   416                  if (len(candidates) == 1 and r["severity"] == base.get("severity")
   417                          and _disposition_matches(r, base["severity"], base.get("title", ""))):
   418                      row.update({"status": r["status"], "verdict": r["verdict"], "fix": r["fix"]})
   419                  else:
   420                      row.update({"status": "open", "verdict": "round disposition rejected: duplicate id or different finding"})
   421              if row["id"] in SOURCE_BINDING and row["status"] in ("fixed", "false", "no_change_needed") and not bound_all:
   422                  row["status"] = "open"
   423                  row["verdict"] = "needs a valid confirmation record for every package"
   424              out.append(row)
   425      seen = {r["id"] for r in out if r.get("kind") != "review"}
   426      for tid in sorted(TRACKED):
   427          if tid not in seen:
   428              out.append({"id": tid, "package": tid.split("-")[0], "severity": "BLOCK", "status": "open", "fix": "",
   429                          "title": "TRACKED names a finding that is not in the fixes file", "verdict": "stale TRACKED entry",
   430                          "source": "03-pipelines/verify/findings.py"})
   431      prefixes = tuple(f"{pk}-" for pk in PACKAGES) + tuple(f"{pk}R-" for pk in RERUNS)
   432      keep = [r for r in old if r.get("package") not in PACKAGES and r.get("kind") != "review"
   433              and not str(r.get("id", "")).startswith(prefixes) and r.get("id") not in seen]
   434      return out + keep
   435  
   436  
   437  def read(root: Path) -> list[dict]:
   438      p = Path(root) / FINDINGS
   439      rows = []
   440      try:
   441          text = p.read_text(encoding="utf-8")
   442      except OSError:
   443          return rows
   444      for n, ln in enumerate(text.splitlines(), 1):
   445          if not ln.strip():
   446              continue
   447          try:
   448              r = json.loads(ln)
   449          except ValueError:
   450              r = None
   451          if not isinstance(r, dict):                   # a damaged line fails closed: it reads as an open BLOCK
   452              r = {"id": f"{FINDINGS}:{n}", "severity": "BLOCK", "status": "open", "title": "line is not a JSON object"}
   453          rows.append(r)
   454      return rows
   455  
   456  
   457  def write(root: Path, rows: list[dict]) -> Path:
   458      p = Path(root) / FINDINGS
   459      atomic_write_bytes(p, b"".join(canonical_json(r) + b"\n" for r in rows))
   460      return p

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 248 254; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 488 495; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 622 622; ls 03-pipelines/verify/tests; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG9|_supplemental|_compile|native.archive|round_errors|closed-after' 03-pipelines/verify/tests/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 327ms:
   248  {"file":"08-audit/checks/HG8.py","finding_ids":["R147","R508"],"fix":"`08-audit/checks/HG8.py` `empty_o_rebuild` runs two isolated copies of the engine tree in a temp folder (the real outputs are never touched). Copy A has no calendar, calendar page, manifest or review page and no audit folder: `plan build --no-themes` must exit 0 and rebuild a calendar equal to the r","id":"P13-HGb-8.1","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"No rebuild from an empty O/","verdict":"REAL"}
   249  {"file":"08-audit/checks/K1.py","finding_ids":["R364"],"fix":"`03-pipelines/verify/ctx.py`: `Shared(root, run_id, acceptance)` takes the run name and `ctx.A` and `ctx.O` are `08-audit/<name>` and `07-outputs/<name>` (the name is a lower-case slug, anything else raises). `runner.paths`, `runner.clear_outputs` and `runner.run_all(name=)` use it, and `engine veri","id":"P13-K1-1","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"receipt path hardcoded to acceptance-01 and lives inside ephemeral A/","verdict":"REAL"}
   250  {"file":"08-audit/checks/J1.py","finding_ids":["R179"],"fix":"`03-pipelines/ops/slack_read.py` and `bin/engine ops readback`: reads #agent-alerts with `conversations.history` (GET, read only, bot token from ZS Vault in a subprocess, never printed) and compares each sent receipt's ts and line with Slack's text. `J1.py` runs it as a part. Tests: `TestSlackReadba","id":"P13-J1-7","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"a fabricated sent=true receipt is not read back from Slack","verdict":"REAL"}
   251  {"file":"08-audit/checks/K1.py","finding_ids":["R731","R362"],"fix":"'Ask every time' is read from bots.json and the serve regex rejects only enabling flags (earlier round). Analytics off has no server-side byte at this pin: searched, and `server/`, `shared/` and `electron/` hold no PostHog host or key, so the pilot server cannot send an event; the host, the token an","id":"P13-K1-13","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"analytics off and 'Ask every time' never read from the pilot's settings; serve flag regex false-fails --no-tunnel","verdict":"REAL, named gap accepted"}
   252  {"file":"08-audit/checks/HG9.py","finding_ids":["R150","R509"],"fix":"Support is built, the records are not: `findings.confirmation()` reads `08-audit/reviews/confirm/Pnn-confirm.json` (a file-hash manifest plus a read-only gpt-6.1-sol transcript that prints `manifest@<16 hex>` and ends VERDICT: CLEAN), enforces that every listed file still hashes as recorded, and `co","id":"P13-HGb-9.3","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"open","title":"Package reviews are not bound to the current engine and gate file bytes","verdict":"REAL, open"}
   253  {"file":"03-pipelines/verify/findings.py","finding_ids":["R573"],"fix":"Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's.","id":"P13-find-source-binding","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"open","title":"Review records are not bound to the reviewed file hashes or commit","verdict":"REAL, open"}
   254  {"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record).","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 does not rebuild the outputs from empty","verdict":"REAL"}
   488  {"file":"08-audit/checks/HG9.py","finding_ids":["R148"],"fix":"compile_findings counts every BLOCK/WARN/NIT bullet in the Sol final answer and adds an open '-unaccounted-' row for each one that has no fixes row (findings.py compile_findings, the _unaccounted calls). A missing fixes file therefore yields open BLOCKs.","id":"P13-HGb-9.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"Transcript BLOCKs vanish when the fixes file is missing","verdict":"False positive"}
   489  {"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed findings.jsonl lines are silently dropped","verdict":"Real"}
   490  {"file":"08-audit/checks/HG9.py","finding_ids":["R334","R698"],"fix":"The review package set must now equal P01..P12 exactly. Each row must carry model_ok, read_only, exit 0 and final_answer (which compile_findings re-derives from the transcript) as well as complete and a matching transcript hash. R334's source-digest half is open in 9.3.","id":"P13-HGb-9.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Review count is not tied to distinct packages P01-P12 or to the transcript facts","verdict":"Real"}
   491  {"file":"08-audit/checks/HG9.py","finding_ids":["R333"],"fix":"runner.held_tracked (runner.py:131) counts a tracked BLOCK as open unless every row it names passed in this run, and score() fails the run on open BLOCKs. This is the documented tracked state in findings.py; HG9 also checks the named rows exist.","id":"P13-HGb-9.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"false","title":"Tracked BLOCK findings bypass the open-BLOCK test","verdict":"No change needed"}
   492  {"file":"08-audit/checks/HG9.py","finding_ids":["R519"],"fix":"A new part fails any finding row, compiled or on disk, whose severity is not exactly BLOCK/WARN/NIT or whose status is not one of fixed/false/tracked/open/partial/no_change_needed.","id":"P13-HGb-9.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Unknown severity or status spellings drop out of the summary","verdict":"Real"}
   493  {"file":"08-audit/checks/HG9.py","finding_ids":["R151","R335","R520","R699"],"fix":"codegate.check_record now runs on the union of the RUBRIC.md IDs, every <ID>.py in 08-audit/checks and the loaded rows, I4 and HG9 included. Every rubric ID must also have a check file on disk.","id":"P13-HGb-9.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"CODE-gate re-check skips I4 and HG9 and trusts len(rows) >= 40","verdict":"Real"}
   494  {"file":"08-audit/checks/HG9.py","finding_ids":["R514"],"fix":"For each record with verdict clean, the Sol final answer (findings.final_answer) is parsed. A '- BLOCK' bullet there fails the part. No current record trips it.","id":"P13-HGb-9.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"A clean per-check record whose transcript lists a BLOCK passes","verdict":"Real"}
   495  {"file":"08-audit/checks/HG9.py","finding_ids":["R152"],"fix":"The rubric says a HUMAN row passes once a valid signed record exists. checklib.human requires decisions state 'recorded' (the Slack-thread check in decisions.py), not a bare ledger row.","id":"P13-HGb-9.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"HUMAN half passes once Devin's record exists","verdict":"False positive"}
   622  {"file":"08-audit/checks/HG9.py","fix":"Real, not closable here: the reviewed-file manifests must come from the P01-P12 reviews made at the time; writing them now would be a made-up binding. Stays open as P13-HGb-9.3.","id":"P13S-B5","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"open","title":"P01-P12 reviews have no reviewed-source manifest","verdict":"Real, tracked"}
__init__.py
__pycache__
test_acceptance_core.py
test_acceptance_review.py
test_auth_run_css.py
test_decision_ticks.py
test_meta_refresh.py
test_review_evidence.py
test_review_regressions.py
test_session_html_resources.py
test_verifier_boundaries.py
test_verify.py
03-pipelines/verify/tests/test_acceptance_review.py:108:    def test_rejected_or_removed_dispositions_cannot_reuse_a_previous_compiled_close(self):
03-pipelines/verify/tests/test_review_evidence.py:174:        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
03-pipelines/verify/tests/test_verifier_boundaries.py:214:        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
03-pipelines/verify/tests/test_verify.py:108:        lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
03-pipelines/verify/tests/test_verify.py:465:        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
03-pipelines/verify/tests/test_verify.py:481:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:483:        self.assertEqual(st["HG9-findings-accepted"]["state"], "recorded")
03-pipelines/verify/tests/test_verify.py:495:                    decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
03-pipelines/verify/tests/test_verify.py:500:            decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts="999.9", ts="100.2", reader=self.reader([self.msg()]))
03-pipelines/verify/tests/test_verify.py:505:            decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))
03-pipelines/verify/tests/test_verify.py:509:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:511:        self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")
03-pipelines/verify/tests/test_verify.py:514:        row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
03-pipelines/verify/tests/test_verify.py:518:        self.assertNotEqual(st["HG9-findings-accepted"]["state"], "recorded")
03-pipelines/verify/tests/test_verify.py:562:        rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "a", "severity": "BLOCK", "status": "closed-after-escalation"}]

codex
I’ve read HG9 and its known findings. I’m now checking whether review reconstruction keeps every unresolved finding, including findings from reruns and confirmation transcripts.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_acceptance_review.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_review_regressions.py 1 240' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG9|hg9|reconstruct|supplemental|_compile|P11R|confirm_transcript|source_bound|clean.answer' 03-pipelines/verify/tests/*.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/codegate.py 1 180; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 130" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 359ms:
     1  """Regression proofs for the six acceptance-core review findings."""
     2  import json
     3  import shlex
     4  from pathlib import Path
     5  from types import SimpleNamespace
     6  from unittest import mock
     7  
     8  from judge import core
     9  from verify import checklib, codegate, ctx, findings, index
    10  from verify.tests import test_verify as fixtures
    11  from verify.tests import test_review_evidence as evidence
    12  
    13  
    14  class RequiredTestEvidenceTests(fixtures.Tmp):
    15      def part(self, node, required, **flags):
    16          report = f"=========================== short test summary info ============================\nPASSED {node}\n1 passed in 0.01s\n"
    17          command = ctx.Cmd([], 0, report, 0.01, **flags)
    18          return checklib.pytest_part(SimpleNamespace(sh=lambda *a, **kw: command), "tests", "test_sample.py",
    19                                      require=(required,))
    20  
    21      def test_a_longer_test_name_cannot_satisfy_a_required_name(self):
    22          for node in ("test_sample.py::test_required_placeholder", "test_sample.py::test_other[test_required]",
    23                       "test_sample.py::test_other[case::test_required[nested]]"):
    24              with self.subTest(node=node):
    25                  self.assertFalse(self.part(node, "test_required")[1])
    26  
    27      def test_node_fragments_must_have_complete_components(self):
    28          for node in ("test_sample.py::Suite::test_required_placeholder", "prefix_test_sample.py::Suite::test_required"):
    29              with self.subTest(node=node):
    30                  self.assertFalse(self.part(node, "test_sample.py::Suite::test_required")[1])
    31  
    32      def test_complete_names_and_parameterized_node_fragments_still_pass(self):
    33          node = "tests/test_sample.py::Suite::test_required[case]"
    34          for required in ("test_required", "Suite::test_required", "test_sample.py::Suite::test_required"):
    35              with self.subTest(required=required):
    36                  self.assertTrue(self.part(node, required)[1])
    37  
    38      def test_truncated_successful_output_is_not_test_evidence(self):
    39          self.assertFalse(self.part("test_sample.py::test_required", "test_required", truncated=True)[1])
    40  
    41      def test_timed_out_successful_output_is_not_test_evidence(self):
    42          self.assertFalse(self.part("test_sample.py::test_required", "test_required", timed_out=True)[1])
    43  
    44      def test_captured_test_stdout_cannot_invent_a_required_pass_or_test_count(self):
    45          output = ('----- Captured stdout call -----\nPASSED test_sample.py::test_required\n50 passed in 0.01s\n'
    46                    '=========================== short test summary info ============================\n'
    47                    'PASSED test_sample.py::test_other\n1 passed in 0.01s\n')
    48          command = ctx.Cmd([], 0, output, 0.01)
    49          context = SimpleNamespace(sh=lambda *a, **kw: command)
    50          for required, minimum in (("test_required", 1), ("test_other", 2)):
    51              with self.subTest(required=required):
    52                  self.assertFalse(checklib.pytest_part(context, "tests", "test_sample.py", min_tests=minimum,
    53                                                       require=(required,))[1])
    54  
    55  
    56  class MissingPanelEvidenceTests(evidence.PanelRevisionTests):
    57      def test_a_newer_failure_cannot_be_hidden_by_deleting_its_verdict(self):
    58          self.panel(2, "2026-01-01", passed=True)
    59          newest = self.panel(10, "2026-01-02", passed=False)
    60          (newest / "verdict.json").unlink()
    61          candidate = core.open_key(self.pack)["items"]["candidate"]["source_path"]
    62          for options in ({}, {"examples": [candidate]}):
    63              with self.subTest(options=options):
    64                  result = checklib.panel_part(self.ctx, "script", **options)
    65                  self.assertFalse(result[1], result[2])
    66  
    67      def test_a_revision_directory_without_a_pack_fails_closed(self):
    68          self.panel(2, "2026-01-01", passed=True)
    69          incomplete = self.base / "example-r10"
    70          incomplete.mkdir()
    71          (incomplete / "verdict.json").write_text("{}")
    72          result = checklib.panel_part(self.ctx, "script")
    73          self.assertFalse(result[1], result[2])
    74  
    75  
    76  class RoundDispositionTests(fixtures.Tmp):
    77      TITLE = "a.py:10: missing authorization check"
    78  
    79      def compile(self, fixes):
    80          self.put(findings.FINDINGS, json.dumps({"id": "P13-B1", "package": "P13", "severity": "BLOCK",
    81                                                "status": "open", "title": self.TITLE}) + "\n")
    82          self.put(findings.ROUND_FIXES["P13"], fixes)
    83          with mock.patch.object(findings, "PACKAGES", []), mock.patch.object(findings, "TRACKED", {}):
    84              return findings.current(findings.compile_findings(self.root))
    85  
    86      def test_an_unrelated_spelling_fix_cannot_close_an_authorization_block(self):
    87          rows = self.compile("| B1 | a.py:10: spelling mistake | FIXED | corrected spelling |\n")
    88          self.assertEqual(rows["P13-B1"]["status"], "open")
    89  
    90      def test_duplicate_round_dispositions_leave_the_finding_open(self):
    91          row = f"| B1 | {self.TITLE} | FIXED | authorization tested |\n"
    92          rows = self.compile(row + row)
    93          self.assertEqual(rows["P13-B1"]["status"], "open")
    94  
    95      def test_an_authenticated_round_disposition_still_closes_its_finding(self):
    96          rows = self.compile(f"| B1 | {self.TITLE} | FIXED | authorization tested |\n")
    97          self.assertEqual(rows["P13-B1"]["status"], "fixed")
    98  
    99      def test_a_round_disposition_can_bind_a_paraphrase_by_fingerprint(self):
   100          fingerprint = findings.finding_fingerprint("BLOCK", self.TITLE)
   101          rows = self.compile("| # | Finding | Verdict | Fix | Fingerprint |\n"
   102                              f"| B1 | authorization bypass | FIXED | authorization tested | {fingerprint} |\n")
   103          self.assertEqual(rows["P13-B1"]["status"], "fixed")
   104          rows = self.compile("| # | Finding | Verdict | Fix | Fingerprint |\n"
   105                              f"| B1 | {self.TITLE} | FIXED | tested | {'0' * 64} |\n")
   106          self.assertEqual(rows["P13-B1"]["status"], "open")
   107  
   108      def test_rejected_or_removed_dispositions_cannot_reuse_a_previous_compiled_close(self):
   109          valid = f"| B1 | {self.TITLE} | FIXED | authorization tested |\n"
   110          closed = self.compile(valid)
   111          for disposition in (valid + valid, "| B1 | spelling mistake | FIXED | tested |\n", "", None):
   112              with self.subTest(disposition=disposition):
   113                  self.put(findings.FINDINGS, "".join(json.dumps(row) + "\n" for row in closed.values()))
   114                  path = self.put(findings.ROUND_FIXES["P13"], disposition or "")
   115                  if disposition is None:
   116                      path.unlink()
   117                  with mock.patch.object(findings, "PACKAGES", []), mock.patch.object(findings, "TRACKED", {}):
   118                      rows = findings.current(findings.compile_findings(self.root))
   119                  self.assertEqual(rows["P13-B1"]["status"], "open")
   120  
   121  
   122  class EmbeddedDocumentTests(fixtures.Tmp):
   123      def test_embedded_documents_cannot_bypass_offline_index_validation(self):
   124          self.put("07-outputs/acceptance-01/example.txt", "example\n")
   125          for embedded in ('<iframe srcdoc="&lt;script&gt;alert(1)&lt;/script&gt;"></iframe>',
   126                           '<iframe srcdoc="&lt;img src=https://example.invalid/a&gt;"></iframe>',
   127                           '<iframe srcdoc="plain text"></iframe>', '<object></object>', '<embed/>'):
   128              with self.subTest(embedded=embedded):
   129                  self.assertTrue(index.build(self.root)["ok"])
   130                  page = self.root / "07-outputs/acceptance-01/review.html"
   131                  page.write_text(page.read_text() + embedded)
   132                  result = index.check(self.root)
   133                  self.assertFalse(result["ok"])
   134  
   135  
   136  class MaskedReviewTests(evidence.CodeReadTests):
   137      READER = "03-pipelines/verify/masked_read.py"
   138  
   139      def masked_review(self, source="first = 1\nsecond = 2\n"):
   140          # Reconstruct the protocol independently; the stored output must be a real completed reader run.
   141          self.put(self.REL, source)
   142          reader = Path(codegate.__file__).with_name("masked_read.py")
   143          self.put(self.READER, reader.read_text())
   144          prompt = codegate.review_prompt([self.REL], masked=True)
   145          from _lib.hashing import sha256_file
   146          final = f"No findings. {codegate.token(self.REL, sha256_file(self.root / self.REL))}\nVERDICT: CLEAN\n"
   147          self.put(self.TR, self.session(final, prompt=prompt, reads=[]))
   148          self.put(self.TR.replace(".md", ".exit"), "0\n")
   149          codegate.write_record(self.root, "Z1", self.REL, transcript_rel=self.TR, verdict="clean")
   150          import subprocess
   151          command = ["/usr/bin/python3", "-I", self.READER, self.REL]
   152          result = subprocess.run(command, cwd=self.root, capture_output=True, text=True, check=True)
   153          def change(rows):
   154              rows[-1:-1] = [
   155                  {"type": "response_item", "payload": {"type": "function_call", "name": "exec_command", "call_id": "masked",
   156                   "arguments": json.dumps({"cmd": shlex.join(command), "workdir": str(self.root), "shell": "/bin/sh", "login": False})}},
   157                  {"type": "response_item", "payload": {"type": "function_call_output", "call_id": "masked",
   158                   "output": json.dumps({"exit_code": 0, "output": result.stdout})}}]
   159          self.mutate(change)
   160          return result.stdout
   161  
   162      def test_a_completed_authenticated_masked_read_passes_code(self):
   163          self.masked_review()
   164          self.assertTrue(self.accepted())
   165  
   166      def test_an_edited_masking_reader_is_rejected(self):
   167          self.masked_review()
   168          self.put(self.READER, "print('hidden')\n")
   169          self.assertFalse(self.accepted())
   170  
   171      def test_a_masked_read_with_missing_source_lines_is_rejected(self):
   172          self.masked_review()
   173          def change(rows):
   174              output = next(r["payload"] for r in rows if r["payload"].get("type") == "function_call_output")
   175              result = json.loads(output["output"])
   176              result["output"] = result["output"].rsplit("\n", 2)[0] + "\n"
   177              output["output"] = json.dumps(result)
   178          self.mutate(change)
   179          self.assertFalse(self.accepted())
   180  
   181      def test_the_masked_protocol_hides_credentials_and_preserves_source_context(self):
   182          value = "sk" + "-" + "z" * 32
   183          output = self.masked_review(f'first = 1\nprovider = "{value}"\nsecond = 2\n')
   184          self.assertTrue(value not in output, "credential fixture escaped the reader")
   185          self.assertIn("first = 1", output)
   186          self.assertIn("second = 2", output)
   187          self.assertTrue(self.accepted())
   188  
   189      def test_a_changed_hidden_value_cannot_reuse_masked_source_evidence(self):
   190          from _lib.hashing import sha256_file
   191          value = "sk" + "-" + "z" * 32
   192          self.masked_review(f'provider = "{value}"\n')
   193          self.put(self.REL, f'provider = "{value.replace("z", "y")}"\n')
   194          # Supply a fresh final token to isolate the stale read proof from normal token/hash protection.
   195          final = f"No findings. {codegate.token(self.REL, sha256_file(self.root / self.REL))}\nVERDICT: CLEAN\n"
   196          def change(rows):
   197              rows[-1]["payload"]["last_agent_message"] = final
   198          self.mutate(change)
   199          transcript = self.root / self.TR
   200          text = transcript.read_text().split("\ncodex\n")[0] + "\ncodex\n" + final
   201          self.put(self.TR, text)
   202          codegate.write_record(self.root, "Z1", self.REL, transcript_rel=self.TR, verdict="clean")
   203          self.assertFalse(self.accepted())
   204  
   205      def test_chunked_masked_reads_require_complete_source_coverage(self):
   206          from verify import masked_read
   207          self.masked_review()
   208          def change(rows):
   209              call = next(r for r in rows if r["payload"].get("type") == "function_call")
   210              result = next(r for r in rows if r["payload"].get("type") == "function_call_output")
   211              rows.remove(call)
   212              rows.remove(result)
   213              for i in (1, 2):
   214                  args = json.loads(call["payload"]["arguments"])
   215                  args["cmd"] += f" {i} {i}"
   216                  rows[-1:-1] = [
   217                      {"type": "response_item", "payload": {"type": "function_call", "name": "exec_command", "call_id": str(i),
   218                       "arguments": json.dumps(args)}},
   219                      {"type": "response_item", "payload": {"type": "function_call_output", "call_id": str(i),
   220                       "output": json.dumps({"exit_code": 0, "output": masked_read.render((self.root / self.REL).read_bytes(), i, i)})}}]
   221          self.mutate(change)
   222          self.assertTrue(self.accepted())
   223          def remove_second(rows):
   224              rows[:] = [r for r in rows if r["payload"].get("call_id") != "2"]
   225          self.mutate(remove_second)
   226          self.assertFalse(self.accepted())
   227  
   228      def test_a_modified_reader_digest_in_the_review_request_is_rejected(self):
   229          self.masked_review()
   230          def change(rows):
   231              user = next(r["payload"] for r in rows if r["payload"].get("role") == "user")
   232              user["content"][0]["text"] = user["content"][0]["text"].replace("reader-sha256: ", "reader-sha256: changed-")
   233          self.mutate(change)
   234          self.assertFalse(self.accepted())
   235  
   236      def test_failed_or_truncated_masked_reads_are_rejected(self):
   237          for flag in ({"exit_code": 1}, {"truncated": True}, {"session_id": 1}):
   238              with self.subTest(flag=flag):
   239                  self.masked_review()
   240                  def change(rows):
   241                      output = next(r["payload"] for r in rows if r["payload"].get("type") == "function_call_output")
   242                      result = json.loads(output["output"])
   243                      result.update(flag)
   244                      output["output"] = json.dumps(result)
   245                  self.mutate(change)
   246                  self.assertFalse(self.accepted())
   247                  import shutil
   248                  shutil.rmtree(self.store)
   249  
   250      def test_an_empty_file_can_be_reviewed_through_the_masked_protocol(self):
   251          self.masked_review("")
   252          self.assertTrue(self.accepted())
   253  
   254      def test_masking_preserves_executable_expressions_annotations_and_dictionary_keys(self):
   255          source = ('[masked:41]'
   256                    'row = {"review_token": token(path, digest)}\n'
   257                    'def authenticate(need_token: str | None):\n    pass\n')
   258          output = self.masked_review(source)
   259          for line in source.splitlines():
   260              self.assertIn(line, output)
   261          self.assertTrue(self.accepted())
   262  
     1  """Acceptance verifier regressions; all evidence writes use throwaway roots."""
     2  import json
     3  import shutil
     4  import sys
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  from unittest import mock
     9  
    10  from _lib.tests.helpers import REAL_ROOT
    11  from verify import astra, checklib, ctx as ctxmod, decisions, findings, index, runner
    12  from verify.tests.test_verify import decision_card
    13  
    14  
    15  class RootCase(unittest.TestCase):
    16      def setUp(self):
    17          tmp = tempfile.TemporaryDirectory(prefix="verify-review-test-")
    18          self.addCleanup(tmp.cleanup)
    19          self.root = Path(tmp.name).resolve()
    20  
    21      def put(self, rel, text="evidence\n"):
    22          path = self.root / rel
    23          path.parent.mkdir(parents=True, exist_ok=True)
    24          path.write_text(text, encoding="utf-8")
    25          return path
    26  
    27      def rubric(self):
    28          self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text(encoding="utf-8"))
    29  
    30  
    31  class FindingCauseTests(RootCase):
    32      def compile(self, bullets, fixes, *, rerun=False):
    33          source = "08-audit/reviews/P98-sol.md"
    34          self.put(source, "header\ncodex\n" + bullets + "\ntokens used\n1\n")
    35          self.put(f"08-audit/reviews/P98{'R' if rerun else ''}-fixes.md", fixes)
    36          with mock.patch.object(findings, "PACKAGES", ["P98"]), \
    37                  mock.patch.object(findings, "TRACKED", {}), \
    38                  mock.patch.object(findings, "RERUNS", {"P98": source} if rerun else {}):
    39              return findings.summary(findings.compile_findings(self.root))
    40  
    41      def test_a_spelling_fix_at_the_same_location_leaves_the_block_open(self):
    42          result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated",
    43                                "| B1 | a.py:10 spelling mistake | FIXED | corrected spelling and tested |\n")
    44          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    45  
    46      def test_a_location_without_a_cause_cannot_dispose_of_a_finding(self):
    47          result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated",
    48                                "| B1 | a.py:10 | FIXED | tested |\n")
    49          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    50  
    51      def test_each_cause_at_a_shared_location_needs_its_own_disposition(self):
    52          result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated\n"
    53                                "- BLOCK [a.py:10](a): missing run lock",
    54                                "| B1 | a.py:10 evidence is unauthenticated | FIXED | tested |\n")
    55          self.assertEqual(result["open_block"], ["P98-B-unaccounted-2"])
    56  
    57      def test_matching_cause_allows_markdown_and_path_prefixes(self):
    58          result = self.compile("- BLOCK [src/a.py:10](src/a.py#L10): **Missing run lock**.",
    59                                "| B2 | `a.py:10` missing run lock | FIXED | tested |\n")
    60          self.assertEqual(result["open_block"], [])
    61  
    62      def test_different_operators_in_the_cause_do_not_match(self):
    63          result = self.compile("- BLOCK [a.py:10](a): accepts count <= 0",
    64                                "| B1 | a.py:10 accepts count >= 0 | FIXED | tested |\n")
    65          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    66  
    67      def test_secondary_locations_remain_part_of_the_cause(self):
    68          result = self.compile("- BLOCK [a.py:10](a): trusts the result at b.py:20",
    69                                "| B1 | a.py:10 trusts the result at c.py:30 | FIXED | tested |\n")
    70          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    71  
    72      def test_a_locationless_disposition_is_ambiguous_between_identical_causes(self):
    73          result = self.compile("- BLOCK [a.py:10](a): missing run lock\n"
    74                                "- BLOCK [b.py:20](b): missing run lock",
    75                                "| B1 | missing run lock | FIXED | tested |\n")
    76          self.assertEqual(result["open_block"], ["P98-B-unaccounted-1", "P98-B-unaccounted-2"])
    77  
    78      def test_two_dispositions_for_one_finding_are_ambiguous(self):
    79          result = self.compile("- BLOCK [a.py:10](a): missing run lock",
    80                                "| B1 | a.py:10 missing run lock | FIXED | tested |\n"
    81                                "| B2 | a.py:10 missing run lock | FIXED | tested again |\n")
    82          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    83  
    84      def test_a_rerun_block_cannot_be_closed_by_a_different_cause_at_the_same_location(self):
    85          result = self.compile("- BLOCK [a.py:10](a): missing run lock",
    86                                "| B1 | a.py:10 spelling mistake | FIXED | corrected spelling |\n", rerun=True)
    87          self.assertIn("P98R-B1", result["open_block"])
    88  
    89      def test_duplicate_rerun_dispositions_cannot_close_the_finding(self):
    90          result = self.compile("- BLOCK [a.py:10](a): missing run lock",
    91                                "| B1 | a.py:10 missing run lock | FIXED | tested |\n"
    92                                "| B1 | a.py:10 missing run lock | FIXED | tested again |\n", rerun=True)
    93          self.assertIn("P98R-B1", result["open_block"])
    94  
    95      def test_a_rerun_disposition_without_a_location_cannot_choose_between_identical_causes(self):
    96          result = self.compile("- BLOCK [a.py:10](a): missing run lock\n"
    97                                "- BLOCK [b.py:20](b): missing run lock",
    98                                "| B1 | missing run lock | FIXED | tested |\n", rerun=True)
    99          self.assertEqual(result["open_block"], ["P98R-B1", "P98R-B2"])
   100  
   101      def test_rerun_secondary_links_match_the_same_plain_text_cause(self):
   102          result = self.compile("- BLOCK [a.py:10](a): trusts the result at [b.py:20](b)",
   103                                "| B1 | a.py:10 trusts the result at b.py:20 | FIXED | tested |\n", rerun=True)
   104          self.assertEqual(result["open_block"], [])
   105  
   106      def test_a_complete_long_cause_can_be_disposed_of(self):
   107          cause = "missing run lock " + "during scoring " * 20
   108          result = self.compile(f"- BLOCK [a.py:10](a): {cause}",
   109                                f"| B1 | a.py:10 {cause} | FIXED | tested |\n")
   110          self.assertEqual(result["open_block"], [])
   111  
   112      def test_rerun_causes_differing_after_240_characters_do_not_match(self):
   113          prefix = "a.py:10 " + "during scoring " * 20
   114          result = self.compile(f"- BLOCK {prefix}missing run lock",
   115                                f"| B1 | {prefix}spelling mistake | FIXED | tested |\n", rerun=True)
   116          self.assertIn("P98R-B1", result["open_block"])
   117  
   118  
   119  class I3RecordTests(RootCase):
   120      def setUp(self):
   121          super().setUp()
   122          people = (REAL_ROOT / "05-brand/people.json").read_text(encoding="utf-8")
   123          self.put("05-brand/people.json", people)
   124          self.devin = next(p["slack_user_id"] for p in json.loads(people)["people"] if p["id"] == "devin")
   125          self.examples = {
   126              "I3-still": [f"07-outputs/acceptance-01/stills/{kind}-{n:02d}.png"
   127                           for kind, count in (("slide", 6), ("cover", 3)) for n in range(1, count + 1)],
   128              "I3-script": [f"07-outputs/acceptance-01/week/day-{n:02d}.md" for n in range(1, 9)],
   129          }
   130          for paths in self.examples.values():
   131              for path in paths:
   132                  self.put(path)
   133          card, self.parent = decision_card(self.root)
   134          decisions._write(self.root, [card])
   135  
   136      def test_stills_and_scripts_can_be_signed_and_changed_bytes_invalidate_each_record(self):
   137          for rid, examples in self.examples.items():
   138              with self.subTest(record=rid):
   139                  spec = next((r for r in decisions.RECORDS if r["id"] == rid), None)
   140                  self.assertIsNotNone(spec, f"missing required record {rid}")
   141                  self.assertEqual(spec["who"], ["devin"])
   142                  self.assertEqual(spec["rubric"], ["I3"])
   143                  self.assertTrue(set(examples) <= set(decisions.bound_files(self.root, spec)))
   144                  digest = decisions.digest_for(self.root, spec)
   145                  msg = {"ts": "100.2", "user": self.devin, "text": f"approve {digest}"}
   146                  reader = lambda ch, th: [self.parent, msg]
   147                  decisions.record(self.root, rid, channel=decisions.CHANNEL, thread_ts="100.1", ts="100.2", reader=reader)
   148                  self.assertEqual(decisions.status(self.root, reader)[rid]["state"], "recorded")
   149                  self.put(examples[-1], "changed example\n")
   150                  self.assertEqual(decisions.status(self.root, reader)[rid]["state"], "invalid")
   151  
   152      def test_valid_i3_examples_wait_for_people_instead_of_failing_the_machine_check(self):
   153          for spec in decisions.RECORDS:
   154              if "I3" in spec.get("rubric", []):
   155                  for path in spec.get("files", []):
   156                      self.put(path)
   157          for name in ("warm", "cold"):
   158              self.put(f"07-outputs/acceptance-01/email/{name}.eml")
   159          self.put("07-outputs/acceptance-01/email/evidence/claims.md")
   160          for n in range(1, 4):
   161              for name in ("page.md", "index.html", "claims.md"):
   162                  self.put(f"07-outputs/acceptance-01/aeo/pages/p{n}/{name}")
   163          shared = ctxmod.Shared(self.root, "i3-regression")
   164          self.addCleanup(shared.close)
   165          shared.dec = decisions.status(self.root, offline=True)
   166          ctx = ctxmod.Ctx(shared, "I3")
   167          check = runner.load_check(REAL_ROOT / "08-audit/checks/I3.py")
   168          # The gate's pytest suite is a separate subprocess; this test exercises I3's record and file checks.
   169          with mock.patch.object(checklib, "pytest_part", return_value=("identity gate tests", True, "covered separately")):
   170              result = check(ctx)
   171          self.assertTrue(result.get("waiting_on_person"), result)
   172          self.assertFalse(result["passed"])
   173  
   174  
   175  class SelectedIndexTests(RootCase):
   176      def test_phase_one_builds_and_validates_the_selected_run(self):
   177          self.put("07-outputs/acceptance-01/legacy.txt", "legacy\n")
   178          self.put("07-outputs/acceptance-02/selected.txt", "selected\n")
   179          result = index.build(self.root, phase=1, name="acceptance-02")
   180          self.assertTrue(result["ok"], result)
   181          self.assertEqual(result["page"], "07-outputs/acceptance-02/review.html")
   182          manifest = json.loads((self.root / "07-outputs/acceptance-02/manifest.json").read_text())
   183          self.assertEqual(manifest["acceptance"], "acceptance-02")
   184          self.assertEqual(manifest["base"], "07-outputs/acceptance-02")
   185          self.assertEqual([f["path"] for f in manifest["files"]], ["selected.txt"])
   186          self.assertFalse((self.root / "07-outputs/acceptance-01/review.html").exists())
   187          self.put("07-outputs/acceptance-02/selected.txt", "changed selected bytes\n")
   188          self.assertFalse(index.check(self.root, "acceptance-02")["ok"])
   189  
   190      def test_runner_indexes_the_selected_scorecard_checks_and_decisions(self):
   191          self.rubric()
   192          legacy = self.put("07-outputs/acceptance-01/review.html", "keep legacy page\n")
   193          self.put("07-outputs/acceptance-01/manifest.json", "keep legacy manifest\n")
   194          self.put("07-outputs/acceptance-02/selected.txt")
   195          self.put("08-audit/acceptance-02/decisions.jsonl", json.dumps({
   196              "kind": "outstanding", "id": "selected-person", "who": ["devin"], "what": "Selected run review"}) + "\n")
   197          with mock.patch.object(runner, "SLOW", ()):
   198              doc, _ = runner.run_all(self.root, name="acceptance-02", offline=True, rebuild_db=False, say=lambda _: None)
   199          self.assertEqual(doc["index"]["page"], "07-outputs/acceptance-02/review.html")
   200          self.assertTrue(doc["index"]["ok"], doc["index"])
   201          self.assertEqual(legacy.read_text(), "keep legacy page\n")
   202          self.assertEqual((legacy.parent / "manifest.json").read_text(), "keep legacy manifest\n")
   203          manifest = json.loads((self.root / "07-outputs/acceptance-02/manifest.json").read_text())
   204          evidence = {e["path"] for e in manifest["evidence"]}
   205          self.assertIn("../../08-audit/acceptance-02/checks/A1.json", evidence)
   206          self.assertIn("../../08-audit/acceptance-02/scorecard.md", evidence)
   207          self.assertIn("../../08-audit/acceptance-02/decisions.jsonl", evidence)
   208          self.assertFalse(any("acceptance-01" in path for path in evidence))
   209          page = (self.root / "07-outputs/acceptance-02/review.html").read_text()
   210          self.assertIn(doc["run_id"], page)
   211          self.assertIn("selected-person", page)
   212  
   213  
   214  class AstraLockTests(RootCase):
   215      def setUp(self):
   216          super().setUp()
   217          self.rubric()
   218          self.put("07-outputs/acceptance-01/item.txt")
   219          self.check = self.put("08-audit/acceptance-01/checks/A1.json", "completed check\n")
   220          snapshot = astra.evidence_snapshot
   221          self.popen = astra.subprocess.Popen
   222  
   223          def retained_snapshot(root):
   224              path = snapshot(root)
   225              self.addCleanup(shutil.rmtree, path, True)
   226              return path
   227  
   228          for patch in (mock.patch.object(astra, "evidence_snapshot", side_effect=retained_snapshot),
   229                        mock.patch.object(astra.subprocess, "Popen", return_value=mock.Mock(returncode=0, poll=lambda: 0)),
   230                        mock.patch.object(astra.time, "sleep", return_value=None)):
   231              patch.start()
   232              self.addCleanup(patch.stop)
   233  
   234      def run_astra(self):
   235          return astra.run(self.root, only=["foundation"], say=lambda _: None)
   236  
   237      def test_a_running_verifier_blocks_astra_before_it_deletes_completed_records(self):
   238          with runner._take_run_lock(self.root):
   239              with self.assertRaises(runner.RunLocked):
   240                  self.run_astra()

 succeeded in 614ms:
03-pipelines/verify/tests/test_acceptance_core.py:113:        self.assertIn("P11R-B1", result["open_block"])
03-pipelines/verify/tests/test_acceptance_review.py:108:    def test_rejected_or_removed_dispositions_cannot_reuse_a_previous_compiled_close(self):
03-pipelines/verify/tests/test_review_evidence.py:153:                              closed_findings=["F1"], confirm_transcript_rel=confirmation)
03-pipelines/verify/tests/test_review_evidence.py:174:        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
03-pipelines/verify/tests/test_verifier_boundaries.py:114:        for rel in (findings.RERUNS["P11"], "08-audit/reviews/P11R-fixes.md"):
03-pipelines/verify/tests/test_verifier_boundaries.py:124:        expected = [f"P11R-B{n}" for n in range(1, 4)] + [f"P11R-W{n}" for n in range(1, 17)]
03-pipelines/verify/tests/test_verifier_boundaries.py:132:        self.assertEqual(self.compile()["P11R-B2"]["status"], "open")
03-pipelines/verify/tests/test_verifier_boundaries.py:136:        path = self.root / "08-audit/reviews/P11R-fixes.md"
03-pipelines/verify/tests/test_verifier_boundaries.py:138:        self.assertEqual(self.compile()["P11R-B2"]["status"], "open")
03-pipelines/verify/tests/test_verifier_boundaries.py:214:        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
03-pipelines/verify/tests/test_verify.py:108:        lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
03-pipelines/verify/tests/test_verify.py:156:        self.assertFalse(runner.score(self.rows, self.ok, {"open_block": ["P11R-B1"]})["pass"])
03-pipelines/verify/tests/test_verify.py:211:        codegate.write_record(self.root, rid, rel, transcript_rel=f"{tdir}/{rid}.md", verdict=verdict, confirm_transcript_rel=conf)
03-pipelines/verify/tests/test_verify.py:260:                              confirm_transcript_rel=f"{tdir}/Z6-confirm.md")
03-pipelines/verify/tests/test_verify.py:465:        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
03-pipelines/verify/tests/test_verify.py:481:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:483:        self.assertEqual(st["HG9-findings-accepted"]["state"], "recorded")
03-pipelines/verify/tests/test_verify.py:495:                    decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
03-pipelines/verify/tests/test_verify.py:500:            decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts="999.9", ts="100.2", reader=self.reader([self.msg()]))
03-pipelines/verify/tests/test_verify.py:505:            decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))
03-pipelines/verify/tests/test_verify.py:509:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:511:        self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")
03-pipelines/verify/tests/test_verify.py:514:        row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
03-pipelines/verify/tests/test_verify.py:518:        self.assertNotEqual(st["HG9-findings-accepted"]["state"], "recorded")
03-pipelines/verify/tests/test_verify.py:578:        self.assertEqual([(r["id"], r["status"]) for r in rows], [("P11R-B1", "open"), ("P11R-W1", "open")])
     1  """Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.
     2  
     3  A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
     4  and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
     5  runner accepts a record only when
     6    * the file's current bytes hash to the recorded SHA-256,
     7    * the transcript exists and hashes to the recorded transcript SHA-256,
     8    * the transcript lies inside the repo, its `.exit` file next to it reads 0, and its header says `model: gpt-6.1-sol` and
     9      read-only sandbox, and
    10    * either the record is `clean`: Sol's final message holds the token of the current bytes,
    11      lists no BLOCK or WARN, and the transcript ends with `VERDICT: CLEAN`; or the record is
    12      `fixed-after-escalation`: Sol's output names this file, every finding the record lists names this file and is closed
    13      in 08-audit/findings.jsonl, and no BLOCK finding that names this file is still open.
    14  A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.
    15  
    16  Two checks keep a builder from writing the evidence it is judged by:
    17    * the transcript's `session id:` must name a real session in the Codex session store (`~/.codex/sessions`, outside every
    18      audited file; `ZS_CODEX_SESSIONS` overrides it only in the engine test run): the stored session's model is Sol, its sandbox read-only, it
    19      completed, and its final message is the final message in the transcript. Clean verdicts must also
    20      have a stored review request naming every covered file and completed source reads of all current
    21      bytes in that same turn; a token echo proves no read;
    22    * a `fixed-after-escalation` record needs, besides the escalation transcript that closed the findings, a
    23      `confirm_transcript` of a Sol session whose final message names the token of the FINAL bytes and ends
    24      `VERDICT: CLEAN`. A later edit changes the token; the old transcript cannot cover it.
    25  """
    26  from __future__ import annotations
    27  
    28  import json
    29  import os
    30  import pwd
    31  import re
    32  import shlex
    33  from dataclasses import dataclass
    34  from pathlib import Path
    35  
    36  from _lib.hashing import sha256_bytes, sha256_file
    37  
    38  from . import masked_read
    39  
    40  REVIEWS = "08-audit/checks/reviews"
    41  CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
    42  SOL_MODEL = "gpt-6.1-sol"
    43  # Codex 0.170.0 model-catalogue instructions_template hashes, checked independently
    44  # against the installed catalogue and stored CLI sessions. No custom base text is trusted.
    45  _BUILTIN_INSTRUCTIONS = {
    46      ("0.170.0", SOL_MODEL): "d12e6dbdfd4a4ddb26a1f6048b69a32b8b32f74e4add9791d1dff7f4cac0b032",
    47      ("0.170.0", "gpt-6.2-astra"): "b311e82e86c45fc267d48e27e0fd14917be2ed01b4a7d1ce36bc16e69df80be9",
    48  }
    49  CLOSED = ("fixed", "false", "no_change_needed")
    50  _FINDING_LINE = re.compile(r"^\s*-\s*\**(BLOCK|WARN)\b", re.M)
    51  _REVIEW_REQUEST = """Independently review every source file listed below for correctness and security defects.
    52  Read every file completely using /bin/cat -- PATH or /usr/bin/sed -n 'N,Mp' PATH,
    53  through exec_command with shell=/bin/sh and login=false. Do not edit files or call other agents.
    54  With a functions.exec wrapper use exactly text(await tools.exec_command(JSON_OBJECT));
    55  with quoted JSON property names, a literal command, and no other statements.
    56  Report every BLOCK or WARN with file:line, a concrete failure scenario and a fix.
    57  Only when none remain, list each file's path@SHA256[:16] token and end with VERDICT: CLEAN.
    58  Files:
    59  """
    60  MASKED_READER = "03-pipelines/verify/masked_read.py"
    61  _MASKED_REVIEW_REQUEST = _REVIEW_REQUEST.replace(
    62      "Read every file completely using /bin/cat -- PATH or /usr/bin/sed -n 'N,Mp' PATH,",
    63      f"Read every file completely using /usr/bin/python3 -I {MASKED_READER} PATH [START END],")
    64  
    65  
    66  def review_prompt(files: list[str], *, masked: bool = False) -> str:
    67      """Canonical CODE review request, also usable by callers launching a review."""
    68      prefix = (_MASKED_REVIEW_REQUEST + "reader-sha256: " + sha256_file(Path(masked_read.__file__)) + "\n"
    69                if masked else _REVIEW_REQUEST)
    70      return prefix + "\n".join(sorted(set(files))) + "\n"
    71  
    72  
    73  def _review_files(prompt: str) -> list[str]:
    74      masked = prompt.startswith(_MASKED_REVIEW_REQUEST)
    75      prefix = _MASKED_REVIEW_REQUEST if masked else _REVIEW_REQUEST
    76      files = prompt[len(prefix):].splitlines() if prompt.startswith(prefix) else []
    77      if masked:
    78          files = files[1:]             # reader digest is authenticated by the canonical prompt comparison
    79      if (not files or prompt != review_prompt(files, masked=masked) or
    80              any(not re.fullmatch(r"[\w.-]+(?:/[\w.-]+)+", rel) or ".." in Path(rel).parts for rel in files)):
    81          return []
    82      return files
    83  
    84  
    85  def token(rel: str, sha: str) -> str:
    86      return f"{rel}@{sha[:16]}"
    87  
    88  
    89  def core_members(root: Path) -> list[str]:
    90      d = Path(root) / "03-pipelines" / "verify"
    91      names = sorted(p.name for p in d.glob("*.py"))
    92      return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]
    93  
    94  
    95  def core_sha(root: Path) -> tuple[str, dict[str, str]]:
    96      from _lib.hashing import sha256_json
    97      files = {}
    98      for rel in core_members(root):
    99          p = Path(root) / rel
   100          files[rel] = sha256_file(p) if p.is_file() else "missing"
   101      return sha256_json(files), files
   102  
   103  
   104  @dataclass(frozen=True)
   105  class Verdict:
   106      ok: bool
   107      reason: str
   108      record: dict | None = None
   109  
   110  
   111  def _load(path: Path) -> dict | None:
   112      try:
   113          d = json.loads(path.read_text(encoding="utf-8"))
   114          return d if isinstance(d, dict) else None
   115      except (OSError, ValueError):
   116          return None
   117  
   118  
   119  def _names(rels: list[str]) -> list[str]:
   120      """The ways a finding can name a file: the repo-relative path, or its last two parts (`verify/ctx.py`)."""
   121      out = []
   122      for r in rels:
   123          out.append(r)
   124          parts = r.split("/")
   125          if len(parts) > 2:
   126              out.append("/".join(parts[-2:]))
   127      return out
   128  
   129  
   130  def _mentions(row: dict, rels: list[str]) -> bool:
   131      if row.get("file") in rels:
   132          return True
   133      text = f"{row.get('file') or ''} {row.get('title') or ''}"
   134      return any(re.search(r"(?<![\w./-])" + re.escape(n) + r"(?![\w-])", text) for n in _names(rels))
   135  
   136  
   137  def _closed(root: Path, ids: list[str], rels: list[str] | None = None) -> tuple[bool, str]:
   138      """Every listed finding is closed (and, with `rels`, names one of those files), and no BLOCK finding that names one
   139      of those files is still open (a fix round cannot leave a BLOCK against the file behind and list only the rest)."""
   140      rows = {}
   141      p = Path(root) / "08-audit" / "findings.jsonl"
   142      try:
   143          for ln in p.read_text(encoding="utf-8").splitlines():
   144              if ln.strip():
   145                  r = json.loads(ln)
   146                  if isinstance(r, dict):
   147                      rows[r.get("id")] = r      # later rows supersede earlier ones
   148      except (OSError, ValueError):
   149          return False, "findings.jsonl cannot be read"
   150      for i in ids:
   151          r = rows.get(i)
   152          if r is None:
   153              return False, f"finding {i} is not in findings.jsonl"
   154          if r.get("status") not in CLOSED:
   155              return False, f"finding {i} is {r.get('status')}"
   156          if rels is not None and not _mentions(r, rels):
   157              return False, f"finding {i} does not name {rels[0] if len(rels) == 1 else 'a verifier core file'}"
   158      if rels is not None:
   159          still = [i for i, r in rows.items() if r.get("kind") != "review" and r.get("severity") == "BLOCK"
   160                   and r.get("status") not in CLOSED + ("tracked",) and _mentions(r, rels)]
   161          if still:
   162              return False, f"BLOCK findings against this file are still open: {still[:4]}"
   163      return True, "all listed findings closed"
   164  
   165  
   166  def _transcript_path(root: Path, rec: dict, field: str = "transcript") -> Path | None:
   167      rel = str(rec.get(field) or "")
   168      if not rel or Path(rel).is_absolute():
   169          return None
   170      tp = (Path(root) / rel).resolve()
   171      try:
   172          tp.relative_to(Path(root).resolve())
   173      except ValueError:
   174          return None
   175      return tp
   176  
   177  
   178  def _final(txt: str) -> str:
   179      """Sol's last message: everything after the last `codex` marker."""
   180      i = txt.rfind("\ncodex\n")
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_verifier_boundaries.py 1 155; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_review_regressions.py 1 117; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'class .*|hg9|HG9|compile|summary' 03-pipelines/verify/tests/test_acceptance_review.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 635ms:
     1  """Regression coverage for review-turn, snapshot, disposition and acceptance-run bindings."""
     2  import json
     3  import shutil
     4  import sys
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  from unittest import mock
     9  
    10  from _lib.hashing import sha256_file
    11  from _lib.tests.helpers import REAL_ROOT
    12  from verify import astra, checklib, codegate, ctx as ctxmod, decisions, findings, runner
    13  from verify.tests.test_verify import Tmp, decision_card
    14  
    15  
    16  class ReviewTurnTests(Tmp):
    17      def append(self, *rows):
    18          path = next(self.store.glob("*/*/*/rollout-*.jsonl"))
    19          with path.open("a", encoding="utf-8") as fh:
    20              for row in rows:
    21                  fh.write(json.dumps(row) + "\n")
    22  
    23      def test_writable_verdict_cannot_borrow_an_unfinished_readonly_turn(self):
    24          out = "No findings.\nVERDICT: CLEAN"
    25          text = self.session(out, sandbox="workspace-write").replace("sandbox: workspace-write", "sandbox: read-only")
    26          self.append({"type": "turn_context", "payload": {"model": codegate.SOL_MODEL,
    27                      "sandbox_policy": {"type": "read-only"}}})
    28          self.assertFalse(codegate._authenticate_session(text, self.root)[0])
    29  
    30      def test_another_models_verdict_cannot_borrow_an_unfinished_sol_turn(self):
    31          text = self.session("No findings.\nVERDICT: CLEAN", model="other-model")
    32          self.append({"type": "turn_context", "payload": {"model": codegate.SOL_MODEL,
    33                      "sandbox_policy": {"type": "read-only"}}})
    34          self.assertFalse(codegate._authenticate_session(text, self.root)[0])
    35  
    36      def test_completion_with_a_different_turn_id_is_refused(self):
    37          out = "No findings.\nVERDICT: CLEAN"
    38          text = self.session(out, complete=False)
    39          self.append({"type": "turn_context", "payload": {"turn_id": "new-turn", "model": codegate.SOL_MODEL,
    40                      "sandbox_policy": {"type": "read-only"}}},
    41                      {"type": "event_msg", "payload": {"type": "task_complete", "turn_id": "old-turn",
    42                       "last_agent_message": out}})
    43          self.assertFalse(codegate._authenticate_session(text, self.root)[0])
    44  
    45      def test_a_later_completed_readonly_sol_turn_can_supply_its_own_verdict(self):
    46          out = "No findings.\nVERDICT: CLEAN"
    47          text = self.session(out, model="other-model", sandbox="workspace-write")
    48          self.append({"type": "turn_context", "payload": {"turn_id": "new-turn", "model": codegate.SOL_MODEL,
    49                      "sandbox_policy": {"type": "read-only"}}},
    50                      {"type": "event_msg", "payload": {"type": "task_complete", "turn_id": "new-turn",
    51                       "last_agent_message": out}})
    52          self.assertTrue(codegate._authenticate_session(text, self.root)[0])
    53  
    54  
    55  class RootCase(unittest.TestCase):
    56      def setUp(self):
    57          tmp = tempfile.TemporaryDirectory(prefix="verify-boundary-test-")
    58          self.addCleanup(tmp.cleanup)
    59          self.base = Path(tmp.name).resolve()
    60          self.root = self.base / "engine"
    61          self.root.mkdir()
    62  
    63      def put(self, rel, text="evidence\n"):
    64          path = self.root / rel
    65          path.parent.mkdir(parents=True, exist_ok=True)
    66          path.write_text(text, encoding="utf-8")
    67          return path
    68  
    69  
    70  class AssetSnapshotTests(RootCase):
    71      def setUp(self):
    72          super().setUp()
    73          self.put("01-plan/RUBRIC.md", "rubric\n")
    74          self.assets = self.base / "registered-assets"
    75          self.assets.mkdir()
    76          (self.assets / "INDEX.json").write_text('{"assets":[]}\n')
    77          (self.root / "assets").symlink_to(self.assets, target_is_directory=True)
    78          runner.load_check(REAL_ROOT / "08-audit/checks/I4.py")
    79          self.i4 = sys.modules["verify_check_I4"]
    80  
    81      def snapshot(self):
    82          path = astra.evidence_snapshot(self.root)
    83          self.addCleanup(shutil.rmtree, path, True)
    84          return path
    85  
    86      def test_registered_asset_source_is_copied_and_authenticated_without_links(self):
    87          snapshot = self.snapshot()
    88          self.assertEqual((snapshot / "assets/INDEX.json").read_bytes(), (self.assets / "INDEX.json").read_bytes())
    89          self.assertFalse(any(p.is_symlink() or (p.is_file() and p.stat().st_nlink != 1) for p in snapshot.rglob("*")))
    90          _, files = self.i4._snapshot(self.root, snapshot)
    91          self.assertEqual(files["assets/INDEX.json"], sha256_file(self.assets / "INDEX.json"))
    92          (self.assets / "INDEX.json").write_text('{"assets":["changed"]}\n')
    93          with self.assertRaisesRegex(ValueError, "differs|changed"):
    94              self.i4._snapshot(self.root, snapshot)
    95  
    96      def test_an_asset_index_symlink_is_not_another_registered_source(self):
    97          index = self.assets / "INDEX.json"
    98          index.rename(self.assets / "elsewhere.json")
    99          index.symlink_to(self.assets / "elsewhere.json")
   100          with self.assertRaisesRegex(ValueError, "linked"):
   101              self.snapshot()
   102  
   103      def test_failed_snapshot_preflight_preserves_previous_verifier_results(self):
   104          score = self.put("08-audit/acceptance-01/score.json", "previous score\n")
   105          self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text())
   106          with mock.patch.object(astra, "evidence_snapshot", side_effect=ValueError("unusable source")):
   107              with self.assertRaisesRegex(ValueError, "unusable source"):
   108                  astra.run(self.root, say=lambda _: None)
   109          self.assertEqual(score.read_text(), "previous score\n")
   110  
   111  
   112  class DispositionFingerprintTests(RootCase):
   113      def copy_p11(self):
   114          for rel in (findings.RERUNS["P11"], "08-audit/reviews/P11R-fixes.md"):
   115              self.put(rel, (REAL_ROOT / rel).read_text())
   116  
   117      def compile(self):
   118          with mock.patch.object(findings, "PACKAGES", ["P11"]), mock.patch.object(findings, "TRACKED", {}):
   119              return findings.current(findings.compile_findings(self.root))
   120  
   121      def test_existing_paraphrased_dispositions_migrate_all_nineteen_findings(self):
   122          self.copy_p11()
   123          rows = self.compile()
   124          expected = [f"P11R-B{n}" for n in range(1, 4)] + [f"P11R-W{n}" for n in range(1, 17)]
   125          self.assertEqual({rid: rows[rid]["status"] for rid in expected}, dict.fromkeys(expected, "fixed"))
   126          self.assertTrue(all(rows[rid].get("fingerprint") for rid in expected))
   127  
   128      def test_migration_does_not_close_an_edited_or_renumbered_reviewer_finding(self):
   129          self.copy_p11()
   130          path = self.root / findings.RERUNS["P11"]
   131          path.write_text(path.read_text().replace("Review files are overwritten before", "Unrelated data is overwritten before"))
   132          self.assertEqual(self.compile()["P11R-B2"]["status"], "open")
   133  
   134      def test_migration_does_not_close_an_edited_disposition(self):
   135          self.copy_p11()
   136          path = self.root / "08-audit/reviews/P11R-fixes.md"
   137          path.write_text(path.read_text().replace("`review.write` overwrote", "A different operation overwrote"))
   138          self.assertEqual(self.compile()["P11R-B2"]["status"], "open")
   139  
   140      def test_explicit_reviewer_fingerprint_binds_a_paraphrase_and_rejects_another_cause(self):
   141          original = "a.py:10: Missing run lock"
   142          fingerprint = findings.finding_fingerprint("BLOCK", original)
   143          self.put("08-audit/reviews/P98-sol.md", f"header\ncodex\n- BLOCK {original}\n")
   144          path = self.put("08-audit/reviews/P98R-fixes.md",
   145                          "| # | Finding | Verdict | Fix | Fingerprint |\n"
   146                          f"| B1 | Concurrent acceptance runs race | FIXED | tested the lock | {fingerprint} |\n")
   147          with mock.patch.object(findings, "PACKAGES", ["P98"]), mock.patch.object(findings, "TRACKED", {}), \
   148                  mock.patch.object(findings, "RERUNS", {"P98": "08-audit/reviews/P98-sol.md"}):
   149              self.assertEqual(findings.current(findings.compile_findings(self.root))["P98R-B1"]["status"], "fixed")
   150              path.write_text(path.read_text().replace(fingerprint, "0" * 64))
   151              self.assertEqual(findings.current(findings.compile_findings(self.root))["P98R-B1"]["status"], "open")
   152  
   153  
   154  class SelectedDecisionTests(RootCase):
   155      def setUp(self):
     1  """Acceptance verifier regressions; all evidence writes use throwaway roots."""
     2  import json
     3  import shutil
     4  import sys
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  from unittest import mock
     9  
    10  from _lib.tests.helpers import REAL_ROOT
    11  from verify import astra, checklib, ctx as ctxmod, decisions, findings, index, runner
    12  from verify.tests.test_verify import decision_card
    13  
    14  
    15  class RootCase(unittest.TestCase):
    16      def setUp(self):
    17          tmp = tempfile.TemporaryDirectory(prefix="verify-review-test-")
    18          self.addCleanup(tmp.cleanup)
    19          self.root = Path(tmp.name).resolve()
    20  
    21      def put(self, rel, text="evidence\n"):
    22          path = self.root / rel
    23          path.parent.mkdir(parents=True, exist_ok=True)
    24          path.write_text(text, encoding="utf-8")
    25          return path
    26  
    27      def rubric(self):
    28          self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text(encoding="utf-8"))
    29  
    30  
    31  class FindingCauseTests(RootCase):
    32      def compile(self, bullets, fixes, *, rerun=False):
    33          source = "08-audit/reviews/P98-sol.md"
    34          self.put(source, "header\ncodex\n" + bullets + "\ntokens used\n1\n")
    35          self.put(f"08-audit/reviews/P98{'R' if rerun else ''}-fixes.md", fixes)
    36          with mock.patch.object(findings, "PACKAGES", ["P98"]), \
    37                  mock.patch.object(findings, "TRACKED", {}), \
    38                  mock.patch.object(findings, "RERUNS", {"P98": source} if rerun else {}):
    39              return findings.summary(findings.compile_findings(self.root))
    40  
    41      def test_a_spelling_fix_at_the_same_location_leaves_the_block_open(self):
    42          result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated",
    43                                "| B1 | a.py:10 spelling mistake | FIXED | corrected spelling and tested |\n")
    44          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    45  
    46      def test_a_location_without_a_cause_cannot_dispose_of_a_finding(self):
    47          result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated",
    48                                "| B1 | a.py:10 | FIXED | tested |\n")
    49          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    50  
    51      def test_each_cause_at_a_shared_location_needs_its_own_disposition(self):
    52          result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated\n"
    53                                "- BLOCK [a.py:10](a): missing run lock",
    54                                "| B1 | a.py:10 evidence is unauthenticated | FIXED | tested |\n")
    55          self.assertEqual(result["open_block"], ["P98-B-unaccounted-2"])
    56  
    57      def test_matching_cause_allows_markdown_and_path_prefixes(self):
    58          result = self.compile("- BLOCK [src/a.py:10](src/a.py#L10): **Missing run lock**.",
    59                                "| B2 | `a.py:10` missing run lock | FIXED | tested |\n")
    60          self.assertEqual(result["open_block"], [])
    61  
    62      def test_different_operators_in_the_cause_do_not_match(self):
    63          result = self.compile("- BLOCK [a.py:10](a): accepts count <= 0",
    64                                "| B1 | a.py:10 accepts count >= 0 | FIXED | tested |\n")
    65          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    66  
    67      def test_secondary_locations_remain_part_of_the_cause(self):
    68          result = self.compile("- BLOCK [a.py:10](a): trusts the result at b.py:20",
    69                                "| B1 | a.py:10 trusts the result at c.py:30 | FIXED | tested |\n")
    70          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    71  
    72      def test_a_locationless_disposition_is_ambiguous_between_identical_causes(self):
    73          result = self.compile("- BLOCK [a.py:10](a): missing run lock\n"
    74                                "- BLOCK [b.py:20](b): missing run lock",
    75                                "| B1 | missing run lock | FIXED | tested |\n")
    76          self.assertEqual(result["open_block"], ["P98-B-unaccounted-1", "P98-B-unaccounted-2"])
    77  
    78      def test_two_dispositions_for_one_finding_are_ambiguous(self):
    79          result = self.compile("- BLOCK [a.py:10](a): missing run lock",
    80                                "| B1 | a.py:10 missing run lock | FIXED | tested |\n"
    81                                "| B2 | a.py:10 missing run lock | FIXED | tested again |\n")
    82          self.assertIn("P98-B-unaccounted-1", result["open_block"])
    83  
    84      def test_a_rerun_block_cannot_be_closed_by_a_different_cause_at_the_same_location(self):
    85          result = self.compile("- BLOCK [a.py:10](a): missing run lock",
    86                                "| B1 | a.py:10 spelling mistake | FIXED | corrected spelling |\n", rerun=True)
    87          self.assertIn("P98R-B1", result["open_block"])
    88  
    89      def test_duplicate_rerun_dispositions_cannot_close_the_finding(self):
    90          result = self.compile("- BLOCK [a.py:10](a): missing run lock",
    91                                "| B1 | a.py:10 missing run lock | FIXED | tested |\n"
    92                                "| B1 | a.py:10 missing run lock | FIXED | tested again |\n", rerun=True)
    93          self.assertIn("P98R-B1", result["open_block"])
    94  
    95      def test_a_rerun_disposition_without_a_location_cannot_choose_between_identical_causes(self):
    96          result = self.compile("- BLOCK [a.py:10](a): missing run lock\n"
    97                                "- BLOCK [b.py:20](b): missing run lock",
    98                                "| B1 | missing run lock | FIXED | tested |\n", rerun=True)
    99          self.assertEqual(result["open_block"], ["P98R-B1", "P98R-B2"])
   100  
   101      def test_rerun_secondary_links_match_the_same_plain_text_cause(self):
   102          result = self.compile("- BLOCK [a.py:10](a): trusts the result at [b.py:20](b)",
   103                                "| B1 | a.py:10 trusts the result at b.py:20 | FIXED | tested |\n", rerun=True)
   104          self.assertEqual(result["open_block"], [])
   105  
   106      def test_a_complete_long_cause_can_be_disposed_of(self):
   107          cause = "missing run lock " + "during scoring " * 20
   108          result = self.compile(f"- BLOCK [a.py:10](a): {cause}",
   109                                f"| B1 | a.py:10 {cause} | FIXED | tested |\n")
   110          self.assertEqual(result["open_block"], [])
   111  
   112      def test_rerun_causes_differing_after_240_characters_do_not_match(self):
   113          prefix = "a.py:10 " + "during scoring " * 20
   114          result = self.compile(f"- BLOCK {prefix}missing run lock",
   115                                f"| B1 | {prefix}spelling mistake | FIXED | tested |\n", rerun=True)
   116          self.assertIn("P98R-B1", result["open_block"])
   117  
03-pipelines/verify/tests/test_acceptance_review.py:14:class RequiredTestEvidenceTests(fixtures.Tmp):
03-pipelines/verify/tests/test_acceptance_review.py:16:        report = f"=========================== short test summary info ============================\nPASSED {node}\n1 passed in 0.01s\n"
03-pipelines/verify/tests/test_acceptance_review.py:46:                  '=========================== short test summary info ============================\n'
03-pipelines/verify/tests/test_acceptance_review.py:56:class MissingPanelEvidenceTests(evidence.PanelRevisionTests):
03-pipelines/verify/tests/test_acceptance_review.py:76:class RoundDispositionTests(fixtures.Tmp):
03-pipelines/verify/tests/test_acceptance_review.py:79:    def compile(self, fixes):
03-pipelines/verify/tests/test_acceptance_review.py:84:            return findings.current(findings.compile_findings(self.root))
03-pipelines/verify/tests/test_acceptance_review.py:87:        rows = self.compile("| B1 | a.py:10: spelling mistake | FIXED | corrected spelling |\n")
03-pipelines/verify/tests/test_acceptance_review.py:92:        rows = self.compile(row + row)
03-pipelines/verify/tests/test_acceptance_review.py:96:        rows = self.compile(f"| B1 | {self.TITLE} | FIXED | authorization tested |\n")
03-pipelines/verify/tests/test_acceptance_review.py:101:        rows = self.compile("| # | Finding | Verdict | Fix | Fingerprint |\n"
03-pipelines/verify/tests/test_acceptance_review.py:104:        rows = self.compile("| # | Finding | Verdict | Fix | Fingerprint |\n"
03-pipelines/verify/tests/test_acceptance_review.py:108:    def test_rejected_or_removed_dispositions_cannot_reuse_a_previous_compiled_close(self):
03-pipelines/verify/tests/test_acceptance_review.py:110:        closed = self.compile(valid)
03-pipelines/verify/tests/test_acceptance_review.py:118:                    rows = findings.current(findings.compile_findings(self.root))
03-pipelines/verify/tests/test_acceptance_review.py:122:class EmbeddedDocumentTests(fixtures.Tmp):
03-pipelines/verify/tests/test_acceptance_review.py:136:class MaskedReviewTests(evidence.CodeReadTests):

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "ls 08-audit/checks/reviews; ls 08-audit/checks/reviews/transcripts; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 95; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def _check_transcript|def check_record|def check_core|def human|def sh|def all_of|def jsonl|def text' 03-pipelines/verify/codegate.py 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 50" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 836ms:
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
P11-sol.exit
P11-sol.md
audit-carbon-A.exit
audit-carbon-A.md
audit-carbon-B.exit
audit-carbon-B.md
audit-carbon-C.exit
audit-carbon-C.md
audit-carbon-D.exit
audit-carbon-D.md
audit-carbon-E.exit
audit-carbon-E.md
audit-carbon-FG.exit
audit-carbon-FG.md
audit-carbon-HGa.exit
audit-carbon-HGa.md
audit-carbon-HGb.exit
audit-carbon-HGb.md
audit-carbon-HI.exit
audit-carbon-HI.md
audit-carbon-JK.exit
audit-carbon-JK.md
audit-carbon-core-a.exit
audit-carbon-core-a.md
audit-carbon-core-b.exit
audit-carbon-core-b.md
audit-deepseek-A.exit
audit-deepseek-A.md
audit-deepseek-B.exit
audit-deepseek-B.md
audit-deepseek-C.exit
audit-deepseek-C.md
audit-deepseek-D.exit
audit-deepseek-D.md
audit-deepseek-E.exit
audit-deepseek-E.md
audit-deepseek-FG.exit
audit-deepseek-FG.md
audit-deepseek-HGa.exit
audit-deepseek-HGa.md
audit-deepseek-HGb.exit
audit-deepseek-HGb.md
audit-deepseek-HI.exit
audit-deepseek-HI.md
audit-deepseek-JK.exit
audit-deepseek-JK.md
audit-deepseek-core-a.exit
audit-deepseek-core-a.md
audit-deepseek-core-b.exit
audit-deepseek-core-b.md
audit-grok-A.exit
audit-grok-A.md
audit-grok-B.exit
audit-grok-B.md
audit-grok-C.exit
audit-grok-C.md
audit-grok-D.exit
audit-grok-D.md
audit-grok-E.exit
audit-grok-E.md
audit-grok-FG.exit
audit-grok-FG.md
audit-grok-HGa.exit
audit-grok-HGa.md
audit-grok-HGb.exit
audit-grok-HGb.md
audit-grok-HI.exit
audit-grok-HI.md
audit-grok-JK.exit
audit-grok-JK.md
audit-grok-core-a.exit
audit-grok-core-a.md
audit-grok-core-b.exit
audit-grok-core-b.md
confirm-A.exit
confirm-A.md
confirm-B.exit
confirm-B.md
confirm-C.exit
confirm-C.md
confirm-D.exit
confirm-D.md
confirm-E.exit
confirm-E.md
confirm-FG.exit
confirm-FG.md
confirm-HGb.exit
confirm-HGb.md
confirm-HI.exit
confirm-HI.md
confirm-core.exit
confirm-core.md
core-t1.exit
core-t1.md
core-t2.exit
core-t2.md
core-t3.exit
core-t3.md
core-t4.exit
core-t4.md
core-t5.exit
core-t5.md
core-t6.exit
core-t6.md
core-t7.exit
core-t7.md
core-t8.exit
core-t8.md
core-t9.exit
core-t9.md
r2-A.exit
r2-A.md
r2-B.exit
r2-B.md
r2-C.exit
r2-C.md
r2-D.exit
r2-D.md
r2-E.exit
r2-E.md
r2-FG.exit
r2-FG.md
r2-HGa.exit
r2-HGa.md
r2-HGb.exit
r2-HGb.md
r2-HI.exit
r2-HI.md
r3-HI.exit
r3-HI.md
r4-I.exit
r4-I.md
round1-A.exit
round1-A.md
round1-B.exit
round1-B.md
round1-C.exit
round1-C.md
round1-D.exit
round1-D.md
round1-E.exit
round1-E.md
round1-FG.exit
round1-FG.md
round1-HGa.exit
round1-HGa.md
round1-HGb.exit
round1-HGb.md
round1-HI.exit
round1-HI.md
round1-JK.exit
round1-JK.md
round1-core-a.exit
round1-core-a.md
round1-core-b.exit
round1-core-b.md
s1-A1.exit
s1-A1.md
s1-A2.exit
s1-A2.md
s1-A3.exit
s1-A3.md
s1-A4.exit
s1-A4.md
s1-B1.exit
s1-B1.md
s1-B2.exit
s1-B2.md
s1-B3.exit
s1-B3.md
s1-B4.exit
s1-B4.md
s1-B5.exit
s1-B5.md
s1-C1.exit
s1-C1.md
s1-C2.exit
s1-C2.md
s1-C3.exit
s1-C3.md
s1-C4.exit
s1-C4.md
s1-D1.exit
s1-D1.md
s1-D2.exit
s1-D2.md
s1-D3.exit
s1-D3.md
s1-D4.exit
s1-D4.md
s1-D5.exit
s1-D5.md
s1-D6.exit
s1-D6.md
s1-D7.exit
s1-D7.md
s1-D8.exit
s1-D8.md
s1-E1.exit
s1-E1.md
s1-E2.exit
s1-E2.md
s1-E3.exit
s1-E3.md
s1-E4.exit
s1-E4.md
s1-F1.exit
s1-F1.md
s1-F2.exit
s1-F2.md
s1-G1.exit
s1-G1.md
s1-G2.exit
s1-G2.md
s1-H1.exit
s1-H1.md
s1-H2.exit
s1-H2.md
s1-HG1.exit
s1-HG1.md
s1-HG2.exit
s1-HG2.md
s1-HG3.exit
s1-HG3.md
s1-HG4.exit
s1-HG4.md
s1-HG5.exit
s1-HG5.md
s1-HG6.exit
s1-HG6.md
s1-HG7.exit
s1-HG7.md
s1-HG8.exit
s1-HG8.md
s1-HG9.exit
s1-HG9.md
s1-I1.exit
s1-I1.md
s1-I2.exit
s1-I2.md
s1-I3.exit
s1-I3.md
s1-I4.exit
s1-I4.md
s1-J1.exit
s1-J1.md
s1-K1.exit
s1-K1.md
s1-core.exit
s1-core.md
t1-A1.exit
t1-A1.md
t1-A2.exit
t1-A2.md
t1-A3.exit
t1-A3.md
t1-A4.exit
t1-A4.md
t1-B1.exit
t1-B1.md
t1-B2.exit
t1-B2.md
t1-B3.exit
t1-B3.md
t1-B4.exit
t1-B4.md
t1-B5.exit
t1-B5.md
t1-C1.exit
t1-C1.md
t1-C2.exit
t1-C2.md
t1-C3.exit
t1-C3.md
t1-C4.exit
t1-C4.md
t1-D1.exit
t1-D1.md
t1-D2.exit
t1-D2.md
t1-D3.exit
t1-D3.md
t1-D4.exit
t1-D4.md
t1-D5.exit
t1-D5.md
t1-D6.exit
t1-D6.md
t1-D7.exit
t1-D7.md
t1-D8.exit
t1-D8.md
t1-E1.exit
t1-E1.md
t1-E2.exit
t1-E2.md
t1-E3.exit
t1-E3.md
t1-E4.exit
t1-E4.md
t1-F1.exit
t1-F1.md
t1-F2.exit
t1-F2.md
t1-G1.exit
t1-G1.md
t1-G2.exit
t1-G2.md
t1-H1.exit
t1-H1.md
t1-H2.exit
t1-H2.md
t1-HG1.exit
t1-HG1.md
t1-HG2.exit
t1-HG2.md
t1-HG3.exit
t1-HG3.md
t1-HG4.exit
t1-HG4.md
t1-HG5.exit
t1-HG5.md
t1-HG6.exit
t1-HG6.md
t1-HG7.exit
t1-HG7.md
t1-HG8.exit
t1-HG8.md
t1-HG9.exit
t1-HG9.md
t1-I1.exit
t1-I1.md
t1-I2.exit
t1-I2.md
t1-I3.exit
t1-I3.md
t1-I4.exit
t1-I4.md
t1-J1.exit
t1-J1.md
t1-K1.exit
t1-K1.md
t10-A2.exit
t10-A2.md
t10-A4.exit
t10-A4.md
t10-C1.exit
t10-C1.md
t10-C2.exit
t10-C2.md
t10-J1.exit
t10-J1.md
t11-A4.exit
t11-A4.md
t11-C2.exit
t11-C2.md
t11-J1.exit
t11-J1.md
t12-A4.md
t12-C2.exit
t12-C2.md
t12-J1.exit
t12-J1.md
t13-C2.exit
t13-C2.md
t13-J1.exit
t13-J1.md
t14-C2.exit
t14-C2.md
t2-A1.exit
t2-A1.md
t2-A2.exit
t2-A2.md
t2-A3.exit
t2-A3.md
t2-A4.exit
t2-A4.md
t2-B1.exit
t2-B1.md
t2-B2.exit
t2-B2.md
t2-B3.exit
t2-B3.md
t2-B5.exit
t2-B5.md
t2-C1.exit
t2-C1.md
t2-C2.exit
t2-C2.md
t2-C3.exit
t2-C3.md
t2-C4.exit
t2-C4.md
t2-D1.exit
t2-D1.md
t2-D2.exit
t2-D2.md
t2-D3.exit
t2-D3.md
t2-D4.exit
t2-D4.md
t2-D5.exit
t2-D5.md
t2-D6.exit
t2-D6.md
t2-D7.exit
t2-D7.md
t2-D8.exit
t2-D8.md
t2-E1.exit
t2-E1.md
t2-E2.exit
t2-E2.md
t2-E3.exit
t2-E3.md
t2-E4.exit
t2-E4.md
t2-F1.exit
t2-F1.md
t2-F2.exit
t2-F2.md
t2-G1.exit
t2-G1.md
t2-G2.exit
t2-G2.md
t2-H1.exit
t2-H1.md
t2-H2.exit
t2-H2.md
t2-HG1.exit
t2-HG1.md
t2-HG3.exit
t2-HG3.md
t2-HG4.exit
t2-HG4.md
t2-HG5.exit
t2-HG5.md
t2-HG6.exit
t2-HG6.md
t2-HG7.exit
t2-HG7.md
t2-HG8.exit
t2-HG8.md
t2-HG9.exit
t2-HG9.md
t2-I1.exit
t2-I1.md
t2-I2.exit
t2-I2.md
t2-I3.exit
t2-I3.md
t2-I4.exit
t2-I4.md
t2-J1.exit
t2-J1.md
t2-K1.exit
t2-K1.md
t3-A1.exit
t3-A1.md
t3-A2.exit
t3-A2.md
t3-A3.exit
t3-A3.md
t3-A4.exit
t3-A4.md
t3-B1.exit
t3-B1.md
t3-B3.exit
t3-B3.md
t3-B5.exit
t3-B5.md
t3-C1.exit
t3-C1.md
t3-C2.exit
t3-C2.md
t3-C3.exit
t3-C3.md
t3-C4.exit
t3-C4.md
t3-D1.exit
t3-D1.md
t3-D2.exit
t3-D2.md
t3-D3.exit
t3-D3.md
t3-D4.exit
t3-D4.md
t3-D5.exit
t3-D5.md
t3-D6.exit
t3-D6.md
t3-D7.exit
t3-D7.md
t3-D8.exit
t3-D8.md
t3-E1.exit
t3-E1.md
t3-E2.exit
t3-E2.md
t3-E3.exit
t3-E3.md
t3-E4.exit
t3-E4.md
t3-F1.exit
t3-F1.md
t3-F2.exit
t3-F2.md
t3-G1.exit
t3-G1.md
t3-G2.exit
t3-G2.md
t3-H1.exit
t3-H1.md
t3-H2.exit
t3-H2.md
t3-HG1.exit
t3-HG1.md
t3-HG3.exit
t3-HG3.md
t3-HG4.exit
t3-HG4.md
t3-HG5.exit
t3-HG5.md
t3-HG6.exit
t3-HG6.md
t3-HG7.exit
t3-HG7.md
t3-HG8.exit
t3-HG8.md
t3-HG9.exit
t3-HG9.md
t3-I1.exit
t3-I1.md
t3-I2.exit
t3-I2.md
t3-I3.exit
t3-I3.md
t3-I4.exit
t3-I4.md
t3-J1.exit
t3-J1.md
t3-K1.exit
t3-K1.md
t4-A1.exit
t4-A1.md
t4-A2.exit
t4-A2.md
t4-A3.exit
t4-A3.md
t4-A4.exit
t4-A4.md
t4-B1.exit
t4-B1.md
t4-B3.exit
t4-B3.md
t4-B5.exit
t4-B5.md
t4-C1.exit
t4-C1.md
t4-C2.exit
t4-C2.md
t4-C3.exit
t4-C3.md
t4-C4.exit
t4-C4.md
t4-D1.exit
t4-D1.md
t4-D2.exit
t4-D2.md
t4-D3.exit
t4-D3.md
t4-D4.exit
t4-D4.md
t4-D5.exit
t4-D5.md
t4-D6.exit
t4-D6.md
t4-D7.exit
t4-D7.md
t4-D8.exit
t4-D8.md
t4-E1.exit
t4-E1.md
t4-E2.exit
t4-E2.md
t4-E3.exit
t4-E3.md
t4-E4.exit
t4-E4.md
t4-F1.exit
t4-F1.md
t4-F2.exit
t4-F2.md
t4-G1.exit
t4-G1.md
t4-G2.exit
t4-G2.md
t4-H1.exit
t4-H1.md
t4-H2.exit
t4-H2.md
t4-HG1.exit
t4-HG1.md
t4-HG3.exit
t4-HG3.md
t4-HG4.exit
t4-HG4.md
t4-HG5.exit
t4-HG5.md
t4-HG6.exit
t4-HG6.md
t4-HG7.exit
t4-HG7.md
t4-HG8.exit
t4-HG8.md
t4-HG9.exit
t4-HG9.md
t4-I1.exit
t4-I1.md
t4-I2.exit
t4-I2.md
t4-I4.exit
t4-I4.md
t4-J1.exit
t4-J1.md
t4-K1.exit
t4-K1.md
t5-A1.exit
t5-A1.md
t5-A2.exit
t5-A2.md
t5-A3.exit
t5-A3.md
t5-A4.exit
t5-A4.md
t5-B1.exit
t5-B1.md
t5-B3.exit
t5-B3.md
t5-B5.exit
t5-B5.md
t5-C1.exit
t5-C1.md
t5-C2.exit
t5-C2.md
t5-C3.exit
t5-C3.md
t5-D2.exit
t5-D2.md
t5-D3.exit
t5-D3.md
t5-D4.exit
t5-D4.md
t5-D5.exit
t5-D5.md
t5-D6.exit
t5-D6.md
t5-D7.exit
t5-D7.md
t5-D8.exit
t5-D8.md
t5-E1.exit
t5-E1.md
t5-E2.exit
t5-E2.md
t5-E3.exit
t5-E3.md
t5-E4.exit
t5-E4.md
t5-F1.exit
t5-F1.md
t5-F2.exit
t5-F2.md
t5-G1.exit
t5-G1.md
t5-G2.exit
t5-G2.md
t5-H1.exit
t5-H1.md
t5-H2.exit
t5-H2.md
t5-HG1.exit
t5-HG1.md
t5-HG3.exit
t5-HG3.md
t5-HG4.exit
t5-HG4.md
t5-HG5.exit
t5-HG5.md
t5-HG6.exit
t5-HG6.md
t5-HG7.exit
t5-HG7.md
t5-HG8.exit
t5-HG8.md
t5-HG9.exit
t5-HG9.md
t5-I1.exit
t5-I1.md
t5-I2.exit
t5-I2.md
t5-I4.exit
t5-I4.md
t5-J1.exit
t5-J1.md
t5-K1.exit
t5-K1.md
t6-A2.exit
t6-A2.md
t6-A3.exit
t6-A3.md
t6-A4.exit
t6-A4.md
t6-B1.exit
t6-B1.md
t6-B3.exit
t6-B3.md
t6-C1.exit
t6-C1.md
t6-C2.exit
t6-C2.md
t6-C3.exit
t6-C3.md
t6-D2.exit
t6-D2.md
t6-D3.exit
t6-D3.md
t6-D5.exit
t6-D5.md
t6-D6.exit
t6-D6.md
t6-E1.exit
t6-E1.md
t6-E2.exit
t6-E2.md
t6-E3.exit
t6-E3.md
t6-F1.exit
t6-F1.md
t6-G1.exit
t6-G1.md
t6-G2.exit
t6-G2.md
t6-H1.exit
t6-H1.md
t6-H2.exit
t6-H2.md
t6-HG1.exit
t6-HG1.md
t6-HG3.exit
t6-HG3.md
t6-HG4.exit
t6-HG4.md
t6-HG5.exit
t6-HG5.md
t6-HG6.exit
t6-HG6.md
t6-HG7.exit
t6-HG7.md
t6-HG8.exit
t6-HG8.md
t6-HG9.exit
t6-HG9.md
t6-I2.exit
t6-I2.md
t6-I4.exit
t6-I4.md
t6-J1.exit
t6-J1.md
t6-K1.exit
t6-K1.md
t7-A2.exit
t7-A2.md
t7-A3.exit
t7-A3.md
t7-A4.exit
t7-A4.md
t7-B1.exit
t7-B1.md
t7-B3.exit
t7-B3.md
t7-C1.exit
t7-C1.md
t7-C2.exit
t7-C2.md
t7-C3.exit
t7-C3.md
t7-D2.exit
t7-D2.md
t7-D3.exit
t7-D3.md
t7-E1.exit
t7-E1.md
t7-E2.exit
t7-E2.md
t7-E3.exit
t7-E3.md
t7-F1.exit
t7-F1.md
t7-G1.exit
t7-G1.md
t7-G2.exit
t7-G2.md
t7-H1.exit
t7-H1.md
t7-H2.exit
t7-H2.md
t7-HG1.exit
t7-HG1.md
t7-HG4.exit
t7-HG4.md
t7-HG5.exit
t7-HG5.md
t7-HG7.exit
t7-HG7.md
t7-HG9.exit
t7-HG9.md
t7-I2.exit
t7-I2.md
t7-J1.exit
t7-J1.md
t8-A2.exit
t8-A2.md
t8-A4.exit
t8-A4.md
t8-B3.md
t8-C1.exit
t8-C1.md
t8-C2.exit
t8-C2.md
t8-C3.exit
t8-C3.md
t8-D2.exit
t8-D2.md
t8-D3.exit
t8-D3.md
t8-F1.exit
t8-F1.md
t8-G1.exit
t8-G1.md
t8-G2.exit
t8-G2.md
t8-H2.exit
t8-H2.md
t8-HG1.exit
t8-HG1.md
t8-HG9.exit
t8-HG9.md
t8-J1.exit
t8-J1.md
t9-A2.exit
t9-A2.md
t9-A4.exit
t9-A4.md
t9-C1.exit
t9-C1.md
t9-C2.exit
t9-C2.md
t9-D3.exit
t9-D3.md
t9-F1.exit
t9-F1.md
t9-HG9.md
t9-J1.exit
t9-J1.md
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
03-pipelines/verify/codegate.py:422:def _check_transcript(root: Path, rec: dict, need_token: str | None, field: str = "transcript", *,
03-pipelines/verify/codegate.py:470:def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
03-pipelines/verify/codegate.py:505:def check_core(root: Path) -> Verdict:
03-pipelines/verify/ctx.py:183:    def sha(self, rel: str | Path) -> str | None:
03-pipelines/verify/ctx.py:202:    def text(self, rel: str | Path, default: str = "") -> str:
03-pipelines/verify/ctx.py:209:    def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
03-pipelines/verify/ctx.py:265:    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
03-pipelines/verify/ctx.py:324:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
03-pipelines/verify/checklib.py:189:def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/codegate.py 410 550; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 189 215; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/findings.py 463 520; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 179 235; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 986ms:
   410          requested = _review_files(prompt)
   411          if not requested or not set(covered_files) <= set(requested):
   412              return False, "the stored prompt is not the canonical CODE review request for every covered file"
   413          for rel in requested:
   414              try:
   415                  count = len((Path(root) / rel).read_bytes().decode("utf-8").splitlines(keepends=True))
   416              except (OSError, UnicodeError):
   417                  return False, "a covered source file cannot be read"
   418              if reads.get(rel) != (set(range(count)) if count else {-1}):
   419                  return False, f"no completed stored source read of {rel} (use canonical cat, sed or masked reader in non-login /bin/sh)"
   420      return True, "session authenticated"
   421  
   422  def _check_transcript(root: Path, rec: dict, need_token: str | None, field: str = "transcript", *,
   423                        covered_files: list[str] | None = None) -> tuple[bool, str]:
   424      tp = _transcript_path(root, rec, field)
   425      if tp is None or not tp.is_file():
   426          return False, "no Sol transcript on file inside the repo"
   427      if sha256_file(tp) != rec.get(f"{field}_sha256"):
   428          return False, "the Sol transcript changed after the record was made"
   429      ex = tp.with_suffix(".exit")
   430      try:
   431          code = ex.read_text(encoding="utf-8").strip()
   432      except OSError:
   433          code = None
   434      if code != "0":
   435          return False, f"the Sol review did not finish with exit 0 (exit file: {code if code is not None else 'missing'})"
   436      txt = tp.read_text(encoding="utf-8", errors="replace")
   437      head = txt[:4000]
   438      if f"model: {SOL_MODEL}" not in head:
   439          return False, f"the transcript header is not a {SOL_MODEL} session"
   440      if "sandbox: read-only" not in head:
   441          return False, "the transcript is not from a read-only review session"
   442      if covered_files is None and need_token is not None:
   443          rel, sep, digest = need_token.rpartition("@")
   444          if sep and re.fullmatch(r"[0-9a-f]{16}", digest) and (Path(root) / rel).is_file():
   445              covered_files = [rel]
   446      ok, why = _authenticate_session(txt, root, covered_files=covered_files)
   447      if not ok:
   448          return False, why
   449      if need_token is not None:
   450          fin = _final(txt)
   451          if not fin or need_token not in fin:
   452              return False, "Sol's final message does not name these exact bytes"
   453          if _FINDING_LINE.search(fin):
   454              return False, "Sol's final message lists BLOCK or WARN findings: the record cannot be clean"
   455          last = [ln.strip() for ln in txt.splitlines() if ln.strip()][-1:] or [""]
   456          if last[0] != "VERDICT: CLEAN":
   457              return False, f"the transcript does not end with `VERDICT: CLEAN` (last line {last[0][:40]!r})"
   458      return True, "transcript ok"
   459  
   460  
   461  def _names_file(root: Path, rec: dict, rels: list[str]) -> bool:
   462      """Sol's own output (below the prompt echo) names at least one of these files: the review covered it."""
   463      tp = _transcript_path(root, rec)
   464      txt = tp.read_text(encoding="utf-8", errors="replace") if tp and tp.is_file() else ""
   465      i = txt.find("\ncodex\n")
   466      out = txt[i:] if i >= 0 else ""
   467      return any(re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", out) for n in _names(rels))
   468  
   469  
   470  def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
   471      """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   472      root = Path(root)
   473      f = root / rel_file
   474      if not f.is_file():
   475          return Verdict(False, f"{rel_file} does not exist")
   476      rec = _load(root / REVIEWS / f"{rid}.json")
   477      if rec is None:
   478          return Verdict(False, f"no Sol review record for {rid}")
   479      sha = sha256_file(f)
   480      if rec.get("sha256") != sha:
   481          return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   482      if rec.get("path") != rel_file:
   483          return Verdict(False, "the record names a different file", rec)
   484      verdict = rec.get("verdict")
   485      if verdict == "clean":
   486          ok, why = _check_transcript(root, rec, token(rel_file, sha), covered_files=[rel_file])
   487      elif verdict == "fixed-after-escalation":
   488          ok, why = _check_transcript(root, rec, None)
   489          if ok:
   490              ok, why = _check_transcript(root, rec, token(rel_file, sha), "confirm_transcript", covered_files=[rel_file])
   491              why = f"confirmation review of the final bytes: {why}" if not ok else why
   492          if ok and not _names_file(root, rec, [rel_file]):
   493              ok, why = False, f"the Sol transcript never names {rel_file}: it did not review this file"
   494          if ok:
   495              ids = rec.get("closed_findings") or []
   496              if not ids:
   497                  ok, why = False, "fixed-after-escalation record lists no findings"
   498              else:
   499                  ok, why = _closed(root, ids, [rel_file])
   500      else:
   501          ok, why = False, f"unknown verdict {verdict!r}"
   502      return Verdict(ok, why, rec)
   503  
   504  
   505  def check_core(root: Path) -> Verdict:
   506      root = Path(root)
   507      rec = _load(root / REVIEWS / "_core.json")
   508      if rec is None:
   509          return Verdict(False, "no Sol review record for the verifier core")
   510      now, files = core_sha(root)
   511      if rec.get("core_sha256") != now:
   512          changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
   513          return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
   514      verdict = rec.get("verdict")
   515      toks = [token(k, v) for k, v in files.items()]
   516  
   517      def names_all(field: str) -> tuple[bool, str]:
   518          ok, why = _check_transcript(root, rec, toks[0] if toks else "", field, covered_files=list(files))
   519          if ok:
   520              tp = _transcript_path(root, rec, field)
   521              text = _final(tp.read_text(encoding="utf-8", errors="replace"))     # Sol's final message only
   522              missing = [t for t in toks if t not in text]
   523              if missing:
   524                  ok, why = False, f"Sol's final message does not name these exact bytes: {missing[:3]}"
   525          return ok, why
   526  
   527      if verdict == "clean":
   528          ok, why = names_all("transcript")
   529      elif verdict == "fixed-after-escalation":
   530          members = list(files)
   531          ok, why = _check_transcript(root, rec, None)
   532          if ok:
   533              ok, why = names_all("confirm_transcript")
   534              why = f"confirmation review of the final bytes: {why}" if not ok else why
   535          if ok and not _names_file(root, rec, members):
   536              ok, why = False, "the Sol transcript names no verifier core file"
   537          if ok:
   538              ids = rec.get("closed_findings") or []
   539              ok, why = (_closed(root, ids, members) if ids else (False, "fixed-after-escalation record lists no findings"))
   540      else:
   541          ok, why = False, f"unknown verdict {verdict!r}"
   542      return Verdict(ok, why, rec)
   543  
   544  
   545  def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
   546                   closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "",
   547                   confirm_transcript_rel: str | None = None) -> Path:
   548      from _lib.atomic import atomic_write_json
   549      root = Path(root)
   550      sha = sha256_file(root / rel_file)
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
   463  def current(rows: list[dict]) -> dict[str, dict]:
   464      """id -> latest row (a later row for the same id supersedes an earlier one)."""
   465      cur: dict[str, dict] = {}
   466      for r in rows:
   467          if r.get("kind") != "review" and r.get("id"):
   468              cur[r["id"]] = r
   469      return cur
   470  
   471  
   472  def summary(rows: list[dict]) -> dict:
   473      cur = list(current(rows).values())
   474      by = {}
   475      for sev in ("BLOCK", "WARN", "NIT"):
   476          by[sev] = {s: sum(1 for r in cur if r.get("severity") == sev and r.get("status") == s)
   477                     for s in ("fixed", "false", "tracked", "partial", "open", "closed-after-escalation")}
   478      reviews = [r for r in rows if r.get("kind") == "review"]
   479      return {"findings": len(cur), "by_severity": by,
   480              "open_block": [r["id"] for r in cur if r.get("severity") == "BLOCK"
   481                             and r.get("status") not in ("fixed", "false", "tracked", "closed-after-escalation")],
   482              "tracked_block": [r["id"] for r in cur if r.get("severity") == "BLOCK" and r.get("status") == "tracked"],
   483              "reviews": len(reviews), "reviews_incomplete": [r["package"] for r in reviews if not r.get("complete")],
   484              "reviews_unbound": [r["package"] for r in reviews if not r.get("source_bound")]}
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '\"id\":\"P11R|\"package\":\".*HG|_compile|_supplemental|HG9' 08-audit/findings.jsonl 03-pipelines/verify/tests/test_meta_refresh.py 03-pipelines/verify/tests/test_acceptance_core.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 130 179; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/runner.py 80 155" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 484ms:
08-audit/findings.jsonl:69:{"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:114:{"fix":"New `stills/procs.py`: `run` uses `envsafe.tool_env()`, `clean_run` uses `envsafe.clean_env` with only the named keep list and returns the real sanitation report. Every subprocess in stills (ffmpeg, ffprobe, curl, tesseract, agent-browser, higgsfield, jev-decide) goes through it; callers may not pas","id":"P07-B3","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:115:{"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fix
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:134:{"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdi
08-audit/findings.jsonl:135:{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
08-audit/findings.jsonl:175:{"fix":"","id":"P11R-B1","package":"P11","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"measure/cli.py:13]: The scheduler invokes `measure run --due` and `learn weekly`; both CLIs reject these commands with exit 2. The scheduler test stops at the earlier cut failure, masking these P11 failures. Fix: implement the scheduled com","verdict":"reru
08-audit/findings.jsonl:176:{"fix":"","id":"P11R-B2","package":"P11","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:279]: Review files are overwritten before checking whether the week was decided. A probe rewrote the approved content while returning the existing decision IDs. Fix: check decisions before writing and preserve approved bytes","verdict":"reru
08-audit/findings.jsonl:177:{"fix":"","id":"P11R-B3","package":"P11","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:176]: Spot checking validates Monday views only and ignores `dashboard.json` values. With a clean positive control, changing Monday lifts to `99.99` or a JSON value to `999` still passed. Fix: compare every reported figur","verdict":"reru
08-audit/findings.jsonl:178:{"fix":"","id":"P11R-W1","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:188]: Totals count readings rather than unique post snapshots. An agreeing second source increased Instagram views from 76,342 to 84,219 without adding a post. Fix: select one reconciled value per post, window and metric ","verdict":"rerun
08-audit/findings.jsonl:179:{"fix":"","id":"P11R-W2","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/join.py:65]: Only the first reading supplies metrics. A later nonconflicting reading containing a previously missing hold value leaves hold unavailable. Fix: reconcile complementary readings per metric while retaining provenance and d","verdict":"rerun
08-audit/findings.jsonl:180:{"fix":"","id":"P11R-W3","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/lift.py:51]: Comparable posts are sorted by timestamp text rather than UTC time. Mixed offsets produced lift 1.308 instead of 1.545, changing the winner classification; the SQL recomputation repeats this error. Fix: sort both paths by","verdict":"rerun
08-audit/findings.jsonl:181:{"fix":"","id":"P11R-W4","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:140]: Weekly winners and losers include the entire post history. Advancing the clock two weeks returned identical winners; all rehearsal posts predate the reported week. Fix: define the weekly reporting cohort separately fro","verdict":"rerun
08-audit/findings.jsonl:182:{"fix":"","id":"P11R-W5","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/calibrate.py:43]: Calibration averages judges together, contrary to SPEC §5’s per-judge correlation. Opposing judges collapsed into an undefined panel correlation, concealing the negatively correlated judge. Fix: calculate each judge’","verdict":"rerun
08-audit/findings.jsonl:183:{"fix":"","id":"P11R-W6","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:149]: Each review designs a fresh experiment without reading previous experiments or results. Stop rules remain prose and previous changes are never revisited. Fix: report the existing experiment’s progress/result against it","verdict":"rerun
08-audit/findings.jsonl:184:{"fix":"","id":"P11R-W7","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:132]: The checker bypasses business-export validation. Invalid JSON raises `JSONDecodeError`, a JSON list raises `AttributeError`, and rejected negative values become mismatches instead of unavailable values. Fix: apply t","verdict":"rerun
08-audit/findings.jsonl:185:{"fix":"","id":"P11R-W8","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:221]: Export staleness and validation problems are omitted from the rendered business tiles. Collection also ignores its supplied clock when loading the export. Fix: pass `now` to the loader and display stale/error reason","verdict":"rerun
08-audit/findings.jsonl:186:{"fix":"","id":"P11R-W9","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:152]: With no citation observations, the headline reports `0` cited prompts while individual engines correctly report unavailable. Fix: make the headline unavailable until observations exist, with coverage shown separatel","verdict":"rerun
08-audit/findings.jsonl:187:{"fix":"","id":"P11R-W10","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"measure/store.py:193]: A naive publication timestamp still crashes snapshots, joins and window closing. Such timestamps pass the shared schema; only ingestion handles them safely. Fix: validate publication times before window processing and","verdict":"reru
08-audit/findings.jsonl:188:{"fix":"","id":"P11R-W11","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"measure/parsers.py:247]: Valid JSON with an invalid outer shape is not handled. JSON `null` crashes all three JSON parsers with `TypeError`. Fix: validate root and collection types before iteration and return structured parse errors.","verdict":"rerun findi
08-audit/findings.jsonl:189:{"fix":"","id":"P11R-W12","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/verify.py:85]: H2 requires positive winner and loser counts, proposed experiments and an untuned calibration unconditionally. Valid empty weeks, running experiments and successful calibration at 30 posts therefore fail. Fix: separate ","verdict":"reru
08-audit/findings.jsonl:190:{"fix":"","id":"P11R-W13","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:59]: SQL lift and Monday-view checks always query rehearsal tables, including for documented live builds. Fix: select the cohort from the report and use the corresponding tables consistently.","verdict":"rerun finding, no fix recorded"}
08-audit/findings.jsonl:191:{"fix":"","id":"P11R-W14","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/cli.py:142]: Rights always identify rehearsal inputs, even for live builds, and the manifest registers no input hashes. Changes to source data cannot invalidate the manifest. Fix: register the actual input files and hashes, including ","verdict":"reru
08-audit/findings.jsonl:192:{"fix":"","id":"P11R-W15","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"manifest.json:8]: The bundle retains `h2_cmd_ok: true`, but its current spot check fails (`prod_assets`: page 2, SQL 4), and `spotcheck.json` no longer matches its manifest hash. Fix: regenerate the complete evidence bundle together and ver","verdict":"reru
08-audit/findings.jsonl:193:{"fix":"","id":"P11R-W16","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:174]: Markdown escaping handles pipes and newlines but preserves raw HTML; shared-field and proposal text is also interpolated directly. Fix: escape HTML and active Markdown syntax in all untrusted values, with hostile-text ","verdict":"reru
08-audit/findings.jsonl:194:{"fix":"`measure/cli.py` gained `run --due` (closes due windows, reads, ingests). The week job in `ops/jobs.py` now runs `learn build` (a command that exists). The per-day cut step takes `{day}`; the brief job has a calendar quiet check. `ops/PIPELINE.md` updated","id":"P11R-B1","package":"P11R","severity":"BLOCK","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"The scheduler ru
08-audit/findings.jsonl:195:{"fix":"`learn/review.py write()`: if a person decided the week and the content hash is unchanged, nothing is written (`written: False`). If it changed, the new review goes to `monday.<sha8>.md` and `review.facts.<sha8>.json` with a new undecided row (`data.new_version_of_decided_review`); the decided bytes","id":"P11R-B2","package":"P11R","severity":"BLOCK","source":"08-audit/reviews/P11R-fixes.m
08-audit/findings.jsonl:196:{"fix":"`learn/spotcheck.py` rewritten: every dashboard figure is compared across `dashboard.json` (id, value, display, kind), the page and its SQL; page figures missing from the JSON are flagged; Monday heading counts, views, hold and watch lifts and the facts lifts and classes are recomputed from SQLite, ","id":"P11R-B3","package":"P11R","severity":"BLOCK","source":"08-audit/reviews/P11R-fixes.m
08-audit/findings.jsonl:197:{"fix":"`learn/dashboard.py` and `spotcheck.py`: one reconciled value per post (MAX over agreeing rows of a window), then SUM; the SQL on each figure says so","id":"P11R-W1","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Totals counted readings, not post snapshots: an agreeing second source raised Instagram views from 76,342 to 84,219","verdi
08-audit/findings.jsonl:198:{"fix":"`learn/join.py`: first non-null per metric across rows, provenance kept, disputes still unavailable","id":"P11R-W2","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Only the first reading supplied metrics; a later non-conflicting reading with a missing hold stayed unavailable","verdict":"Real"}
08-audit/findings.jsonl:199:{"fix":"`learn/lift.py` sorts prior posts by `(parsed UTC datetime, id)`; `spotcheck.sql_lifts` orders by UTC datetime too","id":"P11R-W3","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Comparable posts sorted by timestamp text, not UTC time (lift 1.308 instead of 1.545)","verdict":"Real"}
08-audit/findings.jsonl:200:{"fix":"`learn/review.py cohort()`: live = posts whose 7d read arrived in the 7 days before `now`; rehearsal = the labelled replay set. Winners, losers, mixed, no-call and no-lift are filtered to it; the older posts stay as the baseline; `facts[\"cohort\"]` states the basis","id":"P11R-W4","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Weekly
08-audit/findings.jsonl:201:{"fix":"`learn/calibrate.py`: `status` returns `by_judge` (pairs, needed, rho, tuned, line); each judge is \"not tuned\" under 30 of its own eligible posts; Monday shows a line per judge","id":"P11R-W5","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Calibration averaged the judges, hiding a negatively correlated judge","verdict":"Real"}
08-audit/findings.jsonl:202:{"fix":"`learn/experiments.py`: `running`, `as_facts`, `progress`, `progress_all` count a running experiment against its stop rule (6 posts per arm, end date, an arm at lift 0.6 or below on its first 3 posts); the review reports earlier experiments and keeps a running one instead of proposing a new one","id":"P11R-W6","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","st
08-audit/findings.jsonl:203:{"fix":"`spotcheck.py` uses `business.load` (the validated contract) for business figures","id":"P11R-W7","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"The spot check bypassed the business-export contract (JSON error, list, negative values crashed or mismatched)","verdict":"Real"}
08-audit/findings.jsonl:204:{"fix":"`dashboard.py`: `business.load(root, now)`; tiles show STALE and a per-field reason; an \"Export problems\" paragraph lists the refusals","id":"P11R-W8","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Export staleness and validation problems were absent from the tiles; the loader ignored the page's clock","verdict":"Real"}
08-audit/findings.jsonl:205:{"fix":"`dashboard.py`: `cite_prompts_cited` is kind \"unavailable\" until a prompt is observed, with a `sql_zero` check; the \"of 20 prompts\" text is dropped","id":"P11R-W9","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"With no citation observations the headline said 0 cited prompts","verdict":"Real"}
08-audit/findings.jsonl:206:{"fix":"`measure/windows.py valid_ts`; `measure/store.py close_windows` skips invalid times and returns `invalid_posts`, `snapshots` uses `valid_ts`; `learn/join.py` turns an invalid time into an orphan with the post id","id":"P11R-W10","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"A naive publication time still crashed snapshots, joins and 
08-audit/findings.jsonl:207:{"fix":"`measure/parsers.py _collection()` checks the root and the collection type and returns a structured parse error","id":"P11R-W11","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"JSON `null` (or another wrong root type) crashed all three JSON parsers","verdict":"Real"}
08-audit/findings.jsonl:208:{"fix":"`learn/verify.py`: live invariants are separate from the rehearsal demo; winner and loser counts must match the facts (an empty live week is valid); calibration is judged by eligible count, per judge; a running, stopped or done experiment is valid live","id":"P11R-W12","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"H2 demanded rehears
08-audit/findings.jsonl:209:{"fix":"`spotcheck.py`: `sql_lifts(con, window, rehearsal=...)` and the store flag read from `facts[\"store\"]`; `dashboard.cte(rehearsal)`","id":"P11R-W13","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"SQL lift and Monday checks always queried the rehearsal tables","verdict":"Real"}
08-audit/findings.jsonl:210:{"fix":"`learn/cli.py`: `input_files()`; rights built from the files that exist, with a rehearsal or live source text; every existing input is added with `mb.add_input` (source-rows, business-export); versioned monday and facts files are outputs","id":"P11R-W14","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Rights always named rehearsal inpu
08-audit/findings.jsonl:211:{"fix":"The whole bundle is regenerated together with `bin/engine learn build --rehearsal`, last, so the manifest hashes match the files and the `prod_assets` count matches `data/assets.jsonl` at that moment","id":"P11R-W15","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"The bundle kept `h2_cmd_ok: true` while its spot check failed and `spotc
08-audit/findings.jsonl:212:{"fix":"`learn/review.py _md()` escapes HTML and active Markdown, keeps snake_case identifiers; `_cell` and `render_md` use it for every untrusted value","id":"P11R-W16","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Markdown escaping kept raw HTML; shared fields and proposal text went in unescaped","verdict":"Real"}
08-audit/findings.jsonl:252:{"file":"08-audit/checks/HG9.py","finding_ids":["R150","R509"],"fix":"Support is built, the records are not: `findings.confirmation()` reads `08-audit/reviews/confirm/Pnn-confirm.json` (a file-hash manifest plus a read-only gpt-6.1-sol transcript that prints `manifest@<16 hex>` and ends VERDICT: CLEAN), enforces that every listed file still hashes as recorded, and `co","id":"P13-HGb-9.3","package"
08-audit/findings.jsonl:254:{"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record).","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 does not rebuild the outputs from empty","verdict":"REAL"}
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
08-audit/findings.jsonl:590:{"file":"03-pipelines/verify/findings.py","finding_ids":["R393","R217","R572"],"fix":"compile_findings reconciles Sol bullet counts per severity (sol_counts) against the fixes rows. Each shortfall becomes an open row {pk}-{S}-unaccounted-{k}. It counts per severity because P09/P12 number rows across severities. Test: Sol BLOCK with no fixes row is open. Real compile: no unaccounted rows. Note: fin
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares
08-audit/findings.jsonl:605:{"file":"03-pipelines/verify/runner.py","finding_ids":["R750"],"fix":"New runner.human_records_pending: a HUMAN row whose records are in decisions.RECORDS (D8, G1, H2, I3, HG9) is forced to waiting, 0 points, unless decisions.status re-verified every one on Slack (state recorded). B3, D6 and E2 carry their record in another pipeline's ledger and stay checked by their own checks through checklib.hu
08-audit/findings.jsonl:607:{"file":"03-pipelines/verify/runner.py","finding_ids":["R752"],"fix":"run_all already rebuilds with findings.compile_findings(root) from the review files; a missing or incomplete package review makes hard gate HG9 red (HG9.py review-completeness part), which fails the run.","id":"P13-B2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","statu
08-audit/findings.jsonl:622:{"file":"08-audit/checks/HG9.py","fix":"Real, not closable here: the reviewed-file manifests must come from the P01-P12 reviews made at the time; writing them now would be a made-up binding. Stays open as P13-HGb-9.3.","id":"P13S-B5","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"open","title":"P01-P12 reviews have no reviewed-so
08-audit/findings.jsonl:629:{"file":"08-audit/checks/HG8.py","fix":"HG8 runs a second pass with Ctx.nocache and an empty A and compares.","id":"P13S-B12","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 empty rebuild inferred from refreshed records","verdict":"Real"}
08-audit/findings.jsonl:632:{"file":"08-audit/checks/HG4.py","fix":"HG4 parses the pilot receipts and fails on a connection to an address a denied host resolved to; it is red now.","id":"P13S-B15","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG4 ignores pilot network evidence","verdict":"Real"}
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
    80      if not callable(fn):
    81          raise RuntimeError(f"{path.name} has no run(ctx)")
    82      legacy_outputs = getattr(mod, "O", None) == f"07-outputs/{ACCEPT}"
    83  
    84      def run(cx):
    85          with decisions.for_run(cx.shared.acceptance):
    86              if legacy_outputs:
    87                  mod.O = f"07-outputs/{cx.shared.acceptance}"
    88              return fn(cx)
    89  
    90      return run
    91  
    92  
    93  def human_records_pending(shared, row: vrubric.Row) -> list[str]:
    94      """The decisions records this row needs (decisions.RECORDS naming the row) that `decisions.status` did not re-verify
    95      on Slack in this run. A HUMAN row whose carrier is another pipeline's ledger (decisions.EXTERNAL) is checked by its
    96      own check through that pipeline's verifier."""
    97      if "HUMAN" not in row.methods:
    98          return []
    99      dec = getattr(shared, "dec", None) or {}
   100      need = [r["id"] for r in decisions.RECORDS if row.id in r.get("rubric", [])]
   101      return [i for i in need if (dec.get(i) or {}).get("state") != "recorded"]
   102  
   103  
   104  def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
   105      root = shared.root
   106      P = paths(root, shared.acceptance)
   107      src_rel = f"08-audit/checks/{row.id}.py"
   108      src = root / src_rel
   109      cx = ctxmod.Ctx(shared, row.id)
   110      t0 = time.time()
   111      rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
   112                   "requirement": row.text[:600], "proof": row.proof,
   113                   "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
   114                   "check_file": src_rel}
   115      gate = codegate.check_record(root, row.id, src_rel)
   116      rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
   117                          "core_ok": core_ok, "core_reason": core_reason}
   118      try:
   119          if not src.is_file():
   120              res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
   121          else:
   122              res = load_check(src)(cx)
   123              if not isinstance(res, dict) or "passed" not in res:
   124                  res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
   125      except Exception as exc:                         # a crash scores 0 and says where
   126          tb = traceback.format_exc().splitlines()
   127          res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   128      if res.get("passed") is not True:                # only a real True passes: "false", 1 or a list is not a pass
   129          res["passed"] = False
   130      pend = human_records_pending(shared, row)
   131      if pend and res["passed"]:                       # a HUMAN row passes only with every re-verified signed record
   132          res = dict(res, passed=False, waiting_on_person=True, waiting_for=f"signed records not re-verified: {pend}",
   133                     blocker=f"waiting on a person: signed records not re-verified on Slack: {pend}")
   134      waiting = bool(res.get("waiting_on_person"))       # any truthy wait marker waits (fails closed)
   135      if waiting and res.get("passed"):                # waiting on a person always wins over a machine pass
   136          res["passed"] = False
   137      would_pass = res.get("passed") is True
   138      gated = (would_pass or waiting) and not (gate.ok and core_ok)
   139      passed = would_pass and gate.ok and core_ok
   140      status = "pass" if passed else ("waiting" if waiting and gate.ok and core_ok else "fail")
   141      if gated:
   142          res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   143      rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   144      rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   145                  "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   146                  "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   147                  "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   148      if write:
   149          atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   150      return rec
   151  
   152  
   153  def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
   154      sel = [r for r in rows if not only or r.id in only]
   155      first = [r for r in sel if r.id not in LAST]

codex
I found a mismatch: HG9 appears to drop the original P11 rerun rows that the findings compiler writes to the ledger. I’m testing whether that makes a fully resolved rerun fail HG9.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, subprocess, types, json, fnmatch, hashlib
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path.cwd() / \"03-pipelines\"))
from verify import findings
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
masked = subprocess.run([sys.executable, \"-B\", reader, \"08-audit/checks/HG9.py\"], capture_output=True, text=True, check=True).stdout
source = \"\\n\".join(line.split(\"  \", 1)[1] for line in masked.splitlines())
mod = types.ModuleType(\"review_hg9\")
exec(compile(source, \"08-audit/checks/HG9.py\", \"exec\"), mod.__dict__)
root = Path(\"/tmp/hg9-memory-probe\")
data = {}
def put(rel, value): data[root / rel] = value
title = \"a.py:10: missing run lock\"
put(findings.RERUNS[\"P11\"], \"header\\ncodex\\n- BLOCK \" + title + \"\\ntokens used\\n1\\n\")
put(\"08-audit/reviews/P11R-fixes.md\", \"| B1 | \" + title + \" | FIXED | tested the lock |\\n\")
class Ctx:
    def __init__(self): self.root = root
    def text(self, path, default=\"\"): return data.get(root / path, default)
    def json(self, path, default=None):
        try: return json.loads(self.text(path))
        except ValueError: return default
    def sha(self, path): return hashlib.sha256(self.text(path).encode()).hexdigest()
def glob(path, pattern):
    return iter(p for p in data if p.parent == path and fnmatch.fnmatchcase(p.name, pattern))
with mock.patch.object(Path, \"is_file\", lambda p: p in data), \\
     mock.patch.object(Path, \"read_text\", lambda p, *a, **kw: data[p]), \\
     mock.patch.object(Path, \"glob\", glob), \\
     mock.patch.object(findings, \"sha256_file\", lambda p: hashlib.sha256(data[p].encode()).hexdigest()):
    canonical = findings.compile_findings(root)
    put(findings.FINDINGS, \"\".join(json.dumps(row) + \"\\n\" for row in canonical))
    fresh, errors = mod._compile(Ctx())
    print(\"Canonical rerun row states:\", [r[\"status\"] for r in canonical if r.get(\"id\") == \"P11R-B1\"])
    print(\"HG9 reconstructed rerun row states:\", [r[\"status\"] for r in fresh if r.get(\"id\") == \"P11R-B1\"])
    print(\"Current rerun state is fixed:\", findings.current(canonical)[\"P11R-B1\"][\"status\"] == \"fixed\")
    print(\"Round reconstruction errors:\", len(errors))
    key = lambda rows: sorted(json.dumps(r, sort_keys=True) for r in rows)
    print(\"HG9 ledger equality:\", key(canonical) == key(fresh))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 110ms:
Traceback (most recent call last):
  File "<string>", line 10, in <module>
  File "08-audit/checks/HG9.py", line 1
    """HG9 (CMD plus HUMAN): independent review done. Recompiles 08-audit/findings.jsonl from the review files and compares it with the file on
      ^
IndentationError: unexpected indent

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, subprocess, types, json, fnmatch, hashlib
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path.cwd() / \"03-pipelines\"))
from verify import findings, codegate
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
masked = subprocess.run([sys.executable, \"-B\", reader, \"08-audit/checks/HG9.py\"], capture_output=True, text=True, check=True).stdout
mod = types.ModuleType(\"review_hg9\")
exec(compile(\"\\n\".join(line[8:] for line in masked.splitlines()), \"08-audit/checks/HG9.py\", \"exec\"), mod.__dict__)
root = Path(\"/tmp/hg9-memory-probe\")
data = {}
def put(rel, value): data[root / rel] = value
class Ctx:
    def __init__(self): self.root = root
    def text(self, path, default=\"\"): return data.get(root / path, default)
    def json(self, path, default=None):
        try: return json.loads(self.text(path))
        except ValueError: return default
    def sha(self, path): return hashlib.sha256(self.text(path).encode()).hexdigest()
def glob(path, pattern):
    return iter(p for p in data if p.parent == path and fnmatch.fnmatchcase(p.name, pattern))
with mock.patch.object(Path, \"is_file\", lambda p: p in data), \\
     mock.patch.object(Path, \"read_text\", lambda p, *a, **kw: data[p]), \\
     mock.patch.object(Path, \"glob\", glob), \\
     mock.patch.object(findings, \"sha256_file\", lambda p: hashlib.sha256(data[p].encode()).hexdigest()):
    title = \"a.py:10: missing run lock\"
    put(findings.RERUNS[\"P11\"], \"header\\ncodex\\n- BLOCK \" + title + \"\\ntokens used\\n1\\n\")
    put(\"08-audit/reviews/P11R-fixes.md\", \"| B1 | \" + title + \" | FIXED | tested the lock |\\n\")
    canonical = findings.compile_findings(root)
    put(findings.FINDINGS, \"\".join(json.dumps(row) + \"\\n\" for row in canonical))
    fresh, errors = mod._compile(Ctx())
    print(\"Canonical rerun row states:\", [r[\"status\"] for r in canonical if r.get(\"id\") == \"P11R-B1\"])
    print(\"HG9 reconstructed rerun row states:\", [r[\"status\"] for r in fresh if r.get(\"id\") == \"P11R-B1\"])
    print(\"Current rerun state is fixed:\", findings.current(canonical)[\"P11R-B1\"][\"status\"] == \"fixed\")
    print(\"Round reconstruction errors:\", len(errors))
    key = lambda rows: sorted(json.dumps(r, sort_keys=True) for r in rows)
    print(\"HG9 ledger equality:\", key(canonical) == key(fresh))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 173ms:
Traceback (most recent call last):
  File "<string>", line 29, in <module>
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/findings.py", line 383, in compile_findings
    old = read(root)
          ^^^^^^^^^^
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/findings.py", line 441, in read
    text = p.read_text(encoding="utf-8")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 23, in <lambda>
KeyError: PosixPath('/tmp/hg9-memory-probe/08-audit/findings.jsonl')

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, subprocess, types, json, fnmatch, hashlib
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path.cwd() / \"03-pipelines\"))
from verify import findings, codegate
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
masked = subprocess.run([sys.executable, \"-B\", reader, \"08-audit/checks/HG9.py\"], capture_output=True, text=True, check=True).stdout
mod = types.ModuleType(\"review_hg9\")
exec(compile(\"\\n\".join(line[8:] for line in masked.splitlines()), \"08-audit/checks/HG9.py\", \"exec\"), mod.__dict__)
root = Path(\"/tmp/hg9-memory-probe\")
data = {}
def put(rel, value): data[root / rel] = value
class Ctx:
    def __init__(self): self.root = root
    def text(self, path, default=\"\"): return data.get(root / path, default)
    def json(self, path, default=None):
        try: return json.loads(self.text(path))
        except ValueError: return default
    def sha(self, path): return hashlib.sha256(self.text(path).encode()).hexdigest()
def glob(path, pattern):
    return iter(p for p in data if p.parent == path and fnmatch.fnmatchcase(p.name, pattern))
with mock.patch.object(Path, \"is_file\", lambda p: p in data), \\
     mock.patch.object(Path, \"read_text\", lambda p, *a, **kw: data[p]), \\
     mock.patch.object(Path, \"glob\", glob), \\
     mock.patch.object(findings, \"sha256_file\", lambda p: hashlib.sha256(data[p].encode()).hexdigest()):
    put(findings.FINDINGS, \"\")
    title = \"a.py:10: missing run lock\"
    put(findings.RERUNS[\"P11\"], \"header\\ncodex\\n- BLOCK \" + title + \"\\ntokens used\\n1\\n\")
    put(\"08-audit/reviews/P11R-fixes.md\", \"| B1 | \" + title + \" | FIXED | tested the lock |\\n\")
    canonical = findings.compile_findings(root)
    put(findings.FINDINGS, \"\".join(json.dumps(row) + \"\\n\" for row in canonical))
    fresh, errors = mod._compile(Ctx())
    print(\"Canonical rerun row states:\", [r[\"status\"] for r in canonical if r.get(\"id\") == \"P11R-B1\"])
    print(\"HG9 reconstructed rerun row states:\", [r[\"status\"] for r in fresh if r.get(\"id\") == \"P11R-B1\"])
    print(\"Current rerun state is fixed:\", findings.current(canonical)[\"P11R-B1\"][\"status\"] == \"fixed\")
    print(\"Round reconstruction errors:\", len(errors))
    key = lambda rows: sorted(json.dumps(r, sort_keys=True) for r in rows)
    print(\"HG9 ledger equality:\", key(canonical) == key(fresh))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 272ms:
Traceback (most recent call last):
  File "<string>", line 32, in <module>
  File "08-audit/checks/HG9.py", line 67, in _compile
    rows = [r for r in findings.compile_findings(root) if r.get("package") in managed
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/findings.py", line 383, in compile_findings
    old = read(root)
          ^^^^^^^^^^
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/findings.py", line 441, in read
    text = p.read_text(encoding="utf-8")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 23, in <lambda>
KeyError: PosixPath('/private/tmp/hg9-memory-probe/08-audit/findings.jsonl')

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, subprocess, types, json, fnmatch, hashlib
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path.cwd() / \"03-pipelines\"))
from verify import findings, codegate
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
masked = subprocess.run([sys.executable, \"-B\", reader, \"08-audit/checks/HG9.py\"], capture_output=True, text=True, check=True).stdout
mod = types.ModuleType(\"review_hg9\")
exec(compile(\"\\n\".join(line[8:] for line in masked.splitlines()), \"08-audit/checks/HG9.py\", \"exec\"), mod.__dict__)
root = Path(\"/tmp/hg9-memory-probe\").resolve()
data = {}
def put(rel, value): data[root / rel] = value
class Ctx:
    def __init__(self): self.root = root
    def text(self, path, default=\"\"): return data.get(root / path, default)
    def json(self, path, default=None):
        try: return json.loads(self.text(path))
        except ValueError: return default
    def sha(self, path): return hashlib.sha256(self.text(path).encode()).hexdigest()
def glob(path, pattern):
    return iter(p for p in data if p.parent == path and fnmatch.fnmatchcase(p.name, pattern))
with mock.patch.object(Path, \"is_file\", lambda p: p in data), \\
     mock.patch.object(Path, \"read_text\", lambda p, *a, **kw: data[p]), \\
     mock.patch.object(Path, \"glob\", glob), \\
     mock.patch.object(findings, \"sha256_file\", lambda p: hashlib.sha256(data[p].encode()).hexdigest()):
    put(findings.FINDINGS, \"\")
    title = \"a.py:10: missing run lock\"
    put(findings.RERUNS[\"P11\"], \"header\\ncodex\\n- BLOCK \" + title + \"\\ntokens used\\n1\\n\")
    put(\"08-audit/reviews/P11R-fixes.md\", \"| B1 | \" + title + \" | FIXED | tested the lock |\\n\")
    canonical = findings.compile_findings(root)
    put(findings.FINDINGS, \"\".join(json.dumps(row) + \"\\n\" for row in canonical))
    fresh, errors = mod._compile(Ctx())
    print(\"Canonical rerun row states:\", [r[\"status\"] for r in canonical if r.get(\"id\") == \"P11R-B1\"])
    print(\"HG9 reconstructed rerun row states:\", [r[\"status\"] for r in fresh if r.get(\"id\") == \"P11R-B1\"])
    print(\"Current rerun state is fixed:\", findings.current(canonical)[\"P11R-B1\"][\"status\"] == \"fixed\")
    print(\"Round reconstruction errors:\", len(errors))
    key = lambda rows: sorted(json.dumps(r, sort_keys=True) for r in rows)
    print(\"HG9 ledger equality:\", key(canonical) == key(fresh))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 129ms:
Canonical rerun row states: ['open']
HG9 reconstructed rerun row states: []
Current rerun state is fixed: False
Round reconstruction errors: 0
HG9 ledger equality: False

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, subprocess, types, json, fnmatch, hashlib
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path.cwd() / \"03-pipelines\"))
from verify import findings, codegate
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
masked = subprocess.run([sys.executable, \"-B\", reader, \"08-audit/checks/HG9.py\"], capture_output=True, text=True, check=True).stdout
mod = types.ModuleType(\"review_hg9\")
exec(compile(\"\\n\".join(line[8:] for line in masked.splitlines()), \"08-audit/checks/HG9.py\", \"exec\"), mod.__dict__)
root = Path(\"/tmp/hg9-memory-probe\").resolve()
data = {}
def put(rel, value): data[root / rel] = value
class Ctx:
    def __init__(self): self.root = root
    def text(self, path, default=\"\"): return data.get(root / path, default)
    def json(self, path, default=None):
        try: return json.loads(self.text(path))
        except ValueError: return default
    def sha(self, path): return hashlib.sha256(self.text(path).encode()).hexdigest()
def glob(path, pattern):
    return iter(p for p in data if p.parent == path and fnmatch.fnmatchcase(p.name, pattern))
with mock.patch.object(Path, \"is_file\", lambda p: p in data), \\
     mock.patch.object(Path, \"read_text\", lambda p, *a, **kw: data[p]), \\
     mock.patch.object(Path, \"glob\", glob), \\
     mock.patch.object(findings, \"sha256_file\", lambda p: hashlib.sha256(data[p].encode()).hexdigest()):
    put(findings.FINDINGS, \"\")
    title = \"a.py:10: missing run lock\"
    put(findings.RERUNS[\"P11\"], \"header\\ncodex\\n- BLOCK \" + title + \"\\ntokens used\\n1\\n\")
    fp = findings.finding_fingerprint(\"BLOCK\", title)
    put(\"08-audit/reviews/P11R-fixes.md\", \"| # | Finding | Verdict | Fix | Fingerprint |\\n| B1 | \" + title + \" | FIXED | tested the lock | \" + fp + \" |\\n\")
    canonical = findings.compile_findings(root)
    put(findings.FINDINGS, \"\".join(json.dumps(row) + \"\\n\" for row in canonical))
    fresh, errors = mod._compile(Ctx())
    print(\"Canonical rerun row states:\", [r[\"status\"] for r in canonical if r.get(\"id\") == \"P11R-B1\"])
    print(\"HG9 reconstructed rerun row states:\", [r[\"status\"] for r in fresh if r.get(\"id\") == \"P11R-B1\"])
    print(\"Current rerun state is fixed:\", findings.current(canonical)[\"P11R-B1\"][\"status\"] == \"fixed\")
    print(\"Round reconstruction errors:\", len(errors))
    key = lambda rows: sorted(json.dumps(r, sort_keys=True) for r in rows)
    print(\"HG9 ledger equality:\", key(canonical) == key(fresh))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 187ms:
Canonical rerun row states: ['open', 'fixed']
HG9 reconstructed rerun row states: ['fixed']
Current rerun state is fixed: True
Round reconstruction errors: 0
HG9 ledger equality: False

codex
The in-memory probe confirmed it. With a valid fixed disposition, the compiler writes both the original and fixed rerun rows. HG9 drops the original, so its ledger comparison fails. I’m finishing the archive and command checks.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 250 297; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_verify.py 530 583; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/reviews/P13-sol.md 1 25; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md 1 15; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/reviews/HG9.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 335ms:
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
   530  
   531  
   532  FIXES = """# P99 fixes
   533  
   534  | # | Finding | Verdict | Fix | Evidence |
   535  |---|---|---|---|---|
   536  | B1 | A crash on bad input | Real (BLOCK) | guarded | test_a |
   537  | B2 | A wrong claim | False (BLOCK) | none | none |
   538  | B3 | Needs a person | PARTIAL (BLOCK) | code done | row C1 |
   539  | W1 | Escaped \\| pipe in cell | Real (WARN) | fixed | t |
   540  """
   541  
   542  
   543  class FindingsTests(Tmp):
   544      def test_parse_fixes_reads_severity_and_status(self):
   545          rows = {r["id"]: r for r in findings.parse_fixes(FIXES, "P99")}
   546          self.assertEqual(rows["P99-B1"]["severity"], "BLOCK")
   547          self.assertEqual(rows["P99-B1"]["status"], "fixed")
   548          self.assertEqual(rows["P99-B2"]["status"], "false")
   549          self.assertEqual(rows["P99-B3"]["status"], "partial")
   550          self.assertEqual(rows["P99-W1"]["severity"], "WARN")
   551          self.assertIn("|", rows["P99-W1"]["title"])
   552  
   553      def test_open_and_partial_blocks_are_the_ones_that_fail_the_gate(self):
   554          rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "b", "severity": "BLOCK", "status": "partial"},
   555                  {"id": "c", "severity": "BLOCK", "status": "tracked"}, {"id": "d", "severity": "BLOCK", "status": "fixed"},
   556                  {"id": "e", "severity": "WARN", "status": "open"}]
   557          s = findings.summary(rows)
   558          self.assertEqual(sorted(s["open_block"]), ["a", "b"])
   559          self.assertEqual(s["tracked_block"], ["c"])
   560  
   561      def test_a_later_row_supersedes_an_earlier_one(self):
   562          rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "a", "severity": "BLOCK", "status": "closed-after-escalation"}]
   563          self.assertEqual(findings.summary(rows)["open_block"], [])
   564  
   565      def test_review_row_needs_model_sandbox_exit_and_answer(self):
   566          self.put("08-audit/reviews/P50-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   567          self.put("08-audit/reviews/P50-sol.exit", "0\n")
   568          self.assertTrue(findings.review_row(self.root, "P50")["complete"])
   569          self.put("08-audit/reviews/P51-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   570          self.assertFalse(findings.review_row(self.root, "P51")["complete"])          # no exit file
   571          self.put("08-audit/reviews/P52-sol.md", HEAD.replace("gpt-6.1-sol", "gpt-6-luna") + "codex\ntokens used\n")
   572          self.put("08-audit/reviews/P52-sol.exit", "0\n")
   573          self.assertFalse(findings.review_row(self.root, "P52")["complete"])          # wrong model
   574  
   575      def test_rerun_bullets_become_open_findings(self):
   576          self.put(findings.RERUNS["P11"], HEAD + "codex\ntokens used\n12\n\n- BLOCK [a.py:1](x): bad\n- WARN [b.py:2](y): meh\n")
   577          rows = findings.parse_rerun(self.root, "P11")
   578          self.assertEqual([(r["id"], r["status"]) for r in rows], [("P11R-B1", "open"), ("P11R-W1", "open")])
   579  
   580      def test_unfinished_verdicts_never_read_as_fixed(self):
   581          for v, want in {"CONFIRMED, not fixed": "open", "REAL (partly)": "partial", "REAL, PERSON": "open", "REAL (false pass)": "fixed",
   582                          "Real, partly closed": "partial", "unresolved": "open", "False (by design)": "false", "Real": "fixed"}.items():
   583              self.assertEqual(findings._status(v), want, v)
     1  Reading additional input from stdin...
     2  OpenAI Codex v0.170.0
     3  --------
     4  workdir: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
     5  model: gpt-6.1-sol
     6  provider: openai
     7  approval: never
     8  sandbox: read-only
     9  reasoning effort: xhigh
    10  reasoning summaries: none
    11  session id: 01a1f595-0596-7532-bbf9-9316416257ee
    12  --------
    13  user
    14  Read /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/reviews/P13-brief.md and do the review it asks for. Output findings as a markdown list, each with severity, file:line, problem, and fix.
    15  codex
    16  I’ll read the review brief, check the code against its requirements, and return findings with file and line references.
    17  hook: PreToolUse
    18  hook: PreToolUse
    19  hook: PreToolUse
    20  hook: PreToolUse
    21  hook: PreToolUse
    22  hook: PreToolUse
    23  hook: PreToolUse Completed
    24  hook: PreToolUse Completed
    25  hook: PreToolUse Completed
     1  - BLOCK [08-audit/checks/HG6.py:44]: Both the recorded-frame hash check (line 27, where missing `png_sha256` and a missing file also satisfy `None != None`) and the Jev scan inspect pre-saved `assets/generated/broll-01/frames/frame-{i}.png` files instead of decoding `clip.mp4`, so a `clip.mp4` showing a person or product UI passes if `frames/frame-1..5.png` hold benign images matching `jev-frames.json`. Fix: Decode frames directly from `clip.mp4` into `tmp` with `ffmpeg`, assert `ffmpeg` succeeded and frames exist, and run `checklib.jev_noul` on those freshly decoded frames.
     2  - BLOCK [08-audit/checks/HG6.py:53]: The Day 1 scan runs `Q["person"]` (which flags any human face, hand, or finger) on real founder video `O/day01/v1/final-9x16.mp4` while omitting `Q["ui"]` and never scanning `O/day01/v2/`, `O/product/*.mp4`, `O/stills/*.png`, or generated clips outside hardcoded `assets/generated/broll-01`, so a real founder face at 2s/8s/14s/20s falsely fails while an AI face or UI in `O/product/film-16x9.mp4` or `broll-02` falsely passes. Fix: Scan every generated asset under `assets/generated/` and every non-founder shipped media/still under `07-outputs/acceptance-01/` with `Q`, and verify founder cuts exclude spliced AI-generated person/UI clips rather than rejecting the real human founder.
     3  - BLOCK [08-audit/checks/HG7.py:22]: `(not name_ok or bool(names))` only requires `names` to be non-empty when `name_approved` is `True`, so `{"name_approved": false, "price_approved": true, "name_candidates": []}` passes line 22 and makes the text and OCR name checks on lines 30 and 44 vacuously pass (while a punctuation-only entry like `"---"` normalizes to `""` on line 14 and falsely fails every file). Fix: Require `names` to contain at least one entry with `len(norm(n)) >= 2` whenever `name_approved` is `False` as well as when `True`, and strip unusable empty normalized tokens.
     4  - BLOCK [08-audit/checks/HG7.py:66]: Instead of proving Rubric HG7's requirement that a planted test cut with a name fails QC, lines 63-67 trust static boolean fields in the pipeline's own `07-outputs/acceptance-01/day01/seeded-tests.json` (and lines 48-60 only test `HG7.py`'s local `tesseract --psm 6` call on hardcoded `"Fieldwork Studio"`), so a broken QC `rules.name` implementation with `"caught": true` in `seeded-tests.json` falsely passes. Fix: Execute the actual QC pipeline/rule against a temporary planted cut/frame and caption carrying a withheld name from `brand.json` (plus a clean control) and assert QC fails the planted inputs and passes the control.
     5  - BLOCK [08-audit/checks/HG7.py:41]: `t = c.out if c.ok else ""` swallows nonzero `tesseract --psm 11` exits as empty text, and lines 26-36 only scan `O/day01/v*` texts and `O/day01/v1/final-9x16.mp4` frames, so an unapproved name or `"$29/mo"` price in `O/day01/v2/final-9x16.mp4`, `O/product/film-16x9.mp4`, `O/stills/slide-01.png`, `O/aeo/`, or `O/email/`—or on any `v1` frame where `tesseract` errors—falsely passes. Fix: Fail closed whenever `ffmpeg` or `tesseract` exits nonzero, and scan texts, transcripts, and rendered frames/stills across all shipped deliverables under `07-outputs/acceptance-01/`.
     6  - BLOCK [08-audit/checks/HG9.py:30]: Unfixed BLOCK findings with `status: "tracked"` bypass `not s["open_block"]` (violating Rubric HG9's `"No open BLOCK finding in 08-audit/findings.jsonl"`), and lines 34-35 never inspect `sh.results` to enforce line 35's claim that tracked rubric rows score 0, so a `"tracked"` BLOCK pointing at a passing row (or at a 1-point row in a 99/100 run) ships in a passing build. Fix: Fail `HG9` if any BLOCK finding has any status other than `"fixed"` or `"false"` (including `"tracked"` or `"partial"`), and also verify in `sh.results` that any row named in `tracked_by` scored 0.
     7  - BLOCK [08-audit/checks/HG9.py:29]: Package review checking only tests `len(reviews) == 12 and not bad` without verifying distinct package IDs `P01..P12` or matching reviewed tree hashes against current package files on disk, so two reviews of `P01` and none of `P12` (or an unreviewed post-review edit to `03-pipelines/`) falsely pass while a 13th re-review entry falsely fails. Fix: Require every package in `{f"P{i:02d}" for i in range(1, 13)}` to have a latest valid `gpt-6.1-sol` read-only exit-0 transcript whose recorded source digests match the current files on disk.
     8  - BLOCK [08-audit/checks/HG9.py:40]: The Gate CODE loop skips `"HG9"` and `"I4"` and checks `len(rows) >= 40` on `sh.rows` rather than checking all 46 rubric IDs and all `08-audit/checks/*.py` files, so an unreviewed edit to `08-audit/checks/HG9.py` (or dropping 6 rows from `sh.rows`) falsely passes while standalone `engine verify HG9` (`len(rows) == 1`) falsely fails. Fix: Run `codegate.check_record` on every `08-audit/checks/*.py` file on disk (including `HG9.py`) and verify that every check-backed rubric ID in `ids` is covered.
     9  - BLOCK [08-audit/checks/HG8.py:88]: Lines 80-82 allow live `data/engine.sqlite` to trail `data/runs.jsonl` when earlier checks (such as J1's Monday dry-run) or `launchd` jobs append to `runs.jsonl` during the verify run, but line 88 immediately runs `engine db verify` against live `data/` requiring `"counts_equal": true` and falsely fails whenever `runs.jsonl` grew after `sh.db_rebuild`. Fix: Run `engine db verify` against the freshly rebuilt database in `tmp` (or after rebuilding in `tmp`) rather than requiring live `data/engine.sqlite` not to trail `data/runs.jsonl`.
    10  - BLOCK [08-audit/checks/HG8.py:62]: `full` treats `sh.cleared = []` as cleared (`cleared is not None`), accepts any non-empty subset `sh.rows` (`len(have) == len(others) and others`), ignores pre-existing `HG8.json`/`HG9.json`/`I4.json` and non-`checks/` files in `A/`, and never verifies rebuilding from an empty `O/`, so `--keep` or a 2-row run or non-reproducible `O/` falsely passes. Fix: Verify both `O/` and `A/` were emptied and regenerated, assert zero pre-existing artefacts in `A/`, and check `have` against all expected rubric IDs parsed from `01-plan/RUBRIC.md`.
    11  - BLOCK [08-audit/checks/HG5.py:67]: Unparenthesized `|internal` in `r"\bnot\b.*\b(post|for posting)|internal"` lets `"scope": "internal — approved to post"` pass, line 70 (`if "postable" in man`) passes when `manifest.json` omits `"postable"`, and line 66 skips packs where `manifest.json` has `"postable": false` but `rights.json` omits `"internal_rehearsal"`. Fix: Run the rehearsal check whenever `r.get("internal_rehearsal")` is truthy or `man.get("postable") is False`, require `man.get("postable") is False`, and parenthesize the regex so `scope` must explicitly state it is not for posting.
    12  - BLOCK [08-audit/checks/HG5.py:56]: Non-list `"inputs"` (e.g. `"inputs": "none"`) pass line 53 as truthy and become `[]` on line 56, whitespace-only strings in `FIELDS` pass line 53, `"BRIEF.md"` and non-`ROOTS` paths skip line 58, and `glob(pth + "*")` plus `ctx.root.parent` on line 60 let a truncated missing path like `"assets/generated/broll-0"` falsely pass against `broll-01`. Fix: Require `FIELDS` strings to be non-blank and `r["inputs"]` to be a non-empty list of valid entries whose repo paths exist exactly inside `ctx.root` without `pth + "*"` prefix globbing or parent-directory fallback.
    13  - BLOCK [08-audit/checks/HG6.py:72]: Gating synthetic-voice validation on `"voice" in str(r.get("ai_disclosure", "")).lower()` falsely fails a real founder pack disclosing `"No synthetic voice used"` (`ai_generated: false`) while falsely passing an actual TTS pack disclosing `"ElevenLabs TTS"` (or omitting `"credits"`/`"measured_credits"` across `broll-01` JSONs where `None == None == None` passes line 37). Fix: Require `credits` on line 37 to be a real number (`is not None` and numeric), and detect synthetic voice from audio/provenance metadata and positive TTS markers rather than unnegated `"voice"` substring matching.
    14  - WARN [08-audit/checks/HG7.py:53]: `uv run --no-project --python 3.12 --with pillow` runs without `UV_CACHE_DIR` inside `tmp`, `--offline`, or checking `c.ok`, so it writes outside `/tmp` into `~/.cache/uv`, fails offline when uncached, and silently continues if `draw.py` fails. Fix: Invoke the workspace's existing Python environment (or set `UV_CACHE_DIR` inside `tmp` with `--offline`) and assert the `draw.py` command exits 0 before running `tesseract`.
    15  - WARN [08-audit/checks/HG5.py:76]: Hardcoding `("v1", "v2", "v3")` falsely fails valid 2-version Day 1 packs (`v1` and `v2`), line 77 loads `rights.json` into `r` without ever comparing it against `man.get("rights")` or `post-checklist.md` (which passes on bare `"Rights:"`), line 64 falsely fails `"No Higgsfield used"` in `ai_disclosure`, and line 21 lets `seeded-tests.json` exclude postable deliverables like `"v1/final-9x16.mp4"` (while `.eml` drafts in `O/email/` are never scanned on line 27). Fix: Iterate `daylib.versions(ctx)`, include postable `.eml`/AEO files while restricting `seeded-tests.json` exclusions to test-only paths, check structured generator metadata for `job_ids`, and verify `manifest.json["rights"]` and `post-checklist.md` carry non-empty rights matching `rights.json`.
     1  {
     2    "closed_findings": [
     3      "P13-HGb-9.1",
     4      "P13-HGb-9.2",
     5      "P13-HGb-9.4",
     6      "P13-HGb-9.5",
     7      "P13-HGb-9.6",
     8      "P13-HGb-9.7",
     9      "P13-HGb-9.8",
    10      "P13-HGb-9.9"
    11    ],
    12    "effort": "xhigh",
    13    "id": "HG9",
    14    "note": "Sol round 1 not clean; one parallel four-reviewer audit (Sol, DeepSeek V4.1 Flash, Gemini 4 Carbon, Grok); one Opus fix round; dispositions in 08-audit/findings.jsonl (P13 rows)",
    15    "path": "08-audit/checks/HG9.py",
    16    "review_token": "08-audit/checks/HG9.py@9d637d6c8b864e47",
    17    "reviewed_at": "2026-11-19T18:33:40Z",
    18    "reviewer": "gpt-6.1-sol",
    19    "sha256": "9d637d6c8b864e47d6798456b9a2ff7848cdaaf65703b4a9bd60b46a3086b3fd",
    20    "transcript": "08-audit/checks/reviews/transcripts/round1-HGb.md",
    21    "transcript_sha256": "345b4af4ddfae6e156fdb43673ae0c8ca6a8ef4174901ae724a02d44aa465b2e",
    22    "verdict": "fixed-after-escalation"
    23  }

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG9.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
593c878b50820586baa61f6c1a055f6201b5f5db85dd8a37b6385556e89eab00  08-audit/checks/HG9.py

codex
- BLOCK [08-audit/checks/HG9.py:68]: The filter drops original `P11R-*` findings because their package is `P11`. The canonical compiler retains those rows alongside their fixed dispositions, so a current ledger with fully resolved rerun findings still fails HG9’s equality check. Fix: retain managed rerun rows and their superseding dispositions.

TOKEN 08-audit/checks/HG9.py@593c878b50820586
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
116,460
- BLOCK [08-audit/checks/HG9.py:68]: The filter drops original `P11R-*` findings because their package is `P11`. The canonical compiler retains those rows alongside their fixed dispositions, so a current ledger with fully resolved rerun findings still fails HG9’s equality check. Fix: retain managed rerun rows and their superseding dispositions.

TOKEN 08-audit/checks/HG9.py@593c878b50820586
VERDICT: FINDINGS
